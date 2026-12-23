#!/usr/bin/env python3
"""Checks of results/126_thresholds_and_a_field_for_the_lepton_matrix.md (ticket 37).

Run: OPENBLAS_NUM_THREADS=1 python3 paper/lepton_tower_thresholds.py     (NumPy and SciPy, three seconds)

Blocks
 1  colour singlets in the tower of a member
 2  forms on C^2: the levels f psi_p, the ratios 1, 1/2, 0 of the root vertex
 3  the matrix F = 1 - eta |p-q|: determinant, symmetry, democratic case, free u and v
 4  size of one mode and number of modes
 5  X as a field: stationary points as an interpolation, sign of the phase curvature
 6  one example with the full Hessian in the eighteen real components of X
"""
from itertools import product
import numpy as np
from scipy.integrate import quad

rng = np.random.default_rng(374)
OK = []


def check(name, cond):
    assert cond, name
    OK.append(name)


# ---------------------------------------------------------------- 1. singlets in the towers
# Irreducible homogeneous bundles E(a,b) on the projective plane: O(k) = (k,0), Omega^1 = (-2,1).
FORM = {0: [(0, 0)], 1: [(-2, 1)], 2: [(-3, 0)]}


def tensor(u, v):
    (a1, b1), (a2, b2) = u, v
    if b1 == 0 or b2 == 0:
        return [(a1 + a2, b1 + b2)]
    return [(a1 + a2, 2), (a1 + a2 + 1, 0)]


def parts(p, q):
    """Irreducible parts of Lambda^(p,q) = Omega^p x Omega^(2-q)(3)."""
    return [w for u in FORM[p] for v in FORM[2 - q] for w in tensor(u, (v[0] + 3, v[1]))]


# sections of a homogeneous bundle contain a colour singlet once for each trivial summand (Frobenius)
singlets = {(p, q): parts(p, q).count((0, 0)) for p, q in product(range(3), repeat=2)}
check("one singlet in Lambda^(p,p), none elsewhere", all(singlets[(p, q)] == (p == q) for p, q in singlets))

# ---------------------------------------------------------------- 2. forms on C^2
# Fermionic Fock space on the four one-forms dz1, dz2, dzb1, dzb2 (orthonormal).
def creators(n=4):
    I2, sz, sp = np.eye(2), np.diag([1., -1.]), np.array([[0., 0.], [1., 0.]])
    ops = []
    for i in range(n):
        m = np.array([[1.]])
        for j in range(n):
            m = np.kron(m, sz if j < i else (sp if j == i else I2))
        ops.append(m)
    return ops


cz1, cz2, cb1, cb2 = creators()
vac = np.zeros(16)
vac[0] = 1
Lop = 1j * (cz1 @ cb1 + cz2 @ cb2)                 # wedge with the Kaehler form, |omega|^2 = 2
Ld = Lop.conj().T
psi = [vac, Lop @ vac, Lop @ Lop @ vac]
psi = [x / np.linalg.norm(x) for x in psi]
check("L is sqrt2 times the shift on the zero modes",
      np.allclose([abs(psi[1].conj() @ Lop @ psi[0]), abs(psi[2].conj() @ Lop @ psi[1]),
                   abs(psi[2].conj() @ Lop @ Lop @ psi[0])], [2 ** .5, 2 ** .5, 2]))


def word(p, q):
    """Minimal word for the entry (p,q)."""
    W = np.eye(16, dtype=complex)
    for _ in range(abs(p - q)):
        W = (Lop if p > q else Ld) @ W
    return W


rho = np.zeros((3, 3))
for trial in range(5):
    bvec = rng.normal(size=2) + 1j * rng.normal(size=2)          # dbar f = beta f for a plane wave f
    eps_b = bvec[0] * cb1 + bvec[1] * cb2
    D = eps_b + eps_b.conj().T                                   # dbar + its adjoint on the level of f
    k2 = np.vdot(bvec, bvec).real
    check("D^2 is the eigenvalue of f on every form", np.allclose(D @ D, k2 * np.eye(16)))
    check("D^2 commutes with L", np.allclose(D @ D @ Lop, Lop @ D @ D))
    for p, q in product(range(3), repeat=2):
        W = word(p, q)
        same = psi[p].conj() @ W @ psi[q]
        opp = (D @ psi[p]).conj() @ W @ (D @ psi[q]) / k2
        r = (opp / same)
        check("ratio of the two chirality parts is real", abs(r.imag) < 1e-12)
        rho[p, q] = r.real
    check("ratios 1, 1/2, 0 by |p-q|", np.allclose(rho, 1 - np.abs(np.subtract.outer(range(3), range(3))) / 2))
# another word for the same entry changes the ratio: L^dagger L on the entry (0,0)
alt = ((D @ psi[0]).conj() @ Ld @ Lop @ (D @ psi[0]) / k2) / (psi[0].conj() @ Ld @ Lop @ psi[0])
check("the word L^dagger L on (0,0) gives 1/2", abs(alt - 0.5) < 1e-12)
# internal Clifford identity behind it: gamma^m w gamma_m = (-1)^k (4 - 2k) w for k Dirac matrices
gam = []
for c in (cb1, cb2):                                            # real and imaginary parts of the two creators
    gam += [c + c.T, 1j * (c - c.T)]
for k, w in enumerate((np.eye(16), gam[0], gam[0] @ gam[2])):
    check("Clifford identity", np.allclose(sum(g @ w @ g for g in gam), (-1) ** k * (4 - 2 * k) * w))

# ---------------------------------------------------------------- 3. the matrix F
J = np.ones((3, 3))
D1 = np.abs(np.subtract.outer(range(3), range(3))).astype(float)


def Fmat(eta):
    return J - eta * D1


for eta in (0.05, 0.088, 0.25, 0.4):
    F = Fmat(eta)
    check("det F = 4 eta^2 (1 - eta)", abs(np.linalg.det(F) - 4 * eta ** 2 * (1 - eta)) < 1e-12)
    check("F is centrosymmetric", np.allclose(F, F[::-1, ::-1]))
    check("rows 0 and 2 differ, rank three", not np.allclose(F[0], F[2]) and np.linalg.matrix_rank(F) == 3)
ev = np.sort(np.abs(np.linalg.eigvalsh(Fmat(1e-4))))
check("democratic tree: light masses 2 eta/3 and 2 eta", np.allclose(ev[:2] / 1e-4, [2 / 3, 2], rtol=1e-3))
from scipy.optimize import brentq


def demo_ratios(eta):
    e = np.sort(np.abs(np.linalg.eigvalsh(Fmat(eta))))
    return e[1] / e[2], e[0] / e[1]


ETA_DEMO = brentq(lambda x: demo_ratios(x)[0] - 101.766 / 1728.56, 0.01, 0.3)
demo = demo_ratios(ETA_DEMO)
check("democratic tree: eta = 0.082 for m_mu/m_tau, then m_e/m_mu = 0.33",
      abs(ETA_DEMO - 0.082) < 0.001 and abs(demo[1] - 0.33) < 0.01)
# other sign of the odd entries: light masses in the ratio 3/5
Malt = np.array([[0, 1.5, 1], [1.5, 0, 1.5], [1, 1.5, 0]])
evalt = np.sort(np.abs(np.linalg.eigvalsh(J - 1e-4 * Malt)))
check("other sign of the odd words: ratio 3/5", abs(evalt[0] / evalt[1] - 0.6) < 1e-3)

# free u and v: the bound m2/m3 <= eta/(1-eta), and the measured ratios above it
TARGET = np.array([101.766 / 1728.56, 0.48307 / 101.766])       # m_mu/m_tau, m_e/m_mu at M_Z


def ratios(u, v, eta):
    s = np.linalg.svd(np.outer(u, v) * Fmat(eta), compute_uv=False)
    return np.array([s[1] / s[0], s[2] / s[1]])


for eta in (0.03, 0.0556, 0.1, 0.25, -0.1):       # the sign of eta is the sign of the loop
    top = ratios([1, 0, 1], [1, 0, 1], eta)[0]
    check("u = v = (1,0,1) gives |eta|/(1-eta)", abs(top - abs(eta) / (1 - eta)) < 1e-12)
    worst = 0.0
    for trial in range(4000):
        u = rng.normal(size=3) * np.exp(rng.normal(size=3)) + 1j * rng.normal(size=3)
        v = rng.normal(size=3) * np.exp(rng.normal(size=3)) + 1j * rng.normal(size=3)
        worst = max(worst, ratios(u, v, eta)[0])
    check("random u, v stay below |eta|/(1-eta)", worst <= abs(eta) / (1 - eta) + 1e-12)
ETA_MIN = TARGET[0] / (1 + TARGET[0])
check("lower bound eta >= 0.0556 from m_mu/m_tau", abs(ETA_MIN - 0.0556) < 1e-4)
check("for negative eta: eta <= -0.0626", abs(TARGET[0] / (1 - TARGET[0]) - 0.0626) < 1e-4)
from scipy.optimize import fsolve
reached = {}
for eta in (0.07, 0.25):
    g = lambda y: np.log(ratios([1, y[0], y[1]], [1, y[0], y[1]], eta) / TARGET)
    y = fsolve(g, [0.05, 1.0], xtol=1e-12)
    reached[eta] = y
    check("measured ratios reached above the bound", np.abs(g(y)).max() < 1e-9)

# ---------------------------------------------------------------- 4. size
g1sq = 4 * np.pi / 127.95 / (1 - 0.2312)            # hypercharge coupling squared at M_Z
per_mode = g1sq * 0.5 / (16 * np.pi ** 2)           # Y_L Y_e = 1/2
loop_B = quad(lambda x: x / (x + 1) ** 3, 0, np.inf)[0]         # equal fermion and boson mass
check("one mode: finite part 1/2", abs(loop_B - 0.5) < 1e-10)
modes = np.cumsum([(k + 1) ** 3 for k in range(8)])  # scalar harmonics (k,k) of the projective plane
check("about 200 modes for eta = 0.082", modes[4] == 225 and abs(ETA_DEMO / per_mode - 202) < 6)

# ---------------------------------------------------------------- 5. X as a field
def In(n, t):
    f = lambda x: x ** 3 / (np.sinh(x) ** 2 + t) ** n
    pts = [min(1.0, 3 * np.sqrt(t)), 1.0] if t < 0.1 else [1.0]
    return quad(f, 0, 30, points=pts, limit=400, epsabs=1e-13, epsrel=1e-12)[0]


def Ffun(t):
    return quad(lambda x: x ** 3 * np.log1p(t / np.sinh(x) ** 2), 0, 40, points=[1.0], limit=400,
                epsabs=1e-13, epsrel=1e-12)[0]


def H(s):
    """H = -v'(s) for v = -F(s/(1+s)): the loop of 118.5.2 in units of C/l^4."""
    t = s / (1 + s)
    return In(1, t) * (1 - t) ** 2


def Hpp(s):
    t = s / (1 + s)
    F1, F2, F3 = In(1, t), -In(2, t), 2 * In(3, t)
    return (1 - t) ** 4 * ((1 - t) ** 2 * F3 - 6 * (1 - t) * F2 + 6 * F1)


check("F'(0) = 3 zeta(3)/2", abs(In(1, 0.0) - 1.5 * 1.2020569031595942) < 1e-8)
for s in (1e-6, 1e-3, 0.1, 1.0, 10.0, 100.0):
    fd = (H(s * 1.001) - 2 * H(s) + H(s * 0.999)) / (s * 0.001) ** 2
    check("H'' from the three positive terms", Hpp(s) > 0 and abs(fd / Hpp(s) - 1) < 2e-2)
check("small s: H'' = 1/(2s)", abs(Hpp(1e-8) * 2e-8 - 1) < 0.01)


def solve_stationary(s, a=1.0):
    """A, b, c' with A s_k + 2 b s_k^2 + c' sqrt(P) = s_k H(s_k)."""
    s = np.asarray(s, float)
    rootP = np.sqrt(np.prod(s))
    M = np.column_stack([s, 2 * s ** 2, np.full(3, rootP)])
    A, b, cc = np.linalg.solve(M, s * np.array([H(x) for x in s]))
    return A, b, cc, rootP


def divided(fun, nodes):
    nodes = list(nodes)
    if len(nodes) == 1:
        return fun(nodes[0])
    return (divided(fun, nodes[1:]) - divided(fun, nodes[:-1])) / (nodes[-1] - nodes[0])


for trial in range(25):
    s = np.sort(np.exp(rng.uniform(-6, 3, size=3)))
    if min(np.diff(np.log(s))) < 0.3:
        continue
    A, b, cc, rootP = solve_stationary(s)
    dd = divided(H, s)
    check("c cos(phi) = sqrt(P) H[s1,s2,s3]", abs(cc / (rootP * dd) - 1) < 1e-5)
    check("c cos(phi) > 0: maximum in the phase of the determinant", cc > 0)
# a boson loop has the other sign: the same triples would then be minima in the phase
check("sign is that of a fermion loop", divided(lambda x: -H(x), [0.1, 0.5, 2.0]) < 0)
# local wall term -K ln(1+s) with K > 0 has the same sign
check("local wall term of the same sign", divided(lambda x: 1 / (1 + x), [0.1, 0.5, 2.0]) > 0)
# c = 0 and one vanishing value: curvature 2 G(0) = -2 s2 s3 H[0,s2,s3] < 0
check("c = 0: a vanishing singular value is unstable", divided(H, [0.0, 0.3, 1.2]) > 0)

# ---------------------------------------------------------------- 6. full Hessian of one example
sig0 = np.array([0.35, 0.8, 1.6])
s0 = sig0 ** 2
a0 = 1.0
A0, b0, c0, rootP0 = solve_stationary(s0, a0)
mu2 = 2 * a0 * s0.sum() - A0


def V(xr):
    X = (xr[:9] + 1j * xr[9:]).reshape(3, 3)
    sv = np.linalg.svd(X, compute_uv=False)
    s = sv ** 2
    loop = -sum(Ffun(x / (1 + x)) for x in s)
    return float(-mu2 * s.sum() + b0 * (s ** 2).sum() + a0 * s.sum() ** 2 + loop + 2 * c0 * np.linalg.det(X).real)


x0 = np.concatenate([np.diag(sig0).ravel(), np.zeros(9)])
hstep = 2e-3
E = np.eye(18) * hstep
V0 = V(x0)
grad = np.array([(V(x0 + E[i]) - V(x0 - E[i])) / (2 * hstep) for i in range(18)])
ganal = [2 * sig0[k] * (-mu2 + 2 * b0 * s0[k] - H(s0[k])) + 4 * a0 * s0.sum() * sig0[k]
         + 2 * c0 * rootP0 / sig0[k] for k in range(3)]
check("stationary point with three different singular values",
      np.abs(ganal).max() < 1e-12 and np.abs(grad).max() < 1e-4)      # finite differences: error of order hstep^2
Hs = np.zeros((18, 18))
Vp = [V(x0 + E[i]) for i in range(18)]
Vm = [V(x0 - E[i]) for i in range(18)]
for i in range(18):
    Hs[i, i] = (Vp[i] - 2 * V0 + Vm[i]) / hstep ** 2
    for j in range(i):
        Hs[i, j] = Hs[j, i] = (V(x0 + E[i] + E[j]) - V(x0 + E[i] - E[j]) - V(x0 - E[i] + E[j])
                               + V(x0 - E[i] - E[j])) / (4 * hstep ** 2)
evH = np.sort(np.linalg.eigvalsh(Hs))
flat = int(np.sum(np.abs(evH) < 2e-3))
phase = np.concatenate([np.zeros(9), np.diag(sig0).ravel()])     # i X0: the phase of the determinant
curv = phase @ Hs @ phase / 9                                    # second derivative in phi, X = X0 exp(i phi/3)
check("fourteen flat directions of the family groups", flat == 14)
check("phase curvature = -2 c sqrt(P) < 0", c0 > 0 and abs(curv / (-2 * c0 * rootP0) - 1) < 1e-2)
check("the point is a saddle", evH[0] < -1e-2)

# ---------------------------------------------------------------- report
print(f"all {len(OK)} checks pass")
print("ratio of the opposite-chirality element of the root vertex to the zero-mode element:")
print(np.array2string(rho, precision=3))
print(f"democratic tree, eta = {ETA_DEMO:.4f}: m_mu/m_tau = {demo[0]:.4f}, m_e/m_mu = {demo[1]:.3f} (measured 0.0589, 0.0048)")
print(f"bound m_mu/m_tau <= eta/(1-eta): eta >= {ETA_MIN:.4f}, that is {ETA_MIN / per_mode:.0f} modes")
for eta, y in reached.items():
    print(f"eta = {eta}: measured ratios reached with u = v = (1, {y[0]:.4g}, {y[1]:.4g})")
print(f"one mode adds {per_mode:.2e} to eta ({ETA_DEMO / per_mode:.0f} modes for the democratic value); harmonics up to level 4: {modes[4]} modes")
print(f"example: sigma = {sig0}, c cos(phi) = {c0:.4f}, lowest Hessian eigenvalues {np.round(evH[:3], 4)}, flat {flat}")
