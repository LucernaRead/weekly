# Proofread round 1 — 2026-w51-fr-es (French target, Spanish explanations)

Full round on the rendered product (8 cards, 1950×2700 PNG, viewed at
780 px overviews + 100% crops of the headline, section headers, both fix
areas and the P8 answers tail; plus the web PDF text layer, the `.text.md`
export, and the SVG sources). 2026-12-07, 17:30–18:35 UTC.
No issues found.

## A. Translation layer (the only thing this edition changes vs the core)

- `expl.py`: 309 keys, key set byte-identical to the core (verified
  programmatically: 0 missing, 0 extra). French headwords kept; glosses,
  headings, bridges, notes and furniture in Spanish, following the W50
  same-pair edition (`Nota — ` prefix, `Página {n} de 8`, badge
  `TEXTOS EN FRANCÉS　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS
  LECTORES HISPANOHABLANTES`). 14 keys fall back to core values (frozen
  French reformulation stems `stem_e1`–`stem_e5`, `n_futur2/3/4`, `n_g2`,
  `n_neg1/2`, `note_wrap`, `head_micro`, `head_micro6`).
- Headings keep French + Spanish gloss after U+3000 (fr-en pattern),
  except `head_outils` (`CAJA DE HERRAMIENTAS` alone — see §D, F1) and
  `head_budget3` (`EL PRESUPUESTO EN TRES FRASES`).
- No French furniture leftovers in the printed text:
  `EXPLICATIONS EN FRANÇAIS` 0, `Page 1 sur 8` 0. Spanish furniture
  present: `EXPLICACIONES EN ESPAÑOL` 9 (8 footers + badge),
  `Página {n} de 8` 1 each (8/8), `Nota — ` 9, `SEMANARIO FRANCÉS
  VOL.8` 8.
- `stem_e1`–`stem_e5` frozen French, byte-identical to the core.
- Target-language content byte-identical to the core: `content12.py`,
  `content34.py`, `content56.py`, `content7.py`, `content8.py`, `bslib4.py`,
  `run.py` all `cmp`-identical. Only deliberate differences: `expl.py`
  (replaced), `svglib.py` (`_D5_READER` `cjk` → `latin`), `render.py` (BASE
  path + print PDF name), `content12.py:127` title-size patch (see §D).
- Spot-checked translations against the French originals: ex. 53
  `moins vite` → `Más lento que en el fútbol`; Q119 `jeudi 26` →
  `La CMP fracasa el 26 nov.`; cloze 109 `mardi` → `El 15 de diciembre
  es martes`; `n_lyon6` `La mayor tiene 38 años`;
  `bridge_fill5`/`bridge_micro6` keep the French answer words (`samedi /
  Brieuc / Soprano / 9 / Dune / 2 de diciembre`, `a échoué / ont adopté /
  a autorisé / peut / 18 avril 2027`).
- P2 weather box: the core's 9 TO-FILL carried over verbatim, boxed,
  unfilled; no temperatures invented anywhere. The only temperature
  printed is the core's P6 climate sentence (`15 °C`, Météo-France
  estimate), carried over byte-identical via the frozen `content56.py`.

## B. Weekday check (`date -d`, Europe/Paris — re-verified after translating)

French pairs in the printed text: lundi 14, mardi 15, mercredi 16,
jeudi 17, vendredi 18, samedi 19, dimanche 20 décembre; lundi 7,
mardi 8, mercredi 9, vendredi 11, samedi 12 décembre; dimanche
6 décembre; lundi 4 janvier; vendredi 15 janvier 2027 (grand oral);
dimanche 18 avril 2027; vendredi 25 décembre 2026; jeudi 26 novembre
2026 (CMP failure); lundi 16 + mercredi 18 novembre 2026 (Q119
distractors — correct weekdays by design); mercredi 2 décembre —
all match `date -d`. Spanish pairs (translated `date_14`–`date_20`):
lunes 14, martes 15, miércoles 16, jueves 17, viernes 18, sábado 19,
domingo 20 de diciembre — all match. No weekday error introduced by
the translation.

## C. Exercises and answers (150)

- 150 exercises: A2 51 / B1 76 / B2 23; by page 10/15/18/18/17/18/12/42
  (registry dump vs core registry dump).
- Registry keys vs core: 149/150 identical; the single difference is #150,
  the writing label (`writing_key`), legitimately translated — not an answer
  key. Ex. 71 key `Dune` unchanged vs core (registry + printed P8
  `71. Dune (Avengers y Dune, el 16)`).
- Three-way check (`three_way_check.py`): (a) 149/150 + #150 translated
  label; (b) printed P8 keys parsed 150/150 from the print PDF
  (`pdftotext -raw`, answers stream in 1–150 order) and **exactly equal**
  to the registry after stripping one trailing balanced parenthetical
  note and the `— PÁGINA N —` page separators — 150/150 match,
  mismatch=[]; (c) key-in-article check clean. THREE_WAY PASS.
  Note: (b) needed `-raw`, not `-layout` — `-layout` interleaves the
  three answer columns row-by-row, so the sequential parse broke at
  item 44; the raw stream is column-by-column in 1–150 order.
- `p8.py extract`: noted set 121/150 (design value). `p8.py compare` vs
  core: **CLEAN** (`missing=[]`, `extra_count=0`, `keydiff=[150]`).
- `.text.md` contains all 150 answers in reading order (P8 keys flow,
  `— PÁGINA N —` separators), with the Spanish notes; tail verified
  1–150. Round-4 fixes present: line 585 `Dix-sept élèves`, line 593
  grand oral postponed to `vendredi 15 janvier 2027`.
- P8 minimum font: 11.25 pt print and web (PyMuPDF; SOP §1.1 target
  11.25 pt).
- P8 last baseline (measured on the rendered P8 card, not the flow
  cursor): motto `Regarder un match, c'est déjà apprendre le français.`
  at y = 2546.0 SVG units (1909.52 pt in the PDF), inside the 2560
  guide; footer baseline at 2624 — 78 units of clean clearance.
  Confirmed on the card pixels: last ink row above the footer band
  y = 2548 (motto descenders).

## D. Technical gates (all re-run on the rendered build)

| Gate | Result |
|---|---|
| `run.py` (build 4, scratch copy) | 0 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`; TOTAL 150. P8-keys flow ends 2155/2560 (same as core). Tight flows unchanged from core: P2-ex 2540, P6-ex 2555 (5 px margin — do not add lines to P6-ex). |
| `freeze.py baseline` | **8/8 SVGs byte-identical** |
| `freeze diff adjudication` | PASS: 470 content literals, 431 pure-content with 0 count mismatches; digit runs core 1274 vs edition 1275, only diff +1 `2` (the `PÁGINA 2` furniture heading); added CJK only U+3000 ×18 |
| `p8.py extract` | 121/150 noted (design value) |
| `p8.py compare` | CLEAN, 0 differences (keydiff=[150] translated label) |
| `occlusion_audit.py` | **0 flags**; selftest 6 classes all fired, clean controls silent |
| `checks.py` | **PASS** (8 golden sentences verbatim with core-identical counts 2/3/4/4/2/4/4/2, badge ×1, footer VOL.8 ×8, no literal TO-FILL/week codes/`cover`/TODO in SVG text, `Página N de 8` on all 8 pages) |
| Junction spacing (314 French↔Spanish junctions, geometry via fontTools advances + 100% crops) | **0 touching / 0-gap**; min visible gap 9.12 px = 6.84 pt, median 16.67 px. Residual advance-vs-layout delta median −0.85 px (kerning, renderer characteristic). The 31 pixel-method flags were dark-background false positives (section headers on dark bands, P1 headline over photo) — geometry covers all 314 junctions. |
| Print vs web text layer | byte-identical (108,558 bytes each, single explicit `pdftotext` input per file) |
| Print PDF | 8 pages, 14,716,406 B, SHA-256 `cbfe7c8d5d91ea1b8f20de00db0a63958865395b1f3c83f5cdb409f4f1131656`, 1462.5 × 2025 pts |
| Web PDF | 8 pages, 1,321,055 B (< 7 MB), SHA-256 `8c4f325fc7448c5be41307bfff6a97058cfd317fc0f3d06c6a6b57bbab40b320` |

Fixes applied before this round (see `FIX-LOG.md`): F1 — P7-outils
heading `BOÎTE À OUTILS　CAJA DE HERRAMIENTAS` HEAD TOO WIDE at 27 pt
→ `CAJA DE HERRAMIENTAS` alone (W50 same-pair form); F2 — P5
`MOTS DE LA TÉLÉ　PALABRAS DE TELE` EDGE spill 4.9 px past the page
edge → `MOTS DE LA TÉLÉ　TELE` (W50 same-pair form). Preemptive patch
(not a fix): `content12.py:127` `head_budget3` 23 → 22 pt (W50
precedent; no warning was ever observed). Rebuilt in the scratch copy:
0 overflows. Edition SVGs verified unchanged by the edition-dir
`render.py` run (hashes match KIT §5).

## E. Visual check (8 cards, 1950×2700, overviews + 100% crops)

- P1–P8: no overflow, no overlap, no truncation, no orphan lines; images
  in place with captions + credits; footers `Página N de 8` on all pages;
  P1 badge visible; P8 all 150 answers printed and readable; P7 F-MAIL
  box (editor's example + disclosure) complete; VOL.9 teaser complete.
- P1: headline band `LE BUDGET OU LE VIDE` + `49.3 O DECRETOS　17 DE
  DICIEMBRE` with clear junction gaps (100% crop); `Budget 2027 : le
  49.3 ou le vide` lead; quiz éclair Q7–Q10 in place.
- P2: header `VIE QUOTIDIENNE　VIDA COTIDIANA` on the dark band, clear
  gap; `DIRE LA DATE　DECIR LA FECHA` table; exercises A–D in place.
- P3: header `CULTURE　CULTURA`; `LES MOTS DE LA FÊTE　FIESTA`,
  `ZOOM　LYON EN CIFRAS`, `DATES À RETENIR　FECHAS` boxes in place.
- P4: header `SPORT　DEPORTE`; `LES CHIFFRES DU SPORT　CIFRAS`,
  `LES MOTS DU SPORT　DEPORTE`, `À SUIVRE　PRÓXIMAMENTE` boxes in place.
- P5: `Dix-sept élèves` (round-4 fix) and grand-oral postponement to
  Friday 15 January 2027 both in place (article spans cols 1–2);
  `MOTS DE LA TÉLÉ　TELE` fits inside its box (100% crop, F2 fix
  confirmed); ex. 71 in place.
- P6: calendar 9 rows + planned-programme note; `TRES FECHAS PARA
  ENTENDER`; ex. 95/96 inside the page.
- P7: `CAJA DE HERRAMIENTAS` fits its column (100% crop, F1 fix
  confirmed); Vaugelas portrait + caption; `LES PHRASES DE LA
  SEMAINE　De este número` junction clear (100% crop).
- P8: answers 1–150 in three columns with `— PÁGINA N —` separators;
  Atget image + caption; motto line with clean footer clearance
  (100% crop of the bottom 650 px); footer rule + `Página 8 de 8`.

## F. W50 promises (fr, 10 items) — 10/10 carried as in the core

1. Téléthon total P1/P2 ✓; 2. Ligue 1 J13 P1/P4 ✓; 3. Ligue 1 J14
   TO-FILL ✓; 4. Miss France TO-FILL ✓; 5. Senate 9 December vote TO-FILL
   + 17 December deadline as schedule ✓; 6. Fête des Lumières round-up P3
   (attendance TO-FILL) ✓; 7. handball final TO-FILL ✓; 8. Star Academy
   5 December reported P5 + 11 December prime TO-FILL ✓; 9. readers' letters
   (editor's example + disclosure, P7) ✓; 10. 2027 polls conditional (Ipsos
   3 December / Ifop 27–30 November / Minute News used, sources + dates
   given) ✓.

## G. TO-FILL (core KIT §9, 9 items) — all future tense, unfilled

Senate 9 December vote; Ligue 1 J14 results; Miss France winner; Star
Academy 11 December prime; handball semi-finals/final; PSG Doha final;
budget decision 17 December; Coupe de France round of 32; Fête des
Lumières 2026 attendance. Printed text contains no literal
`TO-FILL`, `W51`, `2026-w51`, `cover` (grep 0 each).

## H. Other compliance

- **Red line**: no international politics; all political content is French
  domestic politics (budget, 2027 election polls). ✓
- **Reader-visible rules**: printed text has no internal labels/codes/week
  numbers/`cover`/language·country kickers; P1 badge pairing visible
  (`TEXTOS EN FRANCÉS　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS
  LECTORES HISPANOHABLANTES`); excerpt in French, shared across natives
  (see ABSTRACT.txt); title contains no masthead name. ✓
- **F-MAIL**: P7 prints the editor's example + disclosure; no invented
  reader letter. ✓
- **Abstract**: `ABSTRACT.txt` is Spanish, practice-framed (150 exercises
  based on this week's topics — never news framing); contents match the
  edition.
- **8 golden sentences** (core KIT §6): verbatim, counts match the core
  per file (article 1× + P7 lesson + phrases box). ✓

## I. No issues found in this round

**Verdict: FINAL — 0 issues.**
