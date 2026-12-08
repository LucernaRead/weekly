# -*- coding: utf-8 -*-
# W51 es-en self-checks: 8 golden sentences verbatim 2x each (article + P7
# frases box), badge/footer pairing, TO-FILL verbatim (19, as the core),
# no week codes / TODO / standalone "cover" in SVG text, no CJK in SVG text
# (explanation layer fully translated; the one frozen registry key is not
# rendered), page lines on 8 pages.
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
    "Los niños de San Ildefonso cantan los números y los premios, uno a uno, en directo por televisión y por radio.",
    "El mercado de la Plaza Mayor abre del 27 de noviembre al 31 de diciembre.",
    "La Fira de Santa Llúcia se celebra desde 1786.",
    "La gala será el sábado 6 de febrero de 2027 en el Navarra Arena de Pamplona.",
    "La jornada 17, la última antes del parón de Navidad, se juega el fin de semana del 19 y el 20 de diciembre.",
    "El jueves 17 de diciembre se dan a conocer las 18 canciones candidatas del Benidorm Fest 2027.",
    "En la primera votación, el candidato necesita la mayoría absoluta: 176 escaños de 350.",
]
# SVG wraps long sentences across <text> lines: compare whitespace-free.
# Expected counts are the CORE's own counts (article 1x + P7 frases 1x),
# verified identical per-file vs core-es.
expected = [2, 2, 2, 2, 2, 2, 2, 2]
flat = re.sub(r"\s+", "", alltext)
for q, exp in zip(quotes, expected):
    n = flat.count(re.sub(r"\s+", "", q))
    print("PHRASE", n, "expect", exp, q[:60])
    ok = ok and n == exp
badge = "TEXT IN SPANISH　EXPLANATIONS IN ENGLISH — THE EDITION FOR ENGLISH-SPEAKING READERS"
print("BADGE", alltext.count(badge))
ok = ok and alltext.count(badge) >= 1
footer = "SPANISH WEEKLY VOL.8"
print("FOOTER", alltext.count(footer))
ok = ok and alltext.count(footer) == 8
print("TO-FILL", alltext.count("TO-FILL"), "expect 19 (core count, verbatim)")
ok = ok and alltext.count("TO-FILL") == 19
for bad in ["2026-w51", "W51", "TODO"]:
    n = alltext.count(bad)
    print("FORBIDDEN", bad, n)
    ok = ok and n == 0
n_cover = len(re.findall(r"\bcover\b", alltext, re.I))
print("FORBIDDEN-WORD cover", n_cover)
ok = ok and n_cover == 0
n_cjk = len(re.findall(r"[\u4e00-\u9fff]", alltext))
print("CJK-IN-SVG", n_cjk)
ok = ok and n_cjk == 0
for n in range(1, 9):
    c = alltext.count("Page %d of 8" % n)
    print("PAGELINE", n, c)
    ok = ok and c == 1
print("CHECKS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
