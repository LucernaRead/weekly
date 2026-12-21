FINAL

# Proofread round 2 (independent) — La Lucerna VOL.10 es-en (2026-W53)

Independent proofreader, fresh full round, 2026-12-21. Scope per
brief-proofreader.md and SOP: all visible text read page by page
(2026-w53-es-en.text.md in full), all 8 cards viewed, all 150 answers
re-checked against stems/articles/charts, dates/weekdays verified with
`date -d` (Europe/Madrid), mechanical gates re-run by the proofreader,
four SHA recomputed. No source files changed, no git, no publication.
Findings: **0**.

## Four SHA (recomputed, all match the builder's claim)

- text 2026-w53-es-en.text.md: 51,246 B,
  sha256 6e377c9f55388b37d79e21ea55d169256ce13b511a576df6bee5f88fc22a9c6e ✓
- print La-Lucerna-VOL10-es-en.pdf: 547,939 B,
  sha256 65214c69fc5725d1a7cbdf1ef72cef5a63146f9602172d4c4dc5e75d8ad88011 ✓
- web La-Lucerna-VOL10-es-en-web.pdf: 300,191 B,
  sha256 b5889300a22e200d5a6a3916a0fa3d012c2cd6cdd86114f9e99bae52feab3476 ✓
- ABSTRACT.txt: 307 B,
  sha256 65064583ea9c252b01c40784bbb5c3547fad92644b206113c5203bef1456ec00 ✓

## Fan-out gates

- freeze.py diff (core-es vs edition, re-run): added CJK characters 8,
  all U+3000 (one furniture separator per page); added Latin strings 448,
  all English explanation layer / re-wrapped Spanish fragments.
  Visible CJK ideographs 0 (style_check rc=0; edition checks.py PASS).
  The only non-Latin punctuation in the text export is one pair of
  full-width parentheses around the frozen Spanish P7 editor-example
  credit «（ejemplo, escrito por la redacción）» — core text, not a
  Chinese residual.
- Spanish freeze, source-level: diff of content12/34/56/7/8.py and
  bslib4.py against core-es — every removed line contains the Chinese
  explanation layer being replaced, except the P1 masthead middle line
  (furniture, replaced by "REAL SPANISH, EVERY WEEK"). Spanish prefixes
  on mixed lines (box entries, gloss headwords, contents) are unchanged
  in the edition. Assets byte-identical to core. Rebuild in a scratch
  copy reproduces all 8 edition SVGs byte-identically (and all 8 core
  SVGs from core sources), zero FLOW OVERFLOW / HEAD TOO WIDE.
- Registry (scratch dump_reg.py, core vs edition): 150 = 150, numbering
  1–150 continuous; per-question page and level identical (by page
  10/18/18/18/18/18/12/38; A2 43 / B1 79 / B2 28); type distribution
  identical (type names translated). Key diffs only 137/138 (translation
  model answers now English: "One grape for each stroke of the bell." /
  "On Thursday the Holy Door opens.") and 150 registry key (open-task
  note, printed note only). Stems 139/140 are English prompts with the
  Spanish keys unchanged ("El salario mínimo sube a 1.286 euros." /
  "Adelantado no es definitivo.").
- p8.py extract: noted set 150/150. p8.py compare vs core: CLEAN,
  missing=[], extra_count=0, uncertain=[], keydiff=[137, 138].
  Note-set equality holds.
- Explanation layer is English throughout: glosses, bridges, box
  glosses, instructions, furniture, answer notes; no Chinese residual.
  Pairing badge visible on P1 masthead: "TEXT IN SPANISH /
  EXPLANATIONS IN ENGLISH — THE EDITION FOR ENGLISH-SPEAKING READERS";
  footer "Spanish text / English explanations / Page n of 8" on all
  8 pages. Spanish captions/credits kept as core text.
- ABSTRACT.txt: English, single line, no ASCII double quotes; names
  La Lucerna, Spanish, the week's real topics (twelve grapes,
  Puerta Santa, San Silvestre Vallecana, Liga derbies, 1 January
  numbers), 150 exercises A2–B2, answers explained in English.

## Content checks

- 150 answers re-derived from stems/articles/charts: all agree,
  including 48=A (popular cap 40,000; 40,000+2,000=42,000 total),
  49=C (elite women 19:55, rest 19:56), chart items 83–88
  (1,286; 1,286−1,221=65; 65/1,221=5.3%; 1,286×14=18,004;
  1.29/0.045=28.67 €/kg; Aledo 3.99; 1.50 farmer price, not an
  average), 93–96 (Nov CPI final 4.0%, core 2.6%, Dec flash
  30 Dec 9:00, 0.1-point gap), MEI 0.17+0.83=1.0. Model text
  (Q150) counted 83 words, inside the 80–100 requirement.
- Dates/weekdays (`date -d`, Europe/Madrid): 28 Dec 2026 Mon,
  30 Dec Wed, 31 Dec Thu, 1 Jan 2027 Fri, 2 Jan Sat, 3 Jan Sun,
  4 Jan Mon, 5 Jan Tue, 6 Jan Wed, 7 Jan Thu, 14 Jan Thu,
  25 Jul 2027 Sun, 31 Dec 2027 Fri — every printed weekday matches.
- Glosses are article-level: each P1–P6 note headword occurs in its
  page's article/boxes (dictionary forms brindar/acreditar/cotizar
  gloss the in-text brindis/acredita/cotizados, as in the core).
- Sentences of the week: each of the 8 quoted sentences occurs
  exactly twice in the exported text (article + P7), verbatim,
  with correct page attributions and accurate English glosses.
- TO-FILL: 11 printed slots, span-for-span identical multiset to
  core-es (P1×1 audience; P3×2 Puerta Santa ceremony, film box
  office; P4×6 San Silvestre/Liga results; P6×2 December CPI
  flash). No in-week result is pre-written anywhere; last-year
  figures are labelled as such (La 1 ≈5.97 million), rebajas dates
  labelled custom, pension/transport decrees labelled pending
  ratification, DGT 23.9 million labelled expected.
- No internal semantics on reader pages (no SOP/proofread/freeze/
  registry language; TO-FILL slots are the sanctioned pending-fill
  markers carried verbatim from the core). Contents box, cross-page
  references (Página 2/3/4, Answers on page 8), level badges and
  page numbers all correct. Images match captions and credits
  (P1 Paret 1773 PD; P3 Holy Door closed, August Dominus CC0;
  P5 editorial line drawing labelled as such; P7/P8 PD).

## Mechanical gates (re-run by proofreader)

- occlusion_audit.py: selftest OK (6 planted classes), 0 flags,
  NEW vs core 0.
- boxtitle_check.py: 48 titles, 301 body lines, 0 DEFECT, 0 marginal.
- spill_sweep.py: 38 boxes, 0 SPILL (151 OBSERVE, all neighbouring
  columns/boxes, none a spill).
- style_check.py rc=0: 8 pages, paper #fbfaf6, badges 141
  (A2 40 / B1 76 / B2 25) mismatch 0, CJK visible 0; font minima
  P8 10.12pt, others 11.62–12.75pt.
- pdf_edge_scan.py: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web: byte-identical, 52,241 bytes each;
  both PDFs 8 pages, 1462.5×2025 pt, embedded subset fonts with
  text layer (web Lucerna* subsets).
- Cards P1–P8 viewed: no overflow, overlap, footer intrusion or
  caption/image mismatch; P6 chart bars match labelled values;
  P8 answers end well above the footer rule.

## Verdict

FINAL — one full independent round, zero findings. The 11 TO-FILL
slots remain pending their in-week data by design (fill sweep after
the events, as with the core); nothing in this edition needs fixing
before that fill.
