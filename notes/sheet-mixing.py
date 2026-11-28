"""Decisive coherence test for the character model.

A character of G = (mu_m)^6 / mu_m is a coset of the diagonal in (Z/m)^6, and the
isotypic component V_chi of H^4 contains monomials of *all five* Hodge sheets
(q+1)m, q = 0..4.  Galois sigma_j sends V_chi to V_{chi o j}, so it preserves the
TOTAL dimension of V_chi -- but the split into Hodge sheets may change.

So the model predicts:
  (a) total multiplicity  sum_s mult_s(C)  IS invariant under every unit j;
  (b) the sheet-3 multiplicity mult_3 alone need NOT be invariant,
      and it varies exactly because sigma_j mixes sheets.

Test (a) on sampled sheet-3 classes; if it fails, the model is broken.
"""

from math import gcd


def units(m):
    return [j for j in range(1, m) if gcd(j, m) == 1]


def canonical(a, m):
    last = a[-1]
    return tuple((x - last) % m for x in a)


def mult_sheet(C, m, s):
    """Realisations of the class C whose weight tuple has sum s*m."""
    count = 0
    for k in range(m):
        lifted = [(x + k) % m for x in C]
        if 0 in lifted:
            continue
        if sum(lifted) == s * m:
            count += 1
    return count


def profile(C, m):
    return tuple(mult_sheet(C, m, s) for s in range(1, 6))


def sample_sheet3(m, n, seed=11):
    """Deterministic pseudo-random sheet-3 tuples (sum = 3m, entries in [1,m-1])."""
    out, x = [], seed
    while len(out) < n:
        x = (1103515245 * x + 12345) % (2 ** 31)
        a = []
        for _ in range(6):
            x = (1103515245 * x + 12345) % (2 ** 31)
            a.append(1 + x % (m - 1))
        need = 3 * m - sum(a)
        if need == 0:
            out.append(tuple(a))
    return out


def main():
    for m in (12, 20, 44):
        us = units(m)
        bad_total = bad_three = 0
        example = None
        for a in sample_sheet3(m, 200):
            C = canonical(a, m)
            base = profile(C, m)
            if base[2] == 0:          # a itself is not a sheet-3 realisation
                continue
            for j in us:
                prof = profile(canonical(tuple((j * x) % m for x in C), m), m)
                if sum(prof) != sum(base):
                    bad_total += 1
                    example = example or (j, base, prof)
                if prof[2] != base[2]:
                    bad_three += 1
        print(f'm = {m:2d}: total-multiplicity violations {bad_total:4d},'
              f' sheet-3 violations {bad_three:4d}  (of {len(us)} units x 200 classes)')
        if example:
            j, base, prof = example
            print(f'         e.g. j={j}: profile {base} -> {prof}')


if __name__ == '__main__':
    main()
