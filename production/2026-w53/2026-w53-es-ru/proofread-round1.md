# proofread-round1 — 2026-w53-es-ru (builder self-check, NOT FINAL)

Scope: full visible text (exported `<slug>.text.md` + all 8 rendered
cards at full size, plus zoomed P8 crops), all 150 answer keys/notes
against prompts, body and charts; Russian grammar (cases, aspect,
prepositions), Russian date/time style and decimal commas; gloss terms
present in body; TO-FILL count/order; ABSTRACT form.

## Findings and fixes during self-proof
1. Flow overflows (P2-feature, P4-main gloss boxes; P8-keys): Russian
   gloss/box/answer-note text shortened; no Spanish changed. Final
   run.py zero warnings, TOTAL 150.
2. boxtitle 5 DEFECT (P1 claves subtitle + summary line, P5/P6/P7 box
   titles): Russian suffixes shortened. Final 0 DEFECT.
3. occlusion 1 TEXTX (P7 quote gloss wrapping into the next quote):
   two quote glosses shortened to one line. Final 0 flags.
4. Serif Cyrillic seam gluing on P8 card (`Минимальнаязарплата`,
   `четверг,31`): edition svglib `_runs` now keeps spaces/punctuation/
   digits flanked by Cyrillic in the Noto Serif run. Zoom-verified fixed;
   Spanish-only runs unchanged.
5. Answer note 30 word order naturalised
   (`поэтому 2027-й — Святой год`).

## Checks with no findings
- Spanish frozen: source literal preservation (3 accounted exceptions:
  `_D5_READER`, two PDF filenames); freeze diff added CJK = 8 × U+3000
  (badge/footer separators) only; edition visible CJK ideographs 0.
- Marta example letter verbatim in source, fullwidth parentheses kept
  (text export line-wraps inside the parenthesis; source is exact).
- Eight sentences of the week each occur twice (body + P7), verbatim.
- Excerpt seed occurs verbatim in the edition text.
- All gloss terms occur in the body (campanada, cuartos, preuvas,
  brindar; inocentada, monigote, uva, pepita, atasco; Año Santo, Puerta
  Santa, peregrino, credencial, sello; oleada, dorsal, acreditar, derbi,
  jornada; propósito, rebajas, cuesta de enero, tique; salario mínimo,
  pensión, cotizar, jubilación, convalidar).
- TO-FILL 11, same values/order as core, none pre-written.
- p8 noted set 150/150; compare CLEAN, keydiff [137, 138] (translation
  es→ru keys only); writing bridge uses
  `нет единственно верного ответа`.
- Dates/weekdays verified with `date -d` (Europe/Madrid): 2026-12-28 Mon,
  12-30 Wed, 12-31 Thu; 2027-01-01 Fri, 01-02 Sat, 01-03 Sun, 01-05 Tue,
  01-06 Wed, 01-07 Thu, 01-14 Thu; 2027-07-25 Sun.
- ABSTRACT: Russian, one line, no ASCII double quote, exercise-framed.
- Cards: no overflow, overlap, footer intrusion or clipped Russian;
  masthead/badge/band widths fit; images and credits intact.

## Conclusion
Builder self-proof passed all gates listed in WEEKLY-KIT/SYNC-LOG.
This is not a FINAL certification; independent proofread required.
Items needing adjudication: none known.
