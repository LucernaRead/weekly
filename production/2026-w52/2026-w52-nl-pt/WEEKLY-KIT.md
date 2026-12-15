# WEEKLY-KIT — W52 nl-pt, De Lucerna VOL.9 (21–27 December 2026)

Fan-out edition (target nl × reader pt). 8 pages, 150 exercises, A2–B2.
Built 2026-12-14 (takeover completion). Dutch core layer frozen from
core-nl; only the explanation layer is Portuguese (glosses, notes,
furniture, instructions, answer notes, band subs, golden-sentence
translations). Sanctioned exceptions: translation keys 137/138 in
Portuguese, stems 139/140 in Portuguese with Dutch keys frozen,
writing key 150 in Portuguese (registry keydiff [137, 138, 150];
p8 printed-key diff [137, 138]). TO-FILL markers kept verbatim
(9 printed: T1×1, T2×2, T3×2, T4, T5, T6, T7). Not published;
independent proofread required before any insert.

## Core verification
Core four SHA recomputed at takeover and matched core KIT exactly:
text 0d6a19436e56e4ec1042705b0ae423cb1ae6df8e2c8864d61865f72c108c0e40
(49,537 B); print
bcfa72d20dd3d09723cecc3f84f6c3c2f420d36112d1c714bba4b4f0bd31ccbe
(2,245,521 B); web
fcbff0771a7318386887cf22a387ffd8977b57659f56061439651f5b42c8a507
(833,579 B); ABSTRACT
93bce39772fb265a945aa330058d9385d1b5e5ea5c17c452d844e8fbaca93176
(506 B). Contents, TO-FILL T1–T7, W51 promises and image credits as
in core-nl WEEKLY-KIT (unchanged).

## Contents (same as core)
P1 A2 Glazen Huis closes Thu 24 Dec 20:00, Openingsshow 23:00,
Top 2000 from Fri 25 Dec 00:00 (ex 1–10). P2 A2 two Christmas days,
gourmetten, solstice Mon 21 Dec 21:50 (11–28). P3 A2→B1 Top 2000
top 10, Jolene 98→10, markets/Light Festival (29–46). P4 B1
Eredivisie MD16 results, NK Thialf 27–28 Dec, WK darts (47–64).
P5 B1 Winter Efteling evening ticket, short-film day, Robinson,
Winter Vol Liefde (65–82). P6 B2 fireworks ban + Belastingplan,
real-data chart (83–100). P7 A2/B1/B2 Christmas words, ordinals,
als-sentences, clinic, letters, golden sentences, VOL.10 preview
(101–112). P8 assessment + answers (113–150); model text 92 words.

## Registry
TOTAL 150. Levels A2 47, B1 71, B2 32. Pages 10/18/18/18/18/18/12/38.
Types: Completar a frase 64, Escolha múltipla 45, Ligar as palavras 8,
Verdadeiro ou falso 7, Formar frases 8, Texto com lacunas 13,
Traduzir 4, Escrever 1. Registry keydiff vs core [137, 138, 150]
(sanctioned, above).

## TO-FILL (9 printed markers, verbatim from core)
T1 Serious Request final amount, due Thu 24 Dec 20:00, NPO 3FM (P1).
T2 Belastingplan Eerste Kamer vote, due Tue 15 Dec, eerstekamer.nl
37.022 (P1 briefs, P6). T3 Van Dale Woord van het Jaar, due Tue
15 Dec (P2, P7). T4 Dutch-language songs in full Top 2000, list
14 Dec, nporadio2.nl (P3). T5 Eredivisie standings after MD17, due
Sun 20 Dec, eredivisie.nl (P4). T6 NK day-1 leaders, due Sun 27 Dec,
schaatsen.nl (P4). T7 Dutch darts players into round 3, due Wed
23 Dec (P4).

## Build / repro commands
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-nl-pt/
(map.json + apply_map.py two-phase count-verified; fix1–fix5.py
count-verified patches; export_text.py stub export; render_driver2.py
tight-poll lock + memory gate; gate logs *-final2.log).
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-nl-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry-edition.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/render_driver2.py
# render.py + tools/webpdf.py + flate_to_jpeg q80 (print+web) under lock
cd /home/hatch/workspace/weekly-git/tools
./venv/bin/python freeze.py diff --core-svg ../production/2026-w52/core-nl/svg --edition-svg ../production/2026-w52/2026-w52-nl-pt/svg --json <scratch>/freeze-diff-final2.json
./venv/bin/python p8.py compare --core-p8 ../production/2026-w52/core-nl/svg/p8-toets.svg --edition-p8 ../production/2026-w52/2026-w52-nl-pt/svg/p8-toets.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w52/2026-w52-nl-pt/svg --core ../production/2026-w52/core-nl/svg
./venv/bin/python boxtitle_check.py ../production/2026-w52/2026-w52-nl-pt --json-dir <scratch>
./venv/bin/python spill_sweep.py ../production/2026-w52/2026-w52-nl-pt --json-dir <scratch>
```

## Measurements (final build, 2026-12-14, takeover re-render)
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
  TOO WIDE. Flows: P1-headline 1465/1828, P1-quiz 2491/2560,
  P2-feature 1492/1540, P3-feature 1490/1540, P4-feature 1437/1560,
  P5-main 1387/1560, P5-ex 2553/2580, P6-main 1318/1560,
  P8-keys cursor 2490/2560.
- P8 last answer baseline MEASURED from SVG text nodes: y=2552.96
  (core 2535.64), footer rule y=2596, clearance 43.0 px. Answers
  min font 13.5 SVG units = 10.12 pt; per-page minima P1–P7 11.62 pt,
  P8 10.12 pt (PyMuPDF, print PDF).
- freeze diff: added CJK 9, all U+3000 separators, no added CJK
  letters; added Latin 458 strings (Portuguese explanation layer).
- p8 extract 150/150; compare CLEAN, missing=[], extra=0,
  uncertain=[], keydiff=[137, 138].
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0. boxtitle:
  25 titles, 231 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
  spill: 26 boxes, 67 candidates, 0 SPILL, 67 OBSERVE.
- Render under render.lock.d (tight poll, claimed avail 1244 MB
  ≥500 MB gate, released after); 8 cards re-rendered from final SVG
  and viewed, right edges clear of box frames on all pages.
- Print PDF raw 3,996,112 B → flate_to_jpeg q80 850,886 B.
  Web PDF raw 1,831,756 B → q80 511,245 B. Render diff raw vs q80
  (72 dpi mean): print 0.000083, web 0.000140 (≤0.0005, q80 kept,
  no q85 needed).
  pdftotext print == web byte-identical, 52,184 B; q80 text identical
  to raw both; text layer present; both 8 pages, 1462.5×2025 pt.
  pdffonts web: Newsreader / UnifrakturMaguntia / Noto Sans+Serif
  CJK SC subsets (U+3000 and symbols only; no CJK letters).
- Dates/weekdays verified TZ=Europe/Amsterdam date -d (21 Mon,
  24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu, 15 Tue, 20 Sun,
  23 Wed, 2027-01-03 Sun, 2027-01-04 Mon) — all match print.
- Portuguese layer (PT-PT): kerstvakantie = férias de Natal (no
  feriado prolongado); deadline qualifier kept, keys 12/24
  «até 3 de jan. inclusive» (tot en met); entrada a partir das
  16:00, a partir dos 12 anos, sem bilhete da noite a 31 de dez.;
  ordinals 23.ª/98.º/10.º; Câmara baixa / Senado for Tweede/Eerste
  Kamer; parenthetical glosses spaced (P5 ZO DOE JE MEE, P6
  fireworks box).
- Self-proofread round 1: proofread-round1.md (not FINAL).

## Edition four SHA
- text 2026-w52-nl-pt.text.md 53,507 B
  7143a83482f13c9dd0219eabe66b0e38c08851b3814017d4186ffe796c639158
- print De-Lucerna-VOL9.pdf 850,886 B
  91af9afbbba3a5d089dedaab1772bf6fb3af90f8426fd8e75dac712be879de99
- web De-Lucerna-VOL9-web.pdf 511,245 B
  6cd842b87d125f6504e72daab84b83ed477169a394ed3df60149fd32a35dc7f3
- ABSTRACT.txt 557 B (Portuguese, single line, no ASCII double quotes)
  717d48a7c8aa3d98967963d2c25279274343d56f9ac2fe38c4f535e6517de09a

## Files
content12/34/56/7/8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py, assets/ (8 photos + moth, as core), svg/ (8), cards/ (8),
De-Lucerna-VOL9.pdf, De-Lucerna-VOL9-web.pdf, 2026-w52-nl-pt.text.md,
ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md, proofread-round1.md.
No git operations; index.json untouched; nothing published.
