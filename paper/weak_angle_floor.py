"""Checks of result 119: lower bounds on gauge coupling ratios from the coordinates of an internal space.

Run python3 paper/weak_angle_floor.py (numpy, about a second).
"""
from fractions import Fraction as F
import numpy as np

rng = np.random.default_rng(119)


def gell_mann(N):
    """generators of su(N) with tr T_A T_B = delta/2"""
    out = []
    for i in range(N):
        for j in range(i):
            S = np.zeros((N, N), complex); S[i, j] = S[j, i] = .5; out.append(S)
            S = np.zeros((N, N), complex); S[i, j], S[j, i] = -.5j, .5j; out.append(S)
    for k in range(1, N):
        d = np.zeros(N); d[:k] = 1; d[k] = -k
        out.append(np.diag(d/np.sqrt(2*k*(k+1))).astype(complex))
    return out


# pointwise identity behind Theorem 119.1: norms of the Killing fields for base scale r and fibre scale L at random points
for N in (2, 3, 4):
    T = gell_mann(N)
    for _ in range(50):
        z = rng.normal(size=N)+1j*rng.normal(size=N); z /= np.linalg.norm(z)
        r2, L2, Y = rng.exponential(), rng.exponential(), rng.uniform(.1, 2)
        m = np.array([(z.conj()@A@z).real for A in T])
        horizontal = np.array([np.linalg.norm(A@z)**2 for A in T])-m**2
        total = (r2*horizontal+L2*m**2).sum()
        assert np.isclose((m**2).sum(), (1-1/N)/2)
        assert np.isclose(horizontal.sum(), (N**2-1)/(2*N)-(1-1/N)/2)
        assert total/(N**2-1)/(L2*Y**2) > 1/(2*N*(N+1)*Y**2)
print("sum over generators of the vertical part: (1-1/N)/2 for N = 2, 3, 4")

# known values: Berger spheres (lemma 47 for N = 3), round S^3
ratio = lambda N, eta2, Y: ((N**2-1)/(2*N)-(1-1/N)/2+eta2*(1-1/N)/2)/(N**2-1)/(eta2*Y**2)
assert np.isclose(ratio(3, .7, 2/3), (3+.7)/(24*.7*4/9)) and np.isclose(ratio(2, 1, .5), 1)
assert np.isclose(ratio(2, 2.3, .5)/(1+ratio(2, 2.3, .5)), (2.3+2)/(4*2.3+2))

# two spheres: fibre metric with mixing, inequality (3)
for _ in range(2000):
    B = rng.normal(size=(2, 2)); G = B@B.T
    i2, i3 = rng.exponential()/6*4+G[0, 0]/12, rng.exponential()/8*4+G[1, 1]/24
    y = np.array([.5, rng.choice([-1/3, 2/3, 1/6])])
    assert np.sqrt(y@G@y) <= 2*np.sqrt(3)*abs(y[0])*np.sqrt(i2)+2*np.sqrt(6)*abs(y[1])*np.sqrt(i3)+1e-12
print("inequality (3) holds for random invariant metrics on S^3 x S^5")

# compensating generator for k independent multiplets of C^N: 2 d tr T^2 against the closed forms, and SU(3) as a group manifold
for N in (2, 3, 4, 5):
    for k in range(1, N):
        T = np.diag([1.]*k+[-k/(N-k)]*(N-k))
        bound = 1/(2*(N*N-1)*np.trace(T@T))
        assert np.isclose(bound, (N-k)/(2*N*(N*N-1)*k)) and (k > 1 or np.isclose(bound, 1/(2*N*(N+1))))
assert np.isclose(1/(2*8*np.trace(np.diag([1., 1, -2])**2)), 1/96)
print("compensating generators: floors (N-k)/(2N(N^2-1)k) for k coupled multiplets, 1/96 for colour on the group manifold SU(3)")

# Proposition 119.3
for N in (2, 3, 5):
    for p in range(12):
        for q in range(12):
            C = F(1, 2)*(p*p+q*q-F((p-q)**2, N)+(N-1)*(p+q))
            if N == 2:
                assert C == F(p+q, 2)*(F(p+q, 2)+1)
            if p != q:
                assert C/((N*N-1)*(p-q)**2) > F(1, 2*N*(N+1))
print("every multiplet of functions satisfies the bound")

# one-loop running of the measured couplings
MZ, aem, s2, a3 = 91.1876, 1/127.95, 0.23122, 0.1180
start, slope = np.array([(1-s2)/aem, s2/aem, 1/a3]), np.array([-41/6, 19/6, 7.])
scale = lambda t: MZ*np.exp(2*np.pi*t)
def crossing(u, v, k):            # t with (u.x)/(v.x) = k for the inverse couplings x = (1/aY, 1/a2, 1/a3)
    w = np.array(u, float)-k*np.array(v, float)
    return -(w@start)/(w@slope)
print("sin^2 = 1/4 at %.2f TeV" % (scale(crossing([0, 1, 0], [1, 0, 0], 1/3))/1e3))
for Y in (2/3, 1/3):
    print("colour triplet with hypercharge %.2f: bound %.4f crossed at %.2g GeV" % (Y, 1/(24*Y*Y), scale(crossing([0, 0, 1], [1, 0, 0], 1/(24*Y*Y)))))
print("colour triplet with electric charge 2/3: bound %.4f crossed at %.2f TeV" % (3/32, scale(crossing([0, 0, 1], [1, 1, 0], 3/32))/1e3))
planck = start+slope*np.log(1.2209e19/MZ)/2/np.pi
print("sin^2 at the Planck mass %.3f; at M_Z g_Y^2/g_3^2 = %.4f" % (planck[1]/(planck[0]+planck[1]), start[2]/start[0]))
assert planck[1]/(planck[0]+planck[1]) < .5 and start[2]/start[0] > 3/50
print("all assertions hold")
