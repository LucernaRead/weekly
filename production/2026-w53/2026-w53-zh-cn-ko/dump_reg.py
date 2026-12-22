# -*- coding: utf-8 -*-
"""Dump exercise registry + export .text.md from SVG <text> in document order."""
import os, re, sys, html
BASE = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-ko"
if "--textmd" in sys.argv:
    out = ["# Lucerna 간체 중국어 주간지 VOL.10 — 새해 전날 밤 길 위의 전국, 남북 양쪽의 열기, 새해 연휴", ""]
    for fn in sorted(os.listdir(os.path.join(BASE, "svg"))):
        if not fn.endswith(".svg"):
            continue
        s = open(os.path.join(BASE, "svg", fn), encoding="utf-8").read()
        TITLES = {"p1-touiban.svg": "头版　톱 스토리", "p2-shenghuo.svg": "生活　생활", "p3-wenhua.svg": "文化　문화", "p4-tiyu.svg": "体育　스포츠", "p5-qingnian.svg": "青年　청년", "p6-shendu.svg": "深读　깊이 읽기", "p7-ciyu.svg": "词语　언어 초점", "p8-ceyan.svg": "测验与答案　시험과 답"}
        out.append(f"## {TITLES[fn]}")
        for m in re.finditer(r"<text[^>]*>(.*?)</text>", s, re.S):
            t = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
            if t:
                out.append(t)
        out.append("")
    path = os.path.join(BASE, "2026-w53-zh-cn-ko.text.md")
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
