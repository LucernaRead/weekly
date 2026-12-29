# FIX-LOG — 2027-w01-zh-tw-pt (VOL.11)

## 2026-12-28 core-sync fix (zh-tw-nl independent proofread round 2, problem 1)

Core-layer defect fixed in core-zh-tw first (see core FIX-LOG.md),
synced here verbatim. No publication, no git operations.

**P6 deep-read first paragraph** (`content56.py:130`): 「比連假前後
各多一天多」 → 「比連假前多兩天、後多一天，共多三天」 (break
Feb 4–10, HSR transport Feb 2–11 = 2 days before + 1 after = 3 more;
fixed core text
4da8b7f99be6fbef477c225143a6709c2e26cd73e7e6cef1d1b1f6ce043cbf9d).
Portuguese explanation layer untouched; TO-FILL 31 markers preserved
(SVG count 31); zh-cn not consulted; no exercise/answer/ABSTRACT
change.

Rebuild: scratch copy only (`hidden_files/w01/fix-p6-zhtw/pt/`,
tools/run_build.py wrapper run+render; `run.py` never run in the
edition dir). Only `svg/p6-deep.svg` and `cards/p6-deep.png` changed;
other 7 SVGs/cards byte-identical. Render under
`tools/render.lock.d` (atomic mkdir + owner.txt, MemAvailable
730 MB at acquisition, own lock released after): wrapper render
(jpeg_passthrough A4 150 PPI q80 + font_dedup, print now 897,051 B)
→ webpdf.py → flate_to_jpeg q80 → font_dedup → text.md export.

Gates re-run (logs in scratch fix-p6-zhtw/pt-*.log): run TOTAL 150,
zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE; checks.py
PASS; freeze.py diff --strict-cjk vs fixed core: added CJK 0 (Latin
added = Portuguese explanation layer, expected); p8.py compare
CLEAN missing=[] extra=0 keydiff=[] (150/150); occlusion_audit
selftest OK, 0 flags, NEW vs core 0; boxtitle_check 46 titles, 576
body lines, 0 DEFECT / 0 OBSERVE / 0 marginal; spill_sweep 46 boxes,
0 SPILL (153 OBSERVE); pdftotext -layout print vs web
byte-identical, 106,482 B; both PDFs 8 pages, 1462.5×2025 pts;
pdffonts TC faces only (print Noto Serif/Sans CJK tc + Newsreader,
web Lucerna*TC + LucernaNewsreader), no SC/JP/KR. P6 card viewed in
full: new sentence wraps cleanly, no overflow/overlap/footer
intrusion. Awaiting independent re-proofread; not self-certified
FINAL.

## SHA-256 / bytes after fix

- 2027-w01-zh-tw-pt.text.md — d68684f2504156e410946940d37ae3f3c599fb4eb71593622b37a678edbdbff7 — 49,431 B
- Lucerna-VOL11.pdf — fc65670182d8c50156633c6cd81424498b36668ebfff18b3fee0457c568154e0 — 897,051 B
- Lucerna-VOL11-web.pdf — f72fc4537d4f2f2942d429eddef73fc11b9013872535c2ba3e77df41d72c860f — 904,530 B
- ABSTRACT.txt — 4ff42e289a27ad4e10b8b6ae56a8322b4cb9a782f9eaef20f4600f813e1fd1ad — 534 B (unchanged)
