# Proofread round 1 (builder self-check) — 2027-w01-de-ru

Not independent, not FINAL. Ready for independent proofread.

Scope: full read of the Russian explanation layer in
`2027-w01-de-ru.text.md` (furniture, bridges, glosses, vocab boxes,
«А вы?» boxes, captions, P7 toolbox/clinic/phrase glosses, type and
instruction labels, 150 answer notes against keys), registry vs core,
weekdays, mechanical gates, 8 cards viewed.

Findings: 2, both fixed and re-rendered.
1. Occlusion LINEX on P7: word-of-week gloss wrapped onto the rule
   below («одинаково» crossed y=1547 line). Shortened to «день без
   работы — но не в каждой земле.»; re-audit 0 flags.
2. Card review: the four «А вы?» boxes (serif) collapsed inter-word
   spaces at Cyrillic run seams («Напишитедва
   предложенияпо-немецки»). Ported the W53 de-ru D2 seam fix into
   svglib and set the boxes in sans (SOP 1.1 Russian explanation
   font); re-rendered, P3/P4 cards re-viewed, spaces normal.
   Captions/vocab (serif Cyrillic) checked on cards: spaces present.
3. Russian layer checked item by item: ё forms (трёх, ещё, учёба,
   серьёзный), «nicht»/«zurück» guillemets, date notes in Russian
   format (6 января), grammar notes keep German terms
   (obwohl/trotzdem/würde + инфинитив), Länder rendered «земли».
4. Keys vs core: identical 149/150; #150 label translated
   (offene Aufgabe → открытое задание), p8 keydiff=[150] only.
   Notes changed 122/150 (rest proper names/numbers verbatim).
5. TO-FILL: 18 literal markers, items 1–12 as core KIT §5, none
   filled, none invented; defer line keeps [TO-FILL 12 · fällig vor
   VOL.12] verbatim inside Russian.
6. Weekdays verified `date -d` Europe/Berlin: 2026-12-27 Sun,
   12-29 Tue, 12-31 Thu; 2027-01-01 Fri, 01-03 Sun, 01-04 Mon …
   01-10 Sun, 01-11 Mon, 01-13 Wed — all as printed.
7. Core layer frozen (freeze diff added CJK = 3× U+3000 only;
   German remnants in text are core contents/stems, e.g. Seite refs).
8. Cards p1–p8 viewed: no overflow/overlap/footer intrusion,
   bylines single-line, captions match images/credits.
