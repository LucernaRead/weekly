# FIX-LOG — 2027-w01-zh-tw-de, VOL.11

## 2026-12-28 fix round (independent proofread round 2, NOT FINAL)

Source: `proofread-round2-independent.md` — 1 finding, fixed.
No publication, no git operations.

**P3 sidebar gloss** (`content34.py` line 94): 年味小檔 gloss
"Festakte" (ceremonial acts) corrected to "Festkartei", matching
the core "Festival file" box and the sibling Kartei boxes
(Terminkartei, GSAT-Kartei, Wochenend-Kartei). Sole source change;
core zh-tw layer untouched (core text SHA
233cceba56ff2805a7a392db3280131826e235ab9359cf6a8be0bf6f03ef5e34
re-verified), TO-FILL 31 preserved, ABSTRACT unchanged.

Rebuild: run.py (TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
BOX TITLE TOO WIDE) → checks.py PASS → render under
tools/render.lock.d (atomic mkdir + owner.txt, available 2827 MB
at acquisition, own lock released after): render.py → webpdf.py →
flate_to_jpeg q80 → font_dedup on both PDFs → text.md export.
Logs in hidden_files/w01/fix-zh-tw-de-festkartei/.

Gates re-run: freeze diff --strict-cjk added CJK 0; p8 compare
CLEAN, 150/150 noted, missing=[] extra=0 keydiff=[];
occlusion_audit 0 flags, NEW vs core 0 (positive control fired);
boxtitle_check 46 titles, 587 body lines, 0 DEFECT/0 OBSERVE/
0 marginal; pdftotext -layout print vs web byte-identical,
105,038 B each; both PDFs 8 pages, 1462.5x2025 pts; pdffonts
TC faces only (Noto Serif/Sans CJK TC + Newsreader; web
Lucerna*TC subsets), no SC/JP/KR face. All 8 cards viewed:
no overflow/overlap/footer intrusion; P3 年味小檔 Festkartei
fits its box.

## SHA-256 / bytes after fix

- 2027-w01-zh-tw-de.text.md — f43b92602a83dd1a24df5f9a2c9b9b7d67818ef02b6d6f1b7850a5b4c82052cf — 49,987 B
- Lucerna-VOL11.pdf — b740e12e0865af827d067cf985c613dface77ad86b94b1688f1646ce2ff4dcd0 — 1,104,237 B
- Lucerna-VOL11-web.pdf — d502295ddf3106e278b565641a2776976b9b750e38a0907b9b4177945e52d57b — 906,872 B
- ABSTRACT.txt — 5306483c1c545fd9bfa33a26ddc5d5d7a6d231aacab2d8933fdd4b94c5cfacb3 — 603 B (unchanged)

## 2026-12-28 fix round (independent proofread round 3, NOT FINAL)

Source: `proofread-round3-independent.md` — 1 finding, fixed.
No publication, no git operations.

**P2 sidebar 上期補報 German note** (`content12.py` line 209):
"Feuerwerksmengen und Sonnenaufgang" (quantities of fireworks)
corrected to "Menschenmengen beim Feuerwerk und Sonnenaufgang",
matching the Chinese 煙火人潮 and core "Fireworks crowds and
sunrise"; wraps to two lines inside the box. Sole source change;
core zh-tw layer untouched (core text SHA
233cceba56ff2805a7a392db3280131826e235ab9359cf6a8be0bf6f03ef5e34
re-verified), TO-FILL 31 preserved, ABSTRACT unchanged.
Same-class scan: German quantity/crowd wording across
content*.py + ABSTRACT (Menge/Zahl/Publikum/Besucher/Teilnehmer/
Zuschauer/Leute/Personen/Menschen/Gäste/Fans) — remaining hits
are correct number uses (Mayday-Filmzahlen, Drei Zahlen, Zahlen
im Überblick, amtliche Zahlen, drei Zahlen); no other fix.

Rebuild: run.py (TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
BOX TITLE TOO WIDE) → checks.py PASS → render under
tools/render.lock.d (atomic mkdir + owner.txt, available 4768 MB
at acquisition, own lock released after): render.py → webpdf.py →
flate_to_jpeg q80 → font_dedup on both PDFs → text.md export.
Logs in hidden_files/w01/fix-zh-tw-de-menschenmengen/.

Gates re-run: freeze diff --strict-cjk added CJK 0 on all 8 pages;
p8 compare CLEAN, 150/150 noted, missing=[] extra=0 keydiff=[];
occlusion_audit 0 flags, NEW vs core 0 (positive control fired);
boxtitle_check 46 titles, 587 body lines, 0 DEFECT/0 OBSERVE/
0 marginal; pdftotext -layout print vs web byte-identical,
105,051 B each; both PDFs 8 pages, 1462.5x2025 pts; pdffonts
TC faces only (Noto Serif/Sans CJK TC + Newsreader/DejaVu/
CairoFont; web Lucerna*TC subsets), no SC/JP/KR face. All 8 cards
viewed: no overflow/overlap/footer intrusion; P2 note fits box.

## SHA-256 / bytes after fix

- 2027-w01-zh-tw-de.text.md — 7c5c88aece6ca1cd32cabc78acc5d81172202590f250d9e97c4dff83f6470310 — 50,000 B
- Lucerna-VOL11.pdf — bb69ef9a21036326655ee5826f0c161ea85d4728a397c995e63448b51057b973 — 1,104,243 B
- Lucerna-VOL11-web.pdf — 92865dd7780d18ac3f8c7819dd4fa11b1837de7e1fa487b54e19acaf628f8fb4 — 906,895 B
- ABSTRACT.txt — 5306483c1c545fd9bfa33a26ddc5d5d7a6d231aacab2d8933fdd4b94c5cfacb3 — 603 B (unchanged)

## 2026-12-28 fix round (independent proofread round 4, NOT FINAL)

Source: `proofread-round4-independent.md` — 1 finding, fixed.
No publication, no git operations.

**P3 送神 gloss** (`content34.py` line 35): "Jeder Januarschritt
geht auf den Silvesterabend zu" (Silvesterabend = 31 Dec evening,
already past) corrected to "Jeder Januarschritt geht auf den
Vorabend des Frühlingsfests zu", matching the Chinese 往除夕走
（除夕 5 Feb) and core "walks toward New Year's Eve"; wraps inside
the gloss box. Sole source change; core zh-tw layer untouched
(core text SHA
233cceba56ff2805a7a392db3280131826e235ab9359cf6a8be0bf6f03ef5e34
re-verified), TO-FILL 31 preserved, ABSTRACT unchanged.
Same-class scan: Silvester/Jahreswechsel/Neujahrsabend/Jahresende
across content*.py + ABSTRACT + text.md + svg — no other hit;
Neujahrseinkauf/Neujahrswaren/Neujahrseinkäufe for 年貨 are the
established usage (round 4 not flagged), kept.

Rebuild: run.py (TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
BOX TITLE TOO WIDE) → checks.py PASS → render under
tools/render.lock.d (atomic mkdir + owner.txt, available 1278 MB
at acquisition after 685 s foreground poll, own lock released
after): render.py → webpdf.py → flate_to_jpeg q80 → font_dedup on
both PDFs → text.md export.
Logs in hidden_files/w01/fix-zh-tw-de-fruehlingsfest/.

Gates re-run: freeze diff --strict-cjk added CJK 0 on all 8 pages;
p8 compare CLEAN, 150/150 noted, missing=[] extra=0 keydiff=[];
occlusion_audit 0 flags, NEW vs core 0 (positive control fired);
boxtitle_check 46 titles, 587 body lines, 0 DEFECT/0 OBSERVE/0
marginal; pdftotext -layout print vs web byte-identical,
105,065 B each; both PDFs 8 pages, 1462.5x2025 pts; pdffonts
TC faces only (Noto Serif/Sans CJK tc + Newsreader/DejaVu/
CairoFont; web Lucerna*TC subsets), no SC/JP/KR face. All 8 cards
viewed: no overflow/overlap/footer intrusion; P3 gloss fits box.

## SHA-256 / bytes after fix

- 2027-w01-zh-tw-de.text.md — 0ae504896bf4a92ac449c0638742ef46ada47fe048d3e210b75e4081df204bb3 — 50,014 B
- Lucerna-VOL11.pdf — f616524d2c74014b3e55702de21f964bc9f1026eb974d7dae388ae853e74a982 — 1,104,250 B
- Lucerna-VOL11-web.pdf — 02944b53b37e428259c6738271e521dedd4645e892b543680c92aa20deccf7f0 — 906,893 B
- ABSTRACT.txt — 5306483c1c545fd9bfa33a26ddc5d5d7a6d231aacab2d8933fdd4b94c5cfacb3 — 603 B (unchanged)

## 2026-12-28 core-sync fix (zh-tw-nl proofread round 2, problem 1)

Source: `2027-w01-zh-tw-nl/proofread-round2.md` problem 1 (core-layer
P6 sentence). No publication, no git operations, not self-certified
FINAL.

**P6 deep read** (`content56.py` line 130): 「比連假前後各多一天多」
corrected to 「比連假前多兩天、後多一天，共多三天」, verbatim the
core-zh-tw fix (HSR 2–11 Feb vs holiday 4–10 Feb = 2 days before,
1 after, 3 total). Sole source change; rest of core layer and the
German explanation layer untouched, TO-FILL 31 preserved, ABSTRACT
unchanged, zh-cn not consulted (Simplified/Traditional independent).

Rebuild in scratch copy (hidden_files/w01/fix-zh-tw-de-lianjia/,
run.py not run in the edition dir): run.py TOTAL 150, zero FLOW
OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE → checks.py PASS →
render under tools/render.lock.d (atomic mkdir + owner.txt,
available 2694 MB at acquisition after foreground 5 s polling, own
lock released after): render.py → webpdf.py → flate_to_jpeg q80 →
font_dedup on both PDFs → text.md export; outputs copied back.

Gates re-run: freeze diff --strict-cjk added CJK 0 on all 8 pages;
p8 compare CLEAN, 150/150 noted, missing=[] extra=0 keydiff=[];
occlusion_audit 0 flags, NEW vs core 0 (positive control fired);
boxtitle_check 46 titles, 587 body lines, 0 DEFECT/0 OBSERVE/0
marginal; spill_sweep 46 boxes, 0 SPILL (168 OBSERVE, same class as
core); pdftotext -layout print vs web byte-identical, 105,080 B
each; both PDFs 8 pages, 1462.5x2025 pts; pdffonts TC faces only
(Noto Serif/Sans CJK tc + Newsreader/DejaVu/CairoFont; web
Lucerna*TC subsets), no SC/JP/KR face. P6 card viewed: corrected
sentence wraps cleanly, no overflow; all 8 cards spot-checked on a
contact sheet, no overflow/overlap/footer intrusion.

## SHA-256 / bytes after fix

- 2027-w01-zh-tw-de.text.md — a2f4f712d7385f91e307676dd2054ff06ab6733a57893ef5ccf16ee2553562e3 — 50,035 B
- Lucerna-VOL11.pdf — f9a9728200267741ccef7ae22a7020924485e6254c155ee448fa28820719a416 — 1,104,263 B
- Lucerna-VOL11-web.pdf — a8267f8b9b553b76fc8887880ee5445e2690f9beebd387e1913eb552b4a6816c — 906,907 B
- ABSTRACT.txt — 5306483c1c545fd9bfa33a26ddc5d5d7a6d231aacab2d8933fdd4b94c5cfacb3 — 603 B (unchanged)
