# SYNC-LOG — W53 nl-en fan-out (2026-12-21)

- Core copied from production/2026-w53/core-nl (FINAL round 6, four
  SHA verified before copying; see WEEKLY-KIT). Core copies of its
  proofread reports / KIT / nl-nl text moved to builder scratch,
  not deleted.
- Translation: scratch trans1–4.py + map.json (254 entries
  [old, new, count], 492 occurrences) + apply_map.py (two-phase: all
  counts verified on in-memory copies, abort without writing on
  mismatch; placeholder pass). Only explanation layer changed; Dutch
  articles, stems, keys, captions, TO-FILL markers untouched.
  Exceptions: keys 137/138 English, stems 139/140 English, key 150
  English. Masthead line replaced by the visible pairing badge
  (TEXT IN DUTCH / EXPLANATIONS IN ENGLISH), as W52 nl-en.
- svglib.py: _D5_READER "cjk" → "latin"; D2 trailing-space fix ported
  verbatim from W52 nl-en.
- F1: P3 gloss shortened (FLOW OVERFLOW P3-feature), P2 box title
  "Memory hook" → "Hook" (boxtitle DEFECT +41px).
- F2: P7 golden-sentence translations shortened (occlusion COVER:
  last translation under the VOLGENDE WEEK box; card re-viewed clean).
- Render: lock + memory gate (avail ≥500 MB; claimed at 1941 MB and
  1427 MB, 1 s poll after 5 s poll lost races; own lock released both
  times). Print/web raw → flate_to_jpeg q80; pdftotext identical;
  render diff ≤0.0005.
- Gates all re-run on final build: freeze baseline 8/8 + diff,
  p8 CLEAN, occlusion 0, boxtitle 0 DEFECT, spill 0 SPILL.
- Not published: no insert, no commit, no push, index.json untouched.
