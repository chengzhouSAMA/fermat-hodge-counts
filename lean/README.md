# Lean 形式化：规格骨架（已编译）

`Hodge.lean` 是一份**规格骨架**，不是霍奇猜想的证明。它在 Lean 4.36.0 下通过类型检查（`exit 0`，0 个 `sorry`），检查的是这份骨架自身的语法与小证明，不是猜想本身。

## 它包含什么

- `SmoothProjectiveVariety`：只保留猜想用到的数据（每阶有理上同调、Hodge 类谓词、代数类谓词、代数类必为 Hodge 类）。
- `HodgeConjectureAt` / `HodgeConjecture`：把猜想写成逐点的蕴涵。
- `Obligation` / `Complete`：把「完全证明」写成「所有义务关闭」。
- `hodgeObligations`：O1–O6 的义务图，其中 O2（构造对应）标为 `pending`。
- `no_complete_proof_yet`：从 O2 仍 `pending` 推出当前义务图不完整。

## `HodgeCounts.lean`：把计数写成定理

与 `Hodge.lean` 不同，这个文件有真实数学内容——它是 `notes/hodge-symmetry.py` 的算法在 Lean 里的独立实现，用 `native_decide` 编译期求值认证：

| 定理 | 内容 | 值 |
|---|---|---|
| `quintic_threefold` | $X_5^3$ 的 $h^{2,1}$ 与类型数 | 101 / 5 |
| `cubic_fourfold` | $X_3^4$ 的 $h^{2,2}_{\mathrm{prim}}$ 与类型数 | 20 / 1 |
| `quintic_fourfold` | $X_5^4$ 的 $h^{2,2}_{\mathrm{prim}}$ 与类型数 | 580 / 8 |
| `x44_h31` | $X_{44}^4$ 的 $h^{3,1}$ 与类型数 | 30,433,809 / 62,104 |
| `x44_h22` | $X_{44}^4$ 的 $h^{2,2}_{\mathrm{prim}}$ 与类型数 | 80,874,529 / 148,718 |
| `orbit_partition` / `orbit_partition_h31` | $\sum_{\text{类型}} |S_6\text{-轨道}| = $ 特征空间总数 | 两处均成立 |

最后两个定理是这次形式化里唯一有点分量的东西：它把「按类型归并再乘轨道大小能还原总数」变成可机检的等式，而不只是 Python 输出里的一句 assert。

首轮全部失败，原因是一个真实的公式错误：`orbitSize` 曾写成 `fact l.length / (l.foldl (fun acc x => acc * fact (countIn x l)) 1)`，对每个元素都乘一次 `fact(count)`，得到 $6^6$ 而不是 $6\cdot6$；改成对去重后的类型求积后，五个值全部与 Python 结果一致。

```
lean HodgeCounts.lean    # exit 0, 10.5 s, 0 sorry
```

## 它不包含什么

复 Hodge 理论、Deligne 上同调、Chow motives、Griffiths 群——Lean core 与 2026 年的 mathlib 都没有这些。因此文件里的 `statement : Prop` 是占位符，数学内容为空。`no_complete_proof_yet` 证明的是「我的义务表里 O2 是 pending」，不是「霍奇猜想未被证明」。

## 编译经过（2026-11-22）

单连接约 100–150 KB/s，直下 615,922,273 字节要一小时。最终用 `fetch-lean.ps1`：把文件切成 74 个 8 MiB 区间，16 路并发从 GitHub 的签名 asset URL 取，池式推进；每批校验字节数，失败重取一次；合并后 615,922,273 字节完全一致。

实测：8 MiB 区间 ×16 的并发聚合约 **0.8–1.7 MB/s**，整包约 10 分钟；同样的并发换成 77 MB 大区间会被限速到几 KB/s，说明限制在单请求区间大小而非总连接数。`ghproxy.net` 只有约 64 KB/s，清华/北外 github-release 镜像返回 403，USTC 404，gh-proxy 403。

解压走 Python 的 `zstandard`（本机 `bsdtar 3.8.9` 自带的 libzstd 可用性不确定，实测系统 tar 缺 zstd 支持），得到 3.2 GB 的 tar，再用 tar 展开。

第一次编译并非一次通过，暴露了骨架里三处真实错误：

1. `inductive Status` 用了 `open` / `partial` 作为构造子名——两者都是 Lean 关键字，改用 `pending` / `ongoing` / `closed`。
2. `Obligation` 的字段声明写成了 `(status : Status)`，导致构造子字段带宇宙元变量；改为 `status : Status`。
3. `no_complete_proof_yet` 直接对匿名结构字面量用 `∈`，`simp` 无法把字面量与列表元素对齐；改为先 `let o2 : Obligation := ...`，再 `simp [hodgeObligations, o2]` 证明成员关系。

修正后：

```
Lean (version 4.36.0, x86_64-w64-windows-gnu, commit 611c117...)
LEAN_EXIT=0   (0.5 s, SORRY_COUNT=0)
```

## 以后怎么复现

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\fetch-lean.ps1
```

或手动：下载 `lean-4.36.0-windows.tar.zst` → 解 zstd → `tar -xf` → `toolchain\lean-4.36.0-windows\bin\lean.exe Hodge.lean`。

## 诚实边界

这份文件最多算「把证明义务写成了可检查的形状」。它不能替代证明，也不能被引用为「霍奇猜想已形式化」。编译通过只排除了语法错误，没有验证任何几何数学。


## `HodgeSheet.lean`：把「只有中间页」写成机器检验的定理（2026-11-28）

```
lean HodgeSheet.lean    # exit 0, 六个定理, #print axioms 只有 propext / Quot.sound, 无 sorryAx
```

| 定理 | 内容 |
|---|---|
| `floor_last_unit` | $1\le a\le m$ 时 $\lfloor (m-1)a/m\rfloor=a-1$ |
| `length_le_sum` | 每项 $\ge 1$ ⟹ 长度 $\le$ 和 |
| `sum_floor_add` / `sum_floor_sub` | $u=m-1$ 处的判据值 $=\sum a-N$（加式与减式两种写法） |
| `sheet_iff` | 在 $N\le km$ 下，$km-N=k(m-2)\iff 2k=N$ |
| `only_middle_sheet` | 几何形式：$2k=n+2$，即 $k=n/2+1$ |
| `tuple_forced_middle` | 满足 $u=m-1$ 检验的元组必有 $2k=|a|$ |

意义：`notes/sheet-scope.py` 里「中间页 29,610 个存活、其余页全灭」不再只是数值观察——$u=m-1$ 是单位群的一个元素，任何通过的元组都必须过这一关，而这一关**等价于** $2k=N$。

边界：这是关于**计数判据适用域**的定理，不是霍奇猜想的证明；它只说哪些页可能承载 Hodge 类，不说代数性。
