# -*- coding: utf-8 -*-
"""Dump the exercise registry: run the five content files in-process
(save() patched to a no-op) and print every registered exercise."""
import os, sys, runpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import bslib4
from svglib import Page
Page.save = lambda self, path: None
for fn in ["content12.py", "content34.py", "content56.py", "content7.py", "content8.py"]:
    runpy.run_path(fn, run_name="__main__")
for e in bslib4.REG:
    print(f"{e['n']}\tp{e['page']}\t{e['level']}\t{e['type']}\t{e['key']}\t{e['note']}")
print("TOTAL", len(bslib4.REG))
