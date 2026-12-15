# WEEKLY-KIT — W52 nl-it, De Lucerna VOL.9 (21–27 December 2026)

Fan-out edition (target nl × reader it). 8 pages, 150 exercises, A2–B2.
Built 2026-12-14. Dutch core layer byte-identical to core-nl; only the
explanation layer is Italian (glosses, notes, furniture, instructions,
answer notes, band subs, golden-sentence translations). Sanctioned
exceptions: translation keys 137/138 in Italian, stems 139/140 in
Italian with Dutch keys frozen, writing key 150 in Italian (registry
keydiff [137, 138, 150]; p8 printed-key diff [137, 138]). TO-FILL
markers kept verbatim (9 printed: T1×1, T2×2, T3×2, T4, T5, T6, T7).
Not published; independent proofread required before any insert.

## Core verification
Core FINAL (proofread-round3-independent.md, zero findings). Four SHA
recomputed at takeover and matched dispatch exactly: text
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
Types: Completare le frasi 64, Scelta unica 45, Abbinare le parole 8,
Vero o falso 7, Formare frasi 8, Testo a buchi 13, Traduzione 4,
Scrittura 1. Registry vs core: page/level 150/150, keydiff
[137, 138, 150] (sanctioned, above).

## TO-FILL (9 printed markers, verbatim from core)
T1 Serious Request final amount, due Thu 24 Dec 20:00, NPO 3FM (P1).
T2 Belastingplan Eerste Kamer vote, due Tue 15 Dec, eerstekamer.nl
37.022 (P1 briefs, P6). T3 Van Dale Woord van het Jaar, due Tue 15 Dec
(P2, P7). T4 Dutch-language songs in full Top 2000, list 14 Dec,
nporadio2.nl (P3). T5 Eredivisie standings after MD17, due Sun 20 Dec,
eredivisie.nl (P4). T6 NK day-1 leaders, due Sun 27 Dec, schaatsen.nl
(P4). T7 Dutch darts players into round 3, due Wed 23 Dec (P4).

## Build / repro commands
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-nl-it/
(map.json 257 entries + apply_map.py two-phase count-verified;
patch_svglib.py D2 port + _D5_READER=latin; export_text.py stub export;
render_takeover3.py lock + memory gate; gate logs *-takeover2.log).
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-nl-it
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry-edition.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/render_takeover3.py
# render.py + tools/webpdf.py + flate_to_jpeg q80 (print+web) under lock
cd /home/hatch/workspace/weekly-git/tools
./venv/bin/python freeze.py diff --core-svg ../production/2026-w52/core-nl/svg --edition-svg ../production/2026-w52/2026-w52-nl-it/svg --json <scratch>/freeze-diff.json
./venv/bin/python p8.py compare --core-p8 ../production/2026-w52/core-nl/svg/p8-toets.svg --edition-p8 ../production/2026-w52/2026-w52-nl-it/svg/p8-toets.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w52/2026-w52-nl-it/svg --core ../production/2026-w52/core-nl/svg
./venv/bin/python boxtitle_check.py ../production/2026-w52/2026-w52-nl-it --json-dir <scratch>
./venv/bin/python spill_sweep.py ../production/2026-w52/2026-w52-nl-it --json-dir <scratch>
```

## Measurements (final build, 2026-12-14, fix round after proofread round 2)
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
  TOO WIDE; SVG byte-deterministic across re-runs. Flows:
  P1-headline 1465/1828, P1-quiz 2491/2560, P2-feature 1522/1540,
  P3-feature 1519/1540, P4-feature 1467/1560, P5-main 1444/1560,
  P5-ex 2553/2580, P6-main 1318/1560, P8-keys cursor 2551/2560.
- P8 last answer baseline MEASURED from SVG text nodes: y=2551.30
  (core 2535.64), footer rule y=2596, clearance 44.7 px. Answers
  min font 13.5 SVG units = 10.12 pt; per-page minima P1–P7 11.62 pt,
  P8 10.12 pt (PyMuPDF, print PDF).
- freeze diff: added CJK 9, all U+3000 separators, no added CJK
  letters; added Latin 455 strings (Italian explanation layer);
  Han in edition SVG only in moth <title> metadata (3, as core).
- p8 extract 150/150; compare CLEAN, missing=[], extra=0,
  uncertain=[], keydiff=[137, 138].
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0. boxtitle:
  25 titles, 234 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
  spill: 26 boxes, 68 candidates, 0 SPILL, 68 OBSERVE.
- Render under render.lock.d (claimed avail 1128 MB ≥500 MB gate,
  released after); 8 cards re-rendered from final SVG and viewed.
- Fix round (proofread-round2-independent finding 1): P1 DEZE WEEK
  agenda subline Italian shortened `La settimana in agenda` →
  `Date della settimana` (content12.py line 71). Advance end
  x=1862.2 → 1839.1, ink right x=1839.2, box right edge 1862.0,
  right padding 22.8 units (was -0.2). Same-class sweep of all 278
  box/band/shead lines (scratch sweep_padding.py): next-smallest box
  padding 21.6; only other pad <18 is the P6 Dutch core shead
  `VOOR WIE IS DIT BELANGRIJK?` (ink pad 0.5 vs column rule end,
  text_w 422.3 < 422.5, byte-identical core string/size — frozen
  core, adjudicated not a box-edge defect; see FIX-LOG.md).
  q85 compression pre-authorized for this fix round; not needed,
  q80 render diffs below already ≤0.0005.
- Print PDF raw 3,989,037 B → flate_to_jpeg q80 843,811 B.
  Web PDF raw 1,824,624 B → q80 504,113 B. Render diff raw vs q80
  (72 dpi mean): print 0.000083, web 0.000140 (≤0.0005).
  pdftotext print == web byte-identical, 52,311 B; q80 text identical
  to raw both; text layer present; both 8 pages, 1462.5×2025 pt.
  pdffonts web: Newsreader / UnifrakturMaguntia / Noto Sans+Serif
  CJK SC subsets (U+3000 and symbols only; no CJK letters).
- Dates/weekdays verified TZ=Europe/Amsterdam date -d (21 Mon,
  24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu, 15 Tue, 20 Sun,
  23 Wed, 2027-01-03 Sun, 2027-01-04 Mon) — all match print.
- Italian layer: no `entro`, no `con dei/delle` partitives; deadline
  `fino al 3 gennaio compreso`, `ingresso dalle 16:00`, `dai 12 anni
  in su`; modal `sono ancora permesse / sono vietati`; ordinals
  16ª/23ª/28ª/8ª, `dal 98° al 10° posto`; P6 fireworks box
  parentheticals spaced `(stelline scintillanti, bombette) —`.
- Self-proofread round 1: proofread-round1.md (not FINAL).

## Edition four SHA
- text 2026-w52-nl-it.text.md 53,840 B
  36b37d856cef46cc1714bb2e1c80a0779bf4b4451be767677462c0b6597d4812
- print De-Lucerna-VOL9.pdf 843,811 B
  cb90bfdb050363659c755b3c896587e16b2b50a42bf5db8f08686485a444cd09
- web De-Lucerna-VOL9-web.pdf 504,113 B
  4f1b61d8235c0a435f56d768b1809ac00f49be5b11c1c79ffaa84e8a7a970874
- ABSTRACT.txt 527 B (Italian, single line, no ASCII double quotes)
  576b236ed3e02af1a6d1000b042790ac904426a0ab56a2a6c3c5035b660c7add

## Files
content12/34/56/7/8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py, assets/ (8 photos + moth, as core), svg/ (8), cards/ (8),
De-Lucerna-VOL9.pdf, De-Lucerna-VOL9-web.pdf, 2026-w52-nl-it.text.md,
ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md, proofread-round1.md, proofread-round2-independent.md, FIX-LOG.md.
No git operations; index.json untouched; nothing published.
