import re, html, glob, os, json
from collections import Counter
from PIL import ImageFont
D=os.path.expanduser("~/workspace/weekly-git/production/2026-w48/core-ja/svg")
def texts(p):
    s=open(p,encoding="utf-8").read()
    return [html.unescape(re.sub(r"<[^>]+>","",c)) for c in re.findall(r"<text[^>]*>(.*?)</text>",s,re.S)]
alltext=[]
for f in sorted(glob.glob(D+"/*.svg")):
    ts=texts(f); alltext+=ts
    print(f.split("/")[-1], len(ts), "texts")
blob="".join(t.replace(" ","").replace("\u3000","") for t in alltext)
quotes=["「23日（月よう日）は、勤労感謝の日です。」","「27日（金よう日）は、ブラックフライデーです。」","「勤労感謝の日は、働く人にありがとうと言う日です。」","「ブラックフライデーは、アメリカの感謝祭の次の日です。」","「9日目まで、4人が8勝1敗です。」","「『青切符』は、自転車の交通反則切符のことです。」","「紅葉の見頃は、東京へ移っています。」","「3連休は、21日（土よう日）から23日（月よう日）までです。」"]
for q in quotes:
    print("PHRASE", blob.count(q.replace(" ","")), q)
bare=["23日（月よう日）は、勤労感謝の日です。","27日（金よう日）は、ブラックフライデーです。","勤労感謝の日は、働く人にありがとうと言う日です。","ブラックフライデーは、アメリカの感謝祭の次の日です。","9日目まで、4人が8勝1敗です。","『青切符』は、自転車の交通反則切符のことです。","紅葉の見頃は、東京へ移っています。","3連休は、21日（土よう日）から23日（月よう日）までです。"]
for q in bare:
    print("BARE", blob.count(q.replace(" ","")), q)
# kinsoku: LINE-AWARE check (W48 note: the element-based scan is noisy on
# the D5 build — per-glyph font routing splits one visual line into several
# <text> elements, so an element starting with ）」etc. is usually mid-line.
# W47's own delivered SVGs trip the element scan 31x. Group elements by
# baseline y, sort by x, and check the first glyph of each visual line.)
NO_START="。、，．！？：；）」』】ー…‥・"
bad=[]
from collections import defaultdict
for f in sorted(glob.glob(D+"/*.svg")):
    s=open(f,encoding="utf-8").read()
    els=[]
    for m in re.finditer(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*>(.*?)</text>', s, re.S):
        els.append((round(float(m.group(2)),1), float(m.group(1)),
                    html.unescape(re.sub(r"<[^>]+>","",m.group(3)))))
    byy=defaultdict(list)
    for y,x,t in els: byy[y].append((x,t))
    for y in sorted(byy):
        line="".join(t for _,t in sorted(byy[y]))
        if line and line[0] in NO_START: bad.append((f.split("/")[-1],y,line[:40]))
print("KINSOKU visual-line-start hits:", bad)
# chart graze: P6 labels vs bars
s=open(D+"/p6-fukayomi.svg",encoding="utf-8").read()
print("P6 chart rects:", re.findall(r'<rect x="338" y="(\d+)" width="(\d+)"', s)[:6])
# dump full text
with open(os.path.expanduser("~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-ja/ja-core-text.txt"),"w",encoding="utf-8") as fh:
    for f in sorted(glob.glob(D+"/*.svg")):
        fh.write("\n===== %s =====\n"%os.path.basename(f))
        for t in texts(f): fh.write(t+"\n")
print("dumped")
