# WEEKLY-KIT — W01 ja-it (VOL.11)

## Spec

- Target: Japanese (`ja`); reader native: Italian (`it`). Issue week
  2027-01-04–01-10, VOL.11. 8 pages, A2–B2, 150 exercises
  (A2 48 / B1 75 / B2 27; pages 10/18/18/18/18/18/12/38; types
  Completare 50, Scelta multipla 51, Abbinare 12,
  Costruzione di frasi 8, Vero o falso 11, Testo con spazi 13,
  Traduzione 4, Scrittura 1).
- Source core: `/home/hatch/workspace/weekly-git/production/2027-w01/core-ja/`
  round3 independent zero new findings (NOT FINAL only for the 7
  by-design TO-FILL bridges). Core four SHA re-verified before
  building: text `1848326c…c804` 38,971 B; print `9f836cfc…52f9`
  925,848 B; web `cc4471b8…9d2d` 1,777,119 B; ABSTRACT
  `ee445ebe…3384` 313 B.
- Japanese core text frozen byte-identical; explanation layer
  rewritten natively in Italian via map.json/apply_map.py
  (209 entries, 472 replacements, two-phase count-verified;
  scratch-fanout-ja-it; built on the ja-de fan-out, whose German
  layer was mapped string-by-string to Italian, Japanese fragments
  untouched), plus 2 layout shortenings (P1 numbers-box title
  Settimana in cifre, P7 frame title Struttura). Masthead pairing
  badge 日本語版 VOL.11 retained; footer
  `Lucerna　SETTIMANALE GIAPPONESE VOL.11　TESTI IN GIAPPONESE　SPIEGAZIONI IN ITALIANO`;
  page line `Pagina {n} di 8`; gloss prefix `Nota — `.
- Fonts: Japanese core → Noto Serif/Sans CJK JP face; Italian layer →
  Newsreader (Latin). SC face disabled in `svglib.py` reader-layer
  routing (no Simplified-Chinese glyph forms). pdffonts: JP faces +
  Newsreader + UnifrakturMaguntia only, no SC (print and web).
- Band titles スポーツ　体育 / 若者・エンタメ　青年 retained as in
  core and ja-de precedent (Japanese section names).

## TO-FILL (printed bridges, 7, byte-identical to core)

1. P1 大発会 day share-price movement — after Jan 4 trading.
2. P3 二十歳のつどい ceremony scenes — after Jan 10–11 ceremonies.
3. P3 紅白歌合戦 result — after Dec 31 broadcast.
4. P4 春高バレー men's/women's champions — after Jan 10 finals.
5. P4 花園 champion — after Jan 7 final.
6. P4 大学ラグビー champion — after Jan 10 final.
7. P4 箱根駅伝 overall winner — after Jan 3 return leg.

## Build reproduction

Explicit absolute paths; python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Edition dir `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-ja-it`.
Scratch `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-ja-it`.

1. `run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
   BOX TITLE TOO WIDE / OPTION TOO WIDE. `dump_reg.py` TOTAL 150.
2. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d`
   (mkdir claim, owner.txt verified own, MemAvailable 1,557 MB
   ≥ 500 at render): `render.py` → `cards/*.png` 1950×2700
   (4× supersample, D2 fix) + raw print PDF;
   `tools/webpdf.py svg <scratch>/web-raw.pdf`.
3. Print: `tools/jpeg_passthrough.py <raw> <edition>
   <scratch>/print-jpeg.pdf` then `tools/font_dedup.py
   <scratch>/print-jpeg.pdf Lucerna-VOL11-ja-it.pdf`.
4. Web: `tools/flate_to_jpeg.py <scratch>/web-raw.pdf
   Lucerna-VOL11-ja-it.web.pdf --quality 80`.
5. Text: `textmd.py . 2027-w01-ja-it 2027-w01-ja-it.text.md <title>`
   exported from source literals.

## Measurements / gates

- Print PDF 739,614 B (<1 MB); web PDF 1,395,515 B; text.md
  39,330 B; ABSTRACT.txt 536 B (Italian single line, no ASCII
  double quotes).
- pdftotext print vs web byte-identical, 53,131 B each (>0).
- Web flate q80 render diff (72 dpi mean abs): mean 0.000098,
  max page 0.000377 (≤0.0005).
- freeze.py baseline 8/8 byte-identical, core untouched; freeze
  diff --strict-cjk: added CJK = 8 × U+3000 ideographic space
  (Italian furniture separators) + 節/目/範/囲/齢 ×1 each
  (Japanese terms 節目/範囲/成年年齢 cited in P8 notes, as in
  ja-de), zero other added kanji/kana; Latin added 416 strings
  (per page 24/41/33/23/35/29/50/181).
- p8.py compare --total 150: CLEAN, 150/150 noted both sides,
  keydiff [36, 137, 138, 139, 140] (P8 E-section translation keys +
  #36 thousands separator 4.000, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 497 body lines, 0 DEFECT (after
  shortening the P7 frame title, +67.8 px → fixed → re-run clean).
- spill_sweep: 0 SPILL (122 OBSERVE).
- ja-core-checks: kinsoku 0, golden PHRASE=1 each (8), TO-FILL=7,
  VOL.11=10, VOL.10=0.
- P8 answer max baseline y=2528.85 (SVG, footer excluded),
  answer min font 13.3 px.
- Dates/weekdays verified `date -d` Asia/Tokyo: Jan 4 Mon, 5 Tue,
  6 Wed, 7 Thu, 8 Fri, 9 Sat, 10 Sun, 11 Mon, 16 Sat, 17 Sun,
  23 Sat, 24 Sun.
- All 8 cards visually inspected: no overflow/overlap/footer
  intrusion; Italian layer clean on every page; no German remnants
  in print text layer.

## SHA-256

- `2027-w01-ja-it.text.md` 39,330 B
  `ea2b8c33bcb8e69d3c5cea82909aa57018ce480bc95e67866e1677f5b3b9e850`
- `Lucerna-VOL11-ja-it.pdf` 739,614 B
  `3a79fe89ac89ed445bc771b297b3f5e1fa0662d6f387554be35879c966157d34`
- `Lucerna-VOL11-ja-it.web.pdf` 1,395,515 B
  `cbc92a345fc15edd42cd1b4db28a4719b99416ee6c7d80778d77edc1e5ca9f05`
- `ABSTRACT.txt` 536 B
  `ef56fc199836f4b48b86f027a824105a0b90d75294c84c26de500db23aa9ab76`

## Proofread record

Builder self-proofread round 1 complete (full Italian layer + all
150 keys/notes + dates + 8 cards), zero remaining issues after the
layout fixes above; see `proofread-round1.md`. Not self-certified
FINAL — a fresh full independent round is required before FINAL
(SOP §8), after the TO-FILL fill.
