"""GaAs band-edge curvature and 300 K low-field mobility estimate."""
import json
import re
import sys
from math import erf, exp, gamma, pi, sqrt
from pathlib import Path

import numpy as np

A0 = 5.65325
HARTREE_EV = 27.211386245988
CURVATURE_UNIT = 3.8099821162
RECIPROCAL = (2*pi/A0)*np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]])
DIRECTIONS = {"100": [1, 0, 0], "110": [1, 1, 0], "111": [1, 1, 1]}


def bands(path):
    lines = path.read_text().splitlines()
    count = int(lines[3].split()[-1])
    points, energies = [], []
    for index, line in enumerate(lines):
        if re.match(r"\s*K-point\s+\d+", line):
            points.append([float(x) for x in line.split()[2:5]])
            energies.append([float(x) for x in lines[index+2:index+2+count]])
    assert len(points) == int(lines[0].split()[-1])
    return np.array(points) @ RECIPROCAL, np.array(energies)*HARTREE_EV


def pbe_electron(root):
    k, energy = bands(root/"PBE"/"GaAs_Mass.bands")
    radius = np.linalg.norm(k,axis=1)
    energies = energy[:,14]-energy[np.argmin(radius),14]
    directions = k/np.maximum(radius[:,None],1e-10)
    fits = {}
    for label, vector in DIRECTIONS.items():
        axis = np.array(vector)/np.linalg.norm(vector)
        on_axis = np.isclose(directions@axis,1,atol=1e-7)
        fits[label] = {}
        for limit in (.020,.025,.030):
            valid = on_axis&(radius<=limit+1e-7)
            x = radius[valid]/limit
            matrix = np.column_stack((x**2,x**4))
            coefficients, *_ = np.linalg.lstsq(matrix,energies[valid],rcond=None)
            fits[label][str(limit)] = {
                "mass_m0": CURVATURE_UNIT*limit**2/coefficients[0],
                "rmse_eV": float(np.sqrt(np.mean((matrix@coefficients-energies[valid])**2))),
            }
    return fits, float(energy[0,14]-energy[0,13])


def scalar_p_curvature(root, limit):
    # Ordered hole curvatures for [100], [110], [111] of a cubic p manifold.
    # Diagonal B+(A-B)*n_i^2; off-diagonal C*n_i*n_j.
    coefficients = np.array([
        [1,0,0], [0,1,0], [0,1,0],
        [.5,.5,.5], [0,1,0], [.5,.5,-.5],
        [1/3,2/3,2/3], [1/3,2/3,-1/3], [1/3,2/3,-1/3],
    ])
    k, energies = bands(root/"PBE"/"GaAs_Mass.bands")
    at_gamma = energies[np.argmin(np.linalg.norm(k,axis=1))]
    radius = np.linalg.norm(k,axis=1)
    directions = k/np.maximum(radius[:,None],1e-10)
    values = []
    for vector in DIRECTIONS.values():
        axis = np.array(vector)/np.linalg.norm(vector)
        valid = np.isclose(directions@axis,1,atol=1e-7)&(radius<=limit+1e-7)
        x = radius[valid]/limit
        matrix = np.column_stack((x*x,x**4))
        valence = at_gamma[11:14]-energies[valid,11:14]
        values.extend(np.linalg.lstsq(matrix,valence,rcond=None)[0][0]/limit**2)
    A,B,C = np.linalg.lstsq(coefficients,values,rcond=None)[0]
    mismatch = float(np.max(np.abs(coefficients @ np.array([A,B,C])-values)))

    # Project the spin-independent p curvature into the J=3/2 subspace.
    g1 = (A+2*B)/(3*CURVATURE_UNIT)
    g2 = (A-B)/(6*CURVATURE_UNIT)
    g3 = C/(6*CURVATURE_UNIT)
    return (g1,g2,g3), mismatch, float(np.ptp(at_gamma[11:14]))


def hole_dos_masses(coefficients, points):
    g1,g2,g3 = coefficients
    i = np.arange(points)+.5
    z = 1-2*i/points
    phi = i*pi*(3-sqrt(5))
    t = np.sqrt(1-z*z)
    x2, y2, z2 = (t*np.cos(phi))**2, (t*np.sin(phi))**2, z**2
    cross = x2*y2+y2*z2+z2*x2
    splitting = 2*np.sqrt(g2*g2+3*(g3*g3-g2*g2)*cross)
    directional_mass = 1/np.stack((g1-splitting, g1+splitting), axis=1)
    return np.mean(directional_mass**1.5, axis=0)**(2/3)


def thermal_times():
    # Viljanen, Appl. Sci. 10, 3774 (2020), Table 1, phonon-threshold rows.
    threshold = .035/(8.617333262e-5*300)
    low_fraction = erf(sqrt(threshold))-exp(-threshold)*sqrt(threshold)*(1.5+threshold)/gamma(2.5)
    return low_fraction, low_fraction*np.array([600,260])+(1-low_fraction)*np.array([168,60])


def main(root):
    pbe_fits, pbe_gap = pbe_electron(root)
    primary_masses = np.array([fit["0.025"]["mass_m0"] for fit in pbe_fits.values()])
    m_electronic = 1/np.mean(1/primary_masses)
    g, mismatch, splitting = scalar_p_curvature(root,.025)
    m_heavy, m_light = hole_dos_masses(g,128000)
    assert np.allclose([m_heavy,m_light], hole_dos_masses(g,64000), rtol=1e-5)
    window_checks = {}
    for limit in (.020,.025,.030):
        window_g, _, _ = scalar_p_curvature(root,limit)
        window_checks[str(limit)] = hole_dos_masses(window_g,64000).tolist()
    fraction, tau_fs = thermal_times()
    mu_e, mu_h = 1e4*1.602176634e-19*tau_fs*1e-15/(9.1093837139e-31*np.array([m_electronic,m_heavy]))
    return {
        "values": [m_electronic,m_heavy,m_light,mu_e,mu_h],
        "PBE_electron_fits": pbe_fits, "PBE_direct_gap_eV": pbe_gap,
        "PBE_p_splitting_eV": splitting, "cubic_fit_max_error_eV_A2": mismatch,
        "projected_luttinger": g, "hole_DOS_window_checks": window_checks,
        "low_energy_weight": fraction, "average_tau_fs": tau_fs.tolist(),
        "hole_population_HH_fraction": float(m_heavy**1.5/(m_heavy**1.5+m_light**1.5)),
    }


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
    print(json.dumps(main(root), indent=2))

