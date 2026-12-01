"""Fourth-colour vector exchange on the two slabs of Results 89 and 109, r=1.

Run python3 paper/interval_leptoquark_current.py. The overlap integral is evaluated
with the Dirichlet Green function and checked by the independent sine expansion.
"""

from math import exp, expm1, isclose, pi, sqrt

from scipy.integrate import quad

from interval_mass_response import B, H5, LEFT, LINKS, RIGHT, profile

LENGTH = RIGHT - LEFT
SLABS = ((0.2, -0.3), (0.25, -0.45))


def overlap_density(rate, link, h_colour, h_lepton):
    c1 = (link - h_colour) / rate
    c2 = (link - h_lepton) / rate
    return lambda y: profile(rate, c1, y) * profile(rate, c2, y)


def dirichlet_kernel(x, y, mass):
    lo, hi = sorted((x, y))
    if mass == 0:
        return (lo - LEFT) * (RIGHT - hi) / LENGTH
    # Factored exponentials avoid overflow on long intervals.
    a = -expm1(-2 * mass * (lo - LEFT))
    b = -expm1(-2 * mass * (RIGHT - hi))
    c = -expm1(-2 * mass * LENGTH)
    return exp(-mass * (hi - lo)) * a * b / (2 * mass * c)


def direct_contact(left, right, mass):
    def inner(x):
        return quad(lambda y: right(y) * dirichlet_kernel(x, y, mass),
                    LEFT, RIGHT, points=[x], epsabs=2e-12)[0]

    return LENGTH * quad(lambda x: left(x) * inner(x), LEFT, RIGHT, epsabs=2e-12)[0] / 2


def pole_pair(n, left, right, mass):
    wavenumber = n * pi / LENGTH
    # The oscillatory quadrature uses sin(k z) with the wall at z=0.
    projections = [quad(lambda z: f(LEFT + z), 0, LENGTH, weight="sin",
                        wvar=wavenumber, epsabs=2e-13)[0] for f in (left, right)]
    return projections[0] * projections[1] / (mass**2 + wavenumber**2)


def main():
    for h_colour, h_lepton in SLABS:
        mass = abs(h_colour - h_lepton)
        left = overlap_density(2 * B, H5, h_colour, h_lepton)
        coefficients = []
        print(f"(h_c,h_l)=({h_colour:g},{h_lepton:g}), M_1={sqrt(mass**2+(pi/LENGTH)**2):.10f}")
        for flavour, link in zip(("nu", "e"), LINKS):
            right = overlap_density(B, link, h_colour, h_lepton)
            result = direct_contact(left, right, mass)
            first = pole_pair(1, left, right, mass)
            summed = sum(pole_pair(n, left, right, mass) for n in range(1, 129))
            if abs(summed - result) > 1e-8:
                raise ArithmeticError("Green function and tower sum disagree.")
            coefficients.append(result)
            print(f"{flavour}: C/(g3^2 r^2)={result:.10f}, pole1/full={first/result:.8f}, sum128={summed:.10f}")
        ratio = coefficients[0] / coefficients[1]
        print(f"C_nu/C_e={ratio:.10f}, weight ratio={ratio**2:.10f}")


    # Reflection fixes the mean of the three weak indices. An overall Cartan
    # shift has no root charge, so set h0=0 in the numerical integrals.
    d, splitting = 0.25, 0.55
    left = overlap_density(2 * B, 0., d, -d)
    right6 = overlap_density(B, splitting, d, -d)
    right7 = overlap_density(B, -splitting, d, -d)
    coefficients = [direct_contact(left, right, 2 * d) for right in (right6, right7)]
    if not isclose(*coefficients, rel_tol=2e-12):
        raise ArithmeticError("Reflected right profiles must give equal contacts.")
    if any(abs(pole_pair(n, left, right6, 2 * d)) > 1e-14 for n in (2, 4, 6)):
        raise ArithmeticError("The even Dirichlet pole coupled to the even left profile.")
    print(f"reflection: C_nu,C_e={coefficients[0]:.10f},{coefficients[1]:.10f}")

    def yukawa(a, j):
        integrand = lambda y: profile(2 * B, -a/(2 * B), y) * profile(
            B, (j-a)/B, y) * profile(B, -j/B, y)
        return quad(integrand, LEFT, RIGHT, epsabs=2e-13)[0]

    mass_cross = yukawa(d, splitting)*yukawa(-d, -splitting) / (
        yukawa(d, -splitting)*yukawa(-d, splitting))
    print(f"reflection: mass cross ratio={mass_cross:.10f}")


if __name__ == "__main__":
    main()
