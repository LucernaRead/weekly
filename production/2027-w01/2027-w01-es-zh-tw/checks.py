# -*- coding: utf-8 -*-
"""Edition checks: badge, footer, TO-FILL count, no simplified-only chars
in visible SVG text, abstract shape. Run from the edition dir (svg/ present)."""
import pathlib, re
ED = pathlib.Path(__file__).parent
svgs = sorted((ED / "svg").glob("*.svg")); assert len(svgs) == 8, svgs
alltext = ""
for s in svgs:
    t = s.read_text(encoding="utf-8"); alltext += t
    assert "正文西班牙語" in t and "講解繁體中文" in t, s
assert alltext.count("給繁體中文讀者的版本") == 1
assert alltext.count("TO-FILL") == 11, alltext.count("TO-FILL")
visible = " ".join(re.findall(r"<text\b[^>]*>(.*?)</text>", alltext, re.S))
simp = set("语周报讲译注头条讯录练题号数图读选国饼蚕纸随从阳级单场负签费频轮这说过写给吗欢馅无两来历档马罗亚将们对应奖张欧词汇释义则词见闪电问节车发终点广")
left = sorted(set(re.findall(r"[\u4e00-\u9fff]", visible)) & simp)
assert not left, left
absx = (ED / "ABSTRACT.txt").read_text(encoding="utf-8")
assert absx.count("\n") == 1 and '"' not in absx
print("checks PASS: 8 svg, badge x1, footer x8, TO-FILL 11, simplified-only 0, abstract 1 line no quotes")
