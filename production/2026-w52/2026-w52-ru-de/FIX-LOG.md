# FIX-LOG — 2026-w52-ru-de (proofread round 2, 4 issues)

Fix round 2026-12-14/15. Core `core-ru/` untouched (four SHA
re-verified before and after, unchanged). TO-FILL 19 verbatim
(list-identical to core). No insert/commit/push; `weekly-direct`
untouched. Scratch/logs:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ru-de/`
(`*-fix.log`, `render-all-fix11.log`, `flate-q85-run.log`).

## 1. P4 KHL table `Lokomotive gegen ZSKA` (stale cards/PDFs)

Same-string scan of the whole edition (source/SVG/text.md):
`Lokomotive gegen ZSKA` occurs only in `content34.py:232` (exercise-50
registry note) — correct German explanation layer, also printed once
in the P8 answer note and twice in text.md (exercise key line + P8
appendix). The KHL table cell `content34.py:198`
`("Чт 24.12.", "«Локомотив» — ЦСКА")`, the article and exercise stems
already carried the Russian team names; only cards (2026-12-14 14:16)
and both PDFs (14:17) predated that source restoration. Fix: full
re-render from current source under the shared render lock
(claimed 2026-12-15T11:52:02Z, MemAvailable 1199 MB, released
12:00:28Z; render.py + jpeg_passthrough print + webpdf + flate web).
After: pdftotext `Lokomotive gegen ZSKA` ×1 (P8 note only),
`«Локомотив» — ЦСКА` in the table; P4 card viewed, table correct.
Print/web SHA both changed (see KIT).

## 2. P1 `JETZT SIE DRAN` → `JETZT SIND SIE DRAN`

`content12.py:48` corrected. At 25 pt the head measured 466.2 px vs
column 422.5 px (HEAD TOO WIDE); set at 22 pt (410.2 px), run.py
0 HEAD TOO WIDE / 0 FLOW OVERFLOW. P1 card viewed: head fits,
exercises 1–6 unchanged below it. text.md and PDF text layer carry
`JETZT SIND SIE DRAN` ×1, old form ×0.

## 3. WEEKLY-KIT.md was a core-ru copy

Rewritten as this edition's KIT: German explanation layer, this
edition's four SHA, build/reproduce commands, gates, TO-FILL 19,
proofread record. No longer byte-identical to `core-ru/WEEKLY-KIT.md`.

## 4. text.md dropped 7 box titles

Root cause: the seven titles are 24 pt in core but were reduced to
21–23 pt here to fit the German append, below `ru_textmd.py`'s
24 pt p.text title floor. Fix in this edition's `ru_textmd.py`:
export those seven titles by name (comment in code); titles already
below 24 pt in core (СЛОВО НЕДЕЛИ, ОШИБКИ, СЛОВО, ПИСЬМА
ЧИТАТЕЛЕЙ — same-class scan) stay unexported, keeping core parity
(51 `###` headings both sides; siblings ru-en/ru-fr also 51).
Restored, at the same text.md line numbers as core:
КАК ПРОВЕСТИ ВЕЧЕР · ABEND (238), ФИГУРНОЕ КАТАНИЕ · EISLAUF (311),
ХОККЕЙ: НЕДЕЛЯ · EISHOCKEY (321), СЛОВА СПОРТА · SPORTWÖRTER (392),
ПЛАН НА 1 ЯНВАРЯ · 1. JANUAR (491), НЕДЕЛЯ 21.12–27.12 · DIE WOCHE
(509), ЗА И ПРОТИВ · Dafür & dagegen (519).

## Gates re-run (all green)

- run.py TOTAL 150 (A2 41 / B1 84 / B2 25; pages 10/18/18/18/18/18/12/38),
  0 overflow/head warnings.
- p8 compare vs core: CLEAN, missing=[] extra_count=0 keydiff=[].
- occlusion_audit: selftest OK, 0 flags.
- boxtitle: 82 titles, 0 DEFECT/OBSERVE/marginal.
- spill: 39 boxes, 0 SPILL (200 OBSERVE).
- check_core: golden 8, BAD 0, gloss fails 0, collisions 0.
- freeze diff: added CJK 71, all U+3000.
- pdftotext print = web byte-identical (65,116 B); fonts embedded;
  8 pages both PDFs.
- Web render diff vs raw webpdf (72 dpi mean abs): q80 p1 0.000533
  over the 0.0005 guide → shipped web is flate **q85** (second lock
  claim 2026-12-15T12:29:13Z, avail 868 MB): p1 0.000190,
  p2 0.000051, p7 0.000116, others 0, max 0.000190. Recorded in KIT.
- All 8 cards viewed page by page after re-render: no overflow,
  overlap or footer collision.

## New four SHA

- text 69,896 B
  `572953df373470b6fb41e5b5f1479948435219fb548d0e1af335da2e4cbf449d`
- print 603,258 B
  `8f37aa155db44f5d3091d4455021145483f5dc5830b06d1e42e4361f475d65c7`
- web 601,568 B (q85)
  `26eb93bf7a4c287648fe1f75e3c5b6355cd058bdf47f429700570766b925062e`
- ABSTRACT 560 B (unchanged)
  `71e285667ee7da1f56dbebc2089c9389be16a112037467a63028ae57a1d64250`

Print surface changed → fresh full independent proofread round
required before insert (SOP §8.4). Not FINAL.
