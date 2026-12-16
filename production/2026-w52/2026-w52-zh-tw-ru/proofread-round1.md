# Self-proofread round 1 — W52 zh-tw-ru (builder, not FINAL)

Full read of every Russian explanation string (264 map pairs, 351
replacements, plus the match note and P7 page refs the pt sibling left
in English), dates verified with `date -d` Asia/Taipei (20 Sun, 22 Tue,
24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu, 1 Jan Fri, 3 Jan Sun).

## Findings fixed during build

1. Flow overflow P3 (2573 > 2560), P4-main, P6-main: P3/P4/P6 glosses
   shortened in wording only, qualifiers kept; P3 ends 2324 (as core),
   P4-main 855, P6-main 819. HEAD TOO WIDE x4 fixed: P6
   `Тест по чтению`, P7 A2 `О выходных`, B1 `Билеты и тест`
   (covers 訂票+考試）, P8 D `Чтение и ответы`.
2. boxtitle DEFECT: P3 box title shortened to `О солнцестоянии`.
   spill 2 SPILL: P2 question shortened to two lines.
3. Semantic sweep (family defect classes):
   - 連假 = три выходных подряд / выходные, never праздники for the
     weekend; 公眾假期 = официальный выходной.
   - ABSTRACT: Hong Kong = Рождество 25 декабря + первое воскресенье
     после Рождества 27 декабря as official holidays, not Boxing Day.
   - Deadlines inclusive with both times: не позднее 17:00 23 декабря
     (T-Cat) и 17:00 22 декабря (7-ELEVEN); NT$ glossed as
     тайваньских долларов at first mention.
   - Cold: минимумы могут опуститься почти до 14 градусов (modal kept);
     winter outlook от нормы до теплее средней (P2 rail and P6 note).
   - 故宮博物院 = Музей императорского дворца in full everywhere.
   - Santa/WinterFest to 1:30 in the night of 24 to 25 December.
   - 八強 = восемь команд; HBL girls 27 Dec = закрытие HBL у девушек,
     not a final.
   - Exams span solstice + Christmas Eve in gloss.
   - Answer 66 scope in full: первый японский сольный исполнитель с
     сольным концертом в Taipei Dome.
   - 訂票戰 = сражается в двух волнах; 加開班次 = дополнительные
     поезда; 28 = дополнительные поезда для разъезда после новогоднего
     обратного отсчёта; 台鐵 = обычные железные дороги Тайваня (TRA)
     vs скоростные поезда.
   - 自由座 = места без номера, без закреплённого сиденья.
   - Notes not weakened: бронирование открыто с 26 ноября, с 00:00;
     907 поездов за пять дней.
   - 聖誕大餐 = рождественский пир; Dune title «Дюна: часть третья»
     + Taiwan/Hong Kong contrast kept; 福袋 = «мешочки удачи» included;
     marathon лимит 9 000 at 6:30 vs полумарафон 19 000 at 7:00.
   - Russian number formats: NBSP thousands, 4,8 млн, times
     6:30/9:28/4:50/17:00/1:30, page refs с. 1–с. 6.
   - Photo credits in Russian; box titles complete (46, boxtitle 0).
4. Cyrillic routing `_D5_READER="ru"`: all 469 Cyrillic SVG text runs
   are Noto Sans, none in Noto Serif CJK TC; Noto Sans inter-word
   space 4.69 px at 18 px gloss size, 5.20 px at 20 px.

## Gates (final build)

- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE.
- checks.py PASS (8 quotes 2x, SIMP_ONLY_HITS [], chart geometry).
- freeze baseline 8/8; freeze diff --strict-cjk: added CJK only 俄語
  furniture (18 chars), per-page CJK totals identical to core.
- p8 compare CLEAN 150/150, missing [], extra 0, keydiff [].
- occlusion 0; boxtitle 46 titles 0/0/0; spill 0 SPILL (162 OBSERVE).
- TO-FILL 19 in text.md, same total as core.

Not self-certified FINAL; independent proofread to be assigned.

## Takeover verification (2026-12-15, builder takeover, not FINAL)

Predecessor state verified before trusting: sources translated,
run TOTAL 150, SVG/cards/print-raw present; web still core copy,
KIT still core copy, no SYNC-LOG. AST string-multiset diff vs
core per file + full read of all Russian strings. Six fixes
applied count-verified (see WEEKLY-KIT takeover fixes): TRA
железные дороги, P6 winter modal/mean, marathon participants
9 000/19 000, HBL defending champions + comeback, WTT first
names, ABSTRACT holiday disambiguation. Rebuilt run.py TOTAL
150 zero overflow; gates rerun: checks PASS, occlusion 0,
boxtitle 46 0/0/0, spill 0 SPILL 164 OBSERVE, p8 CLEAN
150/150 keydiff [], freeze added CJK only 俄語 18 chars,
pdftotext print=web 114,255 B, q80 diff print 0.00014 /
web 0.000204. 8 cards viewed in full, badge/footer clean,
P7 disclosure complete VOL.10 unbroken. Not FINAL; independent
proofread to be assigned.
