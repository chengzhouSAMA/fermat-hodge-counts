# 文献层（2026-11 抓取）

本文件记录本轮**实际抓取**到的 arXiv 源，以及用它们做成的外部核对与由此产生的更正。
抓取方式：Windows PowerShell `Invoke-WebRequest` 直连 arXiv（HTTP 200）；`Scrape` 工具在 duckduckgo 上超时，未使用。

## 1 来源清单

### S1 — arXiv:2608.18134v1
Rifat Jumagulov, *The Hodge conjecture for Fermat fourfolds of odd degree at most 199*, 2026-07-28.

- 对象：$X^4_m$（Fermat 四维簇），**只做奇数 $m \le 199$**。
- 结果：计算机辅助证明。census 覆盖 $21 \le m \le 199$、$m \ne 23$，共 89 个 level，78,299 个轨道代表，剩余未闭合 0。
- 三条闭合法：(i) 两个零和三元组分裂，把类搬成 Fermat 曲线乘积的 $(1,1)$ 类；(ii) 加两对消去后分解为 Aoki 标准六元组 + grade-2 四元组；(iii) $m=33$ 的例外类经 level 66 提升后下降。
- 附录 D 原文要点：**偶数度是另一片地形**，交给 companion paper [5]；并报告偶数区到 250 度仍有 **40 个 primitive 轨道存活**（首个 $m=50$；偶数区“存活 $\Rightarrow 3 \mid m$”失效；偶数 base 层首个存活在 $m=32$）。
- 表 11 每行给出 `m | orb | D | QD | S | * | A' | A'' | rem`。

**覆盖判定**：不覆盖 $m=44$（偶数度，作者明确留给另一篇）；不覆盖 $n=6$。

### S2 — arXiv:2611.29763v1
Mario Pastrana, Roberto Villaflor, *Hodge cycles of Klein hypersurfaces*, 2026-11-22.

- 定义 $\mathfrak{A}^n_m=\{\alpha:\ a_i\ne 0,\ \sum a_i\equiv 0 \pmod m\}$，$\mathfrak{B}^n_m=\{\alpha\in\mathfrak{A}^n_m:\ |t\cdot\alpha|=p+1\ \ \forall t\in(\mathbb{Z}/m)^\times\}$；$\mathfrak{D}\subseteq\mathfrak{C}\subseteq\mathfrak{B}$ 为三种代数圈生成的子空间；HC $\iff \mathfrak{B}=\mathfrak{C}$。
- 这与本包的判据 $\sum_i\lfloor t\,a_i/m\rfloor=p(t-1)$（等价地 $|t\cdot\alpha|=p+1$）**逐字一致**。
- 引用 Aoki 定理（其 [6, Prop. 3.1]）：$\mathfrak{D}^n_m=\mathfrak{B}^n_m \iff m=4$，或 $m$ 为素数，或 $\gcd(m,(n+1)!)=1$。

**覆盖判定**：$m=44,n=6$ 时 $\gcd(44,5040)=4$，$44$ 非素数、非 4，Aoki 判据不适用 $\Longrightarrow$ 不覆盖 $X^6_{44}$。

### S3 — arXiv:2101.04739v2
Genival da Silva, *Notes on the Hodge Conjecture for Fermat Varieties*, 2021-01-12.

- 综述 Fermat 簇的组合/闭合法。据 S1 的引述，其闭合法覆盖 $m\le 20$、$m$ 素数、$m=4$；并报告首个超出两法的 Hodge 类出现在 $m=33$。

### S4 — arXiv:1711.02628v2
Aljovin, Movasati, Villaflor, 2017：对 $m=4,5$ 的 Fermat 四维簇用格算法验证整 Hodge 猜想。

## 2 用文献做的外部核对（九级，逐位吻合）

方法：S1 表 11 的 `orb` 列**不是**稳定多集类型数，而是这些类型在单位群 $(\mathbb{Z}/m)^\times$ 作用下的 Galois 轨道数。
我们用**独立实现**（`notes/literature-census.py`：DFS 枚举升序六元组，不用 `itertools`，不调用 `hodge-number.py`）重算稳定类型数与轨道数，与表 11 比对：

| $m$ | 我们的稳定类型数 | 我们的轨道数 | 论文 `orb` | 判定 |
|---|---|---|---|---|
| 21 | 412 | 64 | 64 | 吻合 |
| 25 | 368 | 39 | 39 | 吻合 |
| 27 | 565 | 68 | 68 | 吻合 |
| 33 | 990 | 104 | 104 | 吻合 |
| 39 | 1,582 | 140 | 140 | 吻合 |
| 45 | 2,558 | 245 | 245 | 吻合 |
| 63 | 6,508 | 407 | 407 | 吻合 |
| 75 | 10,361 | 561 | 561 | 吻合 |
| 81 | 12,544 | 504 | 504 | 吻合 |

- 复现：`python literature-census.py 21 25 27 33 39 45 63`（默认集合）或任意 level 列表；内部若不一致则 `exit 1`。耗时：$m=63$ 2.9 s、$m=75$ 6.5 s、$m=81$ 9.5 s。
- 原始表已落地为 `notes/jumagulov-table11.tsv`（89 行，从 arXiv HTML 解析，表头 `m orb D QD S star Ap rem`）。
- 被否证的假设：曾以为论文只数“与 $m$ 互素的坐标构成的类型”（会得到 21:58、25:220、27:165、33:220），与论文不符；真正的量是单位群轨道数。

这一步把“计数机器在 $n=4$ 上正确”从**本包两条算法的互证**升级为**与已发表 census 的独立比对**，覆盖 9 个此前没有外部锚点的 level。

## 3 由此产生的更正（已同步进 README）

1. 旧稿写“$X^4_{44}$ 不是开放情形（Kang 已证 Fermat 四维簇）”——**本包找不到该文献，撤回**。可引用的现状是：奇数 $m\le 199$ 由 S1 证明；**偶数度（含 $m=44$）在 S1 中明确留给 companion paper，本包未读到 $\Longrightarrow$ 状态未核实**。
2. 旧稿列“Fermat 簇次数 $<65$ 除 $44/51/52$”一类断言——无来源，撤回。
3. $X^6_{44}$：S2 的 Aoki 判据不适用，且未检索到六维结论 $\Longrightarrow$ 只能说“**本包未证**”，不能说“文献未证”。

## 4 仍然欠

- S1 的 companion paper [5]（$n=4$ 偶数度）未读 $\Rightarrow$ $X^4_{44}$ 的猜想状态仍未知。
- Shioda 1979 / Ran 1981 原文未读（条件证明 H2 缺口）。
- $n=6$ 目前**没有任何文献锚点**，只有本包的计算（`hodge-number.py` / `diamond44.py`）。