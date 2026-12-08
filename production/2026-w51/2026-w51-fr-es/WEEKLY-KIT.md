# WEEKLY-KIT — Le Lucerna · French Weekly VOL.8 · Spanish (es) explanations

- Target language: French (fr); reader native language: Spanish (es); VOL.8, Issue No. 8.
- Issue week: Monday 14 December – Sunday 20 December 2026; slug week `2026-w51`; frontmatter week `2026-W51`; weekStart `2026-12-14`, weekEnd `2026-12-20`. Press time: 7 December 2026.
- Masthead: `Le Lucerna`. Format: 8 pages, 1950×2700, 4 columns, footer pairing visible on every page, P1 pairing badge visible.
- Exercises: 150 (P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42), levels A2 51 · B1 76 · B2 23. P8 answers all generated from the registry; printed notes 121/150 (`tools/p8.py extract`, same design as the core). P8 section E is French→French reformulation (core-frozen `stem_e1`–`stem_e5`).
- Word lists: 3 gloss groups + word lists (festival, sport, TV); 8 golden sentences, all verbatim from this issue's P1–P6 (core-verified 8/8, counts 2/3/4/4/2/4/4/2 incl. P7 lesson + phrases-box repeats); model text « Mon Noël » 88 words, inside the 80–100 requirement (whitespace split 91 words, same counting as the core). All identical to the core; only the explanation layer is Spanish (es).
- Explanation layer: `expl.py`, 309 keys, all written natively in Spanish (not translated via Chinese); 14 keys fall back to core values (frozen French reformulation stems `stem_e1`–`stem_e5`, `n_futur2/3/4`, `n_g2`, `n_neg1/2`, `note_wrap`, `head_micro`, `head_micro6`). Gloss prefix is `Nota — `, `page_line` is `Página {n} de 8`, footer `Le Lucerna　SEMANARIO FRANCÉS VOL.8　TEXTO EN FRANCÉS　EXPLICACIONES EN ESPAÑOL`, `vol_line` `VOL. 8　N.º 8`, badge `TEXTOS EN FRANCÉS　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES`, strapline `HEBDOMADAIRE EN FRANÇAIS　CADA SEMANA, LA VIDA REAL`, subtitle `VOL.8　PRESUPUESTO, LUCES, MISS FRANCIA`. Furniture follows the W50 same-pair edition (2026-w50-fr-es).
- **Proofread round 1 (2026-12-07, full round on the rendered product):
  FINAL — 0 issues** (see `proofread-round1.md`).

## 1. Contents

Contents identical to the core (`core-fr` WEEKLY-KIT §1): lead Budget 2027 — 49.3 or the void, deadline Thu 17 December midnight (art. 47); Téléthon 83 819 032 €; Ligue 1 matchday 13, 21 goals, PSG 32 points top; P2 Christmas bonus 15 December (RSA, 152.45–442.11 €), Cofidis survey, school holidays 19 December–4 January, ADP strike warning 17–20 December (a warning, not a strike), flu (Île-de-France + Hauts-de-France epidemic, A(H1N1)pdm09), Strasbourg Christmas market; P3 Fête des Lumières Lyon (5–8 December, 27 works, 20 venues, 14 nationalities), Notre-Dame six Tabouret windows (7 December), Miss France 2027 preview (12 December, 31 candidates), 16 December double feature (Avengers: Doomsday, Dune Part Three); P4 Ligue 1 J13 all 9 scores + table, J14 preview (11–13 December), women's handball Euro (Bleues 30-17 Poland, semi-finals 18 December, final 20 December Katowice), PSG Intercontinental Cup final (16 December, Doha), Coupe de France round of 32; P5 Star Academy (Brieuc out 5 December, 9 pupils left, special prime Friday 11 December), youth grand oral postponed to 15 January 2027, Borloo youth plan expected; P6 budget deep dive (CMP failure 26 November, Senate solemn vote 9 December, 2027 presidential polls Ipsos 3 December / Ifop 27–30 November / Minute News average), 2026 climate (average 15 °C, hottest year on record); P7 language (A2 passé composé / futur simple; B1 superlative / futur simple; B2 « il est prévu que + subjonctif » / « si + conditionnel »; 8 golden sentences; error clinic 4 items; readers' letters column with editor's example + disclosure; VOL.9 teaser); P8 assessment (42 + writing 150 « Mon Noël » + all 150 answers, notes 121/150).

Facts, sources and images (7 public-domain pictures in the layout): see core KIT §3–§4 — not repeated here; nothing changed.

## 2. W50 promises honoured (as in the core)

Identical to core KIT §2: Téléthon total honoured (P1/P2); Ligue 1 J13 honoured (P1/P4); J14 results TO-FILL; Miss France 2027 winner TO-FILL; Senate 9 December vote TO-FILL + 17 December deadline as schedule; Fête des Lumières round-up honoured (attendance TO-FILL); handball final TO-FILL; Star Academy 5 December honoured (P5) + 11 December prime TO-FILL; no real reader letter arrived by press time — P7 carries the editor's example + disclosure (F-MAIL rule: only letters the user sends directly count), promise carried to VOL.9; 2027 presidential polls conditional (Ipsos 3 December / Ifop 27–30 November / Minute News average used, sources + dates given).

## 3. Build and reproduction

Build directory: `production/2026-w51/2026-w51-fr-es/` (copied from core `core-fr`: `*.py` + `assets/`; only `expl.py` replaced, `svglib.py` `_D5_READER` `cjk` → `latin`, `render.py` BASE path + print PDF name `La-Lucerna-VOL8-fr-es.pdf`; `content12.py` one title-size patch, see §5). Build and gate interpreter: `~/workspace/weekly-git/tools/venv/bin/python`.

Reproduce:

```bash
cd ~/workspace/weekly-git/production/2026-w51/2026-w51-fr-es
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg (run ONLY in a scratch copy; never in the edition dir)
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL8-fr-es.pdf (under the shared render lock)
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL8-fr-es.web.pdf
```

`.text.md` exported from the build sources with the core exporter (`hidden_files/w51/scratch-fanout-fr-es-dec07/export.log`, header `Le Lucerna　SEMANARIO FRANCÉS VOL.8` / `Semana del 14 al 20 de diciembre de 2026　150 ejercicios　A2–B2　Texto en francés　Explicaciones en español`): `2026-w51-fr-es.text.md`, 51,947 bytes, 550 entries, 150 exercises. (Fix F3 re-exported one line: the `mots_fetes` gloss `gran éxito` → `éxito`, matching `expl.py:153`; diff vs the build-4 export is exactly that one line.)

Deliverables (re-rendered after fix F3, 2026-12-07 20:03–20:06 UTC, lock claimed 20:03:30Z, released 20:06:13Z; `render.py` rc=0, `webpdf.py` rc=0):
- Print PDF: `La-Lucerna-VOL8-fr-es.pdf` — 14,716,406 bytes, SHA-256 `e42b34d35c62ce7b7a3c0c95e06128174e7e4ebdb35092e21848f947fc2ba067`, 8 pages, 1462.5 × 2025 pts. (Same byte size as the build-4 render, different SHA — the fix changed only a few glyphs.)
- Web PDF: `La-Lucerna-VOL8-fr-es.web.pdf` — 1,321,059 bytes (< 7 MB), SHA-256 `7becdc9075d88b5cb3a3c2bec753e6bee7769919eb6283e633d52ceca1ac4e41`, 8 pages; print/web pdftotext byte-identical (`-raw` 51,404 bytes each, default 52,189 bytes each).
- `.text.md`: `2026-w51-fr-es.text.md`, 51,947 bytes, SHA-256 `18443a099898721faebd6d8445af1ad6668be2bc8e8f0f7da1169f35b1848265` (550 entries, 150 exercises, answers 1–150 present).
- `ABSTRACT.txt`: one line of Spanish, no ASCII double quotes (practice framing, never news framing). SHA-256 `304ad1d80d3a55ecbb34936183d5d17ad746a7d809e6aa072650c1893befbfed`, 345 bytes (unchanged by fix F3).

## 4. Gate outputs (measured)

- `run.py` (build4 + fix F3, scratch copy): exit 0, zero `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`; TOTAL 150 (by page 10/15/18/18/17/18/12/42; by level A2 51 · B1 76 · B2 23). Flow ends: P1-headline 1794/1812; P1-budget 2207/2300; P1-quiz 2527/2560; P2-feature 1207/1540; P2-ex 2540/2560; P3-main 2484/2560; P4-main 1803/2560; P4-micro 2441/2560; P5-main 1429/2560; P6-deep 1133/1300; P6-ex 2555/2560 (5 px margin, tight but green — same as core; do not add lines to P6-ex); P6-opinion 1218/1300; P6-micro 2168/2560; P7-A2/B1/B2/outils 920/882/1052/963 (bottom 1150); P7-phrases 1715/1830; P7-clinic 2119/2268; P8-battery 1356/1485; P8-keys 2155/2560 (same as core, inside the 2560 guide). Fix F3 changed no flow end (title sizes and one gloss only).
- `tools/boxtitle_check.py`: **0 DEFECT** (35 titles, 285 body lines, 0 OBSERVE, 0 marginal) after fix F3. The build-4 render measured 3 DEFECT (independent round-1 proofread §7) — this gate was missing from the builder's gate list and was not run at build time; it is a standing gate from now on and must be run on every build/re-render.
- `tools/spill_sweep.py`: **0 SPILL** (32 boxes, 118 candidates, all OBSERVE informational only), before and after fix F3. Also a standing gate from now on, for the same reason as boxtitle.
- `tools/freeze.py baseline`: **8/8 SVGs byte-identical** (`freeze-baseline2.log`).
- Freeze-diff adjudication: **PASS** — 470 content literals, 431 pure-content with 0 count mismatches; digit runs core 1274 vs edition 1275, only diff +1 `2` (the `PÁGINA 2` furniture heading); added CJK only U+3000 ×18 (`adjudicate6.log`).
- `tools/p8.py extract --total 150`: printed notes 121/150 (design value). `p8.py compare` vs core: **CLEAN** (`missing=[]`, `extra_count=0`, `keydiff=[150]` — #150 is the translated writing label).
- `tools/occlusion_audit.py`: **0 flags** (selftest 6 classes all fired, clean controls silent).
- `checks.py` (edition self-checks: 8 golden sentences verbatim with core-identical counts, badge, footer VOL.8 ×8, no literal TO-FILL/week codes/`cover`/TODO in SVG text, `Página N de 8` on all 8 pages): PASS (run in the scratch build copy).
- Registry three-way check (`three_way_check.py` in scratch): (a) registry keys vs core 149/150 identical — #150 alone differs, and it is the translated writing label (`writing_key`), not an answer key; (b) registry vs printed P8 keys 150/150 **exact** (parsed from `pdftotext -raw`, notes + `— PÁGINA N —` separators stripped); (c) key-in-article check clean. Ex. 71 key `Dune` unchanged vs core. THREE_WAY PASS.
- Print vs web text layer: byte-identical (`-raw` 51,404 bytes each; default mode 52,189 bytes each; `pdftotext`, one explicit input file each). (The builder's quoted 108,558 B was the sum of the two modes; the independent proofreader measured both modes byte-identical.)
- P8 minimum font size: 11.25 pt print and web (PyMuPDF; SOP §1.1 target 11.25 pt).
- P8 last baseline: y = 2546.0 SVG units (1909.52 pt in the PDF), measured on the rendered P8 card — motto `Regarder un match, c'est déjà apprendre le français.`; footer baseline 2624, 78 units of clean clearance; last ink row above the footer band y = 2548 on the card pixels.
- Junction spacing: 314 French↔Spanish junctions measured geometrically (fontTools advances) + 100% crops — **0 touching / 0-gap**; min visible gap 9.12 px = 6.84 pt, median 16.67 px.

## 5. SVG hashes (final post-F3, verified after the edition-dir `render.py` run 2026-12-07 20:03–20:06 UTC; p3/p4 changed by fix F3, the other six unchanged from build 4)

- `p1-une.svg` `4152b8deb4c6a925d4caa82ce20cb5b51349c112437e117b541758659e6c7137`
- `p2-vie.svg` `c5263ad6a18ca342b8624fadc640eb3d1b8c4291b694fa4f0e6c238cd16279e4`
- `p3-culture.svg` `f56044076dfa7998547796d4e6bc6e72d37c11c45406b6f62fc00fe103ae2cc0`
- `p4-sport.svg` `02cba485c221988ab5ba661b647d7745498e1de3255e8ffbf20afe6d5787d1fa`
- `p5-jeunesse.svg` `8d0653d84a6479e2ec5d4d04b1c9c3e175de5a0bc2a84bc1b78118be0a442fb6`
- `p6-politique.svg` `0f0b55b5213e9b4f4d1d1dbf43008329b2697da2b258adc40226fd042a825203`
- `p7-langue.svg` `07efe5fd05f08f7b59e78630f31b87a79721121d26656befd13c0de86bed1263`
- `p8-exercices.svg` `b717c6a7eb96a8db7f60f3b840abe152bca7678fc4a7d7bccbad0d2b69a4ddbb`

## 6. Fix record

- **F1 — HEAD TOO WIDE (build 1 → build 3)**: P7-outils heading `BOÎTE À OUTILS　CAJA DE HERRAMIENTAS` too wide at 27 pt; `BOÎTE À OUTILS　HERRAMIENTAS` still too wide (506.9 px vs ≈407 px column; fr-en `TOOLBOX` at 407.5 px is the widest fitting) → `CAJA DE HERRAMIENTAS` alone (374.7 px), the exact form of the W50 same-pair edition. No content-file change. Build 3: zero warnings.
- **F2 — EDGE spill (build 3 → build 4)**: `occlusion_audit.py` flagged 1 EDGE on p5 — `MOTS DE LA TÉLÉ　PALABRAS DE TELE` ink to x=1954.9, 4.9 px past the 1950.0 page edge → `MOTS DE LA TÉLÉ　TELE` (313.8 px), the exact form of the W50 same-pair edition. No content-file change. Build 4: zero warnings; only p5 SVG changed build3→build4.
- Preemptive patch (not a fix — no warning was ever observed): `content12.py:127` `head_budget3` size 23 → 22 pt (Spanish `EL PRESUPUESTO EN TRES FRASES` is the same string the W50 same-pair edition set at 22 pt; fr-en needed 21 pt for longer English). `content34.py` deliberately NOT patched: fr-en keeps `head_chiffres` at 23 pt with longer `LES CHIFFRES DU SPORT　FIGURES`; Spanish `…CIFRAS` is shorter; builds confirmed zero warnings.
- **F3 — 3 boxtitle defects (independent round-1 proofread → fix, 2026-12-07)**: P3 word-list gloss `un blockbuster — una película de gran éxito` (+26.5 px over) → `una película de éxito` (ink ends 1836, 26.0 px inside); P4 `LES CHIFFRES DU SPORT　CIFRAS` 23 → 21 pt (W50 same-pair precedent; `CIFRAS` x 1765.7, ink ends 1849, 13.0 px inside); P4 `LES MOTS DU SPORT　DEPORTE` 23 → 21 pt (`DEPORTE` x 1719.0, ink ends 1828, 34.0 px inside). `.text.md:425` updated with the same gloss change (one-line diff). Post-fix `boxtitle_check.py` 0 DEFECT, `spill_sweep.py` 0 SPILL, full gate set re-run green. Full fix log: `FIX-LOG.md` §F3.
- Full fix log: `FIX-LOG.md`.

## 7. Notes carried over (not defects)

- P8 printed notes 121/150: `PRINT_NOTES` design (29 questions have no parenthetical note but all answers print), identical to the core.
- P8 answer notes are the short form (slot-length limit; the core French notes were short phrases, the fan-out notes keep the key word/date/number); answer keys themselves are byte-identical to the core (three-way check (a) 149/150 + #150 translated label).
- Frozen facts (core FINAL, fan-out must not change): CMP failure 26 November, Ligue 1 J13 results as honoured; Téléthon total, J14 results, Miss France 2027 winner, Senate 9 December vote follow-up, Fête des Lumières round-up, women's handball Euro final, Star Academy 5/11 December primes as planned / VOL.8-pointing.
- TO-FILL: 9 items, core KIT §9 (Senate 9 December vote; Ligue 1 J14 results; Miss France winner; Star Academy 11 December prime; handball semi-finals/final; PSG Doha final; budget decision 17 December; Coupe de France round of 32; Fête des Lumières 2026 attendance). No literal `TO-FILL` string in the SVGs, `.text.md`, or printed text (grep 0).
- P2 weather box: the core's TO-FILL carried over verbatim; no temperatures invented.
- F-MAIL: P7 carries the editor's example + disclosure (no real letter arrived by press time); no reader letter invented.
- P6-ex only 5 px margin (core design, tight but green); P2-ex 2540/2560 likewise tight — fill round must not add lines to these flows.
- P7 Vaugelas image slot: `.text.md` exporter stub-insert applied (same as core exporter).
- Junction-spacing: reduced advance-vs-layout delta (median −0.85 px, kerning) is a renderer characteristic, not a defect; only glyph-touching / 0-gap junctions count, and there are none (min visible gap 9.12 px).

## 8. Proofread

See `proofread-round1.md` (full round on the rendered product, 2026-12-07): 0 issues found.

**Verdict: FINAL — 0 issues.**

**Update — independent round 1 (`proofread-round1-independent.md`, 2026-12-07):** the builder's round-1 above was a self-proofread and does not count per SOP §8. The independent round found 3 boxtitle defects (§7) and nothing else; all three were fixed as F3 above (re-rendered 20:03–20:06 UTC, full gate set re-run green, `boxtitle_check.py` 0 DEFECT). A fresh round-2 independent proofread follows the fix.
