"""Compare our X_m^4 Hodge-census with Jumagulov's published Table 11 (arXiv:2608.18134v1).

Their column `orb` = number of Galois orbits of stable multiset types.  We recompute
those orbits from scratch (no use of hodge-number.py) and compare level by level.
"""
import io, os, sys, time
from math import gcd

TSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "jumagulov-table11.tsv")


def load_paper():
    paper = {}
    with io.open(TSV, encoding="utf-8") as f:
        next(f)
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) >= 2 and p[0].isdigit():
                paper[int(p[0])] = int(p[1])
    return paper


def units(m):
    return [u for u in range(1, m) if gcd(u, m) == 1]


def stable(a, us, m, k=3):
    return all(sum((u * x) // m for x in a) == k * (u - 1) for u in us)


def stable_types(m, k=3):
    """All sorted 6-tuples a in [1,m-1]^6 with sum 3m that satisfy the weight test."""
    us = units(m)
    target = k * m
    out = []

    def rec(prefix, lo, left, need):
        if len(prefix) == 5:
            last = left
            if 1 <= last <= m - 1 and last >= lo:
                a = tuple(prefix + [last])
                if stable(a, us, m, k):
                    out.append(a)
            return
        for x in range(lo, min(m - 1, left - (need - 1) * 1) + 1):
            rest = left - x
            if rest > (need - 1) * (m - 1):
                continue
            if rest < (need - 1):
                break
            rec(prefix + [x], x, rest, need - 1)

    rec([], 1, target, 6)
    return out, us


def count_orbits(types, us, m):
    S = set(types)
    seen, cnt = set(), 0
    for a in S:
        if a in seen:
            continue
        cnt += 1
        seen.add(a)
        stack = [a]
        while stack:
            x = stack.pop()
            for u in us:
                y = tuple(sorted((u * t) % m for t in x))
                if y in S and y not in seen:
                    seen.add(y)
                    stack.append(y)
    return cnt


def main(argv):
    paper = load_paper()
    levels = [int(x) for x in argv[1:]] or [21, 25, 27, 33, 39, 45, 63]
    bad = []
    for m in levels:
        t0 = time.time()
        types, us = stable_types(m)
        norb = count_orbits(types, us, m)
        ok = paper.get(m) == norb
        print("m=%3d | types=%5d | ours orb=%5d | paper orb=%5d | %s | %.1fs"
              % (m, len(types), norb, paper.get(m, -1), "OK" if ok else "MISMATCH", time.time() - t0))
        if not ok:
            bad.append(m)
    print("LITERATURE_CENSUS", "OK" if not bad else ("FAIL " + str(bad)))
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))