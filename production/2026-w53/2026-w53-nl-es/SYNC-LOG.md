# SYNC-LOG — W53 nl-es fan-out (2026-12-22)

- Core copied from production/2026-w53/core-nl (FINAL round 6, four
  SHA verified before copying; see WEEKLY-KIT). Core copies of its
  proofread reports / KIT / nl-nl text / PDFs / ABSTRACT moved to
  builder scratch core-copies/, not deleted.
- Translation: scratch trans1–3.py + map.json (261 entries
  [old, new, count], 549 occurrences) + apply_map.py (two-phase: all
  counts verified on in-memory copies, abort without writing on
  mismatch; placeholder pass longest-first). Inventory cross-checked
  against core↔nl-en source diff so no explanation string was missed;
  Spanish written natively, W52 nl-es furniture. Only explanation
  layer changed; Dutch articles, matching/cloze stems, keys, captions,
  TO-FILL markers untouched. Exceptions: keys 137/138 Spanish, stems
  139/140 Spanish, key 150 Spanish.
- svglib.py: _D5_READER "cjk" → "latin"; D2 trailing-space fix ported
  verbatim from W53 nl-en.
- F1: P3 gloss shortened (FLOW OVERFLOW P3-feature).
- F2: boxtitle DEFECTs: P1 "En este número" → "Contenido", P7
  "Palabra de la semana" → "Palabra semanal".
- F3 (card viewing): P1 band subtitle shortened (overlap with Dutch
  band title), agenda sub and word-of-week gloss shortened (right-edge
  clip); P6 parenthetical spacing; P7 golden-sentence translations
  shortened (last line under VOLGENDE WEEK box). P1/P7 re-viewed clean.
- Render: lock + memory gate (MemAvailable ≥500 MB; final claim after
  2641 tight-poll tries at 0.05 s, 1,542,684 kB; own lock released).
  Print/web raw → flate_to_jpeg q80; pdftotext identical;
  render diff ≤0.0005.
- Gates all re-run on final build: freeze baseline 8/8 + diff
  (added CJK 17, all U+3000), p8 CLEAN 150/150 keydiff [137,138],
  occlusion 0, boxtitle 0 DEFECT, spill 0 SPILL.
- Not published: no insert, no commit, no push, index.json untouched.
