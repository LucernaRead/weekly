# FIX-LOG.md — 2026-w51-ja-pt

## Fix 1 — P8 answer notes overflow (build 1 → build 2)

- Symptom (build 1, `build-run.log`): TOTAL 150 but 7× `FLOW OVERFLOW [P8-keys]`, `flow[P8-keys]` ended y=2569 vs bottom 2540.
- Root cause: Portuguese answer notes wrap longer than English — wrap audit showed PT 175 key lines vs EN 157 (19 PT-only 2-liners).
- Fix: shortened 19 notes in `new_translations_pt.py` (22 replacements), including E-section cross-refs `对照第N版` → `Ver pág. 1/3/4/7` (all four changed for consistency; added a `对照第3版` override). Rebuilt translations, re-applied.
- Verified (build 2, `build-run2.log`): `flow[P8-keys]` ended col 3/3 y=2444 (bottom 2540), 0 OVERFLOW / 0 TOO WIDE, TOTAL 150. Font NOT shrunk (kept 13.3 px = 9.975 pt; SOP floor 9.75 pt).

## Fix 2 — Waiter stale-lock check disabled (2026-12-07 21:04Z)

- Symptom: `owner.txt` format changed to a single line `<slug>-<pid>-<ts> <claim-time>`; the waiter's `awk '{print $2}'` PID parse no longer yields a PID.
- Risk: after 30 min the stale check could remove a LIVE holder's lock (`kill -0` on a non-PID always fails, so the "pid dead" test always passed).
- Fix: removed the stale-removal block from `wait-and-render-pt.sh` (note left in the script). The waiter only polls; a stale lock is handled by hand with verified PID death.
- Note: the waiter was SIGTERM-killed once (~21:59Z, runtime event) after 624 polls and restarted by hand; it then claimed the lock at 22:36:37Z.

## Fix 3 — ABSTRACT.txt missing (2026-12-07 22:40Z)

- Symptom: `ABSTRACT.txt` was not in the edition dir (nor anywhere in scratch) despite the build notes saying it was written (305 B).
- Fix: re-wrote it from the recorded text (Portuguese, single line, practice framing, no ASCII double quotes), with a trailing newline per the W50 ja-pt / W51 ja-en convention. 305 B, SHA-256 `b42b847d83c7492c05b11c5647006cc70396bfe9137049fb1e3af57101a9562c`.

## Fix 4 — qc_crops.py scale (2026-12-07 22:44Z)

- Symptom: the first crop run placed crops at the wrong y (scale 4/3 applied to junction y values) and crashed on P2 y=2286.9 (beyond the assumed 2025 canvas).
- Root cause: the SVG viewBox is `0 0 1950 2700`, so junction y values are already card px; the 4/3 factor (px→pt) does not apply.
- Fix: `SC = 1.0`, re-ran; all 13 crops re-made and visually verified.

## Print PDF slimming (not a fix — planned step, 2026-12-07 22:39–22:40Z)

- Raw render.py output: 14,904,480 B. `jpeg_passthrough.py` (A4 150 PPI q80, 4 images swapped) → 9,595,415 B. `font_dedup.py` (4 CJK families merged, 8/8 pages remapped) → 806,264 B (<1 MB target). Text verified byte-identical raw vs slimmed (pdftotext plain + layout). Raw file kept in scratch as `print-raw-14.9MB.pdf`.

## Investigated and NOT changed

- **P1-geminids 8 px over nominal bottom:** `flow[P1-geminids]` ends y=2298 vs bottom 2290 in BOTH the edition and the core. Not a defect; no action taken.
- **P6-ex tight:** `flow[P6-ex]` ends 2574/2580 in both edition and core. Not a defect; no action taken.
- **P8 subtitle kept Japanese** per W50 precedent (same as EN).
- **33 unspaced mid<0 junction rows** are the known `（` → `8` / digit-inside-Japanese model artifact class, identical in EN (33) and core. Not defects; no action taken.

## Fix 5 — round-2 defects: P1 caption + P3 watermark (2026-12-07 23:0xZ)

- Verdict: round-2 independent proofread NOT FINAL, 2 issues, both fanout
  regressions against core-ja r5 (core fixed both; this fanout carried the
  pre-fix versions). Fixed below; no other content changed.

### Fix 5a — P1 cinema caption misdescribed the photo

- Location: `content12.py:122`, `assets/CREDITS.md:6`, P1 caption.
- Defect: facade (exterior) photo captioned `映画館の客席。` ("cinema
  seats"). Core r5 has `映画館の外観。` (core Fix 3, r4).
- Fix: `客席` → `外観` in `content12.py:122` (character-count neutral);
  `assets/CREDITS.md:6` "Cinema auditorium" → "Cinema facade (exterior)"
  to match core. Rebuilt P1 only.
- Verified: text runs `外観` 1× / `客席` 0× in p1 SVG, `.text.md`
  (line 339), and both PDF text layers; viewed the rendered P1 card at
  2× — facade photo with caption `映画館の外観。` underneath.

### Fix 5b — P3 Kiyomizu photo watermark still visible

- Location: `assets/kiyomizu-red-house.jpg`, P3 col 3 photo.
- Defect: placed asset was the pre-fix 960×720 file (191,098 B, SHA
  `651cb3de…`); `REDMI NOTE 13 PRO` + `2026.06.18 06:49` legible on the
  rendered P3 card at 2×. Core r5 fixed this in Fix 4 (crop bottom 52 px
  at y=668 → 960×668).
- Fix: replaced the placed asset with the exact core r5 cropped file
  (960×668, 189,926 B, SHA `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`,
  SHA verified after copy). Pre-fix file backed up byte-identical to
  `scratch-fix-ja-pt-dec07/kiyomizu-red-house-PREFIX-960x720.jpg`
  (SHA `651cb3de…`, cmp clean). Rebuilt P3 only; placement unchanged
  (x=1439.5 y=200 w=422.5 h=290); P3 text diff vs old SVG (excl. data
  URIs): 0 lines; embedded image bytes now hash to `4c0b0ace…`.
- Verified: viewed the rendered P3 photo at 2× (full photo + bottom
  strip) — no watermark text anywhere; temple composition intact.

### Rebuild + gates (all re-run after the fixes)

- Scratch-copy `run.py`: TOTAL 150, HEAD/FLOW/BOXTITLE 0; only p1 and
  p3 SVGs changed (hashes in `scratch-fix-ja-pt-dec07/`).
- Render under the render lock (claimed 23:08:16Z, free 536 MB):
  raw print 14,770,503 B → jpeg_passthrough (A4 150 PPI) 9,593,900 B →
  font_dedup 804,563 B (<1 MB); web PDF 2,371,622 B, 52,476 text bytes.
- Text byte-identical: raw vs slimmed print (plain + layout) and print
  vs web (plain + layout), 52,476 B each.
- Gates (`gates_fix_pt.py`): 17/17 PASS — run_log_clean, p8_extract
  150/150, p8_compare CLEAN keydiff=[137,138,139,140], p8_keydist 64
  (A24/B23/C17), freeze_repro 8/8, print_web_text posdiff=0 msdiff=0,
  pdftotext_identical 52,476 B, p8_fontsize min 9.98 pt, p8_chips = core,
  s11_svg, spill 0, occlusion 0 (0 new vs core), boxtitle 0 DEFECT,
  ja_core_checks rc=0, ja_core_bandscan rc=0.
- Freeze diff adjudicated properly this time (see
  `scratch-fix-ja-pt-dec07/gates/freeze-adjudication.txt`): every added
  CJK string is a re-segmentation of an identical core Japanese string
  after Chinese-gloss removal, or a retained core Japanese term
  (e.g. `興行収入`, `給付金`, `減税`, `言語化`, `物価の上振れリスク`);
  all 21 added CJK chars occur in the core edition overall (per-page
  set-difference artefacts + U+3000 re-wrapping); `客席` 0× in the new
  freeze diff. Latin added (426 strings) is the Portuguese layer; the
  only English-word-list hits are the Portuguese word "do" ("do ano",
  "do Japão", "do M-1"); removed Latin is the core's English masthead
  furniture + re-split answer-key fragments. No English leaks, no
  Chinese UI leftovers.
- P8 true last baseline (SVG `<text y>`, footer y=2624 excluded):
  y=2514.92, 45 px inside the 2560 guide (last content row:
  `38. 1326 — 13,26 milhões de pessoas viram o filme «Chiikawa»`).
- D2: junction scan re-run, byte-identical to the builder's log except
  the one expected line (P1 y=2252 caption junction now reads
  `映画館の外観。『` → `VIVANT`, same predicted gap 1.0); the two
  tightest junctions (P8 134 M-1, P8 21 3万) re-viewed at 2× — clear gaps.
- Final SHAs: print `14baf8c06bfac12f471665f95f7d4f81cc036587a615fa7e513c7939ed8cdb50`
  (804,563 B); web `536333d22255fe40dbea5422de3c8ace6a0117d33c33d7656bb535588e05b21f`
  (2,371,622 B); `.text.md` `bfcdc614906031f7318514bef57f62ffd7663f75a235daeefc28a7d36974bf75`
  (54,593 B); ABSTRACT.txt `b42b847d83c7492c05b11c5647006cc70396bfe9137049fb1e3af57101a9562c`
  (305 B, unchanged — no caption in it).
- No commit, no push, no git/index.json/covers touched. A fresh
  independent round-3 proofread is still to come.
