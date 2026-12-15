# -*- coding: utf-8 -*-
"""Dump the exercise registry to JSON (run after run.py in same process via runpy)."""
import runpy, json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for fn in ["content12.py", "content34.py", "content56.py", "content7.py", "content8.py"]:
    runpy.run_path(fn, run_name="__main__")
import bslib4
out = sys.argv[1] if len(sys.argv) > 1 else "reg.json"
with open(out, "w", encoding="utf-8") as fh:
    json.dump(bslib4.REG, fh, ensure_ascii=False, indent=1)
print("wrote", out, len(bslib4.REG))
