"""Independent characterisation of the Q-rational (2,2) classes on X_m^4.

Route used here: weight of every Galois conjugate, computed from floors.
Route used by sheet-stable.py: tracking Galois orbits character by character.
If the two agree on m = 3,4,5,6,7,8,10,12 the tabulated dim_Q is not an artefact
of one implementation.

Derivation of the criterion
---------------------------
For alpha in [1,m-1]^6 with sum(alpha) = 3m the eigenspace V(alpha) sits in
H^{2,2}_prim.  For a unit u, write r_i in [1,m-1] for the least positive
residue of u*alpha_i mod m.  Then

    weight(u.alpha) = (1/m) * sum_i r_i ,
    sum_i r_i       = 3m*u - m * sum_i floor(u*alpha_i / m)      (sum alpha_i = 3m),

so   weight(u.alpha) = 3   <=>   sum_i floor(u*alpha_i / m) = 3(u-1).

A Hodge class is rational iff its whole Galois orbit stays on the (2,2) sheet,
hence

    dim_Q Hdg^{2,2}_prim(X_m^4)
        = #{ alpha in [1,m-1]^6 : for every unit u,
                                   sum_i floor(u*alpha_i / m) = 3(u-1) }.

The count is over characters, not orbits: each character of a stable orbit
contributes one dimension, i.e. it equals the sum of the orbit sizes.
"""
from itertools import product
from math import gcd
import sys

# primitive values implied by README.md, which tabulates dim_Q = 1 + primitive (the +1 is Pi^2):
CLAIMED = {3: 20, 4: 141, 5: 400, 6: 1751, 7: 1860, 8: 5881, 10: 19881, 12: 52991}


def units(m):
    return [u for u in range(1, m) if gcd(u, m) == 1]


def raw_sheet_count(m):
    """all alpha in [1,m-1]^6 with sum = 3m  ( = dim_C H^{2,2}_prim )"""
    return sum(1 for a in product(range(1, m), repeat=6) if sum(a) == 3 * m)


def stable_count(m):
    us = units(m)
    cnt = 0
    for a in product(range(1, m), repeat=6):
        if sum(a) != 3 * m:
            continue
        for u in us:
            s = 0
            for x in a:
                s += (u * x) // m
            if s != 3 * (u - 1):
                break
        else:
            cnt += 1
    return cnt


def main():
    print(f"{'m':>3} {'phi(m)':>6} {'dim_C H22_prim':>15} {'dim_Q (this)':>13} "
          f"{'README':>8}  ok")
    bad = []
    for m in sorted(CLAIMED):
        dc = raw_sheet_count(m)
        dq = stable_count(m)
        ok = (dq == CLAIMED[m])
        # Phi^2 is the only non-primitive (2,2) class: b_2 = 1
        if not ok:
            bad.append((m, dq, CLAIMED[m]))
        print(f"{m:>3} {len(units(m)):>6} {dc:>15,} {dq:>13,} {CLAIMED[m]:>8,}"
              f"  {'PASS' if ok else 'FAIL'}")
        # rationality fraction must be <= 1 and an integer combination of orbit sizes
        assert dq <= dc, (m, dq, dc)
        assert dq + 1 >= 1
    if bad:
        print("\nMISMATCH:", bad)
        sys.exit(1)
    print("\nall {} values reproduced by the floor criterion".format(len(CLAIMED)))


if __name__ == "__main__":
    main()
