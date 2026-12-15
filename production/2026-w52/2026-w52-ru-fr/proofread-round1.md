# Proofread round 1 (builder self-check, takeover) — 2026-w52-ru-fr

NOT independent, NOT FINAL. Coordinator to assign an independent
proofreader. Takeover builder re-verified the predecessor's build
(predecessor killed by restart drain after rebuilding sources/SVG and
exporting text.md, before re-render and before KIT/proofread/SYNC-LOG).

## Scope read in full

- `2026-w52-ru-fr.text.md` all 910 lines (P1–P8, all 150 exercises,
  answer key, model essay) against core-ru text.md.
- Core four SHA recomputed, match dispatch exactly (see WEEKLY-KIT.md).
- Russian core layer: line-level multiset audit vs core text.md — every
  missing/changed Russian-dominant line is explanation layer (glosses,
  instructions, furniture, answer notes); article/headline/stem lines
  byte-identical. Team/proper names keep Russian form in the core layer
  («Локомотив», «Спартак», «Динамо», ЦСКА, «Авангард», «Трактор»,
  «Нефтехимик», СКА); French transliteration only inside French answer
  notes (Lokomotiv — CSKA, Tcheliabinsk, Bolchoï, Vologda, Macha,
  Grigorovitch, Bilibine, Kline).
- TO-FILL: 19 in edition = 19 in core, verbatim Russian markers kept.
- 150 answers re-derived from stems/text: keys match (incl. matching
  groups 25–28, 39–42, 57–60, 75–78, 141–144; chart 357/458/610/811;
  610−357=253; model essay 84 words).
- Dates/weekdays verified with `date -d` (Europe/Moscow): 21 Dec 2026
  Monday … 25 Friday, 26 Saturday, 27 Sunday, 30 Wednesday,
  31 Thursday, 10 Jan 2027 Sunday, 11 Jan Monday, 20 Dec Sunday.
  French gloss "lundi 21 décembre" (Q113) correct.
- French layer read as native French: instructions, glosses, captions,
  badge/footer furniture, ABSTRACT. Number format French (1 200,
  1 250, 5 000 with spaces; no comma thousands). Deadline semantics
  preserved (jusqu’au 10 janvier inclus Q146; à partir de 9 h Q55;
  le jour de repos a été déplacé Q111 — modality not weakened).
- Golden phrases P7: French notes translate the core's Russian notes
  faithfully, incl. «Главная ёлка будет стоять до 20 января» whose core
  note is «Украшение закончат 22 декабря» → "La décoration se termine
  le 22 décembre" (loose by core design, kept; observation only).

## Gates re-run by takeover builder (logs in scratch)

- run.py rc=0, TOTAL 150, FLOW OVERFLOW 0, HEAD TOO WIDE 0; rebuilt
  8 SVGs byte-identical to predecessor's (sha256 -c OK).
- check_core: golden 8×2, BAD 0, gloss fails 0, orphan [], collisions 0.
- occlusion_audit svg: selftest OK, 0 flags.
- boxtitle_check: 80 titles, 807 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 39 boxes, 173 candidates, 0 SPILL.
- p8.py compare: core 150 noted, edition 150 noted, CLEAN,
  missing=[] extra=0 keydiff=[] (note-set equal).
- freeze.py diff: added CJK only U+3000 ×51 (furniture separator);
  removed strings audited — explanation-layer fragments only.
- text.md headings 95 = core 95 (box titles complete); exercise
  numbering 1–150 continuous (matching sub-items included).
- ABSTRACT.txt: French, single line, no ASCII double quote, 598 B.

## Observations (not defects, no change made)

- "Kline" for Клин in Q2 answer note: traditional French spelling,
  kept.
- P7 golden-phrase notes are related-fact notes by core design, not
  literal translations; French follows the core notes.
- Web PDF flate quality q85 (predecessor measured q80 above the
  0.0005 render-diff guide; see WEEKLY-KIT.md measurements).

No insert/commit/push; weekly-direct untouched; index.json untouched.
