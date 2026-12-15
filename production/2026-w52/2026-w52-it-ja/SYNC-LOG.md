# SYNC-LOG — 2026-w52-it-ja

- 2026-12-14: core-it FINAL verified (round-3 independent, 0 issues; four SHA
  recomputed, all match dispatch). Core copied to edition dir
  (sources + assets only; no .git/__pycache__/old PDFs).
- Translation via map.json + apply_map.py (two-phase count check, 488
  replacements incl. FRASI Nページ refs, LA PAROLA title, svglib JP face +
  W51 kinsoku wrap). Explanation layer only; Italian core layer
  byte-identical (freeze diff adjudicated).
- Build 1: TOTAL 150, zero warnings; boxtitle DEFECT on P7
  `LETTERE DEI LETTORI　読者の手紙` (over +21.5 px) — reverted to the
  W51 it-ja form `LETTERE DEI LETTORI` (make_map.py updated to match,
  487 replacements), full rebuild (build 2), all gates PASS.
- Rendered under render.lock.d (claimed 14:05:52Z, available 2818 MB,
  released 14:06:58Z; only own lock removed). Print flate_to_jpeg q80 +
  font_dedup (4 CJKjp families), web flate_to_jpeg q80; text layers
  byte-identical pre/post and print vs web; render diff worst
  print 0.000044 / web 0.000311 (≤0.0005). Final hashes in WEEKLY-KIT.md.
- No git/insert/commit/push; index.json untouched; TO-FILL 11 markers kept.
- 2026-12-14 D-1 fix (build 3): round-2 independent proofread NOT FINAL
  (P1 IN BREVE SCI `（4` ink overlap, 0.70 em). Root cause: PIL/raqm
  CJK kern in measurement vs CairoSVG no-kern full-width advance;
  svglib `_measure()` now measures CJK-face runs with kern off.
  Junction scan 268 CJK->Latin, min 1.000 em, `（4` = 15.00 pt.
  Rebuilt + re-rendered under render.lock.d (claimed 15:25:30Z,
  available 1569 MB, released 15:27:52Z); all gates PASS; new four
  SHA in WEEKLY-KIT.md / FIX-LOG.md. No git/insert/commit/push.
