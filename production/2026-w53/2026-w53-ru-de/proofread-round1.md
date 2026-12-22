# Proofread round 1 (builder self-check) — 2026-w53-ru-de

Not independent, does not certify FINAL. Ready for independent
proofread (SOP §8).

## Method

- SOP, fan-out brief, core KIT read in full; core FINAL verdict
  (round4 independent) and four SHA verified before building.
- German explanation layer read in full in `2026-w53-ru-de.text.md`
  (glosses, bridges, word cards, captions, error clinic, golden
  glosses, all 150 registry notes against keys); Russian core layer
  checked by source diff (only explanation lines changed), registry
  key comparison (identical except #150 label), freeze diff and
  p8 compare.
- Weekdays verified with `date -d` Europe/Moscow (28 Dec Mon,
  31 Dec Thu, 1 Jan Fri, 3 Jan Sun, 7 Jan Thu, 14 Jan Thu).
- 8 cards viewed page by page; Cyrillic↔Latin seam scan both
  directions (247 junctions) plus zoom crops (scratch qc/, no
  f-prefix names): P1 badge, P2 HINWEIS gloss, P1 quiz, P7 word
  title, P8 answers head.
- Mechanical gates re-run on final build (see WEEKLY-KIT).

## Findings and fixes (all before final render)

1. P1 head `СЕЙЧАС ВЫ　JETZT SIND SIE DRAN` HEAD TOO WIDE at 25 pt →
   22 pt (W52 precedent).
2. P1 badge with Russian prefix overlapped the date line (TEXTX
   66 px) → badge shortened to
   `TEXT AUF RUSSISCH　ERKLÄRUNGEN AUF DEUTSCH`.
3. P7 German error-clinic/disclosure lines pushed col3 to 1843.4,
   crossing the golden-phrases rule at 1802 (LINEX + spill) →
   clinic glosses and disclosure shortened; col3 ends 1759.8.
4. P8 answers head overlapped the right note (TEXTX 267 px) →
   shortened to `ОТВЕТЫ　ANTWORTEN NACH SEITEN`.
5. P2 word-card example wrapped below its box (1 SPILL) → example
   shortened to `Öffnungszeiten am 1. Januar`.
6. P7 word-box title `DAS WORT DER WOCHE` ran past the box edge
   (crop-verified) → `DAS WORT`; re-rendered and crop-verified.

## Adjudicated non-defects

- check_core same-baseline p1 y=1712 'полночь' vs '»': core-identical
  word-of-week quote, card viewed clean.
- Seam scan single flag (p1 quiz, gap 34.7 px before «Во»): frozen
  Russian stem, core-identical option spacing, crop viewed clean.
- text.md `key:` / `## Answers` / `— СТРАНИЦА 8 —`: exporter
  convention, identical in core, ru-en and W52 ru-de text.md.
- TO-FILL ×10 printed by design, verbatim from core, none filled.

## Result

Self-check complete: German layer consistent with the Russian core,
150/150 answer notes present (p8 CLEAN), occlusion 0, spill 0,
boxtitle 0, freeze baseline 8/8, pdftotext print = web identical.
Independent proofread still required before insert.
