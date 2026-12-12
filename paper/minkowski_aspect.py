"""Finite-area comparison registered in 5383c6d, bbf0be5 and 4d62a75. Python 3, NumPy, SciPy.

R=A_*=1. Return energies multiplied by A**(9/2) / B. In particular neither
the small-wall expansion nor the continuum sphere density enters the solve.
"""
from functools import lru_cache
from math import exp, factorial, gamma, log, pi, sinh, sqrt, tanh

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import erfcx, roots_legendre, zeta

B = 16 * gamma(5.5) / (4*pi)**2.5
SPLIT = 8.0
TARGETS = {"periodic": (-0.02363748,)*2, "flavour": (1.065166,)*2,
           "paired": (1.94914, 2.51741)}


@lru_cache(None)
def rule(n, a, b):
    x, w = roots_legendre(n)
    return (a+b)/2 + (b-a)*x/2, (b-a)*w/2


@lru_cache(None)
def heat_rule(order):
    y, weights = rule(order, -4.5, 14.)
    return np.exp(y), weights  # measure d log u


@lru_cache(None)
def hodge(limit):
    """One ideal of forms on the unit five-sphere, both signs together."""
    k = np.arange(1., limit+1)
    numerator = (2*k+4)*k*(k+1)*(k+2)*(k+3)*(k+4)
    freq, dim = [np.zeros(1)], [np.ones(1)]
    for p in (0, 1, 2):
        u = (k+p)*(k+4-p)
        freq.append(np.sqrt(u))
        dim.append((2 if p < 2 else 1)*numerator/(factorial(p)*factorial(4-p)*u))
    return np.concatenate(freq), np.concatenate(dim)


def winding(u, anti=False):
    """Nonzero windings sum exp(-j^2/u) with optional alternating sign."""
    small = u <= 1
    j = np.arange(1, 10)[:, None]
    out = np.empty_like(u)
    out[small] = 2*np.sum(np.exp(-j*j/u[None, small]) *
                          ((-1.)**j if anti else 1.), axis=0)
    v = u[~small]
    k = np.arange(-8., 9.)[:, None] + (0.5 if anti else 0.)
    out[~small] = np.sqrt(pi*v)*np.exp(-pi*pi*k*k*v).sum(axis=0) - 1
    return out


def gauge(area, r, order):
    """NN transverse sector. t=area*u, subtract bulk, faces and corners."""
    u, weights = heat_rule(order)
    X = sqrt(1+area**2)
    k = area
    mw2 = pi*pi*(r+1/r)*(1-area**2)/X
    v, b = 4*k/3, k/2
    D = 5*X/3+v
    V = X*mw2  # v4^2/4
    gram = [[V*(1/X+1/D), -sqrt(V*v*8)/D],
            [-sqrt(V*v*8)/D, 8*(1+v/D)]]
    t = area*u
    spectrum = 9 + 2*np.exp(-mw2*t) + 8*np.exp(-8*(1+b/(X+b))*t)
    for m2 in np.linalg.eigvalsh(gram):
        spectrum += np.exp(-t*m2)
    x, z = winding(u/r), winding(u*r)
    heat = ((x+z+x*z)/(pi*u) + (x*sqrt(r)+z/sqrt(r))/np.sqrt(pi*u))/4
    return -3/(32*pi**2*area**2)*np.sum(weights*heat*spectrum/u**2)


def long_images(area, r, case, order, cutoff):
    """z windings of the continuous x spectrum and the two isolated faces."""
    d = sqrt(area/r)
    u, weights = heat_rule(order)
    t = u*d*d
    theta = winding(u)
    if case in ("flavour", "paired4"):
        theta = 3*theta + winding(u, anti=True)
    freq, dim = hodge(int(cutoff/d)+1)
    # Restrict the heat integrals to t*lambda^2 below the exponential tail.
    heat, face = np.zeros_like(u), np.zeros_like(u)
    for i, time in enumerate(t):
        use = freq < cutoff/(2*sqrt(time))
        a = freq[use]*sqrt(time)
        g = dim[use]*np.exp(-a*a)
        heat[i] = g.sum()
        face[i] = np.sum(g*(1-erfcx(area*a)))
    if case in ("paired", "paired4"):
        heat *= -np.expm1(-SPLIT*t)
    bulk = area/pi**3*np.sum(weights*theta*heat/t**3)
    walls = -d/pi**2.5*np.sum(weights*theta*face/t**2.5)
    return bulk + walls


def interaction(area, r, case, order, cutoff):
    """Integrate over Euclidean radial momentum with x=ell Q=x0+y^2."""
    ell = sqrt(area*r)
    freq, dim = hodge(int(cutoff/ell)+1)
    y, w = rule(order//4, 0., sqrt(cutoff))
    c = area
    total = 0.
    paired = case in ("paired", "paired4")
    sectors = [(0., 3), (0.5, 1)] if case in ("flavour", "paired4") else [(0., 1)]
    for shift, copies in sectors:
        for index in range(int(cutoff/(pi*r))+1):
            m = index + shift
            x0 = np.hypot(ell*freq, pi*r*m)
            use = x0 < cutoff
            base = x0[use, None]
            x = base + y*y
            a = c*ell*freq[use, None]/x
            z = np.exp(-2*x)
            # At lambda=0 the local wall is exact at every area.
            wall = np.where(freq[use, None] == 0., 0., c)
            term = 2*(2*wall**2-1-a*a)*z/(1+a)**2 + ((1-a)/(1+a)*z)**2
            value = x*(x*x-base*base)*np.log1p(term)
            if paired:
                bottom = np.hypot(base, ell*sqrt(SPLIT))
                p = bottom + y*y
                value -= p*(p*p-bottom*bottom)*2*np.log1p(np.exp(-2*p))
            total += copies*(1 if m == 0 else 2)*np.sum(
                dim[use, None] * value * (2*y*w))
    return -2/(pi*pi*ell**4)*total


def energy(area, log_ratio, case, order, cutoff):
    r = exp(log_ratio)
    value = long_images(area, r, case, order, cutoff)
    value += interaction(area, r, case, order, cutoff)
    value += gauge(area, r, order)
    return value * area**4.5 / B


def minimum(area, case, order, cutoff, step):
    @lru_cache(None)
    def f(t):
        return energy(area, t, case, order, cutoff)

    def slope(t):
        return (f(t+step)-f(t-step))/(2*step)

    interval = (0., log(5.)) if case in ("paired", "paired4") else (-0.15, 0.18)
    t = brentq(slope, *interval, xtol=2e-12)
    curvature = (f(t+step)+f(t-step)-2*f(t))/step**2
    return t, exp(t), curvature


def leading_coefficients():
    """Evaluate the predictions independently of the finite determinant."""
    s = 5.5
    b = 2*gamma(3)*gamma(5)/(gamma(2.5)*gamma(s))
    j, k = np.meshgrid(np.arange(-100., 101.), np.arange(-100., 101.))
    nz = j*j+k*k > 0
    j, k = j[nz]**2, k[nz]**2
    D = j+k

    def ep(power):
        return np.sum(D**(-power))

    def deriv(t):
        dx, dz = j*exp(t), k*exp(-t)
        return -s*np.sum((dx-dz)/(dx+dz)**(s+1))

    def hessian(power):
        return power*np.sum(((power+1)*((j-k)/D)**2-1)*D**(-power))

    lead = -b*ep(5)/(2*hessian(s))
    first_hess = -10*hessian(4.5)/27 - b*(hessian(5)+ep(5)/4)
    face = 5*sqrt(pi)*gamma(5)*zeta(10)/gamma(s)

    # Integral of (9/2 - a d/da) J(a), in radial nine-momentum v.
    def integrand(v, a):
        q = sqrt(v*v+a*a)
        f = 1-10*v*v/(9*q*q)
        return v**8/sinh(q)**2 * (4.5*f - 20*v*v*a*a/(9*q**4)
                                    + 2*f*a*a/(q*tanh(q)))

    mixed = sum((1 if m == 0 else 2)*quad(integrand, 0, 100, args=(pi*m,))[0]
                for m in range(25)) * 2*pi/(gamma(4.5)*gamma(s))
    second_slope = -5*b*ep(4)/32 + 4.5*face + mixed
    correction = -(lead*first_hess+second_slope)/hessian(s)
    t = brentq(lambda y: deriv(y)+2**(-s)*deriv(y-log(2)), 0, log(2))
    P = 4*(1-2**(-10))*zeta(10)*sqrt(pi)*gamma(5)/gamma(s)
    threshold = 4.5*b*zeta(10)/zeta(9)
    Q = 2*zeta(9)*(SPLIT-threshold)/4.5
    print(f"Periodic tilt: {lead:.11f} {correction:+.11f} A")
    print(f"Flavour ratio: {exp(t):.9f}")
    print(f"Paired: P={P:.9f} Q={Q:.9f} critical mass^2={threshold:.9f}")
    for area in (0.01, 0.001):
        print(f"  A={area:g}  leading ratio={(P/(Q*area))**(1/9):.9f}")


    Q4 = 2*(SPLIT*(2+2**-8)*zeta(9)/4.5 - b*(2+2**-9)*zeta(10))
    print(f"Paired 3+1: P={3*P:.9f} Q={Q4:.9f}")
    for area in (0.005, 0.0002):
        r = (3*P/(Q4*area))**(1/9)
        print(f"  A={area:g}  predicted MW/omega1={weak_ratio(area, r):.9f}")


def weak_ratio(area, r):
    return sqrt(area*(1+r*r)*(1-area**2)/sqrt(1+area**2))


if __name__ == "__main__":
    leading_coefficients()
    print("order  area   case        ratio      log(r)/A     curvature    rel. error")
    for options in [(128, 22, 2e-4), (192, 28, 1e-4)]:
        def report(area, case, target, tolerance, corrected=False):
            t, r, curvature = minimum(area, case, *options)
            measured = t/area if case == "periodic" else r
            error = measured / target - 1
            tag = "order-2" if corrected else case
            status = "pass" if abs(error) <= tolerance and curvature > 0 else "miss"
            print(f"{options[0]}  {area:5g}  {tag:8}  {r:11.8f} "
                  f"{t/area:12.7f} {curvature:12.6f}  {error:+.5%} {status}")

        for i, area in enumerate((0.01, 0.001)):
            for case, targets in TARGETS.items():
                report(area, case, targets[i], {"periodic": 0.03, "flavour": 0.003,
                                                "paired": 0.05}[case])
        for area, target in [(0.005, -0.0245113793), (0.002, -0.0239870412)]:
            report(area, "periodic", target, 0.0005, corrected=True)
        for area, target in [(0.005, 0.170935), (0.0002, 0.0467011)]:
            t, r, curvature = minimum(area, "paired4", *options)
            weak = weak_ratio(area, r)
            error = weak/target - 1
            status = "pass" if abs(error) <= 0.02 and curvature > 0 else "miss"
            print(f"{options[0]}  {area:5g}  paired4  {r:11.8f} "
                  f"MW/omega1={weak:.9f}  curvature={curvature:.6f}  "
                  f"{error:+.5%} {status}")
