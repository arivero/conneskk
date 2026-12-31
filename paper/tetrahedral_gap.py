"""Integer certificate for the static Kuhn interpolation in Result 129.

Run python3 -I paper/tetrahedral_gap.py. No sampled rotor configurations.
The positive weights need not be optimal. Only the final row test matters.
"""
from functools import lru_cache
from itertools import product
from math import isqrt

UNIT = 10**8
HOPS = [h for h in product((-1, 0, 1), repeat=3) if h.count(0) == 1]


def upper_root(n):
    return 0 if not n else 1 + isqrt(n - 1)


@lru_cache(None)
def chain(site, period):
    """Integer superlevel lengths. Site coordinates are in quarter steps."""
    corners, steps = zip(*(divmod(k, period) for k in site))
    vertex = list(corners)
    masses = {}
    height = period
    for axis in sorted(range(3), key=steps.__getitem__, reverse=True):
        if steps[axis] < height:
            masses[tuple(vertex)] = height - steps[axis]
        height = steps[axis]
        vertex[axis] += 1
    if height:
        masses[tuple(vertex)] = height
    levels = sorted(set(masses.values()))
    return {frozenset(v for v, m in masses.items() if m >= t): t - last
            for last, t in zip([0] + levels, levels)}


def partitions(order):
    """Equality indicators of consecutive blocks of a nested list."""
    for cuts in range(1 << (len(order) - 1)):
        groups = [0]
        for k in range(len(order) - 1):
            groups.append(groups[-1] + ((cuts >> k) & 1))
        yield {(min(i, j), max(i, j)): groups[p] == groups[q]
               for p, i in enumerate(order) for q, j in enumerate(order) if p < q}


def chord(first, second):
    faces = list(first) + [f for f in second if f not in first]
    a = tuple(first.get(f, 0) for f in faces)
    b = tuple(second.get(f, 0) for f in faces)
    # Incomparable faces carry a worst-case dot product of -1. Cross-chain
    # nested pairs not belonging to a common chain can be bounded by zero.
    penalty = sum(a[i]*b[j] for i, f in enumerate(faces)
                  for j, g in enumerate(faces) if not (f <= g or g <= f))
    return chord_bound(a, b, penalty, tuple(faces.index(f) for f in second))


@lru_cache(None)
def chord_bound(a, b, penalty, second_order):
    first_order = tuple(i for i, mass in enumerate(a) if mass)
    aa = sum(x*x for x in a)
    bb = sum(x*x for x in b)
    ab = sum(x*y for x, y in zip(a, b)) - penalty
    cases = set()
    for left in partitions(first_order):
        for right in partitions(second_order):
            if any(left[k] != right[k] for k in left.keys() & right.keys()):
                continue
            x, y, z = aa, bb, ab
            for (i, j), same in (left | right).items():
                if same:
                    x += 2*a[i]*a[j]
                    y += 2*b[i]*b[j]
                    z += a[i]*b[j] + a[j]*b[i]
            cases.add((x, y, z))
    if any(z <= 0 for x, y, z in cases):
        return 2*UNIT
    # Each choice must work for all partitions before taking the best.
    best = 0
    for factor in range(70, 131, 2):
        s = factor * isqrt(UNIT**2 * bb)
        t = 100 * isqrt(UNIT**2 * aa)
        bound = min(2*s*t*z*UNIT // (s*s*x + t*t*y) for x, y, z in cases)
        best = max(best, bound)
    return upper_root(2*(UNIT - best)*UNIT)


def edges(spacing):
    period = 4 * spacing
    sites = [tuple((4*x+e) % period for x, e in zip(cell, offset))
             for cell in product(range(spacing), repeat=3)
             for offset in product((-1, 1), repeat=3)
             if offset[0]*offset[1]*offset[2] == 1]
    index = {x: i for i, x in enumerate(sites)}
    assert len(index) == 4 * spacing**3
    rows = [[] for _ in sites]
    for i, x in enumerate(sites):
        for h in HOPS:
            y = tuple(k+2*d for k, d in zip(x, h))
            j = index[tuple(k % period for k in y)]
            if i < j:
                # Use the common lift for faces, the periodic cell for weights.
                c = chord(chain(x, period), chain(y, period))
                rows[i].append((j, c, *h))
                rows[j].append((i, c, *(-d for d in h)))
    assert all(len(row) == 12 for row in rows)
    return rows


def row_upper(row, weights):
    total = x = y = z = 0
    for j, c, dx, dy, dz in row:
        term = c * weights[j]
        total += term
        x += dx * term
        y += dy * term
        z += dz * term
    return upper_root((total**2+23)//24) + upper_root((x*x+y*y+z*z+71)//72)


def certify(spacing):
    rows = edges(spacing)
    # Construct a positive test vector by damped power iteration.
    weights = [UNIT**2] * len(rows)
    for _ in range(399):
        nxt = [row_upper(row, weights) + 2*UNIT*v for row, v in zip(rows, weights)]
        top = max(nxt)
        weights = [1 + (v * UNIT**2)//top for v in nxt]
    assert min(weights) > 0
    limit = max((row_upper(row, weights) + 2*v - 1)//(2*v)
                for row, v in zip(rows, weights))
    print(f"{spacing=}, {len(rows)} rows, upper bound {limit}/{UNIT}")
    assert limit * 1000 < 993 * UNIT
    return limit


if __name__ == "__main__":
    bound9 = certify(9)
    bound8 = certify(8)
    assert bound9 < 900 * UNIT // 1000 and bound8 < 981 * UNIT // 1000
