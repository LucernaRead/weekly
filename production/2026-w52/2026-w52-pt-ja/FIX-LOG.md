# FIX-LOG — 2026-w52-pt-ja (takeover, 2026-12-14)

The first builder completed the Japanese map (199 entries), run
(TOTAL 150), and the SVG gates, then was drained waiting for the render
lock. The takeover builder re-read every Japanese string and applied 14
count-checked replacements (`scratch-fanout-pt-ja/fix_takeover.py`,
abort-on-mismatch, all counts matched before writing):

1. P1 box subtitle leak: `AGORA VOCÊ　Vamos praticar` →
   `AGORA VOCÊ　練習しましょう` (explanation layer was still Portuguese).
2. `feriado prolongado — 週末とつながる長連休` → `feriado prolongado — 長い週末`;
   P8 note `長連休は金曜、土曜、日曜の3日間です。` → `長い週末は…`;
   P7 bridge `連休の予定には` → `長い週末の予定には`.
3. `ano letivo — 学校の学年` → `学校の学年度` (P2 and P5 glosses);
   note `学年は18日金曜に終わりました` → `学年度は…`.
4. `gratuito — 入場料なしで無料` → `入場無料` (gloss and note).
5. `acima da média — 平年より多い` → `平均より上`.
6. Comparison note `55 mil は15より多いので mais` →
   `55 mil は15 mil より多いので mais` (unit restored).
7. P4 prompt `クリスマスはブラジルサッカーのように休みますか` →
   `あなたのクリスマスは…` (subject restored).
8. Transfer-window note `1月4日に始まり、3月2日までです。` →
   `移籍期間は1月4日に始まり、3月2日までです。` (deadline subject).
9. `Confins には12月に臨時便が250便あります。` →
   `Confins では12月に250便の増便があります。` (voos extras = extra
   flights, not charters).

Checked and left unchanged: registry keys identical strings to core
150/150 (incl. Q150 key `Texto modelo abaixo`, note in Japanese);
five formula-only notes identical to core (`eu vou + ver: vou ver` etc.,
family norm); tense/modal notes (past 公開されました for 16/17 December
premieres, present/future 再開します for 4 January, 見込みです for the
Mega prize estimate, 足してはいけません for the two retail figures);
dates/weekdays verified with `date -d` (21 Mon, 25 Fri, 26 Sat,
27 Sun, 1 Jan Fri).

After fixes: run.py TOTAL 150 zero warnings, kinsoku 0, p8 CLEAN,
occlusion 0, boxtitle 0 DEFECT, spill 0 SPILL. Render and PDF gates in
WEEKLY-KIT.md.

## Round-2 independent findings fix (2026-12-15, takeover)

All 5 items / 7 locations from `proofread-round2-independent.md`
applied to the Japanese explanation layer only (Portuguese frozen;
count-checked replacements, abort-on-mismatch):

1. `probabilidade — ことが起こる確率` → `何かが起こる確率`
   (P6 gloss + Q97 note).
2. P7 bridge `クリスマスを言うときは` → `クリスマスについて言うときは`.
3. ABSTRACT ending `解答は8ページ。` → `解答は8ページにあります。`
4. Q13 note `連休の検索では Recife が首位です。` →
   `クリスマスと大晦日の検索では Recife が首位です。`
5. Q5/Q148 notes `通常の賭け金` → `最小の賭け金` (aposta simples).

Same-class sweep clean: feriado prolongado = 長い週末 at all 3
Japanese sites (P1 gloss, P7 bridge, Q116; 連休/長連休 absent);
ano letivo = 学校の学年度 (P2/P5 gloss, Q15 学年度); gratuito =
入場無料 (P3 gloss, Q37; Q31 無料です); aposta simples = 最小の賭け金
(Q5, Q148); no remaining ことが起こる / クリスマスを言うとき.

Clean re-render 2026-12-15 (lock claimed 06:19:34Z, 1,203 MB
available, released by owner): run.py TOTAL 150 zero warnings
(P7 a2 flow 1315/1560, P8 keys 2549/2560), p8 CLEAN, occlusion 0,
boxtitle 0 DEFECT, spill 0 SPILL / 73 OBSERVE, freeze diff added
CJK 3,938 / Latin 325, kinsoku 0. Web q80 worst diff 0.000469
(≤0.0005, shipped); q85 worst 0.000118. Print worst 0.000160.
pdftotext print = web byte-identical (55,129 B plain, 113,286 B
-layout); TO-FILL exactly 2; fonts JP only (0 SC/TC/KR);
CJK→Latin junctions 305, min advance 1.000 em; P8 min font
10.125 pt, keys tail baseline 1913.9 pt. Changed cards P6/P7/P8
viewed clean. New four SHA + bytes in WEEKLY-KIT.md.
