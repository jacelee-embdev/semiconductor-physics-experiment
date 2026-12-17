from pathlib import Path
import json,sys
import numpy as np
stage = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent
project = stage.parent / "02_Band_DOS_PBE"
C0=3.8099821162
STEPS=np.array([0,.005,.010,.015,.020,.025,.030])
def bands(file):
    lines=file.read_text("ascii").splitlines()
    count,n=int(lines[0].split()[-1]),int(lines[3].split()[-1])
    k,e=[],[]
    for i,line in enumerate(lines):
        if line.startswith("K-point"):
            k.append([float(x) for x in line.split()[2:5]])
            e.append([float(x)*27.211386245988 for x in lines[i+2:i+n+2]])
    assert len(k)==count
    return np.array(k),np.array(e)
def curvature(energies,window,order):
    k=STEPS[:window+1]/0.02
    design=np.stack([k**(2*i) for i in range(order+1)],axis=-1)
    b=np.linalg.lstsq(design,energies[:window+1],rcond=None)[0]
    return b[1]/.02**2
def valley(method):
    if method != "HSE06":
        raise ValueError("Only the retained HSE06 fits are available")
    location=project/"HSE06/Ge_HSE06_assembled.bands"
    _,baseline=bands(location)
    result={}
    for label in ["L_Longitudinal","L_Transverse"]:
        path=stage/method/label/"Ge_Mass.bands"
        k,e=bands(path)
        lattice=(np.ones((3,3))-np.eye(3))*5.7380344830/2
        distance=np.linalg.norm((k-[.5,.5,.5])@(2*np.pi*np.linalg.inv(lattice).T),axis=1)
        assert np.max(abs(distance-STEPS[1:]))<1e-7
        assert np.all(np.diff(e[:,4])>0)
        v=np.r_[baseline[0,4],e[:,4]]
        result[label]={f"{window}_{order}":float(C0/curvature(v,window,order))
                       for (window,order) in [(4,1),(4,2),(5,2),(6,2)]}
    return result

if __name__ == "__main__":
    print(json.dumps(valley("HSE06"), indent=2))
