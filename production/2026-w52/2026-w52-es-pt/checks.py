# -*- coding: utf-8 -*-
"""Edition checks: badge, footer, TO-FILL count, no CJK ideographs in SVG text."""
import pathlib, re
ED=pathlib.Path(__file__).parent
svgs=sorted((ED/"svg").glob("*.svg")); assert len(svgs)==8, svgs
alltext=""
for s in svgs:
    t=s.read_text(); alltext+=t
    assert "EXPLICA\u00c7\u00d5ES EM PORTUGU\u00caS" in t, s
assert alltext.count("TEXTOS EM ESPANHOL")==9, alltext.count("TEXTOS EM ESPANHOL")
assert alltext.count("TO-FILL")==10, alltext.count("TO-FILL")
visible=" ".join(re.findall(r"<text\b[^>]*>(.*?)</text>", alltext, re.S))
cjk=re.findall(r"[\u4e00-\u9fff]", visible)
assert not cjk, cjk[:10]
norm=" ".join((ED/"2026-w52-es-pt.text.md").read_text().split())
assert "no imprime esca\u00f1os por partido como resultado oficial" in norm
absx=(ED/"ABSTRACT.txt").read_text()
assert absx.count("\n")==1 and chr(34) not in absx
print("checks PASS: 8 svg, badge/footer pt, TO-FILL 10, CJK ideographs 0, abstract 1 line no quotes")
