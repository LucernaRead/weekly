# -*- coding: utf-8 -*-
"""Render ES W52 es-ko edition (VOL.9): svg -> cards PNG -> print PDF -> web PDF.
Print and web PDFs are then JPEG-recompressed in place via tools/flate_to_jpeg.py
(same dimensions, text layer untouched). Caller must hold tools/render.lock.d.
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
print_path=os.path.join(BASE,"La-Lucerna-VOL9-es-ko.pdf")
with open(print_path,"wb") as fh: w.write(fh)
print("print PDF raw:",print_path,os.path.getsize(print_path))
tools="/home/hatch/workspace/weekly-git/tools"
web_path=os.path.join(BASE,"La-Lucerna-VOL9-es-ko-web.pdf")
r=subprocess.run([sys.executable,os.path.join(tools,"webpdf.py"),SVG_DIR,web_path],capture_output=True,text=True)
print(r.stdout); print(r.stderr,file=sys.stderr)
if r.returncode!=0: raise SystemExit(f"webpdf.py failed: {r.returncode}")
print("web PDF raw:",web_path,os.path.getsize(web_path))
fat_dir=os.environ.get("FAT_DIR")
if fat_dir:
    os.makedirs(fat_dir,exist_ok=True)
    for path in (print_path,web_path):
        shutil.copy2(path,os.path.join(fat_dir,os.path.basename(path).replace(".pdf",".fat.pdf")))
for path in (print_path,web_path):
    tmp=path+".jpg.pdf"
    r=subprocess.run([sys.executable,os.path.join(tools,"flate_to_jpeg.py"),"--quality","80",path,tmp],capture_output=True,text=True)
    print(r.stdout); print(r.stderr,file=sys.stderr)
    if r.returncode!=0: raise SystemExit(f"flate_to_jpeg failed: {r.returncode}")
    shutil.move(tmp,path); print("jpeg-recompressed:",path,os.path.getsize(path))
