# WEEKLY-KIT — W53 Japanese (ja) fan-out, Dutch reader edition (ja-nl), VOL.10

- Target Japanese, reader Dutch. Week 2026-12-28–2027-01-03, VOL.10,
  8 pages, A2–B2, 150 exercises (A2 48 / B1 75 / B2 27; per page
  10/18/18/18/18/18/12/38). Japanese core text frozen; explanation
  layer rewritten natively in Dutch (de/het, verb position, Dutch
  date/time and decimal-comma conventions in the Dutch layer).
- Core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-ja/`
  (independent proofread round 4 FINAL, 6 by-design TO-FILL bridges).
  Core four SHA recomputed at start, all match KIT: text
  `17b32f17aab3fdff7792466963a08eab3c0025c7eef63e0936b54eb2a3140701`
  37,106 B; print
  `bbc51212cd92290ca406e315e809fdd52aea350394525c78904099c343df4ef8`
  916,662 B; web
  `9ca82918d7c2fa790ce0a1f1c3e5dce612ab1307377d2cac7413dd8410ab4719`
  1,764,869 B; ABSTRACT
  `64f5c5a1a2726015afcf57cacb1c1bc36a182a7e37857ea254573dab33051295`
  302 B.
- Excerpt seed (ja family, verbatim, exercises=150):
  「箱根駅伝の往路は、1月2日に行われます。朝8時に東京の大手町を出て、箱根の芦ノ湖まで走ります。」
- Furniture verbatim from `tables.py furniture nl --target ja`
  (VOL.10): badge `TEKSTEN IN HET JAPANS　UITLEG IN HET NEDERLANDS — DE
  EDITIE VOOR NEDERLANDSTALIGE LEZERS` (P1 subtitle slot, 16 px),
  footer `Lucerna　JAPANS WEEKBLAD VOL.10　TEKSTEN IN HET JAPANS　UITLEG
  IN HET NEDERLANDS`, page line `Pagina {n} van 8`, gloss prefix
  `Uitleg — `. P8 separator `— Pagina {N} —` (tables p8_separator
  null; family pattern). PDFs `Lucerna-VOL10-JA-NL.pdf` /
  `Lucerna-VOL10-JA-NL-web.pdf`.

## Contents (same as core)

P1 Hakone Ekiden lead + Kōhaku song list + quiz; P2 going home,
hatsumode, first sales; P3 Kōhaku, Record Taisho, joya no kane;
P4 Hakone, New Year Ekiden, high-school soccer/rugby, university
rugby semi-finals; P5 otoshidama rates, year of the sheep;
P6 JTB travel forecast chart, furusato nozei, customs chart;
P7 three-level language focus, error clinic, pattern
〜までに〜てください, editor's example letter, 8 golden phrases,
VOL.11 preview; P8 test + 150 answers with Dutch notes.
Headline `たすきをつなぐ正月、箱根駅伝`.

## TO-FILL (6, carried verbatim, Japanese bridges unchanged, same order)

1. P1 Hakone outbound/return/overall winners — after Jan 2–3.
2. P3 Kohaku running order + result — after NHK announcement / Dec 31.
3. P3 Record Taisho winning work — after Dec 30 broadcast.
4. P4 Hakone overall winner + seed rights — after Jan 3 return leg.
5. P4 New Year Ekiden winner — after Jan 1 race.
6. P4 University rugby semi-final results — after Jan 2 matches.

## Translation keys (keydiff 137–140, Dutch)

- 137. De heenweg van de Hakone Ekiden is op 2 januari.
- 138. De eerste zonsopgang in Tokio is op 1 januari rond 6.50 uur.
- 139. 2027 is het jaar van het schaap.
- 140. JTB publiceerde op 3 december de prognose voor nieuwjaarsreizen.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ja-nl/`
(map.json 229 entries, apply_map.py two-phase count-verified, 476
replacements incl. furniture/textmd labels; run/gate logs, reg.tsv).
Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

1. Copy core sources/assets to edition dir; explanation layer
   (glosses, notes, instructions, band subtitles, furniture) rewritten
   in Dutch via count-asserted literal map; Japanese core untouched.
   Layer markers off (identity seg_*/mark_reader, plain gloss):
   Japanese Han/kana → Noto CJK JP face (index 0), Dutch → Newsreader.
   D2 trailing-space fix kept from core svglib. No single-face
   Simplified default anywhere.
2. `run.py` → 8 SVG, TOTAL 150, zero warnings.
3. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d` (mkdir,
   owner.txt read back, released only my own lock; available memory
   1,000 MB at claim, 1,009 MB before webpdf): `render.py` → cards
   1950×2700 + raw print PDF; `tools/webpdf.py svg <scratch>/web-raw.pdf`.
4. Print: `tools/jpeg_passthrough.py` + `tools/font_dedup.py`.
   Web: `tools/flate_to_jpeg.py --quality 80`.
5. Text: `textmd.py` exported from source literals.

## Measurements / gates

- run.py TOTAL 150, zero FLOW/HEAD/BOX/OPTION/MATCH warnings.
- freeze baseline (core): 8/8 SVG byte-identical, core unchanged.
- freeze diff vs core `--strict-cjk`: added CJK 0. Added Latin
  strings 413 (the Dutch explanation layer). Removed Japanese is the
  P1 subtitle slot replaced by the tables badge plus gloss-head
  re-segmentation; no article/exercise Japanese removed.
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff
  [137, 138, 139, 140] (translation keys in Dutch, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0 (one initial
  TEXTX, P8 matching instruction too long, fixed by shortening).
- boxtitle_check: 0 DEFECT (35 titles, 480 body lines; one initial
  DEFECT, P7 Weekpatroon title, fixed by shortening).
- spill_sweep: 0 SPILL (113 OBSERVE).
- style_check rc=0; pdf_edge_scan 0 TOUCH, 0 NEAR (8 pages).
- ja-core-checks: golden PHRASE=1 each, kinsoku [], TO-FILL=6,
  VOL.10=10, VOL.9=0.
- pdftotext print = web byte-identical, 51,241 B each (>0);
  8 pages both, 1462.5×2025 pt.
- Web flate q80 render diff (72 dpi mean abs) 0.000052 ≤ 0.0005.
- pdffonts: print Noto Sans/Serif CJK JP + Newsreader only (no SC);
  web Lucerna-prefixed JP + Newsreader likewise. Japanese glyphs
  visually checked on all 8 cards (JP forms, no Simplified defaults).
- P8 answer max baseline y=2515.05 (true SVG text y), min font 13.3 px.
- Dates/weekdays verified `date -d` Asia/Tokyo (Dec 18 Fri, 25 Fri,
  26 Sat, 28 Mon, 29 Tue, 30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun,
  4 Mon, 5 Tue, 7 Thu, 10 Sun, 11 Mon).
- All 8 cards viewed full-size; fixes in proofread-round1.md.

## Deliverables SHA-256

- `2026-w53-ja-nl.text.md` 37,424 B
  `3ae161d4d3bcc81647f2f1fb68e376375f2533331c62c1d0b782983643991524`
- `Lucerna-VOL10-JA-NL.pdf` 725,191 B
  `8c849a6b3a66901f3c6b2a98a6b85d0ab1ff7630f06c00adf0a6d786e765f663`
- `Lucerna-VOL10-JA-NL-web.pdf` 1,385,141 B
  `ab03834d81e1477529ba6831460b73b4f919425bd2a79c1de7096d0e3aaa30b6`
- `ABSTRACT.txt` 467 B (Dutch single line, no ASCII double quotes)
  `8b4be25a39bcf2347ccd19ee9b18240a97597059dd8773615d54ac42eb7954f7`

## Proofread record

Builder self-proofread round 1 complete; see `proofread-round1.md`.
Not FINAL — independent proofread required (SOP §8), and the 6
TO-FILL bridges must be filled after their events with a full
re-proofread before publication. No insert, commit, push, or
index.json change by this builder.

Fix round (proofread-round2 findings 1–6, Dutch layer only): see
`FIX-LOG.md`. Re-rendered, all gates re-run green; not FINAL —
fresh independent proofread required (SOP §8).
