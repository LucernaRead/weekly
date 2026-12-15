# WEEKLY KIT — 2026-w52-ko-fr (fan-out from core-ko, VOL.9), issue week 2026-12-21 – 2026-12-27

## Spec

- Target ko, reader native fr (explanations French), VOL.9, 8 pages.
  Korean core frozen; only the explanation layer translated.
- Exercises 150 (P1 10, P2–P6 18 each, P7 12, P8 38); levels
  A2 50 / B1 73 / B2 27; numbering continuous 1–150; P8 answers grouped
  by page, one French note each.
- Masthead pairing badge: 「TEXTE EN CORÉEN　EXPLICATIONS EN FRANÇAIS —
  L'ÉDITION POUR LES LECTEURS FRANCOPHONES」; footer pairing on every
  page: 「Lucerna　HEBDOMADAIRE CORÉEN VOL.9　TEXTE EN CORÉEN
  EXPLICATIONS EN FRANÇAIS」 + 「Page n sur 8」.
- CJK font layering: Hangul in Noto Serif/Sans CJK KR faces, French in
  Newsreader (`_D5_READER = "latin"` in svglib.py). pdffonts (print and
  web): Newsreader, Noto Serif/Sans CJK KR, UnifrakturMaguntia only —
  no SC face, no tofu.

## Contents (same as core-ko; French is the explanation layer only)

P1 Christmas Friday + SBS Gayo Daejeon 30th, first two nights / P2
Dongji, markets, rink / P3 year-end awards map, cinema / P4 Gwangju FC
survival, ski / P5 OTT, season songs / P6 KDCA flu week 49 deep read +
official chart / P7 -에, -부터 -까지, 처음으로/-이래, error clinic,
8 verbatim quotes with French translations / P8 test + all 150 answers.

## Translation scope

- Map: 253 entries (scratch `map.json` + `apply_map.py`, count-verified
  two-phase) covering furniture, glosses, instructions, exercise type
  names, answer notes, P7 quote translations, disclosures, captions'
  credit lines. ABSTRACT rewritten in French.
- Korean quoted inside French notes stays in Hangul original form
  (e.g. « 사흘 연휴 », « -부터 -까지 », 아이데일, 천천히 강렬하게,
  기프트); no romanization invented for 아이데일.
- Q137–139 keys French (translation into French); Q140 stem French,
  key Korean.
- Self-proofread fixes after first build (see proofread-round1.md):
  P7 box title shortened (boxtitle DEFECT), P7 gloss reworded to avoid
  a split French word, 「Taux suspect」→「Cas suspects」 (notes
  89/95/127), 「44 artistes」→「44 groupes」 (44팀), note 63 wording.
  Then full rebuild + re-render + gates re-run.

## Build / repro commands

Python: /home/hatch/workspace/weekly-git/tools/venv/bin/python
(render steps under tools/render.lock.d claim + available ≥500MB).

    cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-fr
    python run.py                      # content*.py -> svg/, TOTAL 150
    python textmd.py . 2026-w52-ko-fr 2026-w52-ko-fr.text.md "Lucerna Hebdomadaire coréen VOL.9 — Noël · Gayo Daejeon · Dongji"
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

## Measurements (2026-12-14, round3 fix build; see FIX-round3.md)

- Core (recomputed personally, matches dispatch): text 39,888 B
  `cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef`;
  print 725,160 B
  `13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958`;
  web 1,494,217 B
  `ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6`;
  ABSTRACT 320 B
  `491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1`.
- Edition print PDF (slimmed): 595,237 B (<1MB),
  sha256 `f8ca03c0f0707ba82a22402b8eef6eb2778ab040e7997364a4f32c0659eb64c4`.
  Raw render 7,590,838 B → flate_to_jpeg q80 6,483,094 B →
  font_dedup 595,237 B.
- Edition web PDF (slimmed): 1,197,920 B (<7MB),
  sha256 `581a91d243b0bdb9ed14f7a7b5a5b167f17ca1dc21e8670bfe53636217d8c349`.
  Raw 2,041,197 B → flate_to_jpeg q80 1,197,920 B.
- pdftotext print = web byte-identical, 51,543 B (>0); raw vs slimmed
  text byte-identical for both. Raster mean-abs diff raw vs slimmed at
  100dpi: print max 0.000083, web max 0.000278 (both ≤0.0005, q80
  stands, no q85 needed).
- text.md: 40,667 B, 1,135 lines, 558 items, pages 1–8,
  sha256 `da2d0b590e7a48a3cf570ec8fa8b88388881e5db8006d6189e1ba741dd21c428`.
  0 Han ideographs, 0 U+FFFD, 7 TO-FILL markers.
- ABSTRACT.txt: 613 B, French single line, no ASCII double quotes,
  sha256 `9d4aa3d8a66b2f0455c093c20c6cad4e80d2d9e59c2f80d0a75775ffc907e246`.
- Registry: TOTAL 150; A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38;
  by type Compléter la phrase 48, Choix multiple 52, Associer les mots
  16, Texte à trous 13, Former des phrases 8, Reformuler 4, Vrai ou
  faux 4, Traduire 4, Écrire 1; model 158 chars.
- Flow ends (final build): P1 headline 1765/1828, weekend 2246/2290,
  quiz 2491/2540; P2 feature 1404/1540, ex 2309/2580; P3 feature
  1178/1560, ex 2234/2580; P4 feature 957/1180, ex 2053/2580; P5
  feature 1023/1560, ex 2430/2580; P6 feature 1062/1180, ex 2194/2580;
  P7 a2 1023, b1 1086, b2 1056 (bottom 1560); P8 ex 531/1252, keys
  2426/2540. Zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- P8 answer minimum font 9.98pt (floor 9.75pt); whole-doc min 9.98pt
  (P8); p1–p4/p7 11.62, p5–p6 12.75 (PyMuPDF, slimmed print PDF).
  P8 last answer baseline 1886.3pt of 2025pt page (footer below,
  measured on slimmed print PDF).
- Render lock claimed after queueing (round3 fix rebuild,
  available 1,224MB at claim); only own lock released.

## Gate results (final build)

- `run.py`: rc 0, zero warnings, TOTAL 150.
- `freeze.py baseline`: **8/8** byte-identical; shipped core SVGs
  unchanged (re-hashed).
- `freeze.py diff`: added CJK = 38 chars (P7 10, P8 28), all Korean
  quoted inside French notes or gloss headwords split into their own
  runs (사흘 연휴, 동안, ~는 게 좋아요, 은/을, 아이데일, 천천히
  강렬하게, 기프트, -에/-까지) — adjudicated legitimate, no new
  Korean prose; added Latin strings 471, all French explanation layer.
- `p8.py compare`: **CLEAN**, core 150 noted = edition 150 noted
  (note-set equal), missing=[], extra=0, keydiff=[137, 138, 139]
  (French translation keys, expected).
- `occlusion_audit.py`: **0 flags** (positive-control selftest fired).
- `boxtitle_check.py`: 102 titles, **0 DEFECT / 0 OBSERVE / 0 marginal**
  (first build had 1 DEFECT on P7, fixed).
- `spill_sweep.py`: 52 boxes, **0 SPILL** (365 OBSERVE).
- `check_core.py`: gloss fails **0**; P7 quotes **8/8 verbatim**;
  orphan 0; dates verified (Dec 21 Mon … Dec 27 Sun, Dec 9 Wed,
  Dec 12 Sat, Dec 11 Fri, Dec 18 Fri, Dec 31 Thu, Jan 1 Fri).
- `check_gloss.py`: 11 misses, all false positives (8 exercise
  instruction strings parsed as glosses + 3 hyphen headwords
  -부터/-까지/-이래, which occur attached in prose; same class as
  core). check_core gloss occurrence is 0 fails.
- Leakage scan: 0 hits for 译注 / VOL.8 / 2026-w51 / ko-zh-cn in print
  text and text.md; Han ideographs 0 in print text and text.md;
  TO-FILL exactly 7 in text.md and print PDF.
- Visual: all 8 cards viewed individually (P7/P8 re-viewed after fix
  rebuild) — no overflow, overlap, truncation, wrong image, or footer
  intrusion; TO-FILL markers sit cleanly in flow.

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

- None. Independent proofread still required before FINAL (builder
  self-proofread only, proofread-round1.md — not FINAL).

## Files

content12.py, content34.py, content56.py, content7.py, content8.py,
bslib4.py, svglib.py, render.py, run.py, textmd.py, dump_reg.py,
check_core.py, check_gloss.py (adapted to edition dir + Note prefix),
assets/ (6 photos + CREDITS.md + moth), svg/ (8), cards/ (8 PNG),
Lucerna-VOL9.pdf, Lucerna-VOL9-web.pdf, 2026-w52-ko-fr.text.md,
ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md, proofread-round1.md.
Core-only copies moved to scratch `core-copies/` (not deleted).
