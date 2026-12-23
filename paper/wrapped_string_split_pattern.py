"""Checks for result 123, the wrapped electric string in the split pattern.

Run:  python3 paper/wrapped_string_split_pattern.py        (pure Python with exact fractions; a fraction of a second; nothing is written)
Blocks: 1 sheet anomaly and zero modes, 2 zero-mode determinant, 3 the charge F, 4 rows of the QCD angle,
5 Wronskian identity on the round sphere, 6 numbers for the pseudoscalar.
"""
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, sqrt
import random

random.seed(38)

# ---------------------------------------------------------------- 1. sheet of 86.1: anomaly and zero modes
LEFT = {"lambda_+": 1, "lambda_-": 1, "lambda_0": 0}          # vortex charges
RIGHT = {"rho": 2, "rho_+": 0, "rho_-": 0}
anomaly = F(sum(n*n for n in LEFT.values()) - sum(n*n for n in RIGHT.values()), 2)
assert anomaly == -1 and len(LEFT) == len(RIGHT)              # -c_v^2, no gravitational part


def h0(degree):                                               # holomorphic sections of O(degree) on the sphere
    return max(degree + 1, 0)


for w in (1, 2, 3):                                           # cover of degree w, spin line O(-1)
    left_zero = {k: h0(n*w - 1) for k, n in LEFT.items()}
    right_zero = {k: h0(n*w - 1) for k, n in RIGHT.items()}   # modes of the conjugate field
    assert sum(left_zero.values()) == sum(right_zero.values()) == 2*w
    assert left_zero["lambda_0"] == right_zero["rho_+"] == 0
print("1. sheet anomaly -c_v^2; unit wrap: zero modes lambda_+, lambda_- (one each) and two of rho-bar")


# ---------------------------------------------------------------- 2. determinant of the zero-mode mass map
def det(m):
    m = [row[:] for row in m]
    n, d = len(m), F(1)
    for i in range(n):
        p = next((r for r in range(i, n) if m[r][i] != 0), None)
        if p is None:
            return F(0)
        if p != i:
            m[i], m[p], d = m[p], m[i], -d
        d *= m[i][i]
        for r in range(i + 1, n):
            f = m[r][i]/m[i][i]
            m[r] = [a - f*b for a, b in zip(m[r], m[i])]
    return d


def polymul(p, q):
    out = [F(0)]*(len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a*b
    return out


def sylvester(P, Q, w):
    """Matrix of (s_+, s_-) -> P s_+ + Q s_- from H^0(O(w-1))^2 to H^0(O(2w-1)) in monomial bases."""
    cols = []
    for poly in (P, Q):
        for k in range(w):
            mono = [F(0)]*w
            mono[k] = F(1)
            cols.append(polymul(poly, mono))
    return [[c[i] for c in cols] for i in range(2*w)]


for w in (1, 2):
    D = [[F(random.randint(-5, 5)) for _ in range(2)] for _ in range(2)]            # root coefficients
    P0 = [F(random.randint(-4, 4)) for _ in range(w + 1)]                            # the cover (P0, Q0)
    Q0 = [F(random.randint(-4, 4)) for _ in range(w + 1)]
    pull = lambda row: [row[0]*a + row[1]*b for a, b in zip(P0, Q0)]
    unit = det(sylvester(P0, Q0, w))
    assert det(sylvester(pull(D[0]), pull(D[1]), w)) == det(D)**w*unit
print("2. zero-mode determinant = (det D_H)^w times the resultant of the cover, w = 1, 2")


# ---------------------------------------------------------------- 3. the charge F = N(common quarks) - N(conjugate quarks)
# fields: (vortex charge, F).  c = common lift, k = conjugate lift.
BULK = {"Qc": (2, 1), "sc": (1, 1), "Qk": (-2, -1), "sk": (-1, -1), "H": (1, 0), "Phi": (2, 0), "exp(i theta_e)": (2, 0)}
SHEET = {"lambda_+": (1, 0), "lambda_-": (1, 0), "lambda_0": (0, 0), "rho": (2, 0)}
ALL = BULK | SHEET


def charges(term):
    """term: list of (field, +1 or -1 for the conjugate)."""
    return tuple(sum(s*ALL[f][i] for f, s in term) for i in (0, 1))


ACTION = {"common link": [("Qc", -1), ("sc", 1), ("H", 1)],
          "conjugate link": [("Qk", -1), ("sk", 1), ("H", -1)],
          "sheet root vertex": [("rho", -1), ("H", 1), ("lambda_+", 1)],
          "string harmonic": [("exp(i theta_e)", -1), ("H", 1), ("H", 1)]}
assert all(charges(t) == (0, 0) for t in ACTION.values())
MIXED = {"Qbar_c H s_k exp(i theta)": [("Qc", -1), ("sk", 1), ("H", 1), ("exp(i theta_e)", 1)],
         "Qbar_k Hbar s_c exp(-i theta)": [("Qk", -1), ("sc", 1), ("H", -1), ("exp(i theta_e)", -1)],
         "Phi sbar_c s_k": [("sc", -1), ("sk", 1), ("Phi", 1)]}
assert all(charges(t)[0] == 0 and abs(charges(t)[1]) == 2 for t in MIXED.values())
# 't Hooft vertex of colour instantons: determinant over the three flavours of one charge, lifts (c, k, k)
lift = [1, -1, -1]
assert all(sum(-lift[f] + lift[p[f]] for f in range(3)) == 0 for p in permutations(range(3)))
print("3. every vertex of bulk and sheet has F = 0; the mixed links have |F| = 2; each term of the 't Hooft vertex has F = 0")


# ---------------------------------------------------------------- 4. rows of the QCD angle
# classes as polynomials in (v^2, C, x^2); B = C - 15 x^2, C_0 = -3C - 36 x^2, c_2(E) + l^2 = C + 12 x^2
def cls(v2=0, C=0, x2=0):
    return dict(v2=v2, C=C, x2=x2)


X = cls(v2=1, C=1, x2=-15)                                    # v^2 + B, both patterns
Y = {"aligned": cls(v2=7, C=-3 - 7, x2=-36 + 105), "split": cls(C=1, x2=12)}
colour_anomaly = {"aligned": 3*(2*2 - 1 - 1), "split": (1 - 2)*(2*2 - 1 - 1)}     # sum of chi w N over triplets
rows = {}
for pattern in ("aligned", "split"):
    q_e, q_m = 2*X["v2"], 2*Y[pattern]["v2"]                  # vortex charges of theta_e and theta_m
    c_e, c_m = Y[pattern]["C"], X["C"]                        # their coefficients in the colour angle
    c_alpha = F(colour_anomaly[pattern], 2)                   # the root phase alpha has charge two
    assert 2*c_alpha + q_e*c_e + q_m*c_m == 0                 # invariance of the colour angle
    # invariant angles u = alpha - theta_e and w = theta_m - (q_m/2) theta_e
    row = (c_alpha, c_m)
    assert c_alpha*(-1) + c_m*F(-q_m, 2) == c_e
    rows[pattern] = row
    assert row[1] == 1                                        # with the string row (1, 0) the lattice is unimodular
assert rows == {"aligned": (3, 1), "split": (-1, 1)} and Y["split"]["v2"] == 0
# photon coefficient of the phase u: sum of N_c Q^2 with the sign of the orientation; leptons are common
quark, lepton = F(3)*(F(4, 9) + F(1, 9)), F(1)
E = {"aligned": 3*quark + 3*lepton, "split": (1 - 2)*quark + 3*lepton}
assert (E["aligned"]/rows["aligned"][0], E["split"]/rows["split"][0]) == (F(8, 3), F(-4, 3))
print("4. colour angle: aligned Theta_0 + 3u + v_m (charges 2 and 14), split Theta_0 - u + theta_m (charges 2 and 0); E/N = 8/3 and -4/3")


# ---------------------------------------------------------------- 5. Wronskian identity on the round sphere
# functions on S^3 as dicts {(a, b, c, d): coeff} for z0^a z1^b zbar0^c zbar1^d
def mul(p, q):
    out = {}
    for (k1, a), (k2, b) in product(p.items(), q.items()):
        k = tuple(i + j for i, j in zip(k1, k2))
        out[k] = out.get(k, 0) + a*b
    return {k: v for k, v in out.items() if v}


def add(p, q, s=1):
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, 0) + s*v
    return {k: v for k, v in out.items() if v}


def eta(p):
    """The holomorphic covariant derivative: zbar_1 d/dz_0 - zbar_0 d/dz_1, weight minus two."""
    out = {}
    for (a, b, c, d), v in p.items():
        if a:
            k = (a - 1, b, c, d + 1)
            out[k] = out.get(k, 0) + a*v
        if b:
            k = (a, b - 1, c + 1, d)
            out[k] = out.get(k, 0) - b*v
    return {k: v for k, v in out.items() if v}


def conj(p):
    return {(c, d, a, b): v for (a, b, c, d), v in p.items()}


def mean(p):
    return sum(v*F(factorial(a)*factorial(b), factorial(a + b + 1))
               for (a, b, c, d), v in p.items() if (a, b) == (c, d))


z0, z1 = {(1, 0, 0, 0): F(1)}, {(0, 1, 0, 0): F(1)}
lin = lambda u, v: add({k: u*c for k, c in z0.items()}, {k: v*c for k, c in z1.items()})
for _ in range(5):
    D = [[F(random.randint(-5, 5)) for _ in range(2)] for _ in range(2)]
    rp, rm = lin(*D[0]), lin(*D[1])
    W = add(mul(rp, eta(rm)), mul(rm, eta(rp)), -1)
    w0 = -det(D)
    assert W == ({(1, 0, 1, 0): w0, (0, 1, 0, 1): w0} if w0 else {})          # W = -det D (|z0|^2 + |z1|^2)
    Phi = mul(rp, rm)
    for s in (z0, z1):                                                          # doublet states; the singlet mode is constant
        for root, sign in ((rp, 1), (rm, -1)):
            mixed = mean(mul(conj(s), mul(root, eta(Phi))))
            assert mixed == sign*F(1, 3)*w0*mean(mul(conj(s), root))
            assert mean(mul(conj(s), mul(root, W))) == w0*mean(mul(conj(s), root))
        cubic = mul(Phi, lin(F(random.randint(-3, 3)), F(random.randint(-3, 3))))
        assert mean(mul(conj(s), eta(cubic))) == 0                              # exact forms drop out
print("5. W(r_+, r_-) = -det D_H; <s, r_+- d(Phi)> = +-(1/3) W <s, r_+->; exact forms have zero overlap")


# ---------------------------------------------------------------- 6. numbers for the pseudoscalar
GF, chi4 = 1.1663787e-5, 0.07544                      # GeV^-2; fourth root of the susceptibility in GeV (85)
rho, d_v = 1.00913, 0.001565                          # fit of 78
vF = (sqrt(2)*GF)**-0.5
f_u = vF/2*sqrt(1 - d_v)
assert abs(f_u - 123.014) < 0.1                        # the finite value of 85
ratio = sqrt(2/(rho*(1 - d_v)))                        # m_A / m_12
print("6. f_u = %.1f GeV; m_A = %.4f m_12; QCD alone: F_a = %.1f GeV, m = %.0f keV (aligned), F_a = %.1f GeV, m = %.0f keV (split)"
      % (f_u, ratio, f_u/3, 1e6*chi4**2/(f_u/3), f_u, 1e6*chi4**2/f_u))
print("all checks passed")
