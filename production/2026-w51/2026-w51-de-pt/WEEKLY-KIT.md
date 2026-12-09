# WEEKLY-KIT — 2026-w51-de-pt

German target, Portuguese reader explanations. Lucerna Weekly VOL.8,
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
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-de-pt-dec09/`

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys (3rd arg) AND notes (4th arg), MUSTER text, captions, heads,
box titles/items, chart labels, table rows, P7 lesson paras/examples,
clinic wrong/right sentences, `label`/`invite`/reader letter, teaser,
P8 writing prompt, `— SEITE n —` separators, P8 keys header German parts.

Translated: bridges/glosses (German term kept, explanation in Portuguese),
vocab `words` lists (term kept, gloss in Portuguese), P7 `tb` explanations
after `=`, clinic notes (3rd element), P7 intro at y=262, `defer`,
word-of-week explanation, phrases second elements, masthead/tagline/top
strip, "Mais na página 3", "Mais nas páginas 3 e 7", BLITZQUIZ caption
unchanged (German), "Respostas na página 8", "Os dados da semana", etvous
("E tu? … Escreve duas frases em alemão!"), instr + type labels.

- Type labels (×PT precedents, W51 en-pt): Completar a frase→Cloze (ex),
  Texto com lacunas→Cloze (reg_ex, P8), Escolha múltipla→Multiple choice,
  Verdadeiro ou falso→True or false, Construção de frases→Sentence
  building, Ligar as palavras→Matching (type + instr, en-pt precedent),
  Diálogo→Dialogue, Redação→Writing (en-pt precedent),
  Reescrita→Rewrite (type).
- instr (infinitives, en-pt precedent): Preencher→Fill in,
  Calcular→Calculate, Decidir→Decide, Ordenar→Order,
  Ligar as palavras→Match them up, Reescrever→Rewrite.
- Furniture: footer `Die Lucerna　SEMANÁRIO ALEMÃO VOL.8　TEXTOS EM ALEMÃO
  EXPLICAÇÕES EM PORTUGUÊS` + `Página {n} de {total}` (tables.json pt
  column template; en-pt ships singular TEXTO EM INGLÊS, this edition
  follows the template plural TEXTOS EM, as de-es does with TEXTOS EN);
  gloss prefix `Nota — `; top strip `WÖCHENTLICH AUF DEUTSCH　UM NÚMERO
  POR SEMANA`; subtitle `SEMANÁRIO ALEMÃO　VOL.8　QUARTO ADVENTO E FINAL
  DE ANDEBOL`; tagline `TEXTOS EM ALEMÃO　EXPLICAÇÕES EM PORTUGUÊS — A
  EDIÇÃO PARA OS LEITORES DE LÍNGUA PORTUGUESA` (en-pt shipped form);
  P8 band `ÜBUNGEN & ANTWORTEN　Exercícios e respostas` /
  `SCHLUSSTEST　Teste final　Alle Antworten unten auf dieser Seite
  Todas as respostas no fim desta página`; MUSTER label `MUSTER　Texto
  modelo (100 palavras)`; ANTWORTEN header `ANTWORTEN　TODAS AS RESPOSTAS
  COM NOTAS CURTAS (PÁGINAS 1–8)`; `Options:`→`Opções:`.
- Voice: European Portuguese, `tu` forms (`Lê`, `Completa`, `Escreve`),
  as in W51 en-pt. `andebol` (PT-PT) for handball.

Applied via `scratch-fanout-de-pt-dec09/apply_map.py` (131 rules, each
asserting its exact pre-count; 2 rules fixed after the first run —
content8 `"Rewrite"` type needed the `, "Rewrite", ` context (8 hits:
4 type + 4 instr) and bslib4's page line was already the de-en English
form `Page {n} of {total}`). AST freeze check over all
`ex()`/`match_set()`/`reg_ex()` calls: 0 frozen mismatches (registry
freeze OK 150/150, see Gates).

## Build steps

Venv python (cairosvg lives only there):
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`

1. Scratch build copy at `scratch-fanout-de-pt-dec09/build/` (content*.py,
   bslib4.py, svglib.py, run.py, render.py, render_serial.py, verify.py,
   dump_reg.py, assets/). Repoint the COPY's `verify.py` BUILD line to
   the scratch build dir (the edition's `verify.py` keeps the edition
   path). Run `run.py`/`checks.py` ONLY in the scratch copy, NEVER in
   the edition dir (an in-place run rewrites the shipped SVGs).
2. `run.py` (detached `nohup`, ~2 min): require 0 FLOW OVERFLOW / TOO
   WIDE, TOTAL 150, P8-keys flow end inside 2560. Final: P1-headline
   1836, P1-quiz 2486, P2-feature 1418, P2-ex 2270, P3-main 1374, P3-ex
   2287, P4-ex 2283, P5-ex 2220, P6-ex 2315, P7 col3 1484, P8-battery
   1274, P8-keys 2327. (P3-ex 2287 vs de-en 1984: Portuguese bridges
   wrap longer + P3-main ends 59 lower, shifting the exercises start;
   still 273 clear of the 2560 bottom, no overflow; P3 visually
   proofread — see proofread-round1.md.)
3. `dump_reg.py` in the build copy → `scratch-…/registry.json`;
   compare vs `registry-core.json` (page/level/key/note identical
   150/150; types differ legitimately by the translated labels).
   `registry-core.json` was regenerated from a scratch copy of core-de
   (`scratch-…/core-copy/` + `dump_core_reg.py`); core-de itself was
   never touched (freeze baseline re-hashed the shipped core SVGs
   unchanged).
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
   `webpdf.py svg/ Die-Lucerna-VOL8-de-pt.web.pdf` (first arg is the SVG
   directory, not the print PDF). Drivers:
   `scratch-…/render_driver.sh` (all 8 cards + pdf + webpdf) and
   `scratch-…/render_wait.sh` (waits for a ≥650 MB memory window, then
   runs the driver once).
6. Gates (logs in scratch dir): `freeze.py baseline` (core re-render),
   `freeze.py diff` core-svg vs edition-svg, `p8.py extract` +
   `p8.py compare`, `occlusion_audit.py`, `pdftotext` print vs web
   (one explicit file each, stdout `-`).
7. Export `.text.md` via
   `scratch-…/export_text_fanout_de_pt.py` (writes
   `2026-w51-de-pt.text.md` into the edition dir; cross-checks the
   registry vs core). No `append_answers.py` was used (its fullwidth-
   bracket bug is therefore not in play); item 150 verified directly
   against the registry: `150. [B1] Redação — offene Aufgabe
   (frei bewerten)`.
8. Web PDF slimming: `tools/flate_to_jpeg.py <web.pdf> <web.slim.pdf>
   --quality 80`, then `pdfimages -list` + pikepdf verify 5/5
   DCTDecode, 0 Flate; pdftotext web vs print byte-identical; render
   diff ≤0.0005; P8 clean; 8 pages. Record in `SLIM-LOG.md`.
9. Visual proofread round 1 on the rendered cards (all 8 + P8 keys at
   2×); see `proofread-round1.md`.
10. Copy final `svg/`, `cards/`, print PDF, web PDF into the edition dir.

NEVER edit `.py` build sources with `muse.write`/`muse.edit` (they strip
bracketed text and flatten indentation); use exec Python replacements
only. NEVER pass a glob to `pdftotext`.

## Fixes made in this edition

1. **P2 RECHNEN rule floor kept at 1545** (de-en fix carried over):
   `content12.py`: `dy = max(sy3 + sh + 26, 1545)` — below the col-3
   boxes AND below the P2 feature flow (bottom 1540), whose col-0 last
   line (`Jahr.`, ink to y≈1518.3) must be cleared by the full-width
   rule at `dy-12` (now 1533, ~15 clear). Comment reworded for the
   Portuguese UND SIE box; floor unchanged. Verified by the occlusion
   audit (0 LINEX flags) and visually at 2×.
2. **Export script stub** (`export_text_fanout_de_pt.py`, adapted from
   the en-core exporter + de-en fixes): the de content files read
   `Flow.y` (content34.py, content7.py, content8.py) and `flow.p` /
   `flow.x` / `flow.w` / `flow._fit` (content8.py helpers), so the stub
   Flow tracks `y` (nominal advances), `p`, `tag`, `ci`, `x`/`w`
   properties, and a no-op `_fit`. (The `P8 image height 47.0` line in
   `export.log` is a stub-arithmetic artifact; text export only.)

## Gates (final build, 2026-12-09)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE; P8-keys 2327.
- `verify.py`: rc=0 — TOTAL 150, numbering continuous, SVGs
  byte-identical after verify run, style audit clean, P7 verbatim 2×
  each, no forbidden terms, no CJK, Portuguese footer + `Página N de 8`
  on all 8 pages, MUSTER label + 100 words, P8 floor 9.75pt, registry
  freeze OK 150/150.
- `freeze.py baseline` (core re-render): 8/8 SVGs byte-identical;
  shipped core SVGs unchanged by the run.
- `freeze.py diff` core vs edition: rc=0; added CJK only U+3000
  separators (6); 253 added Latin strings, all explanation-layer /
  furniture — every added string verified as a substring of an
  apply_map NEW string (except 5 `Nota — ` gloss-prefix runs, the
  bslib4 gloss prefix); every removed string verified as a substring
  of a core-de replaced string (see `check_freeze_coverage.py`).
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- `occlusion_audit.py`: 0 flags (selftest OK).
- `pdftotext` print vs web: byte-identical (46,788 B each).
- Registry vs core: page/level/key/note identical 150/150.
- `.text.md` export: 49,688 bytes, 150 exercises, registry match True
  (124 EXERCISE + 24 MATCH lines, same structure as de-en).
- Visual proofread round 1: see `proofread-round1.md`.
- Weekday check re-verified after translation (`date -d`,
  Europe/Berlin): all pairs correct.

## Final files (SHA-256, lowercase)

- Print `Die-Lucerna-VOL8-de-pt.pdf`: 7,435,645 B, `1a9dd4ec31a29990fce5f0c0be40891f36fe9956b8e6feb467b7d7af8104f0ad`
- Web `Die-Lucerna-VOL8-de-pt.web.pdf`: 354,274 B, `993afd831df3871d416ffeb40d021ca51092347b1e9eacf49d241518e1e2717f`
- `2026-w51-de-pt.text.md`: 49,688 B, `2509b1d27c59f19c04812edaeadadbae512c35e71730221a7a5a5a928457d0b2`
- `ABSTRACT.txt`: 399 B, `5f5f7fef857dddc82885dbfc4a1b37efcae1ad0d06c62c70a5dc0565e2419ee6`

## TO-FILL (6, carried verbatim from the core)

Handball final + semi results, MD14 results, Darts-WM R1 results,
Bundesrat Pflege decision result, Sachsen-Anhalt vote result, real
reader letters. Nothing invented; no temperatures added.

## Notes

- Core has NO `.text.md` at core stage (fan-out generates it) — not a
  defect.
- NO commit, NO push. Week 2026-w51 only; nothing under
  `production/2026-w50/`, `issues/`, `covers/`, `hidden_files/w50/`
  was touched. core-de untouched (verified by freeze baseline
  re-hash); weekly-direct untouched.
- Render products (svg/cards/PDFs) are kept in this production dir as
  working state, same as the sibling W51 fan-outs; they are not
  committed (insert strips render products per the 2026-12-04 rule).
- Render was delayed by VM memory pressure (available RAM repeatedly
  <500 MB during the W51 push peak; the driver correctly aborted twice
  rather than rendering under the threshold; `render_wait.sh` waited
  for a ≥650 MB window).
