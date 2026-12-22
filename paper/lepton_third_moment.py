"""Third charged-lepton moment: projector identity, end points of the shape family, Thomson residue, common-scale shape. Checks of result 118.

Run OPENBLAS_NUM_THREADS=1 python3 paper/lepton_third_moment.py (one second). Masses in GeV.
"""
import numpy as np

rng = np.random.default_rng(37)
cplx = lambda n: rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))

# 1. finite lepton operator for three generations: basis nu_L, e_L, nu_R, e_R and conjugates, generic Yukawa and Majorana blocks
Yn, Ye, K = cplx(3), cplx(3), cplx(3)
K = K + K.T
h = rng.normal(size=2) + 1j * rng.normal(size=2)                                             # Higgs doublet, |H|^2 = h^+ h
z = np.zeros((3, 3))
# columns nu_R, e_R; rows nu_L, e_L: y_nu H~ + y_e H
B = np.block([[np.conj(h[1]) * Yn, h[0] * Ye], [-np.conj(h[0]) * Yn, h[1] * Ye]])
S = np.block([[np.zeros((6, 6)), B], [B.conj().T, np.zeros((6, 6))]])
T = np.zeros((12, 12), complex)
T[6:9, 6:9] = K                                                                            # nu_R -> its conjugate
D = np.block([[S, T.conj().T], [T, S.conj()]])
assert np.allclose(D, D.conj().T)
P = np.zeros((24, 24))
P[9:12, 9:12] = np.eye(3)                                                                  # particle e_R
H2 = np.vdot(h, h).real
for n in (1, 2, 3, 4):
    block = np.linalg.matrix_power(D, 2 * n)[9:12, 9:12]
    assert np.allclose(block, H2 ** n * np.linalg.matrix_power(Ye.conj().T @ Ye, n))
    other = np.linalg.matrix_power(D, 2 * n)[6:9, 6:9]
    assert np.allclose(other, H2 ** n * np.linalg.matrix_power(Yn.conj().T @ Yn, n)) == (False)
print("P D^(2n) P = |H|^(2n) (Ye^+ Ye)^n on e_R for n = 1..4 with generic Yukawa and Majorana matrices; the neutrino block differs")

# 2. interval of lemma 12 with a boundary matrix X: entire secular function, tower product, weak residues
ell = 1.0


def cs(lam2, m):
    """cosh(w l) and sinh(w l)/w for w^2 = m^2 - lam2, analytic in lam2"""
    w = np.sqrt(complex(m * m - lam2))
    return np.cosh(w * ell), (np.sinh(w * ell) / w if abs(w) > 1e-9 else ell)


def F(lam, X, mq, mu):
    n = len(mq)
    CQ = np.diag([cs(lam ** 2, m)[0] + m * cs(lam ** 2, m)[1] for m in mq])
    CU = np.diag([cs(lam ** 2, m)[0] - m * cs(lam ** 2, m)[1] for m in mu])
    SQ = np.diag([cs(lam ** 2, m)[1] for m in mq])
    SU = np.diag([cs(lam ** 2, m)[1] for m in mu])
    return np.block([[lam * SQ, -X @ CU], [-X.conj().T @ CQ, lam * SU]])


for _ in range(3):
    X = 0.6 * cplx(3)
    mq, mu = rng.uniform(-3, 3, 3), rng.uniform(-3, 3, 3)
    big = 4e3
    # |F(0)|/|F(i big)| normalized by the free exponential; compare two boundary matrices to remove everything else
    def product(Y, a, b):
        s0, l0 = np.linalg.slogdet(F(0.0, Y, a, b))
        sB = np.sqrt(np.array(list(a) + list(b)) ** 2 + big ** 2).sum() * ell
        # scaled large-argument form: cosh -> e/2, sinh/w -> e/(2w)
        n = len(a)
        w = lambda m: np.sqrt(m * m + big * big)
        CQ, CU = np.diag([1 + m / w(m) for m in a]), np.diag([1 - m / w(m) for m in b])
        SQ, SU = np.diag([1 / w(m) for m in a]), np.diag([1 / w(m) for m in b])
        M_ = np.block([[1j * big * SQ, -Y @ CU], [-Y.conj().T @ CQ, 1j * big * SU]])
        return l0 - np.linalg.slogdet(M_)[1] - (sB - 2 * n * big * ell)
    lhs = product(X, mq, mu)
    XX = X @ X.conj().T
    rhs = np.linalg.slogdet(XX)[1] - np.linalg.slogdet(np.eye(3) + XX)[1] + mq.sum() * ell - mu.sum() * ell
    assert abs(lhs - rhs) < 2e-2, (lhs, rhs)
print("tower product = det(X X^+)/det(1 + X X^+) times exp(-sum of the localization parameters), three flavours with random bulk masses")


def zeros(f, lo, hi, n=4000):
    g = np.linspace(lo, hi, n)
    v = [f(x) for x in g]
    out = []
    for a, b, u, w in zip(g, g[1:], v, v[1:]):
        if u * w < 0:
            for _ in range(60):
                c = (a + b) / 2
                a, b, u = (c, b, f(c)) if f(c) * u > 0 else (a, c, u)
            out.append((a + b) / 2)
    return np.array(out)


# one flavour with bulk masses: direct product over the roots, ratio of two boundary couplings
def roots(x, m1, m2, top):
    f = lambda lam: np.linalg.det(F(lam, np.array([[x]]), [m1], [m2])).real
    return zeros(f, 1e-6, top)
m1, m2 = 0.8, -0.5
r1, r2 = roots(0.7, m1, m2, 200 * np.pi + 1.6), roots(0.2, m1, m2, 200 * np.pi + 1.6)
assert len(r1) == len(r2)
got = 2 * np.log(r1 / r2).sum()
want = np.log(0.49 / 1.49) - np.log(0.04 / 1.04)
print("direct product over %d levels: ln ratio %.4f, formula %.4f" % (len(r1), got, want))
assert abs(got - want) < 1e-2

# weak residues: masses in the bulk, three flavours: m_k W_ik = nu_i(l) Q_R,i(l)
xs = np.linspace(0, ell, 4001)
trap = lambda y: ((y[1:] + y[:-1]) / 2 * np.diff(xs)).sum()
X, mq, mu = 0.5 * cplx(3), np.array([0.7, -0.4, 1.1]), np.array([0.3, -0.9, 0.5])
det = lambda lam: (np.linalg.det(F(lam, X, mq, mu)) * 1).real
light = zeros(det, 1e-4, 1.5)[:3]
assert len(light) == 3
for lam in light:
    u, s, vh = np.linalg.svd(F(lam, X, mq, mu))
    v = vh[-1].conj()
    assert s[-1] < 1e-6 * s[0]
    wq, wu = np.sqrt(mq.astype(complex) ** 2 - lam ** 2), np.sqrt(mu.astype(complex) ** 2 - lam ** 2)
    QL = [v[i] * (np.cosh(wq[i] * xs) + mq[i] * np.sinh(wq[i] * xs) / wq[i]) for i in range(3)]
    QR = [v[i] * lam * np.sinh(wq[i] * xs) / wq[i] for i in range(3)]
    UL = [-v[3 + i] * lam * np.sinh(wu[i] * xs) / wu[i] for i in range(3)]
    UR = [v[3 + i] * (np.cosh(wu[i] * xs) - mu[i] * np.sinh(wu[i] * xs) / wu[i]) for i in range(3)]
    left = sum(trap(abs(f) ** 2) for f in QL + UL)
    assert abs(left - sum(trap(abs(f) ** 2) for f in QR + UR)) < 1e-5 * left
    for i in range(3):
        nu = np.exp(mq[i] * xs)
        nu = nu / np.sqrt(trap(nu ** 2))
        assert abs(lam * trap(nu * QL[i]) - nu[-1] * QR[i][-1]) < 1e-5 * np.sqrt(left)
print("m_k W_ik = nu_i(l) Q_R,i(l) for three flavours with unequal bulk masses")

# vanishing bulk masses: light masses arctan(sigma_k)/l, residues (sin/theta)^2, tower sum one
X = 0.8 * cplx(3)
sig = np.linalg.svd(X, compute_uv=False)
th = np.arctan(sig)
for t_ in th:
    assert abs(np.linalg.det(F(t_ / ell, X, np.zeros(3), np.zeros(3)))) < 1e-9
r = (np.sin(th) / th) ** 2
XX = X @ X.conj().T
assert np.isclose(np.prod((th / ell) ** 2 * r), np.linalg.det(XX).real / np.linalg.det(np.eye(3) + XX).real / ell ** 6)
n = np.arange(-200000, 200001)
assert np.allclose([(np.sin(t_) ** 2 / (t_ + n * np.pi) ** 2).sum() for t_ in th], 1, atol=1e-5)
z = 0.3
assert abs(np.sin(z) ** 2 / z ** 2 - (1 - z ** 2 / 3 + 2 * z ** 4 / 45 - z ** 6 / 315)) < 1e-7
assert abs(np.log(np.sin(z) ** 2 / z ** 2) + z ** 2 / 3 + z ** 4 / 90 + 2 * z ** 6 / 2835) < 1e-7
print("without bulk masses: product of m_k^2 r_k = det(X X^+/(1 + X X^+))/l^6, residues over the tower sum to one")

# 3. shape at fixed S, T: third moment and determinant
m = np.array([0.51099895e-3, 0.1056583755, 1.77693])
x = m ** 2
S1, T1, P1, p3 = x.sum(), (x ** 2).sum(), x.prod(), (x ** 3).sum()
assert np.isclose(p3, S1 ** 3 - 1.5 * S1 * (S1 ** 2 - T1) + 3 * P1)
a, b = S1 / 3, np.sqrt((T1 - S1 ** 2 / 3) / 6)
c3 = (P1 - a ** 3 + 3 * a * b ** 2) / (2 * b ** 3)
Pplus = (a - b) ** 2 * (a + 2 * b)
print("squared masses: b/a = %.5f, 3 theta = %.5f rad, P/P_plus = %.3e" % (b / a, np.arccos(c3), P1 / Pplus))
print("upper double root at the same S and T: common light mass %.5f GeV, tau %.5f GeV" % ((a - b) ** .5, (a + 2 * b) ** .5))

# 4. Thomson residue: 1/alpha changes by -ln(P'/P)/(3 pi) at fixed S, T and fixed coupling at a high scale
lnratio = np.log(Pplus / P1)
print("moving to the double root changes 1/alpha by %.3f; one unit of the logarithm of the determinant is %.5f" % (-lnratio / (3 * np.pi), 1 / (3 * np.pi)))
print("third moment: d p3 = 3 dP; p3 = %.5f GeV^6, 3P = %.2e GeV^6" % (p3, 3 * P1))

# 5. pole masses to a common scale: every mass is raised to the power 1 + 3 alpha/2 pi
alpha = 1 / 137.036
power = 1 + 3 * alpha / (2 * np.pi)
M = 173.0
run = m * (1 - alpha / np.pi * (1 + 1.5 * np.log(M / m)))
assert np.allclose(np.log(run[1:] / run[:-1]) / np.log(m[1:] / m[:-1]), power, atol=2e-4)
koide = lambda v: v.sum() / np.sqrt(v).sum() ** 2
angle = lambda v: np.arccos((np.sqrt(v[2]) / np.sqrt(v).mean() - 1) / np.sqrt(2 * (np.sqrt(v) ** 2).mean() / np.sqrt(v).mean() ** 2 - 2))
print("root-mass quotient: pole %.6f, common scale %.6f; angle %.6f -> %.6f" % (koide(m), koide(m ** power), angle(m), angle(m ** power)))
# first-order response of the root-mass angle to relative mass shifts e_k, with sqrt(m_k) = mu (1 + rho cos(phi_k))
s_ = np.sqrt(m)
mu_, zf = s_.mean(), 2 / 3 * (s_ * np.exp(-2j * np.pi * np.array([1, 2, 0]) / 3)).sum()
rho, delta = abs(zf) / mu_, np.angle(zf)
if delta < 0 or abs(delta) > np.pi / 3:
    zf = 2 / 3 * (s_ * np.exp(-2j * np.pi * np.array([2, 1, 0]) / 3)).sum()
    delta = np.angle(zf)
    order = np.array([2, 1, 0])
else:
    order = np.array([1, 2, 0])
phi = delta + 2 * np.pi * order / 3
resp = lambda e: -(e * (1 + rho * np.cos(phi)) * np.sin(phi)).sum() / (3 * rho)
eps = 1e-6 * np.log(m)
shift = np.angle(2 / 3 * (np.sqrt(m * np.exp(eps)) * np.exp(-2j * np.pi * order / 3)).sum()) - delta
assert abs(shift - resp(eps)) < 1e-10
print("angle %.6f, response to the common scale %.6f, to the tower %.4f (m_tau l)^2" % (delta, resp((power - 1) * np.log(m)), resp(-(m / m[2]) ** 2 / 3)))
print("all assertions hold")
