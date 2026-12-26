"""Checks of issue 42 in the cubic representation of Result 130.

Run OPENBLAS_NUM_THREADS=1 python3 paper/e6_interpolation.py from the root.
The floating-point projections are local tests of the analytic bounds.
"""

from fractions import Fraction
from itertools import combinations, product

import numpy as np
from numpy.linalg import norm

from e6_floor import compact, symmetric_tensor, symmetry_algebra


def diagonal(z):
    x = np.zeros(27, dtype=complex)
    x[[0, 4, 8]] = z
    return x


unit = diagonal([1, 1, 1])
cubic = symmetric_tensor()


def pairing(x):
    return np.einsum("abc,c->ab", cubic, x) - np.outer(x, x).conj()/3


def check_signs():
    def action(d):
        return np.concatenate([np.outer(d, d).ravel(), np.repeat(1/d, 3), np.tile(1/d, 3)])

    def preserves_cubic(g):
        a, b, c = np.nonzero(cubic)
        return np.all(g[a]*g[b]*g[c] == 1) and np.all(abs(g) == 1)

    signs = [action(np.array([a, b, a*b])) for a, b in product((-1, 1), repeat=2)]
    assert all(map(preserves_cubic, signs))
    assert np.array_equal(np.all(np.array(signs) == 1, axis=0), unit == 1)
    p = diagonal([1j, -1j, 1])
    q = p.conj()
    exchange = action(np.array([1j, -1j, 1]))
    assert preserves_cubic(exchange) and np.array_equal(exchange*p, q)
    assert np.array_equal(exchange*q, p)
    assert np.flatnonzero((unit == 1) & (exchange == 1)).tolist() == [8]
    assert np.vdot(p-q, p-q) == 8
    print("Cubic stabilizer, endpoint exchange and boundary variance passed.")


def exponential(h):
    eig, vec = np.linalg.eigh(-1j*h)
    return (vec*np.exp(1j*eig)) @ vec.conj().T


def tangent_generators():
    # Build generators whose velocities at I give an orthonormal real frame.
    algebra = compact(symmetry_algebra(cubic))
    velocity = algebra @ unit
    u, s, _ = np.linalg.svd(np.c_[velocity.real, velocity.imag], full_matrices=False)
    assert np.count_nonzero(s > 1e-8) == 26
    return np.einsum("ka,aij->kij", (u[:, :26]/s[:26]).T, algebra)


def project(mean, generators):
    # Exponential steps in the frame at the current iterate. A normal
    # residual shorter than the reach certifies a nearest point by (2).
    frame = np.eye(27)
    for _ in range(60):
        error = frame.conj().T @ mean - unit
        grad = ((generators @ unit).conj() @ error).real
        if norm(grad) < 1e-12:
            assert norm(error) < np.sqrt(2)
            return frame @ unit
        frame = frame @ exponential(np.einsum("k,kij->ij", grad, generators))
    raise AssertionError("Projection failed to converge in a test cube")


def check_chords(generators, rng):
    tangent = generators @ unit
    for _ in range(60):
        v = rng.normal(size=26)
        g = exponential(np.einsum("k,kij->ij", v, generators))
        a, b = rng.uniform(-np.pi, np.pi, size=2)
        z = np.exp(1j*np.array([a, b, -a-b]))
        y = g @ diagonal(z)
        x = g @ unit
        d = y-x
        s, p = norm(d)**2, np.prod(abs(1-z)**2)
        tangential = (tangent.conj() @ (g.conj().T @ d)).real
        assert abs(s - norm(tangential)**2 - s*s/8 + p/24) < 1e-10
        assert norm(pairing(y) - g.conj() @ pairing(diagonal(z)) @ g.conj().T) < 1e-10
        assert norm(pairing(y) - pairing(x), 2)**2 <= 2*s/3 + 1e-10
        block = (pairing(diagonal(z)) - pairing(unit))[np.ix_([0, 4, 8], [0, 4, 8])]
        squares = np.linalg.svd(block, compute_uv=False)**2
        total = 4*s/3 - (s*s-p)/18
        q = s*s*p/81
        assert abs(sum(squares)-total) < 1e-10
        assert abs(np.prod(squares)-q) < 1e-10
        r = 2*s/3
        assert abs(np.prod(r-squares) - (r*(r-total/2)**2 - (1-r/4)*q)) < 1e-10
    near = diagonal(np.exp(1j*np.array([1, 1, -2])*1e-5))
    ratio = norm(pairing(near)-pairing(unit), 2)/norm(near-unit)
    assert abs(ratio - np.sqrt(2/3)) < 1e-9
    print("Normal chord, pairing covariance, diagonal polynomial and sharp limit passed.")


def check_cube(generators, rng):
    def rotation(length):
        v = rng.normal(size=26)
        return exponential(np.einsum("k,kij->ij", length*v/norm(v), generators))

    corners = list(product((0, 1), repeat=3))
    # Two independent moves and an adjacent cube with the same four face values.
    data = {c: rotation(0.65) @ unit for c in product((0, 1, 2), (0, 1), (0, 1))}
    data.update({3: rotation(0.65) @ unit, 4: rotation(0.65) @ unit})

    def mean(y, offset, t, u):
        a = (np.array(y) - [offset, 0, 0])/4
        weights = np.array([np.prod(np.where(c, a, 1-a)) for c in corners])
        assert min(weights) >= 0 and abs(sum(weights)-1) < 1e-12
        vals = dict(data)
        for corner, new, f in [((1, 0, 0), 3, t), ((1, 1, 1), 4, u)]:
            vals[corner] = (1-f)*data[corner] + f*data[new]
        return sum(w*vals[i+offset//4, j, k] for w, (i, j, k) in zip(weights, corners))

    left = mean([4, 1, 2], 0, 0.3, 0.8)
    right = mean([4, 1, 2], 4, 0.3, 0.8)
    assert norm(left-right) < 1e-12
    b = mean([3.75, 1.25, 2.25], 0, 0.3, 0.8)
    bp = mean([4.25, 1.75, 2.25], 4, 0.3, 0.8)
    y, yp = (project(m, generators) for m in (b, bp))
    diameter = max(norm(x-z) for x, z in combinations(data.values(), 2))
    assert norm(b-bp) <= diameter/4
    lip = (1-9*diameter**2/40)**(-0.5)
    assert norm(y-yp) <= lip*norm(b-bp) + 1e-10
    assert np.sqrt(1.5)*norm(pairing(y)-pairing(yp), 2) <= lip*diameter/4
    g = rotation(0.4)
    assert norm(project(g @ b, generators) - g @ y) < 1e-10
    print("Shared face, two moving corners, crossing hop and rotated projection passed.")


def check_hops():
    pauli = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    total = np.zeros((2, 2), complex)
    for i, j in combinations(range(3), 2):
        for a, b in product((-1, 1), repeat=2):
            h = np.eye(2)/6 + (a*pauli[i]+b*pauli[j])/(4*np.sqrt(3))
            val, vec = np.linalg.eigh(h)
            total += (vec*abs(val)) @ vec.conj().T
    assert norm(total - 12*np.eye(2)/np.sqrt(24)) < 1e-12
    d = Fraction(185, 100)
    mu2 = d**2/(16*(1-Fraction(9, 40)*d**2))
    assert 0 < mu2 < Fraction(965, 1000)**2 < Fraction(993, 1000)**2
    assert 2 + 1/Fraction(35, 10000) < 400
    print(f"12 spin hops and rational margin passed. Bound on half commutator {np.sqrt(float(mu2)):.8f} (rounded).")


if __name__ == "__main__":
    check_signs()
    basis = tangent_generators()
    random = np.random.default_rng(42)
    check_chords(basis, random)
    check_cube(basis, random)
    check_hops()
