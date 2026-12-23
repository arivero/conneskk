#!/usr/bin/env python3
"""Checks of results/125_lock_units_of_the_lepton_members.md (ticket 37).

Run: OPENBLAS_NUM_THREADS=1 python3 paper/lepton_lock_units.py     (NumPy only, one second)

Blocks
 1  Bott's theorem on the projective plane, cross-checked with the Euler sequence
 2  realizations of the three colour-singlet members by form indices: lock units
 3  charges, hypercharge, parity rule; pre-lock weak anomaly
 4  the link monomial: brute-force search over powers of S, H+, H-, Phi
 5  texture: exponents, orders of the singular values, the invariant M^3/(A^3 D)
 6  data at M_Z and the common epsilon
 7  quarks: the three bundles of the colour triplet, their units, the mixing
 8  axial units of the mass eigenstates; the shift of the Z vertex and the LEP and SLD couplings
    (uses paper/hopf_charge_match.py, the program of 94.4)
 9  rank statements for the loops: redefinitions, member rotations, phases alone
"""
from fractions import Fraction as F
from itertools import product
import numpy as np

rng = np.random.default_rng(37)
OK = []


def check(name, cond):
    assert cond, name
    OK.append(name)


# ---------------------------------------------------------------- 1. Bott
# Irreducible homogeneous bundles E(a,b), b >= 0, rank b+1; O(k) = E(k,0), Omega^1 = E(-2,1).
def dim(x, y):
    return (x + 1) * (y + 1) * (x + y + 2) // 2


def bott(a, b):
    """Return (degree, highest weight, dimension) or None if acyclic."""
    x, y = a + 1, b + 1
    if x == 0 or x + y == 0:
        return None
    if x > 0:
        return (0, (a, b), dim(a, b))
    if x + y > 0:
        return (1, (-a - 2, a + b + 1), dim(-a - 2, a + b + 1))
    return (2, (b, -a - b - 3), dim(b, -a - b - 3))


def O(k):
    return (k, 0)


def Om1(k):
    return (k - 2, 1)


def S2Om1(k):
    return (k - 4, 2)


def chi(a, b):
    r = bott(a, b)
    return 0 if r is None else (-1) ** r[0] * r[2]


chiO = lambda k: (k + 1) * (k + 2) // 2
for k in range(-9, 10):
    check("line bundles", chi(*O(k)) == chiO(k))
    check("Euler sequence for Omega^1(k)", chi(*Om1(k)) == k * k - 1)
    check("filtration of Sym^2 of the Euler sequence",
          chi(*S2Om1(k)) == 6 * chiO(k - 2) - (k * k - 1) - chiO(k))

SING, TRIP, ATRIP = (0, 0), (0, 1), (1, 0)      # H^0(O(1)) = (1,0) is the antitriplet
found = {}
for a in range(-14, 15):
    for b in range(0, 7):
        r = bott(a, b)
        if r:
            found.setdefault(r[1], []).append((r[0], (a, b)))
check("singlet: O, Omega^1, K", sorted(found[SING]) == [(0, (0, 0)), (1, (-2, 1)), (2, (-3, 0))])
check("triplet: Omega^1(2), Sym^2 Omega^1(2), O(-4)",
      sorted(found[TRIP]) == [(0, Om1(2)), (1, S2Om1(2)), (2, O(-4))])

# ---------------------------------------------------------------- 2. index types
# A spinor with p holomorphic and r antiholomorphic horizontal form indices at Hopf weight m has
# the twist Omega^p x Omega^(2-r)(3) x O(-m-3/2).  Irreducible parts of the index bundle:
FORM = {0: [(0, 0)], 1: [(-2, 1)], 2: [(-3, 0)]}


def tensor(u, v):
    """Product of two of the bundles O(k), Omega^1(k): list of irreducible parts."""
    (a1, b1), (a2, b2) = u, v
    if b1 == 0 or b2 == 0:
        return [(a1 + a2, b1 + b2)]
    assert b1 == b2 == 1
    return [(a1 + a2, 2), (a1 + a2 + 1, 0)]      # Sym^2 and the determinant


def index_bundle(p, r):
    out = []
    for u in FORM[p]:
        for v in FORM[2 - r]:
            out += tensor(u, (v[0] + 3, v[1]))
    return out


check("Lambda^(1,1) = End_0 + O", sorted(index_bundle(1, 1)) == [(-1, 2), (0, 0)])


def kernels(p, r, m2, rep):
    """Cohomology degrees with representation rep for index type (p,r) at weight m = m2/2."""
    k = F(-m2, 2) - F(3, 2)
    assert k.denominator == 1
    res = []
    for (a, b) in index_bundle(p, r):
        c = bott(a + int(k), b)
        if c and c[1] == rep:
            res.append((c[0], (a + int(k), b)))
    return res


# lock unit c: P = -3/2 + 3c.  Table of realizations of the singlet members.
real = {}
for p, r in product(range(3), range(3)):
    for m2 in range(-15, 16, 2):
        for deg, bundle in kernels(p, r, m2, SING):
            c = (F(m2, 2) + F(3, 2)) / 3
            real.setdefault(deg, []).append(((p, r), F(m2, 2), c))
for deg in range(3):
    check("lock units are integers", all(c.denominator == 1 for _, _, c in real[deg]))
pure = lambda deg: sorted((t, int(c)) for t, m, c in real[deg] if 0 in t)
check("member 0: plain at c=0, (0,2) at c=1, (2,0) at c=-1", pure(0) == [((0, 0), 0), ((0, 2), 1), ((2, 0), -1)])
check("member 1: (1,0) at c=0, (0,1) at c=1", pure(1) == [((0, 1), 1), ((1, 0), 0)])
check("member 2: (2,0) at c=0, plain at c=1, (0,2) at c=2", pure(2) == [((0, 0), 1), ((0, 2), 2), ((2, 0), 0)])
check("plain spinors: members 0 and 2 only",
      [d for d in range(3) if any(t == (0, 0) for t, _, _ in real[d])] == [0, 2])
# one field of holomorphic forms at P=-3/2, or of antiholomorphic forms at P=+3/2: three members
check("holomorphic forms at P=-3/2", [kernels(p, 0, -3, SING)[0][0] for p in range(3)] == [0, 1, 2])
check("antiholomorphic forms at P=+3/2", [kernels(0, r, 3, SING)[0][0] for r in range(3)] == [2, 1, 0])
# a half unit would need an integer weight
check("half unit gives integer P", (F(-3, 2) + 3 * F(1, 2)).denominator == 1)

# ---------------------------------------------------------------- 3. charges
CY = {"L": -1, "e": -3, "nu": 1}                 # auxiliary charge at c = 0
SIXY = {"L": -3, "e": -6, "nu": 0}


def charges(species, c):
    return (F(-3, 2) + 3 * c, CY[species] - 2 * c)


for sp, c in product(CY, range(-1, 3)):
    P, C = charges(sp, c)
    check("hypercharge independent of c", P + F(3, 2) * C == SIXY[sp])
    check("spinor parity rule", (2 * P) % 2 == 1 and C % 2 == 1)
check("94.1 is c = 1", [charges(s, 1) for s in ("L", "e", "nu")] ==
      [(F(3, 2), -3), (F(3, 2), -5), (F(3, 2), -1)])
check("realizations differ by the charges of S", tuple(np.subtract(charges("L", 1), charges("L", 0))) == (3, -2))


def weak_anomaly(cs):
    """Sum of C and of P over the weak doublets of three families (quarks of 94.1)."""
    sC = 3 * 3 * (-1) + sum(charges("L", c)[1] for c in cs)
    sP = 3 * 3 * F(5, 2) + sum(charges("L", c)[0] for c in cs)
    return sC, sP


for cs in product((0, 1), repeat=3):
    sC, sP = weak_anomaly(cs)
    check("weak anomaly of C is -12-2*sum(c), never zero", sC == -12 - 2 * sum(cs) != 0)
    check("weak anomaly of Y vanishes", sP + F(3, 2) * sC == 0)

# ---------------------------------------------------------------- 4. link monomial
FIELDS = {"S": (3, -2, 0), "H+": (3, 0, 1), "H-": (-3, 0, 1), "Phi": (0, 0, 2)}


def monomials(target, rng_=range(-3, 4)):
    sol = []
    for n in product(rng_, repeat=4):
        tot = tuple(sum(n[i] * q[j] for i, q in enumerate(FIELDS.values())) for j in range(3))
        if tot == target:
            sol.append(n)
    return sol


for c, cp in product(range(0, 2), repeat=2):
    k = c - cp
    PL, CL = charges("L", c)
    for sp, root in (("e", 1), ("nu", 2)):
        PR, CR = charges(sp, cp)
        # the bilinear conj(L) R has charges R - L and N = -1; the monomial must cancel them
        target = (int(PL - PR), int(CL - CR), 1)
        sol = monomials(target)
        if sp == "e":      # S^-(1-k) H+ (H+ H- / Phi)^n
            expect = [(-(1 - k), 1 + n, n, -n) for n in range(-3, 3) if abs(1 + n) <= 3]
        else:              # S^(1+k) H- (H+ H- / Phi)^n
            expect = [(1 + k, n, 1 + n, -n) for n in range(-3, 3) if abs(1 + n) <= 3]
        check("unique monomial up to neutral factors", sorted(sol) == sorted(expect))
check("H+ H- conj(Phi) is neutral", monomials((0, 0, 0), range(-1, 2)) == [(0, -1, -1, 1), (0, 0, 0, 0), (0, 1, 1, -1)])

# ---------------------------------------------------------------- 5. texture
def exps(cL, cR):
    return np.array([[abs(1 - a + b) for b in cR] for a in cL])


def texture(cL, cR, eps, G):
    return G * eps ** exps(cL, cR).astype(float)


def orders(cL, cR, G):
    e1, e2 = 1e-3, 1e-4
    s1 = np.linalg.svd(texture(cL, cR, e1, G), compute_uv=False)
    s2 = np.linalg.svd(texture(cL, cR, e2, G), compute_uv=False)
    return tuple(int(round(x)) for x in np.log(s1 / s2) / np.log(e1 / e2))


G = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
table = {}
for cL, cR in product(product((0, 1), repeat=3), repeat=2):
    a, b = sum(cL), sum(cR)
    left = sorted(1 - c for c in cL)
    right = sorted(cR)
    pred = tuple(l + r for l, r in zip(left, right))
    got = orders(cL, cR, G)
    check("orders of the singular values = sorted sums", got == pred)
    table[(a, b)] = pred
check("geometric hierarchy iff a = b in {1,2}",
      sorted(k for k, v in table.items() if v == (0, 1, 2)) == [(1, 1), (2, 2)])
check("exponent three never occurs", max(max(v) for v in table.values()) == 2)
check("equal units: no hierarchy", table[(0, 0)] == (1, 1, 1) and table[(3, 3)] == (1, 1, 1))
check("the two textures of the lead",
      exps((0, 0, 1), (0, 0, 1)).tolist() == [[1, 1, 2], [1, 1, 2], [0, 0, 1]] and
      exps((0, 1, 1), (0, 1, 1)).tolist() == [[1, 2, 2], [0, 1, 1], [0, 1, 1]])


def AMD(cL, cR, G):
    """Leading invariants: m3 = A, m2 m3 = eps M, m1 m2 m3 = eps^3 D."""
    E = exps(cL, cR)
    A = np.sqrt(sum(abs(G[i, j]) ** 2 for i in range(3) for j in range(3) if E[i, j] == 0))
    M2 = 0.0
    for (i1, i2), (j1, j2) in product(((0, 1), (0, 2), (1, 2)), repeat=2):
        if min(E[i1, j1] + E[i2, j2], E[i1, j2] + E[i2, j1]) == 1:
            M2 += abs(G[i1, j1] * G[i2, j2] - G[i1, j2] * G[i2, j1]) ** 2
    return A, np.sqrt(M2), abs(np.linalg.det(G))


for cL in ((0, 0, 1), (0, 1, 1)):
    A, M, D = AMD(cL, cL, G)
    eps = 1e-4
    s = np.linalg.svd(texture(cL, cL, eps, G), compute_uv=False)
    check("m3 = A", abs(s[0] / A - 1) < 1e-3)
    check("m2 = eps M / A", abs(s[1] / (eps * M / A) - 1) < 1e-3)
    check("m1 = eps^2 D / M", abs(s[2] / (eps ** 2 * D / M) - 1) < 1e-3)
    check("m2^2/(m1 m3) = M^3/(A^3 D)", abs(s[1] ** 2 / (s[0] * s[2]) / (M ** 3 / (A ** 3 * D)) - 1) < 1e-3)
    # equal couplings: two members share a unit, the rank drops
    check("equal couplings give rank one", np.linalg.matrix_rank(texture(cL, cL, 0.1, np.ones((3, 3)))) == 1)
    # couplings that depend on the units alone: rank at most two as well
    Gc = np.array([[G[a, b] for b in cL] for a in cL])
    check("couplings by unit alone give m1 = 0", np.linalg.matrix_rank(texture(cL, cL, 0.1, Gc)) == 2)

# distribution of R = M^3/(A^3 D) for Gaussian couplings
R = []
for _ in range(20000):
    g = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    A, M, D = AMD((0, 0, 1), (0, 0, 1), g)
    R.append(M ** 3 / (A ** 3 * D))
q10, q50, q90 = np.quantile(R, [0.1, 0.5, 0.9])
frac = lambda x: float(np.mean(np.array(R) < x))
check("quantiles of the measured values", abs(frac(0.373) - 0.12) < 0.02 and abs(frac(1.857) - 0.65) < 0.02
      and abs(frac(12.40) - 0.98) < 0.01)

# one field: uniform power, no dependence of the ratios on eps
s_a = np.linalg.svd(texture((1, 1, 1), (1, 1, 1), 1e-1, G), compute_uv=False)
s_b = np.linalg.svd(texture((1, 1, 1), (1, 1, 1), 1e-3, G), compute_uv=False)
check("one field: ratios independent of eps", np.allclose(s_a / s_a[0], s_b / s_b[0]))

# ---------------------------------------------------------------- 6. data at M_Z (MeV), arXiv:2009.04851
DATA = {"charged leptons": (0.48307, 101.766, 1728.56),
        "up quarks": (1.23, 620.0, 168260.0),
        "down quarks": (2.67, 53.16, 2839.0)}
ratios = []
rows = []
for name, (m1, m2, m3) in DATA.items():
    rows.append((name, m2 / m3, m1 / m2, m2 * m2 / (m1 * m3)))
    ratios += [m2 / m3, m1 / m2]
eps0 = float(np.exp(np.mean(np.log(ratios))))
lo, hi = min(ratios) / eps0, max(ratios) / eps0
check("measured ratios", abs(rows[0][3] - 12.40) < 0.01 and abs(rows[1][3] - 1.857) < 0.01 and abs(rows[2][3] - 0.373) < 0.01)
check("common epsilon", abs(eps0 - 0.0112) < 2e-4 and abs(lo - 0.18) < 0.01 and abs(hi - 5.3) < 0.1)
mb_mt = DATA["down quarks"][2] / DATA["up quarks"][2]
mtau_mt = DATA["charged leptons"][2] / DATA["up quarks"][2]

# ---------------------------------------------------------------- 7. quarks
# Units relative to the quark of 94.1: P = 5/2 + 3c.
qreal = {}
TYPES = {"plain": [(0, 0)], "(1,0)": [(-2, 1)], "(2,0)": [(-3, 0)], "(0,1)": [(1, 1)], "(0,2)": [(3, 0)],
         "sym (2,0)": [(-4, 2)], "sym (0,2)": [(2, 2)], "traceless (1,1)": [(-1, 2)]}
for name, parts in TYPES.items():
    for m2 in range(-15, 16, 2):
        k = int(F(-m2, 2) - F(3, 2))
        for (a, b) in parts:
            c = bott(a + k, b)
            if c and c[1] == TRIP:
                qreal.setdefault(c[0], []).append((name, F(m2, 2), int((F(m2, 2) - F(5, 2)) / 3)))
units = {d: sorted(c for _, _, c in v) for d, v in qreal.items()}
check("O(-4): units -1, 0, 1", units[2] == [-1, 0, 1])
check("Sym^2 Omega^1(2): units -2, -1, 0", units[1] == [-2, -1, 0])
check("Omega^1(2): units -2, -1", units[0] == [-2, -1])
# all bigraded forms at the common weight m = -1/2 (twist k = -1)
content = []
for p, r in product(range(3), repeat=2):
    for (a, b) in index_bundle(p, r):
        c = bott(a - 1, b)
        if c:
            content.append((c[1], c[0], (p, r)))
check("all forms at m=-1/2: four triplets and one conjugate sextet",
      sorted(x[0] for x in content) == [(0, 1)] * 4 + [(2, 0)])
# holomorphic forms at the weight of 94.1 (twist k = -4): one triplet and two 15-plets
hol = [bott(a - 4, b) for p in range(3) for (a, b) in index_bundle(p, 0)]
check("holomorphic forms at m=5/2: 3 + 15 + 15", sorted(h[2] for h in hol) == [3, 15, 15])


def vtb(cQ, cu, cd, eps, trials=400):
    out = []
    for _ in range(trials):
        gu = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        gd = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        Xu = gu * eps ** np.array([[abs(1 + a - b) for b in cu] for a in cQ], float)
        Xd = gd * eps ** np.array([[abs(1 - a + b) for b in cd] for a in cQ], float)
        uu = np.linalg.svd(Xu)[0][:, 0]
        ud = np.linalg.svd(Xd)[0][:, 0]
        out.append(abs(np.vdot(uu, ud)))
    return float(np.median(out))


v1, v2 = vtb((0, 0, 1), (0, 0, 1), (0, 0, 1), 1e-2), vtb((0, 0, 1), (0, 0, 1), (0, 0, 1), 1e-3)
slope = np.log(v1 / v2) / np.log(10)
check("unequal doublet units in {0,1}: |V_tb| of order eps", abs(slope - 1) < 0.15)
v_eq = vtb((0, 0, 0), (0, 0, 1), (0, 0, 1), 1e-2)
check("equal doublet units: |V_tb| of order one and far from one", 0.3 < v_eq < 0.8)
# aligned third family: t_R one unit above its doublet, b_R one unit below
v_al = vtb((0, 1, 1), (0, 0, 1), (1, 1, -1), 1e-2)
check("aligned by a choice of units", v_al > 0.95)

# ---------------------------------------------------------------- 8. axial units and the Z pole
def axial_units(cL, cR, eps, g):
    u, sv, vh = np.linalg.svd(texture(cL, cR, eps, g))
    cl, cr = np.array(cL, float), np.array(cR, float)
    return [float(abs(u[:, i]) ** 2 @ cl - abs(vh[i]) ** 2 @ cr) for i in range(3)]


for cL, cR in (((0, 0, 1), (0, 0, 1)), ((0, 1, 1), (0, 1, 1)), ((1, 0, 0), (0, 1, 0)), ((1, 1, 0), (1, 0, 1))):
    au = axial_units(cL, cR, 1e-3, G)
    check("axial units of tau, mu, e are 1, 0, -1", np.allclose(au, [1, 0, -1], atol=1e-4))

import os
import sys
sys.dont_write_bytecode = True                      # nothing is written next to the imported program
PAPER = os.path.dirname(os.path.abspath(__file__))
DELTA5, LIVE = 0.0011864, False                     # stored value at f_S = 5 TeV
try:
    sys.path.insert(0, PAPER)
    from scipy.linalg import eigh
    from scipy.optimize import brentq
    import hopf_charge_match as hcm
    from finite_flux_currents import Observations

    def light_pole(fS, i3=.769851237589674, period=6):
        obs = Observations()
        sine = brentq(lambda x: hcm.neutral_parameters(x, fS, obs, i3, period)["vector"] - obs.vector,
                      .20, .27, xtol=1e-14)
        d = hcm.neutral_parameters(sine, fS, obs, i3, period)
        w, e = eigh(np.diag([d["root_squared"] / 4, fS ** 2]), d["norm"])
        K, mz2 = d["norm"], obs.neutral ** 2
        closed = mz2 * K[0, 1] / (fS ** 2 - mz2 * K[1, 1])
        assert K[0, 1] > 0 and abs(e[1, 0] / e[0, 0] / closed - 1) < 1e-9, "closed form of delta"
        return e[1, 0] / e[0, 0], float(np.sqrt(w[1])), d["v_squared"]

    d5, M5, vsq = light_pole(5000.)
    d10, M10, _ = light_pole(10000.)
    LIVE = True
    check("delta at 5 TeV", abs(d5 - DELTA5) < 2e-7)
    check("delta = 0.489 v^2/f^2", abs(d5 * 5000. ** 2 / vsq - 0.489) < 1e-3 and abs(d10 * 1e8 / vsq - 0.488) < 1e-3)
    check("locking vector at 7.0 and 14.1 TeV", abs(M5 - 7045) < 1 and abs(M10 - 14078) < 1)
except ImportError:
    pass

# LEP and SLD, hep-ex/0509008, Table 7.7: g_A of e, mu, tau with correlations
gA = np.array([-0.50111, -0.50120, -0.50204])
sg = np.array([0.00035, 0.00054, 0.00064])
corr = np.array([[1, -0.13, -0.12], [-0.13, 1, 0.35], [-0.12, 0.35, 1]])
T = np.array([[-1, 0, 1], [-1, 1, 0]])               # tau - e, mu - e
dif = T @ gA
Vd = T @ (corr * np.outer(sg, sg)) @ T.T
pat = np.array([2., 1.])
Vi = np.linalg.inv(Vd)
best = (pat @ Vi @ dif) / (pat @ Vi @ pat)
sig = 1 / np.sqrt(pat @ Vi @ pat)
pull = (DELTA5 - best) / sig
fmin = 5 * np.sqrt(DELTA5 / (best + 2 * sig))
check("measured differences", np.allclose(dif, [-0.00093, -0.00009]) and np.allclose(np.sqrt(np.diag(Vd)), [0.00077, 0.00068], atol=1e-5))
check("fit of delta", abs(best + 0.00047) < 1e-5 and abs(sig - 0.00038) < 1e-5)
check("pull 4.3 and f_S above 10 TeV", abs(pull - 4.3) < 0.05 and abs(fmin - 10) < 0.1)

# ---------------------------------------------------------------- 9. rank statements of section 8
rk = np.linalg.matrix_rank
cplx = lambda *shape: rng.normal(size=shape) + 1j * rng.normal(size=shape)
uu, vv = cplx(3), cplx(3)
X1 = np.outer(uu, vv.conj())                      # a matrix of rank one with all entries
E20 = np.zeros((3, 3), complex)
E20[2, 0] = 1                                     # the class h_2 of 124
Am, Bm, A2, B2, Xnu = cplx(3, 3), cplx(3, 3), cplx(3, 3), cplx(3, 3), cplx(3, 3)
check("redefinitions keep the rank", rk(Am @ X1 @ Bm) == 1 and rk(Am @ E20 @ Bm) == 1)
poly = lambda M: 0.3 * np.eye(3) + 0.7 * M + 0.2 * M @ M
cov = X1 @ poly(X1.conj().T @ X1) + poly(Xnu @ Xnu.conj().T) @ X1
check("unitary rotations of the members: rank one kept", rk(X1 + cov, tol=1e-9) == 1)
av, bv = rng.normal(size=3), rng.normal(size=3)
Fpq = 1 + 0.1 * np.outer(av, bv)
check("phases alone: a factor F_pq raises the rank", rk(X1 * Fpq) == 2 and rk(X1 * np.exp(np.outer(av, bv))) == 3)
column, row = np.outer([1., 2., 3.], [1, 0, 0]), np.outer([1, 0, 0], [1., 2., 3.])
check("support in one column or one row: rank one for every factor", rk(column * cplx(3, 3)) == 1 and rk(row * cplx(3, 3)) == 1)
check("a column keeps its support with neutrino links", not np.any((poly(Xnu @ Xnu.conj().T) @ column)[:, 1:]))
check("one entry: the form is kept", np.count_nonzero(E20 * Fpq) == 1 and
      np.count_nonzero(np.einsum("pb,ab,aq->pq", E20, E20.conj(), E20)) == 1)
# phases of a monomial X_20^m conj(X_20)^n: (m-n) times (L_2 - e_0); it matches entry (p,q) only for (2,0)
match = [(p_, q_) for p_ in range(3) for q_ in range(3) for k_ in range(-3, 4)
         if (k_ * np.eye(3)[2] == np.eye(3)[p_]).all() and (k_ * np.eye(3)[0] == np.eye(3)[q_]).all()]
check("phases allow the entry (2,0) alone", match == [(2, 0)])
check("one varying factor keeps rank one", rk(Am @ E20 @ Bm + A2 @ E20 @ Bm, tol=1e-9) == 1)
check("two varying factors give rank two", rk(Am @ E20 @ Bm + A2 @ E20 @ B2, tol=1e-9) == 2)
E11 = np.zeros((3, 3))
E11[1, 1] = 0.01
check("entries at (2,0) and (1,1): rank two", rk(E20 + E11) == 2)
check("instanton vertex invariant under differences of phases",
      all(np.dot([1, 1, 1], d) == 0 for d in ([1, -1, 0], [0, 1, -1])))
Ldag = np.sqrt(2) * np.diag([1., 1.], 1)          # lowering operator in the forms 1, omega/sqrt2, omega^2/2
check("overlaps of the kinetic mixing: sqrt2", np.allclose([Ldag[0, 1], Ldag[1, 2], (Ldag @ Ldag)[0, 2]], [2 ** .5, 2 ** .5, 2]))

# ---------------------------------------------------------------- report
print(f"all {len(OK)} checks pass")
print("singlet members, realizations with form indices (type (p,r), P, lock unit c):")
for d in range(3):
    print("  degree", d, [(t, str(m), int(c)) for t, m, c in sorted(real[d]) if 0 in t])
print("orders of the three masses by (a,b) = numbers of doublets and singlets at c = 1:")
for a in range(4):
    print("  a =", a, [table[(a, b)] for b in range(4)])
print(f"R = M^3/(A^3 D), Gaussian couplings: 10% {q10:.2f}, median {q50:.2f}, 90% {q90:.1f};"
      f" fraction below 0.373: {frac(0.373):.2f}, below 1.857: {frac(1.857):.2f}, below 12.40: {frac(12.40):.2f}")
print("sector, m2/m3, m1/m2, m2^2/(m1 m3):")
for r in rows:
    print(f"  {r[0]:16s} {r[1]:.5f}  {r[2]:.5f}  {r[3]:.3f}")
print(f"fitted eps = {eps0:.4f}, ratio over eps from {lo:.2f} to {hi:.2f}; m_b/m_t = {mb_mt:.4f}, m_tau/m_t = {mtau_mt:.4f}")
print("quark triplet members (degree: index type, P, unit):")
for d in (2, 1, 0):
    print("  degree", d, [(n, str(m), c) for n, m, c in qreal[d]])
print("all forms at m=-1/2:", sorted(content))
print(f"median |V_tb|: unequal units {v1:.4f} (eps=0.01), {v2:.5f} (eps=0.001); equal units {v_eq:.2f}; aligned choice {v_al:.3f}")
print(f"Z pole: delta(5 TeV) = {DELTA5:.5f} ({'recomputed with the program of 94.4' if LIVE else 'stored value'});"
      f" measured tau-e {dif[0]:+.5f}, mu-e {dif[1]:+.5f}; fit {best:+.5f} +- {sig:.5f}; pull {pull:.1f}; f_S > {fmin:.1f} TeV")
