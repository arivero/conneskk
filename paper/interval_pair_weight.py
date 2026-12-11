"""Free Dirac pair test of issue 35. All energies in units 1/R.

Compare continuum phase space with finite sums on the reflected spinor.
The intervals printed use analytic bounds on wall shifts and ordinary
double precision for the sums. They are not interval arithmetic.
"""
from math import asin, factorial, floor, pi

import numpy as np


def hodge_shells(limit):
    """Squared frequency and multiplicity in one Clifford ideal on S^5."""
    k = np.arange(1, floor(limit) + 1, dtype=float)
    numerator = (2 * k + 4) * k * (k + 1) * (k + 2) * (k + 3) * (k + 4)
    yield np.array([0.]), np.array([1.])
    # Each positive coexact family also occurs as an exact family.
    # Projection to one Clifford ideal halves the total multiplicity.
    for p in range(5):
        mu = (k + p) * (k + 4 - p)
        yield mu, numerator / (factorial(p) * factorial(4 - p) * mu)


def pair_bounds(energy, h=1 / 16):
    """Enclose rho_geometric / (energy**2 rho_coefficient) for A*=R^2."""
    ell, d = h, h**2
    delta = asin(ell * d)
    # No axial excitation can move below its lower kinematic bound
    # sqrt(lambda^2 + p_z^2). The plus-one axial margin below also
    # follows from the window perturbation bound.
    cutoff = energy / 2
    limit = cutoff + delta / ell + delta * cutoff
    grid = list(hodge_shells(cutoff))
    freq2, multiplicities = (np.concatenate(column) for column in zip(*grid))
    assert np.array_equal(freq2[multiplicities == 6], [5., 5.])
    # Charge trace on the eight particle coefficients, then on the
    # geometric lift using the rotation Casimir of each Hodge shell.
    qc2 = 3 * ((2 / 3)**2 + (1 / 3)**2) + 1
    qg2 = qc2 + 8 * (2 / 3)**2 * 3 * freq2 / 15
    lower = np.zeros(2)
    upper = np.zeros(2)
    shift = np.where(freq2 == 0, 0., delta / ell + delta * np.sqrt(freq2))
    # Resolve the n=0 branch directly. The positive-sign secular
    # equation in result 54 is strictly decreasing on (0, pi/2).
    robin = ell * np.sin(delta) * np.sqrt(freq2)
    if np.max(robin) >= (pi / 2) * np.cos(delta):
        raise ValueError("Increase the bracket for the first axial root")
    left = np.zeros_like(freq2)
    right = left + pi / 2
    for _ in range(50):
        arg = (left + right) / 2
        above = np.cos(arg) + robin * np.sinc(arg / pi) > np.cos(delta)
        left = np.where(above, arg, left)
        right = np.where(above, right, arg)
    left[freq2 == 0] = right[freq2 == 0] = 0.
    for n in range(floor(limit * ell / pi) + 1):
        for m in range(floor(cutoff * d / pi) + 1):
            axial2 = (n * pi / ell)**2 + (m * pi / d)**2
            if axial2 > limit**2:
                break
            mass = np.sqrt(freq2 + axial2)
            mult = multiplicities * (1 if n == 0 else 2) * (1 if m == 0 else 2)
            if n == 0:
                low_mass = np.sqrt(mass**2 + (left / ell)**2)
                high_mass = np.sqrt(mass**2 + (right / ell)**2)
            else:
                low_mass, high_mass = np.maximum(0., mass - shift), mass + shift
            for total, bound in ((lower, high_mass), (upper, low_mass)):
                x2 = np.minimum(1., (bound / cutoff)**2)
                weight = mult * (1 + x2 / 2) * np.sqrt(1 - x2)
                total += [qc2 * weight.sum(), (qg2 * weight).sum()]
    return lower[1] / upper[0] / energy**2, upper[1] / lower[0] / energy**2


if __name__ == "__main__":
    for dim, energy in enumerate((80, 1000, 12000), start=5):
        lo, hi = pair_bounds(energy)
        target = (dim + 4) / (3 * (dim + 5) * (dim + 2))
        error = max(abs(lo / target - 1), abs(hi / target - 1))
        print(f"ER={energy:5d}  n={dim}  target={target:.9f}  "
              f"bounds=[{lo:.9f}, {hi:.9f}]  max error={error:.4%}")
