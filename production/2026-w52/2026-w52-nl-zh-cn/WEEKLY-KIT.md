# WEEKLY-KIT — W52 nl-zh-cn, De Lucerna VOL.9 (21–27 December 2026)

Fan-out edition (target nl × reader zh-cn). 8 pages, 150 exercises, A2–B2.
Takeover build 2026-12-14 EST: predecessor errored after SVG build+gates,
before render; audited trustworthy and continued, not rebuilt (detail in
proofread-round1.md). Dutch core layer frozen verbatim; core explanation
layer is already Simplified Chinese, so only furniture pairing changed:
P1 subtitle 荷兰语正文/简体中文讲解 and footer 正文荷兰语/讲解简体中文
on all 8 pages. Simplified native, never converted from Traditional.
D2 trailing-space fix ported into svglib.py. TO-FILL 9 printed verbatim
(T1, T2×2, T3×2, T4, T5, T6, T7). Not published; independent proofread
required before any insert.

## Core verification
Core-nl FINAL (proofread-round3-independent.md, zero findings). Four SHA
recomputed at takeover and matched core KIT: text
0d6a19436e56e4ec1042705b0ae423cb1ae6df8e2c8864d61865f72c108c0e40
(49,537 B); print
bcfa72d20dd3d09723cecc3f84f6c3c2f420d36112d1c714bba4b4f0bd31ccbe
(2,245,521 B); web
fcbff0771a7318386887cf22a387ffd8977b57659f56061439651f5b42c8a507
(833,579 B); ABSTRACT
93bce39772fb265a945aa330058d9385d1b5e5ea5c17c452d844e8fbaca93176
(506 B). Contents, TO-FILL T1–T7, promises, image credits as core KIT.
Key facts: Serious Request Glazen Huis closes Thu 24 Dec 20:00;
Top 2000 from Fri 25 Dec 00:00 to old year's eve.

## Registry
TOTAL 150. Levels A2 47, B1 71, B2 32. Pages 10/18/18/18/18/18/12/38.
Types: 完成句子 64, 单选 45, 词汇配对 8, 判断对错 7, 造句 8,
完形单选 13, 翻译 4, 写作 1. Registry TSV identical to core;
keydiff=[] (p8 compare and registry).

## Build / repro commands
Scratch: hidden_files/w52/scratch-fanout-nl-zh-cn/ (map.json 2 furniture
rules + apply_map.py two-phase; patch_svglib.py D2 port; export_text.py;
render_driver.py lock+memory gate 1ms poll; gate logs).
```
cd production/2026-w52/2026-w52-nl-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry-edition.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/render_driver.py
# render.py + tools/webpdf.py under render.lock.d; flate_to_jpeg q80 both
cd ../../tools
./venv/bin/python freeze.py baseline --build ../production/2026-w52/core-nl --core-svg ../production/2026-w52/core-nl/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w52/core-nl/svg --edition-svg ../production/2026-w52/2026-w52-nl-zh-cn/svg --json <scratch>/freeze-diff.json
./venv/bin/python p8.py compare --core-p8 ../production/2026-w52/core-nl/svg/p8-toets.svg --edition-p8 ../production/2026-w52/2026-w52-nl-zh-cn/svg/p8-toets.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w52/2026-w52-nl-zh-cn/svg --core ../production/2026-w52/core-nl/svg
./venv/bin/python boxtitle_check.py ../production/2026-w52/2026-w52-nl-zh-cn --json-dir <scratch>
./venv/bin/python spill_sweep.py ../production/2026-w52/2026-w52-nl-zh-cn --json-dir <scratch>
```

## Measurements (this edition, measured)
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE.
  Flows: P1-headline 1465/1828, P1-quiz 2491/2560, P2-feature 1462/1540,
  P3-feature 1490/1540, P4-feature 1407/1560, P5-main 1328/1560,
  P6-main 1289/1560, P8-keys 2413/2560.
- P8 last answer baseline MEASURED from SVG text nodes: y=2535.64
  (same as core), footer 2624. Answers min font 13.5 SVG units;
  PyMuPDF print PDF min font P1–P7 11.62 pt, P8 10.12 pt.
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
  freeze diff: 0 added Latin strings (Dutch frozen); added CJK 118, all
  footer/subtitle pairing furniture. STRICT-CJK flag expected here
  because reader furniture adds Simplified characters core lacks in
  those two strings; no other CJK added.
- p8 compare CLEAN: core 150 noted, edition 150 noted, missing=[],
  extra=0, keydiff=[].
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0. boxtitle:
  25 titles, 330 body lines, 0 DEFECT / 0 OBSERVE. spill: 26 boxes,
  0 SPILL, 78 OBSERVE. CJK↔Latin adhesion scan: 0 candidates.
- Render under render.lock.d (claimed avail 627 MB ≥500), own lock
  released. Print raw 5,398,248 B → flate_to_jpeg q80 2,253,023 B.
  Web raw 2,161,510 B → q80 840,999 B. Render diff raw vs q80 (72 dpi
  mean): print 0.000083, web 0.000140 (≤0.0005, q80 kept).
- pdftotext print == web byte-identical, 50,622 B each; q80 text also
  identical to raw both. TO-FILL count in web text: 9. Both PDFs
  8 pages, 1462.5×2025 pt. pdffonts web: Newsreader,
  UnifrakturMaguntia, Noto Sans/Serif CJK SC subsets (SC faces only).
- Dates/weekdays verified TZ=Europe/Amsterdam date -d (21 Mon, 24 Thu,
  25 Fri, 27 Sun, 15 Tue). 8 cards viewed, clean; P1 badge + footer
  pairing visible. Self-proofread: proofread-round1.md (not FINAL).

## Edition four SHA
- text 2026-w52-nl-zh-cn.text.md 51,938 B
  c4de5cbbedc5d3304e5946b4cdb8130f4dc6b9ad106a29f8316f41e44ebcb1cf
- print De-Lucerna-VOL9.pdf 2,253,023 B
  aa39829496bf0f1d0c902e7fa5e73247f8ec4654e9b4c25c0b9981f79ac4a471
- web De-Lucerna-VOL9-web.pdf 840,999 B
  3a41e874dfc810bb29593261a15998032e87532a98813ae3643dcad1f9636a0e
- ABSTRACT.txt 542 B (Simplified Chinese, single line, no ASCII quotes)
  391abb7ae597b868e84d4763a34a8a64ad8beb6ea79db8a1f835e7da0aca7f41

## Files
content12/34/56/7/8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py, assets/ (8 photos + moth, as core), svg/ (8), cards/ (8),
De-Lucerna-VOL9.pdf, De-Lucerna-VOL9-web.pdf, 2026-w52-nl-zh-cn.text.md,
ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md, proofread-round1.md.
No git operations; index.json untouched; weekly-direct untouched.
