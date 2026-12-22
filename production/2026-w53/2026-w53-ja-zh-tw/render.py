# -*- coding: utf-8 -*-
"""Render the JA weekly W53 VOL.10 ja-zh-tw: svg/ -> cards/ PNG (1950px) -> print PDF
(cairosvg+pypdf). Web PDF is built separately with tools/webpdf.py
(text-layer web PDF per SOP appendix 4); this script never makes an
image-only web PDF."""
import os, io, glob
import cairosvg
from PIL import Image
from pypdf import PdfWriter, PdfReader

BASE = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ja-zh-tw"
SVGS = sorted(glob.glob(os.path.join(BASE, "svg", "*.svg")))
assert len(SVGS) == 8, SVGS

os.makedirs(os.path.join(BASE, "cards"), exist_ok=True)
# D2 card fix (2026-12-14, proofread round 2 issue 3): Cairo's PNG raster
# path hints CJK advances to whole pixels (19.5px -> 20, 21.5px -> 22),
# so a long CJK run drifts ~0.5px/char past its PIL-measured width and
# overprints the next run (e.g. 約2.7倍, 作文は8面です). The PDF path is
# unhinted and clean. Supersample 4x then downscale: every fractional
# size in this edition (13.3/13.8/14.5/15.5/19.5/20.5/21.5/22.5) lands on
# an exact or slightly-under advance at 4x, so drift never goes positive.
SS = 4
png_paths = []
for s in SVGS:
    name = os.path.splitext(os.path.basename(s))[0] + ".png"
    out = os.path.join(BASE, "cards", name)
    data = cairosvg.svg2png(url=s, output_width=1950 * SS,
                            output_height=2700 * SS)
    im = Image.open(io.BytesIO(data)).convert("RGB")
    del data
    im = im.resize((1950, 2700), Image.LANCZOS)
    im.save(out)
    del im
    png_paths.append(out)
    print("card:", name)

# print PDF from per-page PDFs
writer = PdfWriter()
for s in SVGS:
    data = cairosvg.svg2pdf(url=s)
    reader = PdfReader(io.BytesIO(data))
    for pg in reader.pages:
        writer.add_page(pg)
print_pdf = os.path.join(BASE, "Lucerna-VOL10-ja-zh-tw.pdf")
with open(print_pdf, "wb") as fh:
    writer.write(fh)
print("print PDF:", print_pdf, os.path.getsize(print_pdf))
