"""Checks for result 120 (ticket 38 of arivero/conneskk).

Run:  OPENBLAS_NUM_THREADS=1 python3 paper/doublet_orientation_exchange.py
Language: Python 3 with NumPy and SciPy. It imports the solvers of paper/ read-only and writes nothing.
Units: GeV inside, TeV^-2 in the printed coefficients. Every block ends in assertions.
"""
import os
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from itertools import product
from math import factorial, log, pi, sqrt

import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.linalg import cho_factor, cho_solve, eigh, solve

from dual_tensor_currents import WeakFit
from finite_flux_currents import neutral_pencil, radial_basis
from hopf_transverse_currents import HopfModel, fit
from tensor_trajectory import tensors
from weak_current_spectrum import spline_grid_basis, vortex

FIELDS = ["rotation", "vortex", "circle", "electric", "magnetic", "auxiliary", "five_form"]
PARITY = dict(rotation=-1, vortex=1, circle=-1, electric=-1, magnetic=-1, auxiliary=-1, five_form=-1)
TEV2 = 1e6


# ---------------------------------------------------------------- 1. anomaly polynomial (exact)
QUARK = [(+1, 3, 1, 2), (-1, 3, 4, 1), (-1, 3, -2, 1)]      # (six-dimensional chirality, colour, 6Y, N)
LEPTON = [(+1, 1, -3, 2), (-1, 1, 0, 1), (-1, 1, -6, 1)]


def anomaly(species):
    """Degree-eight part of chi Ahat ch_R e^{a x}(e^{N v}-1); keys are powers of (x, v, C, p1)."""
    out = {}
    for chi, d, a, n in species:
        for i in range(5):
            for j in range(1, 5):
                e = F(a**i, factorial(i))*F(n**j, factorial(j))
                if i + j == 4:
                    out[(i, j, 0, 0)] = out.get((i, j, 0, 0), 0) + chi*d*e
                if i + j == 2:
                    out[(i, j, 0, 1)] = out.get((i, j, 0, 1), 0) - chi*d*e*F(1, 24)
                    if d == 3:
                        out[(i, j, 1, 0)] = out.get((i, j, 1, 0), 0) - chi*e   # ch_2(3) = -C
    return {k: v for k, v in out.items() if v}


def conjugate_lift(species):
    return [(-chi, d, a, -n) for chi, d, a, n in species]


one = anomaly(QUARK + LEPTON)
assert one == {(0, 2, 1, 0): -1, (2, 2, 0, 0): -12, (0, 4, 0, 0): F(7, 3), (0, 2, 0, 1): F(-1, 6)}
integral, half = [], []
for nq, nl in product(range(4), repeat=2):
    spectrum = QUARK*(3-nq) + conjugate_lift(QUARK)*nq + LEPTON*(3-nl) + conjugate_lift(LEPTON)*nl
    c = 1 - F(nq, 2) - F(nl, 6)
    expected = {(0, 4, 0, 0): 7*c, (0, 2, 0, 1): -c/2, (0, 2, 1, 0): -(3-2*nq), (2, 2, 0, 0): -12*(3-2*nq)}
    assert anomaly(spectrum) == {k: v for k, v in expected.items() if v}
    if c.denominator == 1:
        integral.append((nq, nl))
    if (2*c).denominator == 1:
        half.append((nq, nl))
assert integral == [(0, 0), (1, 3), (2, 0), (3, 3)] and all(nl in (0, 3) for _, nl in half)
mirror = [(chi, d, a, -n) for chi, d, a, n in QUARK + LEPTON]
assert anomaly((QUARK + LEPTON)*2 + mirror) == anomaly((QUARK + LEPTON)*3)
degrees = {1 + F(3, 2)*qp - 3*(F(qp, 2) + j) for qp in (1, -1) for j in range(-5, 6)}
assert all((d - 1) % 3 == 0 for d in degrees) and -3 not in degrees
print("1. anomaly: per family (C v2, x2 v2, v4, p1 v2) = (-1, -12, 7/3, -1/6); c = 1 - nq/2 - nl/6 on all 16")
print("   assignments; integral c for (nq, nl) =", integral, "; half-integral c also has nl in {0, 3};")
print("   mirror family leaves the polynomial unchanged; lepton degrees with one Hopf unit lie in 1 + 3Z.")


# ---------------------------------------------------------------- sources and heavy kernels
def sources(grid, g, gt, ratio):
    p, f2, t = grid.p, grid.f2, grid.t
    zero = np.zeros_like(g)

    def row(**blocks):
        return np.hstack([blocks.get(f, zero) for f in FIELDS])
    out = {}
    for s, label in ((1, 1.5), (-1, .5)):
        d = grid.weights*np.sqrt(f2)*np.exp((2*label-2)*t)*p
        d = d/d.sum()
        out["g", s] = d @ row(rotation=(s/2)*g + gt/4, vortex=2*g)
        out["y", s] = d @ row(rotation=-.5*g, circle=1.5*ratio*g, auxiliary=-3*ratio*g)
    return out


def member(grid, g, gt, a, cv, aux, stiffness, model):
    ratio, electric, magnetic, hopf = model.inputs(grid, a, cv, aux)
    H, K, J, photon = neutral_pencil(grid, g, gt, stiffness, ratio, model.period, electric,
                                     magnetic_flux=magnetic, hopf=hopf)
    raw = sources(grid, g, gt, ratio)
    overlap = J[:, 1] - (raw["g", -1] + raw["y", -1])[1:]
    S = {k: v[1:] - overlap*v[0] for k, v in raw.items()}
    assert np.allclose(J[:, 0], S["g", 1] + S["y", 1], atol=1e-10)      # the neutrino column of the solver
    return dict(H=H, K=K, S=S, a=a, cv=cv, ratio=ratio, n=g.shape[1])


def heavy_deflated(m, reflection=None):
    """G^H with the Z removed: the lowest mode, or the lowest odd mode when a reflection is given."""
    H, K = m["H"], m["K"]
    s = 1/np.sqrt(np.diag(H))
    Hs, Ks = s[:, None]*H*s, s[:, None]*K*s
    vals, vecs = eigh(Hs, Ks, subset_by_index=(0, 3))
    index = 0
    if reflection is not None:
        parity = np.array([(s*v) @ K @ reflection @ (s*v) for v in vecs.T])
        index = int(np.flatnonzero(parity < -.9)[0])
    v, c = vecs[:, index], cho_factor(Hs)

    def apply(j):
        js = s*j
        js = js - Ks @ v*(v @ js)
        u = cho_solve(c, js)
        return s*(u - v*(v @ (Ks @ u)))/m["cv"]
    return apply, sqrt(vals[index])/m["a"]


def heavy_rootfree(m):
    """G^H at zero root stiffness: the hypercharge constant is the remaining null vector."""
    H, K, n, eta = m["H"], m["K"], m["n"], m["ratio"]
    null = np.zeros(H.shape[0])
    for i, f in enumerate(FIELDS):
        if f in ("circle", "auxiliary", "five_form"):
            null[i*n-1] = (1.5 if f == "auxiliary" else 1.)/eta
    assert abs(H @ null).max() < 1e-8*abs(H).max()*abs(null).max()
    s = 1/np.sqrt(np.diag(H))
    kn = s*(K @ null)
    border = kn/np.linalg.norm(kn)
    M = np.block([[s[:, None]*H*s, border[:, None]], [border[None, :], np.zeros((1, 1))]])

    def apply(j):
        js = s*j - kn*(null @ j)/(null @ K @ null)
        return s*solve(M, np.r_[js, 0.])[:-1]/m["cv"]
    return apply


def forms(m, G):
    S = m["S"]
    gs, gd = S["g", 1] + S["g", -1], S["g", 1] - S["g", -1]
    ys, yd = S["y", 1] + S["y", -1], S["y", 1] - S["y", -1]
    q = lambda x, y: x @ G(y)
    out = dict(V=q(gs, gs), A1=q(yd, yd), T=q(gd, gd), A0=q(ys, ys), even=q(gs, yd), odd=q(gd, ys))
    scale = max(out["V"], out["T"], out["A0"], out["A1"])
    assert max(abs(q(gs, gd)), abs(q(gs, ys)), abs(q(yd, gd)), abs(q(yd, ys))) < 1e-6*scale   # parity selection
    assert min(out["V"], out["A1"], out["T"], out["A0"]) > 0
    return out


def ratios(c):
    return -(c["A1"] + c["T"])/(c["A0"] + c["V"]), (c["A1"] - c["T"])/(c["A0"] - c["V"])


def matrices(c):
    """C_ab for the common lift I and the conjugate lift II, rows and columns (nu, e)."""
    out = {}
    for name, sign in (("I", 1), ("II", -1)):
        ss, dd, sd = c["A0"] + sign*c["V"], c["T"] + sign*c["A1"], c["odd"] + sign*c["even"]
        out[name] = np.array([[ss + dd + 2*sd, ss - dd], [ss - dd, ss + dd - 2*sd]])/4
    return out


# ---------------------------------------------------------------- 2. closed forms at restoration
model = HopfModel()
point = fit(WeakFit(degree=8), model)
cv, area = point["cv"], point["weak_area"]
Delta = 8*pi/area
IE, IC, fS2 = 3*model.i3, point["auxiliary_inverse_norm"], model.lock_scale**2
lamF, IY = 8*cv/IE, (2*IE + 2.25*IC)/36
qT = 2*pi*model.tensor_coefficient
gg = Delta/(64*pi**2*cv)                       # gamma_e gamma_m = 1/(32 pi^2 CV r^2)
ge2, gm2 = gg*qT, gg/qT
nu = 2 + ge2 + 25*gm2
IW = 4*cv*nu/(3*Delta)
omega = 2*((ge2 + 55*gm2 - 1)**2 + 9*ge2 + 225*gm2)/nu


def closed(fS2=fS2):
    A0 = IE/(36*IY**2*lamF) + (8*IE + 3*IC)**2/(2304*IY**2*fS2)
    kappa = 9/(4*IE) + 9/IC - 1/(4*IY)
    s1, s2 = 2*lamF + fS2*(9/IE + 4/IC), 144*lamF*fS2*IY/(IE*IC)
    pih = (kappa*Delta + s2*A0/4)/(Delta**2 + s1*Delta + s2)
    return dict(V=4*nu/(3*IW*Delta*(ge2 + 49*gm2)), A1=1/(3*IY*Delta) + 4*pih/3, T=omega/(18*IW*Delta), A0=A0,
                even=0., odd=0.)


# the pseudo-inverse of the rows of 92.2 and the spectral function of the abelian triple
ge, gm = sqrt(ge2), sqrt(gm2)
R = np.array([[1, 1, 0, 0], [0, ge, 1, 0], [2*gm, 7*gm, 0, 1.]])
Jw = np.array([1/3, -2/3, 0, 0])
assert abs(Jw @ np.linalg.pinv(R.T @ R) @ Jw - omega/(18*nu)) < 1e-14
Kab, jab = np.diag([IE, IC, IE]), np.array([1.5, -3., 0.])
Hab = IE*lamF*np.outer([1, 0, -1], [1, 0, -1]) + fS2*np.outer([3, -2, 0], [3, -2, 0])
cf = closed()
assert abs(4*jab @ solve(Hab + Delta*Kab, jab)/3 - cf["A1"]) < 1e-12*cf["A1"]
for eps in (1e-9, 1e-12):
    grid, _, g, gt, _ = radial_basis(-log(eps), 12)
    m = member(grid, g, gt, sqrt(area/(2*pi*(grid.weights @ grid.f2))), cv, IC, 0., model)
    c = forms(m, heavy_rootfree(m))
    assert all(abs(c[k]/cf[k] - 1) < 2e-6 for k in ("V", "A1", "T", "A0"))
ra0, rb0 = ratios(cf)
print("2. restoration, closed forms (TeV^-2): V0 %.6f  A1 %.6f (partner %.6f)  T1 %.6f  A0 %.6f"
      % (cf["V"]*TEV2, cf["A1"]*TEV2, TEV2/(3*IY*Delta), cf["T"]*TEV2, cf["A0"]*TEV2))
print("   I_W %.5f  I_Y %.5f  sqrt(Delta) %.4f TeV  omega %.6f; full pencil at eps = 1e-12 agrees to 2e-6"
      % (IW, IY, sqrt(Delta)/1e3, omega))
print("   R_13: common lift %.6f, conjugate lift %.6f; criterion I_W/I_Y = %.4f against omega/6 = %.4f"
      % (ra0, rb0, IW/IY, omega/6))
low = closed(fS2=1500.**2)
assert ra0 < 0 and rb0 < 0 and ratios(low)[1] > 0 and ratios(low)[0] < 0
print("   same member with f_S = 1.5 TeV: common %.4f, conjugate %+.4f (sign change of A0 - V0)" % ratios(low))


# ---------------------------------------------------------------- 3. the finite member of 97
grid, _, g, gt, _ = radial_basis(-log(point["epsilon"]), 12)
m = member(grid, g, gt, sqrt(area/(2*pi*(grid.weights @ grid.f2))), cv, IC, point["stiffness"], model)
theta = np.concatenate([PARITY[f]*(-1.)**np.arange(m["n"]) for f in FIELDS])[1:]
assert np.allclose(theta[:, None]*m["H"]*theta, m["H"], atol=1e-9*abs(m["H"]).max())
assert np.allclose(theta[:, None]*m["K"]*theta, m["K"], atol=1e-9*abs(m["K"]).max())
S = m["S"]
assert np.allclose(theta*S["g", 1], S["g", -1], atol=1e-10) and np.allclose(theta*S["y", 1], -S["y", -1], atol=1e-10)
G, mz = heavy_deflated(m, np.diag(theta))
c97 = forms(m, G)
ra, rb = ratios(c97)
fermi = 2*sqrt(2)*point["fermi"]
print("3. member of 97 (eps %.3e, M_Z %.3f GeV), full pencil: V %.6f  A1 %.6f  T %.6f  A0 %.6f"
      % (point["epsilon"], mz, c97["V"]*TEV2, c97["A1"]*TEV2, c97["T"]*TEV2, c97["A0"]*TEV2))
for name, C in matrices(c97).items():
    print("   lift %-2s: C_nn %+.6f  C_ne %+.6f  C_ee %+.6f TeV^-2;  in units 2 sqrt2 G_F: %+.5f %+.5f %+.5f"
          % (name, C[0, 0]*TEV2, C[0, 1]*TEV2, C[1, 1]*TEV2, C[0, 0]/fermi, C[0, 1]/fermi, C[1, 1]/fermi))
print("   R_13: common %.6f, conjugate %.6f; reflection symmetry of H, K and of the sources holds" % (ra, rb))
assert ra < 0 and abs(ra - ra0) < 1e-4 and abs(rb - rb0) < 1e-4


# ---------------------------------------------------------------- 4. the collapse limit
def reduced(grid, g, gt, shape):
    """nu_0 and tau_1 from the two-field form H_b[U, z] with the period constraints and the tensor projection."""
    p, f2, t, ut, w = grid.p, grid.f2, grid.t, grid.ut, grid.weights
    Db = w @ f2
    mu, Ap, fs, Rc = -ut/4, (1-p)*f2/4, (1-p)*ut/2, (p*ut**2 + (1-p)**2*f2)/2
    Phim = -7*f2 + 4*(p*(2-p) + (1-p)**2*f2/2)
    gU, gUt = g[:, 1:], gt[:, 1:]
    rows = lambda a, b: np.hstack([a, b])
    H = np.zeros((gU.shape[1] + g.shape[1],)*2)
    for weight, r in ((w*f2/Db, rows(gUt, 0*g)), (16*w/Db, rows(mu[:, None]*gUt, gt)), (16*w*f2*p/Db, rows(0*gU, g))):
        rr = np.sqrt(weight)[:, None]*r
        H += rr.T @ rr
    src = {}
    for s, label in ((1, 1.5), (-1, .5)):
        d = w*np.sqrt(f2)*np.exp((2*label-2)*t)*p
        src[s] = (d/d.sum()) @ rows((s/2)*gU + gUt/4, 2*g)
    s_plus, d_minus = src[1] + src[-1], src[1] - src[-1]
    z_row, ell_row = rows(mu[:, None]*gU, g), rows(-fs[:, None]*gU - gUt/2, 0*g)
    period_e, period_r = (w*Ap) @ z_row, (w*Rc) @ ell_row
    tf = np.linspace(0, abs(t).max()*1.0001, 40001)
    pf, _, f2f, _ = vortex(tf, shape, max(22.0, tf.max() + 1))
    Phif = -7*f2f + 4*(pf*(2-pf) + (1-pf)**2*f2f/2)
    Psi2 = np.sign(t)*np.interp(abs(t), tf, cumulative_trapezoid(Phif, tf, initial=0))
    F2 = np.sign(t)*np.interp(abs(t), tf, cumulative_trapezoid(f2f, tf, initial=0))
    kappa = qT**2*((w*F2*Ap) @ z_row) - (w*Psi2) @ (7*Ap[:, None]*z_row - Rc[:, None]*ell_row/2)
    kappa_w = qT**2*(w @ (F2*Ap*mu)) - w @ (Psi2*(7*Ap*mu + Rc*fs/2))
    assert abs(kappa_w/((qT**2*(w @ f2**2) + w @ Phim**2)/16) - 1) < 1e-6      # the tensor norm of the photon
    sc = 1/np.sqrt(np.diag(H))
    Hs = sc[:, None]*H*sc
    dt = d_minus - kappa/kappa_w
    tau1 = dt @ (sc*solve(Hs, sc*dt, assume_a="pos"))
    C = np.vstack([period_e, period_r])*sc
    C = C/np.linalg.norm(C, axis=1)[:, None]
    M = np.block([[Hs, C.T], [C, np.zeros((2, 2))]])
    nu0 = s_plus @ (sc*solve(M, np.r_[sc*s_plus, 0, 0])[:-2])
    return nu0, tau1


def path(grid, meridian, shrink, stiffness_on=True):
    """Radii on the path of 93 and 97: fixed meridian times shrink, fixed I_3, I_Q, Z_6, f_S."""
    a = shrink*point["meridian"]/meridian
    rb = (area/(2*pi*a**2*(grid.weights @ grid.f2)))**(1/7)
    cvm = cv/rb**2
    cost, _ = tensors(grid, model.tensor_coefficient)
    weak = cvm*a**2*(grid.average @ (grid.f2*(grid.f2 + grid.ut**2)))
    aux = (point["photon_norm"] - cost - weak - 6*model.i3/36)*16
    return a, cvm, aux, (point["stiffness"]/rb**2 if stiffness_on else 0.), point["photon_norm"] - cost


assert abs(reduced(*radial_basis(30., 16)[:1], *radial_basis(30., 16)[2:4], 30.)[1]
           - (qT**2 + 55)**2/(12*(qT**2 + 25)**2)) < 1e-5                     # round value of tau_1
grid, _, g, gt, mer = radial_basis(1., 20)
nu0, tau1 = reduced(grid, g, gt, 1.)
a, cvm, aux, _, _ = path(grid, mer, .003, stiffness_on=False)
m = member(grid, g, gt, a, cvm, aux, 0., model)
c = forms(m, heavy_rootfree(m))
IYm = (2*IE + 2.25*aux)/36
A0_closed = IE**2/(288*IYm**2*cvm) + (8*IE + 3*aux)**2/(2304*IYm**2*fS2)
assert abs(cvm*c["T"]/tau1 - 1) < 1e-4 and abs(cvm*c["V"]/nu0 - 1) < 5e-3 and abs(c["A0"]/A0_closed - 1) < 1e-6
assert cvm*c["A1"] < 1e-6
print("4. collapse at b = 1: reduced nu_0 %.6f, tau_1 %.6f; full root-free pencil at a/a_path = 0.003:"
      % (nu0, tau1))
print("   CV V %.6f, CV T %.6f, CV A1 %.1e, A0 equal to its closed form to 1e-6" % (cvm*c["V"], cvm*c["T"], cvm*c["A1"]))
alpha0 = IE**2/(288*path(grid, mer, 1.)[4]**2)
print("   limits at b = 1: alpha_0 %.3e, R_13 common %.2f, conjugate %+.2f" % (alpha0, -tau1/(nu0 + alpha0), tau1/(nu0 - alpha0)))
grid, basis, g, gt = spline_grid_basis(.001, .125, 25.)
g = np.column_stack([np.ones(len(g)), g[:, 1:]])
gt = np.column_stack([np.zeros(len(gt)), gt[:, 1:]])
nu0, tau1 = reduced(grid, g, gt, .001)
mer = grid.weights @ np.sqrt(grid.f2)
a, cvm, aux, stiff, IYn = path(grid, mer, 1.)
alpha0 = IE**2/(288*IYn**2)
print("   limits at b = 0.001: nu_0 %.6f, tau_1 %.6f, alpha_0 %.3e, R_13 common %.3f, conjugate %+.3f"
      % (nu0, tau1, alpha0, -tau1/(nu0 + alpha0), tau1/(nu0 - alpha0)))
assert nu0 > alpha0 > 0


# ---------------------------------------------------------------- 5. members between the endpoints
n = g.shape[1]
P = np.zeros((n, n))
P[0, 0] = 1
for i in range(1, n-1):
    P[n-1-i, i] = 1
P[0, n-1], P[1:, n-1] = 1, -1
reflection = np.kron(np.diag([PARITY[f] for f in FIELDS]), P)[1:, 1:]
m = member(grid, g, gt, a, cvm, aux, stiff, model)
assert np.allclose(reflection.T @ m["H"] @ reflection, m["H"], atol=1e-9*abs(m["H"]).max())
G, mz = heavy_deflated(m, reflection)
neck = forms(m, G)
print("5. neck b = 0.001 at the fixed meridian (M_Z %.0f GeV): CV(V, A1, T, A0) = %.4f %.4f %.4f %.4f;"
      % (mz, *(cvm*neck[k] for k in ("V", "A1", "T", "A0"))))
print("   R_13 common %.5f, conjugate %+.5f" % ratios(neck))
table = [("b = 0.001", ratios(neck))]
for shape, degree in ((1., 20), (.1, 30)):
    grid, _, g, gt, mer = radial_basis(shape, degree)
    a, cvm, aux, stiff, _ = path(grid, mer, 1.)
    m = member(grid, g, gt, a, cvm, aux, stiff, model)
    table.append(("b = %g" % shape, ratios(forms(m, heavy_deflated(m)[0]))))
print("   " + ";  ".join("%s: %.5f, %+.5f" % (label, x, y) for label, (x, y) in table[1:]))
assert all(x < 0 for _, (x, _) in table) and table[1][1][1] < 0 < table[2][1][1] and table[0][1][1] > 0
print("all checks passed")
