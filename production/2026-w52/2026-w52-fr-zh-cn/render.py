# -*- coding: utf-8 -*-
"""Render W52 FR VOL.9 (fr-zh-cn): svg/ -> cards/ PNG -> print PDF."""
import os, io, glob
import cairosvg
from pypdf import PdfWriter, PdfReader
BASE = os.path.dirname(os.path.abspath(__file__))
SVGS = sorted(glob.glob(os.path.join(BASE, "svg", "*.svg")))
assert len(SVGS) == 8, SVGS
os.makedirs(os.path.join(BASE, "cards"), exist_ok=True)
for s in SVGS:
    name = os.path.splitext(os.path.basename(s))[0] + ".png"
    cairosvg.svg2png(url=s, write_to=os.path.join(BASE, "cards", name), output_width=1950, output_height=2700)
    print("card:", name)
writer = PdfWriter()
for s in SVGS:
    reader = PdfReader(io.BytesIO(cairosvg.svg2pdf(url=s)))
    for pg in reader.pages:
        writer.add_page(pg)
out = os.path.join(BASE, "La-Lucerna-VOL9-fr-zh-cn.pdf")
with open(out, "wb") as fh:
    writer.write(fh)
print("print PDF:", out, os.path.getsize(out))
