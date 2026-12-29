# FIX-LOG — 2027-w01-zh-tw-fr

## 2026-12-28 core-sentence sync (zh-tw-nl independent proofread round 2, problem 1)

Source: `2027-w01-zh-tw-nl/proofread-round2.md` problem 1 — core-layer
defect, already fixed in core (core text 4da8b7f9…); synced here
verbatim. No publication, no git operations, zh-cn not consulted.

**P6 deep-read first paragraph** (`content56.py:130`, only change):
「比連假前後各多一天多」→「比連假前多兩天、後多一天，共多三天」
(break Feb 4–10; HSR transport Feb 2–11 = 2 days before + 1 after = 3).
Rest of core and French explanation layer untouched; TO-FILL 31 kept.

Rebuild: scratch copy only (`tools/scratch/fix-zh-tw-fr-sync/`);
only `svg/p6-deep.svg` changed vs pre-sync build (other 7 byte-identical),
text.md diff confined to that paragraph's reflow. Render under
`tools/render.lock.d` (atomic mkdir + owner.txt, MemAvailable 940 MB
at acquisition, own lock released after): render.py + webpdf.py +
flate_to_jpeg q80 + font_dedup on both PDFs (KIT chain).

Gates re-run: TOTAL 150 (10/18/18/18/18/18/12/38), zero FLOW
OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE; checks.py PASS;
freeze.py diff --strict-cjk added CJK 0; p8.py compare CLEAN 150/150
missing=[] extra=0 keydiff=[]; occlusion_audit selftest OK, 0 flags,
NEW vs core 0; boxtitle_check 46 titles, 578 body lines, 0 DEFECT /
0 OBSERVE / 0 marginal; spill_sweep 46 boxes, 0 SPILL (158 OBSERVE);
pdftotext -layout print vs web byte-identical, 107,375 B, 8 pages
1462.5x2025 pts both; pdffonts TC face only (print Noto Serif/Sans
CJK tc + Newsreader, web Lucerna*TC), no SC/JP/KR; P6 card visually
checked — new sentence in place, no overflow/overlap/footer intrusion.

## SHA-256 / bytes after sync (was text 789b8439… / 50,382 B)

- 2027-w01-zh-tw-fr.text.md — 64527b9aeb1fb39ed30327101901f4619e1987f31d881f7bd08cce8618e64a6f — 50,403 B
- Lucerna-VOL11.pdf — 8d04c6e7b9b29d3ea3e4fa63f74299bdaffe27f1ed4a6893fde2e352dd92cebb — 1,102,221 B
- Lucerna-VOL11-web.pdf — cbd1dbe4809635599d481eda94272ad7699c41df3020081a104d89d18f11f233 — 904,851 B
- ABSTRACT.txt — d92771a51c8b165df6d258e5c651884584d0c7e16183cf17d2d2a4e4ea24ea3f — 550 B (unchanged)

Not self-certified FINAL; independent re-proofread pending.
