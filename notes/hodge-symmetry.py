"""Symmetry decomposition of the primitive (2,2) cohomology of the Fermat fourfold.

For X = X_m^n : x_0^m + ... + x_{n+1}^m = 0 in P^{n+1}, Griffiths' residue theorem
identifies H^{n-q,q}_prim with the degree d = (q+1)m - (n+2) part of the Jacobian
ring C[x]/(x_i^{m-1}). A monomial x^b with 0 <= b_i <= m-2 is a weight vector for
G = (Z/m)^{n+1}/(diagonal) with weight a_i = b_i + 1 in [1, m-1], and

    sum_i a_i = d + (n+2) = (q+1) m.

Within one graded piece the weight tuple is determined by the monomial, and two
monomials share a weight only if they are equal, so every weight occurs with
multiplicity one: the primitive Hodge space splits into one-dimensional
eigenspaces, one per tuple a in [1,m-1]^{n+2} with sum = (q+1)m.

The symmetric group S_{n+2} permutes coordinates and preserves X, so it acts on
those eigenspaces, permuting tuples. Tuples in one S_{n+2}-orbit therefore carry
conjugate (isomorphic) pieces, and a cycle class in one of them is transported to
the others. The size of a single target is thus the orbit, and the number of
independent targets is the number of multisets.

This script counts both, by two independent methods (inclusion-exclusion and
dynamic programming), and classifies the multisets under S_6 and under the
conjugation involution a -> m - a.
"""

from math import comb
from functools import lru_cache


def count_by_inclusion_exclusion(v: int, total: int, lo: int, hi: int) -> int:
    """Tuples in [lo,hi]^v with sum = total, via inclusion-exclusion."""
    shift = total - lo * v
    if shift < 0:
        return 0
    span = hi - lo
    total_count = 0
    for j in range(v + 1):
        rest = shift - j * (span + 1)
        if rest < 0:
            break
        total_count += (-1) ** j * comb(v, j) * comb(rest + v - 1, v - 1)
    return total_count


def count_by_dp(v: int, total: int, lo: int, hi: int) -> int:
    """Same count, by one dynamic-programming pass per coordinate."""
    dp = [1] + [0] * total
    for _ in range(v):
        nxt = [0] * (total + 1)
        for s in range(total + 1):
            for a in range(lo, min(hi, s) + 1):
                nxt[s] += dp[s - a]
        dp = nxt
    return dp[total]


def count_monomials(v: int, degree: int, bound: int) -> int:
    """Monomials of `degree` in v variables with exponents <= bound."""
    if degree < 0:
        return 0
    return count_by_dp(v, degree, 0, bound)


@lru_cache(maxsize=None)
def multiset_count(v: int, total: int, top: int) -> int:
    """Non-increasing v-tuples in [1,top] with sum = total."""
    if v == 0:
        return 1 if total == 0 else 0
    if total < v:
        return 0
    return sum(
        multiset_count(v - 1, total - a, min(a, top))
        for a in range(1, min(top, total - (v - 1)) + 1)
    )


def multiset_list(v: int, total: int, top: int):
    """Yield all non-increasing v-tuples in [1,top] with sum = total."""
    if v == 0:
        if total == 0:
            yield ()
        return
    for a in range(min(top, total - (v - 1)), 0, -1):
        for rest in multiset_list(v - 1, total - a, a):
            yield (a,) + rest


def orbit_size(t: tuple) -> int:
    """index of S_v stabiliser, i.e. the number of distinct permutations."""
    from math import factorial
    from collections import Counter

    size = factorial(len(t))
    for k in Counter(t).values():
        size //= factorial(k)
    return size


def primitive_hodge_dimension(n: int, m: int, q: int) -> int:
    """dim H^{n-q,q}_prim for X_m^n, two independent ways, asserted equal."""
    v = n + 2
    weight_sum = (q + 1) * m
    a = count_by_inclusion_exclusion(v, weight_sum, 1, m - 1)
    b = count_by_dp(v, weight_sum, 1, m - 1)
    c = count_monomials(v, weight_sum - v, m - 2)
    assert a == b == c, (n, m, q, a, b, c)
    return a


def report(n: int, m: int, q: int) -> None:
    v = n + 2
    weight_sum = (q + 1) * m
    total = primitive_hodge_dimension(n, m, q)
    types = list(multiset_list(v, weight_sum, m - 1))
    assert sum(orbit_size(t) for t in types) == total, "orbit sizes must sum to the total"
    assert multiset_count(v, weight_sum, m - 1) == len(types)

    sizes = sorted(orbit_size(t) for t in types)
    rigid = sum(1 for t in types if orbit_size(t) == 1)
    fixed_under_conj = sum(1 for t in types if t == tuple(sorted(m - x for x in t)))

    print(f"X_{m}^{n}, H^{n - q,q} with q={q}:  n+2={v}  weight sum={weight_sum}")
    print(f"  one-dimensional G-eigenspaces : {total:,}")
    print(f"  S_{v}-orbits (multiset types) : {len(types):,}")
    print(f"  smallest / largest orbit size : {sizes[0]} / {sizes[-1]:,}")
    print(f"  types fixed by a -> m-a       : {fixed_under_conj:,}")
    print(f"  types with trivial stabiliser : {sum(1 for t in types if orbit_size(t) == v):,}")
    print(f"  types with orbit size 1       : {rigid:,}")
    print(f"  mean orbit size               : {total / len(types):,.1f}")
    print("  five largest orbits:")
    for t in sorted(types, key=orbit_size, reverse=True)[:5]:
        print(f"    {t}  orbit={orbit_size(t):,}")
    print("  five most symmetric types:")
    for t in sorted(types, key=lambda t: (orbit_size(t), t))[:5]:
        print(f"    {t}  orbit={orbit_size(t)}")
    print()


def main() -> None:
    # Literature calibration: quintic threefold, cubic fourfold, quintic fourfold.
    assert primitive_hodge_dimension(3, 5, 1) == 101
    assert primitive_hodge_dimension(4, 3, 2) == 20
    assert primitive_hodge_dimension(4, 5, 2) == 580

    # External check (USM thesis, Ejemplo 17, p.58): the eight weight-3 types of
    # X_5^4 with the permutation counts printed there.  This checks the S_6 type
    # decomposition type-by-type, not only its total: 20+180+60+60+180+30+30+20.
    thesis_x5_weight3 = {
        (4, 4, 4, 1, 1, 1): 20,
        (4, 4, 3, 2, 1, 1): 180,
        (4, 3, 3, 3, 1, 1): 60,
        (4, 4, 2, 2, 2, 1): 60,
        (4, 3, 3, 2, 2, 1): 180,
        (3, 3, 3, 3, 2, 1): 30,
        (4, 3, 2, 2, 2, 2): 30,
        (3, 3, 3, 2, 2, 2): 20,
    }
    for t, card in thesis_x5_weight3.items():
        assert orbit_size(t) == card, (t, orbit_size(t), card)
    assert sum(thesis_x5_weight3.values()) == 580
    # multiset_count counts non-increasing tuples (types), not permutations.
    assert multiset_count(6, 3 * 5, 4) == len(thesis_x5_weight3) == 8
    assert set(multiset_list(6, 3 * 5, 4)) == set(thesis_x5_weight3)

    for n, m, q in ((3, 5, 1), (4, 5, 2), (4, 44, 1), (4, 44, 2)):
        report(n, m, q)


if __name__ == "__main__":
    main()
