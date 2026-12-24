"""Checks for results/129: S^9 modulo SU(2), the two ends of the pairing sphere, loops of n links, harmonics of the flavour five. Runs in a few seconds."""
import itertools, math
from fractions import Fraction as Fr
import numpy as np
rng = np.random.default_rng(3); ok = True
def check(name, cond):
    global ok; ok &= bool(cond); print(("pass  " if cond else "FAIL  ") + name)
# 1. ball: density of |z| for a uniform X, and the quotient metric of a random tangent vector
n = 400000; g = rng.normal(size=(n, 5)) + 1j * rng.normal(size=(n, 5)); X = g / np.linalg.norm(g, axis=1, keepdims=True); r2 = (abs(X[:, :3]) ** 2).sum(1)
check("moments of |z|^2 on S^9 against density (1-r^2) d^6z", max(abs((r2 ** k).mean() - (6 / (6 + 2 * k) - 6 / (8 + 2 * k)) / (1 - 6 / 8)) for k in (1, 2, 3)) < 2e-3)
x = X[0]; v = rng.normal(size=5) + 1j * rng.normal(size=5); v -= x * np.vdot(x, v).real; w = x[3:]; pauli = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]; O = np.array([1j * p @ w for p in pauli]); G = np.array([[np.vdot(a, b).real for b in O] for a in O]); c = np.linalg.solve(G, [np.vdot(a, v[3:]).real for a in O]); h = v.copy(); h[3:] -= c @ O
z = x[:3]; rr = np.vdot(z, z).real; dz = v[:3]; dr = np.vdot(z, dz).real / math.sqrt(rr); sphere = np.vdot(dz, dz).real - dr ** 2 + dr ** 2 / (1 - rr)
check("quotient metric equals the metric of S^6 in the coordinate z", abs(np.vdot(h, h).real - sphere) < 1e-12)
# 2. phases that leave the pairing at each end neutral. columns nu^c d^c l u^c Q e^c X
Z = [[1, 1, 0, 0, 0, 0, 1], [0, 1, 0, 1, 0, 0, -1], [0, 0, 1, 0, 1, 0, -1], [0, 0, 0, 1, 0, 1, 1], [0, 0, 0, 0, 2, 0, 1]]; W = [[0, 0, 0, 1, 1, 0, 1], [0, 1, 0, 0, 1, 0, -1], [0, 0, 1, 0, 0, 1, -1], [1, 0, 1, 0, 0, 0, 1]]
Y = [0, Fr(1, 3), Fr(-1, 2), Fr(-2, 3), Fr(1, 6), 1]; B = [0, Fr(-1, 3), 0, Fr(-1, 3), Fr(1, 3), 0]; L = [-1, 0, 1, 0, 0, -1]; dot = lambda r, q: sum(a * b for a, b in zip(r, q))
check("colour end: rank 5, so two phases; Y with z = -1/3 and B-L with z = -2/3", np.linalg.matrix_rank(Z) == 5 and all(dot(r, Y + [Fr(-1, 3)]) == 0 for r in Z) and all(dot(r, [b - l for b, l in zip(B, L)] + [Fr(-2, 3)]) == 0 for r in Z))
check("colour end: B alone is broken for every charge of z", all(any(dot(r, B + [q]) != 0 for r in Z) for q in [Fr(k, 6) for k in range(-12, 13)]))
check("weak end: rank 4, so three phases Y, B, L", np.linalg.matrix_rank(W) == 4 and all(dot(r, Y + [Fr(1, 2)]) == 0 for r in W) and all(dot(r, B + [0]) == 0 and dot(r, L + [0]) == 0 for r in W))
mult = [1, 3, 2, 3, 6, 1]; check("SU(2)^2 B anomaly: 3 quark doublets of B = 1/3", 3 * Fr(1, 3) == 1)
# 3. index of each multiplet on a four-torus bundle (n3, n2, n1) from whole multiples of the five terms, no net phase of z
good = True
for n3, n2, n1 in itertools.product(range(-3, 4), repeat=3):
    want = [0, n3 + n1, n2 + n1, n3 + 2 * n1, 2 * n3 + 3 * n2 + 3 * n1, n1]; c = [0, n3 + n1, n2 + n1, n1, n3 + n2 + n1]; got = [sum(c[i] * Z[i][j] for i in range(5)) for j in range(7)]; good &= got[:6] == want and got[6] == 0
check("instanton numbers are whole multiples of the five terms and leave z neutral", good)
# 4. loops of n links: tr(M^n T^2)
u = Fr(3, 7); M = [(1 - u) / 3] * 3 + [u / 2] * 2; y = [Fr(-1, 3)] * 3 + [Fr(1, 2)] * 2
check("tr(M^n Y^2) = tr(M^n t_2^2) + (2/3) tr(M^n t_3^2) for n = 1..8", all(sum(m ** k * q * q for m, q in zip(M, y)) == M[4] ** k / 2 + Fr(2, 3) * M[0] ** k / 2 for k in range(1, 9)))
R = 1 / 1.104; print("      weak share for g3^2/g2^2 = 1.104: n = 1: %.3f, n = 4: %.3f" % tuple(2 / (2 + 3 * R ** (1 / k)) for k in (1, 4)))
# 5. quadratic harmonics on S^9 for the flavour five (d,s,b | u,c): dimensions and charges
q = [Fr(-1, 3)] * 3 + [Fr(2, 3)] * 2; pairs = [q[i] + q[j] for i in range(5) for j in range(i, 5)]; mes = [q[i] - q[j] for i in range(5) for j in range(5)]; ch = pairs + [-a for a in pairs] + mes
check("54 = 15 + 15 + 24, six of them with charge 4/3", len(ch) - 1 == 54 and sum(abs(a) == Fr(4, 3) for a in ch) == 6)
check("on S^5 x S^3: 20 + 24 + 9 + 1", (6 * 7 // 2 - 1, 6 * 4, 4 * 5 // 2 - 1) == (20, 24, 9) and 20 + 24 + 9 + 1 == 54)
kinds = {"dd": (2, 0), "ud": (1, 1), "u dbar": (-1, 1), "uu": (0, 2)}; good = all(not (all(a * k[0] + b * k[1] == 0 for m, k in kinds.items() if m != "uu") and b * 2 != 0) for a in range(-6, 7) for b in range(-6, 7) if (a, b) != (0, 0)); check("no phase quotient keeps dd, ud and u dbar and removes uu", good)
print("all checks passed" if ok else "SOME CHECKS FAILED")
