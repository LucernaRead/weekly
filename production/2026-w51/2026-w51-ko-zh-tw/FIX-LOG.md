# FIX-LOG — W51 Korean / Traditional-Chinese reader (VOL.8), fan-out build

Date: 2026-12-08. Build agent: fanout-ko-zh-tw-dec08. Source: core-ko
(round-3 FINAL, 2026-12-07). This edition was built by map application only —
no build source was hand-edited. All text changes went through `map.json`
(233 entries) + count-verified `apply_map.py`. No rebuild was needed beyond
the map. No commit/push (fan-out builder never commits).

## New artifacts (this build)

- Print PDF `Lucerna-VOL8.pdf`: 55,119,113 bytes,
  SHA-256 `5ea418cb3aa0a6af6b4fc5b3c3f9c3aeb33632808e20d0d4aab066057b4b9265`
  (core: 55,071,970 B, `2ad68b31…`).
- Web PDF `Lucerna-VOL8-web.pdf`: 2,695,507 bytes,
  SHA-256 `0c8b0c939782b2d8f1280ce43299db0a961eb75729c7bc9e2cb0c6f3cf85b0c5`
  (core: 2,587,465 B, `d9a8c8c4…`).
- Text export `2026-w51-ko-zh-tw.text.md`: 1,129 lines, 555 items, pages 1–8,
  39,859 bytes,
  SHA-256 `7dacb6823b56b0af593e55c9b1e55d33bb9a90395d3f8d110d0fae916397ec17`
  (core: 39,859 B, `25270e7a…` — same byte size, different content).
- ABSTRACT.txt: 377 bytes,
  SHA-256 `abd5ea3285fe8a3b5452a92ceb3298f22d73173a0139512a695d15cafffae69e`
  (core: 348 B, Simplified).
- pdftotext print vs web: byte-identical (51,185 bytes raw; 92,509 bytes
  `-layout`).

## Fix 1 — s2t gave `峯` in 2 map entries → corrected to Taiwan-standard `峰`

OpenCC's Simplified→Traditional conversion produced `峯` (a variant form) in
2 entries (map idx 54, 77). Both corrected to `峰`, the Taiwan-standard form,
before the map was applied. No other s2t variant-form issues were found in the
233-entry eyeball review (`build_map.log`).

## Fix 2 — core typo in the explanation layer: gloss `유예 猝期、暂缓` → `延期、暫緩`

The core's P6 gloss reads `유예 猝期、暂缓`. `猝期` is wrong Chinese — there is
no such word; the gloss means "deferment" and should be `延期`. The ko-en
sibling already fixed it in translation (its English gloss is "deferral").
This edition's map idx 154 new side is `通過 · 유예 延期、暫緩 · …`, so the
printed gloss now reads `通過 · 유예 延期、暫緩 · 전년 동월 去年同月。`
(verified in the P6 card and in the text export).

**The core itself was NOT touched.** This is a core-layer typo (in the core's
explanation layer, which the core's round-3 proofread missed), so it is
flagged here for the coordinator: the core's `content56.py` still carries
`猝期`, and any other fan-out built from this core without the fix would
reproduce it. (The ko-en build fixed it in its own translation; this build
fixes it in the Traditional translation.)

## D2 fix — carried over from the core, verified (not re-applied)

The core's D2 fix (trailing-space run advanced by unkerned width in
`svglib.py` `Page.text()`, 2026-12-07) is already in the copied `svglib.py`
(lines ~399–418). No separate port was needed. Verified:

- SVG: P3 `보신각` x=265.4 (Latin run `, DDP, ` x=184.6, same baseline
  y=607.52) — clear space after "DDP,"; P5 `김지웅의` x=227.7 (Latin run
  `'Afterglow', ` x=88.0, y=876.38) — clear space after the comma. Both match
  the core FIX-LOG values exactly.
- Visual: crops `d2-spot-p3-munhwa.png`, `d2-spot-p5-cheongnyeon.png` (3×) —
  the spaces are clearly visible in both.
- Print text: `서울광장, DDP, 보신각,` and `'Afterglow', 김지웅의 첫 EP` (both
  with the space); zero `,[Hangul]` in the new print/web text.
- D2 scan: `d2_scan.py` 574 junctions; `d2_scan2.py` (tighter band) 542
  junctions, 26 gap=0, 4 gap=1, 41 gap=2. The 71 gap≤2 rows (`d2_small.json` →
  `d2_crops.png` contact sheet, viewed) adjudicated as three artifact classes,
  0 real defects: (1) dark section bands (background luminance <128 makes
  every column read "dark"), (2) footer U+3000 separators, (3) by-design
  no-space punctuation adjacency (`Love Is Blind》`, `DAY6演唱會`,
  `YouTube趨勢`) where glyphs are distinct and non-touching. Gap=2 rows are
  the normal reduced-gap renderer characteristic (1.5pt).

## Adjudication — three-way check (c), Q42 `1000` miss

`three_way_check.py` (c) reports missing=[(42, '1000')]: Q42's key is `1000`
but the naive substring search does not find it in the article. This is a
**check artifact, not a content defect**: the article writes the fee as
`1,000원` (with comma) — "이용료는 1,000원이에요" (P3 prose, text.md line 351)
— and the key `1000` is the same number without the comma. The identical
check run against the core's own artifacts gives the identical miss
[(42, '1000')]. No source change; the check should normalise commas if it is
reused. (The ko-en precedent log could not be located — their scratch has
`three_way_check.py` but no `three_way.log` — so the core run is the
verification.)

## Gates (this build, all re-run on the rebuilt artifacts)

- `run.py`: zero warnings (no FLOW OVERFLOW / HEAD TOO WIDE); TOTAL 150
  (A2 50 / B1 73 / B2 27); model text 151 chars. Log `build.log`.
- `tools/freeze.py baseline`: **8/8** byte-identical to the core's shipped SVGs.
  Freeze diff adjudication: **UNEXPLAINED ADDED 0, UNEXPLAINED REMOVED 0**.
- `tools/p8.py extract`: noted set **150 of 150**. `compare` (this P8 vs core
  P8): **CLEAN**, keydiff=[138, 139] (legitimate translation diffs).
- 150-item three-way check: (a) 147/150, diff=[138, 139, 150] (legitimate);
  (b) 149/149; (c) Q42 artifact (see above).
- `tools/occlusion_audit.py`: **0 flags** (selftest OK).
- `boxtitle_check.py`: 101 titles, 1073 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal**.
- `spill_sweep.py`: 56 boxes, 406 candidates, **0 SPILL, 406 OBSERVE**.
- Text layer: pdftotext print vs web byte-identical (see above).
- `checks_ko_en.py`: gloss fails **0**; P7 phrases **8/8 verbatim**; orphan
  **0**; dates verified.
- `check_gloss_ko_en.py`: 8 fails — all adjudicated false positives (1
  dictionary form + 7 wrap-split, each independently verified present).
- Visual sweep: all 8 cards read in full — 0 findings (see
  `proofread-round1-self.md`).

## Render-lock notes (this build)

- Render lock was held by `fanout-ko-de-dec08` (pid 2033, claimed
  2026-12-08T20:23:11Z) while this build waited — never touched it. My lock:
  claimed 2026-12-08T21:13:35Z via `mkdir` (5 s tight foreground polling
  after 2-min polling failed to win it), render.py rc=0 21:19:14Z, webpdf.py
  rc=0 21:22:47Z, released cleanly 21:22:47Z. Memory 810 MB available at
  claim (≥500 MB gate).
