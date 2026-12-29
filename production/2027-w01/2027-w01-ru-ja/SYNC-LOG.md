# SYNC-LOG — 2027-w01-ru-ja

- Source core: `production/2027-w01/core-ru/` (Russian text frozen
  verbatim, layout/images/TO-FILL inherited). Core four SHA-256 verified
  on disk before/after fan-out (see WEEKLY-KIT.md); core text SHA
  `4fc7d225…ccb4e` matches the dispatch note.
- This edition: Russian target text, Japanese explanation layer rewritten
  natively (glosses, vocab notes, exercise instructions/type labels,
  answer notes, caption explanation parts, headers/footers/furniture).
  Core explanation layer was Russian; no Russian explanation furniture
  remains (grep Пояснение/Страница/Русская газета = 0 in text/SVG).
  Russian definitions that are core teaching content (word-of-week box,
  P7 error clinic, matching options) stay Russian with a Japanese gloss
  line under each, as in the core architecture.
- Translation applied via count-asserted literal map (304 entries,
  `scratch-fanout-ru-ja/map.json` + `apply_map.py`, two-phase
  verify-then-write) plus `fix1.py` layout fixes (P1 note shortened,
  3 box titles shortened: 日付/生徒/計画, P8 notes 98/99/100/137/138/139
  given Russian head form `а＝対比` etc. so p8 extraction sees all 150).
- svglib: JP CJK faces (TTC index 0) for the explanation layer, kinsoku
  wrap (small kana/chouonpu/closing marks never start a line), D2
  trailing-space advance at CJK↔Latin joins; bslib4 footer
  「ロシア語週刊 VOL.11　本文はロシア語　解説は日本語」+「{n}ページ（全{total}ページ）」,
  gloss prefix 「解説 — 」.
- Registry vs core: n/page/level/key identical 150/150 (p8 keydiff=[]);
  only notes/instructions/type labels are Japanese.
- TO-FILL: 6 markers inherited in same order/text as core (verified in
  SVG/text/print/web), nothing pre-written. P2 transport 6–7 Jan;
  P3 box office; P4 scores ×3 + weather/ice.
- Continuation note: a previous builder had applied the map, built
  SVG/text/ABSTRACT and run first gates; this session re-ran run.py and
  all gates fresh, rendered cards/print/web under the render lock,
  viewed all 8 cards, and wrote KIT/SYNC/proofread-round1.
- Builder self-check only; NOT FINAL, not inserted/published, no git.
  Independent proofreader decides finality.
