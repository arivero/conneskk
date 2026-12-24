"""Checks for result 130: the pairing space E6/F4 of a 27 of Weyl fermions.
The 27 is written as three 3x3 matrices (X, Y, Z) with the cubic form det X + det Y + det Z - tr XYZ.
usage: python3 paper/e6_floor.py   (a second)"""
import itertools

import numpy as np

n = 27


def ok(name, value):
    print('pass ' if value else 'FAIL ', name)
    return value


def split(v):
    return [v[9 * i:9 * i + 9].reshape(3, 3) for i in range(3)]


def symmetric_tensor():
    eps = {p: round(np.linalg.det(np.eye(3)[list(p)])) for p in itertools.permutations(range(3))}
    d = np.zeros((n, n, n))
    for b in range(3):
        for i, j in itertools.product(eps, repeat=2):
            d[tuple(9 * b + 3 * i[k] + j[k] for k in range(3))] += eps[i] * eps[j]
    for i, j, k in itertools.product(range(3), repeat=3):
        for p in itertools.permutations((3 * i + j, 9 + 3 * j + k, 18 + 3 * k + i)):
            d[p] -= 1
    return d


def symmetry_algebra(d):
    rows = []
    for a, b, c in itertools.combinations_with_replacement(range(n), 3):
        r = np.zeros((n, n))
        r[:, a] += d[:, b, c]
        r[:, b] += d[a, :, c]
        r[:, c] += d[a, b, :]
        rows.append(r.ravel())
    s, v = np.linalg.eigh(np.array(rows).T @ np.array(rows))
    return v[:, s < 1e-9].T.reshape(-1, n, n)


def compact(t):
    g = [1j * (x + x.T) for x in t] + [x - x.T for x in t]
    b = np.array([np.r_[x.real.ravel(), x.imag.ravel()] for x in g])
    _, s, v = np.linalg.svd(b, full_matrices=False)
    v = v[s > 1e-9]
    return (v[:, :n * n] + 1j * v[:, n * n:]).reshape(-1, n, n)


def act(g, phi):
    x = g @ phi
    return np.c_[x.real, x.imag]


def stabilizer(g, phi):
    _, s, v = np.linalg.svd(act(g, phi).T)
    k = int((s > 1e-8).sum())
    return k, np.einsum('ab,bcd', v[k:], g)


if __name__ == '__main__':
    d = symmetric_tensor()
    v = np.random.default_rng(1).normal(size=n)
    x, y, z = split(v)
    good = ok('cubic form', np.isclose(np.einsum('abc,a,b,c', d, v, v, v) / 6, sum(np.linalg.det(m) for m in (x, y, z)) - np.trace(x @ y @ z)))
    e6 = compact(symmetry_algebra(d))
    good &= ok('symmetry algebra of dimension 78', len(e6) == 78)
    unit = np.zeros(n, complex)
    unit[[0, 4, 8]] = 1
    dim, f4 = stabilizer(e6, unit)
    good &= ok('orbit of the unit element has dimension 26, stabilizer 52 (F4)', (dim, len(f4)) == (26, 52))
    h = np.einsum('abc,c', d, unit)
    trace = np.real(unit) / 3 ** .5
    good &= ok('cubic coupling to the unit element: masses 1 (26 times) and 2 (once)', np.allclose(np.sort(np.linalg.svd(h)[1]), [1] * 26 + [2]))
    m0 = h - np.outer(trace, trace)
    good &= ok('unitary symmetric mass matrix, invariant under F4', np.allclose(m0 @ m0.conj().T, np.eye(n)) and np.allclose(m0, m0.T) and max(np.abs(q.T @ m0 + m0 @ q).max() for q in f4) < 1e-8)
    single = np.zeros(n, complex)
    single[0] = 1
    k, so10 = stabilizer(e6, single)
    good &= ok('stabilizer of a point of the smallest orbit: Spin(10), dimension 45', len(so10) == 45)
    k, so9 = stabilizer(so10, unit)
    good &= ok('Spin(10) orbit of the unit element: dimension 9, stabilizer 36 (Spin(9))', (k, len(so9)) == (9, 36))
    cas = -sum(q @ q for q in so10)
    e, w = np.linalg.eigh(cas)
    sizes = {float(np.round(t, 6)): int(c) for t, c in zip(*np.unique(np.round(e, 6), return_counts=True))}
    good &= ok('27 = 1 + 10 + 16 under Spin(10): %s' % sorted(sizes.values()), sorted(sizes.values()) == [1, 10, 16])
    value = [t for t, c in sizes.items() if c == 16][0]
    s16 = w[:, np.isclose(e, value, atol=1e-5)]
    rest = w[:, ~np.isclose(e, value, atol=1e-5)]
    good &= ok('mass matrix does not mix the 16 with 10 + 1 and is unitary on the 16', np.abs(s16.T @ m0 @ rest).max() < 1e-8 and np.allclose((s16.T @ m0 @ s16) @ (s16.T @ m0 @ s16).conj().T, np.eye(16)))
    print('all checks passed' if good else 'SOME CHECKS FAILED')
