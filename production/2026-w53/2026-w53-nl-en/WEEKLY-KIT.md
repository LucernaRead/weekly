# WEEKLY-KIT — W53 nl-en, De Lucerna VOL.10 (28 December 2026–3 January 2027)

Fan-out edition (target nl × reader en). 8 pages, 150 exercises, A2–B2.
Built 2026-12-21. Dutch core layer frozen from core-nl; only the
explanation layer is English (glosses, notes, furniture, instructions,
answer notes, band subs, golden-sentence translations). Masthead badge:
TEXT IN DUTCH / EXPLANATIONS IN ENGLISH. Sanctioned exceptions:
translation keys 137/138 in English, stems 139/140 in English with Dutch
keys frozen, writing key 150 in English (registry keydiff [137, 138, 150];
p8 printed-key diff [137, 138]). TO-FILL markers kept verbatim (8 printed:
T1×2, T2×2, T3, T4, T5, T6). Reader-letter example + disclosure kept as
core. Not published; independent proofread required before any insert.

## Core verification
Core FINAL (proofread-round6-independent.md, zero findings). Four SHA
recomputed at start and matched KIT/dispatch exactly: text
cfed4e31e428808d49a4fa25b9c22fe8dc921673607b7b9ac1269b1df7daeda0
(51,165 B); print
a3c6c290043c7d8041b8edbf1fb0bdd12d43d325ffeed3cc0224e354b178ec72
(2,299,383 B); web
370eab49d62cb2e20494ddd696b91dd55b4522373a12ad5232921062924b1857
(825,757 B); ABSTRACT
5bfda8911e105e3a5092daf04697a2ab601c8f4fac187402f9f6ed1b697bc799
(531 B). Contents, TO-FILL T1–T6, W52 promises and image credits as in
core-nl WEEKLY-KIT (unchanged; archiefbeeld captions and CC0/PD credits
retained verbatim).

## Contents (same as core)
P1 A2 first New Year's Eve without consumer fireworks, Rotterdam/
Amsterdam shows, Nieuwjaarsduik (ex 1–10). P2 A2 oliebollen queues,
carbidschieten, Staatsloterij, holiday tail (11–28). P3 A2→B1 two
oudejaarsconferences, Top 2000 last hour (29–46). P4 B1 NK Allround &
Sprint finals, WK darts, veldrijden close (47–64). P5 B1 Wie is de Mol?
season 27, Dry January/IkPas, resolutions (65–82). P6 B2 fireworks law
in depth, NOS Jaaroverzicht, lottery prize chart (83–100). P7 A2/B1/B2
oud-en-nieuw words, mogen/moeten/kunnen, inversion, clinic, reader
corner, golden sentences, VOL.11 preview (101–112). P8 assessment +
answers (113–150); model essay 90 words.

## Registry
TOTAL 150. Levels A2 46, B1 72, B2 32. Pages 10/18/18/18/18/18/12/38.
Types: Sentence completion 64, Multiple choice 45, Vocabulary matching
8, True or false 7, Sentence building 8, Cloze choice 13, Translation
4, Writing 1. Registry vs core: page/level 150/150, keydiff
[137, 138, 150] (sanctioned, above).

## TO-FILL (8 printed markers, verbatim from core; results not pre-written)
T1 How New Year's Eve/shows went, due 1 Jan, municipalities/police
(P1, P6). T2 Serious Request final amount, due Thu 24 Dec 20:00,
NPO 3FM (P1, P3). T3 Oudejaarstrekking result, due 31 Dec midnight,
nederlandseloterij.nl (P2). T4 Oudejaarsconference start times, due
31 Dec, programme guide (P3). T5 NK Allround & Sprint champions, due
Mon 28 Dec, schaatsen.nl (P4). T6 WK darts quarter-finalists, due
30 Dec (P4).

## Build / repro commands
Scratch: hidden_files/w53/scratch-fanout-nl-en/ (trans1–4.py +
map.json 254 entries + apply_map.py two-phase count-verified, 492
occurrences; D2 port + _D5_READER=latin; export_text.py; render_driver.sh
lock + memory gate, 1 s poll; gate logs).
```
cd production/2026-w53/2026-w53-nl-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry-edition.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py . 2026-w53-nl-en.text.md "<h1>" "<h2>"
sh <scratch>/render_driver.sh   # render.py + tools/webpdf.py under lock
# slim: flate_to_jpeg q80 on print and web; pdftotext must stay identical
cd ../../tools
./venv/bin/python freeze.py baseline --build ../production/2026-w53/core-nl --core-svg ../production/2026-w53/core-nl/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w53/core-nl/svg --edition-svg ../production/2026-w53/2026-w53-nl-en/svg --json <scratch>/freeze-diff.json
./venv/bin/python p8.py compare --core-p8 ../production/2026-w53/core-nl/svg/p8-toets.svg --edition-p8 ../production/2026-w53/2026-w53-nl-en/svg/p8-toets.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w53/2026-w53-nl-en/svg --core ../production/2026-w53/core-nl/svg
./venv/bin/python boxtitle_check.py ../production/2026-w53/2026-w53-nl-en --json-dir <scratch>
./venv/bin/python spill_sweep.py ../production/2026-w53/2026-w53-nl-en --json-dir <scratch>
```

## Measurements (final build, 2026-12-21)
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
  TOO WIDE. Flows: P1-headline 1437/1828, P1-quiz 2491/2560,
  P2-feature 1389/1540, P2-ex 2562/2580, P3-feature 1517/1540,
  P4-feature 1223/1560, P5-main 1541/1560, P5-ex 2524/2580,
  P6-main 1505/1560, P8-keys cursor 2476/2560.
- P8 last answer baseline MEASURED from SVG text nodes: y=2551.3
  (core 2537.3), footer rule y=2596, clearance 44.7 px. Answers
  min font 13.5 SVG units = 10.12 pt; per-page minima P1–P7 11.62 pt,
  P8 10.12 pt (PyMuPDF, print PDF).
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
  freeze diff: added CJK 9, all U+3000 separators, no added CJK
  letters; added Latin 440 strings (English explanation layer);
  CJK letters in edition text export: 0. Residual CJK in sources: only
  svglib comments/docstring (not visible).
- p8 compare CLEAN, 150/150 noted both, missing=[], extra=0,
  keydiff=[137, 138].
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0 (build 1 had
  1 P7 COVER, fixed — see SYNC-LOG). boxtitle: 25 titles, 228 body
  lines, 0 DEFECT / 0 OBSERVE. spill: 26 boxes, 0 SPILL, 67 OBSERVE.
- Print PDF raw 2,646,189 B → flate_to_jpeg q80 874,846 B.
  Web PDF raw 1,048,326 B → q80 463,545 B. Render diff raw vs q80
  (72 dpi mean): print 0.000085, web 0.000141 (≤0.0005).
  pdftotext print == web byte-identical, 52,312 B; text layer present;
  both 8 pages, 1462.5×2025 pt. pdffonts: Newsreader /
  UnifrakturMaguntia / Noto Sans+Serif CJK SC subsets, all embedded
  with ToUnicode (CJK subsets carry U+3000 and symbols only).
- Dates/weekdays verified TZ=Europe/Amsterdam date -d (28 Dec Mon,
  31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 4 Jan Mon, 8 Jan Fri).
- 8 cards viewed; P7 re-viewed after fix. No overflow/overlap/footer
  intrusion. D2 trailing-space fix ported into svglib.py; no
  CJK↔Latin junctions remain in visible text (0 CJK letters).
- Self-proofread round 1: proofread-round1.md (not FINAL).

## Edition four SHA
- text 2026-w53-nl-en.text.md 51,541 B
  93b58f39aba3220b51104404d51de9768a3a74f14c7ae56619f69d254ce3cc29
- print De-Lucerna-VOL10.pdf 874,846 B
  b0e356b5d26f203c62b9b449c0d87fd37f5d7085b741be7edc9d9c622390ed1b
- web De-Lucerna-VOL10-web.pdf 463,545 B
  c14a265b7f76e113b945d98e49ed834811bef9dc0400e26e8efb7795e5d1bbf6
- ABSTRACT.txt 520 B (English, single line, no ASCII double quotes)
  9c227c0ef53af8f96167f2935c22235cb6294c82f50e4b62887e749c132b4d08

## Files
content12/34/56/7/8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py, assets/ (8 photos + moth, as core), svg/ (8), cards/ (8),
De-Lucerna-VOL10.pdf, De-Lucerna-VOL10-web.pdf, 2026-w53-nl-en.text.md,
ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md, proofread-round1.md.
No git operations; index.json untouched; nothing published.
