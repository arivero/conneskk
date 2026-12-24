"""Checks for result 127: the orbit of the unbroken group and the order of a rotor transition.

Run:  OPENBLAS_NUM_THREADS=1 python3 paper/rotor_orbits_and_transition.py
Python 3 with NumPy and SciPy, about ten seconds.
"""
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq


# ------------------------------------------------ 1. orbits of U(3) and of the full group (numerical ranks)
def algebra():
    """Hermitian generators on C^3 + C^2 = (z, w0, w+): colour with electric charge, and colour with weak isospin and hypercharge."""
    gens = []
    for a in range(3):
        for b in range(a + 1, 3):
            for v in (1, -1j):
                m = np.zeros((5, 5), complex)
                m[a, b], m[b, a] = v, np.conj(v)
                gens.append(m)
    gens += [np.diag(d).astype(complex) for d in ([1, -1, 0, 0, 0], [1, 1, -2, 0, 0])]
    charge = np.diag([-1/3, -1/3, -1/3, 0, 1]).astype(complex)
    weak = [np.zeros((5, 5), complex) for _ in range(2)]
    weak[0][3, 4] = weak[0][4, 3] = 1
    weak[1][3, 4], weak[1][4, 3] = -1j, 1j
    weak += [np.diag([0, 0, 0, 1, -1]).astype(complex), np.diag([-1/3, -1/3, -1/3, 1/2, 1/2]).astype(complex)]
    return gens + [charge], gens + weak


def orbit_dimension(gens, x, circles):
    """Rank of the action on tangent vectors at x, modulo the circles (e^{iat} z, e^{ibt} w) that are divided out."""
    real = lambda v: np.r_[v.real, v.imag]
    base = np.array([real(1j*np.r_[a*x[:3], b*x[3:]]) for a, b in circles]).reshape(-1, 10)
    rank = lambda m: np.linalg.matrix_rank(m, tol=1e-9) if len(m) else 0
    return rank(np.vstack([[real(1j*g @ x) for g in gens], base])) - rank(base)


def check_orbits():
    rng = np.random.default_rng(4)
    broken, full = algebra()
    table = {"S9": ([], 1, 6), "S5 x S3": ([], 2, 6), "CP4": ([(1, 1)], 1, 6), "M(-2,3)": ([(-2, 3)], 2, 6), "M(1,1)": ([(1, 1)], 2, 6),
             "S5 x S2": ([(0, 1)], 2, 6), "CP2 x S3": ([(1, 0)], 2, 5), "CP2 x S2": ([(1, 0), (0, 1)], 2, 5)}
    for name, (circles, sizes, expected) in table.items():
        x = rng.normal(size=5) + 1j*rng.normal(size=5)
        dim, orbit = 10 - sizes - len(circles), orbit_dimension(broken, x, circles)
        assert orbit == expected
        print(f"{name:9s} dimension {dim}  orbit of U(3) {orbit}  labels {dim - orbit}  orbit of the full group {orbit_dimension(full, x, circles)}")
    x[4] = 0
    assert orbit_dimension(broken, x, []) == 5                       # no charged component: S^5
    u, _ = np.linalg.qr(rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3)))
    g = np.diag([0, 0, 0, 1, 1/np.linalg.det(u)]).astype(complex)
    g[:3, :3] = u
    assert abs(np.linalg.det(g) - 1) < 1e-12                          # diag(U, 1, 1/det U) lies in SU(5)


# ------------------------------------------------ 2. one rotor that only resets
def mean(n, f):
    a = (n - 3)/2
    z = quad(lambda c: (1 - c*c)**a, -1, 1)[0]
    return quad(lambda c: (1 - c*c)**a*f(c), -1, 1, limit=400)[0]/z


def check_lean():
    for n in (6, 7, 10, 20):
        hc = (n - 2)/(n - 3)
        assert abs(mean(n, lambda c: 1/(1 - c)) - hc) < 1e-8
        second = mean(n, lambda c: (1 - c)**-2.)                       # psi ~ 1/(1-c) at the threshold
        assert abs(second/((n - 2)/(n - 5)) - 1) < 1e-6 and abs(1 - hc/second - 2/(n - 3)) < 1e-6
        leans = []
        for h in (.5*hc, .9*hc, .999*hc):                              # below it the bound state leans less
            e = brentq(lambda t: mean(n, lambda c: 1/(1 - t - h*c)) - 1, -3, 1 - h - 1e-13)
            leans.append(mean(n, lambda c: c*(1 - e - h*c)**-2.)/mean(n, lambda c: (1 - e - h*c)**-2.))
        assert leans == sorted(leans) and leans[-1] < 2/(n - 3)
        print(f"N={n:2d}: threshold {hc:.4f} rho, lean at .5, .9, .999 of it", *(f"{x:.3f}" for x in leans), f"and at it 2/(N-3) = {2/(n - 3):.4f}")


# ------------------------------------------------ 3. mean field with resets and ordinary motion
def ground(n, eps, h, cut=400):
    """Lowest energy and alignment of (1-P) + eps L^2 - h c in the zonal basis, in units of rho."""
    l, lam = np.arange(cut, dtype=float), (n - 2)/2
    a = .5*np.sqrt((l[:-1] + 1)*(l[:-1] + 2*lam)/((l[:-1] + lam)*(l[:-1] + lam + 1)))
    e, v = eigh_tridiagonal((l > 0) + eps*l*(l + n - 2), -h*a, select="i", select_range=(0, 0))
    return e[0], 2*(a*v[1:, 0]*v[:-1, 0]).sum()


def onset(n, eps):
    """Coupling zJ where an ordered state first competes, and its alignment (zero for a continuous transition)."""
    hs = np.concatenate([np.linspace(.02, 6, 400), np.linspace(6.05, 60, 200)])
    e, m = np.array([ground(n, eps, h) for h in hs]).T
    ratio = 2*(e + hs*m)/m**2
    i = ratio.argmin()
    soft = n*(1 + eps*(n - 1))/2
    return (ratio[i], m[i]) if ratio[i] < soft - 1e-3 else (soft, 0.)


def check_mean_field():
    for n, eps in ((10, .02), (10, .1), (6, .05), (4, 0.)):
        t1, t2 = 1 + eps*(n - 1), 1 + 2*n*eps
        e, m = ground(n, eps, .05)
        quartic = ((e + .05*m)/m**2 - n*t1/4)/m**2
        assert abs(quartic - n*n*t1/16*(1 - 2*(n - 1)/(n + 2)*t1/t2)) < 2e-3
    for n in (5, 6, 10):
        star = (n - 4)/(2*(4*n - 1))
        below, above = onset(n, .8*star), onset(n, 1.2*star)
        assert below[1] > .1 and above[1] == 0
        print(f"N={n:2d}: border eps/rho = {star:.4f}; at .8 of it zJ = {below[0]:.3f} rho with alignment {below[1]:.2f}, at 1.2 of it zJ = {above[0]:.3f} rho, continuous")
    assert onset(4, .01)[1] == 0 and onset(3, .01)[1] == 0


if __name__ == "__main__":
    check_orbits()
    check_lean()
    check_mean_field()
    print("all checks passed")
