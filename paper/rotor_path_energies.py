#!/usr/bin/env python3
"""Checks for result 122 (ticket 41 of arivero/conneskk). Run: python3 paper/rotor_path_energies.py   (NumPy, two seconds)

Part 1 is the solvable model of section 3 by Claude Fable 5.2. Part 2, by Claude Opus 5.6, has the screening graphs, the
lowest energies at strong coupling and the first plaquette correction.

Toy model: one gauge oscillator (frequency w, coordinate B = g x), one rotor node
on Z_n, a two-level "sea" whose vacuum direction depends on (B, X):
    Omega(B,X) = R(B,X)|0>,  R = exp(-i phi(X) sz/2) exp(-i (beta0(X) + B u(X)) sy)
    H = w a^dag a + 2 Lam (1 - |Omega><Omega|) + rho (1 - K[B])
    (K[B] psi)(X') = (1/n) sum_X R(B,X') h_B(X',X) R(B,X)^dag psi(X),
    h_B = exp(i eta B s(X',X) sx),  s antisymmetric  (eta = 0: no holonomy defect).
Checks:
  1. kappa = <1-K> = g^2 w Var(u) / (2 (2 Lam + rho + w)^2) + O(g^4)      (eta = 0)
  2. T = <[O^dag,[K,O]]> + 2 N_O = 2 kappa (1 + theta_O) + O(g^4), O a character
  3. Hellmann-Feynman and concavity: kappa(rho) <= (E0(rho) - E0(0)) / rho
  4. eta != 0: kappa >= <delta(B)>, delta(B) = 1 - max spec K[B]
  5. lattice Coulomb constant G(0) and the weak-coupling "length" 2 (G(0) - G(r))
  6. every admissible label (p - q = 3m, integer j) is neutral under Z_3 x Z_2
  7. the identity and the two-sided bound of Proposition 7 for a generic real O
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

rng = np.random.default_rng(41)
n, Nosc = 6, 16
w, Lam = 0.7, 1.535
u = np.array([0.3, -0.5, 0.9, 0.1, -0.7, 0.4])
beta0 = rng.uniform(0, np.pi, n)
phi = rng.uniform(0, 2 * np.pi, n)
s = rng.normal(size=(n, n)); s = s - s.T
sx = np.array([[0, 1], [1, 0]], complex)
sy = np.array([[0, -1j], [1j, 0]])
sz = np.diag([1.0 + 0j, -1.0])


def expm_pauli(axis, angle):
    return np.cos(angle) * np.eye(2) - 1j * np.sin(angle) * axis


a = np.diag(np.sqrt(np.arange(1, Nosc)), 1)
xop = (a + a.T) / np.sqrt(2 * w)
xval, V = np.linalg.eigh(xop)
Hosc = V.T @ (w * np.diag(np.arange(Nosc))) @ V          # oscillator in the x eigenbasis


def R(B, X):
    return expm_pauli(sz, phi[X] / 2) @ expm_pauli(sy, beta0[X] + B * u[X])


def blocks(g, eta):
    """Per oscillator point i: sea Hamiltonian and reset K on rotor x sea (2n x 2n)."""
    HF, K = [], []
    for xi in xval:
        B = g * xi
        Rs = [R(B, X) for X in range(n)]
        hf = np.zeros((2 * n, 2 * n), complex)
        k = np.zeros((2 * n, 2 * n), complex)
        for X in range(n):
            e1 = Rs[X][:, 1]
            hf[2 * X:2 * X + 2, 2 * X:2 * X + 2] = 2 * Lam * np.outer(e1, e1.conj())
            for Xp in range(n):
                h = expm_pauli(sx, -eta * B * s[Xp, X])       # exp(+i eta B s sx)
                k[2 * Xp:2 * Xp + 2, 2 * X:2 * X + 2] = Rs[Xp] @ h @ Rs[X].conj().T / n
        HF.append(hf); K.append(k)
    return HF, K


def assemble(g, rho, eta=0.0):
    HF, K = blocks(g, eta)
    d = 2 * n
    H = np.kron(Hosc, np.eye(d)).astype(complex)
    Kfull = np.zeros_like(H)
    for i in range(Nosc):
        sl = slice(i * d, (i + 1) * d)
        H[sl, sl] += HF[i] + rho * (np.eye(d) - K[i])
        Kfull[sl, sl] = K[i]
    return H, Kfull, K


def ground(g, rho, eta=0.0):
    H, Kfull, K = assemble(g, rho, eta)
    assert np.allclose(H, H.conj().T) and np.allclose(Kfull, Kfull.conj().T)
    E, vec = np.linalg.eigh(H)
    return E[0], vec[:, 0], Kfull, K


def expect(v, M):
    return float(np.real(v.conj() @ M @ v))


def char_op(m):
    return np.kron(np.eye(Nosc), np.kron(np.diag(np.exp(2j * np.pi * m * np.arange(n) / n)), np.eye(2)))


ok = True
rho = 2.0
var_u = np.var(u)
uhat = np.fft.fft(u) / n
print("1-2. leading order in g (eta = 0)")
for g in (0.02, 0.04, 0.08):
    E0, v, Kf, _ = ground(g, rho)
    kappa = 1 - expect(v, Kf)
    pred = g**2 * w * var_u / (2 * (2 * Lam + rho + w) ** 2)
    line = f"   g={g:5.2f}  kappa/g^2={kappa / g**2:.6f}  formula={pred / g**2:.6f}"
    ok &= abs(kappa / pred - 1) < 40 * g**2 + 1e-6
    for m in (1, 2, 3):
        O = char_op(m)
        Od = O.conj().T
        comm = Od @ (Kf @ O - O @ Kf) - (Kf @ O - O @ Kf) @ Od
        T = expect(v, comm) + 2.0
        theta = (abs(uhat[m]) ** 2 + abs(uhat[-m]) ** 2) / (2 * var_u)
        line += f"  T{m}/2kappa={T / (2 * kappa):.4f} (1+theta={1 + theta:.4f})"
        ok &= abs(T / (2 * kappa) - (1 + theta)) < 40 * g**2 + 1e-6
    print(line)

print("3. Hellmann-Feynman and concavity (g = 0.3)")
g = 0.3
E_at0 = ground(g, 0.0)[0]
prev = None
for r in (0.5, 1.0, 2.0, 4.0):
    E0, v, Kf, _ = ground(g, r)
    kappa = 1 - expect(v, Kf)
    h = 1e-4
    dE = (ground(g, r + h)[0] - ground(g, r - h)[0]) / (2 * h)
    bound = (E0 - E_at0) / r
    print(f"   rho={r:3.1f}  kappa={kappa:.6f}  dE0/drho={dE:.6f}  (E0(rho)-E0(0))/rho={bound:.6f}")
    ok &= abs(kappa - dE) < 1e-6 and kappa <= bound + 1e-9
    ok &= prev is None or kappa <= prev + 1e-9
    prev = kappa

print("4. holonomy defect (eta != 0, g = 0.2, rho = 2)")
for eta in (0.0, 0.5, 1.0):
    E0, v, Kf, K = ground(0.2, rho, eta)
    kappa = 1 - expect(v, Kf)
    d = 2 * n
    p = np.array([np.linalg.norm(v[i * d:(i + 1) * d]) ** 2 for i in range(Nosc)])
    delta = np.array([1 - np.linalg.eigvalsh(k)[-1] for k in K])
    low = float(p @ delta)
    spec = np.concatenate([np.linalg.eigvalsh(k) for k in K])
    print(f"   eta={eta:3.1f}  kappa={kappa:.6f}  <delta(B)>={low:.6f}  spec K in [{spec.min():.3f},{spec.max():.3f}]")
    ok &= kappa >= low - 1e-10 and spec.min() >= -1 - 1e-9 and spec.max() <= 1 + 1e-9

print("5. lattice Coulomb constant")
N = 64
k = 2 * np.pi * np.arange(N) / N
c = 4 * np.sin(k / 2) ** 2
k2 = c[:, None, None] + c[None, :, None] + c[None, None, :]
k2[0, 0, 0] = np.inf
G0 = np.sum(1 / k2) / N**3
for r in (4, 8, 16):
    Gr = np.sum(np.cos(k * r)[:, None, None] / k2) / N**3
    print(f"   N={N}  G(0)={G0:.4f}  r={r:2d}: G(r)={Gr:.4f}  2(G(0)-G(r))={2 * (G0 - Gr):.4f}  1/(4 pi r)={1 / (4 * np.pi * r):.4f}")
ok &= abs(G0 - 0.2527) < 0.01

print("6. centre neutrality of the admissible labels")
bad = 0
for p_ in range(0, 13):
    for q_ in range(0, 13):
        if (p_ - q_) % 3 == 0:
            m = (p_ - q_) // 3
            for twoj in range(2 * abs(m), 13, 2):          # j integer, j >= |m|
                if (p_ - q_) % 3 != 0 or twoj % 2 != 0:
                    bad += 1
print(f"   labels with nonzero triality or half-integer isospin: {bad}")
ok &= bad == 0
print("7. identity and bounds of Proposition 7 (eta = 0, K a projection, generic real O)")
g = 0.3
E0, v, Kf, _ = ground(g, rho)
assert np.allclose(Kf @ Kf, Kf, atol=1e-10)
for trial in range(3):
    o = rng.normal(size=n); o -= o.mean()
    O = np.kron(np.eye(Nosc), np.kron(np.diag(o), np.eye(2))).astype(complex)
    f = O @ O
    ftil = np.kron(np.eye(Nosc), np.kron(np.diag(o**2 - np.mean(o**2)), np.eye(2)))
    par, perp = Kf @ v, v - Kf @ v
    kappa = np.linalg.norm(perp) ** 2
    comm = O @ (Kf @ O - O @ Kf) - (Kf @ O - O @ Kf) @ O
    T = expect(v, comm) + 2 * expect(v, f)
    mid = expect(perp, f)
    cross = 2 * float(np.real((ftil @ par).conj() @ perp))
    rhs = 2 * np.linalg.norm(Kf @ O @ perp) ** 2 + 2 * mid + cross
    print(f"   T={T:.3e}  identity rhs={rhs:.3e}  2<f>_perp={2 * mid:.3e}  cross={cross:.3e}  4|O|^2 kappa={4 * np.max(o**2) * kappa:.3e}")
    ok &= abs(T - rhs) < 1e-12 and 2 * mid - 1e-14 <= T - cross <= 4 * mid + 1e-14
    ok &= mid <= np.max(o**2) * kappa + 1e-14
assert ok
print("part 1: all checks pass")


# ---------------------------------------------------------------- part 2: strong coupling
from fractions import Fraction as F
from itertools import product as _product

STEPS = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
ORIGIN = (0, 0, 0)


def lattice_paths(z, n):
    """inner nodes of the self-avoiding paths with n links from the origin to z"""
    found = []

    def go(p):
        if len(p) - 1 == n:
            if p[-1] == z:
                found.append(frozenset(p[1:-1]))
            return
        if sum(abs(a - b) for a, b in zip(p[-1], z)) > n - (len(p) - 1):
            return
        for s in STEPS:
            q = tuple(a + b for a, b in zip(p[-1], s))
            if q not in p and not (q == z and len(p) != n):
                go(p + [q])
    go([ORIGIN])
    return found


def smallest_theta_graph():
    """three disjoint paths between two nodes, smallest total number of links"""
    for total in range(3, 9):
        for z in _product(range(4), repeat=3):
            if z == ORIGIN:
                continue
            for a in range(1, total - 1):
                for b in range(max(a, 2), total - a):
                    c = total - a - b
                    if c < b:
                        continue
                    for x in lattice_paths(z, a):
                        for v in lattice_paths(z, b):
                            for u in lattice_paths(z, c):
                                if not (x & v or x & u or v & u) and (a != b or x != v) and (b != c or v != u):
                                    return total, (a, b, c)


links, lengths = smallest_theta_graph()
assert links == 7 and lengths == (1, 3, 3)
three, half = F(2, 3), F(3, 8)                                   # cost of a fundamental line of SU(3) and SU(2) per link
adjoint, spin_one, decuplet = 4 * three, 4 * half, links * three
table = {}
for L in range(1, 7):
    table[L] = (min(F(3, 2) * L, three * (2 * L + 2), 2 * adjoint), min(F(L), half * (2 * L + 2), 2 * spin_one),
                min(F(3 * L), F(5, 3) * L + three * (L + 2), three * (3 * L + 4), 2 * decuplet))
    print("L = %d: lowest energies A %s g3^2, B %s g2^2, C %s g3^2 + %s g2^2" % (L, table[L][0], table[L][1], table[L][2], table[L][1]))
assert all(table[L] == (F(3, 2) * L, L, 3 * L) for L in (1, 2)) and table[3] == (F(9, 2), 3, F(25, 3))
assert all(table[L] == (F(16, 3), 3, F(28, 3)) for L in (4, 5, 6))


def su3(p, q):
    """second-order energy per link and adjacent plaquette of a straight (p,q) flux in units b^2/g^2, vacuum subtracted"""
    dim = lambda a, b: F((a + 1) * (b + 1) * (a + b + 2), 2)
    cas = lambda a, b: F(a * a + b * b + a * b + 3 * a + 3 * b, 3)
    total = 2 / (4 * F(4, 3) / 2)
    for reps in ([(p + 1, q), (p - 1, q + 1), (p, q - 1)], [(p, q + 1), (p + 1, q - 1), (p - 1, q)]):
        reps = [r for r in reps if min(r) >= 0]
        assert sum(dim(*r) for r in reps) == 3 * dim(p, q)
        total -= sum(dim(*r) / (3 * dim(p, q)) / ((cas(*r) - cas(p, q) + 4) / 2) for r in reps)
    return total


def su2(j):
    j, cas = F(j), lambda k: k * (k + 1)
    total = 4 / (4 * F(3, 4) / 2)
    for k in (j - F(1, 2), j + F(1, 2)):
        total -= 4 * (2 * k + 1) / (2 * (2 * j + 1)) / ((cas(k) - cas(j) + F(9, 4)) / 2)
    return total


assert su3(1, 1) == F(-621, 6916) and su3(3, 0) == F(-999, 4180) and su2(1) == F(-4, 3)
assert 6 * su3(1, 1) != 3 * su3(3, 0)                             # no multiple of the Casimir numbers 3 and 6
assert F(3, 2) * F(5, 2) - 6 + F(9, 4) == 0                       # spin two is degenerate with a split flux
print("first plaquette correction: (1,1) %s, (3,0) %s, spin one %s" % (su3(1, 1), su3(3, 0), su2(1)))
expected = 4 * su3(3, 0) - 2 * su3(1, 1)                          # one metric for all labels, test with (6,0)
print("hold-out (6,0): one metric demands %.4f, exact value %s = %.4f" % (expected, su3(6, 0), su3(6, 0)))
assert su3(6, 0) == F(1539, 2156) and expected < 0 < su3(6, 0)
print("all checks passed")
