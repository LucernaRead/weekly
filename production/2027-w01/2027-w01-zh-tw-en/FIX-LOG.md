# FIX-LOG — 2027-w01-zh-tw-en (VOL.11)

## 2026-12-28 core-sync fix (zh-tw-nl independent proofread round 2, problem 1)

Core-layer defect fixed in core-zh-tw first (see core FIX-LOG.md),
synced here verbatim. No publication, no git operations.

**P6 deep-read first paragraph** (`content56.py:130`): 「比連假前後
各多一天多」 → 「比連假前多兩天、後多一天，共多三天」 (break
Feb 4–10, HSR transport Feb 2–11 = 2 days before + 1 after = 3 more).
English explanation layer untouched; TO-FILL 31 markers preserved
(SVG count 31); no exercise/answer/ABSTRACT change.

Rebuild: scratch copy only (`hidden_files/w01/fix-p6-zhtw/en/`,
tools/run_build.py wrapper run+render; `run.py` never run in the
edition dir). Only `svg/p6-deep.svg` and `cards/p6-deep.png` changed;
all 8 SVGs/cards byte-identical to the fixed core. Render under
`tools/render.lock.d` (atomic mkdir + owner.txt, MemAvailable
2660 MB at acquisition, own lock released after): wrapper render
(jpeg_passthrough A4 150 PPI q80 + font_dedup, print now 894,051 B)
→ webpdf.py → flate_to_jpeg q80 → font_dedup → text.md export.

Gates re-run (logs in scratch fix-p6-zhtw/): run TOTAL 150, zero FLOW
OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE; checks.py PASS;
freeze.py diff --strict-cjk vs fixed core: +0/-0 strings every page,
added CJK 0, added Latin 0; p8.py compare CLEAN missing=[] extra=0
keydiff=[] (150/150); occlusion_audit selftest OK, 0 flags, NEW vs
core 0; boxtitle_check 46 titles, 569 body lines, 0 DEFECT /
0 OBSERVE / 0 marginal; spill_sweep 46 boxes, 0 SPILL (155 OBSERVE);
pdftotext -layout print vs web byte-identical, 102,689 B; both PDFs
8 pages, 1462.5×2025 pts; pdffonts TC faces only (print Noto
Serif/Sans CJK TC + Newsreader, web LucernaNoto*TC +
LucernaNewsreader), no SC/JP/KR. Cards byte-identical to core
(P6 viewed in full there, P1 spot-checked). Awaiting independent
re-proofread; not self-certified FINAL.

## SHA-256 / bytes after fix

- 2027-w01-zh-tw-en.text.md — 4da8b7f99be6fbef477c225143a6709c2e26cd73e7e6cef1d1b1f6ce043cbf9d — 48,154 B
- Lucerna-VOL11.pdf — f75f268e716374b0c056f4c3276aab6c1873fef7e1f68cc18691a3f118b48e41 — 894,051 B
- Lucerna-VOL11-web.pdf — 1174b81ee2f1342dd5e5e328e2da0892933c4d07d765203b8fa87fcc95ec6aa9 — 901,517 B
- ABSTRACT.txt — 983efb6379021e4430135d89773cf8201be14d46a377577265232d68a763fec6 — 471 B (unchanged)
