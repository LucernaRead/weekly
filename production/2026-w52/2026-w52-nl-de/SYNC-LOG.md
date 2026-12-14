# SYNC-LOG — 2026-w52-nl-de

Fan-out of W52 core-nl (round-3 FINAL, zero findings) into German
explanation layer. Built 2026-12-14. Not published: no insert, no
commit, no push, index.json untouched.

## Core verification (recomputed before building, match dispatch)
- text `2026-w52-nl-nl.text.md` 49,537 B,
  sha256 `0d6a19436e56e4ec1042705b0ae423cb1ae6df8e2c8864d61865f72c108c0e40`
- print `De-Lucerna-VOL9.pdf` 2,245,521 B,
  sha256 `bcfa72d20dd3d09723cecc3f84f6c3c2f420d36112d1c714bba4b4f0bd31ccbe`
- web `De-Lucerna-VOL9-web.pdf` 833,579 B,
  sha256 `fcbff0771a7318386887cf22a387ffd8977b57659f56061439651f5b42c8a507`
- ABSTRACT 506 B,
  sha256 `93bce39772fb265a945aa330058d9385d1b5e5ea5c17c452d844e8fbaca93176`

## Translation method
- Copied core-nl to the edition dir (core copies of KIT/proofreads/
  FIX-LOG/core text moved to scratch `core-copies/`, nothing deleted).
- Literal map `scratch-fanout-nl-de/map.json`: 255 entries, 499
  replacements, longest-first, applied by `apply_map.py` (two-phase:
  simulate + count-verify on copies, abort without writing on any
  mismatch, then write). Only the Chinese explanation layer was
  replaced: furniture, band subtitles, glosses (`译注｜` → `HINWEIS　`),
  bridges, exercise types/instructions, all 150 registry notes,
  TO-FILL surroundings unchanged, photo-box gloss parts, chart caption
  gloss, P7 clinic/word/letters disclosure, quote glosses (`Pagina N`
  kept Dutch), P8 keys heading.
- Furniture follows W51 nl-de: footer `De Lucerna　NIEDERLÄNDISCHE
  WOCHENZEITUNG VOL.9　TEXT AUF NIEDERLÄNDISCH　ERKLÄRUNGEN AUF
  DEUTSCH`, page line `Seite {n} von {total}`, gloss prefix
  `HINWEIS　`, types Satz vervollständigen / Mehrfachauswahl / Wörter
  zuordnen / Richtig oder falsch / Sätze bilden / Cloze-Auswahl /
  Übersetzen / Schreiben; instructions Lücke ausfüllen /
  Richtig/falsch / Sätze bilden / Übersetzen / Schreiben / Wörter
  zuordnen. `— PAGINA {pg} —` separators kept Dutch.
- Translation exercises 137/138: keys are now German sentences;
  139/140: stems are now German, Dutch keys unchanged. Registry
  keydiff vs core is exactly [137, 138] (p8.py compare).
- `svglib.py`: `_D5_READER = "cjk"` → `"latin"` (German reader; Latin
  explanation in Newsreader, no CJK face), plus the D2 trailing-space
  fix ported verbatim from W51 nl-de svglib.py.
- Layout shortening rounds (German runs longer than Chinese):
  fix1 P1 bridge/box parentheticals (P1-headline overflow), fix2 P1
  word-of-week gloss + P7 col3 clinic/word/letters German (occlusion
  COVER/TEXTX/LINEX), P2 box title `Merksatz` (boxtitle DEFECT, W51
  wording). Dutch core text untouched in all rounds.
- TO-FILL: 9 printed markers kept verbatim (T1×1 P1, T2×2 P1+P6,
  T3×2 P2+P7, T4 P3, T5/T6/T7 P4).

## Build result
- run.py TOTAL 150, zero warnings; dump_reg 150; text export 51,323 B.
- Render + webpdf under one render-lock hold (MemAvailable 2,549 MB);
  print raw 3,990,945 B -> q80 845,719 B; web raw 1,826,571 B ->
  q80 506,060 B; pdftotext print==web 52,377 B, q80==raw both;
  render diff print 0.000083 / web 0.000140 (<= 0.0005).
- Gates: freeze baseline 8/8; freeze diff added CJK 13x U+3000 only;
  p8 CLEAN keydiff [137, 138]; occlusion 0; boxtitle 0 DEFECT;
  spill 0 SPILL. 8 cards viewed. Self-proofread round 1 done,
  NOT FINAL.
