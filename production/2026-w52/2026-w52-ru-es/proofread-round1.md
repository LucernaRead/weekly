# Proofread round 1 (builder self-check, takeover) — 2026-w52-ru-es

NOT independent, NOT FINAL. Coordinator to assign an independent
proofreader. Takeover builder re-verified the predecessor's build
(predecessor killed by drain during render, before cards/PDFs and
before KIT/proofread/SYNC-LOG).

## Scope read in full

- `2026-w52-ru-es.text.md` all 889 lines (P1–P8, all 150 exercises,
  answer key, model essay) against core-ru text.md, line by line:
  495 lines byte-identical, 394 diff lines all explanation layer
  (types/instructions/glosses/bridges/answer notes/furniture).
- Core four SHA recomputed, match dispatch exactly (see WEEKLY-KIT.md).
- Russian core layer frozen: articles, headlines, stems, options,
  keys, TO-FILL byte-identical. Team/proper names keep Russian form
  in the core layer («Локомотив», «Спартак», «Динамо», ЦСКА,
  «Авангард», «Трактор», «Нефтехимик», СКА); Spanish transliteration
  only inside Spanish notes («Lokomotiv» contra el CSKA,
  Cheliábinsk, Bolshói, Vólogda, Masha, Grigoróvich, Klin).
- TO-FILL: 19 in edition = 19 in core (extracted text count 19),
  verbatim Russian markers kept, same positions.
- 150 answers re-derived from stems/text: keys match (incl. matching
  groups 25–28, 39–42, 57–60, 75–78, 141–144; chart 357/458/610/811;
  610−357=253; model essay 84 words).
- Dates/weekdays verified with `date -d` (Europe/Moscow): 21 Dec 2026
  Monday, 22 Tuesday, 23 Wednesday, 24 Thursday, 25 Friday,
  26 Saturday, 27 Sunday, 28 Monday, 30 Wednesday, 31 Thursday,
  1 Jan 2027 Friday, 7 Jan Thursday, 10 Jan Sunday, 11 Jan Monday,
  6 Feb Saturday. Spanish gloss "lunes, 21 de diciembre" (Q113)
  correct.
- Spanish layer read as native Spanish: instructions, glosses,
  badge/footer furniture, ABSTRACT. Number format Spanish in notes
  (1.200 / 1.250 / unas 1.300; no space thousands in Spanish layer).
  Deadline/modality semantics preserved (hasta el 10 de enero Q146;
  desde las 9:00 Q55; trasladaron el día libre Q111).
- Golden phrases P7: Spanish notes translate the core's Russian
  notes faithfully, incl. «Главная ёлка будет стоять до 20 января»
  whose core note is «Украшение закончат 22 декабря» → "La
  decoración estará lista el 22 de diciembre" (related-fact note by
  core design, kept; observation only).
- ABSTRACT.txt: Spanish, single line, no ASCII double quote, 619 B;
  topics/levels/150 exercises present.

## Gates re-run by takeover builder (logs in scratch takeover/)

- run.py rc=0, TOTAL 150 (A2 41 / B1 84 / B2 25; by page
  10/18/18/18/18/18/12/38), FLOW OVERFLOW 0, HEAD TOO WIDE 0;
  rebuilt 8 SVGs byte-identical to predecessor's.
- check_core: golden 8×2, BAD 0, gloss fails 0, orphan [], collisions 0.
- occlusion_audit svg: selftest OK, 0 flags.
- boxtitle_check: 92 titles, 854 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. text.md headings 96 = core 96 (box titles complete).
- spill_sweep: 39 boxes, 198 candidates, 0 SPILL.
- p8.py compare: core 150 noted, edition 150 noted, CLEAN,
  missing=[] extra_count=0 keydiff=[] (note-set equal).
- freeze.py diff: added CJK only U+3000 ×62 (furniture separator);
  removed strings audited — explanation-layer fragments only.
- Render under shared lock (avail 1186 MB ≥500, own lock only):
  8 cards viewed full-page, badge/footer Spanish on all 8 pages,
  no overflow/overlap/footer invasion.
- pdftotext print = web byte-identical, 65,070 B each.
- Web flate q80 diff worst p1 0.000533 > 0.0005 → q85 shipped,
  worst p1 0.000190 (pre-authorized, recorded in KIT).
- P8 answer min font 9.75 pt; last answer baseline 1900.3 pt;
  footer baseline 1968.0 pt.

## Observations (not defects, no change made)

- P7 golden-phrase notes are related-fact notes by core design, not
  literal translations; Spanish follows the core notes.
- Print passthrough render diff (A4 150 PPI cap, same method as
  core): worst p1 0.001573, mean 0.000422 — photo downscale only,
  text layer byte-identical.
- Q124 note "para un grupo pequeño" glosses нишевый rather than
  repeating the word (core note repeats it); meaning preserved.

Self-check conclusion: zero defects found in this round; ready for
independent proofreading. No insert/commit/push; weekly-direct
untouched; index.json untouched.
