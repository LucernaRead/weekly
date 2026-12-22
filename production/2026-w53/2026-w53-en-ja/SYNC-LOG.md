# SYNC-LOG — 2026-w53-en-ja (builder)

- 2026-12-21/22: SOP, fanout brief, trend-en, core-en KIT and W52 en-ja
  precedent read. Core independent proofread round 6 is FINAL; core
  four SHAs recomputed and match the core KIT. Edition and scratch
  directories created; core copied in without core deliverables or
  proofread records. Assets copied as in core, including unused
  wembley.jpg.
- Japanese explanation layer written natively from W52 en-ja furniture
  (VOL 9 -> 10). Translation applied through scratch map.json:
  186 entries, 354 count-verified quoted-literal replacements.
  English core article text, stems, options and keys left frozen.
- Build: TOTAL 150, MODEL 94, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE. Registry page/level/type counts match core;
  noted set 73/150 with no note print-status flips.
- Gates: freeze baseline 8/8 byte-identical and core integrity clean;
  freeze diff added CJK 3,406 chars and 309 Latin run/rewrap
  fragments, removed strings adjudicated explanation-layer only;
  p8 compare CLEAN with keydiff=[]; occlusion 0 flags with selftest
  positive controls fired; boxtitle 0 DEFECT / 0 OBSERVE / 0 marginal;
  spill 0 SPILL.
- Text export written from build sources with Japanese header and
  「注 — 」 gloss prefix; TO-FILL = 8 boxes verbatim in core order.
  ABSTRACT.txt is one Japanese line, 598 B, using
  「今週の話題を素材にした150問の練習」.
- Builder visual QC found and fixed a P4 caption line beginning with
  ・, a P1 caption split inside ライトアップ, and Latin-to-CJK
  overstrike in P8 answers. svglib.py now uses kern-off measurement
  plus a 2.5% pad at non-space Latin->CJK run boundaries. Final P8
  junction zoom check clean.
- Final render claimed the shared lock by atomic mkdir after 0 waits;
  available memory 1,711 MB; owner verified before render and before
  release; only own lock released. render.py + webpdf.py inside lock;
  flate_to_jpeg q80 both PDFs and font_dedup on print outside lock.
  Print raw 10,168,533 B -> 983,824 B; web raw 1,709,280 B ->
  806,755 B. pdftotext print/web/print-raw byte-identical at
  53,658 B. Render diff worst print 0.000102, web 0.000293.
- All 8 cards viewed; builder proofread round 1 complete. This is not
  a FINAL certification.
- Core-en untouched; no git/insert/publish/index.json change; no other
  edition touched. Scratch left in place for coordinator cleanup:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-en-ja/`.
