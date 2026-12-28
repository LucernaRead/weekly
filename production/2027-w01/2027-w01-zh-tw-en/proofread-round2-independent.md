FINAL — zero findings. Independent proofread round 2, 2027-w01-zh-tw-en VOL.11 (2027-01-04–01-10), 2026-12-28.

## Basis: byte-identical to core-zh-tw round-3 independent FINAL

Core explanation layer was already English, so this edition is the core
unchanged. I verified identity myself, not from KIT claims:

- Four SHA-256/bytes recomputed in both edition and core dirs, all equal
  to dispatch/KIT: text 48,133 B
  233cceba56ff2805a7a392db3280131826e235ab9359cf6a8be0bf6f03ef5e34;
  print 1,098,890 B
  2c0f2a6501e212bd9449646367db7de01f9308d4b9460b4583a05ad3400538ad
  (slightly over 1 MB, adjudicated accepted at core stage);
  web 901,515 B
  83148c5230e79b2a5eb410687d0748073a11a0ba22e4ecdb86b1d26f71f5ed65;
  ABSTRACT 471 B
  983efb6379021e4430135d89773cf8201be14d46a377577265232d68a763fec6
  (English, single line, no ASCII quotes, 150 A2–B2, real topics).
- diff -rq core vs edition: only KIT/SYNC-LOG/proofread records and
  __pycache__ differ; all content sources, assets, svg/, cards/, PDFs,
  text.md, ABSTRACT identical. 8 SVG and 8 card PNG SHA sets identical.
- Scratch-copy rebuild (sources copied to scratch; run.py never run in
  edition dir): regenerated 8 SVG byte-identical to shipped, no
  FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- Therefore the core round-3 full proofread (text, 150 answers, facts
  freshly source-checked, promises) applies byte-for-byte; no
  Simplified conversion, zh-cn not involved, explanation layer English
  throughout, no residual other-language glosses.

## Gates re-run by me (scratch-proof-zh-tw-en-r2/)

- occlusion_audit: selftest fired all six classes; edition 0 flags,
  core 0, NEW vs core 0.
- boxtitle_check: 46 titles, 569 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- freeze.py diff --strict-cjk: +0/-0 strings every page, added CJK 0,
  added Latin 0.
- p8.py compare: core 150 noted, edition 150 noted, CLEAN
  missing=[] extra=0 keydiff=[].
- checks.py PASS: 8 golden quotes exactly 2× each, SIMP_ONLY_HITS [],
  P4 dots [385.25, 1174.25, 1371.5] and P6 bars
  [326.7, 466.7, 513.3, 980.0] exact (7/10/11/21 days).
- Registry (scratch dump): total 150 continuous, by page
  10/18/18/18/18/18/12/38, levels A2 44 / B1 74 / B2 32, types
  單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1,
  MCQ A27 B29 C23; Q150 writing model 126 chars.
- pdftotext -layout print vs web byte-identical, 102,674 B each;
  both PDFs 8 pages, 1462.5×2025 pts.
- pdffonts: print Noto Serif/Sans CJK TC + Newsreader; web
  LucernaNoto*TC subsets + LucernaNewsreader/UnifrakturMaguntia.
  No SC/JP CJK face in either; no wrong-glyph or CJK↔Latin
  space-eating seen on cards.

## Visual, dates, TO-FILL, promises

- All 8 cards viewed: no overflow, overlap, footer intrusion or
  line-start punctuation; photos captioned 資料照片 with
  not-the-named-venue disclaimers and CC0/PD credits as in KIT;
  P4 timeline dots Jan 5/9/10, P6 bars 7/10/11/21.
- Weekdays re-verified date -d Asia/Taipei: Jan 4 Mon, Jan 5 Tue,
  Jan 10 Sun, Jan 17 Sun, Jan 21 Thu, Jan 22 Fri, Jan 23 Sat,
  Jan 31 Sun, Feb 4 Thu, Feb 10 Wed — all as printed.
- Text scan: VOL.11 ×11, VOL.12 (preview) ×2, no VOL.10/W53 leftover,
  no repeated English words.
- TO-FILL 31 in source and text, by date 2026-12-27 ×4,
  2027-01-01 ×6, 2027-01-03 ×9, 2027-01-05 ×2, 2027-01-10 ×10,
  matching KIT inventory; per dispatch they do not block FINAL and
  nothing is invented ahead of date.
- W53 promises as in KIT/core FINAL (tickets Jan 4–5 lead; GSAT Jan 5
  lookup corrected vs Jan 21 viewing; WinterFest closing; reader
  letters editor-example disclosure rolling to VOL.12) — unchanged
  bytes, still fulfilled. No international politics, no Chinese
  domestic politics.

No files modified except this report; no publish, no git.
