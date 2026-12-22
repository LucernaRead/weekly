# -*- coding: utf-8 -*-
"""Dump the exercise registry (REG) to reg.json and export 2026-w53-de-zh-tw.text.md
from the built SVG text runs (source export, in draw order)."""
import os, re, sys, glob, json, runpy, html
ED = os.path.dirname(os.path.abspath(__file__))
os.chdir(ED); sys.path.insert(0, ED)
for f in ["content12.py", "content34.py", "content56.py", "content7.py", "content8.py"]:
    runpy.run_path(f, run_name="__main__")
import bslib4
with open(os.path.join(ED, "reg.json"), "w", encoding="utf-8") as fh:
    json.dump(bslib4.REG, fh, ensure_ascii=False, indent=1)
print("REG", len(bslib4.REG), "-> reg.json")
lines = []
for p in sorted(glob.glob(os.path.join(ED, "svg", "*.svg"))):
    raw = open(p, encoding="utf-8").read()
    for t in re.findall(r"<text[^>]*>(.*?)</text>", raw, re.S):
        t = html.unescape(re.sub(r"<[^>]+>", "", t)).strip()
        if t:
            lines.append(t)
out = os.path.join(ED, "2026-w53-de-zh-tw.text.md")
with open(out, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines) + "\n")
print("text.md lines", len(lines), "bytes", os.path.getsize(out))
