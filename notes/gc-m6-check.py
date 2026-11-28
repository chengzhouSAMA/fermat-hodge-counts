"""Independent check of dim_Q for the Fermat sextic fourfold X_6^4.

For m = 6 the Galois group of Q(zeta_6) is only {+1,-1}, i.e. complex conjugation.
Conjugation always preserves H^{2,2} (it swaps H^{p,q} <-> H^{q,p}), so no
"type preservation" assumption is needed here: the rational (2,2) classes are
exactly the conjugation-invariant ones.  Writing C for the class of a weight
tuple (mod diagonal), conjugation sends C to -C, and

    dim_Q = sum over conjugation orbits of  mult_3(orbit)          (mult constant here)

This is computed two ways: (a) by grouping characters into conjugation orbits and
using "one multiplicity per orbit"; (b) by the trace formula
    dim_Q = (dim + tr(conj)) / 2 ,  tr = sum_C sgn(C) * mult_3(C),
sgn = +1 if C == -C, else 0 (conjugation swaps the two summands, trace 0).
Both must agree, and both must agree with galois-exact.py.
"""

from math import gcd


def units(m):
    return [j for j in range(1, m) if gcd(j, m) == 1]


def canonical(a, m):
    last = a[-1]
    return tuple((x - last) % m for x in a)


def mult3(C, m):
    return sum(1 for k in range(m)
               if 0 not in ((x + k) % m for x in C) and sum((x + k) % m for x in C) == 3 * m)


def main():
    m = 6
    tuples = [a for a in __import__('itertools').product(range(1, m), repeat=6) if sum(a) == 3 * m]
    chars = {}
    for a in tuples:
        chars.setdefault(canonical(a, m), []).append(a)
    dim = sum(len(v) for v in chars.values())

    mult = {c: mult3(c, m) for c in chars}
    assert all(mult[c] == len(v) for c, v in chars.items()), 'mult3 != basis count'

    # (a) conjugation orbits
    seen, total_a = set(), 0
    for c in chars:
        if c in seen:
            continue
        neg = canonical(tuple((-x) % m for x in c), m)
        seen.update({c, neg})
        total_a += mult[c]

    # (b) trace formula
    trace = sum(mult[c] for c in chars if canonical(tuple((-x) % m for x in c), m) == c)
    total_b = (dim + trace) // 2

    print(f'm={m}: basis vectors {dim}, characters {len(chars)}')
    print(f'  conjugation orbits          : {total_a}')
    print(f'  trace formula (dim+tr)/2    : {total_b}  (trace {trace})')
    assert total_a == total_b, 'two methods disagree'
    print(f'  agrees: dim_Q(Hdg^(2,2)_prim) = {total_a}')


if __name__ == '__main__':
    main()
