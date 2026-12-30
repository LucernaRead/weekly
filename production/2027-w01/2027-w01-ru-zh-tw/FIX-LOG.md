# FIX-LOG — 2027-w01 ru-zh-tw round2 fixes (builder, NOT FINAL)

Source: `proofread-round2-independent.md` (5 issues). Explanation layer
only; Russian core verbatim (core text SHA
`4fc7d22514922f479907944b9b1c555e7cc1664b372f553e2cd55f0c134ccb4e`);
zh-cn not consulted; TO-FILL 6 kept verbatim. .py sources edited via
exec Python count-asserted replacements (6 replacements), never write/edit.

## Fixes
1. Q60 `перерыв（中場休息）` -> `перерыв（聯盟休賽期）` (content34.py)
2. Q39 `«Чебурашка»（動畫片）` -> `«Чебурашка»（家庭電影）` (content34.py)
3. Q34 `идти → идут（走、去）` -> `идти → идут（上映）` (content34.py)
4. Q36 `собрать → соберут（收集、湊齊）` -> `собрать → соберут（賺得票房）` (content34.py)
5. `範例（{NWORDS} 個詞）` -> `範例（{NWORDS}個詞）`;
   `範例在 H 區（{NWORDS} 個詞）` -> `範例在H區（{NWORDS}個詞）` (content8.py)

Full-edition rescan: all 922 text lines re-read; every other gloss matches
its stem/article context (incl. прокат 租借 P2 vs 上映檔期 P3, играет
玩、比賽 Q61); digit-space scan of source/PDF clean apart from textmd
CJK-digit boundary spacing in headings (source `第2版練習` etc. correct)
and Latin-word spaces (VOL.12 來信 / KHL 幾乎, not digit rule).

## New four SHA-256
- text 66,469 B `df24d47e4ac30a369e6bcc532225cadb83c6cc1061a8ef4dd21c259797db8235`
- print 860,582 B `2d65b79d19833eebf3618ae6136cdd99b309c8e45b2260f0a601471c090771d3`
- web 1,010,949 B `1def2273f2c908bfb0ccbb13db5299e3c6ce3aabc223e7a1031c253513552d00`
- ABSTRACT 535 B `2f1b45ed5bc66d460954c69abcf0ee4eee1752c6dda65599091ba70b28f0b505` (unchanged)
Text diff vs previous: exactly the 11 lines carrying the 5 fixes.

## Gates (scratch-fix-ru-zh-tw, render lock avail 810 MB, own lock released)
- run.py rc0 TOTAL 150, no OVERFLOW/TOO WIDE/BOX TITLE; check_core GOLDEN
  8x2 BAD 0, gloss fails 0, orphans [], collisions 0, P8 chars 7552.
- freeze baseline 8/8 byte-identical, core integrity OK; freeze diff added
  CJK 2,373, added Latin 61 (same classes as round1, adjudicated).
- p8.py compare CLEAN 150=150 missing=[] extra=0 keydiff=[].
- occlusion_audit selftest OK, 0 flags; boxtitle 76/826 0 DEFECT/0 OBSERVE;
  spill 34 boxes 0 SPILL.
- pdftotext print=web byte-identical 61,130 B; TO-FILL 6 in text/print/web;
  both PDFs 8 pp 1462.5x2025 pt; pdffonts CJK TC only, no SC/JP/KR.
- Web flate q80 render mean-abs-diff vs web-raw worst 0.000481 <= 0.0005.
- Registry n/page/level/key vs core identical except Q150 label translated.
- Weekdays date -d Europe/Moscow re-verified; 8 cards viewed + P8 crop:
  clean, new glosses visible, no overflow/overlap/footer intrusion.
Not published, no git, not self-certified FINAL; independent re-proofread required.
