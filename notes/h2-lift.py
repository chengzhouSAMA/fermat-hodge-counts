# -*- coding: utf-8 -*-
"""Does level lifting close the types that resist one-step surface splitting?

For each stable fourfold type at level m that does NOT split as beta * gamma with
beta, gamma surface Hodge characters at level m (Shioda Cor. 2.3, r = s = 2), lift
it to level 2m (a_i -> 2a_i mod 2m) and test two routes at level 2m:

  (A) split 3+3 into two surface Hodge characters at level 2m;
  (B) split 2+4 into a B^0 character (x, 2m - x) and a surface Hodge character.

Surface characters are tested on demand (is_hodge), never enumerated, so level 66
and 88 are reachable.
"""
import os, runpy, sys
D = os.path.dirname(os.path.abspath(__file__))
mod = runpy.run_path(os.path.join(D, "h2-split.py"))
scan, is_hodge, units, orbit_size = mod["scan"], mod["is_hodge"], mod["units"], mod["orbit_size"]


def _halves(a, k):
    vals = sorted(set(a)); out = []
    def rec(i, need, cur):
        if need == 0:
            out.append(tuple(sorted(cur))); return
        if i == len(vals):
            return
        v = vals[i]; avail = a.count(v)
        for c in range(0, min(avail, need) + 1):
            rec(i + 1, need - c, cur + [v] * c)
    rec(0, k, [])
    return out


def _rest(a, part):
    left = list(a)
    for v in part:
        left.remove(v)
    return tuple(sorted(left))


def _surf(x, m, us, cache):
    x = tuple(sorted(x))
    if x not in cache:
        cache[x] = is_hodge(x, m, 2, us)
    return cache[x]


def splits_3plus3(a, m):
    us, cache = units(m), {}
    seen = set()
    for left in _halves(a, 3):
        if left in seen:
            continue
        seen.add(left)
        right = _rest(a, left)
        for b3 in range(1, m):
            if _surf(left + (b3,), m, us, cache) and _surf(right + (m - b3,), m, us, cache):
                return True
    return False


def splits_2plus4(a, m):
    us, cache = units(m), {}
    seen = set()
    for left in _halves(a, 2):
        if left in seen:
            continue
        seen.add(left)
        if sum(left) != m:
            continue
        right = _rest(a, left)
        if _surf(right, m, us, cache):
            return True
    return False


def run(m):
    r = scan(m, 4, store=True)
    bad = [a for a in r["stable"] if not splits_3plus3(a, m)]
    M = 2 * m
    usM = units(M)
    out = []
    for a in bad:
        b = tuple(sorted((2 * x) % M for x in a))
        stable = is_hodge(b, M, 3, usM)
        routeA = stable and splits_3plus3(b, M)
        routeB = stable and splits_2plus4(b, M)
        out.append((a, b, stable, routeA, routeB))
    closed = sum(1 for _, _, _, A, B in out if A or B)
    print("m=%d  resisting %d  lifted-stable %d  closed at 2m=%d (A:%d, B:%d)" % (
        m, len(bad), sum(1 for o in out if o[2]), closed,
        sum(1 for o in out if o[3]), sum(1 for o in out if o[4])))
    for a, b, st, A, B in out[:12]:
        print("   %-28s -> %-28s stable=%d A=%d B=%d" % (a, b, st, A, B))
    return len(bad), closed, out


def main():
    total_bad = total_closed = 0
    detail = {}
    for m in (33, 44):
        bad, closed, out = run(m)
        total_bad += bad
        total_closed += closed
        detail[m] = out
    stable_all = all(o[2] for m in detail for o in detail[m])
    print("closed by lifting: %d/%d" % (total_closed, total_bad))
    print("LIFT_OK" if stable_all else "LIFT_FAIL: a lifted type is not stable at 2m")
    return 0 if stable_all else 1


if __name__ == "__main__":
    sys.exit(main())