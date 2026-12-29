# WEEKLY-KIT — 2027-w01 ja-fr (VOL.11)

## Spec

- Target: Japanese (`ja`); reader native: French (`fr`). Issue week
  2027-01-04–01-10, VOL.11. 8 pages, A2–B2, 150 exercises
  (A2 48 / B1 75 / B2 27; pages 10/18/18/18/18/18/12/38; types
  Compléter 50, Choix multiple 51, Associer 12, Former une phrase 8,
  Vrai ou faux ? 11, Texte à trous 13, Traduire 4, Rédaction 1).
- Source core: `/home/hatch/workspace/weekly-git/production/2027-w01/core-ja/`
  independent round 3 zero new findings (NOT FINAL only for the
  7 by-design TO-FILL bridges). Core four SHA re-verified
  2026-12-28 at start and at end (unchanged): text
  `1848326c…c804` 38,971 B; print `9f836cfc…52f9` 925,848 B;
  web `cc4471b8…9d2d` 1,777,119 B; ABSTRACT `ee445ebe…3384` 313 B.
- Japanese core text frozen byte-identical; explanation layer
  (Simplified Chinese in core) rewritten natively in French.
  Masthead pairing badge 日本語版 VOL.11 retained; footer
  `Lucerna　HEBDOMADAIRE JAPONAIS VOL.11　Texte en japonais　Explications en français`;
  page line `Page {n} sur 8`; gloss prefix `Note — `; P8 separators
  `— Page {N} —` (W53 ja-fr furniture pattern).
- Fonts: Japanese core → Noto Serif/Sans CJK JP face; French layer →
  Newsreader (Latin). SC face disabled in `svglib.py` reader-layer
  routing (two `if False` gates; D2 trailing-space fix retained).
  pdffonts (print and web): JP faces + Newsreader +
  UnifrakturMaguntia only, no SC.
- Band titles スポーツ　体育 / 若者・エンタメ　青年 retained as in
  core and W53 ja-fr precedent (Japanese section names).
- French notes use romaji for Japanese terms where the term is the
  point (shigoto-hajime, daihakkai, hatachi, furusato nōzei) and
  deadline semantics rendered with `au plus tard` (までに/必着).

## TO-FILL (printed bridges, 7, byte-identical to core)

1. P1 大発会 day share-price movement — after Jan 4 trading.
2. P3 二十歳のつどい ceremony scenes — after Jan 10–11 ceremonies.
3. P3 紅白歌合戦 result — after Dec 31 broadcast.
4. P4 春高バレー men's/women's champions — after Jan 10 finals.
5. P4 花園 champion — after Jan 7 final.
6. P4 大学ラグビー champion — after Jan 10 final.
7. P4 箱根駅伝 overall winner — after Jan 3 return leg.

Markers kept verbatim, nothing filled or invented. Publication
requires the post-event fill sweep + full re-proofread (core KIT).

## Build reproduction

Explicit absolute paths; python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Edition dir `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-ja-fr`.
Scratch `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-ja-fr`
(map.json / map_pairs.py / apply_map.py / fix1–fix4.py /
render_locked.sh + gate logs). Translation via map.json
(218 pairs, 474 replacements, two-phase count verification)
plus fix1 (4 P8 notes), fix2 (P4 gloss 2-line + P7 shortening),
fix3 (P1 numbers-box title), fix4 (3 French corrections).

1. `run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
   BOX TITLE TOO WIDE / OPTION TOO WIDE / MATCH RIGHT WRAPS.
2. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d`
   (mkdir claim after tight polling, owner.txt verified self,
   own lock released only; claimed 2026-12-28 13:59 UTC,
   MemAvailable 1,206,140 kB ≥ 500 MB, 1,396,836 kB before webpdf):
   `render.py` → `cards/*.png` 1950×2700 (4× supersample, D2 fix) +
   raw print PDF; `tools/webpdf.py svg <scratch>/web-raw.pdf`.
3. Print: `tools/jpeg_passthrough.py <raw> <edition> <scratch>/print-jpeg.pdf`
   then `tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL11-ja-fr.pdf`.
4. Web: `tools/flate_to_jpeg.py <scratch>/web-raw.pdf
   Lucerna-VOL11-ja-fr.web.pdf --quality 80`.
5. Text: `textmd.py . 2027-w01-ja-fr 2027-w01-ja-fr.text.md
   'Lucerna Hebdomadaire japonais VOL.11 — 仕事始めの月曜、街が動き出す'`
   (exported from source literals, not PDF).

## Measurements / gates (2026-12-28)

- Print PDF 746,507 B (<1 MB); web PDF 1,375,550 B; text.md
  39,459 B; ABSTRACT.txt 460 B (French single line, no ASCII
  double quotes).
- pdftotext print vs web byte-identical, 53,663 B each (>0);
  8 pages both; TO-FILL 7 in print text and text.md.
- Web flate q80 render diff (72 dpi mean abs): mean 0.000091,
  max page 0.000364 (≤0.0005). Print passthrough+font-dedup diff
  mean 0.003627 (font-dedup hinting class at 72 dpi; pdftotext
  -bbox positions byte-identical raw vs final, text identical,
  cards visually clean).
- freeze.py baseline 8/8 SVGs byte-identical (core integrity
  re-hashed); freeze diff --strict-cjk: added CJK = 8, all
  U+3000 ideographic space (French furniture separators);
  zero Han/kana characters added. Latin added 418 strings
  (the French layer).
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff
  [137, 138, 139, 140] (P8 E-section translation keys, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 484 body lines, 0 DEFECT
  (after fix3 shortening the P1 numbers-box title).
- spill_sweep: 0 SPILL (125 OBSERVE).
- ja-core-checks: kinsoku 0, golden PHRASE=1 each (8), TO-FILL=7,
  VOL.11=10, VOL.10=0.
- P8 answer max baseline y=2514.92 (SVG), answer min font 13.3 px.
- All 8 cards visually inspected: no overflow/overlap/footer
  intrusion; CJK↔Latin junctions space-separated, no glyph
  overlap or space collapse.

## SHA-256

- `2027-w01-ja-fr.text.md` 39,459 B
  `dc961788da30dc95a57ef476f23c678af3b1b7f0dd29160f568c72498fe146f9`
- `Lucerna-VOL11-ja-fr.pdf` 746,507 B
  `995704de21e89466f1ef412cd8c31f0907a17064bec895f9fdcfa8bdf4bb6480`
- `Lucerna-VOL11-ja-fr.web.pdf` 1,375,550 B
  `484ff076be06d21104d4becb5e8ff38a0205a04260d9f03961788f60280acc95`
- `ABSTRACT.txt` 460 B
  `3d0465a3da9ff3687e41a81cb162b8b7571a4e734231678b8ed1f5adf84076cc`

## Proofread record

Builder self-proofread round 1 complete (full French layer + all
150 keys/notes + dates/weekdays via `date -d` Asia/Tokyo + 8 cards),
zero remaining issues after fix1–fix4; see `proofread-round1.md`.
Not self-certified FINAL — a fresh full independent round is
required before FINAL (SOP §8), after the TO-FILL fill.

Independent round 2 (`proofread-round2-independent.md`) found 3
French-layer defects, fixed 2026-12-28 (see `FIX-LOG.md`): P4 gloss
completed (`demi-finale`, `titres d’affilée`, `viser un titre`,
`quart de finale.`), P2 松の内 → `période des décorations du Nouvel
An`, P7 A2/B2 gloss terminal periods added. Japanese core and answer
keys untouched; 7 TO-FILL bridges left unfilled by design. All
mechanical gates re-run green after the fix (TOTAL 150, zero build
warnings, freeze added CJK = 8×U+3000 only, p8 CLEAN, occlusion 0,
boxtitle 0 DEFECT, spill 0, pdftotext print=web 53,663 B, JP faces
only, 8 cards viewed). Still NOT FINAL until TO-FILL fill + fresh
full independent round.
