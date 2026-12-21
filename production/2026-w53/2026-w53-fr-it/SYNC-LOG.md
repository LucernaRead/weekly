# SYNC-LOG — 2026-w53-fr-it

- 2026-12-21: fan-out built from core-fr FINAL (round 4, zero issues). Core four SHA
  recomputed and matched core KIT before copying.
- Copied core to 2026-w53-fr-it (no .git/__pycache__); removed core text/PDFs and core
  proofread reports from the copy.
- Translated explanation layer only: scratch-fanout-fr-it/map.json (298 literal
  entries, 315 occurrences) + apply_map.py two-phase (verify all counts on a copy,
  abort writing nothing on mismatch, then write expl.py / svglib.py _D5_READER latin /
  render.py PDF name). 17 expl values unchanged by design (note_wrap, head_zoom,
  head_micro, head_micro6, stem_e1–e5, n_futur2–4, n_neg1–2, n_fill5d–e, n_cl2).
- Build fixes (expl.py only, exec replace with count assert): head_outils
  BOÎTE À OUTILS　STRUMENTI → STRUMENTI (HEAD TOO WIDE; W52 fr-it precedent);
  mots_photo "un monde ouvert — immenso da esplorare" → "— immenso"
  (boxtitle DEFECT +13.5px → 0).
- run.py TOTAL 150 zero warnings; freeze baseline 8/8; freeze diff added CJK 29 all
  U+3000; p8 compare CLEAN 121/150 keydiff=[150]; occlusion 0; boxtitle 0 DEFECT;
  spill 0 SPILL / 104 OBSERVE.
- Render under render.lock.d (own lock, owner.txt read back, available 1,190 MB,
  released own lock): 8 cards + print PDF; webpdf; flate_to_jpeg q80 both PDFs
  (4 images each), pdftotext print/web byte-identical 48,704 B before and after,
  render diff print 9.22e-05 / web 2.40e-04.
- text.md exported from SVG text runs (exporter byte-exact on core); ABSTRACT.txt
  Italian single line, no ASCII double quotes; TO-FILL 14 markers preserved, none filled.
- Not published: no git, no insert, no index.json change, no other edition touched.
