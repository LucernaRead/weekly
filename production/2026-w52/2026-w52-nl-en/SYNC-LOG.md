# SYNC-LOG — W52 nl-en fan-out (2026-12-14)

- Core copied from production/2026-w52/core-nl (FINAL round 3, four
  SHA verified before copying; see WEEKLY-KIT). Core copies of its
  proofread reports / FIX-LOG / nl-nl text moved to builder scratch,
  not deleted.
- Translation: scratch map.json (254 entries [old, new, count]) +
  apply_map.py (two-phase: all counts verified on in-memory copies,
  abort without writing on mismatch; longest-first). Only explanation
  layer changed; Dutch articles, stems, keys, captions, TO-FILL
  markers untouched. Exceptions: keys 137/138 English, stems 139/140
  English, key 150 English.
- svglib.py: _D5_READER "cjk" → "latin"; D2 trailing-space fix ported
  verbatim from W51 nl-en (ex core-ko).
- F1: P1 word-of-week gloss shortened (occlusion COVER+TEXTX vs
  IN HET KORT box), then to one line (second line crossed the rule).
- F2: space before English parenthetical glosses (P1 figures, P5
  box, P6 vuurwerk box; core fullwidth parens needed none), ") —"
  spacing, P5 "december (watch …)".
- F3: P1 top strip centre "EVERY WEEK IN DUTCH" overlapped the date
  line → "DUTCH, WEEKLY" (measured: centre ends 1240, date starts
  1267).
- Render: lock + memory gate (avail ≥500 MB; claimed at 3360 MB,
  1 s poll after 5 s poll lost races for ~40 min). Print/web raw →
  flate_to_jpeg q80; pdftotext identical; render diff ≤0.0005.
- Gates all re-run on final build: freeze baseline 8/8 + diff,
  p8 CLEAN, occlusion 0, boxtitle 0 DEFECT, spill 0 SPILL.
- Not published: no insert, no commit, no push, index.json untouched.
