"""Checks for result 128: the tower of spaces in the pairing mechanism.

Run:  OPENBLAS_NUM_THREADS=1 python3 paper/tower_floors.py
Python 3 with NumPy, about fifteen seconds.

The sixteen fields are half of the exterior algebra of C^5. The vector X = (z1, z2, z3, w0, w+) of Spin(10)
is written in real components, first the real and then the imaginary parts.
"""
from fractions import Fraction

import numpy as np

RNG = np.random.default_rng(1)
COLOUR, WEAK = [0, 1, 2], [3, 4]
Y, BL, T3L, T3R, EM, PHASE = [-1/3]*3 + [1/2]*2, [-2/3]*3 + [0, 0], [0]*3 + [-1/2, 1/2], [0]*3 + [1/2]*2, [-1/3]*3 + [0, 1], [1]*5


# ------------------------------------------------ rotations of R^10 on the vector and on the sixteen
def planes():
    lower = []
    for i in range(5):
        m = np.zeros((32, 32))
        for s in range(32):
            if s >> i & 1:
                m[s ^ (1 << i), s] = (-1)**bin(s & ((1 << i) - 1)).count("1")
        lower.append(m)
    gamma = [m + m.T for m in lower] + [1j*(m - m.T) for m in lower]
    half = np.eye(32)[:, [s for s in range(32) if bin(s).count("1") % 2 == 0]]
    out = {}
    for i in range(10):
        for j in range(i):
            r = np.zeros((10, 10))
            r[i, j], r[j, i] = 1, -1
            out[i, j] = r, half.T @ (gamma[i] @ gamma[j]) @ half/2
    return out


PLANES = planes()


def from_matrix(m):
    """Antihermitian 5x5 matrix on C^5 -> its action on R^10 and on the sixteen."""
    r = np.block([[m.real, -m.imag], [m.imag, m.real]])
    return r, sum(r[i, j]*s for (i, j), (_, s) in PLANES.items())


def special_unitary(index):
    e = lambda i, j: np.eye(5)[:, [i]] @ np.eye(5)[[j]].astype(complex)
    pairs = [(i, j) for i in index for j in index if i < j]
    return ([from_matrix(e(i, j) - e(j, i)) for i, j in pairs] + [from_matrix(1j*(e(i, j) + e(j, i))) for i, j in pairs]
            + [from_matrix(1j*(e(i, i) - e(j, j))) for i, j in zip(index, index[1:])])


def phase(q):
    return [from_matrix(1j*np.diag(q).astype(complex))]


def orthogonal(index):
    return [PLANES[i, j] for i in index for j in index if i > j]


SM = special_unitary(COLOUR) + special_unitary(WEAK) + phase(Y)
SIX, FOUR = [0, 1, 2, 5, 6, 7], [3, 4, 8, 9]                              # real components of the colour and of the weak part
# space, dimension, its symmetry group, phases left out, fixed directions, chiral fields
FLOORS = [("S9", 9, "SO(10)", orthogonal(range(10)), 0, 0, 16),
          ("S5 x S3", 8, "SU(4) x SU(2) x SU(2)", orthogonal(SIX) + orthogonal(FOUR), 0, 0, 16),
          ("CP4", 8, "SU(5)", special_unitary(COLOUR + WEAK), 1, 0, 15),
          ("Mpqr", 7, "SU(3) x SU(2) x U(1)", SM, 1, 0, 15),
          ("CP2 x S2", 6, "SU(3) x SU(2)", special_unitary(COLOUR) + special_unitary(WEAK), 2, 0, 14),
          ("S5 x S1", 6, "SU(4) x U(1) of T3", orthogonal(SIX) + phase(T3L), 0, 0, 16),
          ("CP2 x S1", 5, "SU(3) x U(1) of charge", special_unitary(COLOUR) + phase(EM), 1, 2, 0),
          ("S5", 5, "SU(4)", orthogonal(SIX), 0, 4, 0)]
# further groups: title, fixed directions, chiral fields
OTHERS = [("SU(5) and the phase of CP4", special_unitary(COLOUR + WEAK) + phase(PHASE), 0, 16), ("Standard Model and B-L", SM + phase(BL), 0, 16),
          ("U(3) and B-L", special_unitary(COLOUR) + phase(EM) + phase(BL), 2, 0), ("charge alone, S1", phase(EM), 2, 0)]


def kernel(m):
    _, s, v = np.linalg.svd(m)
    return v[(s > 1e-9).sum():].conj().T


def fixed_directions(group):
    return kernel(np.vstack([v for v, _ in group])).shape[1]


def mass_rank(group):
    """Largest rank of a symmetric 16x16 matrix that is invariant under the group."""
    slots = [(i, j) for i in range(16) for j in range(i + 1)]
    basis = np.zeros((len(slots), 16, 16))
    for k, (i, j) in enumerate(slots):
        basis[k, i, j] = basis[k, j, i] = 1
    normal = np.zeros((len(slots), len(slots)), complex)
    for _, s in group:
        half = np.tensordot(basis, s, (2, 0))
        change = (half + half.transpose(0, 2, 1)).reshape(len(slots), -1)
        normal += change.conj() @ change.T
    values, vectors = np.linalg.eigh(normal)
    null = vectors[:, values < 1e-9]
    if null.shape[1] == 0:
        return 0
    c = null @ (RNG.normal(size=null.shape[1]) + 1j*RNG.normal(size=null.shape[1]))
    return np.linalg.matrix_rank(np.einsum("k,kab->ab", c, basis), tol=1e-8)


def orbit_dimension(group):
    x = RNG.normal(size=10)
    return np.linalg.matrix_rank(np.array([v @ x for v, _ in group]), tol=1e-9)


def commuting_phases(group):
    """Dimension of N(H)/H for the orbit G/H of a generic X: tangent vectors that the stabilizer H fixes."""
    x = RNG.normal(size=10)
    tangent = np.array([v @ x for v, _ in group]).T
    _, s, v = np.linalg.svd(tangent)
    rank = (s > 1e-9).sum()
    stabilizer = [sum(c*g for c, (g, _) in zip(row, group)) for row in v[rank:]]
    if not stabilizer:
        return rank
    q = np.linalg.svd(tangent)[0][:, :rank]
    return kernel(np.vstack([h @ q for h in stabilizer])).shape[1]


def check_orbits():
    """Proposition 128.1: the generic orbits of the unbroken groups and the phases that commute with them."""
    for title, group, orbit, phases in (("SU(5)", special_unitary(COLOUR + WEAK), 9, 1), ("Standard Model", SM, 8, 2),
                                        ("U(3)", special_unitary(COLOUR) + phase(EM), 6, 2), ("U(1) of charge", phase(EM), 1, 1)):
        assert (orbit_dimension(group), commuting_phases(group)) == (orbit, phases)
        print(f"{title:15s} orbit of dimension {orbit}, commuting phases {phases}, quotients down to dimension {orbit - phases}")


def check_free_cumulants(top=12):
    """Free cumulants of one component of a uniform unit vector in R^N: they vanish beyond the second for N = 4."""
    for n in (2, 4, 6, 10):
        m = [Fraction(1)] + [Fraction(0)]*top
        for k in range(2, top + 1, 2):
            m[k] = m[k - 2]*Fraction(k - 1, n + k - 2)
        kappa = [Fraction(0)]*(top + 1)
        for k in range(1, top + 1):                                     # m_k = sum over s of kappa_s [t^(k-s)] M(t)^s
            total, power = Fraction(0), [Fraction(1)] + [Fraction(0)]*top
            for s in range(1, k):
                power = [sum(power[i]*m[j - i] for i in range(j + 1)) for j in range(top + 1)]
                total += kappa[s]*power[k - s]
            kappa[k] = m[k] - total
        assert kappa[2] == Fraction(1, n) and kappa[4] == Fraction(n - 4, n*n*(n + 2))
        assert n != 4 or not any(kappa[3:])
        print(f"sphere in R^{n}: free cumulants of a component {kappa[2]}, {kappa[4]}, {kappa[6]}")


def check_floors():
    for name, dimension, title, group, left_out, fixed, chiral in FLOORS:
        orbit, f, r = orbit_dimension(group), fixed_directions(group), mass_rank(group)
        assert orbit - left_out == dimension                            # the space is the orbit without the phases left out
        assert (f, 16 - r) == (fixed, chiral)
        assert (f == 0) == (r < 16)                                     # a direction is fixed exactly if no field is chiral
        print(f"{name:9s} {dimension} = {orbit} - {left_out}   {title:23s} fixed directions {f}  chiral fields {16 - r}")
    for title, group, fixed, chiral in OTHERS:
        f, r = fixed_directions(group), mass_rank(group)
        assert (f, 16 - r) == (fixed, chiral) and (f == 0) == (r < 16)
        print(f"{'':16s} {title:27s} fixed directions {f}  chiral fields {16 - r}")


# ------------------------------------------------ the relation between the couplings (Proposition 128.5)
def check_relation():
    """|Y X|^2 = mean over weak generators + 2/3 mean over colour generators at every point, and the scale where the measured couplings obey it."""
    def length(group, x):                                               # mean of |t x|^2 over generators with tr t^2 = 1/2, that is unit real trace
        v = np.array([g for g, _ in group])
        gram = -np.einsum("aij,bji->ab", v, v)                          # the diagonal generators of the basis are not orthogonal
        return np.trace(np.linalg.solve(gram, (v @ x) @ (v @ x).T))/len(group)
    y = phase(Y)[0][0]
    for _ in range(200):
        x = RNG.normal(size=10)
        x /= np.linalg.norm(x)
        assert abs(np.linalg.norm(y @ x)**2 - length(special_unitary(WEAK), x) - 2/3*length(special_unitary(COLOUR), x)) < 1e-12
    fields = {"generation": [(6, 1/6, 3, 2), (3, -2/3, 3, 1), (3, 1/3, 3, 1), (2, -1/2, 1, 2), (1, 1, 1, 1)], "Higgs doublet": [(2, 1/2, 1, 2)]}
    for content in fields.values():                                     # number, hypercharge, colour and weak dimension of each field
        s_y = sum(n*q*q for n, q, _, _ in content)
        s_2 = sum(c/2 for _, _, c, d in content if d == 2)
        s_3 = sum(d/2 for _, _, c, d in content if c == 3)
        assert abs(s_y - s_2 - 2/3*s_3) < 1e-12
    inverse_em, sin2, alpha3 = 127.951, .23122, .1180                   # at the Z mass, 91.19 GeV
    gap = (1 - 2*sin2)*inverse_em - 2/3/alpha3
    log = gap*3*np.pi/22                                                # only W bosons and gluons move the combination
    i2, i3 = sin2*inverse_em + 19/12/np.pi*log, 1/alpha3 + 7/2/np.pi*log
    share = 2/3*i2/i3
    share /= 1 + share
    scale = 91.19*np.exp(log)
    assert abs(gap - 63.1) < .1 and abs(scale/5.1e13 - 1) < .02 and abs(share - .43) < .005 and abs(i2/(2*i2 + 2/3*i3) - .385) < .001
    print(f"1/alpha_Y - 1/alpha_2 - (2/3)/alpha_3 = {gap:.1f} at the Z mass, zero at {scale:.2e} GeV; share {share:.3f}, sin^2 theta {i2/(2*i2 + 2/3*i3):.4f}")


# ------------------------------------------------ the circles of M^pqr
def check_circles():
    charge = lambda q: -np.linalg.eigvalsh(phase(q)[0][1]/1j)           # minus sign: this half of the algebra is the conjugate sixteen
    for a, b in ((-2, 3), (1, 1), (1, 0), (0, 1), (-4, 1), (2, 1), (-2, 1), (4, -6)):
        circle = [a]*3 + [b]*2
        assert np.allclose(circle, -1.5*a*np.array(BL) + 2*b*np.array(T3R))
        q, neutrino = charge(circle), -(3*a + 2*b)/2
        k = abs(q - neutrino).argmin()
        assert abs(q[k] - neutrino) < 1e-9 and abs(q.sum()) + abs((q**3).sum()) < 1e-7
        rest = np.delete(q, k)
        free = abs(rest.sum()) + abs((rest**3).sum()) < 1e-7
        assert free == (3*a + 2*b == 0)
        print(f"circle ({a:2d},{b:2d}): neutrino charge {neutrino:5.1f}, fifteen fields without anomaly: {free}")


# ------------------------------------------------ the pairing as a real structure, and the cubic form of E6
def pairing():
    """The ten symmetric matrices N_a with S^T N(X) + N(X) S = -N(R X) for every rotation (R, S), normalized to unitary N(n)."""
    slots = [(i, j) for i in range(16) for j in range(i + 1)]
    basis = np.zeros((136, 16, 16))
    for k, (i, j) in enumerate(slots):
        basis[k, i, j] = basis[k, j, i] = 1
    rows, cols = np.array(slots).T
    normal = np.zeros((1360, 1360), complex)
    for r, s in PLANES.values():
        half = np.tensordot(basis, s, (2, 0))
        change = (half + half.transpose(0, 2, 1))[:, rows, cols]
        m = np.kron(np.eye(10), change.T) + np.kron(r.T, np.eye(136))
        normal += m.conj().T @ m
    values, vectors = np.linalg.eigh(normal)
    assert (values < 1e-8).sum() == 1                                   # one equivariant map up to a factor
    n = np.einsum("ak,kij->aij", vectors[:, 0].reshape(10, 136), basis)
    return n/np.sqrt(np.trace(n[0].conj().T @ n[0]).real/16)


def check_top_floor():
    pair = pairing()
    n = RNG.normal(size=10)
    n /= np.linalg.norm(n)
    m = np.einsum("a,aij->ij", n, pair)
    assert abs(m - m.T).max() < 1e-12 and abs(m.conj() @ m - np.eye(16)).max() < 1e-10
    moved = np.array([(s - m.conj() @ s.conj() @ m).ravel() for _, s in PLANES.values()]).T
    stabilizer = 45 - np.linalg.matrix_rank(np.vstack([moved.real, moved.imag]), tol=1e-9)
    assert stabilizer == 36
    print("one equivariant pairing; real structure with stabilizer of dimension", stabilizer)
    gradients = []
    for _ in range(1000):
        y = RNG.normal(size=27) + 1j*RNG.normal(size=27)
        a, p, v = y[0], y[1:17], y[17:]
        g = np.r_[v @ v/2, 2*np.einsum("a,aij,j->i", v, pair, p), a*v + np.einsum("i,aij,j->a", p, pair, p)]
        gradients.append(np.outer(g, y).ravel())
    g = np.array(gradients)
    values, vectors = np.linalg.eigh(g.conj().T @ g)
    algebra = vectors[:, values < 1e-9*values[-1]].T.reshape(-1, 27, 27)
    assert len(algebra) == 78
    for name, first, rank in (("the vector with a singlet", 1, 52), ("the vector alone", 0, 36)):
        x = np.r_[first, np.zeros(16), n].astype(complex)
        images = np.array([e @ x for e in algebra]).T
        _, s, vh = np.linalg.svd(images)
        sub = np.einsum("ka,aij->kij", vh[(s > 1e-8).sum():].conj(), algebra)
        k = len(sub)
        inverse = np.linalg.pinv(sub.reshape(k, -1).T)
        adjoint = np.array([inverse @ (np.einsum("ab,kbc->kac", t, sub) - np.einsum("kab,bc->kac", sub, t)).reshape(k, -1).T for t in sub])
        killing = np.linalg.matrix_rank(np.einsum("iab,jba->ij", adjoint, adjoint), tol=1e-6)
        assert (k, killing) == (52, rank)
        print(f"cubic form with 78 generators; {name} keeps {k}, Killing form of rank {killing}")


if __name__ == "__main__":
    check_orbits()
    check_floors()
    check_relation()
    check_circles()
    check_free_cumulants()
    check_top_floor()
    print("all checks passed")
