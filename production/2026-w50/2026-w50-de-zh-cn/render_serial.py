# -*- coding: utf-8 -*-
"""Serial render for W50 DE core: one page per process (low-memory VM).
Usage: render_serial.py [p1|p2|...|p8|pdf] — renders one card PNG (+one-page
PDF for `pdf` mode) or, with `pdf`, merges the 8 one-page PDFs into the
print PDF. Memory is re-checked by the caller before each invocation."""
import os, sys, glob
ED = os.path.dirname(os.path.abspath(__file__))
SVG = os.path.join(ED, "svg")
CARDS = os.path.join(ED, "cards")
os.makedirs(CARDS, exist_ok=True)
import cairosvg
from pypdf import PdfWriter

PAGES = ["p1-front", "p2-leben", "p3-kultur", "p4-sport",
         "p5-jugend", "p6-vertiefung", "p7-sprache", "p8-uebungen"]

def render_one(name):
    """Card PNG only (no tmp PDF on disk — quota is at the edge)."""
    src = os.path.join(SVG, name + ".svg")
    out = os.path.join(CARDS, name + ".png")
    cairosvg.svg2png(url=src, write_to=out, output_width=1950)
    print("card:", out, os.path.getsize(out))

def merge_pdf():
    """Render all 8 page PDFs in memory (BytesIO, no tmp files) and
    write the merged print PDF directly."""
    import io
    writer = PdfWriter()
    streams = []
    for name in PAGES:
        src = os.path.join(SVG, name + ".svg")
        bio = io.BytesIO(cairosvg.svg2pdf(url=src))
        streams.append(bio)
        writer.append(bio)
        print("page pdf in memory:", name, bio.getbuffer().nbytes)
    pp = os.path.join(ED, "Die-Lucerna-VOL7-de-zh-cn.pdf")
    with open(pp, "wb") as f:
        writer.write(f)
    print("print PDF:", pp, os.path.getsize(pp))

if __name__ == "__main__":
    arg = sys.argv[1]
    if arg == "pdf":
        merge_pdf()
    else:
        assert arg in PAGES, arg
        render_one(arg)
