FINAL — independent proofread round 3, 2026-w53-de-ru (zero findings)

Date: 2026-12-21. Fresh independent reproof after the seam-audit fix
(P7 «Результатапока» collapse), skeptical full round on the rendered
product; the fixer's self-report was not taken as evidence. Read in
full: SOP.md (weekly-direct), brief-proofreader.md, edition
WEEKLY-KIT.md / FIX-LOG.md / proofread-round1.md / proofread-round2.md,
core-de as frozen reference, W52 de-ru furniture. No file changed
except this report; scratch in
hidden_files/w53/scratch-reproof-de-ru/ (gate logs, seam scan, qc/
crops). No git, no insert, index.json untouched.

## Four SHA recomputed (all match dispatch + KIT/FIX-LOG)

- text `2026-w53-de-ru.text.md` — 49,042 B —
  `8b3c44c2b39c4a7caf2e50625c9c4458f4122b0a5772d82a5f439408c9191a24`
- print `Die-Lucerna-VOL10-de-ru.pdf` — 1,017,274 B —
  `ccde857a64dfd454e91b4d4965d60021de637b16cd309e834699db1a38c61b82`
- web `Die-Lucerna-VOL10-de-ru.web.pdf` — 563,837 B —
  `8d2bd248e19d538de023957eb7a5db8986abfefbd5b482b954c2a05faafb2694`
- ABSTRACT `ABSTRACT.txt` — 704 B —
  `64f748dab2c3e3d55c441b294f64077fe1d84951052b0cffe9dfcedf2686907c`

Core four SHA also recomputed unchanged (text 45,249 B 4a2d001a…e76cea;
print 642,022 B 1fd0321b…34fcb; web 328,233 B bcec3072…c44;
ABSTRACT 314 B f70b5c26…57e2).

## Russian explanation layer, page by page

Read in context on all 8 cards and in text.md (273 Cyrillic-bearing
print lines). Case/aspect/prepositions correct throughout, e.g.
между Рождеством и Новым годом / между праздником и выходными,
рабочий день между праздником и выходными, который берут выходным,
служба в церкви, добрые пожелания от Бога, ею пишут на двери,
ребёнок с короной, животное с одним рогом, с номером посева,
дополнительное время при ничьей, таблица на Рождество, забег
31 декабря, составить план / решить для себя, учиться новому для
профессии, много людей отвечают на вопросы, официально одобрить,
проект, ещё не закон, очень мелкие частицы в воздухе, обсуждение с
аргументами, дополните сравнительной степенью / правильной формой /
словами из рамки, посчитайте по числам из статьи, прочитайте статью
на с. 4/5/6, изучите диаграмму выше, следите за местом «nicht»,
расставьте слова по порядку, финал по дартсу, в новогоднем забеге,
что вы обещаете себе на 2027 год — меньше телефона, больше спорта,
больше немецкого, впервые на четырёх трамплинах, с Новым годом,
результата пока нет, настоящих писем пока нет — они выйдут в VOL.11,
глагол стоит на втором месте / в конце, на отрицательный вопрос
отвечают «Doch!». Imperative aspect consistent (Дополните / Выберите /
Прочитайте / Посчитайте / Решите / Упорядочите / Сопоставьте /
Перефразируйте / Напишите / Следите / Изучите / Расставьте).
Type/instr labels consistent (Заполнение пропусков 55, Выбор ответа
52, Построение предложений 13, Верно или неверно 8, Подберите слова
12, Диалог 5, Перепишите 4, Письмо 1). Bridges/glosses, vocab lists,
etvous ×4, P7 intro/toolbox/clinic/phrase captions+tags (с. N · level),
defer, word-of-week, Варианты: ×2 — all native Russian; no residual
German explanation outside the frozen de-family scope (articles,
prompts/options, captions, heads, chart/table labels, P7 lesson
paras/examples, clinic wrong/right sentences, reader letter, teaser,
writing prompt, P8 notes). Annotated German terms occur in the body
(29/29 headwords spot-verified in text; inflected forms where the
gloss cites the lemma). Russian formats: decimal comma in Russian
text (14,60 / 13,90), page refs с. N / стр. 1–8, «…» quotes in Russian
strings, dates in ABSTRACT in Russian genitive form
(28 декабря 2026 — 3 января 2027).
Furniture vs shipped W52 de-ru: РАЗ В НЕДЕЛЮ, НЕМЕЦКИЙ ЕЖЕНЕДЕЛЬНИК
VOL.10 (VOL.9 count 0), ТЕКСТ НА НЕМЕЦКОМ, ПОЯСНЕНИЯ НА РУССКОМ —
ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ, Прим. — ×5, Цифры недели,
Ответы на с. 8 ×6, Упражнения и ответы, Итоговый тест, Ответы внизу
этой страницы, Варианты:, Образец текста (100 слов), Все ответы с
пояснениями (стр. 1–8), Страница N из 8 8/8 — identical apart from
the volume number and this week's subtitle ЖЕНЩИНЫ НА ТРАМПЛИНЕ.

## Cyrillic seam scan (own char-geometry pass on the print PDF)

1,735 lines, 273 Cyrillic lines, 559 Cyrillic-involved word
boundaries measured (ink gap across each space). Smallest gap
3.12 pt (letter-spaced P1 tagline), median 3.92 pt — no collapsed
space anywhere in the edition. P7 «Результата пока» ink gap 3.77 pt,
in line with its neighbours («женские прыжки» same box; «Настоящих
писем пока нет» 3.72–3.77 pt); enlarged crop qc/qc-p7-toolbox.png
shows the two words cleanly separated, and pdftotext now extracts
«Результата пока» with its space. No double spaces, no script-adjacent
Cyrillic↔Latin/digit gluing, no swallowed punctuation: the only
space-before-punctuation hits are the German conventions «55 %»,
ellipsis «...» and the spaced guillemets « der Brückentag » on P1.
One bbox-overlap flag, P7 «(с. 2)» parenthesis vs «с» (−1.23 pt), is a
measurement artifact — the enlarged crop qc/qc-p7-leser-noch.png shows
normal bracket spacing with no ink contact. P8 answer notes (all
German, frozen) checked in full on qc/qc-p8-answers.png: no gluing,
no extra spaces, header «Все ответы с пояснениями (стр. 1–8)» clean.

## German freeze, answers, TO-FILL

freeze.py baseline self-run: 8/8 core SVGs byte-identical, core
integrity unchanged. freeze.py diff core→edition rc=0: added CJK =
6 chars, all U+3000 furniture separators (P1 3, P8 3), no CJK glyphs;
131 added Latin strings are run-split fragments of frozen German
headwords/keys at Cyrillic boundaries or Russian furniture; removed
strings are German explanations/furniture or P8 key-line reflow —
no article, exercise, option or key text removed (P2 facts box reads
the frozen German "Geschäfte machen früher zu.").
Registry vs core: n/page/level/key/note identical 150/150,
**keydiff = []**; numbering continuous 1–150, pages
10/18/18/18/18/18/12/38, levels A2 69 / B1 68 / B2 13.
All 150 answers re-derived against prompts/articles/charts/calendar:
dates (1–15), arithmetic (16: 9 days 26 Dec–3 Jan; 17: 66,80−63 =
3,80; 18/85: 14,60−13,90 = 70 Cent; 64: 31−29 = 2), comparatives
56–59, chart bars proportional (P5 385/308/287 = 7.0×55/44/41;
P6 556/584 = 40×13,90/14,60), grammar 93 wurden / 94 ob / 95 steigt /
96 beginnen, sentence builds and rewrites 43–46, 76–79, 111, 133–140,
matching 25–28, 52–55, 141–144, dialog 145–149, 150 open task.
MUSTER counted 100 words. Badges match levels (style_check: 141
badges, no mismatch).
TO-FILL: 10 markers, same multiset (1,2,3,5,6,7,8,9 once, 4 twice)
and same pages/positions as core (P1 3; P3 2,7,5; P4 1,4,4,6; P6 9;
P7 8 inside the Russian defer line, verbatim), nothing pre-written;
pdftotext also 10. Cross-references correct (Подробнее на с. 3/2,
Ответы на с. 8, phrase page tags с. 1/1/2/3/4/5/6/6, contents S.2–S.8).
Dates/weekdays re-verified with `date -d`, Europe/Berlin: 18 Dec Fri,
20 Dec Sun, 27 Dec Sun, 28 Dec Mon, 29 Dec Tue, 31 Dec Thu,
1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 5 Jan Tue, 6 Jan Wed, 8 Jan Fri —
all as printed, incl. sport calendar Mo–So rows.
Excerpt seed verbatim in the edition text: «Am Montag springen die
Frauen in Oberstdorf. Am 28. Dezember um 15.15 Uhr beginnt dort die
Vierschanzentournee der Frauen — zum ersten Mal springen sie an allen
vier Orten mit: Oberstdorf, Garmisch-Partenkirchen, Innsbruck und
Bischofshofen.»; exercises = 150. ABSTRACT: Russian, one line, no
ASCII double quote, practice frame «Учите немецкий, читая: текст
по-немецки, пояснения по-русски, уровни A2–B2, 150 упражнений по
темам этой недели со всеми ответами», topics all from this issue, no
fact beyond it. External text carries no internal semantics beyond
the mandated TO-FILL placeholders and reader-facing VOL.11 promises.

## Mechanical gates (self-run, logs in scratch)

- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags,
  NEW vs core 0.
- boxtitle_check.py: 28 titles, 379 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep.py: 32 boxes, 97 candidates, 0 SPILL / 97 OBSERVE
  (neighbouring headings/credits, non-spill by same-flow test).
- style_check.py rc=0: 8 pages, P8 min font 9.75 pt, paper/palette
  present, CJK visible chars 0, badge mismatches none.
- pdf_edge_scan.py rc=0: 8 pages, 0 TOUCH, 0 NEAR (P7 right min
  distance 64.1 pt).
- p8.py compare: CLEAN, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (note-set equal to core).
- pdftotext print vs web byte-identical, 50,088 B each, cmp clean;
  both PDFs 8 pages, 1462.5×2025 pts; pdffonts web: all
  embedded/subset/ToUnicode, no tofu.
- 8 cards viewed in full: no overflow, overlap or footer intrusion;
  images match captions/credits (P1 Berlin fireworks CC0, P3
  Sternsinger public domain, P4 1907 ski jump public domain, P7
  reading room public domain, P8 darts CC0). Tight serif-Cyrillic
  word spacing in etvous/toolbox/vocab boxes is the inherited W52
  de-ru rendering; after the fix every word boundary measures
  ≥3.12 pt ink gap and words are cleanly separable — retained, not
  a defect.

Verdict: FINAL. Zero findings in this full independent round.
