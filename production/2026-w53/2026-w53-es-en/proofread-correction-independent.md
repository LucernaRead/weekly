FINAL

# Independent correction re-proof — La Lucerna VOL.10 es-en (2026-W53), P8 note 148

Fresh independent proofreader, 2026-12-22. Full round per
/home/hatch/workspace/weekly-direct/SOP.md and
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/brief-proofreader.md:
all visible text read in full (2026-w53-es-en.text.md, 8 pages), all 150
answers re-checked against stems/articles/charts, dates/weekdays with
date -d (Europe/Madrid), 8 cards viewed plus P1 masthead zoom, P7
VOL.11 crop and P8 tail crop, mechanical gates re-run by the proofreader,
four SHA recomputed. run.py was run only in a scratch copy. No source
files changed, no git, no publication. Findings: **0**.

## Correction under review

- Stem 148: "— ¿Dónde está la ___ del Sol? (A. Puerta · B. Liga)", key A.
  Printed note is now "148. A — Where is the Puerta del Sol?" (single
  line on the P8 card, no overlap, footer clear).
- Old note "Where is the square?" grep = 0 in content8.py,
  2026-w53-es-en.text.md, svg/p8-ejercicios.svg, and pdftotext of both
  print and web PDFs.
- Diff against the published edition
  (/home/hatch/workspace/weekly-direct/issues/2026-w53/2026-w53-es-en/):
  .text.md differs in exactly that one line; pdftotext of the published
  web PDF vs the new web PDF differs in exactly that one line. Nothing
  else changed.

## Four SHA (recomputed, all match the claimed new values)

- text 2026-w53-es-en.text.md: 51,254 B,
  sha256 120e6af73928527dcc2635b1428c2f10150e80ccb0481b5a6de268ec4cc9ebf8 ✓
- print La-Lucerna-VOL10-es-en.pdf: 547,943 B,
  sha256 84f116483cf4b0f4027ffad20cfc066b10b4c995f87a137ab2f71aea1f9e0679 ✓
- web La-Lucerna-VOL10-es-en-web.pdf: 300,185 B,
  sha256 f9e51cea0eabdd22c7e44cec9cd898570d9dca95182708c70a2cf41799605d2b ✓
- ABSTRACT.txt: 307 B,
  sha256 65064583ea9c252b01c40784bbb5c3547fad92644b206113c5203bef1456ec00 ✓
  (English, single line, no ASCII double quotes; real topics, 150
  exercises A2–B2, answers explained in English.)

## Gates (re-run by proofreader)

- freeze.py baseline (core-es): 8/8 SVGs byte-identical, core integrity
  intact. freeze.py diff core vs edition: added CJK 8, all U+3000 (one
  furniture separator per page), no ideographs; added Latin strings 448
  (English explanation layer / re-wrapped Spanish fragments).
- Scratch-copy rebuild (run.py): zero FLOW OVERFLOW / HEAD TOO WIDE,
  TOTAL 150, MODELO 83 words, P8-keys ended 2411/2560; all 8 rebuilt
  SVGs byte-identical to the shipped SVGs.
- Registry (scratch dump_reg.py vs core): 150 = 150, numbering 1–150
  continuous; page and level identical per question (by page
  10/18/18/18/18/18/12/38; A2 43 / B1 79 / B2 28); type distribution
  identical (51/52/12/9/4/13/4/4/1, names translated). Key diffs only
  137/138 (English translation model answers) and 150 registry key
  (open-task note, printed note only). Note 148 key A, note as above.
- p8.py extract: noted set 150/150. p8.py compare vs core: CLEAN,
  missing=[], extra_count=0, uncertain=[], keydiff=[137, 138].
  Note-set equality holds.
- occlusion_audit.py: selftest OK (6 planted classes), 0 flags,
  NEW vs core 0. boxtitle_check.py: 48 titles, 301 body lines,
  0 DEFECT, 0 OBSERVE, 0 marginal. spill_sweep.py: 38 boxes,
  151 candidates, 0 SPILL (151 OBSERVE, neighbouring columns/boxes).
- style_check.py rc=0: 8 pages, paper #fbfaf6, badges 141
  (A2 40 / B1 76 / B2 25) mismatch 0, CJK visible 0; font minima
  P8 10.12pt, others 11.62–12.75pt. pdf_edge_scan.py: 8 pages,
  0 TOUCH, 0 NEAR. Edition checks.py PASS (8 svg, badge x1, footer x8,
  TO-FILL 11, CJK ideographs 0, abstract 1 line no quotes).
- pdftotext print vs web: byte-identical, 52,249 B each; both PDFs
  8 pages, 1462.5 x 2025 pt, text layer present.
- .text.md placeholder grep (TODO/FIXME/XXX/Lorem/placeholder) = 0;
  old-note grep = 0 (above). TO-FILL = 11 in .text.md and in SVG text,
  span-for-span identical multiset to core-es (P1x1 audience; P3x2
  Puerta Santa ceremony, film box office; P4x6 San Silvestre/Liga;
  P6x2 December CPI flash). No in-week result pre-written.

## Content checks

- All visible text re-read page by page: Spanish spelling/accents/
  agreement/conjugation/punctuation clean; explanation layer English
  throughout (glosses, bridges, instructions, furniture, answer
  notes), no residual other-language explanation. Pairing badge on P1
  masthead (zoom-checked): "TEXT IN SPANISH / EXPLANATIONS IN ENGLISH
  — THE EDITION FOR ENGLISH-SPEAKING READERS"; masthead La Lucerna,
  SPANISH WEEKLY VOL.10, week line 28 Dec 2026–3 Jan 2027, moth on the
  rule, no clipping. Footer "Spanish text / English explanations /
  Page n of 8" on all 8 pages.
- VOL.11 never breaks across lines: P7 Spanish "la promesa pasa al
  VOL.11." on one line, English "the promise moves to / VOL.11."
  (VOL.11 intact at line start), banner "Next week (VOL.11)" intact.
- 150 answers re-derived from stems/articles/charts: all agree,
  including 48=A (40,000 popular cap; 40,000+2,000=42,000),
  49=C (elite women 19:55, rest 19:56), chart items 83–88
  (1,286; 1,286-1,221=65; 65/1,221=5.3%; 1,286x14=18,004;
  1.29/0.045=28.67 EUR/kg; Aledo 3.99; 1.50 farmer price, not an
  average), 93–96 (Nov CPI final 4.0%, core 2.6%, Dec flash
  30 Dec 9:00, 0.1-point gap), MEI 0.17+0.83=1.0. Model text
  (Q150) counted 83 words, inside 80–100. Matching sets
  25–28/52–55/141–144, cloze/transformation/true-false/dialogue
  groups, 137–140 translations all correct.
- Dates/weekdays (date -d, Europe/Madrid): 23 Dec 2026 Wed,
  26 Sat, 27 Sun, 28 Mon, 30 Wed, 31 Thu; 1 Jan 2027 Fri, 2 Sat,
  3 Sun, 4 Mon, 5 Tue, 6 Wed, 7 Thu, 14 Thu; 25 Jul 2027 Sun,
  31 Dec 2027 Fri — every printed weekday matches.
- Glosses are article-level: each P1–P6 note headword occurs in its
  page's article/boxes (dictionary forms brindar/acreditar/cotizar
  gloss in-text brindis/acredita/cotizados, as in the core).
  Sentences of the week: each of the 8 quoted sentences occurs
  exactly twice in the exported text (article + P7), verbatim, with
  correct page attributions and accurate English glosses.
- Contents box, cross-page references (Página 2/3/4, Answers on
  page 8), level badges and page numbers correct. Images match
  captions/credits (P1 Paret 1773 PD; P3 Holy Door closed, August
  Dominus CC0; P5 editorial line drawing labelled as such;
  P7/P8 PD); P6 chart bars match labelled values.
- Cards P1–P8 viewed: no overflow, overlap, footer intrusion or
  caption/image mismatch; P8 answers end well above the footer rule.

## Verdict

FINAL — one full independent round on the corrected edition, zero
findings. The 11 TO-FILL slots remain pending their in-week data by
design (fill sweep after the events, as with the core).
