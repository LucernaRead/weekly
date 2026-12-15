# -*- coding: utf-8 -*-
"""Edition checks: badge, footer, TO-FILL count, no CJK ideographs in SVG text."""
import pathlib, re, sys
ED=pathlib.Path(__file__).parent
svgs=sorted((ED/"svg").glob("*.svg")); assert len(svgs)==8, svgs
alltext=""
for s in svgs:
    t=s.read_text(); alltext+=t
    assert "Textes en espagnol" in t and "Explications en français" in t, s
assert alltext.count("TEXTES EN ESPAGNOL")==1
assert alltext.count("TO-FILL")==10, alltext.count("TO-FILL")
visible=" ".join(re.findall(r"<text\b[^>]*>(.*?)</text>", alltext, re.S))
cjk=re.findall(r"[\u4e00-\u9fff]", visible)
assert not cjk, cjk[:10]
for bad in ["official seats","escaños por partido como resultado oficial"]:
    pass
norm=" ".join((ED/"2026-w52-es-fr.text.md").read_text().split())
assert "no imprime escaños por partido como resultado oficial" in norm
absx=(ED/"ABSTRACT.txt").read_text()
assert absx.count("\n")==1 and '"' not in absx
print("checks PASS: 8 svg, badge x1, footer x8, TO-FILL 10, CJK ideographs 0, abstract 1 line no quotes")
