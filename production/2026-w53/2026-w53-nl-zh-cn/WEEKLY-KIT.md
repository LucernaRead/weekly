# WEEKLY-KIT — W53 nl-zh-cn, De Lucerna VOL.10 (28 December 2026–3 January 2027)

Fan-out edition (target nl × reader zh-cn). 8 pages, 150 exercises, A2–B2.
Built 2026-12-22. Dutch core layer frozen verbatim; core explanation layer
is already Simplified Chinese (Dutch core convention), so only furniture
pairing changed, as W52 nl-zh-cn: P1 subtitle 荷兰语正文　简体中文讲解 —
为中文读者编写的版本 and footer 正文荷兰语　讲解简体中文 on all 8 pages.
Simplified native, never converted from Traditional. D2 trailing-space fix
ported into svglib.py. Three Chinese gloss shortenings for kinsoku wraps
(P1 bridge 禁令/冬泳， P1 cijfers （12月31日跨年）, P7 时间开头时动词第二位、
主语在后）; no Dutch text changed. TO-FILL 8 printed verbatim (T1×2, T2×2,
T3, T4, T5, T6). Not published; independent proofread required before insert.
Excerpt for insert (donor nl-en/nl-de frontmatter, verbatim): "Dit jaar
steekt Nederland zelf geen vuurwerk af. Donderdag 31 december is
oudejaarsavond, de eerste jaarwisseling met het landelijke
vuurwerkverbod. Sinds 1 augustus 2026 mag je als particulier geen F2-,
F3- en F4-vuurwerk meer kopen, bezitten of afsteken." exercises=150.

## Core verification
Core-nl FINAL (proofread-round6-independent.md, zero findings). Four SHA
recomputed at start and end, matched core KIT, core unmodified: text
cfed4e31e428808d49a4fa25b9c22fe8dc921673607b7b9ac1269b1df7daeda0
(51,165 B); print
a3c6c290043c7d8041b8edbf1fb0bdd12d43d325ffeed3cc0224e354b178ec72
(2,299,383 B); web
370eab49d62cb2e20494ddd696b91dd55b4522373a12ad5232921062924b1857
(825,757 B); ABSTRACT
5bfda8911e105e3a5092daf04697a2ab601c8f4fac187402f9f6ed1b697bc799
(531 B). Contents, TO-FILL T1–T6, W52 promises, image credits as core KIT.

## Registry
TOTAL 150. Levels A2 46, B1 72, B2 32. Pages 10/18/18/18/18/18/12/38.
Types: 完成句子 64, 单选 45, 词汇配对 8, 判断对错 7, 造句 8,
完形单选 13, 翻译 4, 写作 1. Registry TSV byte-identical to core;
answers three-way (registry / P8 print / core) 150/150, keydiff=[].

## Build / repro commands
Scratch: hidden_files/w53/scratch-fanout-nl-zh-cn/ (map.json 3 rules +
apply_map.py two-phase count-verified; kinsoku fix via exec Python replace
with count asserts; export_text.py; render_driver.py lock+memory gate;
gate logs; stale core outputs moved there, not deleted).
```
cd production/2026-w53/2026-w53-nl-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry-edition.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/render_driver.py
# render.py + tools/webpdf.py under render.lock.d; flate_to_jpeg q80 both;
# font_dedup.py on print q80
cd ../../tools
./venv/bin/python freeze.py baseline --build ../production/2026-w53/core-nl --core-svg ../production/2026-w53/core-nl/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w53/core-nl/svg --edition-svg ../production/2026-w53/2026-w53-nl-zh-cn/svg --json <scratch>/freeze-diff.json
./venv/bin/python p8.py compare --core-p8 ../production/2026-w53/core-nl/svg/p8-toets.svg --edition-p8 ../production/2026-w53/2026-w53-nl-zh-cn/svg/p8-toets.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w53/2026-w53-nl-zh-cn/svg --core ../production/2026-w53/core-nl/svg
./venv/bin/python boxtitle_check.py ../production/2026-w53/2026-w53-nl-zh-cn --json-dir <scratch>
./venv/bin/python spill_sweep.py ../production/2026-w53/2026-w53-nl-zh-cn --json-dir <scratch>
./venv/bin/python <scratch>/kinsoku2.py
```

## Measurements (this edition, measured)
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE.
  Flows: P1-headline 1437/1828, P1-quiz 2491/2560, P2-feature 1360/1540,
  P3-feature 1517/1540, P4-feature 1223/1560, P5-main 1511/1560,
  P6-main 1475/1560, P8-keys 2427/2560.
- P8 last answer baseline MEASURED from SVG text nodes: y=2537.3
  (same as core), footer rule 2596. Answers min font 13.5 SVG units;
  PyMuPDF print PDF min font P1–P7 11.62 pt, P8 10.12 pt.
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
  freeze diff: added CJK 118 (all furniture pairing); added Latin 4
  strings, adjudicated rewrap fragments of the same Dutch words at the
  three kinsoku gloss shortenings (· de / Nieuwjaarsduik split, P7
  likewise) — source diff vs core shows zero Dutch text change.
- p8 compare CLEAN: core 150 noted, edition 150 noted, missing=[],
  extra=0, keydiff=[] (note-set equality).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0. boxtitle:
  25 titles, 331 body lines, 0 DEFECT / 0 OBSERVE. spill: 26 boxes,
  0 SPILL, 79 OBSERVE.
- Chinese kinsoku full scan (visual lines, scratch kinsoku2.py): 0 hits
  after 3 gloss fixes (initial: P1 ）punct-only line, P7 ：line-start,
  P1 bridge · line-start). Remaining 4 Dutch-only frozen-core wraps
  adjudicated out of Chinese scope: P2 【 at TO-FILL line end, · C.
  option separators P3/P5/P7.
- Explanation layer: all Simplified Chinese, qualifiers kept （据媒体，
  单例油球， 整票/半票， 今年已25位， 14%是观众猜测不是证据，
  建议不是禁令， 示例信非真实来信， chart source bron: Nederlandse
  Loterij + 真实数据）; no Dutch explanation residue (captions are
  target-language core per SOP §6); Traditional-only probe {} in
  .text.md; no simplified/traditional mixing.
- .text.md internal-semantics grep all 0: serif/sans standalone lines,
  hex colours, font names (3 fonteintjes false positives), saved,/
  TOTAL exercises/MODEL words/exercises so far/flow[, SOP/proofread/
  lint/scratch; duplicated long lines are the 2 legitimately repeated
  Foto credit lines. TO-FILL count 8.
- Render under render.lock.d (owner w53-nl-zh-cn-builder, claimed
  MemAvailable 1096 MB ≥500, own lock released). Print raw 4,078,116 B
  → flate_to_jpeg q80 2,306,774 B → font_dedup 1,108,969 B. Web raw
  1,417,691 B → q80 832,910 B. Render diff raw vs final (72 dpi mean):
  print worst 0.000184 / mean 0.000086, web worst 0.000303 / mean
  0.000141 (≤0.0005, q80 kept).
- pdftotext print == web == fat == web-raw byte-identical, 52,162 B
  each, >0. Both PDFs 8 pages, 1462.5×2025 pt. pdffonts print/web:
  Newsreader, UnifrakturMaguntia, Noto Sans/Serif CJK SC subsets only
  (SC faces only, no TC/JP/KR), all embedded with ToUnicode.
- Dates/weekdays verified TZ=Europe/Amsterdam date -d (28 Dec Mon,
  31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 4 Jan Mon, 8 Jan Fri).
- 8 cards viewed in full, clean; P1 badge + footer pairing visible,
  SC glyph forms correct, no overflow/overlap/footer intrusion.
- Self-proofread: proofread-round1.md (not FINAL).

## Edition four SHA
- text 2026-w53-nl-zh-cn.text.md 51,617 B
  518c6b447be6352c397415982f34802b7478d3946604031adb4f2df51bbebad5
- print De-Lucerna-VOL10.pdf 1,108,969 B
  4a6261f988e4244cf178bb872dee7a68841a7956c8aefd3592651515cca54d83
- web De-Lucerna-VOL10-web.pdf 832,910 B
  33f246a9af564875b20a930d89913ed316fc633100d77342d32dd017274715a7
- ABSTRACT.txt 521 B (Simplified Chinese, single line, no ASCII quotes)
  0e00b91bff70f620159a17fd4e3c7496dcec996f9010e3a80d3789bb0230939a

## Files
content12/34/56/7/8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py, assets/ (8 photos + moth, as core), svg/ (8), cards/ (8),
De-Lucerna-VOL10.pdf, De-Lucerna-VOL10-web.pdf, 2026-w53-nl-zh-cn.text.md,
ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md, proofread-round1.md.
No git operations; index.json untouched; weekly-direct untouched.
