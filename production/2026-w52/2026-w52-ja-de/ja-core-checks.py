# -*- coding: utf-8 -*-
import re, html, glob, os
from collections import defaultdict
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
def texts(p):
    s = open(p, encoding="utf-8").read()
    return [html.unescape(re.sub(r"<[^>]+>", "", c)) for c in re.findall(r"<text[^>]*>(.*?)</text>", s, re.S)]
alltext = []
for f in sorted(glob.glob(D + "/*.svg")):
    ts = texts(f); alltext += ts
    print(os.path.basename(f), len(ts), "texts")
blob = "".join(t.replace(" ", "").replace("\u3000", "") for t in alltext)
bare = ["M-1グランプリの決勝は、12月20日に行われました。",
        "今年の漢字は「嵐」です。",
        "12月22日は冬至です。",
        "「嵐」は、45,473票で選ばれました。",
        "全日本フィギュアは、12月24日に始まります。",
        "ボンドロシールは、若者に人気です。",
        "12月の値上げは、167品目です。",
        "漫才は、2人で笑わせる芸です。"]
for q in bare:
    print("BARE", blob.count(q.replace(" ", "")), q)
    print("PHRASE", blob.count("「" + q + "」"), q)
NO_START = "。、，．！？：；）」』】ー…‥・"
bad = []
for f in sorted(glob.glob(D + "/*.svg")):
    s = open(f, encoding="utf-8").read()
    els = []
    for m in re.finditer(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*>(.*?)</text>', s, re.S):
        els.append((round(float(m.group(2)), 1), float(m.group(1)),
                    html.unescape(re.sub(r"<[^>]+>", "", m.group(3)))))
    byy = defaultdict(list)
    for y, x, t in els: byy[y].append((x, t))
    for y in sorted(byy):
        line = "".join(t for _, t in sorted(byy[y]))
        if line and line[0] in NO_START: bad.append((os.path.basename(f), y, line[:40]))
print("KINSOKU visual-line-start hits:", bad)
print("TO-FILL count:", blob.count("TO-FILL"))
print("VOL.9 count:", blob.count("VOL.9"), "VOL.8 count:", blob.count("VOL.8"))
