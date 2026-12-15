# WEEKLY-KIT — W52 Japanese (ja) fan-out, English reader edition (ja-en), VOL.9

- Target Japanese, reader English. Week 2026-12-21–2026-12-27, VOL.9,
  8 pages, A2–B2, 150 exercises (A2 48 / B1 75 / B2 27; per page
  10/18/18/18/18/18/12/38). Japanese core text byte-identical to core;
  explanation layer rewritten natively in English.
- Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ja/`
  (independent proofread round 4 FINAL). Core four SHA recomputed at
  start, all match dispatch: text
  `2350bdcd0d3aa54d62913e34a9150b75a0d6d4b07fa8a289d05dedca8e7aa81c`
  38,325 B; print
  `26867896ba1cbe5fbf8a0ebc583ac11838c712b0cf0c7c6c3916e5dca46b8bf2`
  916,947 B; web
  `74f12d2b6470b1806214cad2eec2482df1b70fbe3bceaa2da9f18bb1a4c8736d`
  1,732,763 B; ABSTRACT
  `6552c7689405203926f2ff3e0e9648a0593b07e67f5855da3c39225191a63b87`
  357 B.
- Reference edition: W51 ja-en KIT (furniture, badge, Note prefix,
  font layer, PDF naming followed): footer `Lucerna　JAPANESE WEEKLY
  VOL.9　Japanese text　English explanations`, page line `Page {n} of 8`,
  gloss prefix `Note — `, P8 separator `— Page {N} —`, PDFs
  `Lucerna-VOL9-JA-EN.pdf` / `Lucerna-VOL9-JA-EN-web.pdf`.

## Contents (same as core)

P1 M-1 lead + kanji 「嵐」 + quiz; P2 weekday Christmas, solstice,
New Year cards; P3 kanji of the year + Kōhaku preview; P4 figure
skating, ekiden, Emperor's Cup; P5 Bondoro, Chiikawa, buzzwords;
P6 December price rises chart; P7 three-level language focus, error
clinic, pattern 〜までに〜てください, editor's example letter,
8 golden phrases, VOL.10 preview; P8 test + 150 answers with English
notes. Headline `M-1グランプリ、新王者が決定`.

## TO-FILL (5, carried verbatim, Japanese bridges unchanged)

1. P1 M-1 champion name/result — after 20 Dec final.
2. P3 Kōhaku song list — when NHK announces.
3. P4 figure-skating champions — after 26/27 Dec.
4. P4 high-school ekiden men's + women's champion schools — after 20 Dec.
5. P4 Emperor's Cup quarter-final results — after 23 Dec.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ja-en/`
(map.json 250 entries / 492 replacements, apply_map.py two-phase
count-verified; run logs, gate logs). Python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

1. Copy core sources/assets to edition dir; apply_map.py replaces only
   the Chinese explanation layer (glosses, notes, instructions, band
   subtitles, furniture) with English; exercise types/instructions in
   English as W51. Layer markers off (identity seg_*/mark_reader,
   plain gloss): Japanese Han → Noto JP face, English → Newsreader
   (D5 latin). D2 trailing-space fix kept from core svglib.
2. `run.py` in scratch build copy → 8 SVG, TOTAL 150, zero warnings.
3. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d` (owner.txt,
   available memory checked ≥500 MB: claims at 2,089 / 1,712 / 1,919 MB):
   `render.py` → cards 1950×2700 (4× supersampled) + raw print PDF;
   `tools/webpdf.py svg <scratch>/web-raw.pdf`.
4. Print: `tools/jpeg_passthrough.py` + `tools/font_dedup.py`.
   Web: `tools/flate_to_jpeg.py --quality 80`.
5. Text: `textmd.py` exported from source literals.

## Measurements / gates

- run.py TOTAL 150, zero FLOW/HEAD/BOX/OPTION/MATCH warnings.
- freeze baseline (core): 8/8 SVG byte-identical, core unchanged.
- freeze diff vs core: added CJK 14, adjudicated (W51 precedent, 22):
  Japanese core vocabulary quoted inside English notes (敗者復活,
  ゆず湯, 言語化, 満月, 家計, 値上げ) + 2 ideographic spaces in
  furniture. No new target-language content; Japanese body unchanged.
  Added Latin strings 400 (the English explanation layer).
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff
  [137, 138, 139, 140] (translation keys in English, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 0 DEFECT (35 titles, 442 body lines; one initial
  DEFECT `Pattern of the week` +3.8 px fixed to `Weekly pattern`).
- spill_sweep: 0 SPILL (121 OBSERVE).
- ja-core-checks: golden PHRASE=1 each, kinsoku [], TO-FILL=5,
  VOL.9=10, VOL.8=0.
- pdftotext print = web byte-identical, 51,326 B each (>0); 8 pages both.
- Web flate q80 render diff (72 dpi mean abs) 0.000076 ≤ 0.0005;
  print raw vs slim 0.000162. Text layers unchanged by compression.
- pdffonts: print Noto Sans/Serif CJK JP + Newsreader only (no SC);
  web Lucerna-prefixed JP + Newsreader likewise. One stray SC glyph
  （納， gloss wrap) found and fixed by plain gloss before final render.
- P8 answer max baseline y=2514.92 (true SVG text y), min font 13.3 px.
- Dates/weekdays verified `date -d` Asia/Tokyo (20 Sun … 27 Sun, 31 Thu).
- All 8 cards viewed full-size; fixes in proofread-round1.md.

## Deliverables SHA-256

- `2026-w52-ja-en.text.md` 38,468 B
  `0d469708bbf3c8b82709473032b711dc15667ee51727d51206fd8a82c95f3acd`
- `Lucerna-VOL9-JA-EN.pdf` 702,866 B
  `5ed6ec2fdd298c5edf1bd6bbc84540286460198b3195b7e8a9bd2b7e37caf075`
- `Lucerna-VOL9-JA-EN-web.pdf` 1,346,994 B
  `367f1c4e5f5375af8ba15c68aa1d48561c3b1542b5807bce4cec00b846348708`
- `ABSTRACT.txt` 307 B (English single line, no ASCII double quotes)
  `881f7fe4fed0c0f7b3859fba28516bfebff7f96a7e9b2c56bfc8ac8a56a9d44a`

## Proofread record

Builder self-proofread round 1 complete; see `proofread-round1.md`.
Not FINAL — independent proofread required (SOP §8). No insert,
commit, push, or index.json change by this builder.

## Fix round (2026-12-14, PROOFREAD-round2 defects)

Two English-layer fixes applied and re-rendered; full record in
FIX-LOG.md. Superseding deliverable SHA: print 702,898 B
`68ee8c9c1747be1f9e0b284e1e4306bdf99313d3bd258273b01ec1cba6eae8a1`;
web 1,347,028 B
`47cceb6186e2f20852de721604b63ee951ea7ca573f7262e84ac0667873e0cd1`;
text and ABSTRACT unchanged. Web q80 render diff 0.000069
(<= 0.0005, no q85). Independent re-proofread still required.
