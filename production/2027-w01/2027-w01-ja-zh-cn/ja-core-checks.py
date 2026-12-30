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
bare = ["1月4日（月よう日）は、仕事始めです。",
        "七草がゆを朝に食べて、一年の健康を願います。",
        "成人の日は、1月11日（月よう日・祝日）です。",
        "桐蔭学園（神奈川）は、3連覇中です。",
        "大学入学共通テストは、1月16日（土よう日）と17日（日よう日）です。",
        "十八歳で大人、二十歳で祝う。",
        "はたちは、二十歳の読み方です。",
        "仕事始めの週は、5日間働きます。"]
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
print("VOL.11 count:", blob.count("VOL.11"), "VOL.10 count:", blob.count("VOL.10"))
