FINAL — zero findings. Independent proofread round 3, 2027-w01-zh-tw-en VOL.11 (2027-01-04–01-10), 2026-12-28, after core-sync fix.

## Sync sentence and identity with fixed core
- P6 sentence verbatim 「比連假前多兩天、後多一天，共多三天」 in content56.py:130 and rendered on p6 card; old 「比連假前後各多一天多」 absent from sources/text/svg. Arithmetic verified: break Feb 4–10 = 7 days, HSR transport Feb 2–11 = 10 days, 2 before + 1 after = 3.
- diff -rq vs core-zh-tw: content sources, assets, svg/, cards/, text.md, ABSTRACT identical; only KIT/FIX-LOG/proofread records, SYNC-LOG, __pycache__ and the two PDF binaries differ (print same 894,051 B; web 901,517 vs core 901,529 B). Explanation layer English throughout; zh-cn not consulted, no Simplified conversion.

## Four SHA-256 / bytes recomputed (= dispatch/KIT/FIX-LOG)
- text 48,154 B 4da8b7f99be6fbef477c225143a6709c2e26cd73e7e6cef1d1b1f6ce043cbf9d (= fixed core)
- print 894,051 B f75f268e716374b0c056f4c3276aab6c1873fef7e1f68cc18691a3f118b48e41
- web 901,517 B 1174b81ee2f1342dd5e5e328e2da0892933c4d07d765203b8fa87fcc95ec6aa9
- ABSTRACT 471 B 983efb6379021e4430135d89773cf8201be14d46a377577265232d68a763fec6

## Full read, answers, dates, TO-FILL, promises
- All visible text read in full (content12/34/56/7/8): native Traditional Chinese, no Simplified-only characters, glossed words present in articles, English notes/furniture/answer notes, no VOL.10/W53 leftover, no internal labels, no repeated words.
- All 150 answers rechecked vs articles/chart/registry: continuous 1–150, by page 10/18/18/18/18/18/12/38, A2 44/B1 74/B2 32, types 單選 67/完成句子 54/配對 16/完形單選 12/寫作 1, model 126 chars. Arithmetic re-verified (7/10/11/21, 10−7=3, 21−11=10, Jan 23–Feb 4 = 13, lights 5 h, Jan 4–22 = 18, Jan 4–10 six apart).
- Weekdays date -d Asia/Taipei: Jan 3 Sun, 4 Mon, 5 Tue, 9 Sat, 10 Sun, 17 Sun, 20 Wed, 21 Thu, 22 Fri, 23 Sat, 24 Sun, 31 Sun, Feb 4 Thu, 5 Fri, 6 Sat, 10 Wed, 11 Thu — all as printed. Facts cross-checked against trend-zh-tw.md sources; no international politics, no Chinese domestic politics.
- TO-FILL 31 in text (2026-12-27 ×4, 2027-01-01 ×6, 2027-01-03 ×9, 2027-01-05 ×2, 2027-01-10 ×10), matching KIT; by design, not blocking. W53 promises fulfilled as in KIT (tickets Jan 4–5 lead; GSAT Jan 5 lookup vs Jan 21 viewing; WinterFest closing; reader letters editor-example disclosure rolling to VOL.12).

## Gates re-run by me (scratch-proof-zh-tw-en-r3/)
- Scratch rebuild (run.py never in edition dir): TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE; 8 SVG byte-identical to shipped. checks.py PASS (8 golden quotes 2× each, SIMP_ONLY_HITS [], P4 dots and P6 bars 7/10/11/21 exact).
- occlusion_audit: selftest fired all six classes; edition 0 flags, core 0, NEW vs core 0. boxtitle_check: 46 titles, 569 body lines, 0 DEFECT/0 OBSERVE/0 marginal. spill_sweep: 46 boxes, 0 SPILL (155 OBSERVE, same class as core).
- freeze.py diff --strict-cjk vs fixed core: +0/−0 strings every page, added CJK 0, added Latin 0. p8.py compare CLEAN missing=[] extra=0 keydiff=[] (150/150).
- pdftotext -layout print vs web byte-identical, 102,689 B; both PDFs 8 pages, 1462.5×2025 pts. pdffonts TC faces only (print Noto Serif/Sans CJK TC + Newsreader; web LucernaNoto*TC + LucernaNewsreader), no SC/JP/KR face.
- All 8 cards viewed: no overflow, overlap, footer intrusion or line-start punctuation; photos captioned 資料照片 with not-the-named-venue disclaimers and CC0/PD credits; P4 timeline dots Jan 5/9/10, P6 bars 7/10/11/21.

No files modified except this report; no publish, no git.
