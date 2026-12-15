# Proofread round 1 (builder self-check) — W52 nl-ru, De Lucerna VOL.9

NOT FINAL. Independent proofread required before any insert.

## Scope checked
- Core-nl four SHA recomputed and matched dispatch exactly (see WEEKLY-KIT).
- Full Russian explanation layer read in `2026-w52-nl-ru.text.md`
  (all Cyrillic lines) against the Dutch core: glosses, bridges,
  furniture, band subs, instructions, answer notes, golden-sentence
  translations, ABSTRACT.
- Registry vs core: page/level 150/150; keydiff [137, 138, 150]
  (sanctioned translation/writing keys, same as nl-en); stems 139/140
  in Russian with Dutch keys frozen.
- TO-FILL: 9 printed markers verbatim (T1×1, T2×2, T3×2, T4, T5, T6, T7).
- Dates/weekdays re-verified with `date -d` (Europe/Amsterdam):
  7/14/21 Dec Mon, 15 Tue, 18 Fri, 19 Sat, 20/27 Sun, 24/31 Thu,
  25 Fri, 26 Sat, 28 Mon; 3 Jan Sun, 4 Jan Mon, 8 Jan Fri, 28 Feb Sun.
- Russian number format: dates «24 декабря», page refs «с. 8»,
  scores «6:5», «7 ч 41 мин», «33 евро», ordinals «98-го места на 10-е»,
  «№ 1 в 23-й раз». No decimal-comma amounts occur in this issue.
- Band subs measured individually (right edge x=1832, see WEEKLY-KIT):
  all clear of the left band title; tightest gap P6, 134.6 px.
- Cyrillic serif word spacing measured: space run 5.23 px at 21.5 px
  (Noto Serif Cyrillic via the serif class), positive gap, no overlap.
- Shortening rounds kept qualifiers (e.g. «маленьких/малых
  сковородках за столом», «кекс с фруктами», «солнцестояние зимой»,
  «только фейерверки категории F1», «вечерний билет», NK/ЧМ retained);
  no qualifier was deleted to fit a line.

## Findings fixed during build
- F1 FLOW OVERFLOW P1/P2/P3/P8-keys: Russian gloss/bridge/notes
  shortened with qualifiers retained (see SYNC-LOG).
- F2 Occlusion 9 flags: P1 word-of-week gloss shortened to two lines;
  P7 letter/word/clinic Russian shortened (col3 ends 1918.0 < 1937);
  instruction «Сопоставьте слова и определения» → «Сопоставьте слова»
  (was EDGE off-page); boxtitle «Цифры недели» → «В цифрах».
- F3 Parenthetical glosses: space before «(» restored (P1 figures,
  P5 box incl. «Top 2000 (подпевать …)», P6 F1/F2 box); «) —» spacing.
- F4 Export header/gloss prefix leftovers (English reader line,
  «Note —») corrected in the export stub; text.md re-exported.

## Gates at self-check
run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE; freeze baseline
8/8 byte-identical, freeze diff added CJK 9 (all U+3000), added Latin
182 run-split fragments; p8 compare CLEAN, keydiff [137, 138];
occlusion 0 flags (NEW vs core 0); boxtitle 0 DEFECT / 0 OBSERVE;
spill 0 SPILL / 72 OBSERVE. Render/PDF measurements in WEEKLY-KIT.

## Retained, with reason
- Dutch core layer byte-identical, including TO-FILL markers and
  «Pagina N» golden-sentence page tags (core furniture).
- «Прим. |» bridge prefix on P1 (core «讲解｜» shape), «Прим. —»
  gloss prefix elsewhere (de-ru precedent).
