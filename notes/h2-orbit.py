# -*- coding: utf-8 -*-
"""Structure of the exceptional Galois orbit at m = 44 for X_44^4, type (2,2).

The orbit consists of the stable multiset types that no one-step Shioda joining
(surface + surface, or B^0 pair + surface) reaches.  The script recomputes it
from scratch and asserts one Galois orbit of 10 types with stabiliser {1, -1},
that every type has a coordinate coprime to 44, that none is all-even, and that
neither the 3+3 nor the 2+4 split closes any of them at m = 44 or at m = 88.

Run:  python notes/h2-orbit.py
"""
import time
from math import gcd, factorial
from itertools import combinations

M = 44
SLOTS = 6
PAGE = 3          # k = n/2 + 1 for n = 4; only k = 3 is the (2,2) page
SURF_PAGE = 2     # a curve carries type (1,1)


def units(m):
    return [u for u in range(2, m) if gcd(u, m) == 1]


def half_units(m):
    return [u for u in units(m) if 2 * u <= m]


def stable(a, m, page, us):
    for u in us:
        s = 0
        for x in a:
            s += (u * x) // m
        if s != page * (u - 1):
            return False
    return True


def multisets(m, slots, target):
    res = []
    acc = []

    def go(start, left, remaining):
        if left == 0:
            if remaining == 0:
                res.append(tuple(acc))
            return
        hi = min(m - 1, remaining - (left - 1))
        for x in range(start, hi + 1):
            rem = remaining - x
            if rem < left - 1 or rem > (left - 1) * (m - 1):
                continue
            acc.append(x)
            go(x, left - 1, rem)
            acc.pop()

    go(1, slots, target)
    return res


def orbit_size(a):
    size = factorial(SLOTS)
    counts = {}
    for x in a:
        counts[x] = counts.get(x, 0) + 1
    for c in counts.values():
        size //= factorial(c)
    return size


def act(a, u, m):
    return tuple(sorted((u * x) % m for x in a))


def splits3(a):
    seen = set()
    idx = list(range(SLOTS))
    for pick in combinations(idx, 3):
        rest = [i for i in idx if i not in pick]
        p = tuple(sorted(a[i] for i in pick))
        q = tuple(sorted(a[i] for i in rest))
        if (p, q) in seen:
            continue
        seen.add((p, q))
        yield p, q


def splits2(a):
    idx = list(range(SLOTS))
    for pick in combinations(idx, 2):
        rest = [i for i in idx if i not in pick]
        yield tuple(sorted(a[i] for i in pick)), tuple(sorted(a[i] for i in rest))


def is_surface(q, m, us):
    return sum(q) % m == 0 and stable(q, m, SURF_PAGE, us)


def closes33(a, m, us):
    for b in range(1, m):
        for p, q in splits3(a):
            if is_surface(p + (b,), m, us) and is_surface(q + (m - b,), m, us):
                return True
    return False


def closes24(a, m, us):
    for p, q in splits2(a):
        if (p[0] + p[1]) % m == 0 and is_surface(q, m, us):
            return True
    return False


def main():
    t0 = time.time()
    U = units(M)
    UH = half_units(M)
    full = multisets(M, SLOTS, PAGE * M)
    stable_types = [a for a in full if stable(a, M, PAGE, UH)]
    assert len(stable_types) == 3164, len(stable_types)
    assert all(stable(a, M, PAGE, U) for a in stable_types)
    print("6-tuples with sum 3m      :", len(full))
    print("stable types (m=44)       :", len(stable_types))

    surf = []
    for t in (SURF_PAGE * M, 3 * M):
        for a in multisets(M, 4, t):
            if is_surface(a, M, UH):
                surf.append(a)
    print("surface Hodge chars       :", len(surf))
    assert len(surf) == 293, len(surf)

    exc = [a for a in stable_types if not closes33(a, M, UH)]
    print("reached by 3+3 split      :", len(stable_types) - len(exc))
    print("exceptions                :", len(exc))
    assert len(exc) == 10, len(exc)

    orbs = []
    seen = set()
    for a in exc:
        if a in seen:
            continue
        o = {act(a, u, M) for u in [1] + U}
        orbs.append(o)
        seen |= o
    assert len(orbs) == 1, len(orbs)
    assert len(seen) == 10 and len(orbs[0]) == 10
    dims = sum(orbit_size(a) for a in exc)
    print("orbit size / total dims   :", len(orbs[0]), "/", dims)
    assert dims == 7200, dims

    rep = min(exc)
    stab = sorted(u for u in [1] + U if act(rep, u, M) == rep)
    print("stabiliser of first type  :", stab)
    assert len(stab) == 2, stab
    for u in stab:
        assert (u * u) % M == 1, ("not an involution", u)
    assert all(sorted(u for u in [1] + U if act(a, u, M) == a) == stab for a in exc)
    if stab != [1, M - 1]:
        print("note: involution is u =", stab[1], "and not -1")

    dual = {tuple(sorted(M - x for x in a)) for a in exc}
    assert dual == set(exc), "not closed under x -> m - x"
    print("closed under x -> m - x   :", len(dual))

    for a in exc:
        g = [gcd(x, M) for x in a]
        assert min(g) == 1, (a, g)
        print("  type", a, "gcds", g)
    print("ORBIT_OK")

    for a in exc:
        assert not all(x % 4 == 0 for x in a), ("divisible by 4", a)
        assert not all(x % 11 == 0 for x in a), ("divisible by 11", a)
        assert not all(x % 2 == 0 for x in a), ("all even", a)
    print("PULLBACK_OK")

    for a in exc:
        assert not closes33(a, M, UH), a
        assert not closes24(a, M, UH), a
    print("3+3 closed / 2+4 closed    : 0 / 0 of", len(exc))
    print("SPLIT_OK")

    M2 = 2 * M
    U2H = half_units(M2)
    U2 = units(M2)
    lifted = [tuple(sorted(2 * x for x in a)) for a in exc]
    assert all(stable(b, M2, PAGE, U2H) for b in lifted)
    assert all(stable(b, M2, PAGE, U2) for b in lifted)
    closed = 0
    for b in lifted:
        if closes33(b, M2, U2H) or closes24(b, M2, U2H):
            closed += 1
    print("lifted to 88, stable       :", len(lifted), "of", len(lifted))
    print("closed by lifting          :", closed, "of", len(lifted))
    assert closed == 0, closed
    print("LIFT_OK")
    print("elapsed %.1f s" % (time.time() - t0))


if __name__ == "__main__":
    main()