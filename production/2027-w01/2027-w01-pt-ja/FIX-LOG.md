# FIX-LOG — 2027-w01-pt-ja round-2 fix (2026-12-28)
Source: proofread-round2.md (3 findings + 1 minor), JA explanation layer
only; Portuguese core untouched. Applied via exec Python replace script
with count assertions; same-class sweep after.
1. Weekday-first dates -> date+weekday, 12 places (P1 caption 4日月曜,
   P5 caption 7日木曜, ans.5/47 5日火曜, 51/120 9日土曜, 80/132 8日金曜,
   124/130 5日火曜, 131 6日水曜, 146 4日月曜); ans.47/51 also の before
   20時15分. Sweep: [月火水木金土日]曜[0-9] residue 0 in .py/text.
2. Ans.127: 51.79%は再選された大統領の有効票です -> …有効票の割合です.
   Sweep: 有効票です 0 (ans.83/86/92 already correct forms).
3. estreia gloss 初めての上映 -> 初めての公開・放送 (P5 gloss box +
   ans.73; covers TV Globo BBB 27). Sweep: 上映 0.
Minor: ans.31 janeiras は5日から6日の夜 -> 5日夜から6日にかけての夜.
Rebuild: scratch copy hidden_files/w01/scratch-fix-pt-ja-r2/build
(run.py not run in edition dir), TOTAL 150, zero FLOW OVERFLOW /
HEAD TOO WIDE / BOX TITLE TOO WIDE; only P1/P5/P8 SVG changed.
Render lock claimed avail 2,469 MB (>=500 MB gate, foreground polling),
released by owner; render.py + webpdf.py + flate q80 x2 + font_dedup
print 3,174,855 -> 931,271 B.
Gates rerun: occlusion 0 flags (selftest 6/6, NEW vs core 0);
p8 compare CLEAN 150/150 missing=[] extra=0 keydiff=[];
boxtitle 20 titles 0 DEFECT; spill 31 boxes 0 SPILL (73 OBSERVE);
freeze diff added CJK 3,971, added Latin 438; pdftotext print=web
53,694 B byte-identical, TO-FILL 14; both PDFs 8pp 1462.5x2025pt,
JP CJK face only; cards P1/P5/P8 viewed, no overflow/tofu.
New SHA-256 / bytes: text 53,132 B
40de8a32c0f7c49eaec8fcb6f2adef2d70f5a98ef13eab6d22fa2bb4caa82ecc;
print 931,271 B
eae70ceec3a926922e335b7e85a12d012df90baab213061dd9edc402e78e9282;
web 770,996 B
d74cd58be2632de7af70515bc5d3be9739c4537536648dd1891204c4bd7ad859;
ABSTRACT unchanged 454 B
9cc7aa275f9b6c1a3618e131046e179865098b12ea4116ce2bdb8be404e90e42.
Not published, no git, not self-certified FINAL; awaits next
independent proofreading round.
