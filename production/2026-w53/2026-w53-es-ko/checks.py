# -*- coding: utf-8 -*-
# W53 es-ko self-checks: 8 golden sentences verbatim x2 (body + P7),
# badge/footer pairing, TO-FILL = 11, no internal labels, page lines x8,
# zero Han ideographs / kana in SVG text, note-148 correction present.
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
    "El jueves 31 de diciembre, España come doce uvas a medianoche.",
    "Una uva por cada campanada, un deseo por cada mes.",
    "El lunes 28 de diciembre es el Día de los Santos Inocentes.",
    "Este jueves se abre, queda abierta todo 2027 y se cierra el 31 de diciembre de 2027.",
    "Correr disfrazado también es tradición: gorros, luces y equipos enteros de amigos.",
    "El lunes 28, la inocentada vive en el teléfono: un titular falso en el grupo de la familia, una foto imposible, un audio de broma.",
    "El viernes 1 de enero no solo cambia el calendario: cambian varias cifras de la vida diaria.",
    "Adelantado no es definitivo: el dato final llega el jueves 14 de enero.",
]
flat = re.sub(r"\s+", "", alltext)
for q in quotes:
    n = flat.count(re.sub(r"\s+", "", q))
    print("PHRASE", n, q[:60]); ok = ok and n == 2
badge = "본문은 스페인어　해설은 한국어 — 한국어 독자를 위한 판"
print("BADGE", flat.count(re.sub(r"\s+", "", badge)))
ok = ok and flat.count(re.sub(r"\s+", "", badge)) == 1
footer = "스페인어 주간지 VOL.10　텍스트는 스페인어　해설은 한국어"
print("FOOTER", flat.count(re.sub(r"\s+", "", footer)))
ok = ok and flat.count(re.sub(r"\s+", "", footer)) == 8
print("TO-FILL", alltext.count("TO-FILL")); ok = ok and alltext.count("TO-FILL") == 11
print("HAN", len(re.findall(r"[\u4e00-\u9fff]", alltext)))
ok = ok and len(re.findall(r"[\u4e00-\u9fff]", alltext)) == 0
print("KANA", len(re.findall(r"[\u3040-\u30ff]", alltext)))
ok = ok and len(re.findall(r"[\u3040-\u30ff]", alltext)) == 0
for bad in ["2026-w53", "W53", "TODO", "¿dónde está la plaza?"]:
    n = alltext.count(bad); print("FORBIDDEN", bad, n); ok = ok and n == 0
print("NOTE148", flat.count(re.sub(r"\s+", "", "¿dónde está la Puerta del Sol? 태양의 문은 어디예요")))
ok = ok and flat.count(re.sub(r"\s+", "", "¿dónde está la Puerta del Sol? 태양의 문은 어디예요")) == 1
for n in range(1, 9):
    c = flat.count(re.sub(r"\s+", "", "제 %d 면 / 총 8 면" % n))
    print("PAGELINE", n, c); ok = ok and c == 1
print("CHECKS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
