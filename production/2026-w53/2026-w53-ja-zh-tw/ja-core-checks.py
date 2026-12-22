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
bare = ["箱根駅伝の往路は、1月2日に行われます。",
        "大みそか、12月31日（木よう日）の夜は、紅白歌合戦です。",
        "初日の出は、東京で1月1日の朝6時50分ごろです。",
        "鐘は108回撞きます。",
        "第103回箱根駅伝は、1月2日（土よう日）と3日（日よう日）に行われます。",
        "2027年は、未年です。",
        "JTBは12月3日に、年末年始の旅行の予測を発表しました。",
        "駅伝は、チームで走る競技です。"]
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
print("VOL.10 count:", blob.count("VOL.10"), "VOL.9 count:", blob.count("VOL.9"))
