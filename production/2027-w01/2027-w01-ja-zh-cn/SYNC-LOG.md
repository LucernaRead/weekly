# SYNC-LOG — 2027-w01-ja-zh-cn (VOL.11)

2026-12-28 builder sync from core-ja (round-3 zero new findings,
NOT FINAL only for 7 by-design TO-FILL bridges).

- Core four SHA verified before and after, unchanged (see
  WEEKLY-KIT.md). Core is already Japanese text + Simplified
  Chinese explanation, so this edition is a byte-identical copy
  of the core sources/assets/ABSTRACT; no translation map, no
  content edits, zh-tw not consulted. Only `render.py` BASE +
  print PDF name changed (`Lucerna-VOL11-ja-zh-cn.pdf`, W53
  naming convention), via exec Python replace with count
  assertions.
- Built in scratch copy (not edition dir): run.py TOTAL 150 zero
  warnings; 8 SVGs byte-identical to core; dump_reg 150 notes
  nonempty; text.md byte-identical to core; freeze baseline 8/8,
  diff --strict-cjk added CJK 0; p8 compare CLEAN 150/150;
  occlusion 0; boxtitle 0 DEFECT; spill 0 SPILL.
- Rendered under atomic render lock (MemAvailable 3,170 MB at
  claim, own lock released): 8 cards 1950×2700 viewed, print PDF
  via jpeg_passthrough + font_dedup, web PDF via webpdf +
  flate_to_jpeg q80 (render diff mean 0.000069, max 0.000322
  ≤0.0005). pdftotext print=web 51,575 B identical; pdffonts
  JP+SC both PDFs, no TC.
- TO-FILL 7 carried verbatim (大発会 movement, 二十歳のつどい
  scenes, 紅白 result, 春高バレー/花園/大学ラグビー champions,
  箱根駅伝 winner); no answer depends on them.
- Not FINAL: builder self-proofread round 1 only
  (`proofread-round1.md`); independent proofread still required.
  No insert/commit/push; weekly-direct untouched.
