# -*- coding: utf-8 -*-
"""Dump the exercise registry (number, page, level, type, key, note).
Rebuilds the SVGs in-process (same order as run.py) so REG accumulates,
then prints one line per exercise. Usage: python dump_reg.py [out.tsv]
"""
import runpy, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for f in ["content12.py","content34.py","content56.py","content7.py","content8.py"]:
    runpy.run_path(f,run_name="__main__")
import bslib4
lines=["n\tpage\tlevel\ttype\tkey\tnote"]
for e in bslib4.REG:
    lines.append(f"{e['n']}\t{e['page']}\t{e['level']}\t{e['type']}\t{e['key']}\t{e['note']}")
out="\n".join(lines)+"\n"
if len(sys.argv)>1:
    open(sys.argv[1],"w",encoding="utf-8").write(out)
else:
    sys.stdout.write(out)
print("TOTAL",len(bslib4.REG),file=sys.stderr)
