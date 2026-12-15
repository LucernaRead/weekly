# -*- coding: utf-8 -*-
"""Render the IT weekly: svg/ -> cards/ PNG (1950px) -> print PDF (cairosvg+pypdf)
-> web PDF (JPEG q85 @1400px, < 10 MB for Discord)."""
import os, io, glob, subprocess, sys
import cairosvg
from PIL import Image
from pypdf import PdfWriter, PdfReader

BASE = os.path.dirname(os.path.abspath(__file__))
SVGS = sorted(glob.glob(os.path.join(BASE, "svg", "*.svg")))
assert len(SVGS) == 8, SVGS

os.makedirs(os.path.join(BASE, "cards"), exist_ok=True)
png_paths = []
for s in SVGS:
    name = os.path.splitext(os.path.basename(s))[0] + ".png"
    out = os.path.join(BASE, "cards", name)
    cairosvg.svg2png(url=s, write_to=out, output_width=1950, output_height=2700)
    png_paths.append(out)
    print("card:", name)

# print PDF from per-page PDFs
writer = PdfWriter()
for s in SVGS:
    data = cairosvg.svg2pdf(url=s)
    reader = PdfReader(io.BytesIO(data))
    for pg in reader.pages:
        writer.add_page(pg)
print_pdf = os.path.join(BASE, "La-Lucerna-VOL9-it-zh-tw.pdf")
with open(print_pdf, "wb") as fh:
    writer.write(fh)
print("print PDF:", print_pdf, os.path.getsize(print_pdf))

web_path = os.path.join(BASE, "La-Lucerna-VOL9-it-zh-tw.web.pdf")
tools = "/home/hatch/workspace/weekly-git/tools"
r = subprocess.run([sys.executable, os.path.join(tools, "webpdf.py"), os.path.join(BASE, "svg"), web_path], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
if r.returncode != 0:
    raise SystemExit(f"webpdf.py failed: {r.returncode}")
print("web PDF:", web_path, os.path.getsize(web_path))
