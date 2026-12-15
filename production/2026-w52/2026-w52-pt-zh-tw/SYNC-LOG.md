# SYNC-LOG — 2026-w52-pt-zh-tw
- 2026-12-14 builder (predecessor, drained by restart): copied core-pt (FINAL round 3) to
  edition dir; explanation layer translated natively in Traditional Chinese via map.json
  (199 entries / 429 replacements incl. fix2) + apply_map.py (two-phase, count-verified);
  svglib.py TC faces + kinsoku + D2 trailing-space/CJK-advance + kern-off measurement;
  run/freeze baseline+diff/p8/occlusion/boxtitle/spill/head gates run; text.md +
  ABSTRACT.txt + proofread-round1 (pre-render) written. Render lock never claimed
  (still waiting when drained); print PDF on disk was the core copy, no web PDF/KIT/SYNC.
- 2026-12-14/15 takeover builder: verified core four SHA + predecessor gates
  (run TOTAL 150 zero warnings, p8 CLEAN keydiff=[], occlusion 0, boxtitle 0, spill 0,
  freeze diff added CJK 3,216, kinsoku 0, Simplified-only scan 0, bands identical,
  TO-FILL 2 verbatim), re-exported text.md (byte-identical), rendered under lock
  (atomic mkdir, tight poll, claimed 2026-12-15T01:02:41Z, available 1,193 MB),
  webpdf, print flate q80 + font_dedup, web flate q85 (worst diff 0.000118, within
  0.0005 gate; q80 candidate 0.000469 recorded in KIT), pdftotext print/web identical,
  pdffonts TC faces, junction min 1.000 em, viewed 8 cards, wrote KIT/SYNC,
  appended proofread-round1 takeover section.
- Not published: no insert/commit/push, index.json untouched, weekly-direct untouched.
- 2026-12-15 R2-fix takeover (predecessor fixer drained by restart while waiting for the
  render lock; source fix + text.md head already on disk, PDFs still pre-fix): verified the
  fix credible (Marina passage full Portuguese, notes 129/130 Traditional Chinese; same-class
  map-vs-frozen scan clean apart from gloss-layer hits), re-ran run.py TOTAL 150 zero
  warnings, p8 compare CLEAN 150/150 keydiff=[], occlusion 0 flags, boxtitle 0 DEFECT,
  spill 0 SPILL, freeze diff added CJK 3,195; re-exported text.md (52,519 B, masthead/
  VOL.9/theme first line); clean re-render under render.lock.d (atomic mkdir, tight poll,
  claimed attempt 1,111,519, available 1,387 MB, own lock released): print raw 7,205,612 B
  -> flate q80 + font_dedup 1,290,412 B (worst diff 0.000159); web raw 1,954,279 B ->
  flate q80 891,415 B (worst diff 0.000469 <= 0.0005, q85 not needed). pdftotext print/web
  byte-identical (52,731 B plain, 107,985 B -layout), TO-FILL 2, 8 pages both, pdffonts
  TC faces only (no SC), 8 cards viewed clean (P8 Marina passage Portuguese). KIT updated
  with measured numbers. Not FINAL: fresh independent proofread required (SOP 8.4).
