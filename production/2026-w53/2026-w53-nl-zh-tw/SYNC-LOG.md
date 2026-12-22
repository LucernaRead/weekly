# SYNC-LOG — 2026-w53-nl-zh-tw
- 2026-12-22 builder: copied FINAL core-nl (four SHA verified start/end,
  core unmodified) into new edition dir; stale core outputs moved to
  scratch stale-core/ (not deleted).
- Explanation layer rewritten natively in Traditional Chinese (Taiwan
  usage) via scratch map.json (348 rules/732 replacements, two-phase
  count-verified) + fix1/fix2 exec-Python count-asserted fixes; Dutch
  core frozen. TC font faces + D2 trailing-space fix in svglib.py.
- Built run.py TOTAL 150 zero warnings; export_text.py .text.md;
  render under render.lock.d (owner w53-nl-zh-tw-builder, MemAvailable
  2298 MB, own lock released), flate_to_jpeg q80 + font_dedup (print).
- Gates: freeze baseline 8/8 + diff, p8 note-set 150 CLEAN
  keydiff=[137,138], occlusion 0, boxtitle 0/0, spill 0 SPILL,
  kinsoku 0, pdftotext print=web=fat=webraw 52,262 B, pdffonts TC only,
  render diff ≤0.0005, 8 cards viewed. Self-proofread round1 written.
- Not published: no insert/commit/push, index.json untouched.
