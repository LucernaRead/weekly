# SYNC-LOG — 2026-w52-ja-zh-cn (VOL.9)

2026-12-14/15 builder sync from core-ja (round-4 FINAL).

- Core four SHA verified before and after, unchanged (see
  WEEKLY-KIT.md). Core is already Japanese text + Simplified
  Chinese explanation, so this edition is a byte-identical copy
  of the core sources/assets/ABSTRACT; no translation map, no
  content edits. Only `render.py` BASE + print PDF name changed
  (`Lucerna-VOL9-ja-zh-cn.pdf`, W51 naming convention).
- Rebuilt in edition dir: run.py TOTAL 150 zero warnings;
  8 SVGs byte-identical to core; dump_reg 150 (Q31 key A=42);
  text.md byte-identical to core; freeze baseline 8/8, diff
  --strict-cjk added CJK 0; p8 compare CLEAN 150/150 note-set
  equal; occlusion 0; boxtitle 0 DEFECT; spill 0 SPILL.
- Rendered under atomic render lock (avail 1085 MB at claim,
  own lock released): 8 cards 1950×2700 viewed full-size,
  print PDF via jpeg_passthrough + font_dedup, web PDF via
  webpdf + flate_to_jpeg q80 (render diff mean 0.000069,
  max 0.000187 ≤0.0005, no q85). pdftotext print=web
  51,255 B identical; pdffonts JP+SC both PDFs.
- TO-FILL 5 carried verbatim (M-1 champion, 紅白 song list,
  figure champions, ekiden champion schools, 天皇杯 results).
- Not FINAL: builder self-proofread round 1 only
  (`proofread-round1.md`); independent proofread still required.
  No insert/commit/push; weekly-direct untouched.
