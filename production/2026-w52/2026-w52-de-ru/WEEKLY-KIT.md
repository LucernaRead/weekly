# WEEKLY-KIT — 2026-w52-de-ru

German target, Russian reader explanations. Die Lucerna VOL.9,
week 21–27 December 2026. Fan-out of FINAL core `core-de`
(independent proofread round 4, FINAL).

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-de/`
  Core four SHA recomputed at start, all match dispatch:
  - text `e27a13ed94e0345bae5d9cda3cc24cf24700fd57c593828e15cc60acea6688b3` 44,627 B
  - print `bd8ed9bc25dba0986ffa5af7bb1018a936f36d15c6c0adde4d206ef83833011a` 602,160 B
  - web `bdc708144bc23037cc1ee97a1b94b7b764a1b00280e4288c34c5f30a78527974` 312,986 B
  - ABSTRACT `4ba68580fa49c55ec44aacae436c970ce7bb1a26896cddce09bf80562f92cb71` 295 B
- Reference editions: W51 `2026-w51-de-ru` (Russian furniture, type/instr
  vocabulary), W52 `2026-w52-de-en` (translation scope, build commands),
  W52 `2026-w52-fr-ru` (`_D5_READER="ru"` Cyrillic routing).
- This edition: 8 pages, 150 exercises (by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13), same numbering, keys and printed notes.
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-de-ru/`

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys AND P8 notes (W52 de-family convention), MUSTER text, captions,
heads, box titles/items, chart labels, table rows, P7 lesson paras/examples,
clinic wrong/right sentences, `label`/`invite`/reader letter, teaser, P8
writing prompt, `— SEITE n —` separators, TO-FILL markers (10, same order).

Translated (native Russian): bridges/glosses (German term kept, explanation
in Russian), vocab `words` lists, P7 `tb` explanations after `=`, clinic
notes, P7 intro at y=262, `defer` (TO-FILL 10 marker verbatim inside),
word-of-week explanation, phrases second elements + tags (`с. 1 · A2`),
masthead/tagline/top strip, «Подробнее на с. 7», BLITZQUIZ caption,
«Ответы на с. 8», «Цифры недели», etvous ×4, instr + type labels,
`Варианты:`.

- Type labels: Lückentext→Заполнение пропусков, Multiple Choice→Выбор
  ответа, Richtig oder falsch→Верно или неверно, Satzbau→Построение
  предложений, Umschreiben→Перепишите, Wortpaare→Подберите слова,
  Dialog→Диалог, Schreiben→Письмо.
- Instr: Ergänzen→Дополните, Rechnen→Посчитайте, Entscheiden→Решите,
  Ordnen→Упорядочите, Ordnen Sie zu→Сопоставьте,
  Umschreiben→Перефразируйте. (Same-string «Umschreiben» type vs instr
  separated by context in the map, counts 4 vs 9.)
- Furniture (W51 de-ru, VOL.8→9): footer `Die Lucerna　НЕМЕЦКИЙ
  ЕЖЕНЕДЕЛЬНИК VOL.9　Немецкий текст　Пояснения на русском` +
  `Страница {n} из {total}`; gloss prefix `Прим. — `; top strip
  `WÖCHENTLICH AUF DEUTSCH　РАЗ В НЕДЕЛЮ`; subtitle `НЕМЕЦКИЙ
  ЕЖЕНЕДЕЛЬНИК　VOL.9　ГЕРМАНИЯ ПОЁТ`; tagline `ТЕКСТ НА НЕМЕЦКОМ
  ПОЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ`; P8 band
  `ÜBUNGEN & ANTWORTEN　Упражнения и ответы` / `SCHLUSSTEST　Итоговый
  тест　Alle Antworten unten auf dieser Seite　Ответы внизу этой
  страницы`; MUSTER label `MUSTER　Образец текста (100 слов)`;
  ANTWORTEN header `ANTWORTEN　Все ответы с пояснениями (стр. 1–8)`.
- Russian number format in explanations: decimal comma kept (4,60 евро,
  14,60), page refs «с. N» / «стр. 1–8». Euro clinic note keeps German
  forms verbatim: ein Euro, fünf Euro, die Euros (colloquial).
- Font routing `_D5_READER="ru"`: sans Latin+Cyrillic in Noto Sans,
  German serif in Newsreader, serif Cyrillic in Noto Serif CJK SC.
  Serif Cyrillic inter-word space measured 5.2–5.3 px at 21.5 px
  (positive gap, no ink overlap; identical to shipped W52 fr-ru).

Applied via scratch `map.json` (92 literal rules, 287 replacements) +
`apply_map.py` (two-phase: every count verified sequentially on
in-memory copies, abort writing nothing on mismatch).

## Build / reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-de-ru
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w52-de-ru.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> Die-Lucerna-VOL9-de-ru.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL9-de-ru.web.pdf
```

Render lock claimed atomically (mkdir + owner.txt
`w52-fanout-de-ru pid=2671 2026-12-14T19:15:36Z`, after long contention;
available 1,358 MB at claim, ≥500 MB gate), released after verifying own
marker; foreign locks never touched.

## Measurements / gates (final build, 2026-12-14)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1841 (rule 1844, same as core, visually clear),
  P1-quiz 2486, P2-ex 2539, P3-ex 2141, P4-ex 2347, P5-main 1053,
  P5-ex 2132, P6-main 1030, P6-ex 2352, P7 col3 1543.0, P8-battery
  1227, P8-keys 2327 (bottom 2560).
- verify.py rc=0: TOTAL 150, numbering continuous, SVGs byte-identical
  on re-run, SOP 1.1 style audit True, P7 verbatim ≥2 each (phrase 1
  = 3 incl. MUSTER), forbidden terms none, no CJK, headline 25/56,
  Russian footer + `Страница N из 8` 8/8, top band no overlap
  (783..1167 vs neighbours), edition line width 1029.5 < 1774, MUSTER
  label + 100 words, P8 min font 13.0 units = 9.75 pt.
- Registry vs core: page/level/key/note identical 150/150;
  **keydiff = []** (types differ legitimately by translated labels).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged.
- freeze.py diff core→edition: rc=0; added CJK = 5 chars, all U+3000
  fullwidth furniture separators, no CJK glyphs; 121 added Latin
  strings, all run-split fragments of frozen German headwords/keys at
  Cyrillic boundaries or Russian explanation/furniture; removed strings
  all German explanations/furniture. No article/exercise/key text removed.
- p8.py compare: **CLEAN**, noted 150/150 both, missing=[], extra_count=0,
  uncertain=[], **keydiff=[]** (note-set equal to core). P8 answer min
  font 9.75 pt; last content bbox bottom 1887.4 pt / 2025 pt.
- occlusion_audit.py: selftest OK (6 planted classes fired), **0 flags**.
- boxtitle_check.py: 28 titles, 393 body lines, 0 DEFECT / 0 OBSERVE.
  spill_sweep.py: 32 boxes, 0 SPILL / 94 OBSERVE (adjudicated non-spill).
- pdftotext print vs web: **byte-identical, 49,372 bytes each**
  (cmp clean; 10 TO-FILL markers). Both PDFs 8 pages, 1462.5×2025 pts.
- Print PDF flate_to_jpeg q80: 3,603,026 → 880,114 B, render
  mean-abs-diff worst page 0.000091, mean 0.000032 (≤0.0005 gate).
- Web PDF webpdf.py + flate_to_jpeg q80: 1,154,051 → 544,073 B, render
  mean-abs-diff worst page 0.000331, mean 0.000131 (≤0.0005; q80 kept,
  no q85 needed). Text layer byte-identical to print.
- pdffonts web: Newsreader Regular/Bold/Italic + UnifrakturMaguntia +
  Noto Sans (Latin+Cyrillic) + Noto Serif/Sans CJK SC subsets, all
  embedded/subset/ToUnicode; no tofu on cards.
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  images and credits as core (P1 four Advent flames, three violet +
  one rose, visible; P3 Dresden market; P4/P7/P8 as core).
- Weekdays re-verified (`date -d`, Europe/Berlin): 21 Dec Mon,
  23 Dec Wed, 24 Dec Thu, 27 Dec Sun, 29 Dec Tue, 31 Dec Thu,
  1 Jan Fri, 8 Jan Fri — all as printed.

## Final files (SHA-256, lowercase)

- `2026-w52-de-ru.text.md` — 48,360 B —
  `42450126c315f6fa2ead4739ef6e18ae1fe62666efd1d0fc7e3127ed6c82f3f1`
- `Die-Lucerna-VOL9-de-ru.pdf` (print, q80) — 880,114 B —
  `965eff3a9ae6543e5bc325a7b2c5cf8f8963b970b047ac5fde6c1c60a0d96f45`
- `Die-Lucerna-VOL9-de-ru.web.pdf` (web, q80) — 544,073 B —
  `7c94aef2a054fff912a39c6a5776c3674e2cf3109bdfdcdb0525b9943082e8a2`
- `ABSTRACT.txt` (Russian, one line, no ASCII double quotes) — 758 B —
  `4d560742455b08495fdfd2279c72094baba5402d4348e3387d5c8b6936cf32ef`

## TO-FILL (10, carried verbatim from the core, 1:1 with core KIT §5)

1. [TO-FILL 1 · fällig 18. Dezember] P6 — Bundesrat decision Haushalt/Pflegereform.
2. [TO-FILL 2 · fällig 20. Dezember] P4 — Handball-EM semi-finals + final.
3. [TO-FILL 3 · fällig 20. Dezember] P4 — Bundesliga MD14 results + Christmas table.
4. [TO-FILL 4 · fällig 19./23. Dezember] P4 — Darts-WM German results R1/R2.
5. [TO-FILL 5 · fällig 20. Dezember] P4 — Sportler des Jahres winners.
6. [TO-FILL 6 · fällig 23. Dezember] P1 — Deutschland singt / Union actual attendance.
7. [TO-FILL 7 · fällig 24. Dezember] P2 — Heiligabend actual weather.
8. [TO-FILL 8 · fällig 28. Dezember] P3 — Jumanji / Dunesday box office.
9. [TO-FILL 9 · fällig 28. Dezember] P5 — Christmas chart week #1 (GfK).
10. [TO-FILL 10 · fällig vor VOL.10] P7 — real reader letters (marker inside
    the Russian defer line, verbatim).

Grep-verified: text.md 10, pdftotext 10. Nothing invented.

## Proofread

proofread-round1.md: builder self-check (not FINAL). Awaiting independent
proofread. No insert/commit/push; index.json and weekly-direct untouched.
