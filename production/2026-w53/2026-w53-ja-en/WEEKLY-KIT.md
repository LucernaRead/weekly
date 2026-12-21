# WEEKLY-KIT — W53 Japanese (ja) fan-out, English reader edition (ja-en), VOL.10

- Target Japanese, reader English. Week 2026-12-28–2027-01-03, VOL.10,
  8 pages, A2–B2, 150 exercises (A2 48 / B1 75 / B2 27; per page
  10/18/18/18/18/18/12/38). Japanese core text byte-identical to core;
  explanation layer rewritten natively in English.
- Core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-ja/`
  (independent proofread round 4 FINAL). Core four SHA recomputed at
  start, all match dispatch: text
  `17b32f17aab3fdff7792466963a08eab3c0025c7eef63e0936b54eb2a3140701`
  37,106 B; print
  `bbc51212cd92290ca406e315e809fdd52aea350394525c78904099c343df4ef8`
  916,662 B; web
  `9ca82918d7c2fa790ce0a1f1c3e5dce612ab1307377d2cac7413dd8410ab4719`
  1,764,869 B; ABSTRACT
  `64f5c5a1a2726015afcf57cacb1c1bc36a182a7e37857ea254573dab33051295`
  302 B.
- Reference edition: W52 ja-en KIT (furniture, badge, Note prefix,
  font layer, PDF naming followed): footer `Lucerna　JAPANESE WEEKLY
  VOL.10　Japanese text — English explanations`, page line
  `Page {n} of 8`, gloss prefix `Note — `, P8 separator
  `— Page {N} —`, PDFs `Lucerna-VOL10-JA-EN.pdf` /
  `Lucerna-VOL10-JA-EN-web.pdf`.

## Contents (same as core)

P1 Hakone Ekiden lead + Kōhaku song list + quiz; P2 going home,
hatsumode, first sales; P3 Kōhaku, Record Taisho, joya no kane;
P4 Hakone, New Year Ekiden, high-school soccer/rugby, university
rugby semi-finals; P5 otoshidama rates, year of the sheep;
P6 JTB travel forecast chart, furusato nozei, customs chart;
P7 three-level language focus, error clinic, pattern
〜までに〜てください, editor's example letter, 8 golden phrases,
VOL.11 preview; P8 test + 150 answers with English notes.
Headline `たすきをつなぐ正月、箱根駅伝`.

## TO-FILL (6, carried verbatim, Japanese bridges unchanged)

1. P1 Hakone outbound/return/overall winners — after Jan 2–3.
2. P3 Kōhaku running order + result — after NHK announcement / Dec 31.
3. P3 Record Taisho winning work — after Dec 30 broadcast.
4. P4 Hakone overall winner + seed rights — after Jan 3 return leg.
5. P4 New Year Ekiden winner — after Jan 1 race.
6. P4 University rugby semi-final results — after Jan 2 matches.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ja-en/`
(map.json 229 entries / 468 replacements, apply_map.py two-phase
count-verified; run logs, gate logs). Python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

1. Copy core sources/assets to edition dir; apply_map.py replaces only
   the Chinese explanation layer (glosses, notes, instructions, band
   subtitles, furniture) with English; exercise types/instructions in
   English as W52. Layer markers off (identity seg_*/mark_reader,
   plain gloss): Japanese Han → Noto JP face, English → Newsreader
   (D5 latin). D2 trailing-space fix kept from core svglib.
2. `run.py` → 8 SVG, TOTAL 150, zero warnings.
3. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d` (mkdir,
   owner.txt read back and verified mine before rendering; released
   only my own lock; available memory 1,385 MB at claim, 2,571 MB
   before webpdf): `render.py` → cards 1950×2700 (4× supersampled)
   + raw print PDF; `tools/webpdf.py svg <scratch>/web-raw.pdf`.
4. Print: `tools/jpeg_passthrough.py` + `tools/font_dedup.py`.
   Web: `tools/flate_to_jpeg.py --quality 80`.
5. Text: `textmd.py` exported from source literals.

## Measurements / gates

- run.py TOTAL 150, zero FLOW/HEAD/BOX/OPTION/MATCH warnings.
- freeze baseline (core): 8/8 SVG byte-identical, core unchanged.
- freeze diff vs core `--strict-cjk`: added CJK 0 (footer uses an
  em dash instead of a third ideographic space). Added Latin
  strings 397 (the English explanation layer).
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff
  [137, 138, 139, 140] (translation keys in English, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 0 DEFECT (35 titles, 483 body lines; one initial
  DEFECT, P1 sources line +42.5 px, fixed by shortening).
- spill_sweep: 0 SPILL (115 OBSERVE; one initial SPILL, P2 lucky-bag
  gloss wrapping below its box, fixed by shortening).
- ja-core-checks: golden PHRASE=1 each, kinsoku [], TO-FILL=6,
  VOL.10=10, VOL.9=0.
- pdftotext print = web byte-identical, 50,632 B each (>0);
  8 pages both, 1462.5×2025 pt.
- Web flate q80 render diff (72 dpi mean abs) 0.000049 ≤ 0.0005.
  Print raw vs slim 0.003319 (font_dedup subset rendering; P1/P8
  print pages viewed, no glyph damage; text layer unchanged).
- pdffonts: print Noto Sans/Serif CJK JP + Newsreader only (no SC);
  web Lucerna-prefixed JP + Newsreader likewise.
- P8 answer max baseline y=2514.92 (true SVG text y), min font 13.3 px.
- Dates/weekdays verified `date -d` Asia/Tokyo (Dec 28 Mon …
  Jan 3 Sun, Jan 4 Mon, Jan 7 Thu, Jan 10 Sun, Jan 11 Mon).
- All 8 cards viewed full-size; fixes in proofread-round1.md.

## Deliverables SHA-256

- `2026-w53-ja-en.text.md` 37,296 B
  `c0358aaa98b59b92676b2c187bb648bf5468aa1f023b8f4af092933ec54a52aa`
- `Lucerna-VOL10-JA-EN.pdf` 726,881 B
  `0ef56a743427ec6615afe54aeb77e3352d927d71c2fd23c93f91360a687a864e`
- `Lucerna-VOL10-JA-EN-web.pdf` 1,387,205 B
  `2736e2047f20d3a7cf35a8a2820e1b094c443b11a2c6d49dc6ada18a9b31898c`
- `ABSTRACT.txt` 325 B (English single line, no ASCII double quotes)
  `b9118bcae2ff71356aeba93e1d27fa2d69c19627028e1392f79f3e1cbb5b83d1`

## Proofread record

Builder self-proofread round 1 complete; see `proofread-round1.md`.
Not FINAL — independent proofread required (SOP §8), and the 6
TO-FILL bridges must be filled after their events with a full
re-proofread before publication. No insert, commit, push, or
index.json change by this builder.
