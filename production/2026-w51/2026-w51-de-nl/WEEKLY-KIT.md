# WEEKLY-KIT — 2026-w51-de-nl

German target, Dutch reader explanations. Lucerna Weekly VOL.8,
week 14–20 December 2026. Fan-out of FINAL core `core-de` (6 de
editions published: de-en, de-es, de-fr, de-it, de-ja, de-ko).

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-de/`
  - Print 7,428,649 B,
    SHA-256 `cc4747e5988dfa8b6ecc26e4349ecdf1dba219245d0360e4e3276b90b2839b5d`
  - Web 1,193,560 B,
    SHA-256 `1a85075675f315d10bbee968f27be59456519e09f94b08020b844c8856b88bd0`
  - 150 exercises (A2 69 / B1 68 / B2 13); MUSTER 100 words.
    Lead: «Vier Kerzen, ein Finale». 6 TO-FILL.
- Donor reference: `2026-w51-de-en` (same-week, same-core fan-out,
  FINAL). Method: copy the de-en build sources, then apply an EN→NL
  translation map, mirroring de-en's own German→English `apply_map.py`
  (120 rules). The de-en scratch dir was cleaned after publishing; its
  `apply_map.py` survives read-only at
  `hidden_files/w51/preserved-cleanup-2026-12-08/scratch-fanout-de-en-dec07/apply_map.py`.
- This edition: 8 pages, 150 exercises, same numbering and keys.
  Ex. 71 key unchanged (`Wrapped`, note `Jahresrückblick`).
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-de-nl-dec09/`

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys (3rd arg) AND notes (4th arg), MUSTER text, captions, heads,
box titles/items, chart labels, table rows, P7 lesson paras/examples,
clinic wrong/right sentences, `label`/`invite`/reader letter, teaser,
P8 writing prompt, `— SEITE n —` separators, P8 keys header German parts.

Translated: bridges/glosses (German term kept, explanation in Dutch),
vocab `words` lists (term kept, gloss in Dutch), P7 `tb` explanations
after `=`, clinic notes (3rd element), P7 intro at y=262, `defer`,
word-of-week explanation, phrases second elements, masthead/tagline/top
strip, "More on page 3", "More on pages 3 and 7", BLITZQUIZ caption,
"Answers on page 8", "The data of the week", etvous
("En u? … Schrijf twee zinnen in het Duits!"), instr + type labels.

- Type labels (registry/`.text.md` only, not printed):
  Lückentext→Invuloefening, Multiple Choice→Meerkeuze,
  Richtig oder falsch→Juist of onjuist, Satzbau→Zinnen bouwen,
  Umschreiben→Herschrijven, Wortpaare→Woorden koppelen,
  Dialog→Dialoog, Schreiben→Schrijven.
- instr (printed): Ergänzen→Vul in, Rechnen→Bereken,
  Entscheiden→Beslis, Ordnen→Ordenen, Ordnen Sie zu→Koppel de woorden,
  Umschreiben→Herschrijf.
- Furniture: footer `Die Lucerna　DUITS WEEKBLAD VOL.8　TEKSTEN IN HET
  DUITS　UITLEG IN HET NEDERLANDS` + `Pagina {n} van 8`; gloss prefix
  `Uitleg — `; top strip `WÖCHENTLICH AUF DEUTSCH　ELKE WEEK EEN
  NUMMER`; subtitle `DUITS WEEKBLAD　VOL.8　VIERDE ADVENT EN
  HANDBALFINALE`; tagline `TEKSTEN IN HET DUITS　UITLEG IN HET
  NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS`; P8 band
  `ÜBUNGEN & ANTWORTEN　Oefeningen en antwoorden` / `SCHLUSSTEST
  Eindtoets　Alle Antworten unten auf dieser Seite　Alle antwoorden
  onderaan deze pagina`; MUSTER label `MUSTER　Modeltekst (100
  woorden)`; ANTWORTEN header `ANTWORTEN　ALLE ANTWOORDEN MET KORTE
  UITLEG (PAGINA'S 1–8)`; `Answers on page 8`→`Antwoorden op pagina 8`;
  `Options:`→`Opties:`.

Applied via `scratch-fanout-de-nl-dec09/apply_map_nl.py` (121 rules, 286
replacements, each rule asserting its exact pre-count; idempotent).
Leftover-English grep over content*.py + bslib4.py after the map: empty.
AST freeze check over all `ex()`/`match_set()`/`reg_ex()` calls: 0
frozen mismatches.

Dutch conventions grounded in `tools/tables.py furniture nl --target de
--week 2026-w51` and shipped W51 `*-nl` siblings (chiefly
`2026-w51-en-nl`). Sibling `*-nl` type/instr labels vary by builder (no
single W51 standard); the labels above follow the majority/en-nl
precedent.

## Build steps

Venv python (cairosvg lives only there):
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`

1. Scratch build copy at `scratch-fanout-de-nl-dec09/build/` (content*.py,
   bslib4.py, svglib.py, run.py, render.py, render_serial.py, verify.py,
   dump_reg.py, assets/). Repoint the COPY's `verify.py` BUILD line to
   the scratch build dir (the edition's `verify.py` keeps the edition
   path). Run `run.py`/`checks.py` ONLY in the scratch copy, NEVER in
   the edition dir (an in-place run rewrites the shipped SVGs).
2. Regenerate `registry-core.json` from a scratch copy of core-de
   (`scratch-…/core-reg/`, assets symlinked; OUT is `__file__`-relative
   so core-de itself was never run in place).
3. `run.py`: require 0 FLOW OVERFLOW / TOO WIDE, TOTAL 150, P8-keys
   flow end inside 2560. Final: P1-headline 1836, P1-quiz 2486,
   P2-feature (col3 box4 ends 1493.6), P2-ex 2270, P3-ex 2135, P4-ex
   2283, P5-ex 2220 (P5-main ends 1062 — Dutch col-3 vocab box taller
   than core's 1032, within the 1080 bottom), P6-ex 2315, P7 col3
   1484.0, P8-battery 1274, P8-keys 2327.
4. `dump_reg.py` in the build copy → `scratch-…/registry.json`;
   compare vs `registry-core.json` (page/level/key/note identical
   150/150; types differ legitimately by the translated labels).
5. `verify.py` in the build copy; require rc=0.
6. Render under the shared lock
   (`/home/hatch/workspace/weekly-git/tools/render.lock.d/`): claim ONLY
   with a single `&&`-chained command + EXIT trap releasing only if this
   agent created the lock; 3-line owner.txt (`agent:`/`pid:`/`start:`);
   on mkdir failure sleep and re-check; NEVER touch another holder's
   lock; stale-lock removal only if owner.txt is >30 min old AND the
   owner PID is verified dead; foreground 5-second tight poll allowed
   when 2-minute polling repeatedly misses. Check free memory ≥500 MB
   first (render ran at 1197–1266 MB available). `render_serial.py` per
   page + `pdf` merge, then `webpdf.py svg/
   Die-Lucerna-VOL8-de-nl.web.pdf` (first arg is the SVG directory, not
   the print PDF). Driver: `scratch-…/render_driver.sh` (all 8 cards +
   both PDFs, 2026-12-09 18:26:01–18:26:37Z).
7. Slim the web PDF (de-ko lesson — `webpdf.py` embeds Flate raw pixels
   by default): measure first (`pdfimages -list` + pikepdf), then
   `tools/flate_to_jpeg.py … --quality 80`, then re-verify 5/5
   DCTDecode + `pdftotext` print vs slim byte-identical + P8 9.75pt on
   both + render diff ≤0.0005. See `SLIM-LOG.md`. The unslimmed copy is
   kept only in scratch as `web-unslimmed.pdf`.
8. Gates (logs in scratch dir): `freeze.py baseline` (core re-render),
   `freeze.py diff` core-svg vs edition-svg, `p8.py extract` +
   `p8.py compare`, `occlusion_audit.py`, `pdftotext` print vs web (one
   explicit file each, stdout `-`).
9. Export `.text.md` via
   `scratch-…/export_text_fanout_de_nl.py` (adapted from de-en's
   exporter; writes `2026-w51-de-nl.text.md` into the edition dir;
   cross-checks the registry vs core).
10. Visual proofread round 1 on the rendered cards (all 8 + P8 keys at
    2× + P2 RECHNEN region and P6 ZAHLEN box at 2×); see
    `proofread-round1.md`.
11. Copy final `svg/`, `cards/`, print PDF, web PDF into the edition dir.

NEVER edit `.py` build sources with `muse.write`/`muse.edit` (they strip
bracketed text and flatten indentation); use exec Python replacements
only. NEVER pass a glob to `pdftotext`. No files in `/tmp` (512 MB
tmpfs). The `append_answers.py` fullwidth-bracket bug did not apply
here: no re-export of Answers was done; the P8 keys come from the
registry via the build.

## Fixes inherited from de-en (kept verbatim)

**P2 RECHNEN rule cut through `Jahr.` (occlusion LINEX, found on the
first de-en build).** `content12.py`: `dy = max(sy3 + sh + 26, 1545)` —
below the col-3 boxes AND below the P2 feature flow (bottom 1540),
whose col-0 last line (`Jahr.`, ink to y≈1518.3) must be cleared by the
full-width rule at `dy-12` (now 1533, ~15 clear). In the core the col-3
boxes were tall enough (dy 1550, rule 1538) to clear by luck; the shorter
Dutch UND SIE box (like the English one) pulls dy down, so the floor
governs. Dutch col-3 box4 ends 1493.6. Confirmed visually at 2× in this
edition. (Comment in `content12.py` updated "shorter English" →
"shorter Dutch".)

**Export script stub** (`export_text_fanout_de_nl.py`, adapted from
de-en's exporter): the de content files read `Flow.y` (content34.py,
content8.py) and `flow.p` / `flow.x` / `flow.w` / `flow._fit`
(content8.py helpers), which the en-es stub lacked. The stub Flow now
tracks `y` (nominal advances), `p`, `tag`, `ci`, `x`/`w` properties, and
a no-op `_fit`. (The `P8 image height -2813.0` line in `export.log` is a
stub-arithmetic artifact; text export only.)

## Fixes made in this edition

None — no defect was found in the build, the gates, or the proofread
round. (One stray `__pycache__/svglib.cpython-312.pyc` created in the
edition dir by the export script's import was removed; de-en has none.)

## Gates (final build, 2026-12-09)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE; P8-keys 2327.
- `verify.py`: rc=0 — TOTAL 150, numbering continuous, SVGs
  byte-identical after verify run, style audit clean, P7 verbatim 2×
  each, no forbidden terms (44 checks, incl. HINWEIS, ERKLÄRUNGEN AUF
  DEUTSCH, Antworten auf Seite 8, Note —, EXPLANATIONS IN ENGLISH,
  Answers on page 8, Cloze, Multiple choice), no CJK, Dutch footer +
  `Pagina N van 8` on all 8 pages, top band no overlap (intervals
  88–322 / 714–1236 / 1508–1862), edition line width 1219.42 < 1774,
  P5 bars 706.8/489.6/582, P6 bars 288.2/864.6, MUSTER label + 100
  words, P8 floor 9.75pt, registry freeze OK 150/150.
- `freeze.py baseline` (core re-render): 8/8 SVGs byte-identical.
- `freeze.py diff` core vs edition: rc=0; added CJK only U+3000
  separators (6); 255 added Latin strings (p1 22, p2 31, p3 43, p4 26,
  p5 41, p6 24, p7 48, p8 20), all explanation-layer / furniture,
  reviewed string by string; removed strings all German furniture /
  explanations.
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- `occlusion_audit.py`: 0 flags (selftest OK).
- `pdftotext` print vs web (slimmed): byte-identical (46,545 B default,
  103,394 B `-layout`).
- Registry vs core: page/level/key/note identical 150/150.
- `.text.md` export: 48,802 bytes, 150 exercises, registry keydiff [].
- Visual proofread round 1: 0 issues — see `proofread-round1.md`.
- Weekday check re-verified after translation (`date -d`,
  Europe/Berlin): all pairs correct.

## Final files (SHA-256, lowercase)

- Print `Die-Lucerna-VOL8-de-nl.pdf`: 7,428,844 B,
  `54f1697aec39b9dfcff70a7d8c8456f012d1795ae42c129a4fdef21895ff0850`
- Web `Die-Lucerna-VOL8-de-nl.web.pdf` (slimmed): 347,511 B,
  `adbc6f87245fb22ce759caa1a38b848a45352b7c9ba31b54776f9a9f32020f29`
- `2026-w51-de-nl.text.md`: 48,802 B,
  `9f7c08773bcb6edffb171794b7dc3812b253ff12bbcd858ae6fb92eb1e11458b`
- `ABSTRACT.txt`: 386 B,
  `f9c3d9939cf9b6549cc7e6b16f8f0b22ae0638505b4a776f83278b4adb53b56e`

## TO-FILL (6, carried verbatim from the core)

Handball final + semi results, MD14 results, Darts-WM R1 results,
Bundesrat Pflege decision result, Sachsen-Anhalt vote result, real
reader letters. Nothing invented; no temperatures added.

## Notes

- Core has NO `.text.md` at core stage (fan-out generates it) — not a
  defect.
- NO commit, NO push. Week 2026-w51 only; nothing under
  `production/2026-w50/`, `issues/`, `covers/`, `hidden_files/w50/`,
  `weekly-git/.git`, `weekly-rebase`, `weekly-direct` was touched.
- Render products (svg/cards/PDFs) are kept in this production dir as
  working state, same as the sibling W51 fan-outs; they are not
  committed (insert strips render products per the 2026-12-04 rule).
- `index.json` only by `lint --write` (publishing agent's job, not this
  build).
