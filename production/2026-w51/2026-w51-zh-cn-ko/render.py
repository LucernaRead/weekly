# -*- coding: utf-8 -*-
"""Render the ZH-CN weekly VOL.8: svg/ -> cards/ PNG (1950px) -> print PDF (cairosvg+pypdf).
Web PDF is built separately with tools/webpdf.py (text layer required).
Render ONE page at a time (serial, low memory); check `free -m` before each run."""
import os, io, sys
import cairosvg
from pypdf import PdfWriter, PdfReader

BASE = os.path.expanduser("/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-ko")
ONLY = sys.argv[1:]  # e.g. p1 p4 — render only these pages (svg basename without .svg)
SVGS = sorted(os.path.join(BASE, "svg", s) for s in os.listdir(os.path.join(BASE, "svg")) if s.endswith(".svg"))
if ONLY:
    SVGS = [s for s in SVGS if os.path.splitext(os.path.basename(s))[0] in ONLY]
assert len(SVGS) == (len(ONLY) if ONLY else 8), SVGS

os.makedirs(os.path.join(BASE, "cards"), exist_ok=True)
for s in SVGS:
    name = os.path.splitext(os.path.basename(s))[0] + ".png"
    out = os.path.join(BASE, "cards", name)
    cairosvg.svg2png(url=s, write_to=out, output_width=1950, output_height=2700)
    print("card:", name, flush=True)

if not ONLY:
    writer = PdfWriter()
    for s in sorted(os.path.join(BASE, "svg", x) for x in os.listdir(os.path.join(BASE, "svg")) if x.endswith(".svg")):
        data = cairosvg.svg2pdf(url=s)
        reader = PdfReader(io.BytesIO(data))
        for pg in reader.pages:
            writer.add_page(pg)
        print("pdf page:", os.path.basename(s), flush=True)
    print_pdf = os.path.join(BASE, "Lucerna-VOL8-zh-cn-ko.pdf")
    with open(print_pdf, "wb") as fh:
        writer.write(fh)
    print("print PDF:", print_pdf, os.path.getsize(print_pdf))
