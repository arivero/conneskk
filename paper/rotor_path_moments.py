"""First spectral moments of a rotor path operator. Checks of results/116.

1. electric eigenvalues, norms and zero averages of the harmonics A, B, C, AA, BB, CC
2. the three inferred lengths with the endpoint term 8/L, and the combinations that isolate it
3. the inequalities of 116.1 for random states and random reset kernels in a finite model
"""
from fractions import Fraction as F
import numpy as np

# 1. labels (p, q, j): eigenvalue g3^2 C3 + g2^2 C2
C3 = lambda p, q: F(p * p + p * q + q * q, 3) + p + q
C2 = lambda j: F(j * (j + 1))
labels = {"A": (1, 1, 0), "B": (0, 0, 1), "C": (3, 0, 1), "AA": (2, 2, 0), "BB": (0, 0, 2), "CC": (6, 0, 2)}
lam = {k: (C3(p, q), C2(j)) for k, (p, q, j) in labels.items()}                          # coefficients of g3^2 and g2^2
print({k: tuple(map(str, v)) for k, v in lam.items()})
t3 = lambda n: F(2, (n + 1) * (n + 2))                                                    # average of |u|^(2n) for a unit vector of C^3
t2 = lambda n: F(1, n + 1)                                                                # the same for C^2
poly = {"A": ([F(-1, 3), 1], t3), "B": ([F(-1, 2), 1], t2), "AA": ([F(1, 10), F(-4, 5), 1], t3), "BB": ([F(1, 6), -1, 1], t2)}
for k, (c, m) in poly.items():
    assert sum(a * m(i) for i, a in enumerate(c)) == 0                                    # zero average over one endpoint
    norm = sum(a * b * m(i + j) for i, a in enumerate(c) for j, b in enumerate(c))
    print("norm of O_%s: %s" % (k, norm))
assert sum(a * t3(i + 1) for i, a in enumerate(poly["AA"][0])) == 0 == sum(a * t2(i + 1) for i, a in enumerate(poly["BB"][0]))
assert t3(3) * t2(2) == F(1, 30)

# 2. moments mu = lambda + d for a common endpoint term d
comb = lambda w: tuple(sum(c * lam[k][i] for k, c in w.items()) for i in (0, 1)) + (sum(w.values()),)
assert comb({"C": 1, "A": -2, "B": -1}) == (0, 0, -2)                                     # closure of the electric metric: -2 d
assert comb({"C": 1, "A": -1, "B": F(-1, 2)}) == (3, 1, F(-1, 2))                          # R^-2 = 3 g3^2 + g2^2 - d/2
assert comb({"CC": 1, "C": -4, "A": 2, "B": 1}) == (0, 0, 0)                              # the proposed hold-out does not see d
assert comb({"A": F(8, 5), "AA": F(-3, 5)}) == (0, 0, 1) == comb({"B": F(3, 2), "BB": F(-1, 2)})
print("d = (8 mu_A - 3 mu_AA)/5 = (3 mu_B - mu_BB)/2;  mu_C - 2 mu_A - mu_B = -2 d;  hold-out CC blind to d")
for L in (16, 32):
    print("mu_A = mu_B = 2, L = %d: mu_C - 2 mu_A - mu_B = %s" % (L, F(-16, L)))
g2 = 1e-4
print("g3 = g2 = 0.01: inferred R^-2 positive for L > %.0f, electric eigenvalue of A above the endpoint term for L > %.0f" % (4 / (4 * g2), 8 / (3 * g2)))

# 3. finite model: m rotor positions with uniform weight, fermion space of dimension f, spectators s
rng = np.random.default_rng(6)


def unitary(n):
    q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    return q * (np.diag(r) / abs(np.diag(r)))


worst = np.zeros(3)
for trial in range(400):
    m, f, s = rng.integers(2, 7), rng.integers(1, 4), rng.integers(1, 4)
    G = [[unitary(f) for _ in range(m)] for _ in range(s)]
    noise = rng.choice([0, 0.05, 1.0])
    W = np.zeros((s, m, m, f, f), complex)                                               # W(X, X') = G(X) e^{iA} G(X')^+, W(X', X) = W(X, X')^+
    for z in range(s):
        for a in range(m):
            for b in range(a, m):
                h = rng.normal(size=(f, f)) + 1j * rng.normal(size=(f, f))
                w, v = np.linalg.eigh((h + h.conj().T) * noise * (a != b))
                W[z, a, b] = G[z][a] @ (v * np.exp(1j * w)) @ v.conj().T @ G[z][b].conj().T
                W[z, b, a] = W[z, a, b].conj().T
    K = lambda P: np.einsum("zabij,zbj->zai", W, P) / m
    P = np.array([[G[z][a] @ np.ones(f) for a in range(m)] for z in range(s)]) + rng.choice([0, 0.1, 1.0]) * (rng.normal(size=(s, m, f)) + 1j * rng.normal(size=(s, m, f)))
    dot = lambda x, y: np.vdot(x, y) / m
    P = P / np.sqrt(dot(P, P).real)
    kap = max(0, 1 - dot(P, K(P)).real)
    fn = rng.normal(size=(s, m))
    mean = (fn.mean(1)[:, None] * (abs(P) ** 2).sum(2)).sum() / m
    dev = abs((fn * (abs(P) ** 2).sum(2)).sum() / m - mean)
    O = rng.normal(size=(s, m)) + 1j * rng.normal(size=(s, m))
    O = O - O.mean(1)[:, None]
    OP = O[:, :, None] * P
    top = abs(O).max()
    Os = O.conj()[:, :, None] * P
    double = (dot(OP, K(OP)) + dot(Os, K(Os)) - 2 * dot((abs(O) ** 2)[:, :, None] * P, K(P)).real).real
    N = dot(OP, OP).real
    if kap < 1e-12:
        assert dev < 1e-6 and abs(double + 2 * N) < 1e-6
    else:
        worst = np.maximum(worst, [dev / (2 * abs(fn).max() * (np.sqrt(kap) + kap)), np.sqrt(dot(K(OP), K(OP)).real) / (top * np.sqrt(2 * kap)), abs(double + 2 * N) / (4 * top ** 2 * np.sqrt(2 * kap))])
print("largest ratios to the three bounds: %.3f %.3f %.3f" % tuple(worst))
assert worst.max() <= 1
print("all assertions hold")
