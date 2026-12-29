# WEEKLY-KIT — 2027-w01 Japanese (ja) fan-out, Dutch reader edition (ja-nl), VOL.11

- Target Japanese, reader Dutch. Week 2027-01-04–01-10, VOL.11,
  8 pages, A2–B2, 150 exercises (A2 48 / B1 75 / B2 27; per page
  10/18/18/18/18/18/12/38). Japanese core text byte-identical to core;
  explanation layer rewritten natively in Dutch.
- Core: `/home/hatch/workspace/weekly-git/production/2027-w01/core-ja/`
  (independent proofread round 3: zero new findings; NOT FINAL only
  for the 7 by-design TO-FILL bridges). Core four SHA recomputed at
  start, all match dispatch: text
  `1848326c40886be3561bbbfce7aaac926a919a437b09ba22e19cbae69d8cc804`
  38,971 B; print
  `9f836cfc347a24a26abe0c82609ad0a4d86085a3a55113f88bfd2ec8574752f9`
  925,848 B; web
  `cc4471b80807503d563a77c7ce00c5a4d5a10f85e5aa5b59f3338155dc229d2d`
  1,777,119 B; ABSTRACT
  `ee445ebe64802e72a503d0bca20caea51dfe8af8aa488d13414975f9e1e13384`
  313 B.
- Reference editions: W53 ja-nl KIT (furniture, badge, gloss prefix,
  font layer, PDF naming) and W01 ja-en KIT (build/gate commands):
  badge `TEKSTEN IN HET JAPANS — UITLEG IN HET NEDERLANDS — DE EDITIE
  VOOR NEDERLANDSTALIGE LEZERS` (P1 subtitle slot, 16 px), footer
  `Lucerna　JAPANS WEEKBLAD VOL.11　TEKSTEN IN HET JAPANS　UITLEG IN
  HET NEDERLANDS`, page line `Pagina {n} van 8`, gloss prefix
  `Uitleg — `, P8 separator `— Pagina {N} —`, PDFs
  `Lucerna-VOL11-JA-NL.pdf` / `Lucerna-VOL11-JA-NL-web.pdf`.
- Trend/fact sources: core KIT + `hidden_files/w01/trend-ja.md`
  (researched 2026-12-28); no new facts introduced in the Dutch
  layer. Dates/weekdays re-verified `date -d` Asia/Tokyo
  (Jan 4 Mon – Jan 10 Sun, Jan 11 Mon, Jan 16 Sat, Jan 17 Sun,
  Jan 23 Sat, Jan 24 Sun).

## Contents (same as core)

P1 shigoto-hajime lead + turning-twenty secondary + quiz; P2 first
working day, Daihakai, first market, Shōkan, nanakusa-gayu, kagami-
biraki; P3 turning-twenty ceremonies, Tōka Ebisu, Kōhaku bridge;
P4 Spring High volleyball, Hanazono rugby, high-school soccer,
university rugby, Hakone bridge; P5 twenty-year-olds and Common
Test candidates; P6 adult at 18, celebrated at 20, 10-municipality
chart; P7 three-level language focus, error clinic, pattern
〜までに〜てください, editor's example letter, 8 golden phrases,
VOL.12 preview; P8 test + 150 answers with Dutch notes.
Headline `仕事始めの月曜、街が動き出す`.

## TO-FILL (7, carried verbatim, Japanese bridges unchanged)

1. P1 Daihakai day share-price movement — after Jan 4 trading.
2. P3 turning-twenty ceremony scenes — after Jan 10–11 ceremonies.
3. P3 Kōhaku result — after Dec 31 broadcast.
4. P4 Spring High volleyball champions — after Jan 10 finals.
5. P4 Hanazono champion — after Jan 7 final.
6. P4 university rugby champion — after Jan 10 final.
7. P4 Hakone Ekiden overall winner — after Jan 3 return leg.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-ja-nl/`
(map.json 218 entries / 469 replacements, apply_map.py two-phase
count-verified; run/gate logs). Python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

1. Copy core sources/assets to edition dir; apply_map.py replaces only
   the Chinese explanation layer (glosses, notes, instructions, band
   subtitles, furniture) with Dutch; exercise types/instructions in
   Dutch as W53 ja-nl. Layer markers off (identity seg_*/mark_reader,
   plain gloss): Japanese Han → Noto JP face, Dutch → Newsreader
   (D5 latin). D2 trailing-space fix kept from core svglib.
2. `run.py` → 8 SVG, TOTAL 150, zero warnings.
3. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d` (mkdir,
   owner.txt read back and verified mine before rendering; released
   only my own lock; available memory 1,519 MB at claim, 1,214 MB
   before webpdf): `render.py` → cards 1950×2700 (4× supersampled)
   + raw print PDF; `tools/webpdf.py svg <scratch>/web-raw.pdf`.
4. Print: `tools/jpeg_passthrough.py` + `tools/font_dedup.py`.
   Web: `tools/flate_to_jpeg.py --quality 80`.
5. Text: `textmd.py . 2027-w01-ja-nl 2027-w01-ja-nl.text.md
   "Lucerna Japans Weekblad VOL.11 — 仕事始めの月曜、街が動き出す・二十歳のつどい・七草"`.

## Measurements / gates

- run.py TOTAL 150, zero FLOW/HEAD/BOX/OPTION warnings.
- freeze baseline (core): 8/8 SVG byte-identical, core unchanged.
- freeze diff vs core `--strict-cjk`: added CJK 0. Added Latin
  strings 398 (the Dutch explanation layer).
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff
  [137, 138, 139, 140] (translation keys in Dutch, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 0 DEFECT (35 titles, 479 body lines; one initial
  DEFECT, P7 pattern title +14.8 px, fixed by shortening).
- spill_sweep: 0 SPILL (122 OBSERVE; one initial SPILL, P2 word-box
  gloss, fixed by shortening).
- ja-core-checks: golden PHRASE=1 each, kinsoku [], TO-FILL=7,
  VOL.11=10, VOL.10=0.
- pdftotext print = web byte-identical, 52,643 B each (>0);
  8 pages both, 1462.5×2025 pt.
- Web flate q80 render diff (72 dpi mean abs) 0.000091 ≤ 0.0005
  (worst page 0.000364).
- pdffonts: print Noto Sans/Serif CJK JP + Newsreader only (no SC);
  web Lucerna-prefixed JP + Newsreader likewise.
- P8 answer max baseline y=2530.35 (true SVG text y, footer
  excluded), min font 13.3 px.
- All 8 cards viewed full-size; fixes in proofread-round1.md.

## Deliverables SHA-256

- `2027-w01-ja-nl.text.md` 39,229 B
  `26d26f05603a2f384e16da40655cbabbbeb629cd8f792f3eb246082c21ec5bd3`
- `Lucerna-VOL11-JA-NL.pdf` 741,891 B
  `a5c8342f59bec6ef82e1779c2584d6ae33d8bc661df8a6e2f02bfd9ec6234300`
- `Lucerna-VOL11-JA-NL-web.pdf` 1,370,749 B
  `01f74295708a91334d6911c8be9760ae8347cb0a44130b3c1f0a90f82b0cee13`
- `ABSTRACT.txt` 460 B (Dutch single line, no ASCII double quotes)
  `61df9e8ee867a2fb787e2fe75f85f04d31408c27f17d095596bbdea10d8444ed`

## Proofread record

Builder self-proofread round 1 complete; see `proofread-round1.md`.
Not FINAL — independent proofread required (SOP §8), and the 7
TO-FILL bridges must be filled after their events with a full
re-proofread before publication. No insert, commit, push, or
index.json change by this builder.
