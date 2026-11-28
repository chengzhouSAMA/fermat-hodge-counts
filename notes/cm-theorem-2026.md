# CM 阿贝尔簇的 Hodge 猜想（2026 预印本）与本仓 H1/H2/H3 的对接

日期：2026-11-28。本文件只记录可核实的东西，以及由它推出来的一条逻辑结论。

## 1 读到的是什么

来源：GitHub 仓库 `openai/math`，目录 `preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/`；LaTeX 源在同目录 `build/sections/01–07`，PDF 427,045 字节。标题《The rational Hodge conjecture for CM abelian varieties》，署名 OpenAI，日期 2026-10-06（前一版 2026-09-30）。

摘要逐字：

> We prove the rational Hodge conjecture for complex abelian varieties with complex multiplication: every rational Hodge class on such a variety is a rational linear combination of algebraic cycle classes. As consequences, we obtain the generalized Hodge conjecture for CM abelian varieties, the Tate conjecture for abelian varieties over finite fields, and the Hodge standard conjecture for abelian varieties in arbitrary characteristic.

章节：`02-tensors`、`03-surface`、`04-theta`、`05a-moduli`、`05b-frobenius`、`05b-satake-frobenius`、`05c-cm-types`、`06-assembly`、`07-consequences`。主定理依赖一个 switch 定理（`thm:switch`），收尾在 `06-assembly`：theta 构造给出非零周期 → 有限族抽取把 one-form 类放进 CM 模的有理像里 → 在同一个射影曲面上用曲面判据把 switch 类变成代数类。

同仓库相邻条目：`Weil-classes-and-Hodge-classes-on-abelian-powers`（2026-10-06）；`The-rational-Hodge-conjecture-for-products-of-K3-surfaces` 已于 2026-10-06 撤稿，撤稿声明原文为「The proof relies on an adaptation of the flawed stabilization-trace construction in [Algebraicity of Weil classes on split abelian eightfolds]… This withdrawal concerns the proof; it does not assert that the mathematical statement is false.」

**未核**：本文件没有独立核验该预印本的证明。它是十余万字符的 theta 论证，远超本轮可检查的范围。这里只使用它的**陈述**。

## 2 对 H1 / H2 / H3 的影响

本仓的条件证明写的是：若 H1+H2+H3 则 HC(X^n_m) 成立。

- **H1**（Shioda 分解）：不变。定理引用 + 本仓维数复算 + Lean 的「只有中间页」。
- **H3**（CM 阿贝尔簇的 HC）：由「引用 Deligne 1982」升级为「引用该 2026 预印本的主定理」。只要该文站得住，H3 就是定理，不再是缺口。
- **H2**（每个中间页的 V(α) 是某个 CM 阿贝尔簇 H^{2p} 的直和项，且由代数对应实现）：仍是唯一缺口。

## 3 一条逻辑结论：强形式的 H2 太强

如果 H2 对**所有** (m,n) 成立，那么由 H1（分解）+ H2（搬到 CM 阿贝尔簇）+ H3（该文主定理）立刻得到：HC 对**所有** Fermat 超曲面 X^n_m 成立。

但偶数度四维簇在他们自己的框架里并未闭合：Jumagulov（arXiv:2608.18134）附录 D 明确把偶数度交给 companion paper，并报告偶数区到 250 度仍有 40 个 primitive 轨道存活（首个 m=50）。也就是说，偶数度四维簇的 Hodge 类**至今没有被逐类构造出来**。

两件事只能有一件为真：

1. 强形式的 H2 在偶数度上失败——那么它就不是一个「待补的引理」，而是本仓条件证明里最硬的那块石头；
2. 或者那篇 companion paper 已经完成了这件事而本仓没有读到。

无论哪一种，结论都一样：**H2 不可能靠「一般原理」补上**。这不是悲观，而是排除了一整类捷径——把 HC 归约到 CM 阿贝尔簇之后，剩下的必须是逐情形的代数构造（这正是 1990 年代以来 Fermat 情形一直靠显式闭合法推进的原因）。

把 H2 减弱成「V(α) 是某个 CM 阿贝尔簇的商，且投影由代数对应给出」并不解决问题：那与「V(α) 上的 Hodge 类是代数的」等价，等于把结论装进假设。

## 4 数值旁证（可复跑）

`notes/level-n4.py`（level = 稳定类型中不同取值的个数）：

| m | 稳定轨道 | dim_Q | level 1 | level 2 | level ≤2 占比 |
|---|---|---|---|---|---|
| 5 | 4 | 400 | — | 2 个 / 40 维 | 10.000% |
| 7 | 10 | 1,860 | — | 3 个 / 60 维 | 3.226% |
| 44 | 3,164 | 1,843,141 | 1 个 / 1 维 | 21 个 / 420 维 | 0.0228% |

含义（2026-11-28 更正）：如果只用「两个 Fermat 曲线的乘积」这类低维源来搬类，m=44 时最多覆盖 421 维，占 0.023%；六维是 1,471 / 822,935,947。但这只否证「一两条曲线」的弱版本。`notes/h2-check.py` 另算了一个上界：p 条曲线的乘积承载的字符 level ≤ 3p，n=4 时 3p=6、n=6 时 3p=9，两维都覆盖 100% 的稳定类型。所以 level 统计不能否证一般曲线乘积构造；真正的障碍在对应本身的算术（Jacobi 和、Frobenius 特征值），不在 level。台账见 [h2-ledger.md](h2-ledger.md)。

## 5 仍然欠什么

1. H2 的构造或反例（核心）。
2. 该 2026 预印本的证明未核；只用了陈述。
3. Shioda 1979、Ran 1981 原文仍未读，H2 的文献线索仍是「未核实」。
4. 偶数度四维簇的 companion paper 未读。
