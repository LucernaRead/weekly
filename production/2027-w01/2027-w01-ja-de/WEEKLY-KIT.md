# WEEKLY-KIT — W01 ja-de (VOL.11)

## Spec

- Target: Japanese (`ja`); reader native: German (`de`). Issue week
  2027-01-04–01-10, VOL.11. 8 pages, A2–B2, 150 exercises
  (A2 48 / B1 75 / B2 27; pages 10/18/18/18/18/18/12/38; types
  Ausfüllen 50, Auswahl 51, Zuordnen 12, Satz bilden 8,
  Richtig/Falsch 11, Lückentext 13, Übersetzen 4, Schreiben 1).
- Source core: `/home/hatch/workspace/weekly-git/production/2027-w01/core-ja/`
  round3 independent zero new findings (NOT FINAL only for the 7
  by-design TO-FILL bridges). Core four SHA re-verified before
  building: text `1848326c…c804` 38,971 B; print `9f836cfc…52f9`
  925,848 B; web `cc4471b8…9d2d` 1,777,119 B; ABSTRACT
  `ee445ebe…3384` 313 B.
- Japanese core text frozen byte-identical; explanation layer
  (Simplified Chinese in core) rewritten natively in German via
  map.json/apply_map.py (219 entries, 476 replacements, two-phase
  count-verified; scratch-fanout-ja-de), plus 3 layout shortenings
  (P4 gloss, P8 match instruction, P1 box title) and 2 P7 clinic
  rephrasings. Masthead pairing badge 日本語版 VOL.11 retained;
  footer `Lucerna　JAPANISCHE WOCHENZEITUNG VOL.11　Japanischer Text　Deutsche Erklärungen`;
  page line `Seite {n} von 8`; gloss prefix `Anm. — `.
- Fonts: Japanese core → Noto Serif/Sans CJK JP face; German layer →
  Newsreader (Latin). SC face disabled in `svglib.py` reader-layer
  routing (no Simplified-Chinese glyph forms). pdffonts: JP faces +
  Newsreader + UnifrakturMaguntia only, no SC (print and web).
- Band titles スポーツ　体育 / 若者・エンタメ　青年 retained as in
  core and W53 ja-de precedent (Japanese section names).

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
Edition dir `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-ja-de`.
Scratch `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-ja-de`.

1. `run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
   BOX TITLE TOO WIDE / OPTION TOO WIDE.
2. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d`
   (mkdir claim, owner.txt verified own, MemAvailable 900–1,009 MB
   ≥ 500 at each render; one earlier claim released on the memory
   gate at 415/478 MB and retried): `render.py` → `cards/*.png`
   1950×2700 (4× supersample, D2 fix) + raw print PDF;
   `tools/webpdf.py svg <scratch>/web-raw.pdf`.
3. Print: `tools/jpeg_passthrough.py <raw> <edition>
   <scratch>/print-jpeg.pdf` then `tools/font_dedup.py
   <scratch>/print-jpeg.pdf Lucerna-VOL11-ja-de.pdf`.
4. Web: `tools/flate_to_jpeg.py <scratch>/web-raw.pdf
   Lucerna-VOL11-ja-de.web.pdf --quality 80`.
5. Text: `textmd.py . 2027-w01-ja-de 2027-w01-ja-de.text.md <title>`
   exported from source literals.

## Measurements / gates

- Print PDF 748,010 B (<1 MB); web PDF 1,404,395 B; text.md
  39,144 B; ABSTRACT.txt 473 B (German single line, no ASCII
  double quotes).
- pdftotext print vs web byte-identical, 52,536 B each (>0);
  compression chains text-identical to raw PDFs.
- Web flate q80 render diff (72 dpi mean abs): mean 0.000098,
  max page 0.000377 (≤0.0005).
- freeze.py baseline 8/8 byte-identical, core untouched; freeze
  diff --strict-cjk: added CJK = 7 × U+3000 ideographic space
  (German furniture separators) + 節/目/範/囲/齢 ×1 each
  (Japanese terms 節目/範囲/成年年齢 cited in P8 notes 107/111/109,
  where the core notes' left sides were Chinese 节点/范围/成年年龄）,
  zero other added kanji/kana; Latin added 411 strings
  (per page 23/38/31/23/35/29/53/179).
- p8.py compare --total 150: CLEAN, 150/150 noted both sides,
  keydiff [36, 137, 138, 139, 140] (P8 E-section translation keys +
  #36 German thousands separator 4.000, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0 (after
  shortening the P8 match instruction that overlapped the model
  text, 2 TEXTX → fixed → re-run clean).
- boxtitle_check: 35 titles, 492 body lines, 0 DEFECT (after
  shortening the P1 numbers-box German title, +10.5 px → fixed).
- spill_sweep: 0 SPILL (123 OBSERVE).
- ja-core-checks: kinsoku 0, golden PHRASE=1 each (8), TO-FILL=7,
  VOL.11=10, VOL.10=0.
- P8 answer max baseline y=2514.92 (SVG, footer excluded),
  answer min font 13.3 px.
- Dates/weekdays verified `date -d` Asia/Tokyo: Jan 4 Mon, 5 Tue,
  6 Wed, 7 Thu, 8 Fri, 9 Sat, 10 Sun, 11 Mon, 16 Sat, 17 Sun,
  23 Sat, 24 Sun; Dec 31 Thu, Jan 2 Sat, Jan 3 Sun.
- All 8 cards visually inspected: no overflow/overlap/footer
  intrusion; German layer clean on every page.

## SHA-256

- `2027-w01-ja-de.text.md` 39,144 B
  `de84ca838c1f689ce06f311e2ff3441cfe620693140c788dfbe7fc96e8a7990c`
- `Lucerna-VOL11-ja-de.pdf` 748,010 B
  `18047fb136136327c6bcc7abe3047cc952bf814ec694f15e3034eb6a77b7646c`
- `Lucerna-VOL11-ja-de.web.pdf` 1,404,395 B
  `f76bc7083532864cefbcca9ff7c063b560be200db4f657f95a8836901d54dd23`
- `ABSTRACT.txt` 473 B
  `410b74bf188fa6cba4bb836dcd2014dfc553f76c2950b3c167c79cdd3996784f`

## Proofread record

Builder self-proofread round 1 complete (full German layer + all
150 keys/notes + dates + 8 cards), zero remaining issues after
the layout fixes above; see `proofread-round1.md`. Not
self-certified FINAL — a fresh full independent round is required
before FINAL (SOP §8), after the TO-FILL fill.

## Fix after independent proofread round 2 (2026-12-28)

German layer only, core untouched (P1/P2/P3/P5 SVG byte-identical):
P4 gloss 連覇 Titelserie / 挑む sich wagen; P6 chart subtitle
Tag der Feier in den 10 befragten Gemeinden; observations adopted:
P8 #36 key 4.000, P7 Satzmuster Bitte … bis …, P8 #48
Tokyo-Turnhalle. Scratch rerun TOTAL 150 zero warnings; gates
occlusion 0/NEW 0, boxtitle 0 DEFECT, spill 0, p8 CLEAN
keydiff [36,137,138,139,140], freeze added CJK 12 adjudicated as
above, ja-checks kinsoku 0 / TO-FILL=7 / VOL.11=10. Render under
lock (MemAvailable 2,717 MB), print jpeg-passthrough+font-dedup,
web flate q80; pdftotext print=web 52,536 B, 8+8 pages; 8 cards
visually inspected clean. TO-FILL 7 retained; not FINAL until
fill + fresh full independent round (SOP §8). See FIX-LOG.md.
