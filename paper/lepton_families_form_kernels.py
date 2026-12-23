"""Checks for results/124_lepton_families_as_form_kernels.md (ticket 37).

Run:  OPENBLAS_NUM_THREADS=1 python3 lepton_families_form_kernels.py      (Python 3 with NumPy and SciPy, a few seconds, nothing is written)
Blocks: 1 kernels on the projective plane, 2 the family algebra and the overlap matrix, 3 restricted Higgs classes,
4 the scout with other family groups, 5 a nonnegative density on a family sphere, 6 the measured masses.
"""
from fractions import Fraction as F
from itertools import combinations
from math import comb, cos, pi, sqrt

import numpy as np
from scipy.optimize import least_squares

rng = np.random.default_rng(37)
sv = lambda X: np.sort(np.linalg.svd(X, compute_uv=False))          # ascending singular values


# ---------------------------------------------------------------- 1. kernels on the projective plane (Bott)
def h(q, p, k, n=2):
    """dim H^q(P^n, Omega^p(k)) by Bott's formula."""
    if q == 0 and 0 <= p <= n and k > p:
        return comb(k + n - p, k)*comb(k - 1, p)
    if k == 0 and p == q:
        return 1
    if q == n and k < p - n:
        return comb(-k + p, -k)*comb(-k - 1, n - p)
    return 0


singlets = [(q, p, k) for p in range(3) for k in range(-9, 10) for q in range(3) if h(q, p, k) == 1]
# Omega^2(k) = O(k-3) and Omega^0(k) = O(k): the three bundles are O, Omega^1 and K = O(-3), each listed once or twice
assert set(singlets) == {(0, 0, 0), (1, 1, 0), (2, 2, 0), (0, 2, 3), (2, 0, -3)}
lines = {k: [h(q, 0, k) for q in range(3)] for k in range(-9, 10)}
assert [k for k, d in lines.items() if sum(d) == 1] == [-3, 0]
assert sum(h(p, p, 0) for p in range(3)) == 3                         # Euler number of the plane
# weak sphere: kernel at vortex charge N has N states of different axial weight, hence different electric charge
for N in (1, 2, 3):
    charges = {F(2*j + 1, 2) - F(N, 2) + F(-1, 2) for j in range(N)}
    assert len(charges) == N
# Bott for SU(3)/U(2): weights (a, b) in fundamental coordinates, the Levi root is the second one, rho = (1, 1)
def bott(lam):
    orbit = {(lam[0] + 1, lam[1] + 1): 0}
    frontier = list(orbit)
    while frontier:
        nxt = []
        for a, b in frontier:
            for img in ((-a, a + b), (a + b, -b)):
                if img not in orbit:
                    orbit[img] = orbit[(a, b)] + 1
                    nxt.append(img)
        frontier = nxt
    return sorted((length, b) for (a, b), length in orbit.items() if b > 0)     # (degree, rank of the bundle)


assert bott((0, 0)) == [(0, 1), (1, 2), (2, 1)]                       # O, Omega^1, K for the singlet
assert bott((1, 0)) == [(0, 1), (1, 3), (2, 2)] and bott((0, 1)) == [(0, 2), (1, 3), (2, 1)]
assert all(len(bott((a, b))) == 3 for a in range(4) for b in range(4))
print("1. colour-singlet kernels on the plane: O (degree 0), Omega^1 (degree 1), K (degree 2); line bundles give two; count 3;")
print("   every colour representation has three bundles, of ranks 1, 3, 2 for the triplet")

# ---------------------------------------------------------------- 2. forms on C^2: norms, Lefschetz triple, overlap matrix
# real orthonormal coframe e1..e4, omega = e1 e2 + e3 e4; exterior algebra as vectors indexed by subsets
subsets = [c for r in range(5) for c in combinations(range(4), r)]
index = {s: i for i, s in enumerate(subsets)}


def wedge_matrix(form):
    M = np.zeros((16, 16))
    for s, i in index.items():
        for t, c in form.items():
            if set(s) & set(t):
                continue
            merged = list(t) + list(s)
            sign = 1
            for a in range(len(merged)):
                for b in range(a + 1, len(merged)):
                    if merged[a] > merged[b]:
                        sign = -sign
            M[index[tuple(sorted(merged))], i] += sign*c
    return M


Lw = wedge_matrix({(0, 1): 1., (2, 3): 1.})
one = np.zeros(16)
one[index[()]] = 1
w1, w2 = Lw @ one, Lw @ Lw @ one/2
assert abs(w1 @ w1 - 2) < 1e-12 and abs(w2 @ w2 - 1) < 1e-12          # |omega|^2 = 2, omega^2/2 is the unit volume form
basis = np.column_stack([one, w1/sqrt(2), w2])                         # orthonormal harmonic forms 1, omega, omega^2
Lf = basis.T @ Lw @ basis
S = np.diag([1., 1.], -1)                                              # lower shift
assert np.allclose(Lf, sqrt(2)*S)
Jz = (Lf @ Lf.T - Lf.T @ Lf)/2
assert np.allclose(Jz, np.diag([-1., 0., 1.]))                         # [L, Lambda] is the degree: a spin-one triple


def X(h0, h1, h2):
    """Wedge product with h0 + h1 omega + h2 omega^2/2 on the orthonormal harmonic forms."""
    return h0*np.eye(3) + h1*Lf + h2*(Lf @ Lf)/2


z = rng.normal(size=3) + 1j*rng.normal(size=3)
assert np.allclose(X(*z), [[z[0], 0, 0], [sqrt(2)*z[1], z[0], 0], [z[2], sqrt(2)*z[1], z[0]]])
assert abs(np.prod(sv(X(*z))) - abs(z[0])**3) < 1e-10                  # product of the masses = |h0|^3
print("2. family algebra C[x]/(x^3): L = sqrt2 S, spin one of the Lefschetz algebra; det X(h) = h0^3")

# ---------------------------------------------------------------- 3. restricted Higgs classes
unit = lambda m: m/m[-1]
assert np.allclose(unit(sv(X(1, 0, 0))), [1, 1, 1]) and np.allclose(unit(sv(X(0, 1, 0))), [0, 1, 1])
assert np.allclose(unit(sv(X(0, 0, 1))), [0, 0, 1])
for _ in range(20):
    t = rng.normal() + 1j*rng.normal()
    for m in (sv(X(1, 0, t)), sv(X(1, t, t*t))):                       # (h0, h2) alone, and h = exp(t omega)
        assert abs(m[1]**2 - m[0]*m[2]) < 1e-9*m[2]**2
    assert sv(X(0, 1, t))[0] < 1e-12                                   # (h1, h2): one massless family
ratio = min(sv(X(1, t, 0))[1]/sv(X(1, t, 0))[2] for t in np.linspace(0, 40, 4001))
assert 0.68 < ratio < 0.70
print("3. one class: (1,1,1), (0,1,1), (0,0,1); (h0,h2) and exp(t omega): m2^2 = m1 m3; (h0,h1): m2/m3 >= %.3f; (h1,h2): m1 = 0" % ratio)

# ---------------------------------------------------------------- 6a. measured masses at M_Z (Huang and Zhou, arXiv:2009.04851, Tables 2 and 3, full SM), MeV
DATA = {"leptons": (0.48307, 101.766, 1728.56), "up": (1.23, 620., 168260.), "down": (2.67, 53.16, 2839.)}


def fit(target):
    """Real or complex (h1, h2) at h0 = 1 with the mass ratios of the target."""
    goal = np.log([target[0]/target[2], target[1]/target[2]])

    def res(p):
        m = sv(X(1., p[0], p[1] + 1j*p[2]))
        return np.log([m[0]/m[2], m[1]/m[2]]) - goal
    best = None
    for _ in range(60):
        r = least_squares(res, rng.normal(size=3)*np.array([3., 30., 30.]), xtol=1e-14, ftol=1e-14)
        if best is None or r.cost < best.cost:
            best = r
    return best


for name, m in DATA.items():
    r = fit(m)
    assert r.cost < 1e-12, (name, r.cost)                              # three classes reach every sector (log ratios to 1e-6)
print("   three classes with one phase reproduce the lepton, up and down ratios: the full set predicts no ratio")

# ---------------------------------------------------------------- 4. scout: family groups SO(3) and SU(3) on a three-dimensional family space
eps = np.zeros((3, 3, 3))
for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    eps[a, b, c], eps[a, c, b] = 1, -1
for _ in range(20):
    v = rng.normal(size=3) + 1j*rng.normal(size=3)
    assert np.allclose(unit(sv(np.einsum("a,abc->bc", v, -1j*eps))), [0, 1, 1])        # J = 1, and the antitriplet
    A = rng.normal(size=(3, 3))
    A = A + A.T
    A -= np.trace(A)/3*np.eye(3)
    m = sv(A)
    assert abs(m[2] - m[1] - m[0]) < 1e-12                                              # real traceless harmonic
    Hm = rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3))
    Hm = Hm + Hm.conj().T
    Hm -= np.trace(Hm)/3*np.eye(3)
    m = sv(Hm)
    assert abs(m[2] - m[1] - m[0]) < 1e-12                                              # Hermitian octet
    a, b = rng.normal(), rng.normal()
    m = sv(a*np.eye(3) + b*np.diag([1., 0., -1.]))
    assert np.allclose(m, np.sort([abs(a), abs(a + b), abs(a - b)]))                    # J = 0 and J = 1, Hermitian
    # complex symmetric traceless with prescribed singular values s1 <= s2 <= s3
    s = np.sort(rng.uniform(0.01, 1, size=3))
    rho = s[2] - s[1] + (s[2] + s[1] - (s[2] - s[1]))*rng.uniform()
    rho = max(rho, s[0])
    c = s[0]/rho
    phi = np.arccos((rho**2 - s[1]**2 - s[2]**2)/(2*s[1]*s[2]))                         # |s2 + s3 e^{i phi}| = rho
    block = np.array([[c, 1j*sqrt(1 - c*c)], [1j*sqrt(1 - c*c), c]])
    D = np.diag([1., np.exp(1j*phi/2)])
    W = np.zeros((3, 3), complex)
    W[0, 0] = -(s[1] + s[2]*np.exp(1j*phi))/rho                                         # unit modulus
    W[1:, 1:] = D @ block @ D
    assert np.allclose(W, W.T) and np.allclose(W @ W.conj().T, np.eye(3))
    # Takagi factor U with U^T U = W: U = sqrt(W) is symmetric
    val, vec = np.linalg.eig(W)
    U = vec @ np.diag(np.sqrt(val)) @ np.linalg.inv(vec)
    assert np.allclose(U @ U, W) and np.allclose(U, U.T, atol=1e-8)
    Xs = U.conj() @ np.diag(s) @ U.conj().T                                              # symmetric, singular values s
    assert np.allclose(Xs, Xs.T, atol=1e-8) and abs(np.trace(Xs)) < 1e-8 and np.allclose(sv(Xs), s, atol=1e-8)
    Pc = np.roll(np.eye(3), 1, axis=0)
    assert abs(np.trace(np.diag(s) @ Pc)) < 1e-15 and np.allclose(sv(np.diag(s) @ Pc), s)   # complex octet
print("4. scout: J=1 and antitriplet (0,1,1); real traceless harmonic m3 = m1 + m2; J=0 with J=1: |a|, |a+b|, |a-b|;")
print("   complex J=2, complex octet and sextet reach every triple")

# ---------------------------------------------------------------- 5. nonnegative zonal density on a spin-one family sphere
zs, ws = np.polynomial.legendre.leggauss(200)
ws = ws/2
dens = {+1: 0.75*(1 + zs)**2, 0: 1.5*(1 - zs**2), -1: 0.75*(1 - zs)**2}
for _ in range(200):
    hpos = np.abs(rng.normal(size=zs.size))*np.exp(rng.normal()*4*zs)
    m = {k: ws @ (d*hpos) for k, d in dens.items()}
    assert m[0]**2 <= 4*m[1]*m[-1]*(1 + 1e-12)
    hmon = np.cumsum(np.abs(rng.normal(size=zs.size)))                  # increasing in the height
    m = {k: ws @ (d*hmon) for k, d in dens.items()}
    assert m[1] >= m[0] >= m[-1]
q = 1 - 1e-4                                                           # heat kernel near a point: q = exp(-2s)
mp, m0, mm = 1 + 1.5*q + 0.5*q**3, 1 - q**3, 1 - 1.5*q + 0.5*q**3
assert abs(m0**2/(mp*mm) - 2) < 1e-3
print("5. nonnegative zonal density: m0^2 <= 4 m+ m-; increasing density orders m+ >= m0 >= m-; heat kernel gives the factor 2")

# ---------------------------------------------------------------- 7. general coupling, quantum product, grading
# B: L and its adjoint generate every matrix on the three harmonic forms
words, frontier = [np.eye(3)], [np.eye(3)]
for _ in range(4):
    frontier = [g @ w for w in frontier for g in (Lf, Lf.T)]
    words += frontier
assert np.linalg.matrix_rank(np.array([w.ravel() for w in words])) == 9
# A2: quantum product x^3 = q in the orthonormal classes 1, x = omega/sqrt2, x^2 = omega^2/2
def Mq(qv):
    M = S.astype(complex)
    M[0, 2] = qv
    return M


for _ in range(10):
    qv = rng.uniform(0.05, 1)*np.exp(1j*rng.uniform(0, 2*pi))
    M = Mq(qv)
    assert np.allclose(M @ M @ M, qv*np.eye(3))
    assert np.allclose(sv(M), [abs(qv), 1, 1]) and np.allclose(sv(M @ M), [abs(qv), abs(qv), 1])
    a, b, c = rng.normal(size=3) + 1j*rng.normal(size=3)
    assert abs(np.linalg.det(a*np.eye(3) + b*M + c*M @ M) - (a**3 + b**3*qv + c**3*qv**2 - 3*a*b*c*qv)) < 1e-9
    th = rng.uniform(0, 2*pi)
    U = Mq(np.exp(1j*th))
    ev = np.sort(np.linalg.eigvalsh(1.3*np.eye(3) + 0.4*(U + U.conj().T)))
    assert np.allclose(ev, np.sort([1.3 + 0.8*cos((th + 2*pi*k)/3) for k in range(3)]))
# any three real numbers are a + b cos(delta + 2 pi k/3): no condition
x3 = rng.normal(size=3)
zc = x3 @ np.exp(-2j*pi*np.arange(3)/3)
a3, b3, d3 = x3.mean(), 2*abs(zc)/3, np.angle(zc)
assert np.allclose(x3, [a3 + b3*cos(d3 + 2*pi*k/3) for k in range(3)])
# the cosine form with rho = sqrt2 is measured for the roots of the masses, with masses themselves rho is 1.83
ml = np.array(DATA["leptons"])
rho = lambda v: sqrt(6*(v**2).sum()/v.sum()**2 - 2)
assert abs(rho(np.sqrt(ml)) - 1.4167) < 1e-3 and abs(rho(ml) - 1.835) < 2e-3
# C: index of the form twist with the two gradings, and the anomaly of the pattern (L, R, L)
assert sum(h(p, p, 0) for p in range(3)) == 3 and sum((-1)**p*h(p, p, 0) for p in range(3)) == 1
lep = {"v4": F(7, 12), "xv3": F(-3)}                   # one lepton family of 90.1; a mirror family has the opposite sign
qua = {"v4": F(7, 4), "xv3": F(3)}
net = {k: 3*qua[k] + (2 - 1)*lep[k] for k in lep}
assert net["v4"] == F(35, 6) and net["xv3"] == 6
print("7. L and its adjoint generate all nine matrices; quantum classes give (|q|,1,1) and (|q|,|q|,1); circulant eigenvalues as stated;")
print("   index 3 with the total-degree grading and 1 with the spinor grading; pattern (L,R,L) leaves v^4 coefficient 35/6 and x v^3 term 6")

# ---------------------------------------------------------------- 6b. tests on the measured masses
print("6. masses at M_Z:              m1/m3       m2/m3    m2^2/(m1 m3)  (m1+m2)/m3    T/S^2     p3/S^3")
for name, (m1, m2, m3) in DATA.items():
    S2, T, p3 = m1**2 + m2**2 + m3**2, m1**4 + m2**4 + m3**4, m1**6 + m2**6 + m3**6
    print("   %-8s               %.3e   %.5f   %8.3f      %.5f     %.6f  %.6f"
          % (name, m1/m3, m2/m3, m2*m2/(m1*m3), (m1 + m2)/m3, T/S2**2, p3/S2**3))
me, mmu, mtau = DATA["leptons"]
r = np.sqrt([me, mmu, mtau])
Q = (me + mmu + mtau)/r.sum()**2
# sqrt(m_k) = mu0 (1 + rho cos(delta + 2 pi k/3)) with tau, e, mu at k = 0, 1, 2, as in result 118
delta = -np.angle(r[2] + r[0]*np.exp(2j*pi/3) + r[1]*np.exp(4j*pi/3))
mean_h0 = (me*mmu*mtau)**(1/3)
print("   leptons: quotient %.5f, root angle %.5f (2/9 = %.5f), |h0| = (m_e m_mu m_tau)^(1/3) = %.2f MeV" % (Q, delta, 2/9, mean_h0))
assert abs(Q - 0.66781) < 2e-4 and abs(delta - 0.2211) < 2e-3
ratios = {k: v[1]**2/(v[0]*v[2]) for k, v in DATA.items()}
assert ratios["leptons"] > 4 > ratios["up"] > 1 > ratios["down"]
for pattern, m in (("(1,1,1)", (1, 1, 1)), ("(0,1,1)", (0, 1, 1)), ("(0,0,1)", (0, 0, 1)), ("(1,1,2)", (1, 1, 2))):
    S2, T, p3 = sum(x*x for x in m), sum(x**4 for x in m), sum(x**6 for x in m)
    print("   stationary by symmetry %s: T/S^2 = %s, p3/S^3 = %s" % (pattern, F(T, S2**2), F(p3, S2**3)))
print("all checks passed")
