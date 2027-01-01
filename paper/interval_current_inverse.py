"""Finite interval current inverse of Result 118.

python3 -I paper/interval_current_inverse.py             # two calibration moments
python3 -I paper/interval_current_inverse.py --compare   # also test the third

The inverse accepts only normalized matrix moments. The position-space
calculation uses the original first-order equations and wall conditions.
"""

import argparse
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq

# A non-real, nondiagonal wall and three different singlet localizations.
WALL = np.array([[1, 1j/3, 0], [0, 2/3, 1/4], [1/5, 0, 3/4]])
BULK = np.array([-1., 0., 1.5])


def adjoint(x):
    return x.conj().T


def hermitian(x):
    return (x + adjoint(x))/2


def coefficients(c):
    """The first three coefficients in b(c,y)=b0-y*b1-y^2*b2+O(y^3)."""
    if abs(c) < 0.02:
        z = c*c
        b0 = 1 - c + z*(1/3 + z*(-1/45 + z*(2/945 - z/4725)))
        b1 = 1/3 + z*(-2/45 + z*(6/945 - 4*z/4725))
        b2 = 1/45 + z*(-6/945 + 6*z/4725)
    else:
        ct = 1/np.tanh(c)
        cs = 1/np.sinh(c)**2
        b0 = 2*c/np.expm1(2*c)
        b1 = (ct - c*cs)/(2*c)
        b2 = (ct + c*cs - 2*c*c*ct*cs)/(8*c**3)
    return b0, b1, b2


def local_ratio(c):
    b0, b1, _ = coefficients(c)
    return b1/b0


def inverse(a, b):
    """Recover C up to ordering and X up to the right basis, then forecast D."""
    eye = np.eye(len(a))
    k0 = hermitian(a - eye/3)
    k1 = hermitian(b - a@a - eye/45)
    weights, axes = np.linalg.eigh(k0)
    if weights[0] <= 0:
        raise ValueError("the first boundary moment must be positive definite")
    root = (axes*np.sqrt(weights))@adjoint(axes)
    inv = (axes/np.sqrt(weights))@adjoint(axes)
    h, v = np.linalg.eigh(hermitian(inv@k1@inv))
    if h[0] <= 0:
        raise ValueError("the second boundary moment must be positive definite")
    # This numerical bracket covers the test member, not the domain of the theorem.
    c = np.array([brentq(lambda z: local_ratio(z) - r, -20, 20, xtol=1.e-14)
                  for r in h])
    b0, _, b2 = np.array([coefficients(z) for z in c]).T
    x = inv @ (v/np.sqrt(b0))
    k2 = root @ (v*(h*h + b2/b0)) @ adjoint(v) @ root
    third = k2 + a@b + b@a - a@a@a + 2*eye/945
    return c, x, hermitian(third)


def interval_moments(wall, bulk, count, order=32):
    """Apply the inverse Dirac operator repeatedly to each flat Q source.

    Integrate the inhomogeneous first-order systems directly from the
    uncoupled end, with the values at the other end fixed by the graph.
    A matrix column labels the source; a row labels the bulk field.
    """
    t, weight = leggauss(order)
    t, weight = (1+t)/2, weight/2
    eye = np.eye(len(bulk))
    xinv = np.linalg.inv(wall)

    def integral(f, lo=0., hi=1.):
        return (hi-lo)*sum(w*f(lo+(hi-lo)*u) for u, w in zip(t, weight))

    def gram(pair):
        q, u = pair
        return integral(lambda y: adjoint(q(y))@q(y) + adjoint(u(y))@u(y))

    def right(pair):
        q, u = pair
        end = xinv @ integral(q)
        return (lambda y: integral(q, 0., y),
                lambda y: np.exp(bulk[:, None]*(1-y))*end
                - integral(lambda z: np.exp(bulk[:, None]*(z-y))*u(z), y, 1.))

    def left(pair):
        q, u = pair

        def ul(y):
            return -integral(lambda z: np.exp(bulk[:, None]*(y-z))*u(z), 0., y)
        end = -adjoint(xinv) @ ul(1.)
        return (lambda y: end + integral(q, y, 1.), ul)

    # First inverse applied to the flat unit source (I,0).
    pair = (lambda y: y*eye, lambda y: np.exp(bulk[:, None]*(1-y))*xinv)
    yield gram(pair)
    pair = left(pair)
    yield gram(pair)
    if count == 3:
        yield gram(right(pair))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare", action="store_true")
    args = parser.parse_args()
    a, b = interval_moments(WALL, BULK, 2)
    c, x, third = inverse(a, b)
    print("Inverse from moments one and two")
    print("Singlet localizations:", c)
    print("Squared wall singular values:", np.linalg.eigvalsh(x@adjoint(x)))
    print("Predicted third inverse moment:")
    print(np.array2string(third, precision=12))
    print("Trace:", np.trace(third).real)
    if not args.compare:
        return
    _, _, measured = interval_moments(WALL, BULK, 3, order=48)
    error = np.linalg.norm(third-measured)/np.linalg.norm(measured)
    print("Relative Frobenius error:", error)
    assert np.linalg.norm(c-BULK) < 1.e-9
    assert np.linalg.norm(x@adjoint(x)-WALL@adjoint(WALL)) < 1.e-9
    assert error < 1.e-9


if __name__ == "__main__":
    main()
