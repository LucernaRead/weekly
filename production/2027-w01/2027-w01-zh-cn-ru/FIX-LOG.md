# FIX-LOG — 2027-w01-zh-cn-ru round2 fixes (2026-12-28)
Source: proofread-round2.md (6 Russian explanation-layer items). Chinese core
byte-identical (core text 9a90fed8…9fcc/49,534 B re-verified; zh-tw not
consulted); TO-FILL 7 items / 8 markers preserved.
1. P2 word card «холодно, но не холоднее всего» -> «ещё не самое холодное
   время» (full prescribed sentence wraps out of the fixed-height card,
   spill_sweep SPILL; one-line form keeps the meaning). P7 clinic ->
   «Малые холода холодны, но это не самое холодное время.»
2. 对阵 пара -> соперники (P4 gloss, word box, match note Q63 «соперники, d»);
   schedule note -> «Соперники — по официальному расписанию CBA…»;
   Q51 note -> «Дождитесь официального расписания и счёта.»
3. P8 D head Ответы -> «Прочитайте и ответьте» (head size 24->19 to fit
   column width; HEAD TOO WIDE otherwise).
4. P1 gloss niánhuò 年货 — товары -> новогодние товары (товары к Новому
   году wraps the gloss box and overflows P1 headline flow; P2 form used).
5. P7 clinic -> «Для скидки от суммы нужно достичь порога.»
6. P6 reader box -> «Считаете скидку от суммы? Напишите два предложения
   по-китайски.» (both wrap-measure and printed strings).
Same-class sweep: no residual пара/Пары/официальных пар/отчётов (CBA sense),
холоднее всего, Скидке…нужно, Считаете скидку?, 答一答 Ответы.
Rebuild: scratch-fix-zh-cn-ru-r2 copy, run.py TOTAL 150 zero warnings;
render under render.lock.d (own lock only, MemAvailable >=500 MB).
Gates re-run: freeze baseline 8/8 + diff --strict-cjk added CJK=0;
p8 compare CLEAN 150/150 keydiff=[]; occlusion selftest OK 0 flags NEW 0;
boxtitle 62 titles/646 lines/0 DEFECT; spill 39 boxes/0 SPILL;
pdftotext print=web identical 58,009 B; pdfinfo 8pp 1462.5x2025pt both;
pdffonts SC faces + Noto Sans/Serif + Newsreader + UnifrakturMaguntia,
no TC/JP/KR; 8 cards visually inspected clean.
New SHA-256: text 31725ec9…f1e8/58,949 B; print e3c7c606…ec6f/936,025 B;
web 52ca3e8c…24f7/948,191 B; ABSTRACT 34b7856d…56de/741 B (unchanged).
Not inserted/committed/pushed; not self-certified FINAL.
