# SYNC-LOG — 2027-w01-ru-ko

- Source core: `production/2027-w01/core-ru/` (Russian text frozen
  verbatim, layout/images/TO-FILL inherited). Core four SHA-256 verified
  on disk before fan-out (see WEEKLY-KIT.md); core text SHA
  `4fc7d225…ccb4e` matches the dispatch note. Core FINAL with TO-FILL 6
  retained by design, not blocking.
- This edition: Russian target text, Korean explanation layer rewritten
  natively (해요체; glosses, vocab notes, exercise instructions/type
  labels, answer notes, caption explanation parts, headers/footers/
  furniture). Core explanation layer was Russian; no Russian explanation
  furniture remains (grep Пояснение/Страница/Русская газета in edition
  sources = 0 outside ru_textmd.py comments/export artifact, same as
  ru-ja). Russian definitions that are core teaching content (word-of-
  week box, P7 error clinic, matching options) stay Russian with a
  Korean gloss line under each, as in the core architecture.
- Translation applied via count-asserted literal map (305 entries, 537
  replacements, `scratch-fanout-ru-ko/map.json` + `apply_map.py`,
  two-phase verify-then-write; old-string list taken from the ru-ja
  fan-out map of the same core, Korean written natively) plus `fix1.py`
  (P6 box title shortened 사실인가 계획인가 → 사실/계획).
- svglib: KR CJK faces (TTC index 1) for the explanation layer, Hangul
  eojeol wrap (lines break at spaces, never mid-word), D2 Hangul
  trailing-space advance inherited from core and re-verified
  (check_core collisions 0, orphan line-starts []); bslib4 footer
  「러시아어 주간지 VOL.11　텍스트는 러시아어　해설은 한국어」+
  「제 {n} 면 / 총 {total} 면」, gloss prefix 「해설 — 」.
- Registry vs core: n/page/level/key identical 150/150 (p8 keydiff=[]);
  only notes/instructions/type labels are Korean.
- TO-FILL: 6 markers inherited in same order/text as core (verified in
  SVG/text/print/web), nothing pre-written. P2 transport 6–7 Jan;
  P3 box office; P4 scores ×3 + weather/ice.
- Builder self-check only; NOT FINAL, not inserted/published, no git.
  Independent proofreader decides finality.
