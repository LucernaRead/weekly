# WEEKLY-KIT — 2026-w51-de-es

German target, Spanish reader explanations. Lucerna Weekly VOL.8,
week 14–20 December 2026. Fan-out of FINAL core `core-de` (independent
round 5, 0 issues).

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-de/`
  - Print 7,428,649 B,
    SHA-256 `cc4747e5988dfa8b6ecc26e4349ecdf1dba219245d0360e4e3276b90b2839b5d`
  - Web 1,193,560 B,
    SHA-256 `1a85075675f315d10bbee968f27be59456519e09f94b08020b844c8856b88bd0`
  - 150 exercises (A2 69 / B1 68 / B2 13); MUSTER 100 words.
    Lead: «Vier Kerzen, ein Finale». 6 TO-FILL.
- This edition: 8 pages, 150 exercises, same numbering and keys.
  Ex. 71 key unchanged (`Wrapped`, note `Jahresrückblick`).
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-de-es-dec07/`

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys (3rd arg) AND notes (4th arg), MUSTER text, captions, heads,
box titles/items, chart labels, table rows, P7 lesson paras/examples,
clinic wrong/right sentences, `label`/`invite`/reader letter, teaser,
P8 writing prompt, `— SEITE n —` separators, P8 keys header German parts.

Translated: bridges/glosses (German term kept, explanation in Spanish),
vocab `words` lists (term kept, gloss in Spanish), P7 `tb` explanations
after `=`, clinic notes (3rd element), P7 intro at y=262, `defer`,
word-of-week explanation, phrases second elements, masthead/tagline/top
strip, "Más en la página 3", "Más en las páginas 3 y 7", BLITZQUIZ caption,
"Respuestas en la página 8", "Los datos de la semana", etvous
("¿Y usted? … ¡Escriba dos frases en alemán!"), instr + type labels.
Spanish forms follow the W50 de-es edition where they exist.

- Type labels: Lückentext→Texto con huecos, Multiple Choice→Opción
  múltiple, Richtig oder falsch→Verdadero o falso, Satzbau→Construcción
  de oraciones, Umschreiben→Reescritura, Wortpaare→Emparejamiento,
  Dialog→Diálogo, Schreiben→Redacción.
- instr: Ergänzen→Completa, Rechnen→Calcula, Entscheiden→Decide,
  Ordnen→Ordena, Ordnen Sie zu→Relaciona, Umschreiben→Reescribe.
- Furniture: footer `Die Lucerna　SEMANARIO ALEMÁN VOL.8　TEXTOS EN ALEMÁN
  EXPLICACIONES EN ESPAÑOL` + `Página {n} de {total}`; gloss prefix
  `Nota — `; top strip `WÖCHENTLICH AUF DEUTSCH　CADA SEMANA`;
  subtitle `SEMANARIO ALEMÁN　VOL.8　CUARTO ADVIENTO Y FINAL DE BALONMANO`;
  tagline `TEXTOS EN ALEMÁN　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA
  LOS LECTORES HISPANOHABLANTES`; P8 band `ÜBUNGEN & ANTWORTEN　Ejercicios
  & respuestas` / `SCHLUSSTEST　Prueba final　Alle Antworten unten auf dieser
  Seite　Todas las respuestas al final de esta página`; MUSTER label
  `MUSTER　Texto modelo (100 palabras)`; ANTWORTEN header
  `ANTWORTEN　TODAS LAS RESPUESTAS CON NOTAS BREVES (PÁGINAS 1–8)`.

Applied via `scratch-fanout-de-es-dec07/apply_map_es.py` (120 rules, each
asserting its exact pre-count; idempotent). Registry freeze check over all
`ex()`/`match_set()`/`reg_ex()` calls: 0 frozen mismatches (page/level/key/
note identical 150/150 vs core).

## Build steps

Venv python (cairosvg lives only there):
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`

1. Scratch build copy at `scratch-fanout-de-es-dec07/build/` (content*.py,
   bslib4.py, svglib.py, run.py, render.py, render_serial.py, verify.py,
   assets/). Repoint the COPY's `verify.py` BUILD line to the scratch build
   dir (the edition's `verify.py` keeps the edition path). Run `run.py`/
   `verify.py` ONLY in the scratch copy, NEVER in the edition dir (an
   in-place run rewrites the shipped SVGs). NOTE: the first build's
   `run.py` run left an EMPTY `svg/` dir in the edition dir (no files);
   the edition SVGs were copied in from the build copy afterwards and
   hash-verified identical (see §5).
2. `run.py` (detached `nohup`, ~2 min; exceeds the ~180 s exec cap):
   require 0 FLOW OVERFLOW / TOO WIDE, TOTAL 150, P8-keys flow end
   inside 2560. Final: P1-headline 1836, P1-quiz 2486, P2-feature 1388,
   P2-ex 2270, P3-main 1345, P3-ex 2135, P4-ex 2283, P5-ex 2220,
   P6-ex 2315, P7 col3 1454.5, P8-battery 1274, P8-keys 2327.
   Last baseline on the rendered P8 card: y=2559.1 (`— SEITE 6 —`
   separator; last keys-text baseline 2551.96) — inside the 2560 guide,
   footer rule at 2596 gives 36.9 clearance; identical to the core and
   to de-en (frozen keys geometry).
3. Registry dump in the build copy → `scratch-…/registry.json`;
   compare vs `registry-core.json` (page/level/key/note identical
   150/150; types differ legitimately by the translated labels).
4. `verify.py` in the build copy (detached); require rc=0.
5. Render under the shared lock
   (`/home/hatch/workspace/weekly-git/tools/render.lock.d/`): claim ONLY
   with a single `&&`-chained command + EXIT trap releasing only if this
   agent created the lock; 3-line owner.txt (`agent:`/`pid:`/`start:`);
   on mkdir failure sleep and re-check; NEVER touch another holder's
   lock; stale-lock removal only if owner.txt is >30 min old AND the
   owner PID is verified dead; foreground 5-second tight poll allowed
   when 2-minute polling repeatedly misses. Check free memory ≥500 MB
   first. `render_serial.py` per page + `pdf` merge, then
   `webpdf.py svg/ Die-Lucerna-VOL8-de-es.web.pdf` (first arg is the SVG
   directory, not the print PDF). Driver:
   `scratch-…/render_driver.sh` (all 8 cards).
6. Gates (logs in scratch dir): `freeze.py baseline` (core re-render),
   `freeze.py diff` core-svg vs edition-svg, `p8.py extract` +
   `p8.py compare`, `occlusion_audit.py`, `pdftotext` print vs web (one
   explicit file each, stdout `-`).
7. Export `.text.md` via
   `scratch-…/export_text_fanout_de_es.py` (writes
   `2026-w51-de-es.text.md` into the edition dir; cross-checks the
   registry vs core).
8. Visual proofread round 1 on the rendered cards (all 8 + P8 keys at
   2× + P2 fix region at 2×); see `proofread-round1.md`.
9. Copy final `svg/`, `cards/`, print PDF, web PDF into the edition dir.

NEVER edit `.py` build sources with `muse.write`/`muse.edit` (they strip
bracketed text and flatten indentation); use exec Python replacements
only. NEVER pass a glob to `pdftotext`.

## Fixes made in this edition

1. **P2 RECHNEN rule cut through `Jahr.` (occlusion LINEX, found on the
   first build).** `content12.py`: `dy = max(sy3 + sh + 26, 1545)` —
   below the col-3 boxes AND below the P2 feature flow (bottom 1540),
   whose col-0 last line (`Jahr.`, baseline y=1518.1, ink to ~1525) must
   be cleared by the full-width rule at `dy-12` (now 1533, ~8 clear).
   In the core the col-3 boxes were tall enough (dy 1550, rule 1538) to
   clear by luck; the shorter Spanish UND SIE box pulled dy to 1519.6,
   rule 1507.6, through `Jahr.`. A higher floor (1566) was known from
   de-en to overflow the P2 exercises flow (the match_set no longer fit
   col 3), so the floor stays at the minimum that clears. Rebuilt,
   re-rendered P2 + both PDFs, re-ran all gates, confirmed visually at
   2×. Full record in `FIX-LOG.md`.
2. **Export script stub** (`export_text_fanout_de_es.py`, adapted from the
   de-en exporter): the de content files read `Flow.y` (content34.py,
   content8.py) and `flow.p` / `flow.x` / `flow.w` / `flow._fit`
   (content8.py helpers), which the en-es stub lacked. The stub Flow
   now tracks `y` (nominal advances), `p`, `tag`, `ci`, `x`/`w`
   properties, and a no-op `_fit`. (The `P8 image height -2813.0` line
   in `export.log` is a stub-arithmetic artifact; text export only.)
3. **Render driver killed by a runtime restart** (no product impact): the
   first driver died ~17:47:57Z mid-poll before rendering anything;
   restarted with `setsid nohup`, rendered all 8 cards + both PDFs rc=0,
   released the lock 17:57:37Z. See `FIX-LOG.md`.

## Gates (final build, 2026-12-07)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE; P8-keys 2327; last
  baseline on the rendered P8 card 2559.1 (inside the 2560 guide).
- `verify.py`: rc=0 — TOTAL 150, numbering continuous, SVGs
  byte-identical after verify run, style audit clean, P7 verbatim 2×
  each, no forbidden terms, no CJK, Spanish footer + `Página N de 8` on
  all 8 pages, MUSTER label + 100 words, P8 floor 9.75pt, registry
  freeze OK 150/150.
- `freeze.py baseline` (core re-render): 8/8 SVGs byte-identical.
- `freeze.py diff` core vs edition: rc=0; added CJK only U+3000
  separators (6); 256 added Latin strings, all explanation-layer /
  furniture, reviewed string by string (see
  `freeze-diff-adjudication.txt`); removed strings all German
  furniture / explanations — no article text, no keys, no notes removed.
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- `occlusion_audit.py`: 0 flags (selftest OK).
- `pdftotext` print vs web: byte-identical (46,936 bytes each; layout
  104,488 bytes each).
- Registry vs core: page/level/key/note identical 150/150.
- `.text.md` export: 49,901 bytes, 150 exercises, registry keydiff [].
- Weekday check re-verified after translation (`date -d`,
  Europe/Berlin): all pairs correct (see `proofread-round1.md`).
- Junction-spacing check: no 0-gap / touching junction; footer U+3000
  separators measure a full 17-unit blank glyph (12.75pt clear gap);
  occlusion TEXTX 0 flags.
- `checks.py`: no such file ships with the W51 core (only W45-era
  `checks.py` files exist in the repo); the W51 gate set is `verify.py`
  + the shared tools above, all green. The sibling de-en edition ran
  the same gate set with no `checks.py` either.

## Final files (SHA-256, lowercase)

- Print `Die-Lucerna-VOL8-de-es.pdf`: 7,434,447 B,
  `8199fbfe7045cc0a4795d78ff160ff79908884f3aaf7d0be98d37670c380f506`
- Web `Die-Lucerna-VOL8-de-es.web.pdf`: 1,199,356 B,
  `d4f7f151e007763e61bc9a4c528316dbf2c008001480a95741febd70caa110ea`
- `2026-w51-de-es.text.md`: 49,901 B,
  `9b9b64483fd3ea424478056010001b8413324c039eee015d2a17d8c5c810f211`
- SVG hashes (first 8 hex): P1 `f6f6dcd3`, P2 `89e7291b`, P3 `504bb2f5`,
  P4 `8f1e1aee`, P5 `3d0eaea7`, P6 `84f3b08e`, P7 `a559bdaf`, P8 `842c74dc`
  (identical between the scratch build copy and the edition dir).

## TO-FILL (6, carried verbatim from the core)

Handball final + semi results, MD14 results, Darts-WM R1 results,
Bundesrat Pflege decision result, Sachsen-Anhalt vote result, real
reader letters. Nothing invented; no temperatures added. P7 LESERBRIEFE
carries the editor's example + disclosure (no real letters had arrived
by press time).

## Notes

- Core has NO `.text.md` at core stage (fan-out generates it) — not a
  defect.
- NO commit, NO push. Week 2026-w51 only; nothing under
  `production/2026-w50/`, `issues/`, `covers/`, `hidden_files/w50/`
  was touched.
- Render products (svg/cards/PDFs) are kept in this production dir as
  working state, same as the sibling W51 fan-outs; they are not
  committed (insert strips render products per the 2026-12-04 rule).
- The P3 exercise-B word bank split across columns is the inherited core
  cosmetic N1 (all 5 words present, no overlap) — recorded, not repaired.
