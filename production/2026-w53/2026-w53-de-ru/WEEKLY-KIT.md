# WEEKLY-KIT — 2026-w53-de-ru

German target, Russian reader explanations. Die Lucerna VOL.10,
week 28 December 2026–3 January 2027. Fan-out of core `core-de`
(core KIT: builder round 1 + independent round 2 defects fixed in
round 3; not self-certified FINAL here).

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-de/`
  Core four SHA recomputed at start, all match core KIT §8:
  - text `4a2d001aa25a089023b79f84dbe7ff300118ce18c1c34dcfe34705ca25e76cea` 45,249 B
  - print `1fd0321b740509c5484196a0be937334e4f797861cdfb6c418ea6128c1834fcb` 642,022 B
  - web `bcec307289b085da0109e4fe798c421e0589bd4ccfac2b99dddf592f6e744c44` 328,233 B
  - ABSTRACT `f70b5c26f4d0eae1411c6328e20c1c2c03839838436d8902195c03f2586457e2` 314 B
- Reference editions: W53 `2026-w53-de-en` (translation scope, build
  commands), W52 `2026-w52-de-ru` (Russian furniture, type/instr
  vocabulary, `_D5_READER="ru"` Cyrillic routing).
- Seed (de family, verbatim from `2026-w53-de-en` frontmatter):
  exercises 150; excerpt "Am Montag springen die Frauen in Oberstdorf.
  Am 28. Dezember um 15.15 Uhr beginnt dort die Vierschanzentournee der
  Frauen — zum ersten Mal springen sie an allen vier Orten mit:
  Oberstdorf, Garmisch-Partenkirchen, Innsbruck und Bischofshofen."
- `tables.py furniture ru --target de --week 2026-w53` errors
  ("no established furniture column for native 'ru'"); furniture
  therefore follows the shipped W52 de-ru strings (VOL.9→10, new
  subtitle topic), recorded below.
- This edition: 8 pages, 150 exercises (by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13), same numbering, keys and printed notes.
  No translation-type exercise exists in this core, so no key was
  re-aimed at Russian: **keydiff = []**. No "no unique answer" bridge
  exists in this core either (grep-verified).
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-de-ru/`
  (map.json, apply_map.py, qc/, stale-core/).

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys AND P8 notes (de-family convention), MUSTER text, captions,
heads, box titles/items, chart labels, table rows, P7 lesson
paras/examples, clinic wrong/right sentences, `label`/`invite`/reader
letter, teaser, P8 writing prompt, `— SEITE n —` separators, TO-FILL
markers (10, same order).

Translated (native Russian): bridges/glosses (German term kept,
explanation in Russian), vocab `words` lists, P7 `tb` explanations after
`=`, clinic notes, P7 intro at y=262, `defer` (TO-FILL 8 marker verbatim
inside), word-of-week explanation, phrases second elements + tags
(`с. 1 · A2`), masthead/tagline/top strip, «Подробнее на с. 3/2»,
BLITZQUIZ caption, «Ответы на с. 8», «Цифры недели», etvous ×4,
instr + type labels, `Варианты:`.

- Type labels: Lückentext→Заполнение пропусков, Multiple Choice→Выбор
  ответа, Richtig oder falsch→Верно или неверно, Satzbau→Построение
  предложений, Umschreiben→Перепишите, Wortpaare→Подберите слова,
  Dialog→Диалог, Schreiben→Письмо.
- Instr: Ergänzen→Дополните, Rechnen→Посчитайте, Entscheiden→Решите,
  Ordnen→Упорядочите, Ordnen Sie zu→Сопоставьте,
  Umschreiben→Перефразируйте (type/instr separated by context).
- Furniture (W52 de-ru shipped): footer `Die Lucerna　НЕМЕЦКИЙ
  ЕЖЕНЕДЕЛЬНИК VOL.10　Немецкий текст　Пояснения на русском` +
  `Страница {n} из {total}`; gloss prefix `Прим. — `; top strip
  `WÖCHENTLICH AUF DEUTSCH　РАЗ В НЕДЕЛЮ`; subtitle `НЕМЕЦКИЙ
  ЕЖЕНЕДЕЛЬНИК　VOL.10　ЖЕНЩИНЫ НА ТРАМПЛИНЕ`; tagline `ТЕКСТ НА
  НЕМЕЦКОМ　ПОЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ`;
  P8 band `ÜBUNGEN & ANTWORTEN　Упражнения и ответы` / `SCHLUSSTEST
  Итоговый тест　Alle Antworten unten auf dieser Seite　Ответы внизу
  этой страницы`; MUSTER label `MUSTER　Образец текста (100 слов)`;
  ANTWORTEN header `ANTWORTEN　Все ответы с пояснениями (стр. 1–8)`.
- Russian formats: decimal comma kept (14,60; 13,90), page refs
  «с. N» / «стр. 1–8», dates in Russian explanations in Russian form
  (28 декабря 2026 — 3 января 2027 in ABSTRACT).
- Font routing `_D5_READER="ru"`: sans Latin+Cyrillic in Noto Sans,
  German serif in Newsreader, serif Cyrillic in Noto Serif CJK SC
  (same as shipped W52 de-ru; tight serif-Cyrillic word spacing in
  etvous/tb boxes is that inherited rendering, no ink overlap).

Applied via scratch `map.json` (106 literal rules, 306 replacements) +
`apply_map.py` (two-phase: every count verified sequentially on
in-memory copies, abort writing nothing on mismatch). Three Russian
strings were then shortened for geometry (P4 gloss, P7 defer/tb/word)
and one map collision reverted (P2 facts-box German sentence
"Geschäfte machen früher zu." restored; the P7 phrase caption keeps
the Russian) — map.json updated to the final strings, so it still
reproduces this edition from the core. Build sources edited only via
exec Python scripts with count assertions.

## Build / reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-de-ru
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w53-de-ru.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> Die-Lucerna-VOL10-de-ru.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL10-de-ru.web.pdf
```

Render lock claimed atomically (mkdir + owner.txt `w53-de-ru-builder`)
twice (initial + rebuild after the P2 collision fix), memory available
1,084,516 kB and 2,674,132 kB at claim (≥500 MB gate), released after
verifying own marker; foreign locks never touched. Stale core
PDFs/text/proofreads copied with the core were moved (not deleted) to
scratch `stale-core/`.

## Measurements / gates (final build, 2026-12-21)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1713, P1-quiz 2486, P2-ex 2278, P3-ex 2141,
  P4-main 1055 (bottom 1080), P4-ex 2347, P5-ex 2220 (col 2/3),
  P6-ex 2220, P7 col3 1513.5, P8-battery 1260, P8-keys 2187
  (bottom 2560).
- verify.py rc=0: TOTAL 150, numbering continuous, SVGs byte-identical
  on re-run, SOP 1.1 style audit True, P7 verbatim ≥2 each (phrase 1
  = 3 incl. MUSTER), forbidden terms none, no CJK, headline 30/56,
  Russian footer + `Страница N из 8` 8/8, top band no overlap
  (783..1167 vs neighbours), edition line width 1258.5 < 1774, MUSTER
  label + 100 words, P8 min font 13.0 units = 9.75 pt.
- Registry vs core: n/page/level/key/note identical 150/150;
  **keydiff = []** (types differ legitimately by translated labels:
  Заполнение пропусков 55 / Выбор ответа 52 / Построение предложений
  13 / Верно или неверно 8 / Подберите слова 12 / Диалог 5 /
  Перепишите 4 / Письмо 1).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged.
- freeze.py diff core→edition: rc=0; added CJK = 6 chars, all U+3000
  fullwidth furniture separators, no CJK glyphs; 131 added Latin
  strings, all run-split fragments of frozen German headwords/keys at
  Cyrillic boundaries or Russian explanation/furniture; removed strings
  all German explanations/furniture or P8 key-line reflow fragments
  (keys/notes proven identical by p8 compare). No article/exercise/key
  text removed. Gloss terms all present in the text (39/39 checked).
- p8.py compare: **CLEAN**, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], **keydiff=[]** (note-set equal to core).
  P8 answer min font 9.75 pt; last answer baseline y=2553.86 SVG units
  (footer 2624), same as core.
- occlusion_audit.py: selftest OK (6 planted classes fired), **0 flags**.
- boxtitle_check.py: 28 titles, 379 body lines, 0 DEFECT / 0 OBSERVE.
  spill_sweep.py: 32 boxes, 0 SPILL / 97 OBSERVE (adjudicated non-spill).
- pdftotext print vs web: **byte-identical, 50,088 bytes each** (after seam fix; was 50,087 — the collapsed space now extracts)
  (sha256 9790571b…; cmp clean, 10 TO-FILL markers). Both PDFs
  8 pages, 1462.5×2025 pts.
- Print PDF flate_to_jpeg q80: 3,892,466 → 1,017,274 B (seam-fix rebuild), render
  mean-abs-diff worst page 0.000087, mean 0.000019 (≤0.0005 gate).
- Web PDF webpdf.py + flate_to_jpeg q80: 1,173,566 → 563,837 B (seam-fix rebuild), render
  mean-abs-diff worst page 0.000370, mean 0.000112 (≤0.0005).
  Text layer byte-identical to print.
- style_check.py rc=0: P8 min font 9.75 pt, paper/palette present,
  CJK visible chars 0, badge mismatches none (141 badges).
  pdf_edge_scan.py rc=0: 8 pages, 0 TOUCH, 0 NEAR.
- pdffonts web: Newsreader Regular/Bold/Italic + UnifrakturMaguntia +
  Noto Sans (Latin+Cyrillic) + Noto Serif/Sans CJK SC subsets, all
  embedded/subset/ToUnicode; no tofu on cards.
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  images and credits as core (P1 Berlin fireworks, P3 Sternsinger,
  P4 1907 ski jump, P7 reading room, P8 darts). One defect found and
  fixed during viewing: P2 facts box carried a Russian phrase-caption
  string by map collision — reverted to the frozen German, rebuilt,
  all gates re-run.
- Weekdays re-verified (`date -d`, Europe/Berlin): 28 Dec Mon,
  29 Dec Tue, 31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun,
  5 Jan Tue, 6 Jan Wed, 8 Jan Fri — all as printed.

## Final files (SHA-256, lowercase)

- `2026-w53-de-ru.text.md` — 49,042 B —
  `8b3c44c2b39c4a7caf2e50625c9c4458f4122b0a5772d82a5f439408c9191a24`
- `Die-Lucerna-VOL10-de-ru.pdf` (print, q80) — 1,017,274 B —
  `ccde857a64dfd454e91b4d4965d60021de637b16cd309e834699db1a38c61b82`
- `Die-Lucerna-VOL10-de-ru.web.pdf` (web, q80) — 563,837 B —
  `8d2bd248e19d538de023957eb7a5db8986abfefbd5b482b954c2a05faafb2694`
- `ABSTRACT.txt` (Russian, one line, no ASCII double quotes) — 704 B —
  `64f748dab2c3e3d55c441b294f64077fe1d84951052b0cffe9dfcedf2686907c`

## TO-FILL (10 literal markers, carried verbatim from the core, 1:1 with core KIT §5)

1. [TO-FILL 1 · fällig 28. Dezember bis 3. Januar] P4 — Vierschanzentournee results.
2. [TO-FILL 2 · fällig 29. Dezember] P3 — Sternsinger actual participation.
3. [TO-FILL 3 · fällig 31. Dezember] P1 — Berlin "Yeah 27!" attendance.
4. [TO-FILL 4 · fällig 27. Dezember] P4 — darts German round-3 results;
   [TO-FILL 4 · fällig 3. Januar] P4 — darts final result (two markers).
5. [TO-FILL 5 · fällig 3. Januar] P3 — NEINhorn opening audience.
6. [TO-FILL 6 · fällig 31. Dezember] P4 — Silvesterlauf results.
7. [TO-FILL 7 · fällig 31. Dezember] P3 — Dinner for One ratings.
8. [TO-FILL 8 · fällig vor VOL.11] P7 — real reader letters (marker inside
   the Russian defer line, verbatim).
9. [TO-FILL 9 · fällig 1. Januar] P6 — fireworks sales/PM values.

Grep-verified: text.md 10 (1,2,3,5,6,7,8,9 once each, 4 twice),
pdftotext 10. Nothing invented, no results pre-written.

## Proofread

proofread-round1.md: builder self-check (not FINAL). Seam-audit fix
2026-12-21: see FIX-LOG.md (P7 toolbox Cyrillic space collapse).
Fresh full independent round still required before FINAL (SOP §8.4).
No insert/commit/push; index.json and weekly-direct untouched.
