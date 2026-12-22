# SYNC-LOG — W53 nl-fr fan-out (2026-12-22)

- Core core-nl verified FINAL (independent round 6, zero findings);
  four SHA recomputed and matched KIT before building. Dutch core layer
  frozen verbatim; only the explanation layer is French.
- Build base: the finished nl-en edition's source structure (same frozen
  Dutch, _D5_READER=latin, D2 trailing-space fix in svglib.py), with the
  whole explanation layer re-written natively in French via scratch
  trans.py + map.json (250 entries [old, new, count], 494 occurrences;
  counts verified on in-memory copies before writing, abort on any
  mismatch). Furniture/type names follow W52 nl-fr. Exceptions: keys
  137/138 French, stems 139/140 French with Dutch keys, key 150 French.
  Matching/cloze stems stay Dutch. Source-limited half-sentences kept.
  TO-FILL markers (8 printed) verbatim. Excerpt copied verbatim from
  donor nl-en frontmatter into WEEKLY-KIT for the publisher;
  exercises=150.
- Fixes during build: P3 gloss shortened (FLOW OVERFLOW P3-feature);
  P1 figures box title shortened (occlusion TEXTX) and top-strip gloss
  shortened (touched the week line); P7 word box title shortened
  (boxtitle DEFECT +12.1px); P7 golden-sentence translations shortened
  twice (last translation under the VOLGENDE WEEK box; card + crop
  re-viewed clean). Band wording avoids the standalone word that trips
  the .text.md internal-semantics grep.
- Render: tools/render.lock.d atomic mkdir + owner.txt self-check,
  memory gate avail ≥500 MB (claimed at 721 / 1280 / 2318 / 1671 MB),
  own lock released each time, others' locks never touched. Print/web
  raw → flate_to_jpeg q80; pdftotext print == web byte-identical;
  render diff ≤0.0005.
- Gates on final build: freeze baseline 8/8 + diff (added CJK only
  U+3000 ×9), p8 CLEAN 150/150 keydiff [137, 138], occlusion 0 flags,
  boxtitle 0 DEFECT, spill 0 SPILL. 8 cards viewed.
- Not published: no insert, no commit, no push, index.json untouched.
