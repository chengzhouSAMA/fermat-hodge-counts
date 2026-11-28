# -*- coding: utf-8 -*-
import io, os
ROOT = r"C:\Users\35968\Desktop\hodge-research"
p = os.path.join(ROOT, "notes", "verify-docs.py")
s = io.open(p, encoding="utf-8", newline="").read()
key = '"README.zh.md": ['
i = s.find(key)
if i < 0:
    print("KEY MISSING"); raise SystemExit(1)
if "例外轨道" not in s:
    j = i + len(key)
    s = s[:j] + '"例外轨道", "h2-gap.py", ' + s[j:]
if '"H2.7", "100%",' in s and "2,880" not in s:
    s = s.replace('"H2.7", "100%",', '"H2.7", "100%", "例外轨道", "2,880",', 1)
io.open(p, "w", encoding="utf-8", newline="").write(s)
print("verify-docs zh needles added:", "例外轨道" in s, "2,880" in s)