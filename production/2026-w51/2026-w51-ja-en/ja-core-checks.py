import re, html, glob, os, json
from collections import Counter
from PIL import ImageFont
D=os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
def texts(p):
    s=open(p,encoding="utf-8").read()
    return [html.unescape(re.sub(r"<[^>]+>","",c)) for c in re.findall(r"<text[^>]*>(.*?)</text>",s,re.S)]
alltext=[]
for f in sorted(glob.glob(D+"/*.svg")):
    ts=texts(f); alltext+=ts
    print(f.split("/")[-1], len(ts), "texts")
blob="".join(t.replace(" ","").replace("\u3000","") for t in alltext)
quotes=["「『VIVANT』は、公開3日で58億円を超えました。」","「ふたご座流星群は、14日（月よう日）の夜に極大になります。」","「電気とガスの値引きは、12月から始まります。」","「今年の漢字は、12月14日に発表されます。」","「高校駅伝は、12月20日に京都で行われます。」","「M-1の決勝は、12月20日です。」","「日銀は、12月17日と18日に会合を開きます。」","「流星は、ふたご座の方から流れてきます。」"]
for q in quotes:
    print("PHRASE", blob.count(q.replace(" ","")), q)
bare=["『VIVANT』は、公開3日で58億円を超えました。","ふたご座流星群は、14日（月よう日）の夜に極大になります。","電気とガスの値引きは、12月から始まります。","今年の漢字は、12月14日に発表されます。","高校駅伝は、12月20日に京都で行われます。","M-1の決勝は、12月20日です。","日銀は、12月17日と18日に会合を開きます。","流星は、ふたご座の方から流れてきます。"]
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
print("P6 chart rects:", re.findall(r'<rect x="338" y="(\d+)" width="(\d+)"', s)[:5])
# dump full text
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "goals", "lucernaread-social-media-operations", "hidden_files", "w51", "scratch-cascade-ja-en-dec07", "ja-core-text.txt"),"w",encoding="utf-8") as fh:
    for f in sorted(glob.glob(D+"/*.svg")):
        fh.write("\n===== %s =====\n"%os.path.basename(f))
        for t in texts(f): fh.write(t+"\n")
print("dumped")
