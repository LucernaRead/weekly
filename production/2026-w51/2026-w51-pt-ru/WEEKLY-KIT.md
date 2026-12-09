# WEEKLY-KIT — 2026-w51-pt-ru

Edition `2026-w51-pt-ru` — target Portuguese, reader native Russian.
VOL.8, week 14–20 December 2026, press time 7 December 2026.
Fan-out of FINAL core-pt. Only the explanation layer is translated
(furniture, bridges, glosses, captions, type/instruction names, P8 answer
notes); the core layer (articles, exercises, keys, numbers, dates) is
byte-identical to the core.

## 1. Spec

- 8 pages, 1950×2700 px (1462.5×2025 pt). 150 exercises:
  A2 48 / B1 71 / B2 31; P1 1–10, P2 11–28, P3 29–46, P4 47–64,
  P5 65–82, P6 83–100, P7 101–112, P8 113–150.
- Model text 100 words (P8, section H).
- Masthead: `A Lucerna`. Kicker (34 pt, measured 1553.4 px < 1774 px
  available): `ПОРТУГАЛЬСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.8　O CINEMA　O 13º　A MEGA DA VIRADA`.
- Footer (all 8 pages): `A Lucerna　ПОРТУГАЛЬСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.8　ТЕКСТЫ НА ПОРТУГАЛЬСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ`.
  Page line: `Страница {n} из 8`.
- Gloss prefix: `Пояснение — `. P8 separator: `— СТРАНИЦА {n} —`.
- P1 subtitle: `ТЕКСТЫ НА ПОРТУГАЛЬСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ`.
- Type names (ru): Complete → `Дополнить предложение`, Escolha →
  `Выбрать ответ`, Vocabulário → `Подобрать слово`, Construa →
  `Составить предложение`, Verdadeiro ou falso → `Верно или неверно`,
  Reescreva → `Переписать`, Escreva → `Написать`.
- Instructions (ru): `Дополнить` / `Составить` / `Переписать` /
  `Написать` / `Ответить` / `Подобрать слово` / `Прочитай текст на
  странице {n} и выбери правильный ответ` etc.
- `_D5_READER = "ru"` (svglib.py: ru mode routes Latin AND Cyrillic
  to Noto Sans). D2 fix ported from core-ko into this edition's
  `svglib.py` (trailing-space runs advance by unkerned width); see §7.
- Band/box-title glosses NOT translated (same as pt-de precedent).

## 2. Contents

- `svg/` — 8 SVG cards (build output of `run.py`).
- `cards/` — 8 PNG renders (build output of `render.py`).
- `Lucerna-VOL8.pdf` — print PDF (9,805,733 B).
- `Lucerna-VOL8.web.pdf` — web PDF (1,181,603 B, text layer).
- `2026-w51-pt-ru.text.md` — body export from source (59,586 B).
- `WEEKLY-KIT.md` — this file.
- `ABSTRACT.txt` — Russian single line, no ASCII double quotes.
- `FIX-LOG.md` — F1, F2, F3, F4 (Q150 export branch), F5 (freeze
  baseline re-verification after the core-pt p8 restore).
- `proofread-round1-self.md` — self-proofread round 1 (full read).
- Build sources: `content12.py`, `content34.py`, `content56.py`,
  `content7.py`, `content8.py`, `bslib4.py`, `render.py`, `run.py`,
  `svglib.py`, `dump_reg.py`, `gates_core.py`, `assets/`.

## 3. Core build (reference, read-only)

Core `core-pt` is FINAL (proofread round 3, 0 issues).
- Print `A-Lucerna-VOL8.pdf` — 9,428,192 B — sha256
  `92d1c24bf0577ec7e20f0427b5ccf8bac417ce79e120183c19bca7731c7ebb69`
- Web `2026-w51-pt-pt.web.pdf` — 935,690 B — sha256
  `eb48e43608a34ddeda5d843154f65fb8f633c54b34756c7f4d8176106e12d0e5`
- `2026-w51-pt-pt.text.md` — 48,277 B — sha256
  `9b5d1ff2ee037c1a3a02d5d4a6afb342af17c650a590a3e2ccd14bc776cd9c7e`
- `ABSTRACT.txt` — 418 B — sha256
  `5ae24b740e552644aa8148d7cb052c8bbf168fc76270f8db1f267595c905b855`
- Core SVGs (KIT §4): p1 `f892af34…`, p2 `5f5b0501…`, p3 `b34c7ce2…`,
  p4 `41b795cb…`, p5 `b0a63655…`, p6 `4654e703…`, p7 `0f4f6704…`,
  p8 `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985`.
  NOTE: `core-pt/svg/` on disk was a STALE standalone-run artifact
  (p8 sha `2e39c005…`); the true build-2 core SVGs were reproduced by
  `run.py` in scratch `core-rebuild/` (p8 sha `aba91276…`, matching
  core KIT). All core comparisons in this KIT use `core-rebuild/svg`.
  On 2026-12-08 23:22:05 UTC the on-disk `core-pt/svg/p8` was reverted
  to the stale `2e39c005` by an unknown process; the coordinator
  restored it from three independent build-copies (all `aba91276`).
  Re-verification (F5): all 8 on-disk core SVGs now hash exactly to
  KIT §4, and freeze diff + p8 compare were re-run against the
  restored on-disk core — results identical to the core-rebuild
  baseline (see §5). My freeze baseline always used `core-rebuild`
  (correct `aba91276`), never the stale file.

## 4. This edition (SHA-256)

- Print `Lucerna-VOL8.pdf` — 9,805,733 B — sha256
  `54f1714f0cc93c3d1160c6b6ac5e7f182af6088580102f29a13df5481ff39061`
- Web `Lucerna-VOL8.web.pdf` — 1,181,603 B — sha256
  `b8276ad269bc02d338b19a3db18bfb391fb465d155aa94308c551f3ff760a780`
- `2026-w51-pt-ru.text.md` — 59,586 B — sha256
  `51c17e101d4fea8db41076cda164cf7be2f2d4f06763ad869923325ee31005cc`
- `ABSTRACT.txt` — 780 B — sha256
  `55bee87061c35ad636c2b8cd78ec522fe40053dc25cabefeb3702bdf112bfb25`

## 5. Build / repro commands

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-pt-ru-dec08/`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Repo root: `/home/hatch/workspace/weekly-git`

1. Map: `gen_map.py` → `map.json` (207 entries) → `apply_map.py`
   (two-phase verify-then-write; "applied 207 map entries to 9 files").
2. Core rebuild (baseline): `run.py` in `core-rebuild/` → TOTAL 150,
   p8 sha `aba91276…` = core KIT. Freeze baseline 8/8 OK.
3. Build: `cd <edition> && python run.py` → exit 0, TOTAL 150,
   0 warnings (0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE).
4. `python dump_reg.py` → registry 150 (by page 10/18/18/18/18/18/12/38;
   by level A2 48 / B1 71 / B2 31; by type Дополнить предложение 74 /
   Выбрать ответ 49 / Подобрать слово 12 / Составить предложение 7 /
   Верно или неверно 3 / Переписать 4 / Написать 1).
5. `python <scratch>/export_text_fanout.py` → text.md 59,586 B,
   150 exercises; registry keydiff vs core (page/level/key): [].
   Q150 line 1333: `150. ✓ Текст-образец ниже (100 слов)` (F4).
6. Freeze diff (core-rebuild AND restored on-disk core-pt/svg —
   identical results): p1 +77/−24, p2 +73/−30, p3 +113/−39,
   p4 +73/−31, p5 +84/−35, p6 +23/−23, p7 +110/−39, p8 +1422/−196;
   added CJK = 1 × U+3000 (p1 only); added Latin strings 282
   (re-wrap fragments + explanation layer; pt-de had 421).
   Removed strings p1–p8 inspected: all explanation layer
   (furniture, bridges, glosses, captions, type names, note
   fragments) — no article text removed.
7. `tools/p8.py extract` → 150/150. `tools/p8.py compare` vs core →
   CLEAN, missing=[], extra_count=0, keydiff=[].
   `three_way_check.py`: (a) registry vs core 150/150; (b) printed
   keys 149/150 — Q150 prints ✓ by design (registry key
   `Texto modelo abaixo` vs printed `✓`); (c) key-in-article
   (first word) 64 checked, missing=[].
8. Render under the shared lock (`render_driver.sh`, AGENT
   `fanout-pt-ru-dec08`, memory gate ≥500 MB): `render.py` →
   `Lucerna-VOL8.pdf`; `webpdf.py svg/ Lucerna-VOL8.web.pdf`
   (1,181,603 B, 55,764 text bytes).
9. Post-render gates: occlusion audit 0 flags (after F3); boxtitle
   0 DEFECT, 0 OBSERVE (20 titles, 345 body lines); spill sweep
   0 SPILL (31 boxes, 68 candidates, 68 OBSERVE);
   print-vs-web `pdftotext` byte-identical, 54,760 B both, 8 pages,
   1462.5×2025 pt.
10. `gates_core.py`: 13 PASS, 4 FAIL — all 4 are PT-core-string
    expectations that cannot pass for any translated fan-out, each
    verified in its Russian form:
    - `P1 VOL.8 + week dates`: expects PT `14 A 20 DE DEZEMBRO DE
      2026`; the RU equivalent `14–20 ДЕКАБРЯ 2026 ГОДА` is present
      (plus `VOL. 8`).
    - `footer+page line 8/8`: expects PT footer + `Página {n} de 8`;
      the RU footer + `Страница {n} из 8` is present on 8/8 pages.
    - `P1 top-strip gap >= 40px`: gate returns sentinel −999 because
      it searches for the PT/CJK strings; measured on the print PDF
      with the RU strings the gap is **303.1 px** ≥ 40.
    - `readers corner disclosure`: expects the PT disclosure verbatim;
      the PT example IS verbatim and VOL.9 carry IS present; the
      disclosure + label are in Russian by design (explanations in
      the reader's native language; the gate's own comment says
      "PT core: example + disclosure in Portuguese only").
    The 13 passing checks include: no older-edition label residue,
    press-time note + final named, P1 masthead lines fit 1820,
    same-baseline ink collisions 0, page-frame ink crossings 0
    (min margins L/R/T/B = 47.0/47.4/35.0/32.0), P6 chart-label
    coverage, gloss items enumerated (25 total), gloss headwords
    survive in render (0 missing), P7 quotes 2× + page tag (8 quotes),
    images embedded + credits 5/5, P7 quotes clear of preview box,
    P1 headline ≤56 chars (30).

## 6. Measurements

- Build-4 flow ends (all within bottoms): P1-headline 1672,
  P1-quiz 2559 (bottom 2560), P2-feature 1469, P2-ex 2338,
  P3-main 1536, P3-ex 2467, P4-main 1069, P4-ex 2546, P5-main 968
  (core 938, +1 gloss line, fits), P5-ex 1794, P6-main 989,
  P6-ex 2445, P7-a2 1249 (core 1220), P7-b1 1214 (core 1184),
  P7-b2 1246 (core 1217), P7 image ends ~1689.23, P8-ex 949.15,
  P8 image ends ~1243.25, P8-keys 2431 (core 2507).
- P8 last-line baseline (measured on the rendered card, PDF span
  origins; NOT flow cursor, NOT bbox-bottom): **2538.98 px**
  (core 2554.37 px measured the same way) — inside the 2560 guide,
  21 px slack. The last baseline is the Q115 key line in column 2
  (2539 px); Q150 in column 3 sits at 2416 px.
- P8 minimum font size (print PDF): **10.125 pt** (same as core;
  floor 9.75 pt, target 11.25 pt).
- D2 junction check (`check_junctions.py`): 1 glued Latin↔Cyrillic
  adjacency in the whole 54,760 B text layer — Q131
  `результатUnesp` as extracted by pdftotext. The space advance IS
  present in the SVG: the Q131 key line has a standalone space
  `<text>` element at x=1724.0 and `Unesp.` at x=1727.3 (3.3 px =
  one Newsreader space at 13.5 pt); the 1.59 px ink gap is the
  CJK-font Cyrillic bearings + Newsreader `U` bearing consuming the
  space, and pdftotext merges below its ~2 pt threshold. Same
  verdict as the en-ru FINAL core (11 such 0–1 px gaps, not a
  defect, no fix). No other junction in the issue is affected.
- Visual check: all 8 cards viewed (cards/*.png). No overflow,
  overlap, truncation, orphan, wrong image, or footer intrusion.
  P7 attributions in-column; P8 Q150 prints `150. ✓ …`.

## 7. Translation scope

- Translated (207 map entries): all 150 P8 answer notes (incl. F2
  shortenings), P1 furniture (top strip, kicker 34 pt, subtitle,
  `A NOTÍCIA　На первой полосе`), footers + page lines, gloss
  prefixes, section bridges, captions (P1/P3/P5/P7/P8), `E VOCÊ?`
  prompts, type/instruction names, P7 bridges, P8 furniture
  (answers header, separators, H-bridge, open-question note).
- NOT translated: article text, exercise stems, keys, numbers,
  dates, box titles, band() glosses, the P7 reader-letter example
  (PT verbatim + `EXEMPLO DA REDAÇÃO` label), the P7 disclosure's
  VOL.7/VOL.9 references (facts, kept).
- Known non-defects inherited from core (core round 3): P7 A2 column
  repeats the «em»-with-date point twice (deliberate
  recapitulation); P3 «PALAVRAS DA MÚSICA» and «Nota» boxes use «·»
  as list separator (established glossary-box style).

## 8. W50 promises for pt (w50-promises.md §9) — honoured

- 4th Advent candle Sun 20 Dec 2026 is **purple** (`a roxa`;
  the promises file wrongly said "pink" — pink is the 3rd
  Sunday/Gaudete candle; the article is correct).
- Summer begins Mon 21 Dec 17h50 (VOL.9-week date, preview only —
  in P3 article + P7 `A PRÓXIMA SEMANA`).
- Enem reapplication Tue 15 + Wed 16 Dec (P1 week strip, P5 article).
- Cinema Thu 17 Dec («Vingadores» + «Duna: Parte Três» — P1 lead).
- Encontro de Natal Sat 26 Dec, Palco Rio, Copacabana (VOL.9-week,
  preview only — P3 article + P7 preview + P8 photo caption).
- Christmas Fri 25 Dec (VOL.9-week, preview only — P3 + P7 preview).
- Reader letters (example + disclosure again; promise carries to
  VOL.9 — P7 `CARTAS DOS LEITORES`, PT example verbatim, Russian
  disclosure, VOL.9 carry stated).

## 9. Proofread record

- Self-proofread round 1 (`proofread-round1-self.md`): full read of
  the 59,586 B text export + all 8 cards. Verdict: **CLEAN — 0 issues**.
  This is NOT a FINAL certification — independent proofreading follows.
- Core proofread round 3: FINAL — 0 issues (core-pt, read-only).

## 10. Gates summary

| Gate | Result |
|---|---|
| run.py TOTAL 150, 0 warnings | PASS |
| Freeze baseline 8/8 (core-rebuild) | PASS |
| Freeze diff (core-rebuild + restored core) | PASS (numbers §5.6) |
| p8 extract 150/150 | PASS |
| p8 compare vs core | CLEAN |
| three-way check | PASS (Q150 ✓ by design) |
| Occlusion audit | 0 flags |
| boxtitle_check | 0 DEFECT |
| spill_sweep | 0 SPILL |
| gates_core.py | 13 PASS + 4 PT-core-string FAILs, all verified in RU form (§5.10) |
| Print vs web text layer | byte-identical (54,760 B) |
| P8 min font 10.125 pt (floor 9.75) | PASS |
| P8 last baseline 2539.0 px (guide 2560) | PASS |
| D2 Latin↔Cyrillic junctions | PASS (1 narrow ink gap, space advance present) |
| Visual check, 8 cards | PASS |
| Self-proofread round 1 | CLEAN — 0 issues (not FINAL) |

## 11. TO-FILL

- **P3 Prêmio Multishow 2026 winners** (ceremony Wed 9 Dec, after
  7 Dec press time; printed placeholder `[TO-FILL: vencedores do
  Prêmio Multishow 2026, 9 de dezembro]`). Carried from core.

## 12. Files

- Print PDF `Lucerna-VOL8.pdf` — 9,805,733 B — sha256
  `54f1714f0cc93c3d1160c6b6ac5e7f182af6088580102f29a13df5481ff39061`
- Web PDF `Lucerna-VOL8.web.pdf` — 1,181,603 B — sha256
  `b8276ad269bc02d338b19a3db18bfb391fb465d155aa94308c551f3ff760a780`
- `2026-w51-pt-ru.text.md` — 59,586 B — sha256
  `51c17e101d4fea8db41076cda164cf7be2f2d4f06763ad869923325ee31005cc`
- `ABSTRACT.txt` — 780 B — sha256
  `55bee87061c35ad636c2b8cd78ec522fe40053dc25cabefeb3702bdf112bfb25`
