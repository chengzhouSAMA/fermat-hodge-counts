# -*- coding: utf-8 -*-
import io, os, sys
ROOT = r"C:\Users\35968\Desktop\hodge-research"

def load(rel):
    p = os.path.join(ROOT, rel)
    return p, io.open(p, encoding="utf-8", newline="").read()

def save(p, s):
    io.open(p, "w", encoding="utf-8", newline="").write(s)

# 1. ledger
p, s = load("notes/h2-ledger.md")
eol = "\r\n" if "\r\n" in s else "\n"
old = "| H2.6' | 每个 $\\alpha\\in\\mathfrak{B}^n_m$ 能在同一个 $m$ 内分解到标准类/曲线类 | 开放（核心缺口） | 已知成立：$m\\le 20$、$m$ 素数或 4、$m=21,27$、四维且 $\\gcd(m,6)=1$ |"
new = "| H2.6' | 每个 $\\alpha\\in\\mathfrak{B}^n_m$ 能在同一个 $m$ 内分解到标准类/曲线类 | 开放（核心缺口） | 已知成立：$m\\le 20$、$m$ 素数或 4、$m=21,27$、四维且 $\\gcd(m,6)=1$；四维拼接的例外已定位为单个 Galois 轨道，见下节与 `notes/h2-gap.py` |"
if old in s:
    s = s.replace(old, new)
    print("row updated")
else:
    print("ROW NOT FOUND (continuing)")

lines = [
"",
"## 例外轨道：拼接一步在哪里失效（2026-11-28）",
"",
"Shioda 定理 2.2 在 $n=4$、$r=s=2$ 时把四维 Hodge 字符约化成两个曲面 Hodge 字符的拼接：$\\alpha=\\beta\\#\\gamma$，$\\beta,\\gamma$ 是曲面 Hodge 字符，被丢掉的第四个坐标满足 $b_3+c_3\\equiv 0$。所以「一个四维类型能否一步拼出来」是可直接判决的有限问题。",
"",
"`notes/h2-split.py` 判决：枚举 6-元组的多集对半分（3+3），对所有 $b_3\\in[1,m-1]$ 检查两半各补上第四个坐标后是否为曲面 Hodge 字符。`notes/h2-gap.py` 统计覆盖率、把失败者并成 Galois 轨道，并与表 11 对照。",
"",
"| $m$ | 稳定类型 | 能拼出 | 缺口维数 | 占比 |",
"|---|---|---|---|---|",
"| 5,6,7,8,9,10,12,14,16,18,21,22,24 | — | 全部 | 0 | 0% |",
"| 33 | 990 | 986 | 2,880 / 554,720 | 0.5165% |",
"| 44 | 3,164 | 3,154 | 7,200 / 1,843,141 | 0.3906% |",
"",
"只有 $m=33$ 与 $m=44$ 出现缺口，且缺口都是**单个 Galois 轨道**：$m=33$ 是 4 个类型（首个 $(1,4,16,22,25,31)$），$m=44$ 是 10 个类型（首个 $(1,12,23,26,34,36)$），轨道大小均 720，故缺口维数 $4\\times720=2{,}880$、$10\\times720=7{,}200$。",
"",
"外部对照：表 11 的 $m=33$ 行 $\\mathrm{orb}=104$、$D=102$、$QD=1$、$S=0$、$\\mathrm{star}=0$、$Ap=1$、$\\mathrm{rem}=0$。我们独立算出 104 个 Galois 轨道、103 个能一步拼出、1 个例外，与 $104=102+1+1$ 相容。",
"",
"**负结果**：14 个例外类型提升到 $2m$（$33\\to66$、$44\\to88$）后仍稳定，但仍不能一次拼成两个曲面：3+3 与 2+4（$\\mathfrak{B}^0\\times$ 曲面）两条路线各 0/14 闭合（`notes/h2-lift.py`）。所以提升-拼接解释不了 $m=33$ 的文献机制。",
"",
"**边界**：这些判决的是**我们判据**的覆盖面，不是这些类不可代数。$m=44$ 的 10 个类型（7,200 维）是开放情形里最具体的一块：它们不是被证明不可代数，而是没有被一步拼接覆盖。",
"",
]
if "例外轨道：拼接一步在哪里失效" not in s:
    s = s.rstrip(eol) + eol + eol.join(lines)
save(p, s)
print("ledger chars", len(s))

# 2. README.zh.md
p, s = load("README.zh.md")
eol = "\r\n" if "\r\n" in s else "\n"
zh = [
"## 例外轨道（2026-11-28）：拼接一步在哪里失效",
"",
"Shioda 定理 2.2 在 $n=4$、$r=s=2$ 时把四维 Hodge 字符约化成两个曲面 Hodge 字符的拼接（$b_3+c_3\\equiv0$）。`notes/h2-split.py` 判决每个稳定类型能否这样拼出来，`notes/h2-gap.py` 统计覆盖率并把失败者并成 Galois 轨道。",
"",
"| 度数 | 稳定类型 | 能一步拼出 | 缺口维数 | 占比 |",
"|---|---|---|---|---|",
"| 5,6,7,8,9,10,12,14,16,18,21,22,24 | — | 全部 | 0 | 0% |",
"| 33 | 990 | 986 | 2,880 / 554,720 | 0.5165% |",
"| 44 | 3,164 | 3,154 | 7,200 / 1,843,141 | 0.3906% |",
"",
"两处缺口都是**单个 Galois 轨道**：$m=33$ 是 4 个类型、$m=44$ 是 10 个类型（首个 $(1,12,23,26,34,36)$），轨道大小均 720。$m=33$ 与表 11 的 $D=102$、$QD=1$、$Ap=1$ 相容（我们：104 个轨道、103 个能拼、1 个例外）。把例外类型提升到 $2m$ 后仍拼不出来（3+3 与 2+4 各 0/14）。这是判据的覆盖面，不是这些类不可代数的证明。",
"",
]
if "## 例外轨道（2026-11-28）" not in s:
    anchor = "## 制作说明"
    if anchor not in s:
        print("ZH ANCHOR MISSING"); sys.exit(1)
    s = s.replace(anchor, eol.join(zh) + eol + anchor, 1)
save(p, s)
print("README.zh.md chars", len(s))

# 3. README.md
p, s = load("README.md")
eol = "\r\n" if "\r\n" in s else "\n"
en = [
"## The exceptional orbit",
"",
"Shioda's Theorem 2.2 with $n=4$, $r=s=2$ turns a fourfold Hodge character into a join of two surface Hodge characters ($b_3+c_3\\equiv0$). `notes/h2-split.py` decides, for every stable type, whether such a split exists; `notes/h2-gap.py` tabulates the coverage and groups the failures into Galois orbits.",
"",
"| degree | stable types | split in one step | gap | share |",
"|---|---|---|---|---|",
"| 5,6,7,8,9,10,12,14,16,18,21,22,24 | — | all | 0 | 0% |",
"| 33 | 990 | 986 | 2,880 / 554,720 | 0.5165% |",
"| 44 | 3,164 | 3,154 | 7,200 / 1,843,141 | 0.3906% |",
"",
"Both gaps are a **single Galois orbit**: four types at $m=33$, ten types at $m=44$ (first $(1,12,23,26,34,36)$), orbit size 720. The $m=33$ gap is consistent with Table 11 ($\\mathrm{orb}=104$, $D=102$, $QD=1$, $Ap=1$): we count 104 orbits, 103 of which split. Lifting the exceptional types to $2m$ leaves them unstable-free but still unsplit (0/14 for both the 3+3 and the 2+4 routes). These statements bound the reach of the criterion, not the algebraicity of the classes.",
"",
]
if "## The exceptional orbit" not in s:
    anchor = "## Running it"
    if anchor not in s:
        print("EN ANCHOR MISSING"); sys.exit(1)
    s = s.replace(anchor, eol.join(en) + eol + anchor, 1)
save(p, s)
print("README.md chars", len(s))

# 4. verify-docs needles
p, s = load("notes/verify-docs.py")
if "例外轨道" not in s:
    s = s.replace('"���ͼ��ⲿ�˶�"]', '"���ͼ��ⲿ�˶�"]', 1)
    s = s.replace('"\\u7c7b\\u578b\\u7ea7\\u5916\\u90e8\\u6838\\u5bf9"', '"\\u7c7b\\u578b\\u7ea7\\u5916\\u90e8\\u6838\\u5bf9"', 1)
    s = s.replace('"DeepSeek V4.1 Flash", "The CM case", "DSH V41 Pro",',
                  '"DeepSeek V4.1 Flash", "The CM case", "DSH V41 Pro",\n        "The exceptional orbit", "h2-gap.py",', 1)
save(p, s)
print("verify-docs patched (en needles)")