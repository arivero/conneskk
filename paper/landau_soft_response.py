"""Marked three-mode mass response for #8 and #34. Python 3, standard library.

Run python3 -I paper/landau_soft_response.py --help for the input conventions.
All three entries follow the marked U eigenlines, including at a crossing.
"""
from argparse import ArgumentParser
from cmath import exp
from math import acos, cos, isclose, isfinite, pi, prod, remainder, sin, sqrt

U = tuple(exp(2j*pi*j/3) for j in range(3))
EXCEPTION = acos(-1/(2*sqrt(2)))/3


def harmonic(masses):
    """Tr(U* M)/Tr(M), with U eigenvalues 1, omega, omega^2 in that order."""
    if len(masses) != 3 or min(masses) < 0 or not 0 < sum(masses) < float('inf'):
        raise ValueError("three finite nonnegative masses with positive sum required")
    return sum(u.conjugate()*m for u, m in zip(U, masses))/sum(masses)


def projected(theta, mean):
    c = exp(1j*theta)/sqrt(2)
    x = tuple(1 + 2*(c*u).real for u in U)
    return x, tuple(mean*v*v/2 for v in x)


def closed(theta):
    return exp(1j*theta)/sqrt(2) + exp(-2j*theta)/4


def diagnose(theta, delta, mean, fraction):
    """Compare opposite angular displacements and a common squared-mass split."""
    theta, delta = remainder(theta, 2*pi), remainder(delta, 2*pi)
    x, seed = projected(theta, 1.)
    p = prod(x)
    # V cyclically permutes the eigenlines. Its skew difference generates d/dtheta.
    dx = [(x[(j+1)%3]-x[(j-1)%3])/sqrt(3) for j in range(3)]
    velocity = [v*dv for v, dv in zip(x, dx)]
    speed = sqrt(sum(v*v for v in velocity)/6)
    assert isclose(speed**2, 0.25-p, abs_tol=2e-13)
    assert abs(harmonic(seed) - closed(theta)) < 2e-13
    radius = radial_radius = 0.
    for sign in (-1, 1):
        xt, shifted = projected(theta+sign*delta, 1.)
        radial = [sqrt(1+sign*fraction)*m for m in seed]
        assert abs(harmonic(radial)-harmonic(seed)) < 2e-13
        assert isclose(sum(v*v for v in xt)/sum(xt)**2, 2/3, abs_tol=2e-13)
        response = abs(harmonic(shifted)-harmonic(seed))
        difference = [a-b for a, b in zip(shifted, seed)]
        rms = sqrt(sum(v*v for v in difference)/3)
        assert isclose(rms, sqrt(2)*response, abs_tol=2e-13)
        assert response+2e-13 >= 2*abs(sin(delta/2))*(1/sqrt(2)-abs(cos(delta/2))/2)
        radius = max(radius, *map(abs, difference))
        radial_radius = max(radial_radius, *(abs(a-b) for a,b in zip(radial, seed)))
    return p, speed, mean*radius, mean*radial_radius


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--theta", type=float, default=EXCEPTION,
                        help="phase of c in radians, default at det(Y)/s^3 = -3/4")
    parser.add_argument("--delta", type=float, default=.01, help="opposite phase steps in radians")
    parser.add_argument("--mean-mev", type=float, default=300., help="mean seed mass in MeV")
    parser.add_argument("--fraction", type=float, default=.01,
                        help="common fractional shift of squared masses, magnitude below one")
    args = parser.parse_args()
    if not all(map(isfinite,vars(args).values())) or args.mean_mev <= 0 or abs(args.fraction) >= 1:
        parser.error("finite inputs, positive mean and |fraction| < 1 required")
    p, speed, angular, radial = diagnose(args.theta, args.delta, args.mean_mev, args.fraction)
    print(f"det(Y)/s^3 = {p:.9g}, |dR/dtheta| = {speed:.9g}")
    print(f"Maximum pole displacement [MeV], angular {angular:.9g}, common {radial:.9g}")
    print("Signed Koide, response, common rescaling and displacement checks passed.")
