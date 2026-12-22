FINAL

# Independent correction re-proof — La Lucerna VOL.10 es-fr (2026-W53), P8 note 148

Fresh independent proofreader, 2026-12-22. Full round per
/home/hatch/workspace/weekly-direct/SOP.md and
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/brief-proofreader.md:
all visible text read in full (2026-w53-es-fr.text.md, 8 pages), all 150
answers re-checked against stems/articles/charts, dates/weekdays with
date -d (Europe/Madrid), 8 cards viewed plus P1 masthead zoom, P7
VOL.11 crop and P8 tail crop, mechanical gates re-run by the proofreader,
four SHA recomputed. run.py was run only in a scratch copy. No source
files changed, no git, no publication. Findings: **0**.

## Correction under review

- Stem 148: "— ¿Dónde está la ___ del Sol? (A. Puerta · B. Liga)", key A.
  Printed note is now "148. A — Où est la Puerta del Sol ?" (single
  line on the P8 card, French space before ?, no overlap, footer
  clear).
- Old note grep = 0 for both "Où est la place" and "Dónde está la
  plaza" in content8.py, 2026-w53-es-fr.text.md,
  svg/p8-ejercicios.svg, and pdftotext of both print and web PDFs.
- Diff against the published edition
  (/home/hatch/workspace/weekly-direct/issues/2026-w53/2026-w53-es-fr/):
  .text.md differs in exactly that one line; pdftotext of the published
  web PDF vs the new web PDF differs in exactly that one line. Nothing
  else changed.

## Four SHA (recomputed, all match the claimed new values)

- text 2026-w53-es-fr.text.md: 52,375 B,
  sha256 3e14b288b1ec5d75fcaf839734ed2cad84789003b16a8a211f162e85067c5e19 ✓
- print La-Lucerna-VOL10-es-fr.pdf: 548,827 B,
  sha256 f0b8a40cafe49914f7b460d418161de133bf05e67c9e676ad08e9f5ec9ae4bb3 ✓
- web La-Lucerna-VOL10-es-fr-web.pdf: 301,125 B,
  sha256 913916171af1b5e838a07102de6cc662977aae0657c6f3ef92e9c51c259e8535 ✓
- ABSTRACT.txt: 348 B,
  sha256 35a7835bdd49f449c57bc3f5a73e911e01fd7a1a3f02a40bde62069639d350af ✓
  (French, single line, no ASCII double quotes; real topics, 150
  exercices A2–B2, answers explained in French.)

## Gates (re-run by proofreader)

- freeze.py baseline (core-es): 8/8 SVGs byte-identical, core integrity
  intact. freeze.py diff core vs edition: added CJK 8, all U+3000 (one
  furniture separator per page), no ideographs; added Latin strings 445
  (French explanation layer / re-wrapped Spanish fragments).
- Scratch-copy rebuild (run.py): zero FLOW OVERFLOW / HEAD TOO WIDE,
  TOTAL 150, MODELO 83 words, P8-keys ended 2443/2560; all 8 rebuilt
  SVGs byte-identical to the shipped SVGs.
- Registry (scratch dump_reg.py vs core): 150 = 150, numbering 1–150
  continuous; page and level identical per question (by page
  10/18/18/18/18/18/12/38; A2 43 / B1 79 / B2 28); type distribution
  identical (51/52/12/9/4/13/4/4/1, names translated). Key diffs only
  137/138 (French translation model answers) and 150 registry key
  (open-task note, printed note only). Note 148 key A, note as above.
- p8.py extract: noted set 150/150. p8.py compare vs core: CLEAN,
  missing=[], extra_count=0, uncertain=[], keydiff=[137, 138].
  Note-set equality holds.
- occlusion_audit.py: selftest OK (6 planted classes), 0 flags,
  NEW vs core 0. boxtitle_check.py: 48 titles, 305 body lines,
  0 DEFECT, 0 OBSERVE, 0 marginal. spill_sweep.py: 38 boxes,
  151 candidates, 0 SPILL (151 OBSERVE, neighbouring columns/boxes).
- style_check.py rc=0: 8 pages, paper #fbfaf6, badges 141
  (A2 40 / B1 76 / B2 25) mismatch 0, CJK visible 0; font minima
  P8 10.12pt, others 11.62–12.75pt. pdf_edge_scan.py: 8 pages,
  0 TOUCH, 0 NEAR. Edition checks.py PASS (8 svg, badge x1, footer x8,
  TO-FILL 11, CJK ideographs 0, abstract 1 line no quotes).
- pdftotext print vs web: byte-identical, 53,402 B each; both PDFs
  8 pages, 1462.5 x 2025 pt, text layer present.
- .text.md placeholder grep (TODO/FIXME/XXX/Lorem/placeholder) = 0;
  old-note grep = 0 (above). TO-FILL = 11 in .text.md and in SVG text,
  span-for-span identical multiset to core-es (P1x1 audience; P3x2
  Puerta Santa ceremony, film box office; P4x6 San Silvestre/Liga;
  P6x2 December CPI flash). No in-week result pre-written.

## Content checks

- All visible text re-read page by page: Spanish spelling/accents/
  agreement/conjugation/punctuation clean; explanation layer French
  throughout (glosses, bridges, instructions, furniture, answer
  notes), no residual other-language explanation. Pairing badge on P1
  masthead (zoom-checked): "TEXTES EN ESPAGNOL / EXPLICATIONS EN
  FRANÇAIS — L'ÉDITION POUR LES LECTEURS FRANCOPHONES"; masthead
  La Lucerna, HEBDOMADAIRE ESPAGNOL VOL.10, week line 28 Dec 2026–
  3 Jan 2027, moth on the rule, no clipping. Footer "HEBDOMADAIRE
  ESPAGNOL VOL.10 / Textes en espagnol / Explications en français /
  Page n sur 8" on all 8 pages.
- VOL.11 never breaks across lines: P7 Spanish "la promesa pasa al
  VOL.11." on one line, French "la promesse passe au / VOL.11."
  (VOL.11 intact at line start), banner "La semaine prochaine
  (VOL.11)" intact.
- French number format in the explanation layer: thousands spaces
  (42 000, 40 000, 200 000, 1 286, 18 004), decimal commas
  (5,3 %, 3,5 %, 28,67 EUR), space before % and ?; Spanish core
  numbers unchanged (42.000, 1.286, 5,3 %). Status semantics kept:
  pensions/transport pending ratification (en attente de validation),
  rebajas dates by custom (selon l'usage), farm price not official
  (pas officiel).
- 150 answers re-derived from stems/articles/charts: all agree,
  including 48=A (40 000 popular cap; 40,000+2,000=42,000),
  49=C (elite women 19 h 55, rest 19 h 56), chart items 83–88
  (1 286; 1,286-1,221=65; 65/1,221=5,3 %; 1,286x14=18 004;
  1,29/0,045=28,67 EUR/kg; Aledo 3,99; 1,50 farmer price, not an
  average), 93–96 (Nov IPC final 4,0 %, underlying 2,6 %, Dec flash
  30 Dec 9 h, 0,1-point gap), MEI 0,17+0,83=1,0. Model text
  (Q150) counted 83 words, inside 80–100. Matching sets
  25–28/52–55/141–144, cloze/transformation/true-false/dialogue
  groups, 137–140 translations all correct. Answer notes 146/149
  are question fragments without "?" like the rest of the fragment-
  style note set; 148 carries "?" as corrected.
- Dates/weekdays (date -d, Europe/Madrid): 23 Dec 2026 Wed,
  26 Sat, 27 Sun, 28 Mon, 30 Wed, 31 Thu; 1 Jan 2027 Fri, 2 Sat,
  3 Sun, 4 Mon, 5 Tue, 6 Wed, 7 Thu, 14 Thu; 25 Jul 2027 Sun,
  31 Dec 2027 Fri — every printed weekday matches.
- Glosses are article-level: each P1–P6 note headword occurs in its
  page's article/boxes (dictionary forms acreditar/cotizar gloss
  in-text acredita/cotizados, as in the core). Sentences of the
  week: each of the 8 quoted sentences occurs exactly twice in the
  exported text (article + P7), verbatim, with correct page
  attributions and accurate French glosses.
- Contents box, cross-page references (Página 2/3/4, Réponses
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
