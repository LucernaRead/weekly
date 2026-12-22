# WEEKLY-KIT — W53 nl-zh-tw, De Lucerna VOL.10 (28 December 2026–3 January 2027)

Fan-out edition (target nl × reader zh-tw). 8 pages, 150 exercises, A2–B2.
Built 2026-12-22. Dutch core layer frozen verbatim; explanation layer
authored natively in Traditional Chinese (Taiwan usage: 煙火/彩券/克漏字單選/
詞彙配對/主詞/受詞/現在完成式/機率/國定假日/牛奶桶/範例信/麵包店大排長龍),
never converted from the Simplified core gloss layer and not derived from
nl-zh-cn (its slot inventory only). Furniture as W52 nl-zh-tw: 荷蘭語週報,
P1 荷蘭語正文　繁體中文講解 — 為繁體中文讀者編寫的版本, footer
正文荷蘭語　講解繁體中文 + 第N版／共8版 on all 8 pages. TC font faces
(svglib _tc_index, Noto Serif/Sans CJK TC); D2 trailing-space fix ported.
Source qualifiers kept as half-sentences (據媒體, 單一店家例子, 整張/半張,
今年已產生25位, 14%是觀眾猜測不是證據, 建議不是禁令, 範例信非真實來信,
chart bron: Nederlandse Loterij + 真實數據). TO-FILL 8 printed verbatim
(T1×2, T2×2, T3, T4, T5, T6). Not published; independent proofread required.
Excerpt for insert (donor nl-en, verbatim): "Dit jaar steekt Nederland zelf
geen vuurwerk af. Donderdag 31 december is oudejaarsavond, de eerste
jaarwisseling met het landelijke vuurwerkverbod. Sinds 1 augustus 2026 mag
je als particulier geen F2-, F3- en F4-vuurwerk meer kopen, bezitten of
afsteken." exercises=150.

## Core verification
Core-nl FINAL (proofread-round6-independent.md, zero findings). Four SHA
recomputed at start and end, matched core KIT, core unmodified: text
cfed4e31e428808d49a4fa25b9c22fe8dc921673607b7b9ac1269b1df7daeda0 (51,165 B);
print a3c6c290043c7d8041b8edbf1fb0bdd12d43d325ffeed3cc0224e354b178ec72
(2,299,383 B); web
370eab49d62cb2e20494ddd696b91dd55b4522373a12ad5232921062924b1857 (825,757 B);
ABSTRACT 5bfda8911e105e3a5092daf04697a2ab601c8f4fac187402f9f6ed1b697bc799
(531 B). Contents, TO-FILL T1–T6, W52 promises, image credits as core KIT.

## Registry
TOTAL 150. Levels A2 46, B1 72, B2 32. Pages 10/18/18/18/18/18/12/38.
Types: 完成句子 64, 單選 45, 詞彙配對 8, 判斷對錯 7, 造句 8,
克漏字單選 13, 翻譯 4, 寫作 1. Registry n/page/level identical to core
150/150; keydiff only 137/138 (翻譯題繁體答案) and 150 (開放題範文標籤).

## Build / repro commands
Scratch: hidden_files/w53/scratch-fanout-nl-zh-tw/ (build_map.py +
map.json 348 rules/732 replacements + apply_map.py two-phase
count-verified; fix1.py/fix2.py kinsoku/native fixes via exec Python with
count asserts; export_text.py; render_driver.py lock+memory gate;
kinsoku2.py; gate logs; stale core outputs in stale-core/, not deleted;
QC in qc/, no f-prefixed frames).
```
cd production/2026-w53/2026-w53-nl-zh-tw
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry-edition.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/render_driver.py
# render.py + tools/webpdf.py under render.lock.d; flate_to_jpeg q80 both;
# font_dedup.py on print q80
cd ../../tools
./venv/bin/python freeze.py baseline --build ../production/2026-w53/core-nl --core-svg ../production/2026-w53/core-nl/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w53/core-nl/svg --edition-svg ../production/2026-w53/2026-w53-nl-zh-tw/svg --json <scratch>/freeze-diff.json
./venv/bin/python p8.py compare --core-p8 ../production/2026-w53/core-nl/svg/p8-toets.svg --edition-p8 ../production/2026-w53/2026-w53-nl-zh-tw/svg/p8-toets.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w53/2026-w53-nl-zh-tw/svg --core ../production/2026-w53/core-nl/svg
./venv/bin/python boxtitle_check.py ../production/2026-w53/2026-w53-nl-zh-tw --json-dir <scratch>
./venv/bin/python spill_sweep.py ../production/2026-w53/2026-w53-nl-zh-tw --json-dir <scratch>
./venv/bin/python <scratch>/kinsoku2.py ../production/2026-w53/2026-w53-nl-zh-tw
```

## Measurements (this edition, measured)
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE.
  Flows: P1-headline 1386/1828, P1-quiz 2491/2560, P2-feature 1360/1540,
  P3-feature 1517/1540, P4-feature 1223/1560, P5-main 1511/1560,
  P6-main 1475/1560, P8-keys 2427/2560. Model 90 words.
- P8 last answer baseline MEASURED from SVG text nodes: y=2537.3
  (same as core), footer rule 2596. Answers min font 13.5 SVG units;
  PyMuPDF print PDF min font P1–P7 11.62 pt, P8 10.12 pt.
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
  freeze diff: added CJK 903 (Traditional explanation rewrite + furniture);
  added Latin 8 strings, adjudicated rewrap/gloss fragments (F1 , · de,
  Nieuwjaarsduik , 31 december eten we…, Op, begint … te in rewritten
  note) — source diff vs core shows zero Dutch core text change.
- p8 compare CLEAN: core 150 noted, edition 150 noted, missing=[],
  extra=0, keydiff=[137,138] (翻譯題繁體答案; note-set equality 150).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0. boxtitle:
  25 titles, 329 body lines, 0 DEFECT / 0 OBSERVE. spill: 26 boxes,
  0 SPILL, 79 OBSERVE.
- Chinese kinsoku full scan (visual lines, scratch kinsoku2.py): 0 hits
  after 3 gloss shortenings (P1 bridge 禁令/冬泳, P1 cijfers （12月31日跨年）,
  P7 第二動詞不定式在句末/時間開頭動詞第二位）. Remaining 4 Dutch-only
  frozen-core wraps adjudicated out of Chinese scope: P2 【 at TO-FILL
  line end, · C. option separators P3/P5/P7.
- Explanation layer: all Traditional Chinese, qualifiers kept (see head);
  no Dutch explanation residue (captions are target-language core per
  SOP §6); Simplified-only probe {} in SVG, .text.md, ABSTRACT and
  pdftotext; TC faces only, no SC/JP/KR in SVG families or pdffonts.
- .text.md complete (8 page sections from SVG text nodes, incl. P8
  answers) and internal-semantics grep all 0: serif/sans standalone
  lines, hex colours, font names, saved,/TOTAL exercises/MODEL words/
  exercises so far/flow[, SOP/proofread/lint/scratch; duplicated long
  lines are the 2 legitimately repeated Foto credit lines and the
  repeated exercise-header line. TO-FILL count 8.
- Render under render.lock.d (owner w53-nl-zh-tw-builder, claimed
  MemAvailable 2298 MB ≥500, own lock released). Print raw 4,147,381 B
  → flate_to_jpeg q80 2,376,039 B → font_dedup 1,212,306 B. Web raw
  1,521,247 B → q80 936,466 B. Render diff raw vs final (72 dpi mean):
  print worst 0.000184 / mean 0.000086, web worst 0.000303 / mean
  0.000141 (≤0.0005, q80 kept).
- pdftotext print == web == fat == web-raw byte-identical, 52,262 B
  each, >0. Both PDFs 8 pages, 1462.5×2025 pt. pdffonts print/web:
  Newsreader, UnifrakturMaguntia, Noto Sans/Serif CJK TC subsets only
  (TC faces only, no SC/JP/KR), all embedded with ToUnicode.
- Dates/weekdays verified TZ=Europe/Amsterdam date -d (28 Dec Mon,
  31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 4 Jan Mon, 8 Jan Fri,
  10 Jan Sun).
- 8 cards viewed in full, clean; P1 badge + footer pairing visible,
  TC glyph forms correct, no overflow/overlap/footer intrusion.
- Self-proofread: proofread-round1.md (not FINAL).

## Edition four SHA
- text 2026-w53-nl-zh-tw.text.md 51,713 B
  4d8721e9040a6c0525528185a261993056c18419821cc2c003d79fd169b1b2a1
- print De-Lucerna-VOL10.pdf 1,212,306 B
  9fd8a74f536f9719c00d057a11bf7ff5467036eda56c2179c897344969e0a7d9
- web De-Lucerna-VOL10-web.pdf 936,466 B
  71d3c2ab0045851b962bd7b43929ac4f37b11868a554bd14197f2ee5800640c5
- ABSTRACT.txt 524 B (Traditional Chinese, single line, no ASCII quotes)
  a075f4c72bd51afa1aa8459e743cf4bdbedaf7831f287d87ec893cbf656b5fa7

## Files
content12/34/56/7/8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py, assets/ (8 photos + moth, as core), svg/ (8), cards/ (8),
De-Lucerna-VOL10.pdf, De-Lucerna-VOL10-web.pdf, 2026-w53-nl-zh-tw.text.md,
ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md, proofread-round1.md.
No git operations; index.json untouched; weekly-direct untouched.
