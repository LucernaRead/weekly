# WEEKLY KIT — La Lucerna Spanish Weekly, VOL.10 (2026-W53, 28 Dec 2026–3 Jan 2027)

Fan-out edition (target=es, reader=it). 8 pages, 150 exercises, A2–B2.
Built 2026-12-21 by the W53 fanout-es-it builder. No insert, no commit,
no push. Spanish core frozen from core-es (FINAL, proofread
round6-independent, zero findings); only the explanation layer is
Italian (glosses, notes, furniture, answer notes, instructions),
written natively. TO-FILL slots verbatim from the core.
es excerpt seed and exercises=150 as fixed by the es family (es-en).

## Spec

- Masthead VOL.10, week of 28 December 2026–3 January 2027. Pairing
  badge on the masthead: "TESTI IN SPAGNOLO　SPIEGAZIONI IN ITALIANO —
  L'EDIZIONE PER I LETTORI ITALIANI"; footer "La Lucerna　SETTIMANALE
  SPAGNOLO VOL.10　TESTI IN SPAGNOLO　SPIEGAZIONI IN ITALIANO",
  "Pagina n di 8" (tables.py furniture it/es; gloss prefix "Nota — ").
- Exercises 150; by page 10/18/18/18/18/18/12/38; by level A2 43 /
  B1 79 / B2 28; by type Completare frasi 51, Scelta multipla 52,
  Abbinare parole 12, Trasformare frasi 9, Vero o falso 4,
  Cloze (scelta) 13, Formare frasi 4, Traduci 4, Scrivi 1
  (type/instruction names per W52 es-it convention).
- P8 model text 83 words. P8 answers minimum font 10.12pt.
- Contents identical to the core: P1 twelve grapes, Thu 31 midnight,
  Puerta del Sol + Santiago, preuvas Wed 30; P2 Inocentes Mon 28,
  Aledo prices at 20 Dec, cabalgata Tue 5 Jan 18:00, El Niño Wed 6;
  P3 Puerta Santa Thu 31 11:30, Xacobeo 2027, TV bells, 1 Jan films;
  P4 San Silvestre Vallecana (popular 40,000 + international 2,000,
  up to 42,000; elite women 19:55, rest 19:56), Liga matchday 18
  derbies Sat 2 / Sun 3; P5 chat jokes, resolutions, rebajas custom
  dates; P6 minimum wage 1,286 euros (+5.3%), pensions +3.5% pending
  ratification, retirement 67, transport 20/10/0, CPI flash vs final;
  P7 future simple / campanada, brindar, me gustaría / cuando +
  subjunctive, word of the week campanada, editor example letter +
  Italian disclosure, 8 sentences quoted from this issue, VOL.11
  preview; P8 assessment + all answers.
- Images: same licensed files as the core (P1 Paret 1773 PD, P3 Holy
  Door CC0 August Dominus, P5 editorial line drawing, P7/P8 PD);
  no new images added.

## TO-FILL (11 spots, verbatim from the core)

1. P1 campanadas audience, channels and share (data 1–2 Jan).
2. P3 Puerta Santa opening ceremony report (Thu 31, 11:30, cathedral source).
3. P3 New Year film first-weekend box office (1–3 Jan, distributor).
4. P4 San Silvestre winners and times (Thu 31) and Liga matchday 18
   results 2–3 Jan — six printed spots: article x2, results box,
   Liga box, results table row, table note. (Core KIT groups these
   as five; the printed count on P4 is six.)
5. P6 December CPI flash figure (Wed 30, 9:00, INE) — two spots:
   article and timeline. Final figure Thu 14 Jan.

## Target identity (fan-out proof)

- Core four SHA-256 re-verified before starting, all matched (see
  SYNC-LOG.md). freeze.py baseline: core 8/8 SVG byte-identical,
  core integrity intact.
- freeze.py diff core vs edition: 457 added Latin strings, all
  Italian explanation layer plus re-wrapped Spanish fragments; added
  CJK characters 8, all U+3000 (furniture separator). No CJK
  ideographs in visible text (style_check: 0). Removed non-CJK
  strings adjudicated: re-wrap fragments, the core masthead subtitle
  replaced by the pairing badge, footer furniture; no article text
  removed.
- Registry vs core: level/page counts identical; type names Italian;
  key diffs only [137, 138] translation model answers Chinese ->
  Italian and [150] open-task label; stems 139/140 prompts Chinese ->
  Italian, Spanish keys unchanged.
- p8.py extract 150/150; compare vs core CLEAN, missing=[],
  extra_count=0, keydiff=[137, 138].
- Sentences of the week: each quoted sentence occurs twice in the
  exported text (body + P7), 8/8.

## Build / repro commands

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-es-it
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python checks.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-es-it 2026-w53-es-it
# render: memory gate (available >= 500 MB) + atomic mkdir
# tools/render.lock.d with owner.txt; release only own lock.
# render.py does cards PNG, print PDF, webpdf.py web PDF, then
# flate_to_jpeg q80 on both PDFs in place.
sh <scratch>/render_driver.sh
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w53/core-es --core-svg production/2026-w53/core-es/svg --out <scratch>/freeze-base
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w53/core-es/svg --edition-svg production/2026-w53/2026-w53-es-it/svg --json <scratch>/freeze-diff.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w53/2026-w53-es-it/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w53/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w53/2026-w53-es-it/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w53/2026-w53-es-it/svg --core production/2026-w53/core-es/svg --json <scratch>/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w53/2026-w53-es-it --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2026-w53/2026-w53-es-it --json-dir <scratch>
tools/venv/bin/python tools/style_check.py production/2026-w53/2026-w53-es-it/La-Lucerna-VOL10-es-it.pdf production/2026-w53/2026-w53-es-it/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2026-w53/2026-w53-es-it
pdftotext La-Lucerna-VOL10-es-it.pdf print.txt
pdftotext La-Lucerna-VOL10-es-it-web.pdf web.txt   # byte-identical
```
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-es-it/
(build_map.py, map.json 281 entries / 507 replacements, apply_map.py
two-phase, export_text.py, render_driver.sh, logs, gate JSON).
Translation applied via map.json + apply_map.py (verify all counts on
copies first, abort writing nothing on mismatch), plus two later
fixes found in builder self-proofread (P2 gloss/box shortening after
FLOW OVERFLOW; P5 box title Tre propositi -> Propositi, ink width
402.2px > inner 386.5px), whole issue re-rendered after each.

## Measurements

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; MODELO 83.
  Flow ends P1-headline 1745/1828, P1-quiz 2491/2560, P2-feature
  1519/1540, P3-main 1500/1560, P4-main 1073/1080, P5-main
  1468/1560, P6-main 1315/1540, P6-ex 2434/2580, P7 a2/b1/b2
  1322/1447/1509 (bottom 1850), P8-ex 899/1252, P8-keys 2533/2560.
- P8 lowest answer baseline measured in SVG: y=2535.6 (entry 38),
  footer rule y=2596, clearance 60.4px; entry 150 baseline y=2517.2;
  note 148 wraps to two lines after the round3 fix.
- occlusion_audit: selftest OK (6 planted classes), 0 flags, NEW vs
  core 0. boxtitle_check: 48 titles, 303 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal. spill_sweep: 38 boxes, 152 candidates,
  0 SPILL, 152 OBSERVE (adjacent-column/head texts, as in core).
- style_check rc=0: 8 pages, paper #fbfaf6, badges 141 mismatch 0,
  CJK visible 0; font minima p1/p3/p5/p7 11.62pt, p2/p4/p6 12.75pt,
  p8 10.12pt. pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical (plain and -layout),
  52,969 bytes (plain; -layout 118,149 bytes). Fonts: Newsreader + UnifrakturMaguntia + Noto
  Sans/Serif CJK SC subsets (U+3000/full-width parens only);
  web Lucerna* subsets. Both PDFs 8 pages, 1462.5x2025 pt.
- Print PDF La-Lucerna-VOL10-es-it.pdf: 544,612 B (raw 2,367,661 ->
  flate_to_jpeg q80), sha256
  7c27e4360b19fc890aa60264cebbe3a00931870a12f6989664f247ce91a1e34c
- Web PDF La-Lucerna-VOL10-es-it-web.pdf: 296,868 B (raw 700,263 ->
  flate_to_jpeg q80), sha256
  6a968303dd61445ef065c380c3051c4281a0e04ae6a1c9b7634cc409564f9352
- text 2026-w53-es-it.text.md: 51,920 B, sha256
  b35287df147fdfb3b5913a0eb7a10a75948da8c0865968daee871745717fcafd
- ABSTRACT.txt: 314 B Italian single line, no ASCII double quotes,
  sha256 60377f5aa411c853f0ac02ceecb9fba14344276befdbdf834ac265f3049e87e4
- Edition SVG sha256: p1 6fc3fae1f0261b44f2e0165b35df24cec44dadb010785afc3be828fec93e4001;
  p2 6b16aee2b2cdf28bf02d410d3dfec7284c0edcba7e9d55ee336ea75f6f420d78;
  p3 5ee9364d1fa82ae0e3573cda2c58c26322282c98d58c05d7c0381eb937eb2e60;
  p4 f2f0d37c0a78dbd4523c99c40e0fffc14641fc77e179cd7d6e3fddba119b9c08;
  p5 4cdbad9f60fbeb8b56dbfd46bcfeddcb575245bd11cf52de9ceab4640ebaff69;
  p6 560f8171fcccdb126ddfd39559819b5f62aeaab07dd8290714b42bf2e67d0694;
  p7 0e0ca3b83b84b474c9ad2d4002b0400a4ebfa03e8bf809e4298c64cbd7d996a4;
  p8 141cdf7316d04f9c182b8faee954e6b854e28535e80abb30666eff1697be1100
  (P1-P7 SVG byte-identical to the round2 build; only P8 changed).
- Render lock: first render claimed 2026-12-21T17:22:17Z (avail
  1,008 MB), rc=0, own lock released. Fix-round re-render claimed
  2026-12-21T17:26:54Z (avail 1,393 MB), rc=0, own lock released.
  No other holder's lock touched.
- Weekdays verified with `date -d` Europe/Madrid: 28 Mon, 30 Wed,
  31 Thu Dec 2026; 1 Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed, 7 Thu,
  14 Thu Jan 2027; 25 Jul 2027 Sun.

## Proofread record

Builder self-pass round 1: proofread-round1.md (2 findings, both
fixed, rebuilt, gates re-run, re-rendered, cards re-checked).
Independent round 2: proofread-round2-independent.md (NOT FINAL,
2 findings). Fix round 3 (2026-12-21, coordinator ruling): P8 note 88
"detto di un agricoltore" -> "detto da un agricoltore" (content56.py);
P8 note 148 "¿dónde está la plaza? = dov'è la piazza?" -> "¿dónde está
la Puerta del Sol? = dov'è la Puerta del Sol (la piazza)?"
(content8.py, in-map explanation layer; core-es untouched). Nothing
else changed: registry diff vs round2 is exactly those two notes,
P1-P7 SVG byte-identical. Whole issue rebuilt/re-rendered (render
lock claimed 2026-12-21T17:40:56Z, avail 1,656 MB, rc=0, own lock
released; flate q80 text byte-identical, max render diff print
0.000138 / web 0.000142), all gates re-run green, 8 cards re-checked.
Records: fix-round3.md + proofread-round3-self.md.
Not self-certified FINAL; fresh full independent proofread required.
