# FIX-LOG.md — 2026-w51-ja-ru (Japanese target, Russian reader)

Recovery build: the previous builder agent ended mid render-wait (2026-12-07
21:16 UTC); this log covers the recovery agent's verification + fixes.
All fixes are explanation-layer (Russian) or target-content sync to the
current core. No commit / push by this agent.

## Fix 1 — P1 gloss wraps across the row-B rule (LINEX, found by occlusion audit)

- Gate: `occlusion_audit.py` 1 flag — `[LINEX] p1 'билетов'`, the light rule
  at y=1884 crossed the ascender of `б` in the second line of the P1
  word-of-the-week gloss. Pixel-checked on a raster crop: the hairline
  visibly cut the top of `б`.
- Cause: the Russian gloss `興行収入 = кассовые сборы, продажа билетов.`
  (19 pt sans, 422.5 px slot) wraps to 2 lines; line 2 (`билетов.`,
  baseline 1896.05) falls below the fixed row-B rule at y=1884. The core's
  gloss is one line above the rule.
- Fix (`content12.py:114`): `興行収入 = кассовые сборы, продажа билетов.`
  → `興行収入 = сборы с продажи билетов.` — one line by `wrap()` measure
  (19 pt sans / 422.5 px). Meaning preserved: "takings from ticket sales"
  = box-office takings; matches the en gloss "box-office takings, ticket
  sales." Scratch `tr_table.py` updated to match.
- Re-gate: occlusion 0 flags (re-run after the fix).

## Fix 2 — P2 season-words strip gloss spills out of its box (SPILL)

- Gate: `spill_sweep.py` 1 SPILL — P2 box (989, 1618, 422.5×150),
  `BELOW +8.76px x=1011.0 y=1776.8 'деньги'`: the Russian gloss for 宝くじ
  `Лотерея: угадал числа — выиграл деньги` wraps to 2 lines; `деньги`
  lands 8.76 px below the box bottom (1768).
- Fix (`content12.py:229`): `Лотерея: угадал числа — выиграл деньги`
  → `Угадал числа — выиграл деньги` — one line by `wrap()` measure
  (19 pt sans / 378.5 px). Matches the pattern of the other three strip
  glosses (no headword repeat) and is a faithful translation of
  `数字を当てるとお金がもらえるくじ`.
- Re-gate: spill 0 SPILL (35 boxes, 170 candidates).

## Fix 3 — P1 photo caption disagrees with the current core (target-content sync)

- Found during the freeze-diff adjudication: edition P1 caption
  `映画館の客席。` vs current core `映画館の外観。`. The core was corrected
  at 2026-12-07 21:22 UTC (`core-ja/content12.py`, P1 SVG rebuilt 21:24);
  the edition had been built from the pre-correction core (客席). The two
  freeze-baseline dirs (20:52/20:55) still carry the old caption, which is
  how the drift was caught.
- Which is right: the photo `cinema-opera.jpg` shows the ornate street
  facade of the building (no seats visible) — 外観 (exterior) is correct,
  客席 (seats) is wrong. Verified by viewing the asset image.
- Fix (`content12.py:122`): `映画館の客席。` → `映画館の外観。` — one word,
  target content now byte-identical to the current core. (Note: the first
  write attempt hit a transient disk-quota error `EDQUOT` and left the
  file untouched — verified intact by `py_compile` + content check; the
  retry succeeded. The quota spike cleared on its own.)
- Re-gate: freeze baseline re-run against the current core 8/8; freeze diff
  p1 added-CJK back to 3 chars (the 客/席 pair is gone).

## Fix 4 — P8 answer note 19 mistranslates 前後賞 (round-1 self-proofread)

- Found by fresh-eyes reading of the rendered P8 notes: `19. 10 — Главный
  приз с призами за серии — 1 млрд иен`. 前後賞 are the prizes for the
  ticket numbers immediately before and after the winning number; "за
  серии" (for series) is wrong — there are no "series" in the lottery.
- Fix (`content12.py:266`, P8 note only): → `1-й приз и призы за соседние
  номера — 1 млрд иен`. One line by `wrap()` measure (13.3 pt serif /
  422.5 px). The longer form `Главный приз и призы за соседние номера`
  wraps to 2 lines and was rejected.
- Re-gate: p8 extract 150/150, compare CLEAN (keydiff unchanged).

## Fix 5 — P8 answer note 31 clipped adjective (round-1 self-proofread)

- Found by fresh-eyes reading: `31. A — 42 участника, включая специальный`
  — the adjective has no noun (42 acts, "including the special… what?").
  The article: 41組 + 特別企画1組 = 42.
- Fix (`content34.py:73`, P8 note only): → `42 участника, включая
  специальный номер`. One line by `wrap()` measure.
- Re-gate: p8 extract 150/150, compare CLEAN (keydiff unchanged).

## Fix 6 — P3 Kiyomizu photo carries a phone watermark (publish-agent stop, ja-pt Fix 5b precedent)

- **Defect:** the placed asset `assets/kiyomizu-red-house.jpg` was the
  PRE-FIX file — 960×720, 191,098 B, SHA-256
  `651cb3de7ee8dedbf8540521de092b2af7c1ec03111f106bf14b3f55c1836e2e` —
  carrying a phone watermark ("REDMI NOTE 13 PRO" bottom-left +
  "2026.06.18 06:49" bottom-right) burned into the bottom corners,
  legible on the rendered P3 card. Found by the publish agent (visual
  proof in `hidden_files/w51/scratch-publish-ja-ru/`: rendered P3 page
  `ja-ru-p3-3.png`, 3× photo crop, bottom-strip crop). The web PDF's P3
  image was 303×227 (aspect 1.335 = uncropped). Round-2 proofread
  (FINAL — 0 issues) MISSED this: its §2 P3 note never mentions the
  watermark, and its FINAL verdict does not cover this defect. The KIT
  likewise never mentioned the watermark crop.
- **Fix (following ja-pt Fix 5b / core-ja Fix 4 exactly):** replaced the
  placed asset with the exact core-ja cropped file — 960×668, 189,926 B,
  SHA-256 `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`
  (crop bottom 52 px at y=668; watermark top edge y=675), SHA verified
  after copy. Pre-fix file backed up byte-identical to
  `hidden_files/w51/scratch-fix-ja-ru-watermark/kiyomizu-red-house-PREFIX-960x720.jpg`
  (SHA `651cb3de…`, cmp clean). Rebuilt P3 ONLY; placement unchanged
  (x=1439.5 y=200 w=422.5 h=290); P3 text diff vs old SVG (excl. data
  URIs): 0 lines; embedded image bytes now hash to `4c0b0ace…`.
- **Rebuild + gates (all re-run after the fix, 2026-12-08 05:28–05:32 UTC):**
  scratch-copy `run.py` via `tools/run_build.py --steps run`: TOTAL 150,
  HEAD/FLOW/BOXTITLE 0; only `p3-bunka.svg` changed. Render under the
  render lock (claimed 05:28:04Z first poll, 772 MB available): raw print
  14,857,005 B → jpeg_passthrough (A4 150 PPI) 9,680,402 B → font_dedup
  **892,024 B (<1 MB)**; web PDF 2,454,743 B, 58,748 text bytes. Lock
  released cleanly (lock dir verified absent after the waiter exited).
  `.text.md` re-exported from the SVGs: byte-identical to pre-fix
  (SHA `eff3d40c…`, 63,273 B — no text changed). ABSTRACT.txt unchanged
  (SHA `dae0e53d…`, 458 B).
  Gates (`gates_fix_ru.py`, scratch dir): **17/17 PASS** — run_log_clean,
  p8_extract 150/150, p8_compare CLEAN keydiff=[137,138,139,140],
  p8_keydist 64 (A24/B23/C17), freeze_repro 8/8, freeze diff ran (added
  CJK 19 — identical to the pre-fix adjudication, §5 of KIT; added Latin
  45, the Russian layer), print_web_text posdiff=0 msdiff=0 (2,644 chars),
  pdftotext_identical plain 58,748 / layout 106,870 / raw 57,773 B,
  p8_fontsize min 9.98 pt, P8 true last baseline SVG `<text y>` y=2516.55
  AND PDF span-origin y=2516.53 (guide 2560; NOT line-bbox bottom),
  p8_chips = core (A2 9 / B1 24 / B2 2), s11_svg clean (VOL.8 ×10),
  spill 0, occlusion 0 (NEW vs core 0), boxtitle 0 DEFECT,
  ja_core_checks rc=0, ja_core_bandscan rc=0.
  D2 junction scan: 105 junctions, 0 zero/negative gaps, min gap 2.80 px
  (identical to pre-fix; tightest are the known P8 keys 16/17 standalone-
  space junctions, adjudicated in Notes). D3: the two tightest junctions
  re-viewed at 2× on the rendered P8 card — clear gaps, no touching.
- **Visual verification (2×/3×, rendered cards):** P3 photo at 2× (full
  photo + bottom strip) and both bottom corners at 3× — no "REDMI NOTE 13
  PRO", no "2026.06.18 06:49", no watermark remnant anywhere; temple
  composition intact; P3 placement unchanged; full P3 card read — no new
  overlap or spill. Crops in
  `hidden_files/w51/scratch-fix-ja-ru-watermark/qc-crops/`.
- **Final SHAs:** print
  `31346f07b749c6807c8f3ef6523a84b1d73575f17cb1c555a7eba6330ebc18d0`
  (892,024 B); web
  `bcffbd316270a89b93239009d13a2d4e234a998a35e240f8321511da679909b9`
  (2,454,743 B); `.text.md` `eff3d40c…` (63,273 B, unchanged); ABSTRACT
  `dae0e53d…` (458 B, unchanged).
- **Status:** builder-side fix verified; a FRESH independent round-3
  proofread is still required before publishing (round-2 FINAL does not
  cover this defect). No commit, no push, no git/index.json/covers
  touched. No content changed besides the Kiyomizu asset crop (plus the
  KIT §3 SHAs, §4 fix 6, §5 round-3 note).

## Notes (not defects)

- D2 cross-script junctions: 105 junctions, 0 zero/negative gaps, min gap
  2.80 px — the two smallest are P8 keys 16/17 (`…называются 給付金`,
  `…называется 減税`), where the space is a standalone ` ` element
  between the runs (verified in the SVG); the gap is real whitespace, not
  a swallowed space. No change.
- P8 keys 5, 18, 120, 133, 135, 136, 137, 139 wrap to 2 visual lines in
  the answer flow (pre-existing; the flow accommodates them — occlusion
  TEXTX 0, last answer baseline y=2456.85 < 2560). No change.
- Freeze-diff added CJK (19 total) all adjudicated — see WEEKLY-KIT.md §5.
  No new target-language text: single-character multiset shifts from the
  core's Chinese gloss furniture being replaced by Russian, plus the
  興/兴 codepoint swap in the P1 gloss label.
- TO-FILL: 5, all boxed future-event placeholders (kanji result Dec 14,
  Kohaku song list, ekiden winner Dec 20, M-1 winner Dec 20, BOJ decision
  Dec 18). Left unfilled per the rules.
