# WEEKLY KIT — 2026-w52-ko-nl (fan-out from core-ko, VOL.9), issue week 2026-12-21 – 2026-12-27

**Status:** round-2 independent proofread NOT FINAL (6 Dutch-layer groups);
all 6 fixed 2026-12-14, rebuilt, re-rendered, all gates green (see
`fix-round2.md`); **not final** — a fresh full independent proofreading
round follows (coordinator dispatches). No insert, no commit, no
push, no index.json change (per brief).

Fan-out of core-ko (FINAL; core four SHA recomputed before work and
matched dispatch exactly). Only the explanation layer is Dutch; all
Korean target content is byte-identical to the core except the three
sanctioned translation keys Q137–139 and the Q140 stem direction change.
Takeover note: the previous builder had finished the Dutch layer and
SVG build but was drained before rendering; its PDFs/KIT were still core
copies. This round re-proofread the full diff, fixed 7 finding groups
(see proofread-round1.md), rebuilt and rendered.

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green
  `#37402f`, olive `#46581f`, goose-yellow `#f6e08e`; Noto Serif/Sans
  CJK KR (Korean), Newsreader (Latin explanation layer,
  `_D5_READER = "latin"`); no SC face remains (0 Han ideographs).
- Masthead: `Lucerna` (UnifrakturMaguntia); badge line `TEKSTEN IN HET
  KOREAANS　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE
  LEZERS`; foot line `Lucerna　KOREAANS WEEKBLAD VOL.9　Teksten in het
  Koreaans　Uitleg in het Nederlands`; page line `Pagina {n} van 8`.
- 8-page ladder: P1 표지 A2 / P2 생활 A2 / P3 문화 A2→B1 / P4 스포츠 B1 /
  P5 청년 B1 / P6 깊이 읽기 B2 / P7 말 공부 A2·B1·B2 / P8 시험과 답.
- 150 exercises (P1 10, P2–P6 18 each, P7 12, P8 38); levels A2 50 /
  B1 73 / B2 27; numbering continuous 1–150, P8 answers from registry.
- Images: same 6 PD/CC0 files as core (see `assets/CREDITS.md`).
- Print PDF: CairoSVG render, slimmed (flate_to_jpeg q80 + font_dedup).
  Web PDF: `tools/webpdf.py`, slimmed (flate_to_jpeg q80), text layer
  byte-identical to print.

## Contents (same as core-ko; Dutch is the explanation layer only)

- **P1 표지 (A2)** — Christmas Friday + 3-day break; SBS Gayo Daejeon
  30th, first two nights (Dec 24–25, 44 acts, Kintex, six MCs); Dongji,
  flu flash; calendar, contents, word 「연휴」, briefs, quiz 7–10.
- **P2 생활 (A2)** — Dongji Dec 22 05:50, red-bean porridge; Gwanghwamun
  market, Cheonggyecheon lanterns, Hangang market; Seoul Plaza rink;
  cake/KTX booking; winter break differs by school.
- **P3 문화 (A2→B1)** — Year-end awards map (Dec 18 → 24·25 → 26 →
  29–31); two-night lineups; cinema holiday; winter festival 52 days;
  확인하세요 box with Dutch TO-FILL explanation.
- **P4 스포츠 (B1)** — Gwangju FC stay up (1–1, then 2–1 a.e.t., agg
  3-2, winner in first half of extra time); ski closures; Christmas
  pro games.
- **P5 청년 (B1)** — OTT Christmas releases, tvN drama Dec 26/27,
  season songs, winter break, six MCs (지수 first year-end festival).
- **P6 깊이 읽기 (B2)** — KDCA week-49 flu deep read + official chart
  (441 / 460 / 930 / 1,361 / 1,738); ILI rate per 1,000 outpatients.
- **P7 말 공부** — A2 weekday/date -에, B1 -부터 -까지, B2 처음으로/-이래;
  error clinic; pattern ~는 게 좋아요; reader letter (editorial example
  + Dutch disclosure); 8 quotes verbatim with Dutch translations.
- **P8 시험과 답 (38)** — timeline/general/reading/sentence-building/
  translation (Q137–139 Dutch keys; Q140 NL→KO) / matching / dialogue /
  writing (model 158 chars) + all 150 answers with Dutch notes.

## Translation scope

- Dutch: glosses (`Uitleg — ` prefix), exercise instruction glosslines,
  type names (invullen/meerkeuze/combineren/omzetten/Zinnen bouwen/
  juist of onjuist/gatentekst/Vertalen/Schrijven), box/band glosses,
  furniture, foot/page lines, P7 quote translations, disclosures,
  answer-key notes, ABSTRACT.txt. Dutch number format in notes
  (1.738, 54,1, 68,4%, 21.20 uur); 연휴 = aaneengesloten vrije dagen
  (three days, counted consistently), 공휴일 = wettelijke feestdag,
  처음으로 = voor het eerst, deadlines with uiterlijk, 연장 전반 =
  eerste helft verlenging.
- Korean (byte-identical to core): articles, headlines, stems, keys
  (except Q137–139), facts, captions/credits, P7 teaching paragraphs,
  example letter, model text, TO-FILL markers and surrounding wording.

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-nl`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ko-nl`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(atomic mkdir + owner.txt, MemAvailable ≥500MB gate, 0.05s tight poll,
release own lock only; round-2 fix claimed 2026-12-14T22:10:05Z at 882MB,
released 22:18:42Z).

```
python run.py                       # content*.py -> svg/, TOTAL 150, zero warnings
python dump_reg.py reg.json
python textmd.py . 2026-w52-ko-nl 2026-w52-ko-nl.text.md \
  "Lucerna Koreaans weekblad VOL.9 — 크리스마스 · 가요대전 · 동지"
sh <scratch>/render_all3.sh         # render.py + webpdf.py + flate q80 + font_dedup, lock-gated
python freeze.py diff --core-svg ../production/2026-w52/core-ko/svg \
  --edition-svg ../production/2026-w52/2026-w52-ko-nl/svg --json <scratch>/freeze-diff2.json
python p8.py compare --core-p8 <core>/svg/p8-siheom.svg \
  --edition-p8 <edition>/svg/p8-siheom.svg --total 150
python occlusion_audit.py <edition>/svg/ --core <core>/svg
python boxtitle_check.py <edition> --json-dir <scratch>
python spill_sweep.py <edition> --json-dir <scratch>
python check_core.py; python check_gloss.py   # in edition dir
```

## Measurements (2026-12-14, takeover build)

- Core (recomputed, matches dispatch): text 39,888 B
  `cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef`;
  print 725,160 B
  `13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958`;
  web 1,494,217 B
  `ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6`;
  ABSTRACT 320 B
  `491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1`.
- Edition print PDF (slimmed): 590,637 B (<1MB), sha256
  `811afadaa2422fa48faea1eca30735b59bde727e2dd5eab1a45acb37d50350e5`.
  Raw render 7,573,630 B → flate_to_jpeg q80 → font_dedup 590,637 B.
- Edition web PDF (slimmed q80): 1,180,309 B (<7MB), sha256
  `79fa96d965f9902d2f66b8a6f32704d6ce8d2433576924cee2e96341b5a8ea73`.
  Raw 2,023,586 B → flate_to_jpeg q80 1,180,309 B (q80 within gate;
  no q85 needed).
- pdftotext print = web byte-identical, 53,208 B (>0); raw vs slimmed
  text byte-identical for both. Raster mean-abs diff raw vs slimmed at
  100dpi: print max 0.000083, web max 0.000278 (both ≤0.0005).
- text.md: 40,851 B, 560 items, pages 1–8, sha256
  `c41861d01fc401b1d4566e531cd7b4d2c7f28da64897d9e459c430f27d4de4ab`.
  0 Han, 0 U+FFFD, 7 TO-FILL markers.
- ABSTRACT.txt: 536 B, Dutch single line, no ASCII double quotes,
  sha256 `d01588fe9762d76cfe94480bf703415397cb694512aa1ac3119c325aa45841f1`.
- Registry: TOTAL 150; A2 50 / B1 73 / B2 27; by page
  10/18/18/18/18/18/12/38; by type invullen 48, meerkeuze 52,
  combineren 16, gatentekst 13, Zinnen bouwen 8, omzetten 4, juist of
  onjuist 4, Vertalen 4, Schrijven 1; model 158 chars.
- Flow ends: P1 headline 1765/1828, weekend 2246/2290, quiz 2491/2540;
  P2 feature 1434/1540, ex 2309/2580; P3 feature 1254/1560, ex
  2234/2580; P4 feature 957/1180, ex 2053/2580; P5 feature 1023/1560,
  ex 2460/2580; P6 feature 1024/1180, ex 2312/2580; P7 a2 1023, b1
  1056, b2 1056 (bottom 1560), col3 1745.8, teaser 2487.8; P8 ex
  561/1252, keys 2471/2540. Zero FLOW OVERFLOW / HEAD TOO WIDE.
- P8 last answer baseline 2455.22 (SVG px; footer rule 2580); P8 answer
  min font 9.98pt (floor 9.75pt); page minima p1 11.25, p2–p4/p7
  11.62, p5–p6 12.75 (PyMuPDF, slimmed print PDF).
- Fonts (pdffonts, print): Newsreader, Noto Serif/Sans CJK KR,
  UnifrakturMaguntia only — KR face for Hangul, no SC face, no tofu.

## Gate results (final build)

- `run.py`: rc 0, zero warnings, TOTAL 150.
- `freeze.py diff`: added CJK = 90 chars (P7 15, P8 75), all Hangul
  quoted inside Dutch notes (names, -부터/-까지, 받침, 연휴); no Han —
  adjudicated legitimate for a Korean-target edition.
- `p8.py compare`: **CLEAN** 150/150 noted both sides (missing=[],
  extra=0, keydiff=[137, 138, 139] — translation keys).
- `occlusion_audit.py`: **0 flags** (selftest fired); NEW vs core 0.
- `boxtitle_check.py`: 102 titles, **0 DEFECT / 0 OBSERVE / 0 marginal**.
- `spill_sweep.py`: 52 boxes, **0 SPILL** (368 OBSERVE).
- `check_core.py`: gloss fails **0**; P7 quotes **8/8 verbatim**;
  orphan 0; dates verified (Dec 21 Mon … Dec 27 Sun, Dec 9 Wed,
  Dec 12 Sat, Dec 11 Fri, Dec 18 Fri, Dec 31 Thu, Jan 1 Fri).
- `check_gloss.py`: 3 misses (-부터/-까지/-이래 hyphen headwords) —
  false positives, words occur attached in prose.
- Hangul–Latin junctions: kern scan's 5 "negative" gaps are
  cross-column same-baseline artefacts (next column's Uitleg/Lucerna);
  all 8 cards viewed — no abutment, overlap, truncation, wrong image
  or footer intrusion; TO-FILL markers sit cleanly in flow.
- Leakage: Han 0 in source/text.md/PDF text; TO-FILL exactly 7.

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

1. **Q140 is an NL→KO exercise** ('Vrijdag tot en met zondag: drie
   aaneengesloten vrije dagen. → ___', key Korean). Q137–139 are KO→NL
   with Dutch keys. Parallel to ko-en; deliberate, flagged for record.
2. Render-lock contention: ~1h50m tight polling before claim; no stale
   lock touched, all holders live.

## Files

- `2026-w52-ko-nl.text.md` (40,851 B, 560 items)
- `Lucerna-VOL9.pdf` (slimmed print, 590,637 B)
- `Lucerna-VOL9-web.pdf` (slimmed web q80, 1,180,309 B)
- `ABSTRACT.txt` (536 B), `WEEKLY-KIT.md`, `SYNC-LOG.md`,
  `proofread-round1.md`, `proofread-round2-independent.md`,
  `fix-round2.md`, content*.py + bslib4/svglib, assets/, svg/,
  cards/ (8), reg.json
