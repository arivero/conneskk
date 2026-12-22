"""Quark determinant of the holomorphic link complex under rescaling of the two weak roots. Checks of results/115.

Finite version of the complex of results/67: singlets s in degree 0, doublets D in degree 1, dbar levels and a holomorphic link Y.
C0 = s0, C1 = s1 + D0, C2 = D1, d0 = (dbar, Y0), d1 = (Y1, -dbar), d1 d0 = 0. The mass operator is d0 + d1^dagger : C0 + C2 -> C1.
Up singlets carry the factor e^(-t) and down singlets e^(t) for the opposite rescaling.
"""
import numpy as np

rng = np.random.default_rng(1)
gauss = lambda a, b: rng.normal(size=(a, b)) + 1j * rng.normal(size=(a, b))
Z = 3                                                                                    # families: zero modes per singlet species


def link(As, AD):
    """Random solution of Y1 As = AD Y0, the condition d1 d0 = 0."""
    n, N = As.shape
    m, K = AD.shape
    A = np.hstack([np.kron(np.eye(m), As.T), -np.kron(AD, np.eye(N))])                  # unknowns Y1 (m x n), Y0 (K x N)
    _, s, Vh = np.linalg.svd(A)
    null = Vh[np.sum(s > 1e-10):].conj().T
    v = null @ gauss(null.shape[1], 1)
    v = v / np.linalg.norm(v)
    return v[:m * n].reshape(m, n), v[m * n:].reshape(K, N)


def model(n=3, gap=1.0, up=1.0, down=1.0):
    Au, Ad, AD = (gap * gauss(n, n + Z) for _ in range(3))                               # doublets: n + 2 Z zero-form levels
    AD = gap * gauss(n, n + 2 * Z)
    (Y1u, Y0u), (Y1d, Y0d) = link(Au, AD), link(Ad, AD)
    return Au, Ad, AD, up * Y1u, up * Y0u, down * Y1d, down * Y0d


def operators(mod, gu, gd):
    Au, Ad, AD, Y1u, Y0u, Y1d, Y0d = mod
    zero = lambda a, b: np.zeros((a.shape[0], b.shape[1]))
    d0 = np.block([[Au, zero(Au, Ad)], [zero(Ad, Au), Ad], [gu * Y0u, gd * Y0d]])
    d1 = np.hstack([gu * Y1u, gd * Y1d, -AD])
    assert np.abs(d1 @ d0).max() < 1e-9
    return d0, d1


logdet = lambda X: np.linalg.slogdet(X)[1]


def total(mod, gu, gd):
    d0, d1 = operators(mod, gu, gd)
    M = np.hstack([d0, d1.conj().T])
    return logdet(M), logdet(d1 @ d1.conj().T), np.sort(np.linalg.svd(M, compute_uv=False))


mod = model()
for gu, gd in ((1.7, 0.6), (0.4, 2.2), (3.0, 3.0)):
    (a, b, _), (a0, b0, _) = total(mod, gu, gd), total(mod, 1, 1)
    assert abs((a - a0) - (b - b0) - Z * np.log(gu * gd)) < 1e-9
print("log|det M| = 3 log(g_up g_down) + log det(d1 d1^dagger) + const")


def slopes(mod, sign, h=1e-4):
    """Slopes under (up, down) = e^(sign t), e^t: light product per species is not separated, so return light, heavy, degree two."""
    p, q = total(mod, np.exp(sign * h), np.exp(h)), total(mod, np.exp(-sign * h), np.exp(-h))
    light = lambda s: np.log(s[:2 * Z]).sum()
    heavy = lambda s: np.log(s[2 * Z:]).sum()
    return [(u - v) / (2 * h) for u, v in ((light(p[2]), light(q[2])), (heavy(p[2]), heavy(q[2])), (p[1], q[1]))]


for gap in (3.0, 10.0, 30.0):
    r = np.array([slopes(model(gap=gap, up=1.0, down=0.3), -1) for _ in range(60)])
    c = np.array([slopes(model(gap=gap, up=1.0, down=0.3), +1) for _ in range(60)])
    assert np.abs(r[:, 0] + r[:, 1] - r[:, 2]).max() < 1e-5                              # opposite: heavy = degree two - light deviation
    assert np.abs(c[:, 0] + c[:, 1] - c[:, 2] - 6).max() < 1e-5
    print("gap %4.0f: opposite rescaling, heavy slope %+.2e, degree-two slope %+.2e;  common rescaling, heavy slope %+.2e"
          % (gap, r[:, 1].mean(), r[:, 2].mean(), c[:, 1].mean()))

# QCD input
beta = lambda nf: (11 - 2 * nf / 3, 102 - 38 * nf / 3)
(b7, c7), (b6, c6) = beta(7), beta(6)
one = 1 - b7 / b6
two = b7 / b6 * (c6 / b6 - c7 / b7) / (4 * np.pi) - one * 2 / np.pi                      # at fixed short-distance mass parameter
assert abs(one - 2 / 21) < 1e-12 and abs(6 * one - 4 / 7) < 1e-12
print("one heavy quark at fixed short-distance mass parameter: %.4f + %.3f alpha_s" % (one, two))


def log_lambda6(up, down, alpha, start=np.log(1e6), steps=400):
    """Two-loop running from twelve to six flavours. up, down: logs of the mass parameters of three quarks each at the start."""
    rhs = lambda n, y: np.array([-(beta(n)[0] * y[0]**2 / (2 * np.pi) + beta(n)[1] * y[0]**3 / (8 * np.pi**2)), -2 * y[0] / np.pi])

    def run(y, a, b, n):
        h = (b - a) / steps
        for _ in range(steps):
            k1 = rhs(n, y); k2 = rhs(n, y + h / 2 * k1); k3 = rhs(n, y + h / 2 * k2); k4 = rhs(n, y + h * k3)
            y = y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        return y
    mu, y, n = start, np.array([alpha, 0.0]), 12
    for m in sorted((up, down), reverse=True):
        lo, hi = mu - 40, mu
        for _ in range(60):                                                              # threshold where the running mass equals mu
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if m + run(y, mu, mid, n)[1] > mid else (lo, mid)
        y, mu, n = run(y, mu, hi, n), hi, n - 3
    b, c = beta(6)
    b, c, a = b / (4 * np.pi), c / (16 * np.pi**2), y[0]
    return mu - 1 / (2 * b * a) - c / (2 * b**2) * np.log(b * a / (1 + c * a / b))


uv, d, step = 0.1, np.log(1000.0), 1e-2
for _ in range(30):                                                                      # coupling 0.1 near the thresholds
    probe = np.array([uv, 0.0])
    x = np.linspace(np.log(1e6), d + np.log(2), 2001)
    for h in np.diff(x):
        probe = probe + h * np.array([-(beta(12)[0] * probe[0]**2 / (2 * np.pi) + beta(12)[1] * probe[0]**3 / (8 * np.pi**2)), 0])
    uv *= 1 + (0.1 / probe[0] - 1) * 0.7
split = np.log(2)
s = (log_lambda6(d + split - step, d + step, uv) - log_lambda6(d + split + step, d - step, uv)) / (2 * step)
print("three mirror pairs, mass ratio two, alpha_s = 0.1: slope %.4f, per unit logarithm %.4f" % (s, s / split))
assert abs(s / split - 0.0015) < 1e-4
total_f = 0.3104                                                                          # neutron, sum of the six quark contents
print("neutron: mirror source 4/7 (1 - sum f) = %.3f; with the slope 0.0042 at a = 0: %.4f" % (4 / 7 * (1 - total_f), 0.004205 + 4 / 7 * (1 - total_f)))
assert abs(0.004205 + 4 / 7 * (1 - total_f) - 0.398271) < 2e-4
gap = np.exp(-0.25) * np.pi / 0.00049673
print("first weak level %.0f GeV, (m_t/M)^2 = %.1e" % (gap, (163 / gap)**2))
print("all assertions hold")
