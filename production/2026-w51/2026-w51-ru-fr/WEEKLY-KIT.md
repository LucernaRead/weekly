# WEEKLY KIT — Lucerna Russian Weekly VOL.8 (2026-W51) · Reader French (fr)

Fan-out from the FINAL Russian core (`production/2026-w51/core-ru/`, round 3,
0 issues). Only the explanation layer was translated into French; the Russian
target content is byte-identical to the core. Built 2026-12-07 (UTC).

## Deliverables

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-ru-fr.pdf` (print, slimmed — JPEG passthrough + A4×150 q80 + font dedup) | 682,326 | `3a7783dd3adf788a04c5488182f5a64d1261ec0afde51861d5fc3ec921e57456` |
| `Lucerna-VOL8-ru-fr-web.pdf` (web, real text layer) | 2,789,235 | `930cf45329b5bf9dafd40c8677668f62ccdd024caeaa910d29156d52156c8208` |
| `2026-w51-ru-fr.text.md` | 65,305 | `9992df6b1295c858933598b29833e22c2a7849d15ef8b2b7ec47c60b93a0e5d1` |
| `ABSTRACT.txt` (French, practice framing) | 442 | `56c503ad994f856317c1e9d1f43d3f8cbcd0c25ad29d1c490ddce612a12dc8a2` |

Web PDF is 2.79 MB (< 7 MB). Print vs web extracted text is byte-identical
(plain and layout, 8/8 pages). Print PDF slimmed 2026-12-08 (cascade fix):
fat CairoSVG render 19,709,122 B → 728,666 B after `jpeg_passthrough.py`
→ **682,326 B** after `font_dedup.py` (< 1 MB); slim text layer verified
byte-identical to the fat original (plain + layout). SVGs in `svg/` (8 files); cards in `cards/`
(8 PNGs, 1950×2700). Build sources (`content*.py`, `render.py`, `run.py`,
`bslib4.py`, `svglib.py`, `ru_textmd.py`, `check_core.py`, `dump_cjk.py`,
`gates.py`, `assets/`) live in this directory. `FIX-LOG.md` records the three
boxtitle fixes made during this build, the 2026-12-07 revert of FIX2
(P5 title back to 24 pt per coordinator ruling), and the 2026-12-08 cascade
fix (ru palladium date correction + P7 gloss fix + print-PDF slimming).
`proofread-round1.md` is the self-proofread round 1 (FINAL — 0 issues; an independent proofreader follows).

## Contents (frozen from core; see core WEEKLY-KIT.md for sources)

- **P1 — main (A2).** Lead: Russian Figure Skating Championships,
  Chelyabinsk, competition days 17–20 Dec 2026. «Неделя в цифрах» box,
  «Сейчас вы» 1–6, «О чём пишут» 5 items, sommaire, word of the week
  «чемпионат», weather box (TO-FILL), «Коротко», blitz quiz 7–10.
- **P2 — life (A2).** «Путешествие в Рождество» 11 Dec–10 Jan, quest on
  34 sites, Manézhnaya tree, «Мороз-экспресс» 22–28 Dec, VDNKh skating
  day 20 Dec, «Роза Хутор» season from 18 Dec, winter holidays
  31 Dec–10 Jan (11 days), last school day Wed 30 Dec, back Mon 11 Jan
  2027. Words of the week (4), exercises 11–28.
- **P3 — culture (A2→B1).** «Щелкунчик» at the Bolshoi from 17 Dec
  (Grigorovich, 1966; to 11 Jan; 5 000–50 000 roubles, named tickets only,
  bolshoi.ru); other stages; «Декабрьские вечера Рихтера» 1–24 Dec;
  «Площадь Искусств» XXVI, 10–25 Dec; «Песня года — 2026» on air
  1–2 Jan. Exercises 29–46.
- **P4 — sport (B1).** World Short-Course Swimming, Beijing 1–6 Dec:
  Russia 16 medals (3-9-4), 4th place; all 3 golds — Egor Kornev, 22,
  St Petersburg (50 m butterfly 21,31; 100 m freestyle 44,66, European
  record; 100 m medley 49,96). Ovechkin, 41, 22nd and last NHL season:
  21-match goalless run (tied Gretzky's anti-record), then a goal in
  Calgary 5 Dec (Washington 10:3, 1600th NHL game). First Channel Cup
  table 9–13 Dec (TO-FILL), KHL 15–17 Dec. Exercises 47–64.
- **P5 — youth (B1).** Cinema 17 Dec: «Дюна: Часть третья» (Villeneuve),
  «Зима в Простоквашино», «Три богатыря и Гуси-лебеди» («Мельница»);
  «Чебурашка 3» 1 Jan; «Ёлки 13» (TO-FILL); GTA VI, «Алиса».
  Exercises 65–82. Ex. 71 key: `трилогия` (unchanged).
- **P6 — in depth (B2).** Neural network finds palladium (10 nmol/L;
  Nature Communications, announced 2 Dec, published 11 Sept 2026); 260+ ancient genomes, IX–XIII centuries;
  week calendar 14–20 Dec; practice-data chart (34/27/21/18%).
  Exercises 83–100.
- **P7 — language (A2→B2).** Winter words, verbs кататься/наряжать,
  aspect загадывать/загадать; «Ошибки» clinic (4 corrections); word of
  the week «метель»; Pushkin portrait; reader letters (editorial
  examples, French disclosure); «Фразы недели» (8 quotes);
  next week (VOL.9). Exercises 101–112.
- **P8 — test + answers.** Big test 113–150 (chronicle, general questions,
  Masha reading, sentence building, paraphrase, words, dialogue,
  writing 80–100 words, model essay 86 words) + all 150 answers by page.
  Morozko image drawn below the keys (see §Production history).

## Measured quantification

- Exercises: **150** — A2 41 / B1 84 / B2 25; by page 10/18/18/18/18/18/12/38;
  by type Compléter 54, Choix 55, Appariement 20, Phrases 12,
  Transformer 4, Reformuler 4, Rédaction 1. Model essay 86 words.
- `run.py`: TOTAL 150, **0 FLOW OVERFLOW / 0 HEAD TOO WIDE**, 0 warnings.
- Flow ends (build log): P1-headline 1539, P1-snow 2161, P1-quiz 2521;
  P2-ex 2341; P3-ex 1883; P4-ex 1990; P5-ex cursor 2594 (overshoot — real
  ink ends **2557.2**, footer rule at 2596); P6-ex 2248; P7 col3 1755.9;
  P8-ex 929, P8-keys cursor 2203.08, Morozko ends 2544.68.
- **P8 last printed key baseline: y=2547.28** (ex. 120, «120. B — 10
  janvier»), measured on the rendered print PDF (and on the P8 SVG);
  guide 2560 — **12.7 px of headroom**. The flow cursor (2203.08) is NOT
  the acceptance measure.
- P8 min font **9.75 pt**; all-pages min font 9.75 pt. PDF edge scan: no
  text span touches any page edge (8/8 pages).
- Pairing badge on the masthead: `TEXTES EN RUSSE　EXPLICATIONS EN
  FRANÇAIS — L'ÉDITION POUR LES LECTEURS FRANCOPHONES`; footer
  `Lucerna　HEBDOMADAIRE RUSSE VOL.8　TEXTE EN RUSSE　EXPLICATIONS EN
  FRANÇAIS`; page line `Page {n} sur 8`.

## Production history (this round)

- Translation map: adapted from the ru-es edition's `apply_map.py`
  (AST span replacement for `.ex()/.match_set()/.gloss()/.bridge()` args
  + literal replacements). Dry run `--check`: 391 AST replacements,
  0 unmapped, 5 EXHEAD blocks. Changed-line sets vs core are identical
  to ru-es for all 8 files. No residual Russian instruction words in
  explanation positions.
- Registry three-way check: 149/150 keys match the core; only #150
  differs (the writing label, legitimately translated). Ex. 71 key
  `трилогия` unchanged.
- **FIX1–FIX3 (see `FIX-LOG.md`):** three boxtitle overflows fixed by
  size-only render-path changes, text unchanged — P1 box title
  tsize 23→22 (+7.4 px over → clears by ~11.4 px); P5 title 24→21 pt
  (+40.3 px over, a pre-existing core defect also present in core-ru
  and ru-es, visually confirmed on the core's P5 card → clears by
  ~15.9 px) — **REVERTED 2026-12-07 per coordinator ruling: the +40.3 px
  overflow is a core-inherited defect, observe-do-not-fix; the title is
  back at 24 pt, matching core + ru-es/ru-de**; P6 box title 24→22 pt
  (+19.4 px over → clears by ~17 px).
  Rebuilt after the fixes; only p1/p5/p6 SVGs changed (p2/p3/p4/p7/p8
  byte-identical), all gates re-run green. After the 2026-12-07 revert
  rebuild, only p5 changed again (back to the core's rendering); all
  gates re-run green, boxtitle P5 DEFECT +40.3 px returned as the correct
  observe-do-not-fix outcome.
- **D2 junction check (adjudicated, no fix needed):** 126 Latin↔Cyrillic
  junctions measured; 4 PIL readings under 4 px (`XVIII века`,
  `XXVI зимний`, `IX–XIII веков`, `GTA VI и`) are all frozen core
  Russian body text, byte-identical in position to core-ru, and all show
  clear normal spaces on the core's rendered cards — integer-getbbox
  rounding noise. The D2 fix already in this svglib is working; no
  D2/D3 port needed. All French-explanation junctions measure ≥4 px.
- **Freeze-diff adjudication:** added CJK 51 (all U+3000), added Latin
  381 (French explanation layer); **bad_removed=0 from the edition
  itself**. 9 bad_added + 4 a4_only are all fragments of the P8 Morozko
  caption, drawn by the same conditional code with the same asset because
  the French answer notes end higher (keys end y=2203 vs core y=2346) —
  same situation as the W50 ru-fr edition. `p8.py compare --total 150`:
  CLEAN. (Note 2026-12-07: vs the CURRENT core the adjudicator also
  flags 5 bad_removed + 1 bad_added + 1 a4_only on P6 — all fragments of
  the core's newer palladium sentence, a separate core fix + cascade not
  yet landed in this edition; see FIX-LOG «REVERT FIX2». **Resolved
  2026-12-08 by the cascade fix below: re-run adjudication is
  bad_removed=0, P6 clean; the only new flag is the expected P7 «être ?»
  fragment from the gloss fix itself, and the 9+4 Morozko items remain
  as adjudicated.)**
- **Cascade fix 2026-12-08 (see `FIX-LOG.md` «CASCADE FIX»):** ru palladium
  date correction (`content56.py:130`, old «Работа вышла 2 декабря…» →
  new «О работе сообщили 2 декабря: она вышла в журнале Nature
  Communications 11 сентября.», byte-identical to core-ru + ru-nl) and
  P7 gloss fix (`content7.py:70`, «…— où ?» → «…— où être ?»,
  byte-identical to W50 ru-fr; fixes independent round-1 Issue 1, the
  lone-«?» orphan). Rebuilt in scratch (`run.py` TOTAL 150, 0 warnings;
  only p6/p7 SVGs changed), rendered under the lock in the edition dir,
  web PDF rebuilt, print PDF slimmed to 682,326 B (< 1 MB, text
  byte-identical to the fat original). All gates re-run green
  (`gates.py` 17/17, occlusion 0, spill 0, p8 compare CLEAN, freeze
  baseline 8/8, P8 last baseline 2547.28 unchanged). Only p6/p7 cards
  changed; `.text.md` patched with the two fixes only (65,305 B, header
  `### ЗА И ПРОТИВ · POUR ET CONTRE` retained — fresh export drops it
  below the 24 pt floor, known artifact). Builder self-check written
  (`proofread-round2-builder-selfcheck.md`, NOT independent, NOT FINAL).
- **Freeze baseline: 8/8** SVGs byte-identical (core re-run);
  core integrity verified unchanged by the run.
- Render: lock claimed 18:36:38Z, released 18:40:27Z; `render.py` +
  `webpdf.py` both rc=0. Memory available ≥1 000 MB throughout.
- `.text.md` note: the file in this directory is the v1 export
  (65,251 B, 288 blocks). A re-export after the boxtitle size fixes
  (65,147 B, 286 blocks) drops the two retitled headers below
  `ru_textmd.py`'s 24 pt `###` floor — the headers remain on the page,
  so the v1 export is the accurate one. Text content is otherwise
  byte-identical between the two exports.

## Gates (all independently re-run on the final artifacts)

| Gate | Result | Log |
|---|---|---|
| `run.py` TOTAL 150 | PASS (0 warnings) — re-run after cascade fix 2026-12-08, same result | `scratch-fix-ru-fr-cascade/run.log` |
| `gates.py` 17 checks | 17/17 PASS — re-run after cascade fix 2026-12-08 | `scratch-fix-ru-fr-cascade/gates.log` |
| `checks.py` | PASS | `scratch-fanout-ru-fr-dec07/checks2.log` |
| `freeze.py baseline` | 8/8 byte-identical — re-run after cascade fix 2026-12-08 | `scratch-fix-ru-fr-cascade/freeze-baseline.log` |
| `freeze.py diff` + adjudication | PASS (bad_removed=0; P6 palladium drift eliminated 2026-12-08; 9+4 Morozko-caption, adjudicated; 1 expected P7 «être ?» fragment from the gloss fix) | `scratch-fix-ru-fr-cascade/freeze-diff.json`, `adjudicate.log` |
| `p8.py extract` | 150/150 core + edition — re-run after cascade fix 2026-12-08 | `scratch-fix-ru-fr-cascade/p8-extract-core.json`, `p8-extract.json` |
| `p8.py compare --total 150` | CLEAN — re-run after cascade fix 2026-12-08 | `scratch-fix-ru-fr-cascade/p8-compare.log` |
| `occlusion_audit.py` | 0 flags (selftest OK) — re-run after cascade fix 2026-12-08 | `scratch-fix-ru-fr-cascade/occlusion.log` |
| `boxtitle_check.py` | 2 DEFECT, same values as before (P5 TITLE `КТО` +40.3 px and P1 BODY `2026 ` +16.7 px — both core-inherited, observe-do-not-fix per coordinator ruling 2026-12-07; re-run after cascade fix with core=None) | `scratch-fix-ru-fr-cascade/boxtitle.log` |
| `spill_sweep.py` | 0 SPILL (35 boxes, 200 candidates) — re-run after cascade fix 2026-12-08 | `scratch-fix-ru-fr-cascade/spill.log` |
| print PDF slimming | 19,709,122 B → 682,326 B (< 1 MB); slim text == fat text (plain + layout) | `scratch-fix-ru-fr-cascade/render.log` |
| print vs web text | byte-identical (plain + layout) — re-verified after cascade fix | `scratch-fix-ru-fr-cascade/pdf-print.txt`, `pdf-web.txt` |
| P8 last baseline | 2547.28 (guide 2560) | measured on rendered print PDF |
| P8 / all-pages min font | 9.75 pt | measured on rendered print PDF |
| visual check, all 8 cards | viewed, no defects | `cards/*.png` |
| self-proofread round 1 | FINAL — 0 issues | `proofread-round1.md` |

Scratch dir:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-ru-fr-dec07/`
Revert-fix scratch dir (2026-12-07, FIX2 revert + full re-gate):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-ru-fr-p5title-dec07/`
Cascade-fix scratch dir (2026-12-08, palladium + P7 gloss + print slimming):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-ru-fr-cascade/`

## TO-FILL 10 items (core KIT §9, kept verbatim — fill on production day, never invent)

1. Grand Prix Final results, Chongqing, 10–13 Dec (P1 para 2; P4 closing).
2. First Channel Cup results, 9–13 Dec (P4 table: 3 match scores +
   «Итоги турнира»; P4 closing para).
3. KHL derby result «Динамо»–«Спартак», 15 Dec 19:30 (P4 closing para).
4. «Ёлки 13» first-week box office (P5 para 3; fill after 17 Dec).
5. Moscow weather forecast 14–20 Dec (P1 «ПОГОДА НА НЕДЕЛЕ?» box;
   check before printing).
6. «Щелкунчик» (Navka ice show) first-week reviews/box office
   (P3 para 2; fill after 17 Dec; added in core fix round).

Count check: 10 `[TO-FILL…]` occurrences in the print text layer
(9 lines in the sources; P4 closing para carries 2). Verified by
`gates.py` and `checks.py` (TOFILL == 10).

## Images (frozen from core; all public domain / CC0, Wikimedia Commons)

| File | Page | Subject | Source / licence |
|---|---|---|---|
| `assets/redsquare_snow.jpg` | P1 | Храм Василия Блаженного в снегу, Москва | Retired electrician — CC0 (Wikimedia Commons) |
| `assets/rink_bolotnaya.jpg` | P2 | Павильон катка на Болотной площади, Москва | Retired electrician — CC0 (Wikimedia Commons) |
| `assets/pushkin.jpg` | P7 | Александр Пушкин, портрет Ореста Кипренского, 1827 | Public domain (Wikimedia Commons) |
| `assets/morozko.jpg` | P8 (drawn — keys end y=2203, room below) | Морозко, Билибин, 1932 | Public domain (Wikimedia Commons) |
| `assets/lucerna-moth.svg` | masthead | Lucerna moth | house asset |

P3/P4/P5/P6 have no photos (text + boxes/tables/chart, as in W50 P3).

## Reproduce

```sh
# Build SVGs (scratch copy only; never run run.py in the edition dir):
cd <scratch>/build && TMPDIR=<scratch> <venv>/bin/python run.py
# Render (render lock + memory ≥500 MB):
cd <scratch>/build && <venv>/bin/python render.py
<venv>/bin/python tools/webpdf.py svg Lucerna-VOL8-ru-fr-web.pdf
# Text export + gates (no lock needed):
<venv>/bin/python ru_textmd.py . 2026-w51-ru-fr.text.md "VOL.8 · Russian text · French explanations"
<venv>/bin/python tools/p8.py compare --core-p8 <core>/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
<venv>/bin/python tools/occlusion_audit.py svg
<venv>/bin/python tools/boxtitle_check.py .
<venv>/bin/python tools/spill_sweep.py .
```

## Status

Built, rendered, all gates green. Cascade fix (palladium + P7 gloss) applied
2026-12-08, builder self-check written (NOT independent, NOT FINAL).
**No commit, no push.** Awaiting a fresh independent proofread (round 2) + insert.
