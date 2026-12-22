# SYNC-LOG — 2026-w53-ja-zh-cn (VOL.10)

2026-12-22 builder sync from core-ja (round-4 FINAL).

- Core four SHA verified before and after, unchanged (see
  WEEKLY-KIT.md). Core is already Japanese text + Simplified
  Chinese explanation, so this edition is a byte-identical copy
  of the core sources/assets/ABSTRACT; no translation map, no
  content edits. Only `render.py` BASE + print PDF name changed
  (`Lucerna-VOL10-ja-zh-cn.pdf`, W52 naming convention), via exec
  Python replace with count assertions.
- Rebuilt in edition dir: run.py TOTAL 150 zero warnings;
  8 SVGs byte-identical to core; dump_reg 150; text.md
  byte-identical to core; freeze baseline 8/8, diff
  --strict-cjk added CJK 0; p8 compare CLEAN 150/150 note-set
  equal; occlusion 0; boxtitle 0 DEFECT; spill 0 SPILL.
- Rendered under atomic render lock (MemAvailable 1,333 MB at
  claim, own lock released): 8 cards 1950×2700 viewed
  full-size, print PDF via jpeg_passthrough + font_dedup, web
  PDF via webpdf + flate_to_jpeg q80 (render diff mean
  0.000069, max 0.000187 ≤0.0005). pdftotext print=web
  49,608 B identical; pdffonts JP+SC both PDFs.
- TO-FILL 6 carried verbatim (Hakone winners, Kohaku
  order/result, Record Taisho winner, Hakone overall/seed,
  New Year Ekiden winner, university rugby semi-finals).
- Not FINAL: builder self-proofread round 1 only
  (`proofread-round1.md`); independent proofread still required.
  No insert/commit/push; weekly-direct untouched.
