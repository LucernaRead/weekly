# Proofread round 1 — 2026-w50-ru-de (target ru, reader de)

- Date: 2026-12-05 (round run ~20:35–21:10 UTC; gate re-run finished 20:31 UTC per coordinator note, this round's own re-run after that)
- Proofreader: independent round-1 agent (not the build agent). No source or product file was modified; no commit/push/lint/render-lock action taken.
- Products verified (SHA-256, match the brief exactly):
  - print `Lucerna-VOL7-ru-de.pdf` 20,543,323 B `01486d7aeca7c1dd344b7889650b57ea8b8363e7e49be27a3dd6eec8339f8a8a`
  - web `Lucerna-VOL7-ru-de-web.pdf` 2,831,417 B `1d8a96752cca697ba8707550405e8039f9d80200d6ba3607e6ca70e1b014af07`
  - text `2026-w50-ru-de.text.md` 63,154 B / 284 blocks `7be8826c04352b12667325462bb6a5b4327c1b375da81dacee91bca9f3444222`
  - `ABSTRACT.txt` 293 B, German, single line `a17ba322521cfdc9c23f65b59fde78018c380a43dc7b1e265e28ed7ac656d937`
- Sources read: edition `WEEKLY-KIT.md`, build `RENDER-LOG.md`, repo `SOP.md` (full text, local copy).

## Conclusion: 不定稿 (NOT FINAL)

One blocking defect (B1, below). Everything else in this round passes: gates 17/17,
p8 150/150, freeze 8/8 + diff adjudication 0/0, spill 0, edge 0/0, boxtitle 0 DEFECT,
text layer identical, 150 answers re-derived clean, 8-card visual check clean except B1.
Per SOP §8 rule 4, a new round is required after the fix — fix, re-render, then re-run
a full round from scratch.

## Blocking items

### B1 — P1 LINEX: rule y=1856 strikes through the «дерби» gloss line 2 (REAL, visually confirmed)

- Location: P1, «СЛОВО НЕДЕЛИ» box, German gloss line 2
  `Mannschaften derselben Stadt.` (second line of
  `Vom englischen derby — Spiel zwischen Mannschaften derselben Stadt.`).
- Evidence (independent, this round):
  - `occlusion_audit.py` re-run (selftest OK, all 6 planted classes fired):
    1 flag — `[LINEX] p1-pervaya.svg 'Mannschaften derselben Stadt.' — later line
    box [87.4, 1855.4, 1862.6, 1856.6] crosses ink`. Same flag, same box as the build run.
  - Visual confirmation, 2× crop of the P1 card (`cards/p1-pervaya.png`,
    region x 1400–1900, y 1600–1920): the thin rule runs straight through the
    glyphs of `Mannschaften derselben Stadt.` — clearly visible, not a near miss.
    Crop saved at `hidden_files/w50/scratch-ru-de-round1/p1-linex-crop.png`
    (context crop `p1-wordweek-context.png`). Also visible on the full P1 card.
  - Source: `content12.py:108` — `p.hline(MX, RIGHT, 1856, LINE, 1.2)`.
    The gloss paragraph is laid out just above it (`p.para(gx, wy + 10, ...)` with
    the 2-line German gloss); the W47 move 1844 → 1856 was not enough for the
    2-line German gloss, whose line-2 ink spans y 1855.4–1862.6. Same systematic
    fan-out geometry as ru-en/es/fr pre-fix2 (and ru-ja round 1, whose B1 gloss
    line 2 「合。」 was struck by the same y=1856 rule).
- Fix guidance (for the fix agent; do NOT just move the line):
  - Move the rule 1856 → 1880 AND shift the whole row below it +12 px, following
    the en/es/fr fix2 precedent: image `iy=1874` → 1886, its caption, the
    `P1-snow` flow (`f2`, y 1874 → 1886) and the `КОРОТКО` box (y 1874 → 1886).
    Moving only the line is not viable: the rule spans the full width
    (`MX` → `RIGHT`) and at y=1880 would cross the top of the image (currently
    iy=1874). Shortening the German gloss to one line is the alternative, but the
    fix2 route (rule + row shift) is preferred — it keeps the explanation text.
  - Bottom-room check after the shift: `КОРОТКО` box bottom 2304 → 2316,
    quiz column end 2491 → ~2503, both still inside the 2560/2580 limits.
  - After the fix: re-render, re-run `occlusion_audit.py` to 0 flags, and re-run
    a full proofread round from scratch (SOP §8 rule 4).
- Severity: blocking. A visible line through running text on the front page.

## 150 exercises — independent re-derivation (all 150 checked)

- Method: every key re-derived from the article text / tables / chart / printed
  options on the cards, not copied from the answer appendix. Matching exercises
  were checked against the option letters as printed on the cards:
  P2 25–28 (a–d), P3 39–42 (a–d), P4 57–60 (a–d), P5 75–78 (a–d), P8 141–144 (a–d)
  — all keys match the printed options.
- Result: **150/150 correct.** No wrong key found.
  - Counts: A2 46 / B1 79 / B2 25; by page 10/18/18/18/18/18/12/38;
    types Ausfüllen 54 / Ankreuzen 55 / Zuordnen 20 / Sätze bilden 12 /
    Umschreiben 4 / Umformulieren 4 / Aufsatz 1. Model essay independently
    counted: **89 words** (range 80–100).
  - Cross-checks: P6 chart sums 32+28+22+18 = 100%; P4 table arithmetic
    11 wins × 3 + 1 draw = 34 points ✓; weekdays verified with `date`
    (4.12 Fri, 5.12 Sat, 6.12 Sun, 7.12 Mon, 10.12 Thu, 11.12 Fri, 12.12 Sat,
    13.12 Sun — all match the paper's weekday claims).
  - P7 golden quotes: all 8 verbatim from this issue's articles, page tags correct
    (P1 ×2, P2 ×2, P3, P4, P5, P6).
  - `p8.py compare` re-run vs core: **CLEAN 150/150** (missing [] extra 0 keydiff []).

## Mechanical gates — independently re-run this round

All logs in `hidden_files/w50/scratch-ru-de-round1/` (own copies; build-round logs untouched).
`check_ru_de_round1.sh` is a copy of the build check script with `SCRATCH` repointed
to this round's directory; nothing in it was altered except the log/output paths.

- `gates.py` re-run: **17/17 PASS** (`gates-round1.log`), exit 0 — P7 quotes genuinely
  8, all `(2, True, True)` (Patch A real check); collisions 0; frame crossings 0;
  top-strip gap 366.8 px; P7 quotes clear of preview box (max baseline 2372.67).
- `check_ru_de_round1.sh` re-run (`check-2026-w50-ru-de.log`):
  only FAIL lines are the 2 tee-duplicated lines for §5 occlusion (1 event = B1 above).
  - §1 text.md: re-export byte-identical — hash unchanged `7be8826c…` after re-run;
    8 pages, 284 blocks, answers 1–150 present; `Фото:` 0=0, `Картина:` 0=0,
    match label `Zuordnen` 5=5, `Страница N` refs 8=8. (No script false FAIL this
    round: the fixed script uses the B map/adjudicator.)
  - §2 freeze baseline: **8/8 SVGs byte-identical**, shipped core SVGs unchanged.
  - §3 freeze diff core vs edition: removed=650 added=318; B-group adjudicator
    **bad_removed=0 bad_added=0**; added Latin 352 (all German explanation layer),
    added CJK 31 = U+3000 only.
  - §4 p8 compare: **CLEAN 150/150**.
  - §5 occlusion audit: **1 flag** = B1 above. Selftest OK.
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
  - `gates.py` is Patch A already: `import os, re, sys, html, ast`,
    `len(quotes) == 8` guard; P7 block lines 195–216 md5
    `b141399bffdb1ed039f43c4a82f558c2` (patched-A reference).
  - `content7.py:94` German reader-letter disclosure in place, verbatim vs map.
- ABSTRACT.txt: German, single line, 293 B; contains刊名, target language,
  A2–B2 levels, 150 Übungen, real issue topics (derby, three premieres, rinks,
  GTA VI, AI agents). ✓

## 8-card visual check (this render, `cards/`)

- P1: masthead, banner, numbers box, quiz, Red Square image + credit all clean;
  `О ЧЁМ ПИШУТ` inside its cream box; footer + `Seite 1 von 8` ✓. Defect: B1 only.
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
  all 150 keys present; Morozko illustration + caption drawn bottom-right;
  footer `Seite 8 von 8` ✓.
- No overflow, spill, or footer pressure on any page besides B1.

## Observations (non-blocking, recorded — not findings against this edition)

- O1 — P7 quote 4 German note does not translate its quote: the quote is
  `«Ёлки 13» — тринадцатая часть главного новогоднего фильма страны`,
  the German note reads `Der Film «Jolki» ist schon 16 Jahre alt.`
  (a different, true sentence from the same article). Identical pairing in
  ru-en (`The Yolki films are already 16 years old.`) — shared quotes data
  across all ru editions, passed core `check_core.py` GOLDEN 8. Suggest aligning
  the note to the quote in a future core revision (e.g.
  `Der dreizehnte Teil des wichtigsten Neujahrsfilms des Landes.`).
  Not a ru-de blocker: the note is factually true and topical.
- O2 — Ex 69 key B (`«Зима в сердце»` as №1 in the Yandex Music chart) is not
  derivable from the P5 article alone (the article lists the songs as "в чартах"
  without a ranking). The fact is sourced in the core KIT
  (`«Зима в сердце» Moya Mishel (#1 Yandex Music)`) and the stem was explicitly
  adjudicated in core round 3 (R3-L2: present → past `была №1`, key B kept).
  Core-level, already adjudicated — not a ru-de finding.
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

## Round-1 artifacts (this round's own directory, build logs untouched)

`hidden_files/w50/scratch-ru-de-round1/`:
`check-2026-w50-ru-de.log`, `check_ru_de_round1.sh`, `gates-round1.log`,
`round1-check-stdout.log`, `diff-2026-w50-ru-de.json`, `p8-2026-w50-ru-de.json`,
`freeze-2026-w50-ru-de/`, `edge-2026-w50-ru-de/`, `spill-2026-w50-ru-de/`,
`print-2026-w50-ru-de.txt` (+ `-layout`), `web-2026-w50-ru-de.txt` (+ `-layout`),
`p1-linex-crop.png`, `p1-wordweek-context.png`.
