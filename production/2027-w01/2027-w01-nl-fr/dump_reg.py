# -*- coding: utf-8 -*-
"""Dump the exercise registry (number, page, level, type, key, note) as TSV.
Run after run.py in the same process order: this script re-runs the content
files via runpy so REG accumulates exactly as in the build."""
import runpy, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for f in ["content12.py", "content34.py", "content56.py", "content7.py", "content8.py"]:
    runpy.run_path(f, run_name="__main__")
import bslib4
out = sys.argv[1] if len(sys.argv) > 1 else "registry.tsv"
with open(out, "w", encoding="utf-8") as fh:
    fh.write("n\tpage\tlevel\ttype\tkey\tnote\n")
    for e in bslib4.REG:
        fh.write(f"{e['n']}\t{e['page']}\t{e['level']}\t{e['type']}\t{e['key']}\t{e['note']}\n")
print("TOTAL", len(bslib4.REG), "->", out)
