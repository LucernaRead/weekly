# WEEKLY-KIT — W53 ja-fr (VOL.10)

## Spec

- Target: Japanese (`ja`); reader native: French (`fr`). Issue week
  2026-12-28–2027-01-03, VOL.10. 8 pages, A2–B2, 150 exercises
  (A2 48 / B1 75 / B2 27; pages 10/18/18/18/18/18/12/38; types
  Compléter 50, Choix multiple 51, Associer 12, Former une phrase 8,
  Vrai ou faux ? 11, Texte à trous 13, Traduire 4, Rédaction 1).
- Source core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-ja/`
  FINAL round 4 (`proofread-round4-independent.md`). Core four SHA
  re-verified 2026-12-21 at start and at end (unchanged): text
  `17b32f17…0701` 37,106 B; print `bbc51212…ef8` 916,662 B; web
  `9ca82918…719` 1,764,869 B; ABSTRACT `64f5c5a1…295` 302 B.
- Japanese core text frozen byte-identical; explanation layer
  (Simplified Chinese in core) rewritten natively in French.
  Masthead pairing badge 日本語版 VOL.10 retained; footer
  `Lucerna　HEBDOMADAIRE JAPONAIS VOL.10　Texte en japonais　Explications en français`;
  page line `Page {n} sur 8`; gloss prefix `Note — `; P8 separators
  `— Page {N} —` (W52 ja-fr furniture pattern).
- Fonts: Japanese core → Noto Serif/Sans CJK JP face; French layer →
  Newsreader (Latin). SC face disabled in `svglib.py` reader-layer
  routing (two `if False` gates; W53 core wrap-layer fix retained).
  pdffonts (print and web): JP faces + Newsreader +
  UnifrakturMaguntia only, no SC.
- Band titles スポーツ　体育 / 若者・エンタメ　青年 retained as in
  core and W52 ja-fr precedent (Japanese section names).
- French notes use romaji for Japanese terms where the term is the
  point (tasuki, hatsumōde, pochibukuro, furusato nōzei) and quote
  Japanese in original form in grammar notes (までに/だ/です/て/ので);
  deadline semantics rendered with `au plus tard` (までに).

## TO-FILL (printed bridges, 6, byte-identical to core)

1. P1 Hakone outbound/return/overall winners — after Jan 2–3.
2. P3 Kohaku running order + result — after NHK announcement / Dec 31.
3. P3 Record Taisho winning work — after Dec 30 broadcast.
4. P4 Hakone overall winner + seed rights — after Jan 3 return leg.
5. P4 New Year Ekiden winner — after Jan 1 race.
6. P4 University rugby semi-final results — after Jan 2 matches.

Markers kept verbatim, nothing filled or invented. Publication
requires the post-event fill sweep + full re-proofread (core KIT).

## Build reproduction

Explicit absolute paths; python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Edition dir `/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ja-fr`.
Scratch `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ja-fr`
(map.json / map_pairs.py / apply_map.py / fix1.py / render_locked.sh
+ gate logs).

1. `run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
   BOX TITLE TOO WIDE / OPTION TOO WIDE / MATCH RIGHT WRAPS.
2. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d`
   (mkdir claim, owner.txt verified self before rendering, own lock
   released only; final render claimed after 1,372 tight polls,
   MemAvailable 2,726 MB ≥ 500, 2,520 MB before webpdf):
   `render.py` → `cards/*.png` 1950×2700 (4× supersample, D2 fix) +
   raw print PDF; `tools/webpdf.py svg <scratch>/web-raw.pdf`.
3. Print: `tools/jpeg_passthrough.py <raw> <edition> <scratch>/print-jpeg.pdf`
   then `tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL10-ja-fr.pdf`.
4. Web: `tools/flate_to_jpeg.py <scratch>/web-raw.pdf
   Lucerna-VOL10-ja-fr.web.pdf --quality 80`.
5. Text: `textmd.py . 2026-w53-ja-fr 2026-w53-ja-fr.text.md
   'Lucerna Hebdomadaire japonais VOL.10 — たすきをつなぐ正月、箱根駅伝・紅白・初詣'`
   (exported from source literals, not PDF).

## Measurements / gates (2026-12-21)

- Print PDF 732,181 B (<1 MB); web PDF 1,393,679 B; text.md
  37,629 B; ABSTRACT.txt 510 B (French single line, no ASCII
  double quotes).
- pdftotext print vs web byte-identical, 51,874 B each (>0);
  8 pages both; TO-FILL 6 in print text and text.md.
- Web flate q80 render diff (72 dpi mean abs): mean 0.000069,
  max page 0.000187 (≤0.0005). Print passthrough+font-dedup diff
  mean 0.003352 (font-dedup hinting class at 72 dpi; pdftotext
  -bbox positions byte-identical raw vs final, text identical,
  cards visually clean).
- freeze.py baseline 8/8 SVGs byte-identical (core integrity
  re-hashed); freeze diff --strict-cjk: added CJK = 9, all
  adjudicated — 7 × U+3000 ideographic space (French furniture
  separators) + 予測 quoted as the term in the P8 match note;
  zero Simplified-Chinese characters added. Latin added 414
  strings (the French layer).
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff
  [137, 138, 139, 140] (P8 E-section translation keys, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0 (after fix1:
  P1 word-of-week note shortened, 1 LINEX cleared).
- boxtitle_check: 35 titles, 484 body lines, 0 DEFECT.
- spill_sweep: 0 SPILL (109 OBSERVE; after fix2 shortening two P2
  word-box French glosses).
- ja-core-checks: kinsoku 0, golden PHRASE=1 each (8), TO-FILL=6,
  VOL.10=10, VOL.9=0.
- P8 answer max baseline y=2530.35 (SVG), answer min font 13.3 px.
- All 8 cards visually inspected (fix3 after first render: P1
  residual Chinese head 即学即练 → Entraînez-vous, gloss headword
  splits and P3/P5 À-vous box bottom lines shortened; whole issue
  re-rendered and P1 re-inspected): no overflow/overlap/footer
  intrusion; CJK↔Latin junctions space-separated, no glyph
  overlap or space collapse.

## SHA-256

- `2026-w53-ja-fr.text.md` 37,629 B
  `20be5cfa28d92131cc018b88fc63ff8ed3b1921166dfac69db1f95845b3ac5f0`
- `Lucerna-VOL10-ja-fr.pdf` 732,181 B
  `4f08525f696773ab2a781e821609f26786cf29f1ebbfec3827ccbee51f328cc3`
- `Lucerna-VOL10-ja-fr.web.pdf` 1,393,679 B
  `d4ccd87ecc7c5b6e04328869fb617bad86bd5eb043910a83757d7756346a1d12`
- `ABSTRACT.txt` 510 B
  `b7650b1c1827f8ab4a593b841ee054cea2d7e6dba79b8e1e6bf8e8281fb581f5`

## Proofread record

Builder self-proofread round 1 complete (full French layer + all
150 keys/notes + dates/weekdays via `date -d` Asia/Tokyo + 8 cards),
zero remaining issues after fix1–fix3; see `proofread-round1.md`.
Not self-certified FINAL — a fresh full independent round is
required before FINAL (SOP §8), after the TO-FILL fill.
