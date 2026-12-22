# SYNC-LOG — 2026-w53-fr-nl
- 2026-12-21 builder: copied core-fr (FINAL round 4, four SHA recomputed and
  matching KIT) to edition dir; core artifacts (fr-fr text/PDFs, KIT, ABSTRACT,
  core proofreads) moved to scratch-fanout-fr-nl/core-artifacts.
- expl.py replaced via map.json + two-phase apply (294 entries, 311 occurrences,
  count-verified before writing; 12 keys unchanged by design); svglib _D5_READER
  latin; render.py PDF name fr-nl. content*.py byte-identical to core (cmp).
  Furniture verbatim from tables.py furniture nl --target fr.
- Two boxtitle DEFECTs fixed by shortening agenda_sub and one mots_photo gloss;
  re-ran run.py (TOTAL 150, zero warnings) and boxtitle (0 DEFECT).
- Built, gated (freeze baseline+diff, p8 compare CLEAN keydiff=[150], occlusion 0,
  spill 0, style rc=0, edge 0), rendered once under render.lock.d (available
  1,022 MB, own lock released), webpdf + flate_to_jpeg q80 both PDFs,
  pdftotext print/web byte-identical.
- Not published: no insert/commit/push, index.json untouched.
