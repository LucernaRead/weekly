# -*- coding: utf-8 -*-
# W52 es-ko self-checks: 8 golden sentences verbatim x2 (body + P7),
# badge/footer pairing, TO-FILL = 10, no internal labels, page lines x8,
# zero Han ideographs in SVG text.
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
    "El Gordo deja 400.000 euros por décimo.",
    "Compartir nos da la vida: es el lema del anuncio de este año.",
    "El viernes 25, Navidad, es fiesta en toda España.",
    "El anuncio de la Lotería de Navidad se estrenó el 6 de noviembre y se llama «Corazonada».",
    "La jornada 17 es la última del año.",
    "El volumen 1 se estrenó el 26 de noviembre y llegó a colapsar temporalmente la plataforma.",
    "Para presidir en la primera votación hacen falta 176 votos, la mayoría absoluta de 350.",
    "El Gordo, 400.000 euros, deja 328.000 en mano.",
]
flat = re.sub(r"\s+", "", alltext)
for q in quotes:
    n = flat.count(re.sub(r"\s+", "", q))
    print("PHRASE", n, q[:60]); ok = ok and n == 2
badge = "본문은 스페인어　해설은 한국어 — 한국어 독자를 위한 판"
print("BADGE", flat.count(re.sub(r"\s+", "", badge)))
ok = ok and flat.count(re.sub(r"\s+", "", badge)) == 1
footer = "스페인어 주간지 VOL.9　텍스트는 스페인어　해설은 한국어"
print("FOOTER", flat.count(re.sub(r"\s+", "", footer)))
ok = ok and flat.count(re.sub(r"\s+", "", footer)) == 8
print("TO-FILL", alltext.count("TO-FILL")); ok = ok and alltext.count("TO-FILL") == 10
print("HAN", len(re.findall(r"[\u4e00-\u9fff]", alltext)))
ok = ok and len(re.findall(r"[\u4e00-\u9fff]", alltext)) == 0
for bad in ["2026-w52", "W52", "cover", "TODO"]:
    n = alltext.count(bad); print("FORBIDDEN", bad, n); ok = ok and n == 0
for n in range(1, 9):
    c = flat.count(re.sub(r"\s+", "", "제 %d 면 / 총 8 면" % n))
    print("PAGELINE", n, c); ok = ok and c == 1
print("CHECKS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
