#!/usr/bin/env python3
"""Checks of Propositions 118.6 and 118.7 (results/118_third_lepton_moment.md): the light charged lepton on the weak sphere.

Run: OPENBLAS_NUM_THREADS=1 python3 paper/lepton_moment_weak_sphere.py     (NumPy only, three seconds)

1  mass operator on monopole harmonics, doublet of flux 2, singlet of flux 1, root = lowest harmonic of charge 1:
   lowest squared mass and residue against the rotor -Laplace + g (1 + cos theta), r = c0^2 x / g
2  exact series of x(g), c0^2(g) and rho(x) with rationals
3  d sum r / d p3 at fixed S and T: finite difference, divided difference and the third derivative of rho
4  three families with a general complex matrix X: residues equal rho(m_k^2)
"""
from fractions import Fraction as F
from math import factorial, pi, sqrt

import numpy as np

OK = []


def check(name, cond):
    assert cond, name
    OK.append(name)


def cg(j1, m1, j2, m2, j, m):
    """Clebsch-Gordan coefficient <j1 m1 j2 m2 | j m>"""
    if m1 + m2 != m or not abs(j1 - j2) <= j <= j1 + j2 or abs(m1) > j1 or abs(m2) > j2 or abs(m) > j:
        return 0.
    f = lambda x: factorial(int(round(x)))
    pre = sqrt((2 * j + 1) * f(j + j1 - j2) * f(j - j1 + j2) * f(j1 + j2 - j) / f(j1 + j2 + j + 1))
    pre *= sqrt(f(j + m) * f(j - m) * f(j1 - m1) * f(j1 + m1) * f(j2 - m2) * f(j2 + m2))
    total = 0.
    for k in range(int(j1 + j2 + j) + 2):
        d = [k, j1 + j2 - j - k, j1 - m1 - k, j2 + m2 - k, j - j2 + m1 + k, j - j1 - m2 + k]
        if min(d) > -1e-9:
            total += (-1) ** k / np.prod([float(f(x)) for x in d])
    return pre * total


def triple(j1, m1, q1, j2, m2, q2, j, m, q):
    """integral of conj(Y_q,j,m) Y_q1,j1,m1 Y_q2,j2,m2 for normalized harmonics of spin weight q"""
    return sqrt((2 * j1 + 1) * (2 * j2 + 1) / (4 * pi * (2 * j + 1))) * cg(j1, m1, j2, m2, j, m) * cg(j1, q1, j2, q2, j, q)


def blocks(n):
    """left doublet q=1/2, right doublet q=3/2, right singlet q=0, left singlet q=1; m = 1/2 for the doublet, 0 for the singlet"""
    ql, qr, ur, ul = [.5 + k for k in range(n + 1)], [1.5 + k for k in range(n)], [float(k) for k in range(n + 1)], [1. + k for k in range(n)]
    raising = lambda j, q: sqrt((j - q) * (j + q + 1))
    dq = np.array([[raising(a, .5) * (a == b) for b in qr] for a in ql])
    du = np.array([[raising(a, 0.) * (a == b) for b in ur] for a in ul])
    h = np.array([[triple(b, 0., 0., .5, .5, .5, a, .5, .5) for b in ur] for a in ql])
    g = np.array([[triple(b, 0., 1., .5, .5, .5, a, .5, 1.5) for b in ul] for a in qr])
    return dq, du, h, g


def light(s, parts):
    dq, du, h, g = parts
    M = np.block([[dq, s * h], [-s * g.T, du]])
    check_mixed = (M.T @ M)[:g.shape[0], g.shape[0]:][:-1, :-1]
    U, S, _ = np.linalg.svd(M)
    k = S.argmin()
    return S[k] ** 2, U[0, k] ** 2, abs(check_mixed).max()


def rotor(g, size=30):
    l = np.arange(size)
    off = l[1:] / np.sqrt((2 * l[1:] - 1) * (2 * l[1:] + 1.))
    w, v = np.linalg.eigh(np.diag(l * (l + 1.) + g) + g * (np.diag(off, 1) + np.diag(off, -1)))
    return w[0], v[0, 0] ** 2 * w[0] / g


# 1. full operator against the rotor
parts = blocks(12)
for g in (.1, .5, 1., 3., 8.):
    x, r, mixed = light(sqrt(4 * pi * g), parts)
    check("rotor at g = %.1f" % g, np.allclose((x, r), rotor(g), atol=1e-9) and mixed < 1e-9)

# 2. exact series; cos P_l = ((l+1) P_{l+1} + l P_{l-1})/(2l+1)
N = 8
energy, psi = [F(0)], [{0: F(1)}]
for n in range(1, N + 1):
    turned = {}
    for l, c in psi[n - 1].items():
        turned[l + 1] = turned.get(l + 1, F(0)) + c * F(l + 1, 2 * l + 1)
        if l:
            turned[l - 1] = turned.get(l - 1, F(0)) + c * F(l, 2 * l + 1)
    energy.append(turned.get(0, F(0)))
    right = {l: -c for l, c in turned.items()}
    for k in range(1, n):
        for l, c in psi[n - k].items():
            right[l] = right.get(l, F(0)) + energy[k] * c
    psi.append({l: c / F(l * (l + 1)) for l, c in right.items() if l and c})
norm = [sum(psi[i].get(l, F(0)) * psi[n - i].get(l, F(0)) * F(1, 2 * l + 1) for i in range(n + 1) for l in range(N + 2)) for n in range(N + 1)]
x = [F(0)] + [energy[n] + (n == 1) for n in range(1, N + 1)]
weight = [F(1)]
for n in range(1, N + 1):
    weight.append(-sum(norm[i] * weight[n - i] for i in range(1, n + 1)))
over = x[1:] + [F(0)]
r_of_g = [sum(weight[i] * over[n - i] for i in range(n + 1)) for n in range(N)]
M = 6
g_of_x = [F(0), F(1)]


def powers(series, count, size):
    out = [[F(1)] + [F(0)] * size]
    for _ in range(count):
        out.append([sum(out[-1][i] * (series[j - i] if j - i < len(series) else 0) for i in range(j + 1)) for j in range(size + 1)])
    return out


for n in range(2, M + 1):
    g_of_x.append(F(0))
    p = powers(g_of_x, n, n)
    g_of_x[n] = -sum(x[k] * p[k][n] for k in range(1, n + 1))
p = powers(g_of_x, M, M)
rho = [sum(r_of_g[k] * p[k][n] for k in range(M)) for n in range(M)]
check("series of x(g)", x[1:5] == [1, F(-1, 6), 0, F(11, 1080)])
check("series of rho", rho[:5] == [1, F(-1, 6), F(-1, 9), F(-7, 540), F(2, 135)])

# 3. the relation at fixed S and T
grid = np.linspace(1e-4, 6, 4001)
X, R = np.array([rotor(g, 14) for g in grid]).T
fit = np.polynomial.chebyshev.Chebyshev.fit(X, R, 24)
roots = lambda S, e2, P: np.sort(np.roots([1, -S, e2, -P]).real)
S, e2, P0, h = 1.2, .3, .01, 1e-5
numeric = (fit(roots(S, e2, P0 + h)).sum() - fit(roots(S, e2, P0 - h)).sum()) / (6 * h)
xs = roots(S, e2, P0)
divided = sum(fit.deriv(1)(xs[i]) / np.prod([xs[i] - xs[j] for j in range(3) if j != i]) for i in range(3)) / 3
third = fit.deriv(3)(np.linspace(xs[0], xs[2], 200)) / 6
check("relation (7)", abs(numeric - divided) < 1e-6 and third.min() < numeric < third.max())
small = [fit(roots(S * e, e2 * e * e, (P0 + d) * e ** 3)).sum() for e in (.05,) for d in (h, -h)]
check("coefficient at small masses", abs((small[0] - small[1]) / (6 * h * .05 ** 3) * 540 / -7 - 1) < .1)

# 4. three families, general X
rng = np.random.default_rng(118)
dq, du, hh, gg = blocks(6)
Xf = .8 * (rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))
one = np.eye(3)
big = np.block([[np.kron(dq, one), np.kron(hh, Xf)], [-np.kron(gg.T, Xf.conj().T), np.kron(du, one)]])
U, sv, _ = np.linalg.svd(big)
order = np.argsort(sv)[:3]
res = [np.sum(abs(U[:3, k]) ** 2) for k in order]                              # sum over the three neutrinos
check("three families", np.allclose(res, fit(sv[order] ** 2), atol=2e-6))

print("all %d checks pass" % len(OK))
print("rho(x) =", " ".join("%+d/%d x^%d" % (c.numerator, c.denominator, n) for n, c in enumerate(rho)))
print("d sum r / d p3 at S, e2, P = %.1f, %.1f, %.2f: %.6f, divided difference %.6f" % (S, e2, P0, numeric, divided))
print("three families, general X: m^2 a^2 =", np.round(sv[order] ** 2, 5), " residues", np.round(res, 6))
