# SYNC-LOG — 2027-w01-es-ja

- Source core: `production/2027-w01/core-es/` (FINAL per core proofread
  round 3; Spanish text frozen verbatim, layout/images/TO-FILL inherited).
  Core four SHA-256 verified before copying (see WEEKLY-KIT.md).
- This edition: Spanish target text, Japanese explanation layer rewritten
  natively (glosses, vocab notes, exercise instructions/type labels, answer
  notes, captions' explanation parts, headers/footers/furniture). Core
  explanation layer was Chinese; no Chinese remains in reader-facing text
  (non-euc_jp kanji scan: none; remaining kanji are valid Japanese, e.g.
  国王杯、20万ユーロ).
- Translation applied via count-asserted literal map (272 entries,
  `scratch-fanout-es-ja/map.json` + `apply_map.py`, two-phase verify-then-
  write; every count matched before any file was written).
- Japanese furniture inherited verbatim from W53 es-ja
  (`production/2026-w53/2026-w53-es-ja/`), VOL.10 → VOL.11: masthead pairing
  「スペイン語の本文・日本語の解説」, footer 「本文はスペイン語　解説は日本語」
  + 「{n} ページ（全{total} ページ）」, gloss prefix 「解説 — 」, exercise type
  labels （文を完成させなさい / 選択問題 / 語彙の組み合わせ / 文型を変えなさい /
  正誤問題 / 空所補充（選択問題） / 文を作りなさい / 翻訳 / 作文）, instruction
  labels （空所を埋めなさい / 単語と意味を合わせなさい / 書き換えなさい /
  正誤を判断しなさい）, and the writing form
  「作文問題（正解は一つではない）。モデル文は下記。」
- svglib: JP CJK faces (TTC index 0) for the explanation layer, kern-off
  measurement, kinsoku wrap, D2 trailing-space advance — ported verbatim
  from W53 es-ja svglib; Spanish illustrations retained from core.
- Layout-only adjustments (Spanish text byte-identical; source-level check:
  non-CJK string literals core vs edition identical multiset, 1078/1078):
  P2 gloss/box Japanese shortened to fit the feature flow; P6 box title
  「ロスコンの価格差」→「価格差」 (boxtitle); P8 exercise stems 15.5→14.5 px,
  section-head gap 5→2, reading passage 16.5→15.5 px, writing bridge
  20.5→18 px, model text 16→15 px — kern-off measurement plus Japanese
  explanation length otherwise overflowed P8-ex into the answers block.
  Answer notes 129/131 keep 「時刻」 (clock time, correct); notes for
  weekday stems use 「曜日が先」.
- Registry vs core: n/page/level identical 150/150; keys identical except
  reader-language keys 137/138/150; notes changed 139/150 (11 unchanged
  are pure formula/Spanish-term notes).
- TO-FILL: 11 markers inherited in same order/text as core (verified in
  SVG/text), nothing pre-written. Groups: P1 cabalgata attendance/weather;
  P3 Alcoy atmosphere/attendance; P4 Copa octavos + LaLiga jornada 19
  scores (6 markers); P6 El Niño winning numbers + rebajas confirmed
  dates/sales (3 markers).
- Builder self-check only; NOT FINAL, not inserted/published. Independent
  proofreader decides finality. See WEEKLY-KIT.md and proofread-round1.md.
