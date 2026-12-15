# WEEKLY KIT — 2026-w52-ko-ru (fan-out from core-ko, VOL.9), issue week 2026-12-21 – 2026-12-27

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`); **not final** — a fresh full independent
proofreading round follows.
Round-2 independent proofread (`proofread-round2-independent.md`, NOT FINAL,
8 groups) fixed 2026-12-14 — see `FIX-LOG.md`; re-rendered, all gates re-run
green. Round-3 independent proofread (`PROOFREAD-R3.md`, NOT FINAL, 6 groups)
fixed 2026-12-14 — see `FIX-LOG.md`; re-rendered, all gates re-run green;
**not final** — a fresh full independent proofreading round follows. No insert, no commit, no push, no index.json
change (per brief). Takeover build 2026-12-14: predecessor had translated
the explanation layer and run gates; this round self-proofread the Russian,
applied small fixes, rebuilt, rendered under the render lock, re-ran gates.

Fan-out of core-ko (FINAL; core four SHA recomputed and matched dispatch
exactly, see Measurements). Only the explanation layer is Russian; all
Korean target content (articles, headlines, stems, keys, facts, captions,
model text, TO-FILL markers) is byte-identical to the core except the three
sanctioned translation keys Q137–139 and the Q140 stem direction change
(RU→KO).

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`,
  olive `#46581f`, goose-yellow `#f6e08e`; Noto Serif/Sans CJK KR (Korean),
  Noto Sans (Cyrillic + Latin explanation layer, `_D5_READER = "ru"` in
  svglib.py), Newsreader, UnifrakturMaguntia; no SC face remains
  (0 Han ideographs on reader surfaces).
- Masthead: `Lucerna`. Foot line:
  `Lucerna　КОРЕЙСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.9　Корейский текст　Пояснения на русском`;
  page line: `Страница {n} из 8`.
- 8-page ladder: P1 표지 A2 / P2 생활 A2 / P3 문화 A2→B1 / P4 스포츠 B1 /
  P5 청년 B1 / P6 깊이 읽기 B2 / P7 말 공부 A2·B1·B2 / P8 시험과 답.
- 150 exercises (P1 10, P2–P6 18 each, P7 12, P8 38); levels A2 50 /
  B1 73 / B2 27; numbering continuous 1–150, P8 answers from the registry.
  P8 writing key prints as `150. ✓ …` by design.
- Images: same 6 PD/CC0 files as core (see `assets/CREDITS.md`).
- Print PDF: CairoSVG render, slimmed (flate_to_jpeg q80 + font_dedup).
  Web PDF: `tools/webpdf.py`, slimmed (flate_to_jpeg q80), text layer
  byte-identical to print.

## Contents (same as core-ko; Russian is the explanation layer only)

- **P1 표지 (A2)** — Christmas Friday + 3-day break; SBS Gayo Daejeon 30th,
  first two nights (Dec 24–25, 44 acts, Kintex, six MCs); Dongji, flu flash;
  calendar, contents, word 「연휴」, briefs, lightning quiz 7–10.
- **P2 생활 (A2)** — Dongji Dec 22 05:50, red-bean porridge; Gwanghwamun
  market, Cheonggyecheon lanterns, Hangang market; Seoul Plaza rink;
  cake/KTX booking; winter break differs by school.
- **P3 문화 (A2→B1)** — Year-end awards map (Dec 18 → 24·25 → 26 → 29–31);
  two-night lineups by generation; cinema holiday; winter festival 52 days.
- **P4 스포츠 (B1)** — Gwangju FC stay up (1–1, then 2–1 a.e.t., agg 3–2);
  ski resorts' warm-December temporary closures; Christmas-day pro games.
- **P5 청년 (B1)** — OTT Christmas releases, tvN drama Dec 26/27, season
  songs, winter break, six MCs.
- **P6 깊이 읽기 (B2)** — KDCA week-49 flu deep read + official bar chart
  (441 / 460 / 930 / 1,361 / 1,738); chart note states official data.
- **P7 말 공부** — A2 weekday/date -에, B1 -부터 -까지, B2 처음으로/-이래;
  error clinic; pattern ~는 게 좋아요; readers' letters (editorial example
  + disclosure); 8 quotes verbatim with Russian translations; VOL.10 teaser.
- **P8 시험과 답 (38)** — timeline/general/reading/sentence-building/
  translation (Q137–139 Russian keys; Q140 RU→KO) / matching / dialogue /
  writing (model 158 chars) + all 150 answers with Russian notes.

## Translation scope

- Russian: glosses (`Пояснение — ` prefix), exercise instructions and type
  names, box-title and band glosses, furniture, foot/page lines, P7 quote
  translations, error-clinic and pattern notes, reader-letter disclosures,
  And-you prompts, answer-key notes, ABSTRACT.txt.
- Korean (byte-identical to core): articles, headlines, stems, keys
  (except Q137–139), facts, captions and credits, P7 teaching paragraphs,
  example letter, model text, TO-FILL markers and surrounding wording,
  section heads, box titles' Korean part.
- Map: 240 entries, count-verified two-phase
  (`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ko-ru/map.json`
  + `apply_map.py`), plus predecessor fixes fix1–fix5 and takeover
  self-proofread fixes fix6–fix7 (same scratch).
- Russian number style in notes/ABSTRACT: NBSP thousands (1 738), decimal
  comma (54,1; 68,4%). Korean core numerals unchanged.

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-ru`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ko-ru`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(atomic mkdir + owner.txt, MemAvailable ≥500MB gate, release own lock only;
tight foreground poll — final render claimed after 17,034 waits at
MemAvailable 1,586MB).

```
python run.py                       # content*.py -> svg/, TOTAL 150, zero warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2026-w52-ko-ru 2026-w52-ko-ru.text.md \
  "Lucerna Корейский еженедельник VOL.9 — 크리스마스 · 가요대전 · 동지"
python <scratch>/render_claim.py    # lock-gated: render.py + webpdf.py + slimming
python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
python /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL9.pdf
python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf Lucerna-VOL9-web.pdf
# gates
python /home/hatch/workspace/weekly-git/tools/freeze.py baseline --build /home/hatch/workspace/weekly-git/production/2026-w52/core-ko \
  --core-svg /home/hatch/workspace/weekly-git/production/2026-w52/core-ko/svg --out <scratch>/freeze-baseline
python /home/hatch/workspace/weekly-git/tools/freeze.py diff --core-svg /home/hatch/workspace/weekly-git/production/2026-w52/core-ko/svg \
  --edition-svg /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-ru/svg --json <scratch>/freeze-diff2.json
python /home/hatch/workspace/weekly-git/tools/p8.py compare --core-p8 /home/hatch/workspace/weekly-git/production/2026-w52/core-ko/svg/p8-siheom.svg \
  --edition-p8 /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-ru/svg/p8-siheom.svg --total 150
python /home/hatch/workspace/weekly-git/tools/occlusion_audit.py /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-ru/svg  # real audit (selftest runs first inside)
python /home/hatch/workspace/weekly-git/tools/boxtitle_check.py /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-ru
python /home/hatch/workspace/weekly-git/tools/spill_sweep.py /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-ru
python check_core.py; python check_gloss.py   # in edition dir
```

## Measurements (2026-12-14, round-3 fix build; see FIX-LOG.md)

- Core (recomputed, matches dispatch): text 39,888 B
  `cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef`;
  print 725,160 B
  `13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958`;
  web 1,494,217 B
  `ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6`;
  ABSTRACT 320 B
  `491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1`.
- Edition print PDF (slimmed): 768,525 B (<1MB),
  sha256 `ff9238994942fac9fc74b4da0453d3f1fdc8c8b3eec994cc3d9002c6eb4c74e9`.
  Raw render 7,771,212 B → flate_to_jpeg q80 6,663,468 B → font_dedup 768,525 B.
- Edition web PDF (slimmed q80): 1,373,311 B (<7MB),
  sha256 `7d4a4b03776b32a19877c8f9ef00f3ff23a3b59dc311a0f6b028f54fbf2ddcf8`.
  Raw 2,216,588 B → flate_to_jpeg q80 1,373,311 B.
- pdftotext print = web byte-identical, 59,468 B (>0); raw vs slimmed text
  byte-identical for both. Raster mean-abs diff raw vs slimmed at 100dpi:
  print max 0.000083, web max 0.000278 (both ≤0.0005).
- text.md: 42,859 B, 1,139 lines, pages 1–8,
  sha256 `697ee9ebad59eb45040503d6b31169f7b2756392005b8617f45f4c1f60c3e7ce`.
  0 Han ideographs, 0 U+FFFD, 7 TO-FILL markers.
- ABSTRACT.txt: 836 B, Russian single line, no ASCII double quotes,
  sha256 `cae2b9ecb211a3f19ea12c1dab71776282905d39c2662fc6557837accf1e9dc7`.
- Registry: TOTAL 150; A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38;
  by type Дополнить 48, Выбор 52, Сопоставьте 16, Пропуски 13, Составьте 8,
  Преобразуйте 4, Верно/неверно 4, Переведите 4, Напишите 1; model 158 chars.
- Flow ends (final build): P1 headline 1765/1828, weekend 2246/2290, quiz
  2491/2540; P2 feature 1442/1540, ex 2309/2580; P3 feature 1254/1560,
  ex 2234/2580; P4 feature 957/1180, ex 2053/2580; P5 feature 1023/1560,
  ex 2430/2580; P6 feature 1062/1180, ex 2194/2580; P7 a2 1023, b1 1056,
  b2 1056 (bottom 1560), col3 1801.3, teaser 2543.3; P8 ex 531/1252,
  keys end y=2531 (bottom 2540).
  Zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- P8 answer min font 9.98pt (floor 9.75pt); page minima p1 11.25,
  p2–p4/p7 11.62, p5–p6 12.75 (PyMuPDF, slimmed print PDF).
- Fonts (pdffonts, print): Noto Sans (Cyrillic/Latin), Noto Serif/Sans CJK KR,
  Newsreader, UnifrakturMaguntia only — no SC face, no tofu. Web same
  families Lucerna-renamed.
- Script-junction gap scan (print PDF): 100 letter junctions, 14 gap<1pt,
  3 negative (−0.39…−0.19pt), all core-inherited Latin–Hangul
  (광주FC가 / K리그1; core itself has 4 negative, edition 3);
  no Cyrillic junction negative.

## Gate results (final build)

- `run.py`: rc 0, zero warnings, TOTAL 150.
- `freeze.py baseline`: **8/8** byte-identical; shipped core SVGs unchanged.
- `freeze.py diff`: added CJK = 59 chars (P7 15 + P8 44), all Korean words
  quoted inside Russian notes (받침, 사흘/연휴, 동안, verb forms 이기다/넣다/
  열다/남다, match headwords) — adjudicated legitimate; P1–P6 added CJK = 0.
- `p8.py compare`: **CLEAN** — core 150 noted, edition 150 noted,
  missing=[], extra=0, keydiff=[137, 138, 139] (translation keys).
  Noted set equal 150/150.
- `occlusion_audit.py <svg>` (real audit; selftest inside): **0 flags**.
- `boxtitle_check.py`: 102 titles, **0 DEFECT / 0 OBSERVE / 0 marginal**.
- `spill_sweep.py`: 52 boxes, **0 SPILL** (373 OBSERVE).
- `check_core.py`: gloss fails **0**; P7 quotes **8/8 verbatim**; orphan 0;
  dates verified (Dec 21 Mon … Dec 27 Sun, Dec 9 Wed, Dec 12 Sat,
  Dec 11 Fri, Dec 18 Fri, Dec 31 Thu, Jan 1 Fri).
- `check_gloss.py`: 11 misses, all exercise-instruction/grammar-form
  headwords — same false positives as core.
- Leakage scan: 0 hits for 译注 / VOL.8 / 2026-w51 / ko-zh-cn / TODO /
  FIXME in print text; Han ideographs 0; TO-FILL exactly 7.
- Visual: all 8 cards viewed — no overflow, overlap, truncation, wrong
  image, or footer intrusion; TO-FILL markers sit cleanly in flow.
  One defect found and fixed in self-proofread: P8 F-section Russian
  instruction overlapped the H column; shortened to «Соедините пары»,
  rebuilt, re-rendered, card re-viewed clean.

## TO-FILL (carried from core, 7 markers / 6 items, wording unchanged)

1. Gayo Daejeon stage results + broadcast times — P3 rail
   `[TO-FILL 2026-12-25]`.
2. KDCA week-50 flu numbers — P6 `[TO-FILL 2026-12-18]`.
3. Christmas-day V리그/KBL matchups and times — P4 `[TO-FILL 2026-12-25]`.
4. Ski temporary-closure reopening dates — P4 `[TO-FILL 2026-12-20]`.
5. KBS 연예대상 MCs (reported) — P3 `[TO-FILL 2026-12-26]`.
6. Film/OTT release confirmations — P3 `[TO-FILL 2026-12-25]` +
   P5 `[TO-FILL 2026-12-25]`.

## Items needing a coordinator decision

1. **Q140 is now an RU→KO exercise** («Пятница–воскресенье: три дня
   выходных. → ___», key Korean). Q137–139 are KO→RU with Russian keys.
   Deliberate, flagged for the record.

## Files

- `2026-w52-ko-ru.text.md` (42,859 B)
- `Lucerna-VOL9.pdf` (slimmed print, 768,525 B)
- `Lucerna-VOL9-web.pdf` (slimmed web q80, 1,373,311 B)
- `ABSTRACT.txt` (Russian, 836 B)
- `WEEKLY-KIT.md` (this file), `SYNC-LOG.md`, `proofread-round1.md`
- `svg/` (8), `cards/` (8 PNGs), `content*.py`, `bslib4.py`, `svglib.py`,
  `run.py`, `render.py`, `dump_reg.py`, `textmd.py`, `check_core.py`,
  `check_gloss.py`, `assets/`
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ko-ru/`
  — map.json (240 entries), apply/fix scripts, build/render/gate logs,
  freeze/p8/occlusion/boxtitle/spill outputs, reg.json,
  core-copies/ (core text.md, core proofreads, core FIX-LOG moved out of
  the edition dir). Raw render PDFs deleted after measurement.
