"""Checks for result 121: the two orientation patterns of three families.

Run:  OPENBLAS_NUM_THREADS=1 python3 paper/family_orientation_patterns.py
Python 3 with NumPy and SciPy. Parts 1 to 3 are exact. Part 4 uses the solvers of paper/ read-only.
"""
import os
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from itertools import product
from math import pi, sqrt

# species: six-dimensional chirality, colour dimension, 6Y, vortex charge N, weak dimension
SPECIES = {"Q": (1, 3, 1, 2, 2), "u": (-1, 3, 4, 1, 1), "d": (-1, 3, -2, 1, 1),
           "L": (1, 1, -3, 2, 2), "nu": (-1, 1, 0, 1, 1), "e": (-1, 1, -6, 1, 1)}


# ------------------------------------------------ 1. polynomial of every assignment (exact)
def contribution(name):
    """Coefficients of v^4, p1 v^2, C v^2, x^2 v^2 and of the five monomials odd in v."""
    chi, d, y, n, _ = SPECIES[name]
    colour, cubic = (-1, F(1, 2)) if d == 3 else (0, 0)
    even = [F(chi*d*n**4, 24), F(-chi*d*n**2, 48), F(chi*colour*n**2, 2), F(chi*d*n**2*y*y, 4)]
    odd = [F(chi*d*n**3*y, 6), F(chi*d*n*y**3, 6), F(-chi*d*n*y, 24), F(chi*colour*n*y), F(chi*cubic*n)]
    return even, odd


PART = {k: contribution(k) for k in SPECIES}


def classes(flipped, families=3):
    """Coefficients (v^2, lambda, c2(E), l^2) of I_8/v^2 when flipped[k] copies of species k are conjugate."""
    even = [sum((families - 2*flipped[k])*PART[k][0][i] for k in SPECIES) for i in range(4)]
    assert all(sum(families*PART[k][1][i] for k in SPECIES) == 0 for i in range(5))
    # lambda = p1/2, C = c2(E) - 3 x^2, x = l/3
    return even[0], 2*even[1], even[2], (even[3] - 3*even[2])/9


def massive(families):
    """Assignments in which every fermion has a mass link with one root: equal numbers in Q,u,d and in L,nu,e."""
    for nq, nl in product(range(families + 1), repeat=2):
        yield (nq, nl), classes(dict(Q=nq, u=nq, d=nq, L=nl, nu=nl, e=nl), families)


found = {}
for families in range(1, 7):
    for (nq, nl), c in massive(families):
        doublets = 3*(families - 2*nq) + (families - 2*nl)
        assert c == (F(7*doublets, 12), F(-doublets, 12), -(families - 2*nq), -(families - 2*nq))
        if c[1].denominator == 1:
            assert all(z.denominator == 1 for z in c)
            found.setdefault(families, []).append((nq, nl, doublets))
print("1. (n_q, n_l, signed doublets) with integral classes:")
for families, rows in found.items():
    print("   %d families:" % families, rows)
assert 1 not in found and found[2] == [(1, 1, 0)]
assert found[3] == [(0, 0, 12), (1, 3, 0), (2, 0, 0), (3, 3, -12)]
# rank-two solutions of the quantized classes: alpha.beta = -A/6, beta.beta = 7A/6, beta.beta_c = -a_q
even_product = lambda x, y: x[0]*y[1] + x[1]*y[0]
odd_product = lambda x, y: x[0]*y[0] - x[1]*y[1]
for aq, dot, alpha, beta, colour in ((3, even_product, (0, -2), (1, 7), (0, -3)), (1, odd_product, (1, 1), (-4, -3), (1, 1)),
                                     (-1, even_product, (0, 0), (1, 0), (0, 1)), (-3, odd_product, (1, 1), (-3, -4), (3, 3))):
    A = 3*aq + 3
    assert 6*dot(alpha, beta) == -A and 6*dot(beta, beta) == 7*A and dot(beta, colour) == -aq
    assert dot(alpha, alpha) == dot(alpha, colour) == dot(colour, colour) == 0
    assert all((dot(alpha, w) - dot(w, w)) % 2 == 0 for w in ((1, 0), (0, 1), (1, 1)))      # alpha is characteristic
for n in range(1, 8):
    signed = [(aq, al) for aq in range(-n, n + 1, 2) for al in range(-n, n + 1, 2) if (3*aq + al) % 6 == 0]
    assert all((al - 3*n) % 6 == 0 for _, al in signed) and (n > 1 or not signed)
assert {al for aq, al in [(q, l) for q in (-3, -1, 1, 3) for l in (-3, -1, 1, 3)] if (3*aq + al) % 6 == 0} == {3, -3}
split = classes(dict(Q=2, u=2, d=2, L=0, nu=0, e=0))
assert split == (0, 0, 1, 1)
count = sum(all(z.denominator == 1 for z in classes(dict(zip(SPECIES, a)))) for a in product(range(4), repeat=6))
print("   three families, all 4096 assignments of the six species: %d give v^2 times an integral class" % count)


# ------------------------------------------------ 2. the class of the K3 completion
def times(p, q, top=4):
    out = {}
    for (i, a), (j, b) in product(p.items(), q.items()):
        key = tuple(m + n for m, n in zip(i, j))
        if key[0] + 2*key[1] + 3*key[2] <= top:
            out[key] = out.get(key, 0) + a*b
    return out


def add(*terms):
    out = {}
    for s, p in terms:
        for k, a in p.items():
            out[k] = out.get(k, 0) + s*a
    return {k: a for k, a in out.items() if a}


def exponential(y):          # ch of the line of charge y in units of x; keys (x, C, c3)
    out, f = {}, F(1)
    for n in range(5):
        out[(n, 0, 0)] = f
        f = f*y/(n + 1)
    return {k: a for k, a in out.items() if a}


ch3 = {(0, 0, 0): F(3), (0, 1, 0): F(-1), (0, 0, 1): F(1, 2), (0, 2, 0): F(1, 12)}
one = {(0, 0, 0): F(1)}
line = lambda k: exponential(3*k)
V = add((1, times(ch3, exponential(1))), (2, line(-1)), (1, one), (1, line(1)))
P, D = add((7, one), (-1, V)), add((1, line(1)), (1, line(-1)), (-2, one))
R = add((1, times(P, P)), (3, times(P, D)))
c2, l2 = {(0, 1, 0): F(1), (2, 0, 0): F(3)}, {(2, 0, 0): F(9)}
B = add((1, c2), (-2, l2))
assert R == add((1, times(B, add((1, c2), (1, l2)))))
print("2. ch(P^2 + 3PD) = B (c2 + l^2) in degree eight, and all lower degrees vanish")

# four-dimensional anomalies of the vortex charge in the split pattern
sign = {("q", i): (-1 if i < 2 else 1) for i in range(3)} | {("l", i): 1 for i in range(3)}
weyl = []
for name, (chi, d, y, n, w) in SPECIES.items():
    for i in range(3):
        s = sign["q" if d == 3 else "l", i]
        weyl.append((chi, d, F(y, 6), s*n, w))          # chi=+1 left, chi=-1 right in four dimensions
anomaly = dict(gravity=sum(c*d*w*n for c, d, y, n, w in weyl), cubic=sum(c*d*w*n**3 for c, d, y, n, w in weyl),
               weak=sum(d*n for c, d, y, n, w in weyl if w == 2), colour=sum(c*w*n for c, d, y, n, w in weyl if d == 3),
               YYN=sum(c*d*w*y*y*n for c, d, y, n, w in weyl), YNN=sum(c*d*w*y*n*n for c, d, y, n, w in weyl))
print("   split pattern in four dimensions:", {k: str(v) for k, v in anomaly.items()})
assert [anomaly[k] for k in ("gravity", "cubic", "weak", "YNN")] == [0]*4 and anomaly["colour"] == -2

# ------------------------------------------------ 3. links between families
charge = {("Q", 1): 2, ("Q", -1): -2, ("s", 1): 1, ("s", -1): -1}
links = {(a, b): charge["Q", a] - charge["s", b] for a in (1, -1) for b in (1, -1)}
assert links == {(1, 1): 1, (1, -1): 3, (-1, 1): -3, (-1, -1): -1}
print("3. vortex charge of a mass link (doublet orientation, singlet orientation):", links)

# ------------------------------------------------ 4. contacts at the fitted member
import numpy as np
from math import log
from dataclasses import dataclass
from scipy.linalg import cho_factor, cho_solve, eigh
from dual_tensor_currents import WeakFit
from finite_flux_currents import neutral_pencil, radial_basis
from hopf_transverse_currents import HopfModel, fit


@dataclass(frozen=True)
class SplitModel(HopfModel):
    """In the split pattern the magnetic class has no v^2 and no tangent term, so its row has no source."""
    def inputs(self, grid, a, cv, auxiliary):
        ratio, electric, _, hopf = super().inputs(grid, a, cv, auxiliary)
        return ratio, electric, 0., hopf


NAMES = ["nuL", "eL", "eR", "nuR", "uL", "dL", "uR", "dR"]
ODD = dict(rotation=-1, vortex=1, circle=-1, electric=-1, magnetic=-1, auxiliary=-1, five_form=-1)


def contacts(model):
    point = fit(WeakFit(degree=8), model)
    grid, _, g, gt, _ = radial_basis(-log(point["epsilon"]), 12)
    a = sqrt(point["weak_area"]/(2*pi*(grid.weights @ grid.f2)))
    ratio, electric, magnetic, hopf = model.inputs(grid, a, point["cv"], point["auxiliary_inverse_norm"])
    H, K, J, _ = neutral_pencil(grid, g, gt, point["stiffness"], ratio, model.period, electric,
                                magnetic_flux=magnetic, hopf=hopf)
    fields = ["rotation", "vortex", "circle", "electric"] + ["magnetic"]*bool(magnetic) + ["auxiliary", "five_form"]
    n = g.shape[1]
    theta = np.concatenate([ODD[f]*(-1.)**np.arange(n) for f in fields])[1:]
    for M in (H, K):
        assert np.allclose(theta[:, None]*M*theta, M, atol=1e-9*abs(M).max())
    J = J[:, :8]
    even = (J + theta[:, None]*J)/2
    vals, vecs = eigh(H, K, subset_by_index=(0, 7))
    parity = np.array([v @ K @ (theta*v) for v in vecs.T])
    assert parity[0] < -.99999                                       # the Z is odd
    assert abs(vecs[:, 0] @ even).max() < 1e-7*abs(vecs[:, 0] @ J).max()   # and has no even source
    s = 1/np.sqrt(np.diag(H))
    G = even.T @ (s[:, None]*cho_solve(cho_factor(s[:, None]*H*s), s[:, None]*even))/point["cv"]*1e6
    first_even = sqrt(vals[np.flatnonzero(parity > .9)[0]])/a/1e3
    return point, G, first_even


GF, ALPHA, LOOP, RUN = 1.1663787e-5, 1/133., 1.310e-3, .79
for label, model in (("aligned tensor source", HopfModel()), ("split pattern", SplitModel())):
    point, G, m1 = contacts(model)
    i = {n: k for k, n in enumerate(NAMES)}
    dd, dl, dr = G[i["dL"], i["dL"]], G[i["dL"], i["eL"]], G[i["dL"], i["eR"]]
    ratio = RUN*dd*1e-6/(sqrt(2)*GF)/LOOP
    kappa = 2*sqrt(2)*GF*ALPHA/(4*pi)*1e6
    c9, c10 = -(dl + dr)/kappa, -(dr - dl)/kappa
    print("4. %s: eps %.2e, 1/r %.2f TeV, first even vector %.2f TeV; even parts in TeV^-2: dd %.4f, d e_L %.4f, d e_R %.4f"
          % (label, point["epsilon"], point["weak_inverse_radius"]/1e3, m1, dd, dl, dr))
    print("   if the down rotation is the CKM matrix: B_s amplitude / standard %.2f;  C9 %.2f, C10 %+.2f;"
          "  at a B_s excess of 0.1: C9 %.2f, C10 %+.2f, dd %.4f TeV^-2" % (ratio, c9, c10, .1*c9/ratio, .1*c10/ratio, .1*dd/ratio))
    assert dd > 0 and dl > 0 and dr > 0 and c9 < 0 < c10

# ------------------------------------------------ 5. perturbative mixing through the first singlet level (121.2)
c, w = np.polynomial.legendre.leggauss(40)
w = 2*pi*w
zero, level = np.full_like(c, 1/sqrt(4*pi)), sqrt(3/(4*pi))*c                 # singlet zero mode and first level
partner = sqrt(3/(8*pi))*np.sqrt(1 - c**2)                                    # its partner of opposite chirality
for sign in (1, -1):
    doublet, root = sqrt(2/(4*pi))*np.sqrt((1 + sign*c)/2), np.sqrt((1 + sign*c)/2)
    assert abs((w @ (doublet*root*level))/(w @ (doublet*root*zero)) - sign/sqrt(3)) < 1e-12
field = np.sqrt(1 - c**2)                                                     # the triplet Phi with zeros at the poles
assert abs((w @ (partner*field*zero))/sqrt((w @ field**2)/(4*pi)) - 1) < 1e-12
for mi, mu, M in ((.02, 1., 200.), (.05, 1., 300.)):
    k = 1/sqrt(3)                                    # rows Q_i, Q_3, B_L, B'_L; columns s_i, s_3, B_R, B'_R
    U, S, W = np.linalg.svd(np.array([[mi, 0, 0, k*mi], [0, 1, k, 0], [mu, 0, M, 0], [0, mu, 0, M]]))
    row = np.argsort(S)[1]
    left, right, kappa = U[0, row]/U[1, row], W[row, 0]/W[row, 1], mu/(sqrt(3)*M)
    assert abs(left/(-2*mi*kappa) - 1) < .02 and abs(right/(-kappa) - 1) < .02
kappa = 23/sqrt(2)/(sqrt(3)*sqrt(2)*6320)
print("5. overlap ratio 1/sqrt 3; right rotation kappa, left rotation 2 (m_i/m_3) kappa; fitted member, unit coupling:"
      " kappa %.1e, left %.1e for m_s/m_b = 0.02" % (kappa, .04*kappa))
print("all checks passed")
