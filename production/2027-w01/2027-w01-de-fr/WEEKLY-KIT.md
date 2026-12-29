# WEEKLY-KIT — 2027-w01-de-fr (VOL.11)

German text, French explanations. Issue dates 2027-01-04–01-10.
Fan-out of core-de FINAL (independent round 3, zero findings); core
layer byte-unchanged, explanation layer translated to French.
Trend research shared with core:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/trend-de.md`.

## 1. Spec

- 8 pages, ramp as core-de KIT §1; 150 exercises, continuous 1–150,
  answers on P8 with short French notes.
- Furniture (fr column, tables.json): badge `TEXTE EN ALLEMAND
  EXPLICATIONS EN FRANÇAIS — L'ÉDITION POUR LES LECTEURS
  FRANCOPHONES`; edition line `HEBDOMADAIRE ALLEMAND VOL.11 TROIS
  LÄNDER EN CONGÉ`; footer `Die Lucerna HEBDOMADAIRE ALLEMAND VOL.11
  TEXTE EN ALLEMAND EXPLICATIONS EN FRANÇAIS`; page line `Page N sur
  8`; gloss prefix `Note — `.
- Deliverables: content12/34/56/7/8.py, bslib4.py, svglib.py, run.py,
  render.py, dump_reg.py, verify.py, assets/, svg/ (8), cards/ (8 PNG),
  print PDF `Die-Lucerna-VOL11-de-fr.pdf`, web PDF
  `Die-Lucerna-VOL11-de-fr-web.pdf`, `2027-w01-de-fr.text.md`,
  `ABSTRACT.txt`, `SYNC-LOG.md`, `proofread-round1.md`, gates/.

## 2. Contents

Identical to core-de KIT §2 (P1 Dreikönig lead … P8 Schlusstest +
150 answers); only glosses, vocab boxes, exercise instructions,
answer notes, captions, masthead strap and furniture are French.

## 3. Trend & fact sources

As core-de KIT §3 / trend-de.md (researched 2026-12-28; weekdays
re-verified with `date -d` Europe/Berlin: Mon 2027-01-04 … Sun
2027-01-10). No new facts introduced in the French layer.

## 4. Image licences

As core-de KIT §4 / assets/CREDITS.md; credits printed in French
(`Photo : … — domaine public` / CC0).

## 5. TO-FILL (12 items, 18 literal markers)

Carried over verbatim from core (core-de KIT §5): 1 Berlin Yeah 27!
attendance; 2 Dinner for One ratings; 3 Sternsinger Münster count;
4 NEINhorn audience; 5 Vierschanze results; 6 Tour de Ski results;
7 Biathlon Ruhpolding results; 8 Bundesliga MD15 results; 9 darts
final; 10 Silvesterlauf results; 11 fireworks sales/PM values;
12 real reader letters. Fill + re-proof touched pages before insert.

## 6. W53 promise fulfilment

As core-de KIT §6 (inherited with the core layer).

## 7. Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`;
tools in `/home/hatch/workspace/weekly-git/tools/`. Translation map
+ apply/fix scripts in scratch
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-de-fr/`
(entries.json → make_map.py → map.json, apply_map.py count-asserted
two-phase, 186 entries / 417 replacements; fix1.py restored 17
core strings leaked by bare note replacements; fix2.py 3 missed
answer notes). In this directory:

```
<venv> run.py            # 8 SVGs, TOTAL 150, no overflow warnings
<venv> dump_reg.py       # reg.json + 2027-w01-de-fr.text.md
<venv> verify.py
<venv> <tools>/freeze.py baseline --build <core-de> --core-svg <core-de>/svg --out <scratch>/freeze-baseline
<venv> <tools>/freeze.py diff --core-svg <core-de>/svg --edition-svg svg --json <scratch>/freeze-diff.json
<venv> <tools>/p8.py compare --core-p8 <core-de>/svg/p8-uebungen.svg --edition-p8 svg/p8-uebungen.svg --total 150 --json gates/p8-compare.json
<venv> <tools>/occlusion_audit.py svg/ --json gates/occlusion.json
<venv> <tools>/boxtitle_check.py .
<venv> <tools>/spill_sweep.py .
# render under the shared render lock (tools/render.lock.d), memory
# gate available >= 500 MB (measured 2711 MB):
<venv> render.py         # cards/*.png + print PDF (raw, Flate images)
<venv> <tools>/webpdf.py svg/ <scratch>/raw-web.pdf
<venv> <tools>/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf Die-Lucerna-VOL11-de-fr.pdf
<venv> <tools>/flate_to_jpeg.py --quality 80 <scratch>/raw-web.pdf Die-Lucerna-VOL11-de-fr-web.pdf
```

## 8. Measurements (2026-12-28)

- run.py: TOTAL 150; zero FLOW OVERFLOW / HEAD TOO WIDE; numbering
  continuous 1–150 (verify.py rc=0, text volume 42,295 chars, P7
  verbatim 8/8 at 2×, headline 36/56, footer + `Page N sur 8` on all
  8 pages, edition line width 1213.98 < 1774, MUSTER 100 words, min
  fonts P8 9.75 pt / others 11.625–12.75 pt, TO-FILL markers 18).
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
  freeze diff rc=0: added CJK = 6 ideographic spaces only (furniture
  separators), no new target-language text.
- p8 compare: CLEAN, 150/150 noted both sides, missing=[] extra=0
  keydiff=[].
- occlusion_audit rc=0: selftest OK, `svg/: 0 flags`.
  boxtitle_check rc=0: 28 titles, 227 body lines, 0 DEFECT/OBSERVE.
  spill_sweep rc=0: 32 boxes, 82 candidates, 0 SPILL.
- Print PDF 645,350 B (<1 MB); web PDF 358,641 B. pdftotext print =
  web byte-identical, 46,644 B; flate_to_jpeg step text-identical on
  both (raw vs final cmp clean).
- pdffonts: all fonts embedded, subset, unicode (both PDFs).
- P8 last answer baseline y=2553.86 (footer 2624); answer min font
  9.75 pt.
- 8 cards viewed: no overflow/overlap/footer intrusion; French
  furniture, glosses, captions correct; TO-FILL markers visible as
  designed.
- SHA-256 / bytes:
  - 2027-w01-de-fr.text.md — 761bb342fee19c47ebbd5271ea4f3a92c52916fe86318089caaa29e7f056921a — 45,582 B
  - Die-Lucerna-VOL11-de-fr.pdf — d2c0fb009dd991017d4e74ea26feeba82c81954c55c5248d0886689b7fa4a64b — 645,350 B
  - Die-Lucerna-VOL11-de-fr-web.pdf — 95de874f210b9e032eede0cd5bf193eb33750e2a9138cfb4928141f52c3b58e8 — 358,641 B
  - ABSTRACT.txt — d2d067b68aa31c0ddbfb399a3025ca61498206a74cad8190a8bdf518564d0d2d — 606 B
- Core four SHA (FINAL): text
  1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90
  (44,951 B); print f4eb55d8…e42a8 (638,947 B); web 6a8c17f5…58ad9
  (352,228 B); ABSTRACT 71c1aab4…06e4 (374 B).

## 9. Proofread record

Builder self-proofread round 1: `proofread-round1.md` (fix1 17 core
leaks restored, fix2 3 missed notes; rebuilt, gates re-run,
re-rendered, 8 cards viewed). Independent round 2 (`proofread-round2-independent.md`): 2 problems /
3 occurrences, fixed in fix3 (see `FIX-LOG.md`), rebuilt, all gates
re-run, 8 cards viewed. **Not FINAL** — a further independent
proofreading round with zero findings still required before insert.
