# Primitive Hodge classes on Fermat hypersurfaces: the full record

**A process report — from counting and dual implementations through Lean formalisation and a literature comparison, including the errors, the retractions and what remains open**

This document records how the work was actually done: which question was posed, which criterion was used, what numbers came out, which claims were overturned, and where the gaps still are. The two accompanying papers (`paper-zh.pdf`, `paper-en.pdf`) report results only; this report reports the process, including the wrong turns.

---

## Abstract

For one fixed family — the Fermat hypersurface $X^n_m\subset\mathbb{P}^{n+1}$ — this report follows a reproducible chain: a floor-function criterion deciding which characters give rational Hodge classes; two implementations that share no code; counts of $1\,843\,141$ primitive $(2,2)$ classes for $m=44$ in dimension four and $822\,935\,947$ primitive $(3,3)$ classes in dimension six; a proof, machine-checked in Lean 4, that only the middle page can carry such classes; and an independent recomputation of nine levels of a published census that agrees digit for digit. It closes with a conditional reduction and names its single missing hypothesis.

Five kinds of error occurred on the way: a fabricated numerical value, a literature claim without a source, a misread column of a published table, a logical gap in a proof, and a batch of false green lights produced by the tooling. Each is listed below with its symptom, its root cause and its fix. The Hodge conjecture is not proved here, and no sentence in this document is allowed to suggest otherwise.

## 1 The question and its boundaries

The Hodge conjecture asserts that every rational $(p,p)$ class on a smooth complex projective variety is the class of an algebraic cycle. It is a Millennium Problem and is open in general. The goal of this work is therefore not to prove it but to settle four decidable things:

1. reduce the dimension of the space of rational Hodge classes on $X^n_m$ to a count that a machine can evaluate;
2. evaluate it, and confirm it with implementations that do not depend on each other;
3. turn the domain of validity of that count into a theorem and machine-check it;
4. compare with published work at the level of individual types, marking as unverified anything that could not be checked.

Success was defined in advance: every number reproducible from commands shipped with the repository; every cited theorem sourced, with the part not reproved stated explicitly; nothing unverified written as proved.

## 2 Method and criterion

Let $n=2p$ and $N=n+2$. Primitive cohomology splits as

$$H^n_{\mathrm{prim}}(X^n_m,\mathbb{C})=\bigoplus_{\alpha}V(\alpha),\qquad \dim V(\alpha)=1,$$

over characters $\alpha=(a_1,\dots,a_N)$ with $a_i\in\{1,\dots,m-1\}$ and $\sum_i a_i\equiv0\pmod m$; $\omega_\alpha$ has type $(k-1,n+1-k)$ with $k=\frac1m\sum_i a_i$, and sits on the middle page $(p,p)$ exactly when $k=p+1$.

Let $U=(\mathbb{Z}/m)^\times$ act by $\sigma_t\omega_\alpha=\lambda_t(\alpha)\omega_{t\alpha}$ and put

$$S_t(\alpha)=\sum_{i=1}^{N}\left\lfloor\frac{t\,a_i}{m}\right\rfloor .$$

**Proposition 1.** One has $S_t(\alpha)=k(t-1)$ for every $t\in U$ if and only if the whole orbit $\{t\alpha\}$ stays on the page of $\alpha$. Consequently those $\alpha$ form a union of orbits, and their number is the sum of the sizes of the stable orbits.

The proof uses one fact: the weight of $t\alpha$ is $tk-S_t(\alpha)$, which equals $k$ exactly when $S_t(\alpha)=k(t-1)$.

One boundary must be stated: the step $\dim_{\mathbb{Q}}\mathrm{Hdg}^{p,p}_{\mathrm{prim}}=\#B^n_m$ is **Shioda's theorem** (thesis p.53, Teorema 2.1.4); it is quoted, not reproved. Proposition 1 carries only the combinatorial part that can be checked independently. A first draft tried to prove the dimension step itself and contained a gap — see error 5 in section 9.

## 3 Computations: two algorithms, four layers of checks

`notes/hodge-number.py` holds two implementations that never call each other:

- `scan(m, n)` enumerates sorted tuples and computes orbit sizes from runs of equal entries, testing the criterion tuple by tuple;
- `exact(m, n)` runs a dynamic programme on multiplicities, counting ordered tuples with $\binom{N-k}{c}$, and enumerates nothing.

They agree digit for digit on the eight levels of $n=4$, the eight levels of $n=6$, and at $m=44$. Four layers of checking follow:

1. type-level (`scan`) against combinatorial (`exact`);
2. `notes/ordered-check.py` bypasses type reduction and enumerates ordered tuples for $m=5,6,7,8$;
3. `notes/x44-6-checks.py` re-tests all 29,610 stable types for $X^6_{44}$ against all 20 units and verifies closure under $\alpha\mapsto t\alpha$;
4. `notes/sheet-scope.py` tests the off-middle pages: the single $k=2$ candidate and all 477 $k=3$ candidates die under the full unit test, while all 29,610 middle-page types survive.

### Table 1 Primitive $(2,2)$ classes of $X^4_m$

| $m$ | types | stable orbits | $\dim_{\mathbb C}$ | $\dim_{\mathbb Q}$ (primitive) | with $\Pi^2$ |
|---|---|---|---|---|---|
| 3 | 1 | 1 | 20 | 20 | 21 |
| 4 | 4 | 4 | 141 | 141 | 142 |
| 5 | 8 | 4 | 580 | 400 | 401 |
| 6 | 18 | 18 | 1,751 | 1,751 | 1,752 |
| 7 | 32 | 10 | 4,332 | 1,860 | 1,861 |
| 8 | 58 | 30 | 9,331 | 5,881 | 5,882 |
| 10 | 151 | 79 | 32,661 | 19,881 | 19,882 |
| 12 | 338 | 174 | 88,913 | 52,991 | 52,992 |
| 44 | 148,718 | 3,164 | 80,874,529 | **1,843,141** | 1,843,142 |

The last column adds exactly one, because $b_2(X^n_m)=1$ and the divisors are generated by $\Pi$. This table once caused a false alarm: an earlier document compared the "with $\Pi^2$" values against the paper and showed six FAIL rows. The algorithms were right; the labels were mixed.

### Table 2 Primitive $(3,3)$ classes of $X^6_m$

| $m$ | types | stable orbits | $\dim_{\mathbb C}$ | $\dim_{\mathbb Q}$ (primitive) |
|---|---|---|---|---|
| 3 | 1 | 1 | 70 | 70 |
| 4 | 5 | 5 | 1,107 | 1,107 |
| 5 | 13 | 5 | 8,092 | 4,900 |
| 6 | 33 | 33 | 38,165 | 38,165 |
| 7 | 73 | 15 | 135,954 | 44,730 |
| 8 | 151 | 63 | 398,567 | 219,871 |
| 10 | 526 | 222 | 2,306,025 | 1,225,449 |
| 12 | 1,514 | 638 | 9,377,467 | 4,882,179 |
| 44 | 5,557,206 | 29,610 | 130,333,031,003 | **822,935,947** |

For $m\le6$ the unit group is $\{\pm1\}$ and $-1$ preserves the page, so $\dim_{\mathbb Q}=\dim_{\mathbb C}$; the first four rows of both tables show it.

## 4 Two hard cases at $m=44$

**Dimension four.** A direct scan would take $43^6=6\,321\,363\,049$ ordered tuples. Enumerating $S_6$-types instead (sorted six-tuples with sum $3m$) leaves 148,718 types, each weighted by $720/\prod n_i!$ and filtered by the floor criterion: 0.3 s. This algorithm is independent of `hodge-symmetry.py`, which merges Galois orbits and never weights by type; both return 1,843,141.

**Dimension six.** The same type enumeration with sum $4m$ and target page $k=4$ gives 5,557,206 types, 29,610 stable ones, $\dim_{\mathbb C}=130\,333\,031\,003$ and $\dim_{\mathbb Q}=822\,935\,947$ in 7.5 s. No published anchor exists for this dimension; only the four internal layers of section 3.

## 5 The middle Hodge diamond

Counting $h^{k-1,7-k}$ of $X^6_{44}$ for each page $k=1,\dots,4$ (primitive part):

| type $(p,q)$ | dimension |
|---|---|
| $(0,6)$, $(6,0)$ | 32,224,114 |
| $(1,5)$, $(5,1)$ | 5,536,791,413 |
| $(2,4)$, $(4,2)$ | 62,084,926,672 |
| $(3,3)$ | **130,333,031,003** |
| total | 265,640,915,401 |

Three independent checks: totals grouped by $k$ agree digit for digit with a residue dynamic programme counting $\#\{\alpha:\sum a_i\equiv0\pmod{44}\}$; $h^{0,6}=\binom{43}{7}=32\,224\,114$ matches Griffiths' closed form; the symmetry $k\leftrightarrow n+2-k$ holds.

This section is also where fabricated numbers were caught — see error 2 in section 9.

## 6 Making the domain a theorem, and formalising it

The $k$ in the criterion is the weight of the character itself. Applying the same formula to characters off their own page produces non-zero numbers that are not Hodge classes. At $t=m-1$ we have $\lfloor(m-1)a_i/m\rfloor=a_i-1$, hence

$$S_{m-1}(\alpha)=km-N .$$

**Lemma 2.** Let $2\le m$, $a_i\in[1,m-1]$ and $\sum_i a_i=km$. If $S_{m-1}(\alpha)=k(m-2)$ then $2k=N$.

In words: a character that passes every unit test has weight $N/2=p+1$, so the criterion lands on the middle page automatically; conversely, passing at $t=m-1$ depends only on $N=2k$, not on the coordinates.

`lean/HodgeSheet.lean` machine-checks the chain (Lean 4.36.0, `lean HodgeSheet.lean` exits 0, six theorems, no `sorry`; `#print axioms` lists only `propext` and `Quot.sound`):

- `floor_last_unit`: $((m-1)a)/m=a-1$ for $1\le a\le m$;
- `length_le_sum`: a list of positive naturals has length at most its sum;
- `sum_floor_add`, `sum_floor_sub`: the coordinate-wise sum identities;
- `sheet_iff`: $km-N=k(m-2)\iff 2k=N$, **with the hypothesis $N\le km$**;
- `only_middle_sheet`: $km-(n+2)=k(m-2)\iff 2k=n+2$;
- `tuple_forced_middle`: the tuple version, concluding $2k=$ length.

The hypothesis $N\le km$ is not decoration: without it the converse is false ($m=2,k=1,N=5$ gives $0=0$ but $2k=2\ne5$). Geometrically $N\le km$ always holds since every coordinate is at least 1, but a formal proof cannot drop it.

## 7 External comparison: the literature

All four sources were fetched online on 2026-11-28, not recalled from memory:

- **Jumagulov**, arXiv:2608.18134 (2026-07-28): a computer-assisted proof for $X^4_m$ with **odd** $m\le199$; the census covers 89 levels $21\le m\le199$, $m\ne23$, with 78,299 orbit representatives and zero residual. Appendix D states that even degrees are a different landscape, deferred to a companion paper, and reports 40 primitive orbits surviving up to degree 250, the first at $m=50$.
- **Pastrana–Villaflor**, arXiv:2611.29763 (2026-11-22): defines $\mathfrak B^n_m$ set-theoretically and quotes Aoki's criterion: $\mathfrak D^n_m=\mathfrak B^n_m$ iff $m=4$, $m$ is prime, or $\gcd(m,(n+1)!)=1$.
- **da Silva**, arXiv:2101.04739 (2021): surveys the combinatorial method and announces $m\le20$ together with prime degrees.
- **Aljovin–Movasati–Villaflor**, arXiv:1711.02628 (2017): a lattice computation for degrees 4 and 5 in dimension four.

For the present objects: at $m=44$, $\gcd(44,6!)=4$ and $\gcd(44,5040)=4$, so Aoki's criterion covers neither dimension four nor six; Jumagulov treats dimension four only and odd degrees only, so the even-degree fourfold case is not covered either.

**Type-level comparison.** Table 11 of that paper has a column `orb`. Read as "number of stable multiset types", all nine rows disagreed. Read as "number of orbits of stable types under $(\mathbb{Z}/m)^\times$", all nine agree:

| $m$ | 21 | 25 | 27 | 33 | 39 | 45 | 63 | 75 | 81 |
|---|---|---|---|---|---|---|---|---|---|
| this work | 64 | 39 | 68 | 104 | 140 | 245 | 407 | 561 | 504 |
| published | 64 | 39 | 68 | 104 | 140 | 245 | 407 | 561 | 504 |

The corresponding numbers of stable types are 412, 368, 565, 990, 1,582, 2,558, 6,508, 10,361 and 12,544. A second hypothesis was tested and refuted: keeping only coordinates coprime to $m$ gives 58, 220, 165 and 220, which the census does not support.

`notes/literature-census.py` is an independent implementation: depth-first enumeration of sorted six-tuples, no `itertools`, no call into any counting module of the repository.

## 8 A conditional reduction

If the following three hold, the Hodge conjecture holds for $X^n_m$:

- **H1** (quoted) $H^n_{\mathrm{prim}}=\bigoplus_\alpha V(\alpha)$, with dimensions given by Shioda's theorem;
- **H2** (the gap) for every middle-page $\alpha$ there is a CM abelian variety $A_\alpha$ and an algebraic cycle on $X\times A_\alpha$ realising $\varphi:H^{2p}(A_\alpha)\to H^{2p}(X)$ and $\psi$ backwards with $\varphi\circ\psi=\mathrm{id}$ on $V(\alpha)$;
- **H3** (quoted) the Hodge conjecture for CM abelian varieties (Deligne 1982).

Five steps: a Lefschetz reduction, the H1 splitting, transport of H2 to $A_\alpha$, replacement of the classes by algebraic ones via H3, and pullback with summation.

H2 is the only gap, and it is stronger than the conclusion: that rules out circularity, but it is nowhere near proved here. The literature leads are Shioda 1979 and Ran 1981; neither original was read for this package, so both are marked unverified.

## 9 Errors, fabricated numbers and retractions

1. **False green lights.** Early acceptance commands were written as `powershell -Command "...; python x.py; exit $LASTEXITCODE"`. With the wrong working directory Python reports "file not found", `$LASTEXITCODE` is `$null`, and `exit $null` returns 0, so the check passed. Fix: `Set-Location` first, then `if ($LASTEXITCODE -ne 0) { exit 1 }`.
2. **A fabricated value.** A shortcut testing only half the units was applied to off-middle pages, producing `dim_Q` for $k=1,2,4$. Those numbers were false: the condition $\sum\lfloor u a_i/m\rfloor=\text{page}\cdot(u-1)$ coincides with the criterion only on the middle page. Fix: `sheet-scope.py` tests every unit on the off-middle pages; all 1 and 477 candidates die.
3. **A claim without a source.** An earlier README said $X^4_{44}$ had been proved by Kang. No such reference could be located; the claim is retracted and replaced by "odd $m\le199$ proved; even degree not found".
4. **A misread column.** Section 7. Lesson: when a comparison fails, suspect the labelling before the algorithm.
5. **A logical gap.** The first draft of Proposition 1 argued that a Galois-fixed vector is rational. That step does not hold for the Betti $\mathbb{Q}$-structure: the $\mathbb{Q}$-form is not the fixed locus. Fix: Proposition 1 was cut down to the combinatorial statement, and the dimension equality is attributed to Shioda.
6. **String corruption in the tooling.** Running `$c=[IO.File]::ReadAllText(); $c.Replace(...); [IO.File]::WriteAllText(...)` through the Windows MCP shell printed `replaced; length=0` and exited 1, leaving the file untouched: the string was mangled in transit. Fix: patch files with a Python script using `io.open(..., encoding="utf-8", newline="")`.
7. **Quotes swallowed by the acceptance channel.** Passing `python -c "..."` to acceptance produced "string is missing the terminator". Fix: put the check in a `.py` file and call that.
8. **Escapes and encodings.** `\mathbb` or `\xi` inside ordinary Python triple quotes raises a `unicodeescape` error; use `r"""`. Writing Chinese with `-Encoding ascii` turns it into question marks; use `UTF8Encoding($false)`.
9. **Console versus file.** Chinese printed to the console is mojibake caused by the code page, while the file is valid UTF-8. Verify text by reading files, never by looking at the terminal.

## 10 What remains open

- **H2 is unverified in the literature**: neither Shioda 1979 nor Ran 1981 was read.
- **No external anchor for $n=6$**: only internal checks; Aoki's criterion does not apply and Jumagulov covers only $n=4$.
- **The even-degree fourfold case is unverified**: the companion paper was not read.
- **$\dim_{\mathbb Q}=\#B$ is quoted**, not proved here.
- Next: read H2's sources, or align the $n=6$ counts with the type definitions of the Klein hypersurface paper (arXiv:2611.29763).

## 11 Reproducing

```
python notes/hodge-number.py n4
python notes/hodge-number.py n6
python notes/diamond44.py
python notes/ordered-check.py
python notes/x44-6-checks.py
python notes/sheet-scope.py
python notes/literature-census.py 21 25 27 33 39 45 63
lean lean/HodgeSheet.lean
python notes/verify-pdf.py
```

| file | role |
|---|---|
| `paper-zh.pdf`, `paper-en.pdf` | result papers (6 pages each) |
| `report-zh.pdf`, `report-en.pdf` | this record |
| `notes/hodge-number.py` | the two counting implementations |
| `notes/ordered-check.py`, `notes/x44-6-checks.py`, `notes/sheet-scope.py` | independent checks |
| `lean/HodgeSheet.lean` | formalised domain lemma |
| `notes/literature-census.py`, `notes/jumagulov-table11.tsv` | census comparison |
| `notes/verify-*.py` | structural checks |
| `notes/md2pdf.py` | Markdown to PDF toolchain |

## Appendix: conventions

Throughout, $\dim_{\mathbb C}$ is the total dimension of character spaces on a given page, and $\dim_{\mathbb Q}$ is the dimension of primitive Hodge classes satisfying the orbit criterion. The two share a meaning only on the middle page; no $\dim_{\mathbb Q}$ is reported off it. On p.58 of the thesis, $400=20+180+180+20$ is a $\dim_{\mathbb Q}$, while the corresponding $\dim_{\mathbb C}$ is 580; both numbers appear in this report, and they are not interchangeable.
