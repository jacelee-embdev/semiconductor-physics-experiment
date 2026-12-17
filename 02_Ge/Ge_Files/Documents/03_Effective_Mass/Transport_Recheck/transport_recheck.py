import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
from math import pi, sqrt
# Literature directional DFT masses: SISPAD 2014, pp. 69–72, Table I (Ge DFT).
directions = np.array([[.160,.049],[.460,.040]])
inverse = 1/directions
gamma1 = inverse.mean()
gamma2, gamma3 = (inverse[:,1]-inverse[:,0])/4
A,B,C = gamma1,2*gamma2,np.sqrt(12*(gamma3**2-gamma2**2))

def dispersion(wavevectors):
    sq=wavevectors**2
    q=np.sqrt(B**2*sq.sum(1)**2+C**2*(sq[:,0]*sq[:,1]+sq[:,1]*sq[:,2]+sq[:,2]*sq[:,0]))
    a=A*sq.sum(1)
    return np.stack((a-q,a+q),1)

def hole_mass(n):
    i=np.arange(n)+.5
    z=1-2*i/n
    phi=i*pi*(3-sqrt(5))
    t=np.sqrt(1-z*z)
    v=np.stack((t*np.cos(phi),t*np.sin(phi),z),1)
    disp=dispersion(v)
    eps=1e-5
    grad=np.stack([(dispersion(v+eps*j)-dispersion(v-eps*j))/(2*eps) for j in np.eye(3)],-1)
    dos=disp**(-1.5)
    cond=1/np.average((grad**2).sum(2)/(4*disp),weights=dos,axis=0)
    return dos.mean(0)**(2/3),cond

Q=1.602176634e-19
M=9.1093837139e-31
HB=1.054571817e-34
KT=1.380649e-23*300
RHO=5326.7
sound=5130

def scattering(E, md, ac, optical, alpha=0):
    # Acoustic and nonpolar optical deformation-potential rates, parabolic hole bands.
    # E is in eV; optical tuple gives potential (eV/cm), energy (eV), final DOS
    # mass, multiplicity/overlap and final band offset (eV).
    def phase(e):
        e=np.maximum(e,0)
        return np.sqrt(Q*e*(1+alpha*e))*(1+2*alpha*e)
    total=sqrt(2)*(ac*Q)**2*KT*(md*M)**1.5/(pi*RHO*sound**2*HB**4)*phase(E)
    for deformation, phonon, mass, factor, offset in optical:
        occupation=1/np.expm1(phonon*Q/KT)
        prefactor=factor*(deformation*100*Q)**2*(mass*M)**1.5/(sqrt(2)*pi*RHO*(phonon*Q/HB)*HB**3)
        total+=prefactor*(occupation*phase(E+phonon-offset)+(occupation+1)*phase(E-phonon-offset))
    return total

def mobility(md, mc, ac, optical, alpha=0, points=80001):
    E=np.linspace(1e-9,.6,points)
    density=np.sqrt(E*(1+alpha*E))*(1+2*alpha*E)*np.exp(-Q*E/KT)
    energy_velocity=Q*E*(1+alpha*E)/(1+2*alpha*E)**2
    rate=scattering(E,md,ac,optical,alpha)
    tau=np.trapezoid(density*energy_velocity/rate,E)/np.trapezoid(density*energy_velocity,E)
    mu=1e4*2*Q/(3*mc*M*KT)*np.trapezoid(density*energy_velocity/rate,E)/np.trapezoid(density,E)
    return mu,tau*1e12


def calculate(project, points=80001, sphere_points=64000):
    # Refit the original local CASTEP curves and use the separately rerun Ge L–Gamma valley spacing.
    spec=importlib.util.spec_from_file_location("transport_fit",project/"transport_fit.py")
    original=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(original)
    original.stage=project
    original.project=project.parent/"02_Band_DOS_PBE"
    e_masses=original.valley("HSE06")
    ml,mt=(e_masses[direction]["4_2"] for direction in ("L_Longitudinal","L_Transverse"))
    edges=original.project/"HSE06/Gap_Convergence/锗_带边复算数据/6x6x6_Gamma/Ge_Edges.bands"
    k,e=original.bands(edges)
    i_gamma=np.where(np.all(np.isclose(k,[0,0,0]),axis=1))[0].item()
    i_l=np.where(np.all(np.isclose(k,[.5,.5,.5]),axis=1))[0].item()
    delta_gamma=float(e[i_gamma,4]-e[i_l,4])
    assert delta_gamma>0
    md=(ml*mt**2)**(1/3)
    mc=3/(1/ml+2/mt)
    dos,cond=hole_mass(sphere_points)
    hole_cond=np.sum(dos**1.5)/np.sum(dos**1.5/cond)
    # Carrier and phonon parameters: Islam Tables I–II, and Othonos Table III.
    intra=[(4.0e8,.037,md,1,0),(3.0e8,.037,md,3,0)]
    inter=[(2.0e8,.0276,.037,1,delta_gamma),(4.1e8,.0276,(1.353*.288**2)**(1/3),3,.83)]
    mu_e,tau_e=mobility(md,mc,11,intra+inter,.3,points)
    # Figure 8 and the conclusion of Islam et al. quote different low-field values.
    # Use the plotted ~0.15 ps and report the 0.18 ps result as a sensitivity case.
    hole_mobilities=[1e4*Q*(tau*1e-12)/(M*hole_cond) for tau in (.15,.18)]
    return dict(values=[ml,mt,*dos,mu_e,hole_mobilities[0]],hole_mu_018=hole_mobilities[1],
                electron_fit=e_masses, gamma_coefficients=[gamma1,gamma2,gamma3], hole_m_cond=cond.tolist(),
                combined_hole_m_cond=hole_cond,electron_m_cond=mc,electron_m_dos=md,
                electron_tau_ps=tau_e, delta_gamma_ev=delta_gamma)

if __name__=="__main__":
    project=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
    fine=calculate(project)
    coarse=calculate(project,40001,32000)
    if not np.allclose(fine["values"],coarse["values"],rtol=2e-5):
        raise RuntimeError("Numerical integration did not converge at the tested resolutions")
    print(json.dumps(fine,indent=2))

