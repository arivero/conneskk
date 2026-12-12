"""Finite-wall photon cuts registered in a3f531a. Run with Python 3 and NumPy.

Set R=1, A_*=1 and use the z-constant sector. N midpoint cells yield a
square chiral mass matrix after imposing both endpoint lines. No continuum
secular equation or analytic axial wave function enters the computation.
All cuts are in 12 pi^2 rho units, and e^2 is stripped from photon widths.
"""
import os

if __name__ == "__main__":
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np


I2 = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])


def wall_modes(h, lam, cells):
    """Signed masses and both normalized wavefunctions in the original copy basis."""
    c = h**3
    s = np.sqrt(1 - c*c)
    T, L = c*Z + s*X, s*Z - c*X
    sign = np.sign(lam)
    endpoints = [np.linalg.eigh(s*L + side*c*sign*T)[1] for side in (-1, 1)]

    def derivative(column):
        # The two endpoint vectors must lie on their prescribed lines.
        # All interior nodal values are independent. Invert the midpoint map.
        nodes = np.zeros((2*cells + 2, 2*cells))
        nodes[:2, 0], nodes[-2:, -1] = (end[:, column] for end in endpoints)
        nodes[2:-2, 1:-1] = np.eye(2*cells - 2)
        average = (nodes[2:] + nodes[:-2])/2
        diff = (nodes[2:] - nodes[:-2]) * (cells/h)
        return np.linalg.solve(average.T, diff.T).T

    # Discrete integration by parts pairs the complementary endpoint lines.
    diff = derivative(1)
    np.testing.assert_allclose(diff.T, -derivative(0), atol=1e-8, rtol=1e-11)
    insertion = np.kron(np.eye(cells), T)
    left, masses, right_t = np.linalg.svd(diff + lam*insertion)
    # Choose the sign of the physical lowest mass to agree with D5.
    # Columns contain sqrt(dx/ell) times the unit-average mode at each midpoint.
    u = right_t[::-1].T
    v = sign * left[:, ::-1]
    mass = sign * masses[::-1]
    harmonic = np.tile(I2, (cells, 1))/np.sqrt(cells)
    diagonal = v[:, 0] @ insertion @ u[:, 0]
    # The outgoing zero mode has opposite chirality to each incoming profile.
    to_zero = np.stack((harmonic[:, 1] @ insertion @ u,
                        harmonic[:, 0] @ insertion @ v), axis=1)
    return mass, diagonal, to_zero


# Mostly-minus Minkowski matrices in the Dirac representation.
G = [np.kron(Z, I2)] + [np.kron(1j*Y, p) for p in (X, Y, Z)]
G5 = 1j * G[0] @ G[1] @ G[2] @ G[3]
I4 = np.eye(4)
PROJECTORS = np.stack(((I4 + G5)/2, (I4 - G5)/2))


def slash(energy, pz):
    return energy * G[0] - pz * G[3]


def spin_sum(outgoing, incoming, q, components, charge, dipoles):
    """Contract the spatial polarizations with Dirac and chiral Pauli vertices."""
    moment = np.asarray(dipoles) @ PROJECTORS.reshape(2, 16)
    moment = moment.reshape(moment.shape[:-1] + (4, 4))
    total = 0.
    for i in components:
        # i sigma^{i nu} q_nu = -[gamma^i, slash(q)]/2.
        vertex = charge*G[i] - (G[i] @ q - q @ G[i]) @ moment/2
        adjoint = G[0] @ vertex.conj().swapaxes(-2, -1) @ G[0]
        total += np.trace(outgoing @ vertex @ incoming @ adjoint,
                          axis1=-2, axis2=-1).real
    return total


def pair(s, a, b, charge, dipoles):
    """One ordered fermion-antifermion pair of signed masses a and b."""
    energy = np.sqrt(s)
    if energy <= abs(a) + abs(b):
        return 0.
    e1 = (s + a*a - b*b)/(2*energy)
    p = np.sqrt(e1*e1 - a*a)
    trace = spin_sum(slash(e1, p) + a*I4, slash(energy-e1, -p) - b*I4,
                     slash(energy, 0), (1, 2, 3), charge, dipoles)
    return (2*p/energy)*trace/(4*s)


def radiative(mass, dipoles):
    """Physical photon width divided by e^2 |M|^3 for decay to a massless mode."""
    # Scale momenta by |M|. The two density matrices and the two dipole
    # vertices supply |M|^4. Two-body phase space gives 1/(16 pi |M|).
    parent = G[0] + np.sign(mass)[:, None, None] * I4
    trace = spin_sum(slash(0.5, -0.5), parent, slash(-0.5, -0.5),
                     (1, 2), 0., dipoles)
    return trace/(2*16*np.pi)  # average over the two parent spin states


def compare(h, cells):
    charges = [2/3]*3 + [-1/3]*3 + [-1., 0.]
    geometric = coefficient = mixed = lowest = full = 0.
    for sign in (-1, 1):
        lam = sign*np.sqrt(5.)
        masses, overlap, _ = wall_modes(h, lam, cells)
        m5 = masses[0]
        s = 4.8*m5*m5
        for w in (-2/3, 2/3):
            # Each geometric weight occurs on three scalar harmonics per sign.
            moment = -overlap*w/(4*lam)
            for charge in charges:
                geometric += 3*pair(s, m5, m5, charge + w, [moment, moment])
                coefficient += 3*pair(s, m5, m5, charge, [0., 0.])

        masses, _, overlaps = wall_modes(h, sign*np.sqrt(8.), cells)
        m8 = masses[0]
        # The harmonic state maps to i K-flat, split between the two D5
        # signs. The matrix element into the harmonic state is its conjugate.
        dipoles = 1j * (2/3) * overlaps/(4*np.sqrt(2.))
        for mass, moments in zip(masses, dipoles):
            if abs(mass) >= 4:
                break
            mixed += len(charges) * (pair(16., 0., mass, 0., moments)
                                     + pair(16., mass, 0., 0., moments[::-1].conj()))
        widths = radiative(masses, dipoles)
        lowest += widths[0]
        full += widths.sum()

    # Parseval check per particle coefficient over both signed sphere towers.
    np.testing.assert_allclose(full, (2/3)**2/(16*8*np.pi), rtol=1e-10)
    return m5, m8, geometric/coefficient, mixed, lowest/full


if __name__ == "__main__":
    print("h     cells    M5 R         M8 R         5+5 ratio    0+8 cut      width share")
    for h, targets in [(0.5, [1.232010, 1.297184, 0.994654]),
                       (0.75, [1.181699, 0.748516, 0.937288])]:
        for cells in (128, 256):
            row = compare(h, cells)
            print(f"{h:.2f} {cells:6d}  " + "  ".join(f"{x:.9f}" for x in row))
            np.testing.assert_allclose(row[2:], targets, rtol=0.001)
