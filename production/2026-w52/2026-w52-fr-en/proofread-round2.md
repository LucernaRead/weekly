# FINAL — W52 fr-en (VOL.9) independent proofread, round 2

Independent proofreader (fresh, sceptical round), 2026-12-14. Scope per
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/brief-proofreader.md`
and the dispatch: SOP read in full
(`/home/hatch/workspace/weekly-direct/SOP.md`), edition KIT + builder
round-1 self-check + core-fr KIT / round-3 FINAL report read; all visible
text read in full (text.md, 2,011 lines), all 150 keys rechecked against
stems/articles/charts, all 8 cards viewed, gates re-run by me. No files
modified except this report; `run.py` run only in scratch copies (since
removed), never in the edition dir. No insert/commit/push; index.json
untouched.

**Verdict: FINAL — whole round zero problems.** Findings list: none.

## Four SHA — core (core-fr) recomputed, all match dispatch exactly
- `2026-w52-fr-fr.text.md` — 48,082 B — `5a43705333a8aa4332a1b8a04b9629e6cc3ec08cf7e58ca8a044a896d7cb8760` ✓
- `La-Lucerna-VOL9.pdf` — 830,538 B — `c12a1c4652985b057e76843af38f3aa6ec2a8919edcfe0244a137ac844ec4ad7` ✓
- `La-Lucerna-VOL9.web.pdf` — 393,579 B — `d9731dd18103f7d9c96506e151340375e9d3aa520343e44bbadb411425b30099` ✓
- `ABSTRACT.txt` — 338 B — `f2734450f7a031c0bb89d7d78ec2454c370c47b363d1e642c87f8606d18bda3a` ✓

## Four SHA — this edition recomputed, all match dispatch and KIT exactly
- `2026-w52-fr-en.text.md` — 47,243 B — `c86841027354059de674586782756ebc6c3e3bc570e23c0893abbf026f6269eb` ✓
- `La-Lucerna-VOL9-fr-en.pdf` — 833,450 B — `f7b4f669d21465402d649582f47fc3cea40e75e0f03e7cefd8a95c3515ff69cb` ✓
- `La-Lucerna-VOL9-fr-en.web.pdf` — 411,132 B — `5d68445ac291dbef1ccdc530199b8cc24d24395b90245db737faffc9126fe38f` ✓
- `ABSTRACT.txt` — 272 B — `df1fec62d45bf57b840dabdba8184d2c2b5dd7c1f27b260cc32dac0ad2249b32` ✓

## Frozen French core
- `content12/34/56/7.py` and `content8.py` byte-identical to core-fr
  (`diff -rq` silent on all five). Only `expl.py` differs, plus
  `svglib.py` `_D5_READER` cjk→latin and `render.py` print-PDF name
  (one line each, verified by diff).
- Scratch rebuild of both core and edition: TOTAL 150 each, by page
  10/15/18/18/17/18/12/42, A2 51 / B1 76 / B2 23, zero FLOW OVERFLOW /
  HEAD TOO WIDE / BOX warnings; scratch SVGs byte-identical to shipped
  SVGs 8/8 for both core and edition.
- `freeze.py diff` core→edition: per-page added/removed strings are the
  explanation layer only (removed = French explanations, added = English
  explanations); added CJK = 21 chars, all U+3000 fullwidth furniture
  separators, no CJK glyphs. French articles, stems, captions, match
  options and bilingual section names are unchanged core layer.

## English explanation layer
- `expl.py`: 309 keys, same key set as core. The 19 values identical to
  core are exactly the frozen items: stem_e1–e5 (French reformulation
  stems), neutral labels (ZOOM STRASBOURG, MICRO-DRILLS, Reformulation,
  Dialogue, page separator, note_wrap) and symbolic notes
  (nous → allons, jamais + ne, 31 candidates, Les vacances → commencent).
  No residual French explanation.
- All other 290 values read against the French core values: meaning
  faithful throughout, including « il est prévu que » + indicative
  (gp7/n_d5), Boxing Day gloss "the rugby two days after Christmas
  (27 December)" in both places, Boxing-Day/27-December clarification
  kept, glossed terms all occur in the articles (same terms as core).
- Furniture/badge/footer fully English with visible pairing
  (TEXT IN FRENCH / EXPLANATIONS IN ENGLISH on P1 badge and every
  footer, Page n of 8). No internal-structure semantics in visible text
  (no SOP/proofread/geometry/slug/week-code/cover/placeholder wording;
  TO-FILL markers are the dispatched literal slots, below).

## Exercises and answer keys
- Registry comparison (scratch `dump_reg.py`, core vs edition): 150/150,
  numbering continuous 1–150; the only key difference is #150, the
  translated writing label ("Open question — points in the writing
  box, model text in the box opposite"); all other 149 keys identical;
  remaining differences are note fields only (143).
- All 150 keys rechecked by me against stems/articles/charts (budget
  581/340/132, 7 vs 9 presents, 62%, Strasbourg 24 Dec 18 h, solstice
  Mon 21 21 h 50, sales Wed 6 Jan, Miss France Sat 12 / 19 / 31,
  Top 14 Sun 27 times, Ifop 1 884 / Le Pen in the lead, comparatives
  with cues, cloze/reading/dialogue/reformulation). No wrong or
  ambiguous key found. Model « Mon réveillon » = 85 words (80–100).
- `p8.py compare`: CLEAN, noted 121/150 both core and edition,
  missing=[] extra=0 uncertain=[], keydiff=[150] (translated label).
  P8 note-set equals core as dispatched.

## TO-FILL
- 10 literal markers preserved verbatim (8 items, core KIT table):
  text.md 10, pdftotext 10, SVG 10 occurrences. P2 La Poste
  2026-12-20; P3 cinema 2026-12-28; P4 PSG 2026-12-16, Coupe
  2026-12-20, handball 2026-12-20, snow 2026-12-21, Top 14
  2026-12-27; P6 budget 2026-12-17, chart-note Top 14 2026-12-27;
  P8 Q111 Top 14 2026-12-27. None filled, none dropped; three wrap
  the date to the next printed line exactly as in core, still intact.

## Dates and weekdays
- `TZ='Europe/Paris' date -d` checked: 2026-12-21 Monday, 12-24
  Thursday, 12-25 Friday, 12-26 Saturday, 12-27 Sunday, 12-12 Saturday,
  12-23 Wednesday, 12-31 Thursday, 2027-01-01 Friday, 01-04 Monday,
  01-06 Wednesday, 2027-04-18 Sunday — all match the printed French
  core and the English layer (Monday 21 / Tuesday 22 / Wednesday 23 /
  Thursday 24 / Friday 25 / Saturday 26 / Sunday 27 December).

## Gates (re-run by me)
- `occlusion_audit.py svg`: selftest OK (all 6 planted classes fired),
  0 flags ✓
- `boxtitle_check.py`: 38 titles, 284 body lines, 0 DEFECT ✓
- `spill_sweep.py`: 33 boxes, 0 SPILL / 104 OBSERVE ✓
- `freeze.py diff`: explanation-layer only, added CJK 21×U+3000 ✓
- `p8.py compare`: CLEAN 121/150, keydiff=[150] ✓
- pdftotext print vs web: byte-identical, 47,820 B each, sha256
  `1fbff2535acb86af76bb55ad73ba98abc20e365302e7e3b856861a0ea20b42e0`;
  both PDFs 8 pages; web fonts embedded (Newsreader,
  UnifrakturMaguntia, Noto Sans/Serif CJK SC subsets for the fullwidth
  separators). The web q85 deviation is coordinator-adjudicated
  (render diff 0.000141) and not counted a defect; text layer verified
  byte-identical to print as dispatched ✓

## Cards p1–p8 viewed
No overflow, overlap, footer intrusion or tofu on any page; badge
pairing visible on P1, footer pairing every page; images credited as
core (Colmar Tangopaso PD, Serre Chevalier PD, Rue des Orfèvres
Valentin R. CC0, Les Menuires Markfox2 PD with archive caption) and
captions match pictures.

## ABSTRACT
English, single line, no ASCII double quotes; real topics (Christmas
Friday, fewer/dearer presents, Strasbourg markets, Sunday rugby
27 December, Miss France 2027, presidential polls) + 150 exercises +
A2–B2 + 21–27 December 2026, following the W51 fr-en form.

## Findings
Zero problems. **FINAL.**
