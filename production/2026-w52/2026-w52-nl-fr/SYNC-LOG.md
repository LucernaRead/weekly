# SYNC-LOG — 2026-w52-nl-fr

Fan-out of W52 core-nl (round-3 FINAL, zero findings) into French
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
  FIX-LOG/core text/PDFs moved to scratch `core-copies/`, nothing
  deleted).
- Literal map `scratch-fanout-nl-fr/map.json`: 257 entries, 497
  replacements, longest-first, applied by `apply_map.py` (two-phase:
  simulate + count-verify on copies, abort without writing on any
  mismatch, then write). Only the Chinese explanation layer was
  replaced: furniture, band subtitles, glosses (`译注｜` / `讲解｜`
  → `Note — `), bridges, exercise types/instructions, all 150
  registry notes, TO-FILL surroundings unchanged, photo-box gloss
  parts, chart caption gloss, P7 clinic/word/letters disclosure,
  quote glosses (`Pagina N` kept Dutch), P8 keys heading.
- Furniture follows W51 nl-fr: footer `De Lucerna　荷兰语周报 VOL.9
  LUCERNA — HEBDOMADAIRE NÉERLANDAIS`, page line `Page {n} sur
  {total}`, masthead line kept, `HET NIEUWS　À LA UNE`, top strip
  `CHAQUE SEMAINE`, gloss prefix `Note — `, types Compléter les
  phrases / Choix unique / Associer les mots / Vrai ou faux /
  Faire des phrases / Texte à trous / Traduction / Écriture;
  instructions Compléter / Vrai ou faux / Faire des phrases /
  Traduire en français / Traduire en néerlandais / Écrire /
  Associe les paires. `— PAGINA {pg} —` separators kept Dutch.
  PDF naming follows W51 nl-fr: `Lucerna-VOL9.pdf` /
  `Lucerna-VOL9.web.pdf` (render.py output name changed accordingly).
- Translation exercises 137/138: keys are now French sentences;
  139/140: stems are now French, Dutch keys unchanged. Registry
  keydiff vs core is exactly [137, 138] (p8.py compare).
- `svglib.py`: `_D5_READER = "cjk"` → `"latin"` (French reader;
  Latin explanation in Newsreader; 荷兰语周报 furniture and TO-FILL
  brackets still route to the CJK SC face), plus the D2
  trailing-space fix ported verbatim from W51 nl-fr svglib.py.
- Layout shortening rounds (French runs longer than Chinese):
  fix1 P1 bridge/box parentheticals (P1-headline overflow), P7 col3
  clinic/word/letters French (golden-sentences overlap), P8 answer
  notes (keys over bottom); fix2 P1 word-of-week gloss (occlusion
  COVER/TEXTX) + cijfers box gloss EN CHIFFRES → RÉSUMÉ (boxtitle
  DEFECT); fix3 leading space before French halfwidth parentheses
  in P1/P5/P6 boxes. Dutch core text untouched in all rounds.
- TO-FILL: 9 printed markers kept verbatim (T1×1 P1, T2×2 P1+P6,
  T3×2 P2+P7, T4 P3, T5/T6/T7 P4).

## Build result
- run.py TOTAL 150, zero warnings; dump_reg 150; text export 50,716 B.
- Render + webpdf under one render-lock hold (MemAvailable 1,009 MB;
  first queue attempt was interrupted by a runtime restart before
  acquiring the lock — no partial output — then re-queued);
  print raw 4,468,447 B -> q80 1,323,222 B; web raw 1,846,704 B ->
  q80 526,193 B; pdftotext print==web 51,829 B, q80==raw both;
  render diff print 0.000083 / web 0.000140 (<= 0.0005).
- Gates: freeze baseline 8/8; freeze diff added CJK 0; p8 CLEAN
  keydiff [137, 138]; occlusion 0; boxtitle 0 DEFECT; spill 0 SPILL.
  8 cards viewed. Self-proofread round 1 done, NOT FINAL.
