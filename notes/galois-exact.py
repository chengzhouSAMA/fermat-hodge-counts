"""Exact count of rational Hodge classes in H^{2,2}_prim of a Fermat fourfold.

Setting.  X_m^4 = {x_0^m + ... + x_5^m = 0} in P^5.  Griffiths' residue theorem
identifies H^{4-q,q}_prim with the degree (q+1)m - 6 part of the Jacobian ring
C[x]/(x_i^{m-1}), so

    h^{4-q,q}_prim = # { b in [0, m-2]^6 : sum b_i = (q+1)m - 6 }.

Each monomial x^b is an eigenvector of G = (mu_m)^6 / mu_m (the diagonal mu_m
acts trivially on P^5) with character b mod the diagonal.  Writing
a = b + (1,...,1) gives Shioda's description

    a in [1, m-1]^6,   sum a_i = (q+1)m,        (the "sheet" for q = 2: 3m)

one eigenvalue per tuple, but two different tuples may realise the *same*
character -- they then span a higher-dimensional isotypic component.  For
m = 44 that happens exactly when two sheet tuples differ by

    a' - a = 22*(+-1,...,+-1)   with three minus and three plus signs,

e.g. (11,11,11,33,33,33) and (33,33,33,11,11,11), which differ by
-22*(1,1,1,-1,-1,-1) = -22*(1,...,1) mod 44.  So multiplicities must be
carried along.

Galois action.  zeta -> zeta^j for j in U = (Z/m)^* sends the character a to
ja.  A rational (Galois-invariant) (2,2) class is a combination that is
constant along orbits, so an orbit contributes iff all its characters stay
inside the sheet, and then it contributes exactly its multiplicity m (the
number of sheet tuples realising one character -- constant on the orbit, since
Galois permutes the sheet tuples of a fixed degree).  Hence

    dim_Q Hdg^{2,2}_prim = sum over stable orbits of that multiplicity.

Which k?  The representatives of the class of ja are (j a_i + k) mod m, k in Z.
Such a representative is a legal sheet tuple iff no entry is 0 and the sum is
3m.  Now

    sum_i (j a_i + k) mod m = 3mj + 6k - m S(k),   S(k) = sum_i floor((j a_i+k)/m),

so the sum condition is S(k) = 3(j-1) + 6k/m, which forces m | 6k, i.e.

    k in { s * m/g : s = 0, ..., g-1 },   g = gcd(m, 6).

For m = 44 (g = 2) that is k in {0, 22}; for odd m only k = 0.  That is the
filter: g candidates, six floor divisions each, no search.

Validated against the definitional brute force (group tuples into classes,
test membership of every image class) for m = 3, 5, 7, 9, 10, 12, 20, 21.

Usage:  python galois-exact.py [m]
"""
import sys
from math import gcd


def units(m):
    return [j for j in range(1, m) if gcd(j, m) == 1]


def sheet_ks(m):
    g = gcd(m, 6)
    return [s * (m // g) for s in range(g)]


def stays_in_sheet(cols, m, j):
    """Row-wise: does the class of j*a have a legal representative of sum 3m?"""
    ja = cols * j
    ok = None
    for k in sheet_ks(m):
        t = ja + k
        q = t // m
        r = t - q * m
        good = (q.sum(axis=1) == 3 * (j - 1) + 6 * k // m) & (r != 0).all(axis=1)
        ok = good if ok is None else (ok | good)
    return ok


def enumerate_sheet(m):
    """Yield blocks (N, 6) of all a in [1,m-1]^6 with sum a = 3m."""
    import numpy as np

    target = 3 * m
    rng = np.arange(1, m)
    for a0 in rng:
        for a1 in rng:
            rest = target - a0 - a1
            if rest < 4 or rest > 4 * (m - 1):
                continue
            a2, a3 = [x.ravel() for x in np.meshgrid(rng, rng, indexing='ij')]
            rem = rest - a2 - a3
            lo = np.maximum(1, rem - (m - 1))
            hi = np.minimum(m - 1, rem - 1)
            cnt = np.maximum(0, hi - lo + 1)
            total = int(cnt.sum())
            if total == 0:
                continue
            idx = np.repeat(np.arange(cnt.size), cnt)
            off = np.arange(total) - np.repeat(np.cumsum(cnt) - cnt, cnt)
            a4 = lo[idx] + off
            a5 = rem[idx] - a4
            yield np.stack([
                np.full(total, a0, dtype=np.int16),
                np.full(total, a1, dtype=np.int16),
                a2[idx], a3[idx], a4, a5,
            ], axis=1)


def canonical_class(row, m):
    """Representative of the character mod the diagonal (last entry is 0)."""
    return tuple((int(x) - int(row[-1])) % m for x in row)


def exact(m):
    """Stable orbits by the k-filter, with internal consistency assertions."""
    import numpy as np
    from collections import Counter

    us = [j for j in units(m) if j != 1]
    total, survivors = 0, []
    for block in enumerate_sheet(m):
        total += len(block)
        idx = np.arange(len(block))
        for j in us:                       # each unit prunes the block
            if not len(idx):
                break
            idx = idx[stays_in_sheet(block[idx], m, j)]
        if len(idx):
            survivors.extend(block[idx].tolist())

    classes = {}
    for row in survivors:
        classes.setdefault(canonical_class(row, m), []).append(tuple(row))

    seen, dim_q, sizes, mults = set(), 0, Counter(), Counter()
    constant = True
    strict_dims = Counter()          # dim from orbits with constant multiplicity
    for cls in classes:
        if cls in seen:
            continue
        orbit = {tuple((j * x) % m for x in cls) for j in units(m)}
        assert orbit <= classes.keys(), 'kept a character whose orbit leaves the sheet'
        mult = len(classes[cls])
        orbit_mults = {len(classes[c]) for c in orbit}
        if len(orbit_mults) != 1:
            constant = False
            strict_dims['discarded_orbits'] += 1
            strict_dims['discarded_vectors'] += sum(len(classes[c]) for c in orbit)
        else:
            strict_dims['kept_orbits'] += 1
            strict_dims['kept_vectors'] += mult
            dim_q += mult
        sizes[len(orbit)] += 1
        mults[mult] += 1
        seen |= orbit
    assert sum(k * v for k, v in sizes.items()) == len(classes), 'orbit sizes do not add up'
    return {
        'sheet': total,
        'characters': len(classes),
        'stable_tuples': len(survivors),
        'dim_if_constant': dim_q,
        'multiplicity_constant': constant,
        'strict': dict(strict_dims),
        'fixed_characters': sum(v for k, v in sizes.items() if k == 1),
        'orbit_sizes': dict(sorted(sizes.items())),
        'multiplicities': dict(sorted(mults.items())),
    }


def definitionally_stable(row, m):
    """Reference test that avoids the k-reduction: try every shift k."""
    for j in units(m):
        b = [j * x for x in row]
        if not any(all((v + k) % m != 0 for v in b)
                   and sum((v + k) % m for v in b) == 3 * m
                   for k in range(m)):
            return False
    return True


def verify(m, samples=20000):
    """Cross-check the k-filter against the definitional test at this very m."""
    import numpy as np

    rng = np.random.default_rng(20261122)
    us = [j for j in units(m) if j != 1]
    tested = 0
    for block in enumerate_sheet(m):
        pick = rng.choice(len(block), size=min(samples, len(block)), replace=False)
        for row in block[pick]:
            fast = all(bool(stays_in_sheet(row[None, :], m, j)[0]) for j in us)
            assert fast == definitionally_stable(row.tolist(), m), tuple(row.tolist())
            tested += 1
        if tested >= samples:
            break
    return tested


def brute_force(m):
    """Definitional reference: group into classes, test whole orbits by set."""
    us = units(m)
    classes = {}
    for block in enumerate_sheet(m):
        for row in block.tolist():
            classes.setdefault(canonical_class(row, m), []).append(tuple(row))
    seen, dim_q = set(), 0
    for cls in classes:
        if cls in seen:
            continue
        orbit = {tuple((j * x) % m for x in cls) for j in us}
        if orbit <= classes.keys():
            dim_q += len(classes[cls])
        seen |= orbit
    return sum(len(v) for v in classes.values()), dim_q


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    m = int(args[0]) if args else 44
    if '--verify' in sys.argv:
        print(f'm = {m}: k-filter agrees with the definitional test on '
              f'{verify(m):,} sampled tuples')
        return
    st = exact(m)
    print(f'm = {m}   g = gcd(m,6) = {gcd(m, 6)}   k candidates = {sheet_ks(m)}')
    print(f'  sheet tuples (basis vectors) : {st["sheet"]:,}')
    print(f'  distinct characters          : {st["characters"]:,}')
    print(f'  stable basis vectors         : {st["stable_tuples"]:,}')
    print(f'  Galois-fixed characters      : {st["fixed_characters"]:,}   (rigorous lower bound)')
    print(f'  dim if multiplicity constant : {st["dim_if_constant"]:,}   '
          f'(multiplicity constant: {st["multiplicity_constant"]})')
    print(f'  strict (constant-mult orbits): {st["strict"]}')
    print(f'  stable orbits by size        : {st["orbit_sizes"]}')
    print(f'  stable orbits by multiplicity: {st["multiplicities"]}')
    if m <= 21:
        ref = brute_force(m)
        assert ref == (st['sheet'], st['dim_if_constant']), f'mismatch: {st} vs {ref}'
        print('  cross-check vs brute force  : identical')


if __name__ == '__main__':
    main()
