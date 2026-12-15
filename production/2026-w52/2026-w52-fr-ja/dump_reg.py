# -*- coding: utf-8 -*-
"""Dump exercise registry by running content files in one process."""
import runpy, os, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for f in ["content12.py","content34.py","content56.py","content7.py","content8.py"]:
    runpy.run_path(f, run_name="__main__")
import bslib4
print(json.dumps(bslib4.REG, ensure_ascii=False, indent=1))
print("TOTAL", len(bslib4.REG))
