# -*- coding: utf-8 -*-
# W52 fr-ko self-checks: 8 golden sentences verbatim (counts = core's),
# badge/footer pairing, TO-FILL markers = 10 (literal in print this week),
# no week codes / cover / TODO in SVG text, page lines on 8 pages.
import re, glob, sys, os
SVGDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")

def texts(f):
    t = open(f, encoding="utf-8").read()
    return re.findall(r"<text[^>]*>(.*?)</text>", t, re.S)

alltext = ""
for f in sorted(glob.glob(SVGDIR + "/*.svg")):
    alltext += "".join(texts(f))
ok = True
quotes = [
    "Cette année, Noël tombe un vendredi.",
    "Les Français prévoient sept cadeaux en moyenne, contre neuf l'an dernier.",
    "Lundi 21 décembre, le solstice d'hiver commence à 21 h 50.",
    "À Strasbourg, le marché de Noël ferme le jeudi 24 décembre à 18 heures.",
    "Shana Mendes, Miss Nord-Pas-de-Calais, a été élue Miss France 2027.",
    "Dimanche 27 décembre, sept matches de rugby se jouent le même jour.",
    "Il est prévu que les soldes commenceront le mercredi 6 janvier.",
    "Si les cadeaux étaient moins nombreux, ils pourraient coûter plus cher chacun.",
]
flat = re.sub(r"\s+", "", alltext)
for q in quotes:
    n = flat.count(re.sub(r"\s+", "", q))
    print("PHRASE", n, q[:60])
    ok = ok and n >= 2
badge = "프랑스어 텍스트　한국어 해설 — 한국어 독자를 위한 판"
print("BADGE", flat.count(re.sub(r"\s+", "", badge)))
ok = ok and flat.count(re.sub(r"\s+", "", badge)) >= 1
footer = "프랑스어 주간지 VOL.9"
print("FOOTER", flat.count(re.sub(r"\s+", "", footer)))
ok = ok and flat.count(re.sub(r"\s+", "", footer)) == 8
print("TO-FILL", alltext.count("TO-FILL"))
ok = ok and alltext.count("TO-FILL") == 10
for bad in ["2026-w52", "W52", "cover", "TODO"]:
    n = alltext.count(bad)
    print("FORBIDDEN", bad, n)
    ok = ok and n == 0
for n in range(1, 9):
    c = flat.count(re.sub(r"\s+", "", "제 %d 면 / 총 8 면" % n))
    print("PAGELINE", n, c)
    ok = ok and c == 1
print("CHECKS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
