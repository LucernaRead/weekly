# PROOFREAD R4 — 2026-w52-ko-ru (韩语目标 × 俄语读者), independent, skeptical

**FINAL** — one full round, zero findings. (2026-12-14)

Read in full: SOP.md (weekly-direct), weekly-git/AGENTS.md, generic
proofreader brief, FIX-LOG.md (round-2 + round-3 fixes). Korean core
(core-ko) frozen; only the Russian explanation layer was judged against it.
No files changed except this report. No insert/commit/push.

## Four SHA — independently recomputed, all match the fixer report

- text.md: 42,859 B
  `697ee9ebad59eb45040503d6b31169f7b2756392005b8617f45f4c1f60c3e7ce`
- print PDF: 768,525 B
  `ff9238994942fac9fc74b4da0453d3f1fdc8c8b3eec994cc3d9002c6eb4c74e9`
- web PDF (q80): 1,373,311 B
  `7d4a4b03776b32a19877c8f9ef00f3ff23a3b59dc311a0f6b028f54fbf2ddcf8`
- ABSTRACT.txt: 836 B (unchanged)
  `cae2b9ecb211a3f19ea12c1dab71776282905d39c2662fc6557837accf1e9dc7`

## Round-3 six fix groups — each verified truly fixed, ink measured on cards

1. P2 Q25–28 instruction `Соедините пары`: card ink x 1637–1795, inside
   text area (right edge 1862). P3/P4 keep long form
   `Сопоставьте слово и пояснение`, ink x 1187–1499, no overflow/overlap.
   P8 Q141–144 `Соедините пары` ink right 1833 < 1862.
2. P7 quotes: `Госпитализированных с гриппом: 1 738.` (독감 restored),
   `Зимние каникулы начинаются в разные даты по школам.` (겨울 restored).
   Q68/Q78/Q126 all `зимние каникулы`; every каникулы in the edition
   (gloss, Q68, Q78, Q126, P7 quote) carries зимние for 겨울방학; no bare
   `Каникулы:` remains.
3. Q63 note `스키장=временное закрытие из-за тёплого декабря d` (임시 restored).
4. 시상식 award sense: gloss `시상식 церемония награждения`; P3 band
   subtitle `Карта премий конца года`; P5 teaser
   `последние вечера церемоний награждения конца года, 29–31 декабря`
   (연말+밤+award all present); both 지수 notes (Q74, Q112)
   `музыкальный фестиваль конца года` for 연말 가요 축제. No other
   церемони* occurrence lacks the award sense.
5. And-you/quote qualifiers: P2 `рождественские длинные выходные`,
   P3 `Какую сцену хотите увидеть в конце года?`,
   P5 `Какую историю хотите посмотреть залпом в длинные выходные?`,
   P7 quote `SBS Gayo Daejeon в этом году впервые — два вечера.`
   (Q139 key stem has no 올해 and correctly stays without it).
6. P3 box title `12월 문화 달력　Культура декабря`: card ink x 1009–1389,
   box right edge 1411.5, padding 22.5 px. Fixed.

Band-subtitle ink right edges P2–P8 measured 1830–1832 < 1862.

## Full round (not only the fix sites)

- All 8 cards viewed page by page: no overflow, overlap, truncation,
  footer intrusion, or wrong image; captions/credits match the images;
  TO-FILL markers sit cleanly in flow.
- Russian explanation layer checked sentence by sentence against the
  Korean core (all glosses, band heads/subtitles, box titles, And-you
  prompts, teasers, P7 quote translations, all 150 answer-key notes
  aligned with core notes): 연휴 = длинные выходные; 30주년 = 30-летие
  (Q6/Q35, no `30-й`); 65세 이상 = 65 лет и старше (Q88/Q92/Q100, no
  `старше 65`); 지난 절기 = прошлого сезона (Q98); 30-day window +
  reporting basis (Q99 `Отчёты: подтвержд. в течение 30 дней до смерти`,
  Q91 `Сообщений о смертях с положит. тестом: 86`); 의사환자 분율
  denominator `на 1 000 амбулаторных пациентов` (Q89/Q90/Q95/Q127);
  팥죽 = каша из красной фасоли everywhere (no bare `кашу из фасоли`);
  몰아보기 = залпом (gloss, P5 And-you, P7 quote, Q132); 시상식 award
  sense; 겨울방학 = зимние каникулы; quote/And-you/teaser qualifiers
  complete; deadlines read inclusive (Q15 закрытие 23 дек., Q28 заявка
  за 2 дня, до 10/31 января, до 27 декабря, до 22:00 / 1:00 ночи);
  tense correct (past for Dec 9/12 matches and Dec 16 films, planned/
  future for Dec 23 premieres and the P3 confirm box); Russian number
  format NBSP thousands (1 738) + decimal comma (54,1; 68,4%) in notes
  and ABSTRACT, Korean numerals unchanged in core text/keys.
  Old-form sweep clean: no `30-й`, `старше 65`, `пика сезона`,
  `за 30 дней до смерти`, `В ряде университетов`, `рынки Кванхвамуна`,
  `максимум с января`, `Карта церемоний`, `Культура в декабре`.
- Korean core unchanged: Hangul-string multiset diff core vs edition
  shows only explanation-layer replacements (gloss/band/box/notes);
  articles, headlines, stems, keys, captions, TO-FILL wording identical
  except sanctioned Q137–139 Russian keys and Q140 RU→KO stem.
- 150 exercises, numbering 1–150 continuous on cards; source count
  134 ex + 16 matching = 150; levels A2 50 / B1 73 / B2 27 and type
  counts (Выбор 52, Дополнить 48, Сопоставьте 16, Пропуски 13,
  Составьте 8, Преобразуйте 4, Верно/неверно 4, Переведите 4,
  Напишите 1) match the KIT exactly. Answers re-derived from stems/
  articles/chart (1738−441=1297; 1188/1738=68.4%; 1738 > 2×708;
  matching keys b/c/d/a etc. all correct).
- Dates/weekdays verified with `date -d`: Dec 21 Mon … Dec 27 Sun,
  Dec 9 Wed, Dec 12 Sat, Dec 11 Fri, Dec 18 Fri, Dec 31 Thu, Jan 1 Fri.
- TO-FILL exactly 7, same list and order as core
  (2026-12-26, -25, -25, -20, -25, -25, -18) in text.md and PDF text.
- ABSTRACT: Russian, single line, no ASCII double quotes; facts match
  the issue (singular рынок Кванхвамуна; 1 738 — максимум после второй
  недели января 2020 года, тогда 1 956; 30-летие not stated as edition
  number; levels A2–B2, 150 заданий).
- Band heads match core sections (Жизнь / Культура / Спорт / Молодёжь /
  Читаем внимательно / Язык / Экзамен и ответы).
- KIT is this edition's own (ko-ru paths/SHA/counts); measurements
  re-measured above agree; occlusion repro command carries no
  `--selftest` flag (real audit; selftest runs inside).

## Mechanical gates — re-run by this proofreader

- `occlusion_audit.py /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-ru/svg`
  (venv python, real run): selftest OK, **0 flags**.
- `p8.py compare` core vs edition: **CLEAN**, note-set 150/150 equal,
  missing=[], extra=0, keydiff=[137, 138, 139]; Q140 RU→KO as reported.
- `freeze.py diff`: added CJK = 59 (P7 15 + P8 44, Korean words quoted
  inside Russian notes; P1–P6 = 0), same as KIT.
- pdftotext print = web byte-identical, 59,468 B (>0); 8 pages both.
  Han ideographs 0, U+FFFD 0 in text.md and PDF text.
- Fonts (pdffonts print + web): Noto Serif/Sans CJK KR only for CJK
  (no SC face), Noto Sans (Cyrillic), Newsreader, UnifrakturMaguntia.

## Verdict

**FINAL** — zero findings in this full independent round.
