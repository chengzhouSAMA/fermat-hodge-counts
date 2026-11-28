# 费马超曲面原始霍奇类的精确计数：$X^{4}_{44}$、$X^{6}_{44}$ 与判据适用域的机器验证

**Exact counts of primitive Hodge classes on Fermat hypersurfaces: $X^4_{44}$, $X^6_{44}$, and a machine-checked domain lemma**

作者：本工作由 AI 研究助理在用户指导下完成。全部计算、检查脚本与形式化证明见随附仓库，可按文末命令复现。

---

## 摘要

费马超曲面 $X^n_m\subset\mathbb{P}^{n+1}$ 的原始上同调按特征标分解为若干一维特征空间，一个特征空间承载多少有理霍奇类，取决于它在单位群作用下的整条轨道是否停在霍奇页内。本文把这条"轨道判据"写成命题并给出证明，然后据此精确计数：$n=4$ 时 $X^4_{44}$ 的原始 $(2,2)$ 类为 $1\,843\,141$ 维，$n=6$ 时 $X^6_{44}$ 的原始 $(3,3)$ 类为 $822\,935\,947$ 维，而 $(3,3)$ 页上的特征空间总数为 $130\,333\,031\,003$。计数由两套不共享代码的实现互校，再用绕过类型归并的直接枚举复核。判据的适用域——只有中间页能承载不变类——此前是经验观察，现给出证明并在 Lean 4 中机器检查（六条定理，无 `sorry`）。作为外部核对，我们用独立实现重算了已发表 census 的九个 level，Galois 轨道数逐位吻合。最后给出条件性归约：若每个中间页特征空间都可实现为某 CM 型阿贝尔簇的代数圈，则霍奇猜想对这些费马超曲面成立。本文**不**证明霍奇猜想。

## 1 问题

霍奇猜想断言光滑复射影簇上每个有理 $(p,p)$ 类都是代数圈的类。对费马超曲面 $X^n_m$，猜想只在部分次数有结论：奇数次数 $m\le199$ 的四维簇已有计算机辅助证明 [3]，$m\le20$ 与素数次数更早被处理 [5]，四次与五次四维簇另有格算法验证 [6]。这些证明都建立在同一件事上——上同调是显式已知的。

取 $n=2p$，$N=n+2$。原始上同调由特征标 $\alpha=(a_1,\dots,a_N)$，$a_i\in\mathbb{Z}/m\setminus\{0\}$，$\sum_i a_i\equiv0\pmod m$，参数化：

$$H^n_{\mathrm{prim}}(X^n_m,\mathbb{C})=\bigoplus_{\alpha}V(\alpha),\qquad \dim V(\alpha)=1 .$$

$\omega_\alpha$ 的霍奇型是 $(k-1,\,n+1-k)$，其中 $k=\frac{1}{m}\sum_i a_i\in\{1,\dots,n+1\}$ [1]。落在中间页 $(p,p)$ 等价于 $k=p+1$。

剩下的是"哪些特征空间给出有理类"。$\mathbb{Q}$-结构不尊重上面的直和，答案取决于伽罗瓦作用如何置换这些一维空间。第 2 节把这一点写成可执行的判据并证明，第 3 节说明判据只在中间页有意义。

## 2 轨道判据

记 $U=(\mathbb{Z}/m)^\times$，$t\in U$ 通过 $\sigma_t\omega_\alpha=\lambda_t(\alpha)\,\omega_{t\alpha}$ 作用，$\lambda_t(\alpha)\ne0$。定义

$$S_t(\alpha)=\sum_{i=1}^{N}\left\lfloor\frac{t\,a_i}{m}\right\rfloor .$$

$S_1(\alpha)=0$；一般 $t$ 之下，$\sigma_t\omega_\alpha$ 的权是 $tk-S_t(\alpha)$，于是

$$t\alpha\ \text{与}\ \alpha\ \text{同页}\iff S_t(\alpha)=k(t-1).$$

**命题 1.** 令 $B^n_m=\{\alpha:\ S_t(\alpha)=k(t-1)\ \ \forall t\in U\}$。则 $\alpha\in B^n_m$ 当且仅当整条轨道 $\{t\alpha:t\in U\}$ 都停在 $\alpha$ 所在的页内。等价地，$B^n_m$ 是若干条 $U$-轨道的并，且

$$\#B^n_m=\sum_{\mathcal{O}\ \text{稳定}}|\mathcal{O}| .$$

证明。$t\alpha$ 的权为 $tk-S_t(\alpha)$，它等于 $k$ 当且仅当 $S_t(\alpha)=k(t-1)$，这正是同页条件。对每个 $t$ 逐点应用，得第一个断言；$B^n_m$ 既为轨道之并，其基数即各条稳定轨道大小之和。$\square$

这里"权"是霍奇型的指标：$\omega_\alpha$ 的型为 $(k-1,\,n+1-k)$，$k=\frac1m\sum_i a_i$。$B^n_m$ 与 Shioda 定理 [1] 中的集合相同；该定理的内容是 $\dim_{\mathbb Q}\mathrm{Hdg}^{p,p}_{\mathrm{prim}}(X^n_m)=\#B^n_m$，本文引用它而不重证，第 7 节说明这一边界。

与文献写法对照：记 $|t\cdot\alpha|=\sum_i\langle t a_i/m\rangle$（$\langle\cdot\rangle$ 为到最近整数的距离），则 $S_t(\alpha)=k(t-1)\iff|t\cdot\alpha|=p+1$。文献 [4] 用的是后者，两者逐字等价。

命题 1 的用处是把"数有理类"换成"数满足一组取整方程的特征标"，而每个特征标可以单独检验。维数是稳定轨道的**大小之和**，不是轨道条数；在 $X^4_5$ 上这两个数分别是 $400$ 与 $4$。

## 3 适用域

判据里的 $k$ 是特征标自身的权。若把同一个公式套到"不是自己所在页"的情形，会算出非零的数，但那些不是霍奇类。取 $u=m-1\in U$，则 $\lfloor(m-1)a_i/m\rfloor=a_i-1$，于是

$$S_{m-1}(\alpha)=km-N .$$

**引理 2.** 设 $2\le m$，$a_i\in\{1,\dots,m-1\}$，$\sum_i a_i=km$。若判据在 $t=m-1$ 处成立，即 $S_{m-1}(\alpha)=k(m-2)$，则 $2k=N$。

证明。$km-N=k(m-2)$ 即 $N=2k$。$\square$

引理 2 的含义：$t=m-1$ 对应 $\alpha\mapsto-\alpha$，其权为 $km-N$；要求它与 $k$ 相同，就只剩 $N=2k$ 一种可能。换句话说，凡是能通过全部单位元检验的特征标，其 $k$ 必为 $N/2=p+1$——判据自动落在中间页。反向的验证同样必要：权为 $k$ 的特征标在 $t=m-1$ 处是否恰好通过，取决于是否 $N=2k$，不取决于具体坐标分布。

引理 2 有一个必须写明的附带条件：$N\le km$。否则叙述中的减法会退化，$m=2,k=1,N=5$ 时两边同为 $0$，而 $2k\ne N$。几何上 $N\le km$ 恒成立，因为每个坐标至少为 $1$，$k\ge1$。

引理 2 与它依赖的取整恒等式已在 `lean/HodgeSheet.lean` 中机器检查（Lean 4.36.0，`exit 0`，六条定理，无 `sorry`，`#print axioms` 只列出 `propext` 与 `Quot.sound`）：

- `floor_last_unit`：$((m-1)a)/m=a-1$（$1\le a\le m$）；
- `sum_floor_add`、`sum_floor_sub`：逐坐标求和后的整式；
- `sheet_iff`：$km-N=k(m-2)\iff 2k=N$（带 $N\le km$）；
- `only_middle_sheet`：$km-(n+2)=k(m-2)\iff 2k=n+2$；
- `tuple_forced_middle`：元素全在 $[1,m-1]$、和为 $km$ 的元组，若其 $\lfloor(m-1)a_i/m\rfloor$ 之和为 $k(m-2)$，则 $2k=$ 元组长度。

这几条说的都是"非中间页的幸存者只能来自判据的误用"，与猜想无关。

## 4 计数结果

计数分两步：先按 $S_t(\alpha)=k(t-1)$ 筛特征标，再按命题 1 把每个稳定轨道的轨道大小加起来。表 1、表 2 的 `dim_C` 是不加稳定条件的同和计数（即 $h^{2p}_{prim}$ 里对应页的总维数），`dim_Q` 是按命题 1 得到的维数。

**表 1｜$X^4_m$ 的原始 $(2,2)$ 类**

| $m$ | 稳定轨道数 | dim_C | dim_Q（原始） | 加 $\Pi^2$ |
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

四行可与印刷数字对照：$m=5$ 的 $400$ 与 p.58 的 $20+180+180+20=400$ 逐位相同 [8]；$m=3$ 的 $21$ 等于 $\rho(X^4_3)$；$m=4$ 的 $142$ 与 $m=6$ 的 $1\,752$ 等于相应簇的 $h^{2,2}$（这两个次数下 $\varphi(m)=2$，复共轭把中间页映到自身，故全部 $(2,2)$ 类都有理）。

**表 2｜$X^6_m$ 的原始 $(3,3)$ 类**

| $m$ | 类型数 | 稳定轨道数 | dim_C | dim_Q（原始） |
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

$X^6_3$ 可以手算：和 $=4m=12$，每坐标在 $[1,2]$，故只能是四个 $1$ 与四个 $2$，轨道大小 $\binom{8}{4}=70$，脚本给出 $70$。$m\le6$ 时单位群只有 $\{\pm1\}$，$-1$ 保页，于是 $dim_Q=dim_C$——表 1 与表 2 的前四行都符合。

$X^6_{44}$ 的中间霍奇菱形（原始部分）：

| 型 $(p,q)$ | 维数 |
|---|---|
| $(0,6)$、$(6,0)$ | 32,224,114 |
| $(1,5)$、$(5,1)$ | 5,536,791,413 |
| $(2,4)$、$(4,2)$ | 62,084,926,672 |
| $(3,3)$ | 130,333,031,003 |
| 合计 | 265,640,915,401 |

三条校验：按 $k$ 分组的合计与 $\#\{\alpha:\sum a_i\equiv0 \pmod{44}\}$ 的残差动态规划逐位相同；$h^{0,6}=\binom{43}{7}=32\,224\,114$ 与 Griffiths 闭式一致；$k\leftrightarrow n+2-k$ 对称成立。

## 5 外部核对

已发表 census [3] 逐次数列出轨道数。第一次比对时我们把它读成"稳定类型数"，九行全错。逐项核对后确认：该列是稳定类型在 $(\mathbb{Z}/m)^\times$ 下的**轨道数**。按此口径用独立实现（`notes/literature-census.py`：深度优先枚举升序六元组，不消去、不调用仓库里的任何计数模块）重算：

**表 3｜与 [3] 表 11 的逐位比对**

| $m$ | 21 | 25 | 27 | 33 | 39 | 45 | 63 | 75 | 81 |
|---|---|---|---|---|---|---|---|---|---|
| 本文 | 64 | 39 | 68 | 104 | 140 | 245 | 407 | 561 | 504 |
| 文献 [3] | 64 | 39 | 68 | 104 | 140 | 245 | 407 | 561 | 504 |

九个 level 全部相等。顺带否证了一个看似自然的读法：只数"与 $m$ 互素的坐标构成的类型"会得到 $58,220,165,220$，与文献不符。

## 6 条件性归约

把命题 1 与一个实现机制放在一起，可以得到一条从计数到猜想的路径。设

- **H1**（已证）$H^n_{\mathrm{prim}}=\bigoplus V(\alpha)$，维数由 Shioda 定理给出，其组合形式正是命题 1；
- **H2**（唯一缺口）对每个中间页特征标 $\alpha$，存在 CM 型阿贝尔簇 $A_\alpha$ 与 $X\times A_\alpha$ 上的代数圈 $\Gamma_\alpha$，使推前映射 $(\Gamma_\alpha)_*:H^{2p}(A_\alpha)\to H^{2p}(X)$ 在 $V(\alpha)$ 上为同构，像恰为 $V(\alpha)$；
- **H3**（经典）CM 型阿贝尔簇上的霍奇猜想成立 [2]。

若 H2 成立，则霍奇猜想对 $X^n_m$ 成立：对每个 $\alpha$ 用 H3 在 $A_\alpha$ 上取代代表 $Z_\alpha$，$(\Gamma_\alpha)_*Z_\alpha$ 是 $X$ 上的代数类且落在 $V(\alpha)$ 中；由 H1 分解，全部有理 $(p,p)$ 类都是这些类的和。$V(\alpha)$ 一维，故事实上只需一个非零类。

H2 不是把结论塞进假设。它是关于"每个特征空间是不是某 CM 阿贝尔簇的直和项"的模结构陈述，可以逐个 $\alpha$ 单独检验；而猜想要求的是对所有有理类同时成立。$n=4$、奇数 $m\le199$ 的已证情形可作为 H2 在低维的一致性检验，但它不是 H2 的证明，本文也没有给出 H2。

## 7 边界

三点必须分开说。

第一，本文的计数以 Shioda 分解定理为输入。命题 1 给出的是分解之后"哪些特征空间贡献有理类"的证明，定理本身没有被重新证明。$n=4$ 时我们用的定理陈述与 p.58 的印刷数字一致；$n=6$ 时没有可对照的印刷数字，判据形式是从 $n=4$ 沿同一定理陈述外推的。

第二，$n=4$ 的计数机制有九级文献比对；$n=6$ 没有。表 2 与表 1 用同一判据、同一套代码，但缺少外部数据点。

第三，霍奇猜想本身没有证明。$X^6_{44}$ 的猜想状态在文献中未见结论：Aoki 判据（$m=4$、$m$ 素数、或 $\gcd(m,(n+1)!)=1$）在 $m=44,n=6$ 处不适用，因为 $\gcd(44,5040)=4$。"该判据不覆盖"不等于"文献未证"。

对 $n=4$ 的偶数次数，我们此前写"已由 Kang 证明"，查无此文，已在仓库中撤回；可引用的现状是奇数次数 $m\le199$ 已由 [3] 证明，偶数度留给其 companion paper，我们未读到。

## 方法

**计数。** `notes/hodge-number.py` 有两条互不调用的实现。`scan` 枚举升序元组，用相邻相等段的长度算轨道大小；`exact` 在重数上做动态规划，用 $\binom{N-k}{c}$ 直接数有序元组，不做逐项枚举。两者在 $m\le12$ 八行与 $m=44$ 上完全一致。

**复核。** `notes/ordered-check.py` 绕过类型归并，直接枚举有序元组并套判据，$m=5,6,7,8$ 与类型路线逐位相同，另检查稳定集合在 $\alpha\mapsto t\alpha$ 下封闭。`notes/x44-6-checks.py` 用全部 $20$ 个单位元重验 $X^6_{44}$ 的 $29\,610$ 个稳定类型。`notes/sheet-scope.py` 检验非中间页：$k=2$ 的 $1$ 个与 $k=3$ 的 $477$ 个候选在全单位检验下全部淘汰，中间页的 $29\,610$ 个全部保留。

**形式化。** `lean/HodgeSheet.lean`，Lean 4.36.0，编译命令与结果：`lean HodgeSheet.lean` → `exit 0`；`#print axioms` 对六条定理只列出 `propext` 与 `Quot.sound`，无 `sorryAx`。

**复现。**

```
python notes/hodge-number.py n4
python notes/hodge-number.py n6
python notes/diamond44.py
python notes/ordered-check.py
python notes/x44-6-checks.py
python notes/literature-census.py 21 25 27 33 39 45 63
lean lean/HodgeSheet.lean
```

## 数据与代码可用性

仓库 `hodge-research` 含全部脚本、Lean 文件、文献抓取记录（`notes/literature-2026-11.md`）与已发表表格的本地副本（`notes/jumagulov-table11.tsv`）。脚本只用 Python 标准库。

## 参考文献

1. Shioda, T. The Hodge conjecture for Fermat varieties. *Math. Ann.* **245**, 175–184 (1979).
2. Deligne, P. Hodge cycles on abelian varieties. In *Hodge Cycles, Motives, and Shimura Varieties*, Lecture Notes in Mathematics **900**, 9–100 (Springer, 1982).
3. Jumagulov, R. The Hodge conjecture for Fermat fourfolds of odd degree at most 199. arXiv:2608.18134 (2026).
4. Pastrana, M. & Villaflor, R. Hodge cycles of Klein hypersurfaces. arXiv:2611.29763 (2026).
5. da Silva, G. Notes on the Hodge conjecture for Fermat varieties. arXiv:2101.04739 (2021).
6. Aljovin, E., Movasati, H. & Villaflor, R. On the Hodge conjecture for Fermat fourfolds of degree 4 and 5. arXiv:1711.02628 (2017).
7. Griffiths, P. A. On the periods of certain rational integrals I, II. *Ann. of Math.* **90**, 460–541 (1969).
8. Teorema 2.1.4 与 p.58 的 $400$：原文摘录见 `notes/x5-thesis-quote.txt`，全文链接见仓库 README。

文献 1、2、7 为经典文献，本包未逐页复核；3–6 于 2026-11-28 在线抓取核实。