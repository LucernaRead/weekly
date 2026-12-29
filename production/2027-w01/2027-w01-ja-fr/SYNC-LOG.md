# SYNC-LOG — 2027-w01 ja-fr (VOL.11)

- 2026-12-28 builder: read SOP + fan-out brief + trend-ja + core-ja
  KIT (round 3 zero new findings) + W53 ja-fr KIT; recomputed core
  four SHA (match dispatch). Copied core-ja to
  `production/2027-w01/2027-w01-ja-fr/`; translated explanation
  layer SC→FR via scratch map.json/apply_map.py (218 pairs, 474
  replacements, two-phase count verification). SC font face
  disabled in svglib reader routing; French furniture per W53
  ja-fr precedent. Core deliverable/proofread copies moved to
  scratch core-copies (originals remain in core-ja).
- fix1: 4 missed P8 C-section notes translated.
  fix2: P4 gloss shortened to 2 lines (FLOW OVERFLOW), P7
  error-clinic/letter French shortened (teaser/footer clearance).
  fix3: P1 numbers-box title shortened (boxtitle DEFECT +28.5px).
  fix4: translation-key final period, 3-day weekend wording,
  #93 grammar.
- Rendered cards + print/web PDFs under the atomic render lock
  (mkdir claim after tight polling, owner.txt verified self, own
  lock released only; claimed 13:59 UTC, MemAvailable 1,206 MB);
  print jpeg-passthrough + font-dedup (746,414 B), web flate q80
  (1,375,446 B), pdftotext print=web 53,619 B byte-identical.
- Self-proofread round 1 complete, zero remaining issues
  (proofread-round1.md); final four SHA in WEEKLY-KIT.md.
  Core four SHA re-verified unchanged at end.
  No insert/commit/push performed.
