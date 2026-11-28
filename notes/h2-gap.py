# -*- coding: utf-8 -*-
"""The exceptional orbits: where one-step joining into two surfaces stops working.

Shioda's Theorem 2.2 (n = 4, r = s = 2) reduces a fourfold Hodge character to a
pair of surface Hodge characters whose dropped coordinates cancel.  h2-split.py
measures how often that happens; this file isolates the failures, groups them
into Galois orbits, and compares the m = 33 failure with Jumagulov's Table 11.

Table 11 columns: m, orb, D, QD, S, star, Ap, rem, with
    orb = Galois orbits of stable types,
    D   = orbits closed by direct splitting (the joining-line method),
    QD, S, star, Ap, rem = other mechanisms / leftovers.
"""
import io, os, runpy, sys
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
mod = runpy.run_path(os.path.join(HERE, "h2-split.py"))
scan, units, orbit_size = mod["scan"], mod["units"], mod["orbit_size"]
split_ok, surface_set = mod["split_ok"], mod["surface_set"]


def galois_orbits(types, m):
    us = [u for u in units(m) if u != 1]
    seen, out = set(), []
    for a in types:
        if a in seen:
            continue
        orb = {tuple(sorted((u * x) % m for x in a)) for u in us} | {tuple(a)}
        seen |= orb
        out.append(sorted(orb))
    return out


def coverage(m):
    S = surface_set(m)
    r = scan(m, 4, store=True)
    ok = [a for a in r["stable"] if split_ok(a, S, m)]
    bad = [a for a in r["stable"] if a not in set(ok)]
    return r, ok, bad


def table():
    hdr = "m   gcd(m,6)  stable types   split types   split dims      gap dims   share"
    print(hdr)
    for m in [5, 6, 7, 8, 9, 10, 12, 14, 16, 18, 21, 22, 24, 33, 44]:
        r, ok, bad = coverage(m)
        gd = r["dim_q"] - sum(orbit_size(a) for a in ok)
        print("%-3d %-9d %-14d %-13d %-14d %-10d %8.4f%%" % (
            m, gcd(m, 6), len(r["stable"]), len(ok),
            sum(orbit_size(a) for a in ok), gd, 100.0 * gd / r["dim_q"]))


def exceptional(m, expect_orbit=None):
    r, ok, bad = coverage(m)
    orbs = galois_orbits(bad, m)
    print("m=%d: %d stable types, %d split, %d resist, in %d Galois orbit(s)" % (
        m, len(r["stable"]), len(ok), len(bad), len(orbs)))
    for o in orbs:
        print("    %d types, %d dims, level %s, first %s" % (
            len(o), sum(orbit_size(a) for a in o), len(set(o[0])), o[0]))
    if expect_orbit is not None and len(orbs) != expect_orbit:
        print("FAIL expected %d orbit(s) at m=%d, got %d" % (expect_orbit, m, len(orbs)))
        return 1, None
    return 0, (r, ok, bad, orbs)


def table11_consistency(r, ok, bad, orbs, m=33):
    rows = io.open(os.path.join(HERE, "jumagulov-table11.tsv"), encoding="utf-8").read().splitlines()[1:]
    row = [x for x in rows if x.split()[0] == str(m)][0].split()
    orb, D, QD, S, star, Ap, rem = (int(x) for x in row[1:])
    all_orbs = len(galois_orbits(r["stable"], m))
    split_orbs = all_orbs - len(orbs)
    print("Table 11 m=33: orb=%d D=%d QD=%d S=%d star=%d Ap=%d rem=%d" % (orb, D, QD, S, star, Ap, rem))
    print("ours      m=33: orbits=%d split orbits=%d resisting=%d" % (all_orbs, split_orbs, len(orbs)))
    ok_row = (orb == all_orbs) and (D + QD + S + star + Ap + rem == orb) and (split_orbs in (D, D + 1))
    print("T11_OK" if ok_row else "T11_FAIL")
    return 0 if ok_row else 1


def main():
    table()
    print()
    rc1, d33 = exceptional(33, expect_orbit=1)
    rc2, d44 = exceptional(44, expect_orbit=1)
    print()
    rc3 = table11_consistency(*d33) if d33 else 1
    print()
    print("GAP_OK" if (rc1 == rc2 == rc3 == 0) else "GAP_FAIL")
    return 0 if (rc1 == rc2 == rc3 == 0) else 1


if __name__ == "__main__":
    sys.exit(main())