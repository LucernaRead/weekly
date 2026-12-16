# -*- coding: utf-8 -*-
"""Dump exercise registry + export .text.md from SVG <text> in document order."""
import os, re, sys, html
BASE = "/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-cn-fr"
if "--textmd" in sys.argv:
    out = ['# Lucerna — Hebdomadaire en chinois simplifié VOL.9 — Monde de glace et de neige de Harbin, Dongzhi, films du Nouvel An', '']
    for fn in sorted(os.listdir(os.path.join(BASE, "svg"))):
        if not fn.endswith(".svg"):
            continue
        s = open(os.path.join(BASE, "svg", fn), encoding="utf-8").read()
        TITLES = {"p1-touiban.svg": "头版　Première page", "p2-shenghuo.svg": "生活　Vie", "p3-wenhua.svg": "文化　Culture", "p4-tiyu.svg": "体育　Sport", "p5-qingnian.svg": "青年　Jeunesse", "p6-shendu.svg": "深读　Lecture approfondie", "p7-ciyu.svg": "词语　Focus langue", "p8-ceyan.svg": "测验与答案　Test et corrigés"}
        out.append(f"## {TITLES[fn]}")
        for m in re.finditer(r"<text[^>]*>(.*?)</text>", s, re.S):
            t = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
            if t:
                out.append(t)
        out.append("")
    path = os.path.join(BASE, "2026-w52-zh-cn-fr.text.md")
    open(path, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(path, os.path.getsize(path))
else:
    sys.path.insert(0, BASE)
    os.chdir(BASE)
    import runpy
    for fn in ["content12.py", "content34.py", "content56.py", "content7.py", "content8.py"]:
        runpy.run_path(fn, run_name="__main__")
    import bslib4
    for e in bslib4.REG:
        print(e["n"], "p" + str(e["page"]), e["level"], e["type"], e["key"], "|", e["note"])
    print("TOTAL", len(bslib4.REG))
