# WEEKLY KIT — 2026-w52-ko-it (fan-out from core-ko, VOL.9), issue week 2026-12-21 – 2026-12-27

## Spec

- Target ko, reader native it (explanations Italian), VOL.9, 8 pages.
  Korean core frozen byte-for-byte; only the explanation layer translated.
- Exercises 150 (P1 10, P2–P6 18 each, P7 12, P8 38); levels
  A2 50 / B1 73 / B2 27; numbering continuous 1–150; P8 answers grouped
  by page, one Italian note each.
- Pairing badge in footer on every page: 「Lucerna　Settimanale coreano
  VOL.9　LUCERNA KOREAN WEEKLY　Testi in coreano　Spiegazioni in
  italiano」 + 「Pagina n di 8」. Korean masthead kept from core.
- CJK font layering: Hangul in Noto Serif/Sans CJK KR faces, Italian in
  Newsreader (`_D5_READER = "latin"` in svglib.py). pdffonts (print and
  web): Newsreader, Noto Serif/Sans CJK KR, UnifrakturMaguntia only —
  no SC face, no tofu. D2 tail-space fix inherited from core svglib;
  junction scan below.

## Contents (same as core-ko; Italian is the explanation layer only)

P1 Christmas Friday + SBS Gayo Daejeon 30th, first two nights / P2
Dongji, markets, rink / P3 year-end awards map, cinema / P4 Gwangju FC
survival, ski / P5 OTT, season songs / P6 KDCA flu week 49 deep read +
official chart / P7 -에, -부터 -까지, 처음으로/-이래, error clinic,
8 verbatim quotes with Italian translations / P8 test + all 150 answers.

## Translation scope

- Map: 250 entries (scratch `map.json` + `apply_map.py`, count-verified
  two-phase) covering furniture, glosses, instructions, exercise type
  names, answer notes, P7 quote translations, disclosures, et-vous
  lines. ABSTRACT rewritten in Italian. Fix rounds in FIX-LOG.md.
- Korean quoted inside Italian notes stays in Hangul original form
  (e.g. «사흘 연휴», «동안», 아이데일, 지수, 안유진, 하은,
  천천히 강렬하게, 에밀리, 파리에 가다, 기프트); no romanization
  invented. 처음/처음으로 = per la prima volta; entro includes the day.
- Q137–139 keys Italian (translation into Italian, full sentences);
  Q140 stem Italian, key Korean.

## Build / repro commands

Python: /home/hatch/workspace/weekly-git/tools/venv/bin/python
(render steps under tools/render.lock.d claim + available ≥500MB).

    cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-it
    python run.py                      # content*.py -> svg/, TOTAL 150
    python textmd.py . 2026-w52-ko-it 2026-w52-ko-it.text.md "Lucerna Settimanale coreano VOL.9 — Natale · Gayo Daejeon · Dongji"
    python render.py                   # cards/ + Lucerna-VOL9.pdf (raw)
    python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
    python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 Lucerna-VOL9.pdf <print-jpeg.pdf>
    python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-jpeg.pdf> Lucerna-VOL9.pdf
    python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw.pdf> Lucerna-VOL9-web.pdf

# gates (from weekly-git/tools/)
    python freeze.py baseline --build ../core-ko --core-svg ../core-ko/svg --out <scratch>
    python freeze.py diff --core-svg ../core-ko/svg --edition-svg svg
    python p8.py compare --core-dir ../core-ko --edition-dir . --target ko --total 150
    python occlusion_audit.py svg
    python boxtitle_check.py .
    python spill_sweep.py .
    python check_core.py ; python check_gloss.py

## Measurements (2026-12-14, after round-2 fix build)

- Core (recomputed personally, matches dispatch): text 39,888 B
  `cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef`;
  print 725,160 B
  `13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958`;
  web 1,494,217 B
  `ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6`;
  ABSTRACT 320 B
  `491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1`.
- Edition print PDF (slimmed): 587,886 B (<1MB),
  sha256 `9bdb15834daad05e01740d165a103c8a73f522238c42cf2eac958c111877ede6`.
  Raw render 7,598,366 B → flate_to_jpeg q80 → font_dedup 587,886 B.
- Edition web PDF (slimmed): 1,194,128 B (<7MB),
  sha256 `69a49f26921b92edab49de850e2bff9559b39a2452050f44135b114053acf2ed`.
  Raw 2,037,405 B → flate_to_jpeg q80 1,194,128 B.
- pdftotext print = web byte-identical, 53,246 B (>0); raw vs slimmed
  text byte-identical for both. Raster mean-abs diff raw vs slimmed at
  100dpi: print max 0.000083, web max 0.000278 (both ≤0.0005, q80
  stands, no q85 needed).
- text.md: 40,929 B, 558 items, pages 1–8,
  sha256 `69a96ab1145bf564921e60578ba8364862e5e4426c80c9da968c9f8706b1a4ce`.
  0 Han ideographs, 0 U+FFFD, 7 TO-FILL markers.
- ABSTRACT.txt: 494 B, Italian single line, no ASCII double quotes,
  sha256 `848a370497f240e3c111ab3aa53d543ad34d769081843d48dfd71ebe21e0f9a7`.
- Registry: TOTAL 150; A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38;
  by type Completa la frase 48, Scelta multipla 52, Abbina le parole 16,
  Completa e scegli 13, Costruisci la frase 8, Riformula la frase 4,
  Vero o falso 4, Traduci 4, Produzione scritta 1; model 158 chars.
- Flow ends (final build): P1 headline 1765/1828, weekend 2246/2290,
  quiz 2491/2540; P2 feature 1404/1540, ex 2309/2580; P3 feature
  1216/1560, ex 2234/2580; P4 feature 957/1180, ex 2053/2580; P5
  feature 1023/1560, ex 2430/2580; P6 feature 1062/1180, ex 2194/2580;
  P7 a2 1023, b1 1056, b2 1056 (bottom 1560), col3 1745.8, teaser
  2487.8; P8 ex 531/1252, keys 2471/2540. Zero FLOW OVERFLOW /
  HEAD TOO WIDE / BOX TITLE TOO WIDE.
- P8 answer minimum font 9.975pt (floor 9.75pt); whole-doc min 9.975pt
  (P8); p1–p4/p7 11.625, p5–p6 12.75 (PyMuPDF, slimmed print PDF).
  P8 last answer baseline 1898.98pt of 2025pt page (footer below,
  measured on slimmed print PDF).
- Render lock claimed after tight polling (attempt 17345, 0.05s poll),
  available 1,370MB at claim; only own lock released.

## Gate results (final build)

- `run.py`: rc 0, zero warnings, TOTAL 150.
- `freeze.py baseline`: **8/8** byte-identical; shipped core SVGs
  unchanged (re-hashed).
- `freeze.py diff`: added CJK = 75 chars (P7 11, P8 64), all Hangul
  quoted inside Italian notes/clinic or gloss headwords split into
  their own runs (사흘 연휴, 동안, ~는 게 좋아요, 은/을, 아이데일,
  지수, 안유진, 하은, 천천히 강렬하게, 에밀리, 파리에 가다, 기프트,
  -부터/-까지) — adjudicated legitimate, no new Korean prose, added
  Han = 0; added Latin strings 466, all Italian explanation layer.
- `p8.py compare`: **CLEAN**, core 150 noted = edition 150 noted
  (note-set equal), missing=[], extra=0, keydiff=[137, 138, 139]
  (Italian translation keys, expected).
- `occlusion_audit.py`: **0 flags** (positive-control selftest fired).
- `boxtitle_check.py`: 102 titles, **0 DEFECT / 0 OBSERVE / 0 marginal**
  (first build had 2 DEFECT, fixed).
- `spill_sweep.py`: 52 boxes, **0 SPILL** (376 OBSERVE).
- `check_core.py`: gloss fails **0**; P7 quotes **8/8 verbatim**;
  orphan 0; dates verified (Dec 21 Mon … Dec 27 Sun, Dec 9 Wed,
  Dec 12 Sat, Dec 11 Fri, Dec 18 Fri, Dec 31 Thu, Jan 1 Fri).
- `check_gloss.py`: 11 misses, all false positives (8 exercise
  instruction strings parsed as glosses + 3 hyphen headwords
  -부터/-까지/-이래, which occur attached in prose; same class as
  core). check_core gloss occurrence is 0 fails.
- CJK↔Latin junction scan on print text: 0 eaten-space hits
  (comma/period × Hangul/Latin); only legitimate attached forms
  (광주FC, KBS홀, MBC와, KBS의, FC가) from Korean core. Span-gap scan:
  140 junctions, 4 negative gaps, identical set in core PDF
  (광주FC가 / K리그 attached forms) — no new negative gap.
- Leakage scan: 0 hits for 译注 / VOL.8 / 2026-w51 / ko-zh-cn / 简体中文
  in print text; Han ideographs 0 in print text and text.md;
  TO-FILL exactly 7 in text.md and print PDF.
- Visual: all 8 cards viewed individually — no overflow, overlap,
  truncation, wrong image, or footer intrusion; TO-FILL markers sit
  cleanly in flow.

## TO-FILL (carried from core, 7 markers / 6 items, wording unchanged)

1. `[TO-FILL 2026-12-25]` P3 — Gayo Daejeon stage results + broadcast
   times (show 12-24~25, after production date).
2. `[TO-FILL 2026-12-18]` P6 — KDCA week-50 flu numbers (week 49
   latest at production; replace whole set when published).
3. `[TO-FILL 2026-12-25]` P4 — Christmas-day V리그/KBL matchups/times.
4. `[TO-FILL 2026-12-20]` P4 — ski temporary-closure reopening dates
   (무주덕유산/비발디파크).
5. `[TO-FILL 2026-12-26]` P3 — KBS 연예대상 MCs (신동엽·성시경·나연,
   reported).
6. `[TO-FILL 2026-12-25]` P3 — '앵그리버드 3' 12-24 release (C-grade).
7. `[TO-FILL 2026-12-25]` P5 — '에밀리, 파리에 가다' S6 final season
   (C-grade, pending confirmation).

## Items needing a coordinator decision

- None. Round-2 findings (6 + minor) fixed per FIX-LOG.md item 4;
  a fresh full zero-finding independent proofread is still required
  before FINAL (proofread-round2.md verdict was NOT FINAL).

## Files

content12.py, content34.py, content56.py, content7.py, content8.py,
bslib4.py, svglib.py, render.py, run.py, textmd.py, dump_reg.py,
check_core.py, check_gloss.py (adapted to edition dir + Nota prefix),
assets/ (6 photos + CREDITS.md + moth), svg/ (8), cards/ (8 PNG),
Lucerna-VOL9.pdf, Lucerna-VOL9-web.pdf, 2026-w52-ko-it.text.md,
ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md, FIX-LOG.md,
proofread-round1.md. Core-only copies moved to scratch `core-copies/`
(not deleted).
