# 条件证明：Fermat 超曲面 $X_m^n$ 上的霍奇猜想（唯一缺口 H2）

日期：2026-11-28。状态：**条件证明**（conditional proof）。结论依赖三条假设，逐条标注了核实状态。这不是霍奇猜想的证明。

---

## 0. 结论

设 $n=2p\ge 2$，$m\ge 3$，$X=X_m^n\subset\mathbb{P}^{n+1}$ 为 Fermat 超曲面 $\sum_{i=0}^{n+1} x_i^m=0$。若下列 H1、H2、H3 成立，则 $X$ 上每个有理 Hodge 类都是代数类的 $\mathbb{Q}$-线性组合，即 $\mathrm{HC}(X)$ 成立。

对 $X_{44}^6$（$n=6$，$p=3$）：$\dim_\mathbb{Q}\mathrm{Hdg}^{3,3}_{\mathrm{prim}}=822{,}935{,}947$，条件地，这些类全部代数。

---

## 1. 三条假设及其状态

### H1（Shioda 分解与 Hodge 页判定）— 引用 + 局部机器核验

$$H^n(X_m^n,\mathbb{Q})_{\mathrm{prim}}=\bigoplus_{\alpha\in B_m^n}V(\alpha),\qquad
\bigl(H^{p,p}\cap H^n_{\mathrm{prim}}(X_m^n,\mathbb{Q})\bigr)\otimes\mathbb{C}
=\bigoplus_{\alpha\in B_m^n,\ \mathrm{wt}(\alpha)=p+1}V(\alpha)\otimes\mathbb{C}.$$

这里 $B_m^n$ 是非零指数向量 $a\in(\mathbb{Z}/m)^{n+2}$（$a_i\ne0$，$\sum a_i\equiv0$）在 $(\mathbb{Z}/m)^\times$ 作用下的等价类，$\mathrm{wt}(\alpha)=\sum a_i/m$，$V(\alpha)$ 是不可约 $\mathbb{Q}$-表示，维数等于轨道大小。

- 出处：USM 学位论文（Shioda 路线）p.53 Teorema 2.1.4，$n=2p$ 情形。**引用，未重证。**
- 本工作区的独立核验：$X_{44}^6$ 的 $\mathrm{wt}=4$ 稳定类型 29,610 个，维数和 822,935,947（`notes/hodge-number.py n6`，`notes/x44-6-checks.py`：全 20 个单位复查 + Galois 封闭）；「只有中间页能承载」已在 Lean 中机器证明（`lean/HodgeSheet.lean` 的 `tuple_forced_middle`）。
- 注意：核验的是**计数与页判定**，不是分解本身。

### H2（CM 对应）— 唯一缺口，未核

对每个 $\mathrm{wt}(\alpha)=p+1$ 的 $\alpha$，存在 CM 型阿贝尔簇 $A_\alpha$ 以及 $X\times A_\alpha$ 上的代数圈 $Z_\alpha,Z'_\alpha$，使得诱导映射
$$\varphi_\alpha:H^{2p}(A_\alpha)\to H^{2p}(X),\qquad \psi_\alpha:H^{2p}(X)\to H^{2p}(A_\alpha)$$
满足 $\varphi_\alpha\circ\psi_\alpha=\mathrm{id}$ 在 $V(\alpha)$ 上成立（即 $V(\alpha)$ 是代数对应意义下的直和项）。

- **状态：未核实。这是全部缺口的所在。**
- 为什么不能弱化成「$V(\alpha)$ 是 $H^{2p}(A_\alpha)$ 的 Hodge 子结构直和项」：那样只能把 $A_\alpha$ 上的类搬成 $X$ 上的类，搬不回来；必须要求投影算子是代数圈诱导的。
- 文献线索（**本工作区未核原文**）：Shioda, *The Hodge conjecture for Fermat varieties*, Math. Ann. 245 (1979)；Ran, *Cycles on Fermat hypersurfaces*, Compositio Math. 42 (1981)。若其中一条对 $n=6$ 已成立，则本文的条件定理对该情形变成无条件定理。

### H3（CM 阿贝尔簇上的霍奇猜想）— 经典，引用

CM 型阿贝尔簇上每个 Hodge 类都是代数类的 $\mathbb{Q}$-线性组合。

- 出处：Shimura–Taniyama（CM 椭圆曲线乘积）；Deligne, *Hodge cycles on abelian varieties*（1982）证明阿贝尔簇上的 Hodge 圈是绝对 Hodge，CM 情形的 Mumford–Tate 群是环面，Hodge 类由除子类与自同态生成。
- **状态：引用经典结果，未核原文。**

---

## 2. 证明

**第 1 步（Lefschetz 归约到原始中间次数）。** 硬 Lefschetz 给出
$$H^{2p}(X)=\bigoplus_{j=0}^{p}h^j\smile H^{2p-2j}_{\mathrm{prim}}(X),\qquad h=c_1(\mathcal{O}(1)).$$
$h$ 是 $(1,1)$ 类，故 $\xi\in H^{2p}(X)\cap H^{p,p}$ 分解为 $\sum_j h^j\smile\xi_j$，其中 $\xi_j\in H^{2p-2j}_{\mathrm{prim}}\cap H^{p-j,p-j}$。$h^j$ 是代数类（超平面的 $j$ 次幂），故只需证每个 $\xi_j$ 代数；对 $p-j<p$ 归纳，最终只需处理 $j=0$，即 $\xi\in H^{p,p}_{\mathrm{prim}}$。

**第 2 步（H1 分解）。** 由 H1，$\xi\otimes1=\sum_{\alpha\in B}\xi_\alpha$，$\xi_\alpha\in V(\alpha)\otimes\mathbb{C}$，$B=\{\alpha:\mathrm{wt}(\alpha)=p+1\}$。因 $V(\alpha)$ 是 $\mathbb{Q}$ 上不可约的 Galois 模且 $\xi$ 有理，$\xi_\alpha\in V(\alpha)_{\mathbb{Q}}$（有理性迫使各分量落在同一 $\mathbb{Q}$-结构中）。

**第 3 步（H2 搬到 $A_\alpha$）。** 固定 $\alpha$。令 $\eta_\alpha:=\psi_\alpha(\xi_\alpha)\in H^{2p}(A_\alpha,\mathbb{Q})$。代数对应诱导的映射是 Hodge 结构的态射（保持次数 $2p$），故 $\eta_\alpha$ 是 $A_\alpha$ 上的 Hodge 类：$\eta_\alpha\in H^{p,p}(A_\alpha)$。

**第 4 步（H3 在 $A_\alpha$ 上取代数代表）。** 由 H3，存在代数圈 $W_1,\dots,W_r\subset A_\alpha$ 与 $q_i\in\mathbb{Q}$，使 $[\eta_\alpha]=\sum_i q_i[W_i]$ 在 $H^{2p}(A_\alpha)$ 中成立。

**第 5 步（拉回并求和）。** 由 H2 的 $\varphi_\alpha\psi_\alpha=\mathrm{id}$ 于 $V(\alpha)$：
$$\xi_\alpha=\varphi_\alpha(\eta_\alpha)=\sum_i q_i\,\varphi_\alpha([W_i])=\sum_i q_i\,[(Z_\alpha)_*(W_i)],$$
右端是 $X$ 上代数类的有理组合（$(Z_\alpha)_*(W_i)$ 是 $X$ 上的代数圈，对应推前）。对 $\alpha$ 求和得 $\xi=\sum_\alpha\xi_\alpha$ 代数。$\square$

**用到但没有展开的两点**（对应理论的标准事实，不属于本文的假设）：
(i) 代数对应诱导上同调映射，且与 Hodge 结构相容（Hodge 分解的自然性）；
(ii) 对应推前把代数圈送到代数圈（投影公式）。

---

## 3. 与具体数字的连接（$X_{44}^6$）

| 量 | 值 | 来源 |
|---|---|---|
| 中间页稳定类型数 $\lvert B\rvert$ | 29,610 | `notes/x44-6-checks.py`（全 20 单位复查） |
| $\dim_\mathbb{Q}\mathrm{Hdg}^{3,3}_{\mathrm{prim}}$ | 822,935,947 | `notes/hodge-number.py n6`（exact 与 scan 一致） |
| $h^{3,3}_{\mathrm{prim}}$ | 130,333,031,003 | `notes/diamond44.py` |
| 全 primitive 中间上同调 | 265,640,915,401 | 同上（两条独立求和） |

条件定理把这些数字从「计数」变成「在 H1–H3 下的代数性」；H2 一旦对 $n=6$ 成立，822,935,947 个数就全部是代数类的维数。

---

## 4. H2 的三种形态（为什么选中间那条）

| 形态 | 陈述 | 是否够用 |
|---|---|---|
| 弱 | $V(\alpha)$ 与 $H^{2p}(A_\alpha)$ 的某个 Hodge 子结构同构 | **不够**：无法把代数类搬回 $X$ |
| 中（本文采用） | 存在代数圈 $Z_\alpha,Z'_\alpha$，$\varphi_\alpha\psi_\alpha=\mathrm{id}$ 于 $V(\alpha)$ | 够用 |
| 强 | $V(\alpha)$ 由 Fermat 曲线 $H^1$ 的张量幂经代数对应实现（Shioda 构造） | 强 ⟹ 中，但更难核 |

弱形态不够的理由：Hodge 子结构同构只保证两边 Hodge 理论同构，不保证 $X$ 侧的投影是代数圈；而第 5 步必须用 $\varphi_\alpha\psi_\alpha=\mathrm{id}$ 才能把 $A_\alpha$ 上的类搬回 $X$。

---

## 4.5 H2 是不是把结论塞进了假设？

值得正面回答，因为这是这类条件证明最常见的失真方式。

- H2 说的是 **$X$ 与 $A_\alpha$ 之间存在代数对应、且投影算子是代数圈**；它一个字都没提「$X$ 上的 Hodge 类代数」。结论要靠第 3–5 步的三次搬运才能得到。
- 但 H2 确实**强于**结论：它要求动机层面的实现，而 HC 只要求类可实现。知道 HC($X$) 推不出 H2。
- 一致的检验：对 $n=4$（$X_m^4$ 的 HC 已知），H2 必须成立，否则本文推导会与已知结果矛盾。这是后验的一致性检查，不构成对 H2 的证据。

换句话说，H2 是这条路线上真正几何的输入；本文把「几何输入」与「形式推导」清楚地分开了，没有把后者伪装成前者。

---

## 5. 诚实边界

1. **这不是霍奇猜想的证明。** 它是「若 H2 成立则 HC 成立」的推导，H2 本身未核。
2. H1 是引用；H3 是引用；三条假设中只有 H1 的计数部分在本工作区被独立复算并形式化。
3. 本工作区此前把 $X_{44}^6$ 称作「开放情形」，依据只是 USM 论文只处理了 $X_5^4$；**六维情形是否已被 Shioda 1979 / Ran 1981 覆盖，未核实**。若已覆盖，本文的 H2 就是已知定理，条件定理在该情形退化为无条件定理。
4. 条件定理不给出代数圈的具体构造，只给出存在性与维数。

---

## 6. 复现

```
cd notes && python hodge-number.py n6      # 822,935,947（exact 与 scan 两条路线）
cd notes && python x44-6-checks.py         # 29,610 类型 × 20 单位复查 + 封闭
cd notes && python diamond44.py            # 中间 Hodge 菱形
cd lean  && .\toolchain\lean-4.36.0-windows\bin\lean.exe HodgeSheet.lean   # 只有中间页（机器证明）
```

## 更新（2026-11-28）：H3 的新出处

`openai/math` 仓库的《The rational Hodge conjecture for CM abelian varieties》（OpenAI，2026-10-06）主定理即：复 CM 阿贝尔簇上每个有理 Hodge 类都是代数类类的有理线性组合。H3 现可指向此文（原先指向 Deligne 1982）。该文证明未核，只用陈述。

同时注意：强形式的 H2（逐 α 直接和项）若对所有 (m,n) 成立，会立刻给出所有 Fermat 超曲面的 HC，而偶数度四维簇尚未闭合（Jumagulov 附录 D 交给 companion，偶数区到 250 度仍有 40 个存活轨道）。故 H2 不能靠一般原理补上。详见 [cm-theorem-2026.md](cm-theorem-2026.md)。
