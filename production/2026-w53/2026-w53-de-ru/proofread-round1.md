# Proofread round 1 (builder self-check) — 2026-w53-de-ru

Date: 2026-12-21. Builder self-check only; NOT a FINAL certification.
Independent proofread still required (SOP §8.4).

## Scope checked
- All Russian explanation strings read in source and on the 8 cards:
  furniture, glosses/bridges (German term kept, Russian explanation),
  vocab lists, etvous ×4, P7 tb/clinic notes/phrase captions/tags,
  defer, word of week, instr/type labels, ABSTRACT.
- Russian grammar spot rules: case after prepositions (на с. 4,
  по-немецки, между праздником и выходными, с номером посева),
  aspect in imperatives (Дополните/Выберите/Прочитайте), decimal
  comma (14,60), page refs с./стр. No "нет ответа" bridge exists in
  this core; no translation-type exercise, keydiff=[].
- Gloss terms all occur in the German text (39/39 grep-checked).
- Weekdays re-verified with date -d Europe/Berlin (28 Dec Mon …
  8 Jan Fri), all as printed. Numbers in bridges checked against
  articles (55/44/41 %, 14,60/13,90, 393, 66,80, 259).
- TO-FILL 10 markers verbatim, same order as core; nothing pre-written.
- 8 cards viewed in full; images/credits as core.

## Defects found and fixed in this round
1. P4 gloss overflowed the main flow (FLOW OVERFLOW) — shortened.
2. P7 word-of-week/defer/tb Russian wrapped past the phrases rule
   (occlusion 7 flags) — shortened to fit; occlusion 0 after fix.
3. P2 facts box carried a Russian phrase-caption string by map
   collision ("Магазины закрываются раньше.") — reverted to the
   frozen German sentence; full rebuild, all gates re-run green.

## Retained as-is
- Serif-Cyrillic tight word spacing in etvous/tb (Noto Serif CJK SC
  routing, same as shipped W52 de-ru); no ink overlap, occlusion 0.
- P8 answers at 9.75 pt floor, last baseline y=2553.86 (core value).
- German P7 lesson paras/examples and P8 notes frozen per de-family
  convention (same scope as W53 de-en / W52 de-ru).

## Gates (evidence in gates/ + WEEKLY-KIT.md)
run.py TOTAL 150 zero warnings; verify rc=0; freeze baseline 8/8,
diff added CJK 6 all U+3000; p8 compare CLEAN, note-set = core,
keydiff=[]; occlusion 0; boxtitle 0 DEFECT; spill 0 SPILL;
style rc=0; edge 0 TOUCH/0 NEAR; pdftotext print=web identical.
