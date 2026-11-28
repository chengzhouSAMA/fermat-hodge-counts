# Exact counts of primitive Hodge classes on Fermat hypersurfaces: $X^4_{44}$, $X^6_{44}$, and a machine-checked domain lemma

**费马超曲面原始霍奇类的精确计数：$X^{4}_{44}$、$X^{6}_{44}$ 与判据适用域的机器验证**

Authorship: carried out by an AI research assistant under user direction. All computations, checks and the formal proof ship with the repository; every number below is reproducible from the commands at the end.

---

## Abstract

The primitive cohomology of a Fermat hypersurface $X^n_m\subset\mathbb{P}^{n+1}$ splits into one-dimensional character spaces, and whether a space carries rational Hodge classes depends on whether its whole Galois orbit stays on the Hodge page. We prove this orbit criterion and count with it. For $n=4$, $X^4_{44}$ has $1\,843\,141$ primitive $(2,2)$ classes; for $n=6$, $X^6_{44}$ has $822\,935\,947$ primitive $(3,3)$ classes out of $130\,333\,031\,003$ character spaces on the $(3,3)$ page. Two implementations that share no code agree, and a direct enumeration that bypasses the type reduction confirms them. The domain of the criterion — that only the middle page can carry invariant classes — was previously an empirical observation; we prove it and machine-check it in Lean 4 (six theorems, no `sorry`). As an external check we recomputed nine levels of a published census and match its Galois-orbit counts exactly. We close with a conditional reduction: if every middle-page character space arises from algebraic cycles on a CM abelian variety, the Hodge conjecture holds for these hypersurfaces. We do **not** prove the Hodge conjecture.

## 1 The problem

The Hodge conjecture asserts that every rational $(p,p)$ class on a smooth complex projective variety is the class of an algebraic cycle. For Fermat hypersurfaces it is known only for some degrees: odd $m\le199$ in dimension four [3], $m\le20$ together with prime degrees earlier [5], and degrees 4 and 5 by a lattice computation [6]. All of these rest on one fact: the cohomology is explicit.

Let $n=2p$ and $N=n+2$. Primitive cohomology is parametrized by characters $\alpha=(a_1,\dots,a_N)$ with $a_i\in\mathbb{Z}/m\setminus\{0\}$ and $\sum_i a_i\equiv0\pmod m$:

$$H^n_{\mathrm{prim}}(X^n_m,\mathbb{C})=\bigoplus_{\alpha}V(\alpha),\qquad \dim V(\alpha)=1 .$$

The class $\omega_\alpha$ has Hodge type $(k-1,\,n+1-k)$ where $k=\frac{1}{m}\sum_i a_i\in\{1,\dots,n+1\}$ [1]; it lies on the middle page $(p,p)$ exactly when $k=p+1$.

What remains is which character spaces produce rational classes. The $\mathbb{Q}$-structure does not respect the decomposition above, and the answer depends on how Galois permutes the lines. Section 2 turns this into a criterion and proves it; section 3 explains why the criterion has content only on the middle page.

## 2 An orbit criterion

Let $U=(\mathbb{Z}/m)^\times$, acting by $\sigma_t\omega_\alpha=\lambda_t(\alpha)\,\omega_{t\alpha}$ with $\lambda_t(\alpha)\ne0$. Put

$$S_t(\alpha)=\sum_{i=1}^{N}\left\lfloor\frac{t\,a_i}{m}\right\rfloor .$$

Then $S_1(\alpha)=0$, and for general $t$ the weight of $\sigma_t\omega_\alpha$ is $tk-S_t(\alpha)$, so

$$t\alpha\ \text{lies on the page of}\ \alpha\iff S_t(\alpha)=k(t-1).$$

**Proposition 1.** Let $B^n_m=\{\alpha:\ S_t(\alpha)=k(t-1)\ \text{for all}\ t\in U\}$. Then $\alpha\in B^n_m$ if and only if the whole orbit $\{t\alpha:t\in U\}$ stays on the page of $\alpha$. Equivalently $B^n_m$ is a union of $U$-orbits, and

$$\#B^n_m=\sum_{\mathcal{O}\ \mathrm{stable}}|\mathcal{O}| .$$

*Proof.* The weight of $t\alpha$ is $tk-S_t(\alpha)$, which equals $k$ exactly when $S_t(\alpha)=k(t-1)$ — the same-page condition. Applying this for every $t$ gives the first statement; since $B^n_m$ is a union of orbits, its cardinality is the sum of the sizes of the stable ones. $\square$

Here "weight" is the index of the Hodge type: $\omega_\alpha$ has type $(k-1,\,n+1-k)$ with $k=\frac1m\sum_i a_i$. The set $B^n_m$ is the one appearing in Shioda's theorem [1]; that theorem states $\dim_{\mathbb Q}\mathrm{Hdg}^{p,p}_{\mathrm{prim}}(X^n_m)=\#B^n_m$, and we quote it rather than reprove it — see section 7.

Equivalently, with $|t\cdot\alpha|=\sum_i\langle t a_i/m\rangle$ (distance to the nearest integer), $S_t(\alpha)=k(t-1)\iff|t\cdot\alpha|=p+1$; reference [4] states the criterion in the second form and the two agree character by character.

The use of Proposition 1 is to replace "count rational classes" by "count characters satisfying a family of floor equations", each testable on its own. The dimension is the **sum of orbit sizes**, not the number of orbits; at $X^4_5$ these are $400$ and $4$.

## 3 Where the criterion applies

The $k$ in the criterion is the weight of the character itself. Applying the same formula to a character that is not on its own page produces a nonzero number that counts nothing. Take $u=m-1\in U$; then $\lfloor(m-1)a_i/m\rfloor=a_i-1$, so

$$S_{m-1}(\alpha)=km-N .$$

**Lemma 2.** Let $2\le m$, $a_i\in\{1,\dots,m-1\}$, $\sum_i a_i=km$. If the criterion holds at $t=m-1$, i.e. $S_{m-1}(\alpha)=k(m-2)$, then $2k=N$.

*Proof.* $km-N=k(m-2)$ reads $N=2k$. $\square$

The lemma says: $t=m-1$ sends $\alpha$ to $-\alpha$, whose weight is $km-N$; demanding that this equal $k$ leaves only $N=2k$. Every character that survives the whole unit group therefore has $k=N/2=p+1$: the criterion forces the middle page by itself.

One hypothesis cannot be dropped: $N\le km$. Without it the subtraction degenerates — for $m=2,k=1,N=5$ both sides are $0$ while $2k\ne N$. Geometrically $N\le km$ always holds, since each coordinate is at least $1$ and $k\ge1$.

Lemma 2 and the floor identities it uses are machine-checked in `lean/HodgeSheet.lean` (Lean 4.36.0, `exit 0`, six theorems, no `sorry`; `#print axioms` lists only `propext` and `Quot.sound`):

- `floor_last_unit`: $((m-1)a)/m=a-1$ for $1\le a\le m$;
- `sum_floor_add`, `sum_floor_sub`: the coordinate-wise sums;
- `sheet_iff`: $km-N=k(m-2)\iff 2k=N$ (with $N\le km$);
- `only_middle_sheet`: $km-(n+2)=k(m-2)\iff 2k=n+2$;
- `tuple_forced_middle`: a tuple with entries in $[1,m-1]$ and sum $km$ whose $\lfloor(m-1)a_i/m\rfloor$ sum to $k(m-2)$ satisfies $2k=$ its length.

These say that survivors off the middle page can only come from misapplying the criterion. They say nothing about the conjecture.

## 4 Counts

Counting runs in two steps: filter characters by $S_t(\alpha)=k(t-1)$, then add orbit sizes as in Proposition 1. In Tables 1 and 2, `dim_C` is the unweighted count of character spaces on the page (the dimension of the corresponding piece of $h^{2p}_{prim}$) and `dim_Q` is the dimension from Proposition 1.

**Table 1 | Primitive $(2,2)$ classes of $X^4_m$**

| $m$ | stable orbits | dim_C | dim_Q (primitive) | plus $\Pi^2$ |
|---|---|---|---|---|
| 3 | 1 | 20 | 20 | 21 |
| 4 | 4 | 141 | 141 | 142 |
| 5 | 4 | 580 | 400 | 401 |
| 6 | 18 | 1,751 | 1,751 | 1,752 |
| 7 | 10 | 4,332 | 1,860 | 1,861 |
| 8 | 30 | 9,331 | 5,881 | 5,882 |
| 10 | 79 | 32,661 | 19,881 | 19,882 |
| 12 | 174 | 88,913 | 52,991 | 52,992 |
| 44 | 3,164 | 80,874,529 | 1,843,141 | 1,843,142 |

Four rows have printed counterparts: $m=5$ gives $400$, matching $20+180+180+20=400$ on p. 58 of [8]; $m=3$ gives $21=\rho(X^4_3)$; $m=4$ and $m=6$ give $142$ and $1\,752$, which equal $h^{2,2}$ = the primitive value of Table 1 plus $\Pi^2$ (for these degrees $\varphi(m)=2$, complex conjugation preserves the middle page, so every $(2,2)$ class is rational).

**Table 2 | Primitive $(3,3)$ classes of $X^6_m$**

| $m$ | types | stable orbits | dim_C | dim_Q (primitive) |
|---|---|---|---|---|
| 3 | 1 | 1 | 70 | 70 |
| 4 | 5 | 5 | 1,107 | 1,107 |
| 5 | 13 | 5 | 8,092 | 4,900 |
| 6 | 33 | 33 | 38,165 | 38,165 |
| 7 | 73 | 15 | 135,954 | 44,730 |
| 8 | 151 | 63 | 398,567 | 219,871 |
| 10 | 526 | 222 | 2,306,025 | 1,225,449 |
| 12 | 1,514 | 638 | 9,377,467 | 4,882,179 |
| 44 | 5,557,206 | 29,610 | 130,333,031,003 | 822,935,947 |

$X^6_3$ is a hand computation: sum $=4m=12$ with entries in $[1,2]$ forces four $1$s and four $2$s, an orbit of size $\binom{8}{4}=70$, and the script returns $70$. For $m\le6$ the unit group is $\{\pm1\}$ and $-1$ preserves the page, so $dim_Q=dim_C$; the first four rows of both tables show this.

Middle Hodge diamond of $X^6_{44}$ (primitive part):

| type $(p,q)$ | dimension |
|---|---|
| $(0,6)$, $(6,0)$ | 32,224,114 |
| $(1,5)$, $(5,1)$ | 5,536,791,413 |
| $(2,4)$, $(4,2)$ | 62,084,926,672 |
| $(3,3)$ | 130,333,031,003 |
| total | 265,640,915,401 |

Three checks: the totals grouped by $k$ agree digit for digit with a residue dynamic programme counting $\#\{\alpha:\sum a_i\equiv0\pmod{44}\}$; $h^{0,6}=\binom{43}{7}=32\,224\,114$ matches the Griffiths closed form; the symmetry $k\leftrightarrow n+2-k$ holds.

## 5 Comparison with a published census

The census of [3] lists, for each degree, a column of orbit counts. Our first comparison read that column as "number of stable multiset types" and every row disagreed. Reading it as the number of orbits of stable types under $(\mathbb{Z}/m)^\times$ resolves the discrepancy. Recomputed with an independent implementation (`notes/literature-census.py`: depth-first enumeration of sorted six-tuples, no reduction, no call into any counting module of the repository):

**Table 3 | Digit-for-digit comparison with Table 11 of [3]**

| $m$ | 21 | 25 | 27 | 33 | 39 | 45 | 63 | 75 | 81 |
|---|---|---|---|---|---|---|---|---|---|
| this work | 64 | 39 | 68 | 104 | 140 | 245 | 407 | 561 | 504 |
| [3] | 64 | 39 | 68 | 104 | 140 | 245 | 407 | 561 | 504 |

All nine levels agree. A natural misreading is ruled out on the way: counting only entries coprime to $m$ would give $58,220,165,220$, which the census does not support.

## 6 A conditional reduction

Proposition 1 plus an implementation mechanism gives a route from counting to the conjecture. Assume

- **H1** (proved) $H^n_{\mathrm{prim}}=\bigoplus V(\alpha)$, with the dimension given by Shioda's theorem, whose combinatorial form is Proposition 1;
- **H2** (the only gap) for every middle-page character $\alpha$ there is a CM abelian variety $A_\alpha$ and an algebraic cycle $\Gamma_\alpha$ on $X\times A_\alpha$ whose pushforward $(\Gamma_\alpha)_*:H^{2p}(A_\alpha)\to H^{2p}(X)$ is an isomorphism onto $V(\alpha)$;
- **H3** (classical) the Hodge conjecture holds for CM abelian varieties [2].

If H2 holds, the Hodge conjecture holds for $X^n_m$: take an algebraic representative $Z_\alpha$ on $A_\alpha$ by H3, push it forward along $\Gamma_\alpha$, and use H1 to sum over character spaces. Since $V(\alpha)$ is one-dimensional, one nonzero class per space suffices.

H2 does not smuggle in the conclusion. It is a statement about the module structure of each character space — whether it occurs as a direct summand of the cohomology of a CM abelian variety — and can be tested one $\alpha$ at a time, whereas the conjecture asks for all rational classes at once. The known cases for $n=4$ and odd $m\le199$ are a consistency check at low dimension, not a proof of H2, and we do not prove H2 here.

## 7 What is not proved

Three boundaries.

First, the counting takes Shioda's decomposition theorem as input. Proposition 1 proves which character spaces contribute rational classes once the decomposition is granted; the theorem itself is not reproved. For $n=4$ the statement we use matches the printed numbers on p. 58; for $n=6$ there is no printed number to compare with, and the criterion is carried over from the same statement of the theorem.

Second, the counting machinery has nine literature comparisons at $n=4$ and none at $n=6$. Table 2 uses the same criterion and the same code as Table 1 but has no external data point.

Third, the Hodge conjecture is not proved. The status of the conjecture for $X^6_{44}$ is not settled in the literature we read: Aoki's criterion ($m=4$, $m$ prime, or $\gcd(m,(n+1)!)=1$) fails at $m=44,n=6$ because $\gcd(44,5040)=4$. Failure of that criterion is not evidence that the literature has no result.

For even degrees at $n=4$ we previously wrote that the case is proved by Kang; no such reference could be found, and the claim has been withdrawn in the repository. What can be cited is that odd degrees $m\le199$ are settled by [3], with even degrees deferred there to a companion paper we have not read.

## Methods

**Counting.** `notes/hodge-number.py` carries two implementations that do not call each other. `scan` enumerates sorted tuples and reads orbit sizes off runs of equal entries; `exact` runs a dynamic programme on multiplicities, counting ordered tuples with binomial coefficients and enumerating nothing. They agree on the eight rows with $m\le12$ and on $m=44$.

**Independent checks.** `notes/ordered-check.py` bypasses the type reduction, enumerating ordered tuples directly and applying the criterion; it agrees with the type route for $m=5,6,7,8$ and verifies that the stable set is closed under $\alpha\mapsto t\alpha$. `notes/x44-6-checks.py` re-tests all $29\,610$ stable types of $X^6_{44}$ against all $20$ units. `notes/sheet-scope.py` tests the neighbouring pages: the $1$ candidate at $k=2$ and the $477$ at $k=3$ all fail the full unit test, while all $29\,610$ middle-page types pass.

**Formalisation.** `lean/HodgeSheet.lean`, Lean 4.36.0: `lean HodgeSheet.lean` gives `exit 0`; `#print axioms` lists only `propext` and `Quot.sound` for the six theorems, with no `sorryAx`.

**Reproduction.**

```
python notes/hodge-number.py n4
python notes/hodge-number.py n6
python notes/diamond44.py
python notes/ordered-check.py
python notes/x44-6-checks.py
python notes/literature-census.py 21 25 27 33 39 45 63
lean lean/HodgeSheet.lean
```

## Data and code availability

The repository `hodge-research` contains every script, the Lean file, the literature record (`notes/literature-2026-11.md`) and a local copy of the published table (`notes/jumagulov-table11.tsv`). The scripts use only the Python standard library.

## References

1. Shioda, T. The Hodge conjecture for Fermat varieties. *Math. Ann.* **245**, 175–184 (1979).
2. Deligne, P. Hodge cycles on abelian varieties. In *Hodge Cycles, Motives, and Shimura Varieties*, Lecture Notes in Mathematics **900**, 9–100 (Springer, 1982).
3. Jumagulov, R. The Hodge conjecture for Fermat fourfolds of odd degree at most 199. arXiv:2608.18134 (2026).
4. Pastrana, M. & Villaflor, R. Hodge cycles of Klein hypersurfaces. arXiv:2611.29763 (2026).
5. da Silva, G. Notes on the Hodge conjecture for Fermat varieties. arXiv:2101.04739 (2021).
6. Aljovin, E., Movasati, H. & Villaflor, R. On the Hodge conjecture for Fermat fourfolds of degree 4 and 5. arXiv:1711.02628 (2017).
7. Griffiths, P. A. On the periods of certain rational integrals I, II. *Ann. of Math.* **90**, 460–541 (1969).
8. Teorema 2.1.4 and the value $400$ on p. 58: excerpt in `notes/x5-thesis-quote.txt`; full-text link in the repository README.

References 1, 2 and 7 are classical and were not re-read page by page; references 3–6 were retrieved online on 28 November 2026.