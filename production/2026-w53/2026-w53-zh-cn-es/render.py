# -*- coding: utf-8 -*-
"""Render ZH-CN VOL.10 (ES explanations): svg/ -> cards/ PNG -> print PDF (cairosvg+pypdf, one page at a time)."""
import os, io, sys
import cairosvg
from pypdf import PdfWriter, PdfReader
BASE = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-es"
ONLY = sys.argv[1:]
SVGS = sorted(os.path.join(BASE, "svg", s) for s in os.listdir(os.path.join(BASE, "svg")) if s.endswith(".svg"))
if ONLY:
    SVGS = [s for s in SVGS if os.path.splitext(os.path.basename(s))[0] in ONLY]
assert len(SVGS) == (len(ONLY) if ONLY else 8), SVGS
os.makedirs(os.path.join(BASE, "cards"), exist_ok=True)
for s in SVGS:
    name = os.path.splitext(os.path.basename(s))[0] + ".png"
    out = os.path.join(BASE, "cards", name)
    cairosvg.svg2png(url=s, write_to=out, output_width=1950, output_height=2700)
    print("card:", name, os.path.getsize(out), flush=True)
if not ONLY:
    writer = PdfWriter()
    for s in SVGS:
        data = cairosvg.svg2pdf(url=s)
        reader = PdfReader(io.BytesIO(data))
        for pg in reader.pages:
            writer.add_page(pg)
        print("pdf page:", os.path.basename(s), flush=True)
    print_pdf = os.path.join(BASE, "Lucerna-VOL10-zh-cn-es.pdf")
    with open(print_pdf, "wb") as fh:
        writer.write(fh)
    print("print PDF:", print_pdf, os.path.getsize(print_pdf))
