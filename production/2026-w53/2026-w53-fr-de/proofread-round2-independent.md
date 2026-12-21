FINAL

# Proofread round 2 — independent, 2026-w53-fr-de (Le Lucerna VOL.10, French text, German explanations)

Independent full round, zero issues. Scope per brief-proofreader.md: all visible
text read page by page (text.md + 8 cards), all 150 answer keys re-derived
against stems/articles, dates verified with TZ='Europe/Paris' date -d,
mechanical gates re-run by this proofreader, four SHA recomputed. No source
file changed, no git, nothing published. run.py/dump_reg.py were run only in
scratch copies (/tmp/frde-proof), never in the edition directory.

## Four SHA — all match builder/KIT/dispatch exactly
- 2026-w53-fr-de.text.md — 48,410 B — e44a2586c2e822d208c6657dfa6be0b6bf5605eae581b3aefc25bd01db99ca3b ✓
- La-Lucerna-VOL10-fr-de.pdf (print) — 574,861 B — 18575ae97b8564e9faaf6c61468b7775d47ffbfacdfa093c9e232afcfe1f6f41 ✓
- La-Lucerna-VOL10-fr-de.web.pdf — 321,929 B — 991cd86cebc0940a47bdc99b9c4f85917529f244824d8c4c071bd8c6dc2345f3 ✓
- ABSTRACT.txt — 471 B — 0b452648fedbbaa56c792f50d250d408518c75f3eb3fcea3e7ee3a4649e41957 ✓
Core-fr four SHA also recomputed and match core KIT (text d1243f2e…, print
6092964d…, web f9138649…, ABSTRACT a212249a…).

## Freeze (French core verbatim)
- content12/34/56/7/8.py, bslib4.py, run.py, dump_reg.py byte-identical to
  core-fr (cmp). Only expl.py differs, plus svglib.py _D5_READER cjk→latin and
  render.py print-PDF name — exactly as KIT states.
- freeze.py diff core→edition: added CJK = 30 chars, every one U+3000
  fullwidth furniture separator (p1–p8: 4/4/1/4/5/3/2/7), no CJK glyphs.
  Added French strings are only gloss headwords, answer keys and quoted stems;
  no French explanation string remains. text.md CJK-range chars: U+3000 only.
- Registry diff vs core (scratch dump): 150/150, numbering continuous 1–150,
  levels A2 51 / B1 76 / B2 23, pages 10/15/18/18/17/18/12/42; only 138 note
  fields and the #150 writing key differ — every answer key and stem identical.
  Scratch run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE warnings.

## P8 note-set equality
- p8.py compare: CLEAN, noted 121/150 on both core and edition (core
  PRINT_NOTES design), missing=[] extra_count=0 uncertain=[], keydiff=[150]
  only (translated writing label "Offene Frage — …"). P8 card: answers
  complete, separators "— SEITE n —", clear of the footer.

## German explanation layer & furniture
- Full expl.py (309 keys, same key set as core) and all printed German read:
  grammatically sound, no leftover French/English explanation, no truncation.
  24 values unchanged by design (note_wrap, ZOOM/MICRO-DRILLS/NIVEAU heads,
  stem_e1–e5 frozen French, formulaic notes) — all legitimate.
- tables.py furniture de --target fr --week 2026-w53 matches print: badge
  "FRANZÖSISCHER TEXT　DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR
  DEUTSCHSPRACHIGE LESER" visible on P1; footer pairing on all 8 pages;
  "Seite n von 8" ×8; gloss prefix HINWEIS (9 occurrences incl. bridges).
- ABSTRACT.txt: German, single line, zero ASCII double quotes; names paper,
  VOL.10, French/German pairing, real topics, week dates, 150 exercises
  A2–B2. No fact beyond the issue.

## Content checks
- 150 keys re-derived against stems, articles and charts (incl. 25+21=46 %,
  31–32/18–19/17–18 poll ranges, prices, times): all correct; directory,
  cross-page references (pages 2/3/4/5/6/7/8), level badges correct.
- Weekdays TZ='Europe/Paris' date -d: 19 Dec Sat, 20 Dec Sun, 27 Dec Sun,
  28 Dec Mon, 29 Tue, 30 Wed, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 4 Mon, 6 Wed,
  9 Sat, 10 Sun, 15 Jan Fri, 28 Jan Thu, 1 Feb Mon, 2 Feb Tue, 18 Apr 2027
  Sun, 2 May Sun, 16 Dec Wed, 18 Dec Fri — every printed pair agrees.
- Gloss: g1–g6 and mots_* head terms (with article) identical to core heads;
  every headword occurs in the issue body (dictionary-article variants such
  as une galette des rois / la galette des rois in body, as in core).
- TO-FILL: 14 literal markers in text.md and 14 in print pdftotext, matching
  the core KIT 11-item table (P1 ×2, P2 ×3, P3, P4 ×2 + P8 repeat, P5,
  P6 ×4 incl. chart_note "Haushalt, Verkündung: [TO-FILL 2026-12-31]").
  None pre-filled, none added or dropped.
- No internal semantics in visible text (no proofread/occlusion/freeze/SOP/
  scratch/lint/core-fr/fr-de/W53/Mapping strings in text.md).

## Mechanical gates (re-run by this proofreader)
- occlusion_audit.py edition svg --core core svg: selftest OK (6 classes
  fired), 0 flags, NEW vs core 0.
- boxtitle_check.py: 38 titles, 286 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep.py: 33 boxes, 0 SPILL / 103 OBSERVE.
- pdftotext print vs web byte-identical (49,018 B each); both PDFs 8 pages,
  1462.5×2025 pt; pdffonts: Newsreader + UnifrakturMaguntia + Noto Sans/Serif
  CJK SC + DejaVu Sans subsets embedded (fullwidth separators), reader layer
  Latin, no tofu.
- 8 cards viewed: no overflow, overlap, footer intrusion or clipped German;
  images match captions and credits as core (Arc de Triomphe CC0, Serre
  Chevalier Domaine public on P2, galette CC0, Lens–PSG archive Sept 2020
  CC0 labelled archive).

## Retained observations (not defects, no change requested)
- expl.py n_deficit5 "Mapping: 23 h 50" is never printed (q2 is outside
  PRINT_NOTES, same as core "Mapping : 23 h 50"); invisible to readers.
- A few gloss/notes are terse by design (e.g. "sans alcool : mit null
  Alkohol", answer notes "Goûté, im Zusammenhang") — understandable German,
  faithful to the core notes; not errors.

Verdict: FINAL — one whole independent round, zero issues.
