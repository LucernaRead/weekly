FINAL — independent proofread round 2, 2026-w53-de-ru (zero findings)

Date: 2026-12-21. Independent proofreader (fresh, skeptical pass).
Read in full: SOP.md (weekly-direct), brief-proofreader.md, edition
WEEKLY-KIT.md / ABSTRACT.txt / proofread-round1.md / SYNC-LOG.md,
core-de WEEKLY-KIT.md. No file changed except this report; scratch in
hidden_files/w53/scratch-proof-de-ru/ (gate logs, freeze/p8/occ JSON,
pdftotext extracts, Cyrillic inventories, qc/). No git, no insert,
index.json untouched.

## SHA recomputation (all match task + KITs)

Edition: text 49,042 B
8b3c44c2b39c4a7caf2e50625c9c4458f4122b0a5772d82a5f439408c9191a24;
print 1,017,345 B
4b9307143b8b95db0853203391eb1b709968aba778bbe3c9695d4a2c452661e7;
web 563,879 B
95a0a2cddaf5245d25de98328925a2857773a65aa6979a0f39ff2ec385114878;
ABSTRACT 704 B
64f748dab2c3e3d55c441b294f64077fe1d84951052b0cffe9dfcedf2686907c.
Core: text 45,249 B 4a2d001a…e76cea; print 642,022 B
1fd0321b…34fcb; web 328,233 B bcec3072…c44; ABSTRACT 314 B
f70b5c26…57e2 (full values = core KIT §8, recomputed identical).

## Russian explanation layer, page by page

All Cyrillic strings inventoried from the 8 SVGs (227 distinct /
375 occurrences) and read in context on the cards and in text.md;
core SVGs contain zero Cyrillic. Case/aspect/prepositions checked
throughout, e.g. на с. 4 / на с. 8 / стр. 1–8, между Рождеством и
Новым годом, между праздником и выходными, с номером посева,
дополните сравнительной степенью / правильной формой, словами из
рамки, по числам из статьи, финал по дартсу, в новогоднем забеге,
обещаете себе на 2027 год, меньше телефона / больше спорта /
больше немецкого, на четырёх трамплинах, с Новым годом, результата
пока нет, настоящих писем пока нет — они выйдут в VOL.11.
Imperative aspect consistent (Дополните / Выберите / Прочитайте /
Посчитайте / Решите / Упорядочите / Сопоставьте / Перефразируйте /
Напишите / Следите / Изучите / Расставьте). Type/instr labels
consistent with the KIT list (Заполнение пропусков 55, Выбор ответа
52, Построение предложений 13, Верно или неверно 8, Подберите слова
12, Диалог 5, Перепишите 4, Письмо 1). etvous ×4, bridges/glosses,
vocab lists, P7 intro/tb/clinic/phrase captions+tags (с. N · level),
defer, word-of-week, Варианты: ×2 — all native Russian, no residual
German explanation outside the frozen scope (P7 lesson paras/
examples, P8 notes, captions, heads, chart/table labels, reader
letter, teaser, writing prompt — de-family convention, as KIT
states). Russian formats: decimal comma in Russian text (14,60 /
13,90), page refs с./стр., ABSTRACT dates in Russian genitive form
(28 декабря 2026 — 3 января 2027), «…» quotes in Russian strings.
ABSTRACT: one line, no ASCII double quote, names VOL.10, the four
hills, Berlin New Year, Sternsinger Münster, Dinner for One,
«Das NEINhorn», 2027 rules, A2–B2, 150 exercises; no fact beyond
the issue.

## Furniture vs W52 de-ru

tables.py furniture ru re-run: errors "no established furniture
column for native 'ru'" (rc=2), as KIT states. Furniture strings
compared character-for-character with shipped W52 de-ru SVGs:
РАЗ В НЕДЕЛЮ, НЕМЕЦКИЙ ЕЖЕНЕДЕЛЬНИК VOL.9→VOL.10, ТЕКСТ НА
НЕМЕЦКОМ, ПОЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ
ЧИТАТЕЛЕЙ, Прим. — prefix, Упражнения и ответы, Итоговый тест,
Ответы внизу этой страницы, Варианты:, Образец текста (100 слов),
Все ответы с пояснениями (стр. 1–8), Страница N из 8 (8/8) — all
identical apart from the volume number; subtitle topic
ЖЕНЩИНЫ НА ТРАМПЛИНЕ is this week's. Footer/top-strip/tagline as
KIT records.

## German freeze, TO-FILL, answers

freeze.py diff core→edition rc=0: added CJK = 6 chars, all U+3000
(P1 3, P8 3), no CJK glyphs; 131 added Latin strings are run-split
fragments of frozen German headwords/keys at Cyrillic boundaries;
every removed string adjudicated as German explanation/furniture
or P8 key-line reflow — no article, exercise, option or key text
removed (P2 facts box reads the frozen German "Geschäfte machen
früher zu."). Registry vs core: n/page/level/key/note identical
150/150, keydiff=[]; no translation-type exercise, no "no unique
answer" bridge. p8.py compare self-run: CLEAN, noted 150/150 both,
missing=[], extra_count=0, uncertain=[], keydiff=[].
All 150 answers re-derived against prompts/articles/charts:
numbering continuous, pages 10/18/18/18/18/18/12/38, levels
A2 69 / B1 68 / B2 13, badges match (style_check 141 badges, no
mismatch). Arithmetic: 26 Dec–3 Jan = 9 days; 66,80−63 = 3,80;
14,60−13,90 = 70 Cent; table gap 31−29 = 2; survey bars 55/44/41 %
proportional (385/308/287), wage bars 13,90/14,60 proportional
(556/584). MUSTER counted 100 words. TO-FILL: 10 markers, same
multiset and same printed order as core (3,2,7,5,1,4,4,6,9,8),
wording verbatim (only line-wrap differs at TO-FILL 8), nothing
pre-written; pdftotext also 10.
Gloss/vocab terms: 39 unique annotated terms (P1 bridge 5, Прим.
glosses 26, vocab lists 12, minus 4 repeats) — each occurs in the
German body (inflected forms for gesetzt/billigen/sich vornehmen/
sich weiterbilden).
Dates/weekdays re-verified with date -d, Europe/Berlin: 18 Dec Fri,
20 Dec Sun, 27 Dec Sun, 28 Dec Mon, 29 Dec Tue, 31 Dec Thu,
1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 5 Jan Tue, 6 Jan Wed, 8 Jan Fri —
all as printed. Cross-references (Подробнее на с. 3/2, Ответы на
с. 8, phrase page tags, contents S.2–S.8) all correct.
External text carries no internal semantics beyond the mandated
TO-FILL placeholders and reader-facing VOL.11 promises (no SOP/
proofread/week-code/cover language).

## Mechanical gates (self-run, logs in scratch)

- occlusion_audit.py: selftest OK, 0 flags.
- boxtitle_check.py: 28 titles, 379 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- spill_sweep.py: 32 boxes, 97 candidates, 0 SPILL / 97 OBSERVE
  (neighbouring headings/credits, non-spill by same-flow test).
- style_check.py rc=0: 8 pages, P8 min font 9.75 pt, paper/palette
  present, CJK visible chars 0, badge mismatches none.
- pdf_edge_scan.py rc=0: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical, 50,087 B each; both PDFs
  8 pages, 1462.5×2025 pts; pdffonts web: all embedded/subset/
  ToUnicode (Newsreader, UnifrakturMaguntia, Noto Sans
  Latin+Cyrillic, Noto Serif/Sans CJK SC subsets for serif Cyrillic
  and symbols).
- 8 cards viewed in full: no overflow, overlap or footer intrusion;
  images match captions/credits (P1 Berlin fireworks CC0, P3
  Sternsinger public domain, P4 1907 ski jump public domain, P7
  reading room public domain, P8 darts CC0). Tight serif-Cyrillic
  word spacing in etvous/tb/vocab boxes is the inherited W52 de-ru
  rendering; words remain separable, no ink overlap (occlusion 0) —
  retained, not a defect.

Verdict: FINAL. Zero findings in this full independent round.
