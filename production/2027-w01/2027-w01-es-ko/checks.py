# -*- coding: utf-8 -*-
# 2027-w01 es-ko self-checks: 8 golden sentences verbatim x2 (body + P7;
# #5 also x1 as P8 translation stem = 3),
# badge/footer pairing, TO-FILL = 11, no internal labels, page lines x8,
# zero Han ideographs / kana in SVG text.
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
    "El martes 5 de enero, los Reyes Magos llegan a Madrid.",
    "El miércoles 6 de enero es el Día de Reyes, fiesta en toda España.",
    "Cada ciudad tiene su cabalgata, pero una se lleva el título de la más antigua.",
    "Jugar en Reyes también es tradición: roscón al mediodía y fútbol por la tarde, con los regalos aún sin guardar.",
    "La semana de Reyes empieza con una carta.",
    "Un hábito tarda semanas en quedarse; por eso el propósito bueno es el que cabe en un martes cualquiera.",
    "Leer enero es leer qué cifra es ley, cuál es costumbre y cuál aún no existe.",
    "El jueves 7, la otra cifra de enero: las rebajas.",
]
flat = re.sub(r"\s+", "", alltext)
for q, want in zip(quotes, [2,2,2,2,3,2,2,2]):
    n = flat.count(re.sub(r"\s+", "", q))
    print("PHRASE", n, q[:60]); ok = ok and n == want
badge = "본문은 스페인어\u3000해설은 한국어 — 한국어 독자를 위한 판"
print("BADGE", flat.count(re.sub(r"\s+", "", badge)))
ok = ok and flat.count(re.sub(r"\s+", "", badge)) == 1
footer = "스페인어 주간지 VOL.11\u3000텍스트는 스페인어\u3000해설은 한국어"
print("FOOTER", flat.count(re.sub(r"\s+", "", footer)))
ok = ok and flat.count(re.sub(r"\s+", "", footer)) == 8
print("TO-FILL", alltext.count("TO-FILL")); ok = ok and alltext.count("TO-FILL") == 11
print("HAN", len(re.findall(r"[\u4e00-\u9fff]", alltext)))
ok = ok and len(re.findall(r"[\u4e00-\u9fff]", alltext)) == 0
print("KANA", len(re.findall(r"[\u3040-\u30ff]", alltext)))
ok = ok and len(re.findall(r"[\u3040-\u30ff]", alltext)) == 0
for bad in ["2027-w01", "W01", "TODO"]:
    n = alltext.count(bad); print("FORBIDDEN", bad, n); ok = ok and n == 0
for n in range(1, 9):
    c = flat.count(re.sub(r"\s+", "", "제 %d 면 / 총 8 면" % n))
    print("PAGELINE", n, c); ok = ok and c == 1
print("CHECKS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
