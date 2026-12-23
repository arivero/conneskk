"""Open neutrino line of the fourth-colour exchange on the slabs of results 89, 109 and 111, r = 1. Checks of result 117.

Run OPENBLAS_NUM_THREADS=1 python3 paper/odd_insertion.py (a few seconds).
"""
from fractions import Fraction as F

import numpy as np

from interval_mass_response import B, H5, LEFT, LINKS, RIGHT

LENGTH = RIGHT - LEFT
N = 4001
y = np.linspace(LEFT, RIGHT, N)
w = np.full(N, y[1] - y[0])
w[1:-1:2] *= 4 / 3
w[2:-1:2] *= 2 / 3
w[[0, -1]] /= 3                                                                             # Simpson weights


# 1. charge lattice: Z = exp(2 pi i Q) exp(i pi (B-L)) (-1)^F is a colour-centre element on every root
b_minus_l = [F(1, 3)] * 3 + [F(-1), F(0), F(0), F(0)]
t3r = [F(0)] * 5 + [F(-1, 2), F(1, 2)]
hyper = [x / 2 + t for x, t in zip(b_minus_l, t3r)]
flux = [2, 2, 2, 2, 0, 1, 1]                                                                # monopole degree of E_ij is flux_i - flux_j
triality = [1, 1, 1, 0, 0, 0, 0]
for i in range(7):
    for j in range(7):
        n = flux[i] - flux[j]
        for fermion in (0, 1):
            t3 = F(abs(n) + fermion, 2)                                                    # any weight: the class modulo one is n/2 for bosons, (n+1)/2 for spinors
            phase = t3 + hyper[i] - hyper[j] + (b_minus_l[i] - b_minus_l[j]) / 2 + F(fermion, 2)
            assert (phase - F(triality[i] - triality[j], 3)) % 1 == 0
print("charge lattice: Z equals the colour centre element on all 49 roots, for bosons and spinors")


def profile(rate, centre):
    g = np.exp(-rate * (y - centre) ** 2 / 2)
    return g / np.sqrt(w @ g ** 2)


def line(source, mass):
    """Dirichlet solution of -phi'' + mass^2 phi = source."""
    s, t = np.sinh(mass * (y - LEFT)), np.sinh(mass * (RIGHT - y))
    h = y[1] - y[0]
    cum = lambda f: np.concatenate(([0.0], np.cumsum((f[1:] + f[:-1]) / 2) * h))
    low, high = cum(s * source), cum(t * source)
    return (t * low + s * (high[-1] - high)) / (mass * np.sinh(mass * LENGTH))


def levels(centre, signs, count=6):
    """Tower of the neutral singlet: A = d/dy + B (y - centre), right-handed functions. signs 'equal' keeps the zero mode, 'left' or 'right' flips the sign at that wall and removes it."""
    h = y[4] - y[0]
    yy = y[::4]
    n = len(yy)
    mid = (yy[1:] + yy[:-1]) / 2
    A = np.zeros((n - 1, n))
    for k in range(n - 1):
        A[k, k], A[k, k + 1] = -1 / h + B * (mid[k] - centre) / 2, 1 / h + B * (mid[k] - centre) / 2
    mass = np.full(n, h)
    mass[[0, -1]] /= 2
    M = (A / np.sqrt(mass)).T @ (A / np.sqrt(mass)) * h
    keep = {"equal": slice(None), "left": slice(1, None), "right": slice(None, -1)}[signs]   # Dirichlet for the right-handed function at the flipped wall
    e, u = np.linalg.eigh(M[keep, keep])
    v = np.zeros((n, u.shape[1]))
    v[keep] = u
    return e[:count], v / np.sqrt(mass)[:, None], mass


for h_colour, h_lepton in ((0.2, -0.3), (0.25, -0.45)):
    gap = abs(h_colour - h_lepton)
    left = profile(2 * B, (H5 - h_colour) / (2 * B)) * profile(2 * B, (H5 - h_lepton) / (2 * B))
    phi = line(left, gap)
    print("(h_c, h_l) = (%.2f, %.2f)" % (h_colour, h_lepton))
    for name, link in zip(("nu", "e "), LINKS):
        chi = LENGTH / 2 * profile(B, (link - h_colour) / B) * phi                          # density of the open line on the interval
        lepton = profile(B, (link - h_lepton) / B)
        c0, total = w @ (chi * lepton), w @ chi ** 2
        print("  %s: C = %.6f, total strength S = %.6f, share of the zero mode %.4f" % (name, c0, total, c0 ** 2 / total))
        for signs in ("equal", "left", "right"):
            e, v, m = levels((link - h_lepton) / B, signs)
            overlap = (v * m[:, None]).T @ chi[::4]
            print("      %-5s end signs: masses %s, shares %s" % (signs, np.round(np.sqrt(np.abs(e[:3])), 4), np.round(overlap[:3] ** 2 / total, 4)))
            assert abs(overlap @ overlap / total - 1) < 1e-5
            assert signs != "equal" or (abs(e[0]) < 1e-9 and abs(overlap[0] ** 2 / c0 ** 2 - 1) < 1e-4)
        reference = {(0.2, "nu"): 1.822251, (0.2, "e "): 1.579643, (0.25, "nu"): 0.963044, (0.25, "e "): 0.843497}[(h_colour, name)]
        assert abs(c0 - reference) < 2e-5                                                  # table of result 111
    # open line of the weak doublet: the density sits at the left lepton, the exchange ends on the right-handed pair
    doublet, quark, found = profile(2 * B, (H5 - h_lepton) / (2 * B)), profile(2 * B, (H5 - h_colour) / (2 * B)), {}
    for name, link in zip(("nu", "e "), LINKS):
        right = profile(B, (link - h_colour) / B) * profile(B, (link - h_lepton) / B)
        chi = LENGTH / 2 * quark * line(right, gap)
        c0, total = w @ (chi * doublet), w @ chi ** 2
        found[name] = c0
        print("  doublet line, %s: C = %.6f, total strength S = %.6f, share of the zero mode %.4f" % (name, c0, total, c0 ** 2 / total))
        reference = {(0.2, "nu"): 1.822251, (0.2, "e "): 1.579643, (0.25, "nu"): 0.963044, (0.25, "e "): 0.843497}[(h_colour, name)]
        assert abs(c0 - reference) < 2e-5
    print("  doublet line: strength of pi- -> e_R over pi0 -> nu_R = %.4f" % (2 * found["e "] ** 2 / found["nu"] ** 2))

# 2. one-lepton strengths of the pions: O = 2 C [(ubar_L u_R) nu_L + (dbar_L u_R) e_L]
F_pi, m_pi, m_e, G, V = 92.2e-3, 0.13957, 0.000511, 1.1664e-5, 0.9737
B0 = m_pi ** 2 / 6.9e-3
charged, neutral = 2 * (np.sqrt(2) * F_pi * B0 / 2) ** 2, 2 * (F_pi * B0 / 2) ** 2
print("ratio of the strengths of pi- -> e- and pi0 -> nu: %.6f" % (charged / neutral))
assert abs(charged / neutral - 2) < 1e-12
eps = 0.0106
print("with pi0-eta mixing %.4f: %.3f" % (eps, 2 / (1 + eps / np.sqrt(3)) ** 2))
excess = 2e-3
cmax = np.sqrt(2 * excess) * G * V * m_e / B0
print("pi -> e nu_R below %.1e of pi -> e nu: C <= %.2e GeV^-2 at 2 GeV" % (excess, cmax))
cemax = excess * G * V * m_e / (np.sqrt(2) * B0)                                            # interference of the electron channel with V-A
print("electron channel, interference: C_e <= %.2e GeV^-2, 1/r above %.0f and %.0f TeV for g_3^2 = 0.8"
      % (cemax, np.sqrt(1.579643 * .8 / cemax) / 1e3, np.sqrt(0.843497 * .8 / cemax) / 1e3))
assert abs(cemax / 2.9e-12 - 1) < 0.02
print("all assertions hold")
