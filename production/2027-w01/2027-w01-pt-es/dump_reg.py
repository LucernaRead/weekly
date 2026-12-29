# -*- coding: utf-8 -*-
"""Dump the exercise registry (run after run.py in the same process is not
possible; this re-runs the content files and prints REG as TSV)."""
import runpy, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for f in ["content12.py", "content34.py", "content56.py", "content7.py", "content8.py"]:
    runpy.run_path(f, run_name="__main__")
import bslib4
for e in bslib4.REG:
    print(f"{e['n']}\tp{e['page']}\t{e['level']}\t{e['type']}\t{e['key']}\t{e['note']}")
print("TOTAL", len(bslib4.REG), file=sys.stderr)
