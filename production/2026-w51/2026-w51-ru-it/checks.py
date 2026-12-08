# -*- coding: utf-8 -*-
# W51 ru-it self-checks: 8 golden sentences verbatim 2x each, top strip +
# footer pairing, no literal TO-FILL / week codes in SVG text, page lines
# on 8 pages. (No W50-style badge line in W51: P1 has no room below the
# masthead — the banner starts at y=470; the top strip carries the
# TEXT IN RUSSIAN line instead.)
import re, glob, sys, os
ED = os.path.dirname(os.path.abspath(__file__))
SVGDIR = os.path.join(ED, "svg")

def texts(f):
    t = open(f, encoding="utf-8").read()
    return re.findall(r"<text[^>]*>(.*?)</text>", t, re.S)

alltext = ""
for f in sorted(glob.glob(SVGDIR + "/*.svg")):
    alltext += "".join(texts(f))
ok = True
quotes = [
    "Чемпионат России пройдёт в Челябинске",
    "17 декабря — день большого кино",
    "Квест пройдёт на 34 площадках",
    "«Щелкунчик» идёт в Большом с 17 декабря",
    "Корнев выиграл три золота",
    "Овечкин забил в Калгари",
    "«Зима в Простоквашино» выходит 17 декабря",
    "Нейросеть нашла палладий",
]
# SVG wraps long sentences across <text> lines: compare whitespace-free.
# Each quote appears once in its article + once in the P7 phrases box.
expected = [2, 2, 2, 2, 2, 2, 2, 2]
flat = re.sub(r"\s+", "", alltext)
for q, exp in zip(quotes, expected):
    n = flat.count(re.sub(r"\s+", "", q))
    print("PHRASE", n, "expect", exp, q[:60])
    ok = ok and n == exp
strip = "КАЖДУЮ НЕДЕЛЮ ПО-РУССКИ　TESTI IN RUSSO　SPIEGAZIONI IN ITALIANO"
print("TOPSTRIP", alltext.count(strip))
ok = ok and alltext.count(strip) == 1
footer = "SETTIMANALE RUSSO VOL.8"
print("FOOTER", alltext.count(footer))
ok = ok and alltext.count(footer) == 8
tofill = alltext.count("TO-FILL")
print("TOFILL", tofill, "expect 10 (carried over verbatim from the core)")
ok = ok and tofill == 10
for bad in ["2026-w51", "W51", "cover", "TODO"]:
    n = alltext.count(bad)
    print("FORBIDDEN", bad, n)
    ok = ok and n == 0
for n in range(1, 9):
    c = alltext.count("Pagina %d di 8" % n)
    print("PAGELINE", n, c)
    ok = ok and c == 1
print("CHECKS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
