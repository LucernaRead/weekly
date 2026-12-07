# WEEKLY-KIT — 2026-w51-de-en

German target, English reader explanations. Lucerna Weekly VOL.8,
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
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-de-en-dec07/`

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys (3rd arg) AND notes (4th arg), MUSTER text, captions, heads,
box titles/items, chart labels, table rows, P7 lesson paras/examples,
clinic wrong/right sentences, `label`/`invite`/reader letter, teaser,
P8 writing prompt, `— SEITE n —` separators, P8 keys header German parts.

Translated: bridges/glosses (German term kept, explanation in English),
vocab `words` lists (term kept, gloss in English), P7 `tb` explanations
after `=`, clinic notes (3rd element), P7 intro at y=262, `defer`,
word-of-week explanation, phrases second elements, masthead/tagline/top
strip, "More on page 3", "More on pages 3 and 7", BLITZQUIZ caption,
"Answers on page 8", "The data of the week", etvous
("And you? … Write two sentences in German!"), instr + type labels.

- Type labels: Lückentext→Cloze, Multiple Choice→Multiple choice,
  Richtig oder falsch→True or false, Satzbau→Sentence building,
  Umschreiben→Rewrite, Wortpaare→Matching, Dialog→Dialogue,
  Schreiben→Writing.
- instr: Ergänzen→Fill in, Rechnen→Calculate, Entscheiden→Decide,
  Ordnen→Order, Ordnen Sie zu→Match them up, Umschreiben→Rewrite.
- Furniture: footer `Die Lucerna　GERMAN WEEKLY VOL.8　TEXT IN GERMAN
  EXPLANATIONS IN ENGLISH` + `Page {n} of {total}`; gloss prefix
  `Note — `; top strip `WÖCHENTLICH AUF DEUTSCH　ONE ISSUE A WEEK`;
  subtitle `GERMAN WEEKLY　VOL.8　FOURTH ADVENT AND HANDBALL FINAL`;
  tagline `TEXT IN GERMAN　EXPLANATIONS IN ENGLISH — THE EDITION FOR
  ENGLISH-SPEAKING READERS`; P8 band `ÜBUNGEN & ANTWORTEN　Exercises &
  answers` / `SCHLUSSTEST　Final test　Alle Antworten unten auf dieser
  Seite　All answers at the bottom of this page`; MUSTER label
  `MUSTER　Model text (100 words)`; ANTWORTEN header
  `ANTWORTEN　ALL ANSWERS WITH SHORT NOTES (PAGES 1–8)`.

Applied via `scratch-fanout-de-en-dec07/apply_map.py` (120 rules, each
asserting its exact pre-count; idempotent). AST freeze check over all
`ex()`/`match_set()`/`reg_ex()` calls: 0 frozen mismatches.

## Build steps

Venv python (cairosvg lives only there):
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`

1. Scratch build copy at `scratch-fanout-de-en-dec07/build/` (content*.py,
   bslib4.py, svglib.py, run.py, render.py, render_serial.py, verify.py,
   dump_reg.py, assets/). Repoint the COPY's `verify.py` BUILD line to
   the scratch build dir (the edition's `verify.py` keeps the edition
   path). Run `run.py`/`checks.py` ONLY in the scratch copy, NEVER in
   the edition dir (an in-place run rewrites the shipped SVGs).
2. `run.py` (detached `nohup`, ~2 min; exceeds the ~180 s exec cap):
   require 0 FLOW OVERFLOW / TOO WIDE, TOTAL 150, P8-keys flow end
   inside 2560. Final: P1-headline 1836, P1-quiz 2486, P2-feature 1388,
   P2-ex 2270, P3-main 1315, P3-ex 1984, P4-ex 2283, P5-ex 2220,
   P6-ex 2315, P7 col3 1425, P8-battery 1274, P8-keys 2327.
3. `dump_reg.py` in the build copy → `scratch-…/registry.json`;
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
   `webpdf.py svg/ Die-Lucerna-VOL8-de-en.web.pdf` (first arg is the SVG
   directory, not the print PDF). Drivers:
   `scratch-…/render_driver.sh` (all 8 cards) and
   `scratch-…/render_fix_p2.sh` (P2 card only, after the fix).
6. Gates (logs in scratch dir): `freeze.py baseline` (core re-render),
   `freeze.py diff` core-svg vs edition-svg, `p8.py extract` +
   `p8.py compare`, `occlusion_audit.py`, `boxtitle_check.py` /
   `spill_sweep.py` as needed, `pdftotext` print vs web (one explicit
   file each, stdout `-`).
7. Export `.text.md` via
   `scratch-…/export_text_fanout_de_en.py` (writes
   `2026-w51-de-en.text.md` into the edition dir; cross-checks the
   registry vs core).
8. Visual proofread round 1 on the rendered cards (all 8 + P8 keys at
   2×); see `proofread-round1.md`.
9. Copy final `svg/`, `cards/`, print PDF, web PDF into the edition dir.

NEVER edit `.py` build sources with `muse.write`/`muse.edit` (they strip
bracketed text and flatten indentation); use exec Python replacements
only. NEVER pass a glob to `pdftotext`.

## Fixes made in this edition

1. **P2 RECHNEN rule cut through `Jahr.` (occlusion LINEX, found on the
   first build).** `content12.py`: `dy = max(sy3 + sh + 26, 1545)` —
   below the col-3 boxes AND below the P2 feature flow (bottom 1540),
   whose col-0 last line (`Jahr.`, ink to y≈1518.3) must be cleared by
   the full-width rule at `dy-12` (now 1533, ~15 clear). In the core
   the col-3 boxes were tall enough (dy 1550, rule 1538) to clear by
   luck; the shorter English UND SIE box pulled dy to 1519.6, rule
   1507.6, through `Jahr.`. A higher floor (1566) was tried first and
   overflowed the P2 exercises flow (the 395-unit match_set no longer
   fit col 3), so the floor stays at the minimum that clears.
   Rebuilt, re-rendered P2 + both PDFs, re-ran all gates, confirmed
   visually at 2×.
2. **Export script stub** (`export_text_fanout_de_en.py`, adapted from the
   en-es exporter): the de content files read `Flow.y` (content34.py,
   content8.py) and `flow.p` / `flow.x` / `flow.w` / `flow._fit`
   (content8.py helpers), which the en-es stub lacked. The stub Flow
   now tracks `y` (nominal advances), `p`, `tag`, `ci`, `x`/`w`
   properties, and a no-op `_fit`. (The `P8 image height -2813.0` line
   in `export.log` is a stub-arithmetic artifact; text export only.)

## Gates (final build, 2026-12-07)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE; P8-keys 2327.
- `verify.py`: rc=0 — TOTAL 150, numbering continuous, SVGs
  byte-identical after verify run, style audit clean, P7 verbatim 2×
  each, no forbidden terms, no CJK, English footer + `Page N of 8` on
  all 8 pages, MUSTER label + 100 words, P8 floor 9.75pt, registry
  freeze OK 150/150.
- `freeze.py baseline` (core re-render): 8/8 SVGs byte-identical.
- `freeze.py diff` core vs edition: rc=0; added CJK only U+3000
  separators (6); 247 added Latin strings, all explanation-layer /
  furniture, reviewed string by string; removed strings all German
  furniture / explanations.
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- `occlusion_audit.py`: 0 flags (selftest OK).
- `pdftotext` print vs web: byte-identical (103,431 bytes each).
- Registry vs core: page/level/key/note identical 150/150.
- `.text.md` export: 48,423 bytes, 150 exercises, registry keydiff [].
- Visual proofread round 1: 0 issues — see `proofread-round1.md`.
- Weekday check re-verified after translation (`date -d`,
  Europe/Berlin): all pairs correct.

## Final files (SHA-256, lowercase)

- Print `Die-Lucerna-VOL8-de-en.pdf`: 7,430,006 B,
  `54767a8cdf3c24c8fd0257f75f24365a6f62bff0295731ea308eb44318a4c7fd`
- Web `Die-Lucerna-VOL8-de-en.web.pdf`: 1,194,957 B,
  `3cfb393b8003e191a56577799933feda8b008f9a627c6c96446f6bebc8852833`
- `2026-w51-de-en.text.md`: 48,423 B,
  `c1e64dc3010ef9fda810e4195fbc33358288e13ad1e1ab343beb8eab707af3be`

## TO-FILL (6, carried verbatim from the core)

Handball final + semi results, MD14 results, Darts-WM R1 results,
Bundesrat Pflege decision result, Sachsen-Anhalt vote result, real
reader letters. Nothing invented; no temperatures added.

## Notes

- Core has NO `.text.md` at core stage (fan-out generates it) — not a
  defect.
- NO commit, NO push. Week 2026-w51 only; nothing under
  `production/2026-w50/`, `issues/`, `covers/`, `hidden_files/w50/`
  was touched.
- Render products (svg/cards/PDFs) are kept in this production dir as
  working state, same as the sibling W51 fan-outs; they are not
  committed (insert strips render products per the 2026-12-04 rule).
