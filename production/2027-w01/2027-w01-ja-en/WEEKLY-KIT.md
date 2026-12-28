# WEEKLY-KIT — 2027-w01 Japanese (ja) fan-out, English reader edition (ja-en), VOL.11

- Target Japanese, reader English. Week 2027-01-04–01-10, VOL.11,
  8 pages, A2–B2, 150 exercises (A2 48 / B1 75 / B2 27; per page
  10/18/18/18/18/18/12/38). Japanese core text byte-identical to core;
  explanation layer rewritten natively in English.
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
- Reference edition: W53 ja-en KIT (furniture, badge, Note prefix,
  font layer, PDF naming followed): footer `Lucerna　JAPANESE WEEKLY
  VOL.11　Japanese text — English explanations`, page line
  `Page {n} of 8`, gloss prefix `Note — `, P8 separator
  `— Page {N} —`, PDFs `Lucerna-VOL11-JA-EN.pdf` /
  `Lucerna-VOL11-JA-EN-web.pdf`.
- Trend/fact sources: core KIT + `hidden_files/w01/trend-ja.md`
  (researched 2026-12-28); no new facts introduced in the English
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
VOL.12 preview; P8 test + 150 answers with English notes.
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

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-ja-en/`
(map.json 217 entries / 468 replacements, apply_map.py two-phase
count-verified; run/gate logs, registry.tsv). Python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

1. Copy core sources/assets to edition dir; apply_map.py replaces only
   the Chinese explanation layer (glosses, notes, instructions, band
   subtitles, furniture) with English; exercise types/instructions in
   English as W53. Layer markers off (identity seg_*/mark_reader,
   plain gloss): Japanese Han → Noto JP face, English → Newsreader
   (D5 latin). D2 trailing-space fix kept from core svglib.
2. `run.py` → 8 SVG, TOTAL 150, zero warnings.
3. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d` (mkdir,
   owner.txt read back and verified mine before rendering; released
   only my own lock; available memory 1,679 MB at claim, 1,351 MB
   before webpdf): `render.py` → cards 1950×2700 (4× supersampled)
   + raw print PDF; `tools/webpdf.py svg <scratch>/web-raw.pdf`.
4. Print: `tools/jpeg_passthrough.py` + `tools/font_dedup.py`.
   Web: `tools/flate_to_jpeg.py --quality 80`.
5. Text: `textmd.py . 2027-w01-ja-en 2027-w01-ja-en.text.md
   "Lucerna Japanese Weekly VOL.11 — 仕事始めの月曜、街が動き出す・二十歳のつどい・七草"`.

## Measurements / gates

- run.py TOTAL 150, zero FLOW/HEAD/BOX/OPTION/MATCH warnings.
- freeze baseline (core): 8/8 SVG byte-identical, core unchanged.
- freeze diff vs core `--strict-cjk`: added CJK 0. Added Latin
  strings 395 (the English explanation layer).
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff
  [137, 138, 139, 140] (translation keys in English, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 0 DEFECT (35 titles, 481 body lines; two initial
  DEFECTs, P1 box title +19.5 px and P7 pattern title +3.8 px,
  fixed by shortening).
- spill_sweep: 0 SPILL (122 OBSERVE).
- ja-core-checks: golden PHRASE=1 each, kinsoku [], TO-FILL=7,
  VOL.11=10, VOL.10=0.
- pdftotext print = web byte-identical, 52,175 B each (>0);
  8 pages both, 1462.5×2025 pt.
- Web flate q80 render diff (72 dpi mean abs) 0.000091 ≤ 0.0005
  (worst page 0.000364). Print raw vs slim 0.003634 (font_dedup
  subset rendering, as W53; all 8 cards viewed, no glyph damage;
  text layer unchanged).
- pdffonts: print Noto Sans/Serif CJK JP + Newsreader only (no SC);
  web Lucerna-prefixed JP + Newsreader likewise.
- P8 answer max baseline y=2514.92 (true SVG text y), min font 13.3 px.
- All 8 cards viewed full-size; fixes in proofread-round1.md.

## Deliverables SHA-256

- `2027-w01-ja-en.text.md` 39,138 B
  `74bbdd7503235b22e85c258993ccee42de6599bc368506945ed06e0db7abec16`
- `Lucerna-VOL11-JA-EN.pdf` 741,300 B
  `0fe8e1ef6449bb5cfdd116910228a3428a9868c7882f63d175c93959c0460134`
- `Lucerna-VOL11-JA-EN-web.pdf` 1,369,318 B
  `44a349238c94079a50411101be58290d041dca74fd9069821324ec76752632c2`
- `ABSTRACT.txt` 359 B (English single line, no ASCII double quotes)
  `6dd00e6dd44e4aee03ef7ca688d795cbd547a604f9e31e0e4e45f8815d9a2555`

## Proofread record

Builder self-proofread round 1 complete; see `proofread-round1.md`.
Not FINAL — independent proofread required (SOP §8), and the 7
TO-FILL bridges must be filled after their events with a full
re-proofread before publication. No insert, commit, push, or
index.json change by this builder.
