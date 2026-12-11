"""Pole-subtracted moments of two doublet currents (issue 36). Run from paper/."""
from math import atanh, log, pi, sqrt

import numpy as np
from scipy.linalg import eigh, solve, solve_banded

from dual_tensor_currents import WeakFit
from finite_flux_currents import neutral_pencil, radial_basis
from hopf_transverse_currents import HopfModel, fit
from hopf_restored_currents import restored_forms
from weak_current_spectrum import charged_pencil

DIFFERENCE = np.array([1., -1.])


def gradient_ratio(beta, size=48):
    """Solve the order-one spherical harmonic chain in an orthonormal basis."""
    l = np.arange(1, size+1)
    d = l*(l+1)
    b = -.5*beta*(d[1:]+d[:-1]-2)*np.sqrt((l[1:]**2-1)/(4*l[1:]**2-1))
    band = np.vstack((np.r_[0., b], d, np.r_[b, 0.]))
    return 2*solve_banded((1,1),band,np.eye(size)[0])[0]/sqrt(1-beta**2)


def moments(mass, metric, probes, scale, cv, gap):
    vals, vecs = eigh(mass,metric)
    energy2 = vals/scale**2
    legs = probes.T@vecs/(scale*sqrt(cv))
    # Exactly one light pole per pencil after the photon has been removed.
    assert 0 < energy2[0] < .005*gap < energy2[1]
    result = []
    for order in (1,2):
        weighted = legs[:, 1:]/energy2[1:]**order
        matrix = weighted@legs[:, 1:].T
        total = DIFFERENCE@matrix@DIFFERENCE
        separate = np.sum((DIFFERENCE@legs[:, 1:])**2/energy2[1:]**order)
        assert np.isclose(total,separate,rtol=1.e-10,atol=1.e-34)
        result.append(total)
    residue = (DIFFERENCE@legs[:, 0])**2
    return np.array(result), residue/energy2[0], np.sqrt(energy2[:2])


def contact(point, model, degree, eps, beta):
    grid, stream, scalar, deriv, _ = radial_basis(-log(eps),degree)
    scale = sqrt(point["weak_area"]/(2*pi*(grid.weights@grid.f2)))
    cv = point["cv"]
    delta = 8*pi/point["weak_area"]
    ratio, flux, magnetic, hopf = model.inputs(grid,scale,cv,point["auxiliary_inverse_norm"])
    common = dict(stiffness=point["stiffness"], circle_ratio=ratio, period=model.period,
                  flux=flux, magnetic_flux=magnetic, hopf=hopf, root_bias=.5*atanh(beta))
    cm, ck, cj, _ = charged_pencil(grid,stream,**common)
    nm, nk, nj, photon = neutral_pencil(grid,scalar,deriv,**common)
    assert photon > 0
    # In order (quark, lepton). The omitted electromagnetic residues on these
    # two neutral legs have equal charge 1/2, so vanish in their difference.
    ql = np.column_stack((nj[:,4]-nj[:,5], nj[:,0]-nj[:,1]))/2
    charged = cj[:,[1,0]]/sqrt(2)
    c, cw, cedges = moments(cm,ck,charged,scale,cv,delta)
    n, nz, nedges = moments(nm,nk,ql,scale,cv,delta)
    diff = c-n
    return diff[0], delta*diff[1]/diff[0], cw-nz, cedges, nedges


def main():
    model = HopfModel()
    point = fit(WeakFit(degree=8),model)
    delta = 8*pi/point["weak_area"]
    H,K = restored_forms(point,model)
    A = H+delta*K
    u = solve(A,[1.,2.,0.])
    slope = 2*delta*solve(A,K@u)[0]/u[0]
    ratio = gradient_ratio(.6)
    assert abs(ratio-gradient_ratio(.6,24))<1e-10
    q=2*pi*model.tensor_coefficient
    iw=8*point["cv"]/(3*delta)+(q+25/q)/(48*pi**2)
    print("Predicted slope, bias ratio, D0/MW^2 in GeV^-4",slope,ratio,6*iw*u[0]**2)
    for degree in (8,12):
        for eps in (point["epsilon"],1.e-8,1.e-10):
            base,der,light,charged,neutral=contact(point,model,degree,eps,0.)
            biased = [contact(point,model,degree,eps,b) for b in (.6,-.6)]
            signed = [v[0]/base for v in biased]
            leaked = [v[2]/v[0] for v in biased]
            print(f"degree {degree} eps {eps:.7g} D0 {base:.10g} slope {der:.8f} "
                  f"bias +/- {signed[0]:.8f} {signed[1]:.8f} light/D0 {light/base:.7g} "
                  f"D0/MW^2 {base/charged[0]**2:.8g}")
            print("  first masses, charged / neutral (GeV)",charged,neutral)
            print("  removed light contribution / heavy difference at bias +/-0.6", leaked)
            if eps==1.e-10:
                assert abs(der/slope-1)<.003
                assert max(abs(value/ratio-1) for value in signed)<.003


if __name__=="__main__":
    main()
