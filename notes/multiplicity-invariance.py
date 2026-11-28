"""Is the character multiplicity Galois-invariant?  A decisive minimal test.

For X = X_m^4 the (2,2) primitive cohomology has a basis indexed by the
sheet  sum a_i = 3m,  a_i in [1, m-1]  (a = b + 1 for the Jacobian-ring
monomials x^b of degree 3m-6).  Two sheet tuples can be the *same*
G-character: b - b' = k(1,...,1) + m*n, which forces

    6k + m*sum(n) = 0.

So the multiplicity of a character (the dimension of its isotypic component in
H^{2,2}) is

    mult(C) = #{ k in [0, m-1] : all (C_i + k) mod m != 0
                                 and sum_i (C_i + k) mod m = 3m },

where C is any representative of the class mod the diagonal.  This is O(6m) per
class -- no enumeration of the 8*10^7 sheet tuples needed.

Why this matters.  Complex conjugation is the Galois element j = -1, and for a
variety defined over R it maps H^{p,q} -> H^{q,p}, hence preserves H^{2,2}.
It acts on characters by a -> -a.  If mult really is the dimension of the
isotypic component in H^{2,2}, then

    mult(C) = mult(-C)     for every character C        (*)

must hold.  The same argument with zeta -> zeta^j gives mult(jC) = mult(C) for
every unit j.

This script tests (*) and the full unit version by sampling sheet tuples, and
prints counter-examples.  A violation of (*) would prove that mult is NOT the
isotypic dimension, which is the open defect of the earlier scripts.
"""
import sys
from math import gcd


def units(m):
    return [j for j in range(1, m) if gcd(j, m) == 1]


def canonical(a, m):
    """Class representative with last entry 0."""
    last = a[-1]
    return tuple((x - last) % m for x in a)


def multiplicity(cls, m, target=None):
    """Number of sheet representatives of this class (0 if none)."""
    target = 3 * m if target is None else target
    count = 0
    for k in range(m):
        shifted = [(x + k) % m for x in cls]
        if 0 in shifted:
            continue
        if sum(shifted) == target:
            count += 1
    return count


def random_sheet_tuples(m, count, rng):
    """Rejection-sample tuples a in [1,m-1]^6 with sum 3m."""
    out = []
    while len(out) < count:
        a = [rng.randint(1, m - 1) for _ in range(6)]
        if sum(a) == 3 * m:
            out.append(tuple(a))
    return out


def main():
    import random

    argv = sys.argv[1:]
    m = int(argv[0]) if argv else 44
    n = int(argv[1]) if len(argv) > 1 else 2000
    rng = random.Random(20261122)

    us = units(m)
    samples = random_sheet_tuples(m, n, rng)
    bad_cc = 0
    bad_any = 0
    examples = []
    for a in samples:
        cls = canonical(a, m)
        base = multiplicity(cls, m)
        neg = multiplicity(tuple((-x) % m for x in cls), m)
        if neg != base:
            bad_cc += 1
            if len(examples) < 5:
                examples.append(('j=-1', a, base, neg))
        for j in us:
            img = tuple((j * x) % m for x in cls)
            if multiplicity(img, m) != base:
                bad_any += 1
                if len(examples) < 5:
                    examples.append((f'j={j}', a, base, multiplicity(img, m)))
                break

    print(f'm = {m}: sampled {len(samples)} sheet tuples')
    print(f'  violations of mult(-C) = mult(C)      : {bad_cc}')
    print(f'  violations of mult(jC) = mult(C), any j: {bad_any}')
    for tag, a, base, other in examples:
        print(f'    {tag}: a={a} mult={base} image-mult={other}')
    if bad_cc == 0 and bad_any == 0:
        print('  verdict: multiplicity IS invariant under all units')
    elif bad_cc == 0:
        print('  verdict: mult(-C) = mult(C) holds (c.c. preserves H^{2,2}), but generic j changes it')
        print('           -> sigma_j does NOT preserve H^{2,2} for generic j, so a rational class')
        print('              may only sit on orbits that both stay in the sheet AND have')
        print('              constant multiplicity; varying-multiplicity orbits contribute 0.')
    else:
        print(f'  verdict: mult(-C) = mult(C) FAILS in {bad_cc} cases -- the model is wrong')


if __name__ == '__main__':
    main()
