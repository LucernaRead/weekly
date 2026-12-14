# SYNC-LOG — 2026-w52-it-pt

- 2026-12-14: core-it FINAL verified (round-3 independent, 0 issues; four SHA
  recomputed, all match dispatch). Core copied to edition dir.
- Translation via map.json + apply_map.py (two-phase count check, 462
  replacements + 8 FRASI `Pagina→Página` supplement). Explanation layer only;
  Italian core layer byte-identical (freeze diff adjudicated).
- Build 1: TOTAL 150, zero warnings; all gates PASS; rendered under
  render.lock.d (available 2636 MB); flate_to_jpeg q80 both PDFs.
- Card inspection found P8 separators `— PAGINA N —` (Italian spelling);
  fixed to `— PÁGINA N —` in content8.py (map.json supplement entry),
  full rebuild (build 2), re-render (available 1943 MB), re-compress,
  all gates rerun PASS. Final hashes in WEEKLY-KIT.md.
- No git/insert/commit/push; index.json untouched; TO-FILL 11 markers kept.
