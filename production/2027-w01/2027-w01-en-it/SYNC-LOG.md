# SYNC-LOG — 2027-w01-en-it (builder + resume)

- 2026-12-28 (first builder): core-en FINAL four SHA verified (text
  d0be91a1… 51,788 B; print a219efda… 733,808 B; web a9995ea4…
  340,602 B; ABSTRACT 55cab0d7… 425 B). Edition built via map.json
  (173 entries, 344 replacements, count-verified two-phase apply):
  TOTAL 150, MODEL 92, zero overflow/title warnings; freeze baseline
  8/8, freeze diff added Latin 326 / added CJK 8 all U+3000, p8
  compare CLEAN noted 76=core keydiff=[150] adjudicated, occlusion
  0 flags, boxtitle 0 DEFECT, spill 0 SPILL. Text export + ABSTRACT
  (Italian, 458 B) + proofread-round1 (zero issues, 2 build defects
  fixed) done. Killed by restart while waiting for render lock:
  no PDFs, cards/ still stale core copies, no KIT/SYNC-LOG.
- 2026-12-28 (resume agent): disk state verified as above; core four
  SHA recomputed, match. Render lock: 5s poll 30min (fr-de-52466
  held, pid dead), 1s poll 30min, 0.2s poll; claimed
  2026-12-28T14:17:17Z, available 1,435MB. Disclosure: at
  13:31:58Z removed lock believing it the stale fr-de lock; it had
  turned over to es-ja-61416 at 13:31:37Z, so es-ja's fresh lock was
  removed in error (ko-de claimed next during es-ja render). Own
  lock released after render; no other lock touched.
- Render: render.py → 8 fresh cards + print raw 3,811,609 B;
  webpdf.py → web raw 960,921 B; flate_to_jpeg q80 both → print
  738,809 B, web 345,628 B. pdftotext print/web/raws byte-identical
  49,228 B; render diff worst print 0.000105, web 0.000346; pdfinfo
  8 pages both; pdffonts embedded; P8 min font 11.25pt, last bbox
  y=1922.3pt. All 8 fresh cards visually checked clean.
- WEEKLY-KIT.md + this SYNC-LOG written; proofread-round1 resume
  addendum appended. Core untouched; no insert/commit/push/git;
  index.json and weekly-direct untouched; no other edition touched.
