# -*- coding: utf-8 -*-
"""Render ES-JA W52 edition (VOL.9): svg -> cards PNG -> print PDF -> web PDF.
Print: flate_to_jpeg q80 + font_dedup. Web: flate_to_jpeg q85 (q80 worst-page
render diff exceeds 0.0005 gate for JP editions; see WEEKLY-KIT). Raw PDFs kept
in scratch for diff measurement. Caller must hold tools/render.lock.d.
"""
import os, io, glob, subprocess, sys, shutil
import cairosvg
from pypdf import PdfWriter, PdfReader
BASE=os.path.dirname(os.path.abspath(__file__))
SVG_DIR=os.path.join(BASE,"svg"); CARDS=os.path.join(BASE,"cards")
os.makedirs(CARDS,exist_ok=True)
svgs=sorted(glob.glob(os.path.join(SVG_DIR,"*.svg"))); assert len(svgs)==8,svgs
page_pdfs=[]
for s in svgs:
    name=os.path.splitext(os.path.basename(s))[0]
    cairosvg.svg2png(url=s,write_to=os.path.join(CARDS,name+".png"),output_width=1950,output_height=2700)
    page_pdfs.append(cairosvg.svg2pdf(url=s)); print("rendered",name)
w=PdfWriter()
for b in page_pdfs:
    for pg in PdfReader(io.BytesIO(b)).pages: w.add_page(pg)
tools="/home/hatch/workspace/weekly-git/tools"
scratch="/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-es-ja"
os.makedirs(scratch,exist_ok=True)
def run_tool(args,label):
    r=subprocess.run([sys.executable]+args,capture_output=True,text=True)
    print(r.stdout); print(r.stderr,file=sys.stderr)
    if r.returncode!=0: raise SystemExit(f"{label} failed: {r.returncode}")
print_raw=os.path.join(scratch,"print-raw.pdf")
with open(print_raw,"wb") as fh: w.write(fh)
print("print PDF raw:",print_raw,os.path.getsize(print_raw))
print_q80=os.path.join(scratch,"print-q80.pdf")
run_tool([os.path.join(tools,"flate_to_jpeg.py"),"--quality","80",print_raw,print_q80],"flate_to_jpeg print")
print_path=os.path.join(BASE,"La-Lucerna-VOL9-es-ja.pdf")
run_tool([os.path.join(tools,"font_dedup.py"),print_q80,print_path],"font_dedup")
print("print PDF final:",print_path,os.path.getsize(print_path))
web_raw=os.path.join(scratch,"web-raw.pdf")
run_tool([os.path.join(tools,"webpdf.py"),SVG_DIR,web_raw],"webpdf.py")
print("web PDF raw:",web_raw,os.path.getsize(web_raw))
web_path=os.path.join(BASE,"La-Lucerna-VOL9-es-ja-web.pdf")
run_tool([os.path.join(tools,"flate_to_jpeg.py"),"--quality","85",web_raw,web_path],"flate_to_jpeg web q85")
print("web PDF final q85:",web_path,os.path.getsize(web_path))
