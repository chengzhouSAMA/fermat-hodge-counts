# -*- coding: utf-8 -*-
"""Census of one-step 3+3 joining exceptions for X_m^4."""
import sys, math, itertools, time

def units(m):
    return [u for u in range(1, m) if math.gcd(u, m) == 1]

def half_units(m):
    return [u for u in units(m) if 2 * u <= m]

def page_ok(a, m, page, us):
    for u in us:
        s = 0
        for x in a:
            s += (u * x) // m
        if s != page * (u - 1):
            return False
    return True

def multisets(total, slots, hi):
    out = []
    def rec(v, left, acc, accsum):
        if left == 0:
            if accsum == total:
                out.append(tuple(acc))
            return
        if v > hi:
            return
        if accsum + v * left > total:
            return
        if accsum + hi * left < total:
            return
        for x in range(v, hi + 1):
            s2 = accsum + x * left
            if s2 > total:
                break
            acc.append(x)
            rec(x, left - 1, acc, accsum + x)
            acc.pop()
    rec(1, slots, [], 0)
    return out

def surfaces(m, us):
    out = set()
    for s in (1, 2, 3):
        for q in multisets(s * m, 4, m - 1):
            if page_ok(q, m, 2, us):
                out.add(q)
    return out

PAIRS = [(0,) + c for c in itertools.combinations(range(1, 6), 2)]

def orbit_size(a):
    from math import factorial
    d = 1
    for v in set(a):
        d *= factorial(a.count(v))
    return 720 // d

def analyze(a, m, surf, us):
    best = 99
    for S in PAIRS:
        t = tuple(a[i] for i in sorted(S))
        r = tuple(a[i] for i in range(6) if i not in S)
        b = (-sum(t)) % m
        if b == 0:
            continue
        q1 = tuple(sorted(t + (b,)))
        q2 = tuple(sorted(r + (m - b,)))
        if q1 in surf and q2 in surf:
            return True, 0
        nf = 0
        for q in (q1, q2):
            for u in us:
                s = 0
                for x in q:
                    s += (u * x) // m
                if s != 2 * (u - 1):
                    nf += 1
        if nf < best:
            best = nf
    return False, best

def census(m):
    us = half_units(m)
    surf = surfaces(m, us)
    stables = [a for a in multisets(3 * m, 6, m - 1) if page_ok(a, m, 3, us)]
    reach = 0
    exc = []
    for a in stables:
        closed, mf = analyze(a, m, surf, us)
        if closed:
            reach += 1
        else:
            exc.append((a, mf))
    dims = sum(orbit_size(a) for a, _ in exc)
    minf = min([mf for _, mf in exc]) if exc else 0
    return dict(m=m, surf=len(surf), stable=len(stables), reach=reach,
                exc=len(exc), dims=dims, minfail=minf)

def main():
    maxm = 44
    if len(sys.argv) > 1:
        maxm = int(sys.argv[1])
    t0 = time.time()
    known = {}
    rows = []
    for m in range(3, maxm + 1):
        t1 = time.time()
        r = census(m)
        secs = round(time.time() - t1, 2)
        rows.append(r)
        known[m] = r
        print("m=%2d surf=%5d stable=%6d reach=%6d exc=%3d dims=%8d minfail=%d %.2fs"
              % (r["m"], r["surf"], r["stable"], r["reach"], r["exc"], r["dims"], r["minfail"], secs))
    sz = known.get(33)
    if sz:
        assert (sz["surf"], sz["stable"], sz["reach"], sz["exc"], sz["dims"]) == (146, 990, 986, 4, 2880), sz
    sf = known.get(44)
    if sf:
        assert (sf["surf"], sf["stable"], sf["reach"], sf["exc"], sf["dims"]) == (293, 3164, 3154, 10, 7200), sf
    print("exceptions at m =", [r["m"] for r in rows if r["exc"] > 0])
    print("total %.1fs" % (time.time() - t0))
    print("CENSUS_OK")

if __name__ == "__main__":
    main()