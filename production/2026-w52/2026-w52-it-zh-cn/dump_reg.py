# -*- coding: utf-8 -*-
"""Dump the W52 it-zh-cn exercise registry to JSON and export 2026-w52-it-zh-cn.text.md
from the built SVGs (text nodes in document order, page by page)."""
import runpy, sys, os, json, re, html
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for f in ["content12.py", "content34.py", "content56.py", "content7.py", "content8.py"]:
    runpy.run_path(f, run_name="__main__")
import bslib4
scratch = "/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-it-zh-cn"
os.makedirs(scratch, exist_ok=True)
json.dump(bslib4.REG, open(os.path.join(scratch, "registry.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("registry:", len(bslib4.REG))
from collections import Counter
print("by page:", dict(sorted(Counter(e["page"] for e in bslib4.REG).items())))
print("by level:", dict(Counter(e["level"] for e in bslib4.REG)))
print("by type:", dict(Counter(e["type"] for e in bslib4.REG)))

lines = []
for name in sorted(os.listdir("svg")):
    if not name.endswith(".svg"):
        continue
    s = open(os.path.join("svg", name), encoding="utf-8").read()
    for m in re.finditer(r"<text[^>]*>(.*?)</text>", s, re.S):
        t = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
        if t:
            lines.append(t)
out = "2026-w52-it-zh-cn.text.md"
open(out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("text export:", out, len(lines), "lines", os.path.getsize(out), "bytes")
