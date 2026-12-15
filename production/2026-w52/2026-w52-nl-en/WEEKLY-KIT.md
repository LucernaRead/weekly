# WEEKLY-KIT — W52 nl-en, De Lucerna VOL.9 (21–27 December 2026)

Fan-out edition (target nl × reader en). 8 pages, 150 exercises, A2–B2.
Built 2026-12-14. Dutch core layer byte-identical to core-nl; only the
explanation layer is English (glosses, notes, furniture, instructions,
answer notes, band subs, golden-sentence translations). Sanctioned
exceptions: translation keys 137/138 in English, stems 139/140 in
English with Dutch keys frozen, writing key 150 in English (registry
keydiff [137, 138, 150]; p8 printed-key diff [137, 138]). TO-FILL
markers kept verbatim (9 printed: T1×1, T2×2, T3×2, T4, T5, T6, T7).
Not published; independent proofread required before any insert.

## Core verification
Core FINAL (proofread-round3-independent.md, zero findings). Four SHA
recomputed at start and matched dispatch exactly: text
0d6a19436e56e4ec1042705b0ae423cb1ae6df8e2c8864d61865f72c108c0e40
(49,537 B); print
bcfa72d20dd3d09723cecc3f84f6c3c2f420d36112d1c714bba4b4f0bd31ccbe
(2,245,521 B); web
fcbff0771a7318386887cf22a387ffd8977b57659f56061439651f5b42c8a507
(833,579 B); ABSTRACT
93bce39772fb265a945aa330058d9385d1b5e5ea5c17c452d844e8fbaca93176
(506 B). Contents, TO-FILL T1–T7, W51 promises and image credits as in
core-nl WEEKLY-KIT (unchanged).

## Contents (same as core)
P1 A2 Glazen Huis closes Thu 24 Dec 20:00, Openingsshow 23:00, Top 2000
from Fri 25 Dec 00:00 (ex 1–10). P2 A2 two Christmas days, gourmetten,
solstice Mon 21 Dec 21:50 (11–28). P3 A2→B1 Top 2000 top 10, Jolene
98→10, markets/Light Festival (29–46). P4 B1 Eredivisie MD16 results,
NK Thialf 27–28 Dec, WK darts (47–64). P5 B1 Winter Efteling evening
ticket, short-film day, Robinson, Winter Vol Liefde (65–82). P6 B2
fireworks ban + Belastingplan, real-data chart (83–100). P7 A2/B1/B2
Christmas words, ordinals, als-sentences, clinic, letters, golden
sentences, VOL.10 preview (101–112). P8 assessment + answers
(113–150); model text 92 words.

## Registry
TOTAL 150. Levels A2 47, B1 71, B2 32. Pages 10/18/18/18/18/18/12/38.
Types: Sentence completion 64, Multiple choice 45, Vocabulary matching
8, True or false 7, Sentence building 8, Cloze choice 13, Translation
4, Writing 1. Registry vs core: page/level 150/150, keydiff
[137, 138, 150] (sanctioned, above), typediff 150/150 (translated).

## TO-FILL (9 printed markers, verbatim from core)
T1 Serious Request final amount, due Thu 24 Dec 20:00, NPO 3FM (P1).
T2 Belastingplan Eerste Kamer vote, due Tue 15 Dec, eerstekamer.nl
37.022 (P1 briefs, P6). T3 Van Dale Woord van het Jaar, due Tue 15 Dec
(P2, P7). T4 Dutch-language songs in full Top 2000, list 14 Dec,
nporadio2.nl (P3). T5 Eredivisie standings after MD17, due Sun 20 Dec,
eredivisie.nl (P4). T6 NK day-1 leaders, due Sun 27 Dec, schaatsen.nl
(P4). T7 Dutch darts players into round 3, due Wed 23 Dec (P4).

## Build / repro commands
Scratch: hidden_files/w52/scratch-fanout-nl-en/ (map.json 254 entries
+ apply_map.py two-phase count-verified; patch_svglib.py D2 port +
_D5_READER=latin; export_text.py stub export; render_driver.sh lock +
memory gate, 1 s poll; gate logs).
```
cd production/2026-w52/2026-w52-nl-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry-edition.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py
sh <scratch>/render_driver.sh   # render.py + tools/webpdf.py under lock
# slim: flate_to_jpeg q80 on print and web; pdftotext must stay identical
cd ../../tools
./venv/bin/python freeze.py baseline --build ../production/2026-w52/core-nl --core-svg ../production/2026-w52/core-nl/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w52/core-nl/svg --edition-svg ../production/2026-w52/2026-w52-nl-en/svg --json <scratch>/freeze-diff.json
./venv/bin/python p8.py compare --core-p8 ../production/2026-w52/core-nl/svg/p8-toets.svg --edition-p8 ../production/2026-w52/2026-w52-nl-en/svg/p8-toets.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w52/2026-w52-nl-en/svg --core ../production/2026-w52/core-nl/svg
./venv/bin/python boxtitle_check.py ../production/2026-w52/2026-w52-nl-en --json-dir <scratch>
./venv/bin/python spill_sweep.py ../production/2026-w52/2026-w52-nl-en --json-dir <scratch>
```

## Measurements (final build, 2026-12-14)
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE. Flows:
  P1-headline 1465/1828, P1-quiz 2491/2560, P2-feature 1492/1540,
  P3-feature 1519/1540, P4-feature 1437/1560, P5-main 1328/1560,
  P5-ex 2553/2580, P6-main 1289/1560, P8-keys cursor 2490/2560.
- P8 last answer baseline MEASURED from SVG text nodes: y=2537.30
  (core 2535.64), footer rule y=2596, clearance 58.7 px. Answers
  min font 13.5 SVG units = 10.12 pt; per-page minima P1–P7 11.62 pt,
  P8 10.12 pt (PyMuPDF, print PDF).
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
  freeze diff: added CJK 9, all U+3000 separators, no added CJK
  letters; added Latin 442 strings (English explanation layer);
  CJK letters in edition SVG text: 0. Residual CJK in sources: only
  svglib comments/docstring (not visible).
- p8 extract 150/150; compare CLEAN, missing=[], extra=0,
  keydiff=[137, 138].
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0 (build 1 had
  2 P1 flags, fixed — see SYNC-LOG). boxtitle: 25 titles, 227 body
  lines, 0 DEFECT / 0 OBSERVE. spill: 26 boxes, 0 SPILL, 63 OBSERVE.
- Print PDF raw 3,987,682 B → flate_to_jpeg q80 842,456 B.
  Web PDF raw 1,823,283 B → q80 502,772 B. Render diff raw vs q80
  (72 dpi mean): print 0.000083, web 0.000140 (≤0.0005).
  pdftotext print == web byte-identical, 50,810 B; text layer present;
  both 8 pages, 1462.5×2025 pt. pdffonts web: Newsreader /
  UnifrakturMaguntia / Noto Sans+Serif CJK SC subsets (U+3000 and
  symbols only; no CJK letters in the edition).
- Dates/weekdays verified TZ=Europe/Amsterdam date -d (7/14/21 Mon,
  15 Tue, 18 Fri, 19 Sat, 20/27 Sun, 24/31 Thu, 25 Fri, 26 Sat,
  28 Mon; 3 Jan Sun, 4 Jan Mon, 8 Jan Fri, 28 Feb Sun).
- 8 cards viewed; P1 re-viewed after fix. No overflow/overlap/footer
  intrusion. D2 trailing-space fix ported into svglib.py; no
  CJK↔Latin junctions remain in visible text (0 CJK letters).
- Self-proofread round 1: proofread-round1.md (not FINAL).

## Edition four SHA
- text 2026-w52-nl-en.text.md 52,133 B
  38d2862b8b1694dbd7090a687e74a50b2bdabb28c5d7831f712dea765e65ded0
- print De-Lucerna-VOL9.pdf 842,456 B
  ca5b16461d24d599c285889a050729c4507c9d607f0d3bfaf09d9cc10be89ad8
- web De-Lucerna-VOL9-web.pdf 502,772 B
  68c317e4268108274c4894fe5a774672eeab5b42a42bdce061d9f1fe0da417f0
- ABSTRACT.txt 527 B (English, single line, no ASCII double quotes)
  6c077901a26b529b73731f561fed5e4dedd4b31bbbc136aa5ebe1bf0ddcb39d8

## Files
content12/34/56/7/8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py, assets/ (8 photos + moth, as core), svg/ (8), cards/ (8),
De-Lucerna-VOL9.pdf, De-Lucerna-VOL9-web.pdf, 2026-w52-nl-en.text.md,
ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md, proofread-round1.md.
No git operations; index.json untouched; nothing published.
