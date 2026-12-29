# -*- coding: utf-8 -*-
"""Edition checks: badge, footer, TO-FILL count, no CJK ideographs in SVG text."""
import pathlib, re
ED = pathlib.Path(__file__).parent
svgs = sorted((ED/"svg").glob("*.svg")); assert len(svgs) == 8, svgs
alltext = ""
for s in svgs:
    t = s.read_text(); alltext += t
    assert "TEXTOS EM ESPANHOL" in t and "EXPLICAÇÕES EM PORTUGUÊS" in t, s
assert alltext.count("A EDIÇÃO PARA OS LEITORES PORTUGUESES") == 1
assert alltext.count("TO-FILL") == 11, alltext.count("TO-FILL")
visible = " ".join(re.findall(r"<text\b[^>]*>(.*?)</text>", alltext, re.S))
cjk = re.findall(r"[\u4e00-\u9fff]", visible)
assert not cjk, cjk[:10]
absx = (ED/"ABSTRACT.txt").read_text()
assert absx.count("\n") == 1 and '"' not in absx
print("checks PASS: 8 svg, badge x1, footer x8, TO-FILL 11, CJK ideographs 0, abstract 1 line no quotes")
