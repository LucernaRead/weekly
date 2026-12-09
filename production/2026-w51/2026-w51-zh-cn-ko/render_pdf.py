# -*- coding: utf-8 -*-
"""Build the print PDF page by page in separate subprocesses (low memory),
then merge the single-page PDFs with pypdf. Scratch lives under the core
dir (never /tmp) and is deleted after the merge."""
import os, subprocess, sys, glob, shutil
from pypdf import PdfWriter, PdfReader

BASE = os.path.expanduser("/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-ko")
SCR = os.path.join(BASE, "scratch-pdf")
os.makedirs(SCR, exist_ok=True)
SVGS = sorted(glob.glob(os.path.join(BASE, "svg", "*.svg")))
assert len(SVGS) == 8, SVGS
PY = "/home/hatch/workspace/weekly-git/tools/venv/bin/python"
ONE = ("import cairosvg,sys; open(sys.argv[2],'wb').write(cairosvg.svg2pdf(url=sys.argv[1]))")
pages = []
for s in SVGS:
    out = os.path.join(SCR, os.path.splitext(os.path.basename(s))[0] + ".pdf")
    r = subprocess.run([PY, "-c", ONE, s, out], capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout, r.stderr); sys.exit(f"svg2pdf failed for {s}")
    pages.append(out)
    print("pdf page:", os.path.basename(out), os.path.getsize(out), flush=True)
writer = PdfWriter()
for pg in pages:
    reader = PdfReader(pg)
    for p in reader.pages:
        writer.add_page(p)
print_pdf = os.path.join(BASE, "Lucerna-VOL8-zh-cn-ko.pdf")
with open(print_pdf, "wb") as fh:
    writer.write(fh)
print("print PDF:", print_pdf, os.path.getsize(print_pdf))
shutil.rmtree(SCR)
print("scratch removed")
