"""Primitive Hodge numbers of Fermat hypersurfaces via the Jacobian ring.

Griffiths' residue theorem: for the smooth Fermat hypersurface
    X_m^n : x_0^m + ... + x_{n+1}^m = 0  in P^{n+1},
the primitive (n-q, q) cohomology is the degree d = (q+1)m - (n+2) part of
    R = C[x_0,...,x_{n+1}] / (x_i^{m-1}),
so its dimension is the number of monomials of degree d with every exponent <= m-2.

The script cross-checks the resulting Betti number against the Euler
characteristic of a smooth hypersurface. It only counts monomials; it does not
construct algebraic cycles.
"""

from math import comb


def jacobian_dim(vars_: int, degree: int, bound: int) -> int:
    """Monomials of `degree` in `vars_` variables with each exponent <= bound."""
    if degree < 0:
        return 0
    total = 0
    for j in range(0, vars_ + 1):
        rest = degree - j * (bound + 1)
        if rest < 0:
            break
        total += (-1) ** j * comb(vars_, j) * comb(rest + vars_ - 1, vars_ - 1)
    return total


def primitive_hodge(n: int, m: int, q: int) -> int:
    """dim H^{n-q,q}_prim for the Fermat hypersurface X_m^n (dimension n)."""
    return jacobian_dim(n + 2, (q + 1) * m - (n + 2), m - 2)


def euler_characteristic(n: int, m: int) -> int:
    """chi of a smooth degree-m hypersurface in P^{n+1}."""
    return ((1 - m) ** (n + 2) - 1) // m + n + 2


def main() -> None:
    # Calibration 1: quintic threefold.  h^{2,1} = 101 is a famous external value,
    # so this pins the degree index (q+1)m - (n+2) and the twist bookkeeping.
    h3 = [primitive_hodge(3, 5, q) for q in range(4)]
    assert h3 == [1, 101, 101, 1], h3
    assert euler_characteristic(3, 5) == 1 - 0 + 1 - sum(h3) + 1 - 0 + 1

    h4 = [primitive_hodge(4, 5, q) for q in range(5)]
    assert h4 == [0, 120, 580, 120, 0], h4
    b4_5 = 2 * h4[0] + 2 * h4[1] + h4[2] + 1
    assert euler_characteristic(4, 5) == b4_5 + 4, (b4_5, euler_characteristic(4, 5))

    # Calibration 2: cubic fourfold.  h^{2,2} = 21 (so 20 primitive) is standard.
    h3f = [primitive_hodge(4, 3, q) for q in range(5)]
    assert h3f[2] == 20 and h3f[0] == 0, h3f

    # Calibration 3, independent of the Jacobian ring: for m >= n+2 the canonical
    # bundle of X_m^n is O(m-n-2), so h^{n,0} = dim H^0(P^{n+1}, O(m-n-2)) = C(m-1,n+1).
    # This checks the q = 0 index without using Griffiths at all.
    for m in (6, 7, 44):
        assert primitive_hodge(4, m, 0) == comb(m - 1, 5), (m, primitive_hodge(4, m, 0))

    for m in (5, 44):
        h = [primitive_hodge(4, m, q) for q in range(5)]
        b4 = 2 * h[0] + 2 * h[1] + h[2] + 1  # + the hyperplane-square class
        chi = euler_characteristic(4, m)
        assert b4 + 4 == chi, (m, b4, chi)
        print(f"X_{m}^4: h^40={h[0]} h^31={h[1]} h^22_prim={h[2]} h^13={h[3]} h^04={h[4]}")
        print(f"  h^22 (incl. hyperplane^2) = {h[2] + 1}, b_4 = {b4}, chi = {chi}")
        if m >= 6:
            print(f"  h^40 = C({m - 1},5) = {comb(m - 1, 5)} (canonical-bundle check, PASS)")

    h22 = primitive_hodge(4, 44, 2) + 1
    print(f"\nHodge classes of type (2,2) on X_44^4: {h22}")
    print(f"primitive ones needing an algebraic cycle: {h22 - 1}")


if __name__ == "__main__":
    main()
