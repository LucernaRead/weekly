# FIX-LOG — 2026-w51-ko-zh-cn (fan-out from core-ko)

All changes are to the explanation layer / edition furniture only. Korean
target content (articles, headlines, stems, keys, facts, captions, model
text) is byte-identical to core-ko: edition SVGs are byte-identical to the
core SVGs (8/8 hashes), freeze diff +0/−0 on every page, registry 150/150
identical to the core registry.

## F1 — Identity translation map (2026-12-08, apply_map.py)
- The ko core was built with Simplified Chinese as its explanation layer
  (footer 「正文韩语　讲解简体中文」, gloss prefix 「译注｜」, P8 keys
  Q137–139 in Chinese, Q140 ZH→KO, ABSTRACT.txt in Chinese). Verified by
  `inventory.py`: 464 CJK literals in the build sources, 0 Traditional-only
  characters, 0 Latin explanation furniture (the single `Page ` hit in
  `textmd.py` is the shared exporter's internal section label, also present
  in the en-zh-cn reference text.md). Map is therefore empty (0 entries);
  the applier still ran the two-phase count verification (vacuous pass),
  then repointed OUT ×5 + render BASE + render docstring to the edition
  dir (ko-en precedent), with no-U+FFFD + compile checks. Diff vs core
  source: only those path lines.
- No content fixes were needed: the core is round-3 FINAL, 0 issues.

## F2 — ABSTRACT.txt rewritten in the reader's language (2026-12-08)
- The copied core ABSTRACT.txt was in Korean (「Lucerna 한국어 주보
  VOL.8: …」). Per brief §12 / SOP §9 the abstract must be in the reader's
  native language. Rewrote in Simplified Chinese (422 bytes, 1 line, 0
  ASCII double quotes): Lucerna 韩语周报 VOL.8, LG cyberattack / 15 plants
  7 resumed, flu ILI rate 48.2, year-end tax preview ends Dec 18, Signal
  eps 4–5, two films Dec 16, FC Seoul title, year-end concerts/new songs,
  A2–B2, 150 exercises built on this week's topics, Simplified Chinese
  explanations. All facts taken from this issue only; no new facts.
  SHA-256 `79900d17efca58b0603d502de1957e49d00ff613cebda4b33a9233fb767e718c`.
- Precedent: ko-en / ko-ja / ko-de rewrote their ABSTRACT.txt in the
  reader's language; ko-fr left the Korean core text unchanged (noted as
  that edition's miss, not followed here).

## F3 — Web PDF font-stream difference vs core (benign, no action)
- Print PDF is byte-identical to the core (`2ad68b31…`, 55,071,970 B).
- Web PDF differs from the core's by 7 bytes (`86ea0f9d…`, 2,587,458 B vs
  core `d9a8c8c4…`, 2,587,465 B). First differing byte is inside a
  FlateDecode subsetted-font stream (Length 2497 vs 2498) — fontTools
  subsetting nondeterminism, not content. Text layers are byte-identical
  (print vs web raw 51,185 B; `-layout` 92,509 B), same counts as the core.
  No rebuild attempted; re-running webpdf.py would produce another
  equally-valid variant.

## F4 — D2 trailing-space fix: inherited, re-verified on this edition's cards
- The D2 fix (core fix round, `svglib.py` `Page.text()`: trailing-space
  runs advance at no-kerning width) is in the copied `svglib.py`
  unchanged. Re-verified on this edition's own rendered cards (crops in
  scratch `qc/`): P3 `DDP, 보신각,` — space visible; P5 `'Afterglow',
  김지웅의 첫 EP` — space visible; P5 `DAY6 스페셜` — space visible;
  P8 key Q81 `DAY6 콘서트는` — space visible. (Core FIX-LOG's 「P6」
  label for `DAY6 스페셜` is loose: the string is in the P5 feature
  paragraph, `content56.py:22`; no `DAY6`/`스페셜` run exists in the P6
  SVG. Verified by grep, not assumed.)

## F5 — Render lock wait (2026-12-08)
- Driver run 1 (20:32:57Z, memory 855 MB at claim) polled 5 s × 480 and
  exhausted without claiming (holders in order: ko-de, ko-fr, zh-cn-fr,
  pt-de, ko-es). Never touched another holder's lock; exited rc=1.
- Driver run 2 (21:13:55Z, memory 913 MB) claimed the lock 21:50:50Z
  after holders ko-zh-tw, ko-nl, ko-en, ko-it; render.py rc=0 (21:59:08Z),
  webpdf.py rc=0 (22:02:13Z); lock released by the driver's own trap.
  Memory gate (≥500 MB available) passed at both claims.

## No other changes
- No source-content edits, no layout fixes, no re-flows. Build log flow
  ends are identical to the core's (P1 headline 1761/1828, P2 feature
  716/1540, P3 1081, P4 897, P5 1106, P6 948, P7 a2 1056 / b1 1145 /
  b2 1145, P8 keys 2351/2540). run.py rc=0, 0 warnings, TOTAL 150.
