# Proofread round 2 — 2026-w50-ru-de (target ru, reader de)

- Date: 2026-12-05 (round run ~20:47–21:05 UTC)
- Proofreader: independent round-2 agent (not the build agent, not the fix1 agent,
  not the round-1 proofreader). No source or product file was modified; no
  commit/push/lint/render-lock action taken; no ledger/run-log/stash/push-loop touch.
- Products verified (SHA-256, match the brief exactly — fix1 products):
  - print `Lucerna-VOL7-ru-de.pdf` 20,543,319 B `0698219a4a7e2b6ca13da8fa0845be72d08f9bcf0c32576ed09cb3816550a930`
  - web `Lucerna-VOL7-ru-de-web.pdf` 2,831,408 B `70426544dbba814d360a91256310d18b0a3617bfc2e00a0cfc608e8b5cea2673`
  - text `2026-w50-ru-de.text.md` 63,154 B / 284 blocks `7be8826c04352b12667325462bb6a5b4327c1b375da81dacee91bca9f3444222`
  - `ABSTRACT.txt` 293 B, German, single line `a17ba322521cfdc9c23f65b59fde78018c380a43dc7b1e265e28ed7ac656d937`
- Sources read: edition `WEEKLY-KIT.md`, `proofread-round1.md`, `FIX1-LOG.md`,
  repo `SOP.md` (full text, local copy).

## Conclusion: 定稿 (FINAL)

Round 1's only blocking item B1 is eliminated (verified below by audit + 2× crop
visual + full-page view), and this full round from scratch finds zero new
blocking items. Per SOP §8 rule 4, one full round with zero findings = 定稿.

## Blocking items

None.

## B1 verification (round-1 blocker — now gone)

- `occlusion_audit.py` re-run (selftest OK, all 6 planted classes fired):
  **0 flags** (was 1 LINEX in round 1). B1 is gone.
- Source check: `content12.py` P1 block carries exactly the 7 fix1 coordinates
  (line 108 rule 1880; 111 `iy = 1886`; 117 P1-snow flow 1886; 123 КОРОТКО box
  1886; 124 title 1926; 130 `byy = 1956`; 135 `qy = 2324`); no old coordinate
  (1856/1874/1914/1944/2312) remains in the P1 block.
- Visual confirmation, 2× crop of the new P1 card (`cards/p1-pervaya.png`,
  region x 1400–1900, y 1600–1920): the German gloss line 2
  `Mannschaften derselben Stadt.` is clean — the thin rule now runs below the
  gloss, clear of the glyphs, above the КОРОТКО box. Crop saved at
  `hidden_files/w50/scratch-ru-de-round2/p1-linex-round2-crop.png`
  (context crop `p1-wordweek-round2-context.png`). Also confirmed on the full
  P1 card: gloss clean, rule below it, image top below the rule.
- Flow ends moved exactly as fix1 predicted (per FIX1-LOG.md §3, consistent
  with the re-rendered products verified above): P1-snow 2161 → 2173,
  P1-quiz 2491 → 2503.

## 150 exercises — independent re-derivation (all 150 checked)

- Method: every key re-derived from the article text / tables / chart / printed
  options on the cards, not copied from the answer appendix. Matching exercises
  were checked against the option letters as printed in the page SVGs:
  P2 25–28 (a=ярмарки в Петербурге, b=каток в Парке Горького,
  c=«Домики добра» в районах, d=кинокаток «Москино»),
  P3 39–42 (a=музыкальный фестиваль, b=новогодняя комедия, c=мультфильм 17.12,
  d=ледовое шоу с 10.12), P4 57–60 (a=сыграл вничью с «Краснодаром»,
  b=выиграл у «Акрона» 3:0, c=выиграл у «Динамо» Мх 2:1, d=выиграл у
  «Ахмата» 1:0), P5 75–78 (a=музыка из игры/фильма, b=видео из игры в
  интернете, c=программа, которая действует сама, d=шутка в интернете),
  P8 141–144 (a=первый показ фильма, b=матч команд одного города,
  c=программа, которая действует сама, d=время катания по билету)
  — all keys match the printed options.
- Result: **150/150 correct.** No wrong key found.
  - Counts (recounted independently from text.md): A2 46 / B1 79 / B2 25;
    by page 10/18/18/18/18/18/12/38; types Ausfüllen 54 / Ankreuzen 55 /
    Zuordnen 20 / Sätze bilden 12 / Umschreiben 4 / Umformulieren 4 / Aufsatz 1.
    Model essay independently counted: **89 words** (range 80–100).
  - Cross-checks: P6 chart sums 32+28+22+18 = 100%; P4 table arithmetic
    11 wins × 3 + 1 draw = 34 points ✓; weekdays verified with `date`
    (28.11 Sat, 29.11 Sun, 30.11 Mon, 4.12 Fri, 5.12 Sat, 6.12 Sun, 7.12 Mon,
    10.12 Thu, 11.12 Fri, 12.12 Sat, 13.12 Sun — all match the paper's
    weekday claims).
  - P7 golden quotes: all 8 verbatim from this issue's articles, page tags
    correct (P1 ×2, P2 ×2, P3, P4, P5, P6).
  - `p8.py compare` re-run vs core: **CLEAN 150/150** (missing [] extra 0 keydiff []).

## Mechanical gates — independently re-run this round

All logs in `hidden_files/w50/scratch-ru-de-round2/` (own copies; build-round,
round-1 and fix1 logs untouched). `check_ru_de_round2.sh` is a copy of the
round-1 check script with `SCRATCH` repointed to this round's directory;
nothing in it was altered except the log/output paths.

- `gates.py` re-run: **17/17 PASS** (`gates-round2.log`), exit 0 — P7 quotes
  genuinely 8, all `(2, True, True)` (Patch A real check); collisions 0; frame
  crossings 0; top-strip gap 366.8 px; P7 quotes clear of preview box
  (max baseline 2372.67).
- `check_ru_de_round2.sh` re-run (`check-2026-w50-ru-de.log`):
  **0 FAIL lines**, CHECK-EXIT=0.
  - §1 text.md: re-export byte-identical — hash unchanged `7be8826c…` after
    re-run; 8 pages, 284 blocks, answers 1–150 present; `Фото:` 0=0,
    `Картина:` 0=0, match label `Zuordnen` 5=5, `Страница N` refs 8=8.
  - §2 freeze baseline: **8/8 SVGs byte-identical**, shipped core SVGs unchanged.
  - §3 freeze diff core vs edition: removed=650 added=318; B-group adjudicator
    **bad_removed=0 bad_added=0**; added Latin 352 (all German explanation layer),
    added CJK 31 = U+3000 only.
  - §4 p8 compare: **CLEAN 150/150**.
  - §5 occlusion audit: **0 flags** (selftest OK). B1 eliminated.
  - §6 boxtitle: **0 DEFECT, 1 OBSERVE** — P1 `[BODY]` over +16.7 px (right),
    inherited from core (`2026 `), already adjudicated; not a finding.
  - §7 text layer: print = web = **57,570 B**, byte-identical (plain + layout);
    TO-FILL 8.
  - §8 P8 min font: **9.75 pt** (spans 1000, max 34.5 pt); max text y 1971.4 pt on all 8 pages.
  - §9 PDF edge scan: **0 TOUCH, 0 NEAR**; min distances ≥ 44.6 pt.
  - §10 spill sweep: **0 SPILL**, 202 OBSERVE (all below/above-box clearances, none a spill).
  - §11 hashes: match the brief (see top of this report).
- Code points verified in place (no patch applied, none needed):
  - `content8.py:116` is B-style already:
    `ОТВЕТЫ — nach Seiten: suchen Sie die Aufgabennummer` (no A-style overlap).
  - `gates.py` is Patch A already: `len(quotes) == 8` guard present.
  - `content7.py` German reader-letter disclosure in place (per round 1; not
    re-verified line-by-line this round — unchanged since round 1, no file
    touched by fix1 except `content12.py`).
- ABSTRACT.txt: German, single line, 293 B; contains 刊名, target language,
  A2–B2 levels, 150 Übungen, real issue topics (derby, three premieres, rinks,
  GTA VI, AI agents). ✓

## 8-card visual check (this render, `cards/`)

- P1: masthead, banner, numbers box, quiz, Red Square image + credit all clean;
  `О ЧЁМ ПИШУТ` inside its cream box; gloss line 2 clean, rule below it;
  footer + `Seite 1 von 8` ✓. No defect.
- P2: article, rink image + credit, dates box, `СЛОВА НЕДЕЛИ` boxes, exercises
  11–28 all clean; footer `Seite 2 von 8` ✓.
- P3: text-only culture page, both side boxes, exercises 29–46 clean; no overlap.
- P4: 16th-tour results (8 rows), 17th-tour schedule (8 fixtures), table after
  16 tours, 1912 photo + credit, KHL box, exercises 47–64 clean.
- P5: GTA VI / AI / songs boxes, exercises 65–82 clean; no overlap.
- P6: calendar 7 пн – 13 вс with 12 green / 13 yellow + legend, practice-data
  chart (labelled editorial practice data), exercises 83–100 clean.
- P7: A2/B1/B2 columns, clinic (4 items), `СЛОВО`, reader letter + German
  disclosure, Pushkin portrait + credit, 8 golden quotes + page tags, VOL.8
  preview — all clean.
- P8: B-style answers title with clear gap to the right note; test sections A–H;
  all 150 keys present (spot-checked against re-derived keys: 1, 7, 25, 41, 57,
  69, 141, 150 all match); Morozko illustration + caption drawn bottom-right;
  footer `Seite 8 von 8` ✓.
- No overflow, spill, or footer pressure on any page.

## Observations (non-blocking, recorded — not findings against this edition)

- O1 — P7 quote 4 German note does not translate its quote: the quote is
  `«Ёлки 13» — тринадцатая часть главного новогоднего фильма страны`,
  the German note reads `Der Film «Jolki» ist schon 16 Jahre alt.`
  (a different, true sentence from the same article). Identical pairing in
  ru-en — shared quotes data across all ru editions, passed core
  `check_core.py` GOLDEN 8. Carried over from round 1, unchanged by fix1
  (fix1 did not touch P7 data, per FIX1-LOG.md). Not a ru-de blocker.
- O2 — Ex 69 key B (`«Зима в сердце»` as №1 in the Yandex Music chart) is not
  derivable from the P5 article alone (the article lists the songs as "в чартах"
  without a ranking). The fact is sourced in the core KIT and the stem was
  explicitly adjudicated in core round 3 (R3-L2: present → past `была №1`,
  key B kept). Core-level, already adjudicated — not a ru-de finding.
- O3 — Two loose German glosses (shared B-map strings, same wording would appear
  in every B-group ru edition): `сеанс — Laufzeit pro Karte` (unidiomatic;
  `Zeitfenster` / `Eislaufzeit pro Karte` would be natural) and
  `чудо — etwas, das schwer zu erklären ist` (loose paraphrase; `Wunder` is the
  direct word). Polish suggestions for the map, not blocking.
- O4 — P1 `В ЭТОМ НОМЕРЕ` line `Стр. 8 Тест и все ответы все`: the trailing
  `все` is the level column (P8 is for all levels), same as in the core — not a typo.

## TO-FILL 8 + M4 (recorded, not blocking — production day 2026-12-07)

Kept verbatim per KIT §9: (1) Fakel–Spartak 30.11 score; (2) 17th-tour results +
table after 17 tours; (3) Grand Prix final preview only; (4) «Ёлки 13» /
«Щелкунчик» preview only; (5) «Московские сезоны» date recheck; (6) KHL table
recheck; (7) Moscow weather 7–13.12; (8) «Город неравнодушных» outcome.
M4: four future-tense spots switch to past tense with item 2 — P1 subtitle,
ex 4, ex 55, ex 64 (keys unchanged except ex 64 `начнётся` → `начался`).

## Round-2 artifacts (this round's own directory, other rounds' logs untouched)

`hidden_files/w50/scratch-ru-de-round2/`:
`check-2026-w50-ru-de.log`, `check_ru_de_round2.sh`, `gates-round2.log`,
`round2-check-stdout.log`, `diff-2026-w50-ru-de.json`, `p8-2026-w50-ru-de.json`,
`freeze-2026-w50-ru-de/`, `edge-2026-w50-ru-de/`, `spill-2026-w50-ru-de/`,
`print-2026-w50-ru-de.txt` (+ `-layout`), `web-2026-w50-ru-de.txt` (+ `-layout`),
`p1-linex-round2-crop.png`, `p1-wordweek-round2-context.png`.
