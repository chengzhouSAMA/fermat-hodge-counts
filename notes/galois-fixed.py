"""Rational Hodge classes of Fermat fourfolds, honestly.

Setup.  X = X_m^4 : x_0^m + ... + x_5^m = 0 in P^5 over Q.  Griffiths' residue
theorem identifies H^{2,2}_prim with the degree d = 3m - 6 part of
C[x]/(x_i^{m-1}), so its one-dimensional G-eigenspaces are indexed by weight
tuples a in [1, m-1]^6 with sum 3m ("sheet 3").

Galois acts on characters by a -> j*a for j in U = (Z/m)^*, and it does NOT
preserve the sheet: the image of a has sum m*(3j - sum_i floor(j*a_i/m)), which
is generally different from 3m.  Two consequences, and they are the reason a
naive "count Galois orbits of S_6-types" answer would be wrong:

  * a Galois orbit that leaves sheet 3 cannot contribute a rational Hodge class,
    so rational Hodge classes correspond to Galois orbits *contained in* sheet 3;
  * counting orbits on S_6-types is invalid, because Galois and S_6 commute but
    Galois orbit sizes differ inside one S_6-orbit.

So the exact dimension over Q is the multiplicity-weighted count of U-orbits inside
sheet 3 (see galois-exact.py, which computes it and validates the filter against
the definitional brute force).  This script does the two things that fit in slow
Python: it enumerates the sheet and the Galois-fixed families, and it exhibits the
sheet-mixing that makes the naive answers wrong.
"""

from itertools import product
from math import gcd


def units(m: int) -> list[int]:
    return [j for j in range(1, m) if gcd(j, m) == 1]


def count_sheet(m: int, sheet: int) -> int:
    """Number of a in [1,m-1]^6 with sum m*sheet, by dynamic programming."""
    target = m * sheet
    dp = [1] + [0] * target
    for _ in range(6):
        nxt = [0] * (target + 1)
        for s in range(target + 1):
            nxt[s] = sum(dp[s - a] for a in range(1, min(m - 1, s) + 1))
        dp = nxt
    return dp[target]


def sheet_tuples(m: int, sheet: int) -> list[tuple]:
    """All a in [1,m-1]^6 with sum m*sheet, enumerated explicitly."""
    out = []
    for head in product(range(1, m), repeat=5):
        rest = m * sheet - sum(head)
        if 1 <= rest <= m - 1:
            out.append(head + (rest,))
    return out


def canonical(t: tuple, m: int) -> tuple:
    """Character class modulo the diagonal: subtract the last entry."""
    shift = t[-1]
    return tuple((a - shift) % m for a in t)


def image(c: tuple, j: int, m: int) -> tuple:
    """Galois image of a character class."""
    return tuple((j * a) % m for a in c)


def fixed_by_all(t: tuple, m: int) -> bool:
    c = canonical(t, m)
    return all(image(c, j, m) == c for j in units(m))


def fixed_family_m44() -> list[tuple]:
    """The Galois-fixed tuples of sheet 3 for m = 44.

    A fixed tuple satisfies (j-1)*a_i = c mod m for a single c and every unit j;
    taking j = 3 gives 2*(a_i - a_1) = 0 mod 44, i.e. a_i = a_1 mod 22.  Writing
    a_i = r or r + 22 with r in [1,22] and sum(a) = 132 forces 6r + 22k = 132
    with k in [0,6], whose solutions are (r,k) = (22,0) and (11,3).
    """
    out = []
    for r in range(1, 23):
        for k in range(7):
            if 6 * r + 22 * k != 132:
                continue
            if k and r + 22 > 43:
                continue
            for positions in _subsets(6, k):
                t = tuple(r + 22 if i in positions else r for i in range(6))
                out.append(t)
    return out


def _subsets(n: int, k: int) -> list[frozenset]:
    from itertools import combinations

    return [frozenset(c) for c in combinations(range(n), k)]


def report(m: int, brute_force: bool) -> None:
    tuples = sheet_tuples(m, 3) if brute_force else None
    eigenspaces = count_sheet(m, 3)
    fixed = [t for t in (tuples or []) if fixed_by_all(t, m)]
    print(f"X_{m}^4, H^{{2,2}}_prim:")
    print(f"  basis vectors (sheet tuples) : {eigenspaces:,}")
    if brute_force:
        chars = {canonical(t, m) for t in tuples}
        print(f"  distinct characters          : {len(chars):,}")
        print(f"  so average multiplicity      : {eigenspaces / len(chars):.3f}")
        print(f"  Galois-fixed basis vectors   : {len(fixed):,}")
        print(f"  Galois-fixed characters      : {len({canonical(t, m) for t in fixed}):,}")
        for t in fixed:
            print(f"      {t}")
    else:
        family = fixed_family_m44()
        assert all(sum(t) == 132 for t in family), family
        assert all(fixed_by_all(t, 44) for t in family), "family must be fixed"
        assert len(family) == 21, len(family)
        print(f"  Galois-fixed basis vectors   : {len(family):,} (verified)")
        print(f"  Galois-fixed characters      : "
              f"{len({canonical(t, 44) for t in family}):,} (= 1 + 10 swapped pairs)")
        for t in sorted(family):
            print(f"      {t}")
    print("  exact dim_Q Hdg^{2,2}_prim   : see galois-exact.py")
    print()


def main() -> None:
    # Calibration: eigenspace counts must reproduce the primitive Hodge numbers.
    assert count_sheet(3, 3) == 20        # cubic fourfold
    assert count_sheet(5, 3) == 580       # quintic fourfold
    assert count_sheet(44, 3) == 80874529
    assert count_sheet(44, 2) == 30433809  # H^{3,1}_prim

    report(3, brute_force=True)
    report(5, brute_force=True)
    report(44, brute_force=False)


if __name__ == "__main__":
    main()
