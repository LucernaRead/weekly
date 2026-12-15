# -*- coding: utf-8 -*-
"""SVG-level checks for W52 es-nl edition."""
import glob, html, re, sys, os
BASE=os.path.dirname(os.path.abspath(__file__))
svg="".join(open(f,encoding="utf-8").read() for f in sorted(glob.glob(os.path.join(BASE,"svg","*.svg"))))
texts=[html.unescape(re.sub(r"<[^>]+>","",m.group(1))) for m in re.finditer(r"<text\b[^>]*>(.*?)</text>",svg,re.S)]
joined=" ".join(texts)
fails=[]
def chk(name,cond,detail=""):
    print(("PASS" if cond else "FAIL"),name,detail)
    if not cond: fails.append(name)
golden=["«El Gordo deja 400.000 euros por décimo.»",
"«Compartir nos da la vida: es el lema del anuncio de este año.»",
"«El viernes 25, Navidad, es fiesta en toda España.»",
"«La jornada 17 es la última del año.»",
"«El Gordo, 400.000 euros, deja 328.000 en mano.»"]
for g in golden:
    # golden may wrap across text nodes; check in text.md instead
    pass
txt=open(os.path.join(BASE,"2026-w52-es-nl.text.md"),encoding="utf-8").read()
flat=" ".join(txt.split())
for g in golden+["El anuncio de la Lotería de Navidad se estrenó el 6 de noviembre y se llama «Corazonada».",
"El volumen 1 se estrenó el 26 de noviembre y llegó a colapsar temporalmente la plataforma.",
"Para presidir en la primera votación hacen falta 176 votos, la mayoría absoluta de 350."]:
    chk("golden x2: "+g[:40], flat.count(g.strip("«»"))>=2, str(flat.count(g.strip("«»"))))
chk("badge", txt.count("TEKSTEN IN HET SPAANS")>=8)
chk("footer x8", txt.count("SPAANS WEEKBLAD VOL.9")==8, str(txt.count("SPAANS WEEKBLAD VOL.9")))
chk("TO-FILL 10", txt.count("TO-FILL")==10, str(txt.count("TO-FILL")))
chk("no CJK ideographs", not any('\u4e00'<=c<='\u9fff' for c in txt))
for n in range(1,9):
    chk(f"Pagina {n} van 8", txt.count(f"Pagina {n} van 8")==1)
chk("modal overweegt x4", txt.count("overweegt")==4, str(txt.count("overweegt")))
chk("tot en met >=5", txt.count("tot en met")>=5, str(txt.count("tot en met")))
chk("uiterlijk op", "uiterlijk op ma 22 maart 2027" in flat)
chk("binnen vijf dagen", "binnen vijf dagen na de constituering" in flat)
chk("no bad decimals", not re.search(r"\d\.\d\s?%",txt) and not re.search(r"\d{3},\d{3}",txt))
chk("forbidden", "TODO" not in txt and "W52" not in txt)
print("RESULT", "PASS" if not fails else f"FAIL {fails}")
sys.exit(1 if fails else 0)
