"""Independent second route to dim_Q Hdg^{2,2}_prim(X_m^4), including m = 44.

Existing route (sheet-stable.py): walk the 80,874,529 ordered tuples of
X_44^4 and track their Galois orbits character by character (numpy, chunked).

This route never builds an ordered tuple.  It enumerates multisets (sorted
6-tuples with entries in [1,m-1] and sum = 3m), weights each by its S_6 orbit
size 720/prod(n_i!), and applies the floor criterion.  Since

    sum over multisets of orbit size = number of ordered tuples with sum = 3m
                                     = dim_C H^{2,2}_prim(X_m^4),

the same loop also reproduces dim_C, a check that the enumeration is complete;
the number of multisets itself equals the number of S_6 types.

Only half the units are needed: for a unit u, writing r for the sum of least
positive residues of u*alpha, the same sum for (m-u)*alpha is 6m - r.  Since
weight 3 <=> r = 3m <=> 6m - r = 3m, u and m-u impose the same test.  The
survivors are then re-checked against the full unit group, and the surviving
type set is checked to be closed under u -> u*alpha mod m (stability is a
Galois-invariant property, so non-closure would be a bug).

usage:  python m44-independent.py [--small]   (--small skips m = 44)
"""
from math import gcd, factorial
import sys
import time

EXPECTED_Q = {3: 20, 4: 141, 5: 400, 6: 1751, 7: 1860, 8: 5881, 10: 19881, 12: 52991}
EXPECTED_C = {3: 20, 4: 141, 5: 580, 6: 1751, 7: 4332, 8: 9331, 10: 32661, 12: 88913}
EXPECTED_C44 = 80874529
EXPECTED_Q44 = 1843141
EXPECTED_TYPES44 = 148718


def units(m):
    return [u for u in range(1, m) if gcd(u, m) == 1]


def half_units(m):
    return [u for u in range(1, m // 2 + 1) if gcd(u, m) == 1]


def orbit_size(a):
    """size of the S_6 orbit of the multiset a"""
    counts = {}
    for x in a:
        counts[x] = counts.get(x, 0) + 1
    size = factorial(6)
    for c in counts.values():
        size //= factorial(c)
    return size


def sorted_multisets(m, total, k=6):
    """ascending k-tuples with entries in [1, m-1] and the given sum"""
    def rec(start, k, rem, prefix):
        if k == 1:
            if start <= rem <= m - 1:
                yield prefix + (rem,)
            return
        for v in range(start, m):
            rest = rem - v
            if rest < v * (k - 1):
                break
            if rest > (m - 1) * (k - 1):
                continue
            yield from rec(v, k - 1, rest, prefix + (v,))
    yield from rec(1, k, total, ())


def sheet_ok(a, us, m):
    for u in us:
        s = 0
        for x in a:
            s += (u * x) // m
        if s != 3 * (u - 1):
            return False
    return True


def run(m, verbose=False):
    t0 = time.time()
    half = half_units(m)
    n_all = dim_c = dim_q = n_stable = 0
    stable = set()
    for a in sorted_multisets(m, 3 * m):
        n_all += 1
        w = orbit_size(a)
        dim_c += w
        if sheet_ok(a, half, m):
            n_stable += 1
            dim_q += w
            if m == 44:
                stable.add(a)
        if verbose and n_all % 100000 == 0:
            print(f"    ..{n_all:,} multisets examined, dim_q so far {dim_q:,}", flush=True)
    dt = time.time() - t0
    full = units(m)
    for a in stable:                       # full-group re-check of every survivor
        assert sheet_ok(a, full, m), a
        for u in full:                     # stability is Galois-invariant: closure
            img = tuple(sorted(((u * x - 1) % m) + 1 for x in a))
            assert img in stable, (a, u, img)
    return dict(m=m, dim_c=dim_c, dim_q=dim_q, n_multisets=n_all,
                n_stable=n_stable, secs=dt)


def main(small=False):
    print("sorted multisets, entries in [1,m-1], sum = 3m, weighted by S_6 orbit size\n")
    print(" m   #types      dim_C H22_prim       dim_Q H22_prim   secs")
    for m in sorted(EXPECTED_Q):
        r = run(m)
        ok = (r["dim_q"] == EXPECTED_Q[m]) and (r["dim_c"] == EXPECTED_C[m])
        print(f"{m:>2} {r['n_multisets']:>7,} {r['dim_c']:>19,} {r['dim_q']:>19,}"
              f" {r['secs']:>6.2f}   {'PASS' if ok else 'FAIL'}")
        assert ok, (m, r)
    if small:
        print("\n--small: m = 44 skipped")
        return
    print("\nm = 44  (the point of this file)")
    r44 = run(44, verbose=True)
    print(f"   types (S_6 multisets) : {r44['n_multisets']:,}   "
          f"(ordered tuples would be 43^6 = {43**6:,})")
    print(f"   dim_C  H^(2,2)_prim   : {r44['dim_c']:,}")
    print(f"   stable types          : {r44['n_stable']:,}")
    print(f"   dim_Q  H^(2,2)_prim   : {r44['dim_q']:,}")
    print(f"   seconds               : {r44['secs']:.1f}")
    assert r44["n_multisets"] == EXPECTED_TYPES44, r44["n_multisets"]
    assert r44["dim_c"] == EXPECTED_C44, r44["dim_c"]
    assert r44["dim_q"] == EXPECTED_Q44, r44["dim_q"]
    print("\nPASS  dim_Q Hdg^(2,2)_prim(X_44^4) = 1,843,141 by a second, independent route")
    print("      (148,718 types, 3,164 of them Galois-stable, sum of their S_6 orbit sizes)")


if __name__ == "__main__":
    main(small="--small" in sys.argv)
