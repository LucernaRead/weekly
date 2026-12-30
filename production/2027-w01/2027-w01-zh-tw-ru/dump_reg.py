# -*- coding: utf-8 -*-
"""Dump the exercise registry as JSON (run content modules in-process)."""
import runpy, json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for f in ["content12.py", "content34.py", "content56.py", "content7.py", "content8.py"]:
    runpy.run_path(f, run_name="__main__")
import bslib4
from collections import Counter
reg = bslib4.REG
mcq = Counter(e["key"] for e in reg if e["key"] in ("A", "B", "C"))
print(json.dumps({"total": len(reg),
                  "by_level": dict(Counter(e["level"] for e in reg)),
                  "by_page": dict(sorted(Counter(e["page"] for e in reg).items())),
                  "by_type": dict(Counter(e["type"] for e in reg)),
                  "mcq_keys": dict(sorted(mcq.items())),
                  "entries": reg}, ensure_ascii=False, indent=1))
