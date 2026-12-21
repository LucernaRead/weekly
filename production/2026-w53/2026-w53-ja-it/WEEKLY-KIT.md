# WEEKLY-KIT — W53 ja-it (VOL.10)

## Spec

- Target: Japanese (`ja`); reader native: Italian (`it`). Issue
  week 2026-12-28–2027-01-03, VOL.10. 8 pages, A2–B2, 150
  exercises (A2 48 / B1 75 / B2 27; pages 10/18/18/18/18/18/
  12/38; types completamento 50, scelta multipla 51,
  abbinamento 12, formare una frase 8, vero o falso 11,
  cloze 13, traduzione 4, scrittura 1 — W52 ja-it names).
- Source core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-ja/`
  (FINAL round 4 per core KIT). Donor: 2026-w53-ja-fr sources
  (Latin layer, Japanese frozen); explanation layer rewritten
  natively in Italian via scratch map (227 pairs, 471
  replacements, two-phase count-verified). Italian precedents:
  W52 ja-it (furniture/type names), W53 fr-it/es-it.
- Core four SHA re-verified at start and end (unchanged):
  text `17b32f17aab3fdff7792466963a08eab3c0025c7eef63e0936b54eb2a3140701`
  37,106 B; print `bbc51212cd92290ca406e315e809fdd52aea350394525c78904099c343df4ef8`
  916,662 B; web `9ca82918d7c2fa790ce0a1f1c3e5dce612ab1307377d2cac7413dd8410ab4719`
  1,764,869 B; ABSTRACT `64f5c5a1a2726015afcf57cacb1c1bc36a182a7e37857ea254573dab33051295`
  302 B.
- Japanese core text frozen byte-identical (freeze diff below);
  only the explanation layer is Italian. Masthead badge
  日本語版 VOL.10 retained; footer
  `Lucerna　SETTIMANALE GIAPPONESE VOL.10　TESTI IN GIAPPONESE　SPIEGAZIONI IN ITALIANO`
  (tables.py furniture it/ja verbatim); page line
  `Pagina {n} di 8`; gloss prefix `Nota — `; P8 separators
  `— Pagina {N} —` (W52 ja-it / es-it pattern; tables
  uppercase variant not used, as in shipped ×it editions).
- Fonts: Japanese core → Noto Serif/Sans CJK JP face; Italian
  layer → Newsreader (Latin); SC face disabled in svglib
  reader routing (donor). pdffonts print and web: JP faces +
  Newsreader + UnifrakturMaguntia only, no SC, all
  embedded/subset/unicode.
- Band titles スポーツ　体育 / 若者・エンタメ　青年 retained
  as in core and ja-fr precedent.
- Italian decisions: romaji for Japanese terms where the term
  is the point; grammar notes quote Japanese (までに/だ/です/
  て/ので); までに = entro; numerals thousands dot / decimal
  comma in the Italian layer, core formats frozen in stems
  and keys; 2027 = anno della Pecora; translation keys
  137–140 Italian (p8 keydiff, expected), writing label
  scrittura.
- ja excerpt seed (family-fixed, publisher use, exercises=150):
  「箱根駅伝の往路は、1月2日に行われます。朝8時に東京の大手町を出て、箱根の芦ノ湖まで走ります。」
- Images as core, licences as core KIT (all CC0): microphone
  Kelly Sikkema, osechi Ocdp, Kiyomizu-dera HAGAT hOMSZE,
  Tokyo Tower Syced; captions Japanese core text, credits
  printed.

## TO-FILL (printed bridges, 6, verbatim from core, same order)

1. P1 Hakone outbound/return/overall winners — after Jan 2–3.
2. P3 Kohaku running order + result — after NHK announcement / Dec 31.
3. P3 Record Taisho winning work — after Dec 30 broadcast.
4. P4 Hakone overall winner + seed rights — after Jan 3 return leg.
5. P4 New Year Ekiden winner — after Jan 1 race.
6. P4 University rugby semi-final results — after Jan 2 matches.

Markers kept verbatim (6 in text.md and pdftotext), nothing
filled or invented. Publication requires the post-event fill
sweep + full re-proofread (core KIT).

## Build reproduction

Explicit absolute paths; python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Edition dir `/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ja-it`.
Scratch `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ja-it`
(map_pairs.json / map.json + gate logs + qc/ crops).

1. `run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO
   WIDE / BOX TITLE TOO WIDE / OPTION TOO WIDE / MATCH RIGHT
   WRAPS.
2. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d`
   (mkdir claim with 5 s tight poll, owner.txt verified self
   before rendering, own lock released only; final render
   MemAvailable 1,117 MB, 1,578 MB before webpdf, both ≥500):
   `render.py` → `cards/*.png` 1950×2700 (4× supersample, D2
   fix) + raw print PDF; `tools/webpdf.py svg <scratch>/web-raw.pdf`.
3. Print: `tools/jpeg_passthrough.py <raw> <edition> <scratch>/print-jpeg.pdf`
   then `tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL10-ja-it.pdf`.
4. Web: `tools/flate_to_jpeg.py <scratch>/web-raw.pdf
   Lucerna-VOL10-ja-it.web.pdf --quality 80`.
5. Text: `textmd.py . 2026-w53-ja-it 2026-w53-ja-it.text.md
   'Lucerna Settimanale giapponese VOL.10 — たすきをつなぐ正月、箱根駅伝・紅白・初詣'`
   (exported from source literals, not PDF; 506 items).

## Measurements / gates (2026-12-21)

- Print PDF 726,425 B (<1 MB); web PDF 1,387,541 B; text.md
  37,517 B; ABSTRACT.txt 394 B (Italian single line, no ASCII
  double quotes). Both PDFs 8 pages, 1462.5 × 2025 pts.
- pdftotext print vs web byte-identical, 51,358 B each (>0);
  TO-FILL 6; footer pairing on all 8 pages.
- Compression render diff (72 dpi grey mean abs): web flate
  q80 mean 0.000052, max page 0.000129; print passthrough+
  font-dedup mean 0.000131, max 0.000477 (both ≤0.0005).
- freeze.py baseline: core 8/8 SVGs byte-identical, core
  integrity re-hash unchanged. freeze diff --strict-cjk:
  added CJK = 8, all adjudicated — 6 × U+3000 ideographic
  space (Italian furniture separators) + 予測 quoted as the
  term in the P8 match note; zero Simplified-Chinese
  characters added. Latin added 409 strings (Italian layer).
- p8.py extract noted set 150/150; compare CLEAN, 150/150
  both sides, missing=[] extra=0, keydiff [137, 138, 139,
  140] (translation keys, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 480 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal. spill_sweep: 35 boxes, 0 SPILL
  (111 OBSERVE). style_check rc=0, badge mismatches none.
  pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- ja-core-checks: kinsoku 0, golden PHRASE=1 each (8),
  TO-FILL=6, VOL.10=10, VOL.9=0.
- P8 answer max baseline y=2528.85 (SVG), answer min font
  13.3 px.
- Dates/weekdays verified `date -d` Asia/Tokyo (Dec 28 Mon …
  Jan 11 Mon); arithmetic re-checked (21=10+10+1, 336=21×16,
  42=21+21, 3808+81=3889, chart order, 150 totals).
- All 8 cards visually inspected; P1/P6 gloss headword
  splits found and fixed with whole-issue re-renders, crops
  re-inspected (proofread-round1.md). No overflow/overlap/
  footer intrusion; CJK↔Latin junctions clean.

## SHA-256

- `2026-w53-ja-it.text.md` 37,517 B
  `d5f1e8db63d26e3e23b7002e6249a440b80fd250def42dd0232129823ab77443`
- `Lucerna-VOL10-ja-it.pdf` 726,425 B
  `3edfb9dd2dc6ed063641c6de43d09c44da0514cc07ecd2e02adedb7b241a2965`
- `Lucerna-VOL10-ja-it.web.pdf` 1,387,541 B
  `90d01f592fcc93fd1e93257626b29ab949bf585c75979b976efaa5f26c20b1df`
- `ABSTRACT.txt` 394 B
  `33f73dae35133d24d90beb4c2a999ebc5997ae7a9b61550227139c62c115fcfa`

## Proofread record

Builder self-proofread round 1 complete (full Italian layer +
all 150 keys/notes + dates/arithmetic + 8 cards), zero
remaining issues after gloss fixes; see proofread-round1.md.
Not self-certified FINAL — a fresh full independent round is
required before FINAL (SOP §8), after the TO-FILL fill.
No insert/commit/push performed.
