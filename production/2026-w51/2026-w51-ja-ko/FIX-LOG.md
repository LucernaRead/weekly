# FIX-LOG — 2026-w51-ja-ko (fan-out build, 2026-12-07)

Fixes made during the fan-out build (round 1, before self-proofread).
Japanese target content is byte-identical to core-ja in all cases; only the
Korean explanation layer was changed.

## Fix 1 — P8 E-note uniformity (build 2)

- Found: the four E-section answer notes used two forms for the same
  "see page N" reference: Q137 reused the W50 value
  `1면과 비교해 보세요` while Q138–Q140 used the new `N면 참조`
  (`3면 참조` / `4면 참조` / `7면 참조`). W50's inconsistency, carried
  over by reuse.
- Fix: overrode the reused value in `NEW["note"]`:
  `对照第1版` → `1면 참조`. All four E notes now read `N면 참조`.
- Verified (build 2): `flow[P8-keys]` ends y=2397 (bottom 2540) —
  exactly the core value (build 1 was 2413: the longer reused note
  wrapped to two lines). p8 extract 150/150, compare CLEAN
  (keydiff [137, 138, 139, 140], E stems, expected).

## Fix 2 — J1 dropped from a note (build 3)

- Found in the round-1 number audit: the note for the J1 matchday-20
  highlight read `20라운드 빅 매치는 고베 대 요코하마 FM이에요`,
  dropping `J1` from the source `J1第20轮焦点战是神户对横滨水手`
  (the ja-en NEW value had dropped it too; my Korean copied that).
- Fix: `J1 20라운드 빅 매치는 고베 대 요코하마 FM이에요`.
- Verified (build 3): `flow[P4-ex]` ends y=2374, `flow[P8-keys]`
  ends y=2397 — both unchanged. p8 extract 150/150, compare CLEAN.

## Not a defect — P1-geminids 8 px over nominal bottom

- `flow[P1-geminids]` ends y=2298 vs bottom 2290 in BOTH the edition
  and the core (same as W51 ja-en). Japanese content is byte-identical
  to the core; the quiz hline at 2346 leaves 48 px clearance.
  No action taken.

## Build history

- Build 1: apply replaced=466, missing-role-literals=255 (all frozen
  Japanese, residual set identical to ja-en's), problems=0. run.py
  TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 BOX TITLE TOO WIDE.
  P8-keys ended y=2413.
- Build 2: Fix 1 only. P8-keys ends y=2397 (= core).
- Build 3: Fix 2 only. All flows unchanged from build 2.

## Render (2026-12-07, after build 3)

- Render lock: waited ~40 min (468 polls at 5 s; queue ja-de → it-fr →
  ja-it → it-en → it-de → ja-zh-tw → ja-es → cascade-en-nl); claimed
  21:21:56Z at free=506 MB. Lock released by the waiter script on exit.
- Chain (all under the lock): `render.py` → `jpeg_passthrough.py`
  (A4 150 PPI q80, run_build.py wired defaults) → `font_dedup.py` →
  `webpdf.py svg`. rc=0.
- Print PDF 872,561 B (< 1 MB target). Web PDF 2,559,738 B,
  52,602 text bytes (real text layer).
- 8 cards rendered (1950×2700). No render errors.

## Cascade re-fan-out from fixed core-ja r5 (2026-12-07, cascade agent)

Source core: round-7 FINAL, print PDF SHA
`1c5d6e60350f0652275f269232ced38d27e68f2ab8e9252f9fb3c641b76c1b2c`
(930,374 B), web PDF SHA
`989f5da1ba4330770be22adf1bda16bec5cf2b3ec9f6bb585fd98ff5c38bab99`
(2,626,490 B). Two fixes vs the core this edition was built from.

- Method: copied the original `apply_fanout_ja_ko.py` to
  `scratch-cascade-ja-ko-dec07/apply_fanout_ja_ko_cascade.py`,
  repointed ED to `scratch-cascade-ja-ko-dec07/build4` (NEVER the live
  edition dir — the script wipes ED first), ran it against the fixed
  core. Result identical to build 1: replaced=466,
  missing-role-literals=255, problems=0. Diff build4 vs edition: ONLY
  3 files — `content12.py:122` caption line, `assets/CREDITS.md`
  ("Cinema auditorium" → "Cinema facade (exterior)"),
  `assets/kiyomizu-red-house.jpg` (960×720 → 960×668, SHA
  `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`).
  Fixes 1 (P8 E-note `1면 참조`) and 2 (J1 note) reproduce from
  `translations.json`/`new_translations.py` — verified present in build4.
  The 3 files were copied into the edition dir; full diff then clean.
- SVG rebuild in scratch only (`build4/run.py`, TOTAL 150, 0 overflow):
  only `p1-hyoushi.svg` (caption text) and `p3-bunka.svg` (embedded
  image bytes only; text byte-identical, placement x=1439.5 y=200
  w=422.5 h=290 unchanged) changed; copied in alone. All 8 edition
  SVGs match the scratch rebuild. `客席` 0× in all SVGs, `外観` 1× in p1.
- Render lock: waited ~14 min (170 polls at 5 s; queue fix-it-fr-r2 →
  cascade-ja-es → cascade-ja-fr → cascade-en-ru → cascade-ja-it →
  ja-nl → ja-pt); claimed 22:39:29Z at free=881 MB. Chain (all under
  the lock): `render.py` → `jpeg_passthrough.py` (A4 150 PPI q80,
  run_build.py wired defaults) → `font_dedup.py` → `webpdf.py svg`.
  rc=0. Raw render 16,910,934 B → passthrough 11,734,332 B → dedup
  **870,814 B (< 1 MB)**. Web PDF 2,546,898 B, 52,602 text bytes.
  8 cards rendered (1950×2700). Lock released cleanly.
- `.text.md` re-exported from the new SVGs (57,030 B, 6101 lines, new
  SHA `6a44fcb001a088ece9f21d379f27352896c918f4992948cb20f99b556502d979`;
  only the caption line changed, 客席 → 外観). ABSTRACT.txt unchanged.
- Gates re-run (`scratch-cascade-ja-ko-dec07/gates-cascade-run1.log`):
  ALL PASS — freeze repro 8/8; freeze diff CJK 3226 / Latin 25
  (same adjudication as build 3; caption divergence gone); p8 extract
  150/150, compare CLEAN keydiff [137, 138, 139, 140]; keydist 64
  A24/B23/C17; print/web text 8/8 posdiff=0 msdiff=0, pdftotext
  byte-identical 52,602 B; P8 min font 9.98 pt; **P8 true last baseline
  y=2514.9** (PDF span origin AND SVG `<text y>` agree; guide 2560);
  chips core = edition; §1.1 clean; spill 0; occlusion 0; boxtitle 0.
- Self-proofread round 3 (`proofread-round3.md`): 8 cards read
  visually; P1 caption `映画館の外観` verified on the card; P3 photo
  viewed at 2× (full photo + bottom strip) — watermark GONE, no
  remnant. **FINAL — 0 issues.**

## Post-render file recovery (2026-12-07 ~21:01)

- `2026-w51-ja-ko.text.md` and `ABSTRACT.txt` were found missing from
  the edition dir before the render (cause unknown — no process in this
  session deletes edition files; the it-es render ran in its own dir).
  Both were recreated from known-good sources before the render:
  text.md re-exported from the final build-3 SVGs (57,030 B, 6101 lines;
  P8 answers 1–150 present, 0 Simplified-Chinese residue, 3203 Korean
  syllables, 18 해설 boxes, TO-FILL 5); ABSTRACT.txt rewritten from the
  recorded 241-byte line and verified at exactly 241 bytes
  (SHA-256 4227d40a…).
