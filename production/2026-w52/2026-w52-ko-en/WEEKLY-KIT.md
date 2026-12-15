# WEEKLY KIT — 2026-w52-ko-en (fan-out from core-ko, VOL.9), issue week 2026-12-21 – 2026-12-27

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`); independent round 2 NOT FINAL (F1: Q74/Q112
answer notes mistranslated 처음 as sequence "first"); F1 fixed 2026-12-14
(see `FIX-LOG.md`), rebuilt/re-rendered, gates re-run green; **not final** —
a fresh full independent proofreading round follows. No insert, no commit,
no push, no index.json change (per brief).

Fan-out of core-ko (round-3 FINAL, 2026-12-14; core four SHA recomputed
before work and matched dispatch/KIT exactly). Only the explanation layer
was translated to English; all Korean target content (articles, headlines,
stems, keys, facts, captions, model text, TO-FILL markers) is byte-identical
to the core except the three sanctioned translation keys Q137–139 and the
Q140 stem direction change. Reference edition: 2026-w51-ko-en KIT
(Build/repro + Measurements followed).

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`,
  olive `#46581f`, goose-yellow `#f6e08e`; Noto Serif/Sans CJK KR (Korean),
  Newsreader (Latin explanation layer, `_D5_READER = "latin"`); no SC face
  remains (0 Han ideographs on reader surfaces).
- Masthead: `Lucerna` (UnifrakturMaguntia). Foot line:
  `Lucerna　KOREAN WEEKLY VOL.9　Korean text　English explanations`;
  page line: `Page {n} of 8`.
- 8-page ladder: P1 표지 A2 / P2 생활 A2 / P3 문화 A2→B1 / P4 스포츠 B1 /
  P5 청년 B1 / P6 깊이 읽기 B2 / P7 말 공부 A2·B1·B2 / P8 시험과 답.
- 150 exercises (P1 10, P2–P6 18 each, P7 12, P8 38); levels A2 50 /
  B1 73 / B2 27; numbering continuous 1–150, P8 answers from the registry.
  P8 writing key prints as `150. ✓ …` by design.
- Images: same 6 PD/CC0 files as core (see `assets/CREDITS.md`).
- Print PDF: CairoSVG render, slimmed (flate_to_jpeg q80 + font_dedup).
  Web PDF: `tools/webpdf.py`, slimmed (flate_to_jpeg q80), text layer
  byte-identical to print.

## Contents (same as core-ko; English is the explanation layer only)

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
  + disclosure); 8 quotes verbatim with English translations; VOL.10 teaser.
- **P8 시험과 답 (38)** — timeline/general/reading/sentence-building/
  translation (Q137–139 English keys; Q140 EN→KO) / matching / dialogue /
  writing (model 158 chars) + all 150 answers with English notes.

## Translation scope

- English: glosses (`Note — ` prefix), exercise instructions and glosslines,
  type names, box-title and band glosses, furniture, foot/page lines,
  P7 quote translations, error-clinic and pattern notes, reader-letter
  disclosures, And-you prompts, answer-key notes, ABSTRACT.txt.
- Korean (byte-identical to core): articles, headlines, stems, keys
  (except Q137–139), facts, captions and credits, P7 teaching paragraphs,
  example letter, model text, TO-FILL markers and surrounding wording,
  section heads, box titles' Korean part.
- Map: 265 entries / 499 literal replacements, count-verified two-phase
  (`scratch-fanout-ko-en/map.json` + `apply_map.py`), plus 3 self-proofread
  fixes (see `proofread-round1.md`).

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-en`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ko-en`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(atomic mkdir + owner.txt, MemAvailable ≥500MB gate, release own lock only;
1s foreground poll after a 20-min 5s-poll timeout under high concurrency).

```
python run.py                       # content*.py -> svg/, TOTAL 150, zero warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2026-w52-ko-en 2026-w52-ko-en.text.md \
  "Lucerna Korean Weekly VOL.9 — Christmas · Gayo Daejeon · Dongji"
sh <scratch>/render_driver.sh       # render.py (cards + print-raw) + webpdf.py (web-raw), lock-gated
python tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
python tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL9.pdf
python tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf Lucerna-VOL9-web.pdf
# gates (from weekly-git/tools/)
python freeze.py baseline --build ../production/2026-w52/core-ko \
  --core-svg ../production/2026-w52/core-ko/svg --out <scratch>/freeze-base
python freeze.py diff --core-svg ../production/2026-w52/core-ko/svg \
  --edition-svg ../production/2026-w52/2026-w52-ko-en/svg --json <scratch>/freeze-diff.json
python p8.py extract --p8 <edition>/svg/p8-siheom.svg --total 150
python p8.py compare --core-p8 <core>/svg/p8-siheom.svg \
  --edition-p8 <edition>/svg/p8-siheom.svg --total 150
python occlusion_audit.py <edition>/svg/ --core <core>/svg
python boxtitle_check.py <edition> --json-dir <scratch>
python spill_sweep.py <edition> --json-dir <scratch>
python check_core.py; python check_gloss.py   # in edition dir
```

## Measurements (2026-12-14, final build 2)

- Core (recomputed, matches dispatch): text 39,888 B
  `cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef`;
  print 725,160 B
  `13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958`;
  web 1,494,217 B
  `ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6`;
  ABSTRACT 320 B
  `491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1`.
- Edition print PDF (slimmed, post-F1 fix): 585,368 B (<1MB),
  sha256 `c18514d550b819ab30dcdf348638e85e01422656209d352c0c74138dd45966b2`.
  Raw render 7,568,641 B → flate_to_jpeg q80 → font_dedup 585,368 B.
- Edition web PDF (slimmed, post-F1 fix): 1,175,204 B (<7MB),
  sha256 `b93e5781f0334f4233e41cfac163376cc766bb7aed757910b76af225383b396f`.
  Raw 2,018,481 B → flate_to_jpeg q80 1,175,204 B.
- pdftotext print = web byte-identical, 51,915 B (>0, post-fix); raw vs slimmed text
  byte-identical for both. Raster mean-abs diff raw vs slimmed at 100dpi:
  print max 0.000083, web max 0.000278 (both ≤0.0005).
- text.md: 40,404 B, 1,135 lines, 558 items, pages 1–8,
  sha256 `c93907dbe8cab98a316fa98f005cf173bc786be12026e102cb6e9a94d3406d58`.
  0 Han ideographs, 0 U+FFFD, 7 TO-FILL markers.
- ABSTRACT.txt: 389 B, English single line, no ASCII double quotes,
  sha256 `2848959ad46f0ec538e58960217579f95d71b367c0c78e8b0cfacb3e4fd78aef`.
- Registry: TOTAL 150; A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38;
  by type Sentence completion 48, Multiple choice 52, Vocabulary matching 16,
  Cloze choice 13, Sentence building 8, Sentence transformation 4,
  True or false 4, Translation 4, Writing 1; model 158 chars.
- Flow ends (build 2): P1 headline 1765/1828, weekend 2246/2290, quiz
  2491/2540; P2 feature 1404/1540, ex 2309/2580; P3 feature 1178/1560,
  ex 2234/2580; P4 feature 957/1180, ex 2053/2580; P5 feature 1023/1560,
  ex 2460/2580; P6 feature 1024/1180, ex 2312/2580; P7 a2 1023, b1 1056,
  b2 1056 (bottom 1560), col3 1774.8, teaser 2516.8; P8 ex 531/1252.
  Zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- P8 last answer baseline: 2530.35 (SVG px; footer rule 2580, 49.65 clear).
  P8 answer min font 9.98pt (floor 9.75pt); whole-doc min 9.98pt (P8);
  p1–p4/p7 11.62, p5–p6 12.75 (PyMuPDF, slimmed print PDF).
- Fonts (pdffonts, print): Newsreader, Noto Serif/Sans CJK KR,
  UnifrakturMaguntia only — no SC face, no tofu. D2 boundaries checked in
  cards + pdftotext (`'Christmas Tree'는`, `'Christmas Recipe'와`,
  `(DDP)의` — spaces intact, no abutment).

## Gate results (final build)

- `run.py`: rc 0, zero warnings, TOTAL 150.
- `freeze.py baseline`: **8/8** byte-identical; shipped core SVGs unchanged.
- `freeze.py diff`: added CJK = 11 chars, all on P7, Korean words quoted
  inside English notes (사흘/연휴, 동안, ~는 게 좋아요) — adjudicated
  legitimate; every added Hangul run occurs in core source or map values;
  added Latin strings 495, all map values / re-wraps / composed answer
  lines (2 are `{NCHARS}` f-string compositions). Full adjudication:
  `<scratch>/freeze-adjudication.txt`.
- `p8.py extract`: noted set **150/150**. `compare`: **CLEAN**
  (missing=[], extra=0, keydiff=[137, 138, 139] — translation keys).
- `occlusion_audit.py`: **0 flags** (selftest fired); NEW vs core 0.
- `boxtitle_check.py`: 102 titles, **0 DEFECT / 0 OBSERVE / 0 marginal**.
- `spill_sweep.py`: 52 boxes, **0 SPILL** (374 OBSERVE).
- `check_core.py`: gloss fails **0**; P7 quotes **8/8 verbatim**; orphan 0;
  dates verified (Dec 21 Mon … Dec 27 Sun, Dec 9 Wed, Dec 12 Sat,
  Dec 11 Fri, Dec 18 Fri, Dec 31 Thu, Jan 1 Fri; `date -d` Asia/Seoul).
- `check_gloss.py`: 3 misses (-부터/-까지/-이래 hyphen headwords) — same
  false positives as core (core total 11); the words occur attached in prose.
- Three-way keys: registry vs core printed keys differ only at 137–139
  (translation) and 150 (✓ by design); edition printed keys = registry
  except 150. Q76 key = 6 (episode 7 on Dec 26) confirmed on card + PDF.
- Leakage scan: 0 hits for 译注 / VOL.8 / 2026-w51 / ko-zh-cn / TODO /
  FIXME in print text and text.md; Han ideographs 0; TO-FILL exactly 7.
- Visual: all 8 cards viewed — no overflow, overlap, truncation, wrong
  image, or footer intrusion; TO-FILL markers sit cleanly in flow.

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

1. **Q140 is now an EN→KO exercise** ('From Friday to Sunday is a
   three-day break. → ___', key Korean). Q137–139 are KO→EN with English
   keys. Parallel to W51 ko-en; deliberate, flagged for the record.
2. **Render-lock contention (process):** first re-render waited 20 min at
   5s poll and timed out; 1s foreground poll claimed in 69s. No stale lock
   was touched; all holders were live.

## Files

- `2026-w52-ko-en.text.md` (40,404 B, 558 items)
- `Lucerna-VOL9.pdf` (slimmed print, 585,368 B)
- `Lucerna-VOL9-web.pdf` (slimmed web, 1,175,204 B)
- `ABSTRACT.txt` (English, 389 B)
- `WEEKLY-KIT.md` (this file), `SYNC-LOG.md`, `proofread-round1.md`,
  `proofread-round2-independent.md`, `FIX-LOG.md` (F1 fix, 2026-12-14)
- `svg/` (8), `cards/` (8 PNGs), `content*.py`, `bslib4.py`, `svglib.py`,
  `run.py`, `render.py`, `dump_reg.py`, `textmd.py`, `check_core.py`,
  `check_gloss.py`, `assets/`
- Scratch: `scratch-fanout-ko-en/` — map.json (265 entries), apply/build/
  render/gate logs, freeze/p8/occlusion/boxtitle/spill outputs, raw renders,
  core-copies/ (core text.md, proofreads, FIX-LOG moved out of edition dir).
