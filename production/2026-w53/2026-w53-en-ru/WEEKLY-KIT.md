# WEEKLY KIT — The Lucerna English Weekly, VOL.10 (2026-W53, 28 Dec 2026–3 Jan 2027)

Fan-out edition (target=en, reader=ru). 8 pages, 150 exercises, levels A2–B2.
Built 2026-12-21 by the W53 fanout-en-ru builder. No insert, no commit, no push,
index.json untouched. English body text, numbers, facts and answer keys are
frozen from the core — only the explanation layer was written in Russian
(glosses, notes, furniture, answer notes, section instructions, captions),
natively (cases/aspect/prepositions, Russian date/time forms, decimal style
1 157, 13:00, 21:00, 5:46). TO-FILL markers kept verbatim (8 boxes, T1–T8).

## Spec

- Masthead VOL.10, week 28 Dec 2026–3 Jan 2027. Top strip "WEEKLY IN ENGLISH
Один выпуск в неделю　Настоящая жизнь по-английски"; week line "28 ДЕК. 2026 —
3 ЯНВ. 2027"; kicker "АНГЛИЙСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.10　НОВЫЙ ГОД　ЧЕТЫРЕ
ПОЛУНОЧИ" (spacing 2); pairing badge visible "АНГЛИЙСКИЙ　ТЕКСТ　ПОЯСНЕНИЯ НА
РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ"; "THE BIG STORY　Главная тема";
footer "The Lucerna　АНГЛИЙСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.10　Английский текст
Пояснения на русском", "Страница {n} из 8"; gloss prefix "Прим. — " (bridge
notes "Прим.:"). NOTE: `tools/tables.py furniture ru --target en --week
2026-w53` errors "no established furniture column for native 'ru'" (columns:
de/es/fr/it/nl/pt only), so furniture follows the shipped W52 en-ru
edition (VOL.9→VOL.10), with two strings adapted rather than byte-verbatim:
top strip "Настоящая жизнь по-английски" (W52: "Настоящая жизнь — на
английском") and "THE BIG STORY　Главная тема" (W52 en-ru kept "Headline";
"Главная тема" is the standard Russian-reader form in the other W52 *-ru
editions), as recorded here for the coordinator.
- Exercises 150; by page 10/17/18/18/18/18/12/39; by level A2 60/B1 68/B2 22;
by type (Russian labels, W52 en-ru precedent): Дополните предложение 33, Выбор
ответа 45, Перепишите 16, Сопоставьте слова 20, Чтение таблицы 6, Вставьте
слово в «золотое предложение» 8, Исправьте ошибку 4, Пропуски в тексте 8,
Перефразирование 4, Диалог 5, Письменная работа 1. MCQ key spread (n=45):
A12 B14 C10 D9 (core). P8 model 94 words. P8 answers min font 11.25pt;
last answer baseline y=1919.09pt of 2025pt (PyMuPDF, footer excluded).
- Excerpt seed (en family, fixed, exercises=150): "On Thursday, December 31,
four cities count down to midnight. Auckland goes first: lights on the Sky
Tower from 9 p.m., then fireworks at midnight, in summer." Recorded here
only; this builder does not publish.
- Paraphrase Q137–140: keys stay English (core content8.py; Q139 key "In
Britain, days grow longer after Dec 21." verbatim), note in Russian
"единственно верного ответа нет". No translation-type exercise exists in this
core, so no key was changed into Russian; p8 keydiff=[] (see below). Q150 key
kept English, note "по содержанию".

## Contents

Same as the core (frozen). P1 One Night, Four Midnights; P2 A Clean Page for
January (Dry January + Veganuary 31 days, London parade Jan 1 1 p.m.,
Vancouver Polar Bear Swim 107th, Scotland/NZ Jan 2 holiday moved to Mon
Jan 4); P3 Hogmanay (Torchlight Procession Tue Dec 29, entertainment 6:30 p.m.
at the Meadows, procession 7:30 p.m.; Night Afore Party Wed Dec 30; Street
Party Thu Dec 31; First Footin' Fri Jan 1); P4 Three Rounds in Six Days
(Premier League Dec 29–Jan 3, 60-hour rest, transfer window Jan 1; darts final
Sun Jan 3 8 p.m., £5m/£1m; Melbourne Test Dec 28–30; Big Bash; Sydney–Hobart
628 nm); P5 Young Players, a Last Dance, a Comeback (Canada World Juniors,
quarter-finals Sat Jan 2; Rhythm and Vines last Gisborne edition; United Cup
18 countries, Raducanu v Parry Jan 2); P6 Honours (2026 list 1,157, nearly
nine in ten BEM/MBE/OBE); P7 countdown/resolution/service, will, past simple
vs present perfect, passive, second conditional, 8 golden sentences, drills,
error clinic, Readers' Corner (editor's example + Russian disclosure), VOL.11
preview; P8 cloze, MCQ, reading, sentences, paraphrase, matching, dialogue,
writing, answers 1–150, 73 with short notes.

## TO-FILL (8 boxes, T1–T8, all open at press time, carried over verbatim)

- T1 Seven Boxing Day Premier League scores — Sat Dec 26 evening. Boxed P1
(as T1/T2) and P4.
- T2 Christmas Number One winner/song — announced Fri Dec 25, 1–3 p.m. Boxed
P1 (as T1/T2) and P3.
- T3 Melbourne Test score/state — Dec 26–30. Boxed P4 (as T3/T4).
- T4 Sydney–Hobart leading yacht/finish — from Dec 27. Boxed P4 (as T3/T4).
- T5 Canada v Switzerland World Juniors score — Sat Dec 26 evening local.
Boxed P5.
- T6 Darts third-round results — from Sun Dec 27. Boxed P4 (as T6/T7).
- T7 Darts final winner/score — Sun Jan 3, 8 p.m. Boxed P1 and P4 (as
T6/T7); VOL.11 will report it.
- T8 New Year Honours 2027 names and total — published late December. Boxed P6.
No exercise answer depends on a TO-FILL result. Marker sequence in the text
export identical to the core, in order: T1/T2, T7, T2, T1, T6/T7, T3/T4, T5, T8.

## Target identity / gates

- Core FINAL (independent round 6, zero problems). Core four SHA recomputed
before building, all match core KIT: text
b3017ca033cb22ccaeb0e59f5b992ed4a7b33e01677950deab3a9e3f8852bb7a (52,945 B);
print eeff342733a754232d8f0cfebf7b26e3a52a5b651ffc0d3813238982a5a1d4f5
(805,937 B); web b35354524bed46964e15b531fb5b1aca67c1bf5b4774795b21cba756af4d4432
(355,971 B); ABSTRACT 9b8e281abf634a431165a3a0992ea775e7d008ba4f4da4d39189f23fec7f3b45
(467 B).
- run.py TOTAL 150, MODEL 94 words, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX
TITLE TOO WIDE. Flow ends: P1-headline 1786/1828; P1-clocks 2195/2300; P1-quiz
2487/2560; P2-feature 1362/1500; P2 col3 1488; P2-ex 2502/2560; P3-main
2424/2560; P3-col3 2102/2560; P4-main 2455/2560; P4-col3 1993/2560; P5-main
2456/2560; P5-col3 2066/2560; P6-main 2555/2560; P6-col3 1950/2560; P7-main
2474/2560; P7-col3 2323/2560; P8-battery 1541/1555; P8-keys 2512/2560.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity intact.
freeze.py diff: added CJK 14, all U+3000 (furniture separator); added Latin
strings 143 (English terms inside Russian notes/furniture, adjudicated);
removed strings all English originals of the explanation layer (scratch
freeze-removed.txt). No article text, stem, headline or key removed.
- p8.py extract noted set 73/150 = core 73; compare CLEAN, missing=[],
extra_count=0, uncertain=[], keydiff=[] (printed keys identical, incl. Q139).
Note-length print-status flips pages 1–7: none (Russian notes kept on the
same side of the 12-char threshold as core notes).
- occlusion_audit 0 flags (selftest OK); boxtitle 29 titles, 285 body lines,
0 DEFECT/0 OBSERVE/0 marginal (one P1 DEFECT in first build fixed by
shortening the practice-data lines); spill 45 boxes, 209 candidates, 0 SPILL;
style_check rc=0 (P8 min 11.25pt, paper #fbfaf6, badges 121 A2 42/B1 57/B2 22,
mismatches none, CJK visible 0); pdf_edge_scan rc=0, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical, 56,388 B each, also identical to raw.
pdfinfo both 8 pages, 1462.5x2025 pts. pdffonts: all fonts embedded/subset/
unicode (print 56, web 65 lines "yes yes yes"; families Newsreader,
UnifrakturMaguntia, Noto Sans, Noto Serif, Noto Sans/Serif CJK SC subsets for
U+3000/TO-FILL brackets).
- Render diff raw vs final (PyMuPDF 100 dpi mean abs): print worst 0.000102,
web worst 0.000293 (both ≤0.0005 at q80).
- Golden sentences: all 8 occur exactly twice in the text export. Weekdays
verified date -d Europe/London: Dec 21 Mon, 25 Fri, 26 Sat, 28 Mon, 29 Tue,
30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue.
- All 8 cards visually inspected; Cyrillic word spacing crop-checked (P1
caption, P1 word of the week); P5 re-viewed after the bridge fix.

## Cyrillic spacing (this edition's svglib.py)

Ported from W52 en-ru: (1) serif-layer Russian routes to Noto Serif measured
with the Medium face; (2) D2 extension — a run followed by another run also
advances unkerned, leading-space branch keeps unkerned advance;
_D5_READER="ru" (sans Latin+Cyrillic → Noto Sans Medium/Bold).

## Translation scope

Translated: masthead strip/week line/kicker/badge, footer, gloss prefix,
glosses, bridges, exercise instructions and type names, answer notes,
captions, word-of-the-week gloss, phrase-panel sublines, P2 lexicon
definitions, searches practice-data lines, А ВЫ? prompt, YOUR TURN box, CHECK
YOURSELF, Readers' Corner promise + disclosure, golden-sentence attributions,
"Варианты:", "Уровни:", answers header, "— Страница {n} —".
Kept English (en-family sibling precedent): furniture headings, section
heads, band subtitles, bylines, contents, P7 teaching paragraphs, example
letter, model text, writing prompt, TO-FILL boxes, chart labels, match
right-hand definitions, credit lines, arrow/match answer notes.
Images same licence-checked assets as core (skytower, englishbay, edinburgh,
allypally, sydney, johnson, lucerna-moth; wembley.jpg present but unused, as
in core). Captions in Russian, checked against what is visible.

## Build / repro commands

Python /home/hatch/workspace/weekly-git/tools/venv/bin/python. Never edit the
Python build sources with muse.write/edit — exec Python replacements with
count assertions. Translation map: scratch map.json (230 entries, 400
replacements) + make_map.py + apply_map.py (two-phase, aborts without writing
on count mismatch) + shorten_notes.py. Text export: scratch
export_text_fanout.py.

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-en-ru
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text_fanout.py
sh <scratch>/render_driver.sh   # lock+memory gated; render.py + webpdf + q80
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
  /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80.pdf> The-Lucerna-VOL10-en-ru.pdf
# gates from /home/hatch/workspace/weekly-git/tools/ (freeze baseline+diff,
# p8 extract+compare, occlusion_audit, boxtitle_check, spill_sweep,
# style_check, pdf_edge_scan; pdftotext print/web cmp)
```

## Render-lock / memory record

Two renders, both under the shared lock claimed by atomic mkdir with
owner.txt verified before rendering and before release, own lock released
after render+webpdf+q80; no other agent's lock touched, no stale lock
removed. First: 0 waits, available 1,758 MB. Final (after proofread fixes):
0 waits, available 1,102 MB.

## Proofread record

Builder self-proofread round 1: proofread-round1.md (full text P1–P8, all 150
answers checked against articles/chart/registry, Russian layer read in full,
all 8 cards visually inspected). Issues found and fixed: (1) P8 keys overflow
2664/2560 — printed notes shortened, keys end 2512; (2) boxtitle DEFECT on P1
practice-data line — shortened; (3) P5 present-continuous bridge left in
English — translated; (4) Q112 note left in English — translated. Whole issue
rebuilt and re-rendered after fixes; all gates re-run green; zero issues in
the final round. This is NOT a FINAL certification — independent
proofreading is assigned separately by the coordinator.

## Final files (SHA-256 / bytes)

- 2026-w53-en-ru.text.md — d233e841887413b1e75897573d4f7f11af96b5a0c843ac03a5ebbb9a76a3851a — 74,495 B
- The-Lucerna-VOL10-en-ru.pdf — e797753f8e69e20a0d04fc9993373d7949c2cf120c8d65d6a8ae0e5dc8474e84 — 988,567 B (raw 4,992,200 B → q80 1,063,223 B → font_dedup 988,567 B, <1 MB)
- The-Lucerna-VOL10-en-ru.web.pdf — f47fb58ad6b31997119c747abe26be313053224fd93cc074f81a666422242d0d — 610,443 B (raw 1,512,825 B → q80)
- ABSTRACT.txt — 192558eb920ddb53bb7bdc9bf5486fed150c21908bed8b77a71fee096dca1453 — 879 B (Russian, single line, no ASCII double quotes)

## Files

Edition dir: /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-en-ru/
(content*.py, bslib4.py, svglib.py, run.py, render.py, dump_reg.py, svg/,
cards/, assets/, The-Lucerna-VOL10-en-ru.pdf, The-Lucerna-VOL10-en-ru.web.pdf,
2026-w53-en-ru.text.md, ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md,
proofread-round1.md). Scratch:
hidden_files/w53/scratch-fanout-en-ru/ (map.json, make_map.py, apply_map.py,
shorten_notes.py, export_text_fanout.py, registry.json, render_driver.sh,
run.log, render.log, freeze logs/json, p8 logs, occlusion/boxtitle/spill/
style/edge logs, pdffonts logs, print-raw.pdf, web-raw.pdf, print.txt,
web.txt, qc/).
