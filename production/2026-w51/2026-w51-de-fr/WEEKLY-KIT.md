# WEEKLY-KIT — 2026-w51-de-fr

German target, French reader explanations. Lucerna Weekly VOL.8,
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
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-de-fr-dec07/`

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys (3rd arg) AND notes (4th arg), MUSTER text, captions, heads,
box titles/items, chart labels, table rows, P7 lesson paras/examples,
clinic wrong/right sentences, `label`/`invite`/reader letter, teaser,
P8 writing prompt, `— SEITE n —` separators, P8 keys header German parts.

Translated: bridges/glosses (German term kept, explanation in French),
vocab `words` lists (term kept, gloss in French), P7 `tb` explanations
after `=`, clinic notes (3rd element), P7 intro at y=262, `defer`,
word-of-week explanation, phrases second elements, masthead/tagline/top
strip, "Plus à la page 3", "Plus aux pages 3 et 7.", BLITZQUIZ caption,
"Réponses à la page 8", "Les données de la semaine", etvous
("Et vous ? … Écrivez deux phrases en allemand !"), instr + type labels.
French forms follow the W50 de-fr edition where they exist.

- Type labels: Lückentext→Texte à trous, Multiple Choice→Choix multiple,
  Richtig oder falsch→Vrai ou faux, Satzbau→Construction de phrases,
  Umschreiben→Réécriture, Wortpaare→Appariement, Dialog→Dialogue,
  Schreiben→Rédaction.
- instr: Ergänzen→Complétez, Rechnen→Calculez, Entscheiden→Décidez,
  Ordnen→Ordonnez, Ordnen Sie zu→Associez, Umschreiben→Reformulez.
- Furniture: footer `Die Lucerna　HEBDO ALLEMAND VOL.8　TEXTES EN ALLEMAND
  EXPLICATIONS EN FRANÇAIS` + `Page {n} sur {total}`; gloss prefix
  `Note — `; top strip `WÖCHENTLICH AUF DEUTSCH　CHAQUE SEMAINE`;
  subtitle `HEBDO ALLEMAND　VOL.8　QUATRIÈME AVENT ET FINALE DE HANDBALL`;
  tagline `TEXTES EN ALLEMAND　EXPLICATIONS EN FRANÇAIS — L'ÉDITION POUR
  LES LECTEURS FRANCOPHONES`; P8 band `ÜBUNGEN & ANTWORTEN　Exercices &
  réponses` / `SCHLUSSTEST　Test final　Alle Antworten unten auf dieser
  Seite　Toutes les réponses au bas de cette page`; MUSTER label
  `MUSTER　Texte modèle (100 mots)`; ANTWORTEN header
  `ANTWORTEN　TOUTES LES RÉPONSES AVEC DE COURTES NOTES (PAGES 1–8)`.

Applied via `scratch-fanout-de-fr-dec07/apply_map_fr.py` (120 rules, each
asserting its exact pre-count; idempotent). Registry freeze check over all
`ex()`/`match_set()`/`reg_ex()` calls: 0 frozen mismatches (page/level/key/
note identical 150/150 vs core).

## Build steps

Venv python (cairosvg lives only there):
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`

1. Scratch build copy at `scratch-fanout-de-fr-dec07/build/` (content*.py,
   bslib4.py, svglib.py, run.py, render.py, render_serial.py, verify.py,
   assets/). Repoint the COPY's `verify.py` BUILD line to the scratch build
   dir (the edition's `verify.py` keeps the edition path). Run `run.py`/
   `verify.py` ONLY in the scratch copy, NEVER in the edition dir (an
   in-place run rewrites the shipped SVGs).
2. `run.py` (detached `nohup`, ~2 min; exceeds the ~180 s exec cap):
   require 0 FLOW OVERFLOW / TOO WIDE, TOTAL 150, P8-keys flow end
   inside 2560. Final: P1-headline 1836, P1-quiz 2486, P2-feature 1388,
   P2-ex 2270, P3-main 1345, P3-ex 2135, P4-main 1062, P4-ex 2283,
   P5-ex 2220, P6-ex 2315, P7 col3 1484, P8-battery 1274, P8-keys 2327.
   Last baseline on the rendered P8 card: y=2559.10 (`— SEITE 6 —`
   separator; last keys-text baseline 2551.96) — inside the 2560 guide,
   footer rule at 2596 gives 36.9 clearance; identical to the core and
   to de-en/de-es (frozen keys geometry).
3. Registry dump in the build copy → `scratch-…/registry.json`;
   compare vs `registry-core.json` (page/level/key/note identical
   150/150; types differ legitimately by the translated labels).
4. `verify.py` in the build copy (detached); require rc=0. The edition
   `verify.py` is adapted from the core's to the reader language (footer
   string, `Page N sur 8` pattern, subtitle-slot string, top-band text,
   subtitle, MUSTER regex, extra forbidden German furniture strings,
   appended registry-freeze block) — same adaptation as de-en/de-es.
5. Render under the shared lock
   (`/home/hatch/workspace/weekly-git/tools/render.lock.d/`): claim ONLY
   with a single `&&`-chained command + EXIT trap releasing only if this
   agent created the lock; 3-line owner.txt (`agent:`/`pid:`/`start:`);
   on mkdir failure sleep and re-check; NEVER touch another holder's
   lock; stale-lock removal only if owner.txt is >30 min old AND the
   owner PID is verified dead; foreground 5-second tight poll allowed
   when 2-minute polling repeatedly misses. Check free memory ≥500 MB
   first. `render_serial.py` per page + `pdf` merge, then
   `webpdf.py svg/ Die-Lucerna-VOL8-de-fr.web.pdf` (first arg is the SVG
   directory, not the print PDF). Driver:
   `scratch-…/render_driver.sh` (all 8 cards; lock claimed 18:51:06Z,
   released 18:54:57Z after waiting through ru-fr-w51, fix-core-en,
   w51-core-zh-tw-monet-fix and fanout-ru-ja-dec07).
6. Gates (logs in scratch dir): `freeze.py baseline` (core re-render),
   `freeze.py diff` core-svg vs edition-svg, `p8.py extract` +
   `p8.py compare --total 150`, `occlusion_audit.py`,
   `boxtitle_check.py` / `spill_sweep.py` (edition dir),
   `pdftotext` print vs web (one explicit file each, stdout `-`).
7. Export `.text.md` via
   `scratch-…/export_text_fanout_de_fr.py` (writes
   `2026-w51-de-fr.text.md` into the edition dir; cross-checks the
   registry vs core).
8. Visual proofread round 1 on the rendered cards (all 8 + P8 keys at
   2× + P2 fix region at 2×); see `proofread-round1.md`.
9. Copy final `svg/`, `cards/`, print PDF, web PDF into the edition dir.

NEVER edit `.py` build sources with `muse.write`/`muse.edit` (they strip
bracketed text and flatten indentation); use exec Python replacements
only. NEVER pass a glob to `pdftotext`.

## Fixes made in this edition

1. **P4 gloss box overflowed the P4-main flow (found on the first
   build).** The French P4 gloss wrapped to 7 lines at the box inner
   width (need 277 vs 265 available at y=815), overflowing past the
   1080 flow bottom toward the results table. Fix in `content34.py`:
   shortened `der Tabellenführer : l'équipe en tête du classement` to
   `der Tabellenführer : l'équipe en tête` (6 lines; box ends 1050.05,
   P4-main ends 1062 = core). Full record in `FIX-LOG.md` (F1).
2. **P2 RECHNEN rule cut through `Jahr.` (occlusion LINEX, found on the
   first build).** `content12.py`: `dy = max(sy3 + sh + 26, 1545)` —
   below the col-3 boxes AND below the P2 feature flow (bottom 1540),
   whose col-0 last line (`Jahr.`, baseline y=1518.1, ink to ~1525) must
   be cleared by the full-width rule at `dy-12` (now 1533, ~8 clear).
   In the core the col-3 boxes were tall enough (dy 1550, rule 1538) to
   clear by luck; the shorter French UND SIE box pulled dy to 1519.6,
   rule 1507.6, through `Jahr.`. A higher floor (1566) was known from
   de-en to overflow the P2 exercises flow (the match_set no longer fit
   col 3), so the floor stays at the minimum that clears. Rebuilt,
   re-rendered P2 + both PDFs, re-ran all gates, confirmed visually at
   2×. Full record in `FIX-LOG.md` (F2).
3. **Export script stub** (`export_text_fanout_de_fr.py`, adapted from the
   de-es exporter): the de content files read `Flow.y` (content34.py,
   content8.py) and `flow.p` / `flow.x` / `flow.w` / `flow._fit`
   (content8.py helpers), which the en-es stub lacked. The stub Flow
   now tracks `y` (nominal advances), `p`, `tag`, `ci`, `x`/`w`
   properties, and a no-op `_fit`. (The `P8 image height -2813.0` line
   in `export.log` is a stub-arithmetic artifact; text export only.)
   The gloss `Note — ` prefix is added by the real `bslib4.gloss()`,
   not by the stub, so `.text.md` carries gloss contents without the
   prefix — same as de-es (`Nota` 0 there too); the prefix is present
   in the SVG/PDF (verified on the cards).
4. **Registry incident, no product impact** (`FIX-LOG.md` R1): the first
   registry dump overwrote the de-en scratch `registry.json` (hardcoded
   `out` path in the copied `dump_reg.py`); the de-en registry was
   regenerated from the de-en build copy (keydiff [] vs core, build
   SVGs unchanged) and this edition's `out` path fixed before
   re-dumping.

## Gates (final build, 2026-12-07)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE; P8-keys 2327; last
  baseline on the rendered P8 card 2559.10 (inside the 2560 guide).
- `verify.py`: rc=0 — TOTAL 150, numbering continuous, SVGs
  byte-identical after verify run, style audit clean, P7 verbatim 2×
  each, no forbidden terms, no CJK, French footer + `Page N sur 8` on
  all 8 pages, MUSTER label + 100 words, P8 floor 9.75pt, registry
  freeze OK 150/150.
- `freeze.py baseline` (core re-render): 8/8 SVGs byte-identical.
- `freeze.py diff` core vs edition: rc=0; added CJK only U+3000
  separators (6); 259 added Latin strings, all explanation-layer /
  furniture, reviewed string by string (see
  `freeze-diff-adjudication.txt`); removed strings all German
  furniture / explanations — no article text, no keys, no notes removed
  (one wrap-fragment collision, `vier Kerzen`, is covered by the
  registry freeze, which is OK 150/150).
- `p8.py extract`: 150/150 noted. `p8.py compare --total 150`: CLEAN,
  missing=[], extra_count=0, uncertain=[], keydiff=[].
- `occlusion_audit.py`: 0 flags (selftest OK).
- `boxtitle_check.py`: 0 DEFECT (28 titles, 242 body lines).
  `spill_sweep.py`: 1 SPILL, 78 OBSERVE — the 1 SPILL is the inherited
  core cosmetic N2 (P1 KURZ & GUT last line +10.4px below the box;
  identical in the core and de-es), recorded in `proofread-round1.md`,
  not repaired (core layout).
- `pdftotext` print vs web: byte-identical (47,064 bytes default;
  105,122 bytes layout). Both PDFs 8 pages, 1462.5 × 2025 pts.
- Registry vs core: page/level/key/note identical 150/150.
- `.text.md` export: 49,580 bytes, 150 exercises, registry keydiff [];
  0 leftover German bridges/furniture strings.
- Weekday check re-verified after translation (`date -d`,
  Europe/Paris): all pairs correct (see `proofread-round1.md`).
- Core-fixes-intact check on the print text: `20.30 Uhr` ×1 /
  `18.30 Uhr` ×1, `Kurzzeitpflege` ×7, zero `Verhinderungspflege` /
  `Passiv-ähnlich` / `Am Dienstag (116)`; ex. 116 `Am Freitag (116)`
  in the P8 SVG; key 57 `später (18.30 > 15.30)`; key 71 `Wrapped
  (Jahresrückblick)`; key 98 `Kurzzeitpflege (Kurzzeitpflege)`.
- `checks.py`: no such file ships with the W51 core (only W45-era
  `checks.py` files exist in the repo); the W51 gate set is `verify.py`
  + the shared tools above, all green. The sibling de-en/de-es editions
  ran the same gate set with no `checks.py` either.

## Final files (SHA-256, lowercase)

- Print `Die-Lucerna-VOL8-de-fr.pdf`: 7,433,635 B,
  `86973acdeddc0cde80c9fabccb3e4daf253d5d831c0a8c0db88fc922d901a04e`
- Web `Die-Lucerna-VOL8-de-fr.web.pdf`: 1,198,573 B,
  `d9d035ff3fb96b056c0293ceae2cb4e7107145356ffc8b6f91924efde483c00f`
- `2026-w51-de-fr.text.md`: 49,580 B,
  `0f026528f6245bce81750701b2eca527f8338d67cac72a91dfed9d0eb954e2a3`
- `ABSTRACT.txt`: 349 B,
  `5c931439981063b2778f5fb75d439cda75b21c145fb1e49f92aa5b98c6aae1c2`
- SVG hashes (first 8 hex): P1 `d720d99c`, P2 `c10c2900`, P3 `63191178`,
  P4 `f67f1632`, P5 `2b07287b`, P6 `c466d8c3`, P7 `dfd53ee2`, P8 `645a1d20`
  (identical between the scratch build copy and the edition dir).
- Cards (1950×2700 PNG): p1-front 1,306,470; p2-leben 831,258;
  p3-kultur 1,005,848; p4-sport 1,226,822; p5-jugend 846,693;
  p6-vertiefung 851,259; p7-sprache 903,323; p8-uebungen 1,233,892.

## TO-FILL (6, carried verbatim from the core)

Handball final + semi results, MD14 results, Darts-WM R1 results,
Bundesrat Pflege decision result, Sachsen-Anhalt vote result, real
reader letters. Nothing invented; no temperatures added (the core P2
carries no weather slot). P7 LESERBRIEFE carries the editor's example +
disclosure (no real letters had arrived by press time).

## Notes

- Core has NO `.text.md` at core stage (fan-out generates it) — not a
  defect.
- NO commit, NO push. Week 2026-w51 only; nothing under
  `production/2026-w50/`, `issues/`, `covers/`, `hidden_files/w50/`
  was touched.
- Render products (svg/cards/PDFs) are kept in this production dir as
  working state, same as the sibling W51 fan-outs; they are not
  committed (insert strips render products per the 2026-12-04 rule).
- Inherited cosmetics recorded in `proofread-round1.md` (N1 P3 word-bank
  split, N2 P1 KURZ & GUT +10.4px spill, N3 P2 section headers at column
  bottoms) — all core layout, none repaired.
