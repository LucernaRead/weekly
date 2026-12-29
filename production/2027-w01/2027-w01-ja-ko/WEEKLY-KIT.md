# WEEKLY-KIT — 2027-w01 Japanese (ja) fan-out, Korean reader edition (ja-ko), VOL.11

- Target Japanese, reader Korean. Week 2027-01-04–01-10, VOL.11,
  8 pages, A2–B2, 150 exercises (A2 48 / B1 75 / B2 27; per page
  10/18/18/18/18/18/12/38; types 빈칸 채우기 50, 객관식 51,
  연결하기 12, 문장 만들기 8, 참/거짓 11, 빈칸 객관식 13, 번역 4,
  작문 1). Japanese core text frozen; explanation layer native Korean
  (해요체, 당신은요? singular as W53 ja-ko). Headline
  `仕事始めの月曜、街が動き出す`.
- Core: `/home/hatch/workspace/weekly-git/production/2027-w01/core-ja/`
  (independent proofread round 3: zero new findings; NOT FINAL only
  for the 7 by-design TO-FILL bridges). Core four SHA recomputed at
  start, all match dispatch/core KIT: text
  `1848326c40886be3561bbbfce7aaac926a919a437b09ba22e19cbae69d8cc804`
  38,971 B; print
  `9f836cfc347a24a26abe0c82609ad0a4d86085a3a55113f88bfd2ec8574752f9`
  925,848 B; web
  `cc4471b80807503d563a77c7ce00c5a4d5a10f85e5aa5b59f3338155dc229d2d`
  1,777,119 B; ABSTRACT
  `ee445ebe64802e72a503d0bca20caea51dfe8af8aa488d13414975f9e1e13384`
  313 B.
- Reference editions: W53 ja-ko (furniture, font layer, PDF naming)
  and this week's ja-en (map entry list). Furniture: footer
  `Lucerna　일본어 주간지 VOL.11　텍스트는 일본어　해설은 한국어`,
  page line `제 {n} 면 / 총 8 면`, gloss prefix `해설 — `,
  answers pointer `정답은 8면에 있어요`, P8 separator `— 제 {N} 면 —`,
  PDFs `Lucerna-VOL11-JA-KO.pdf` / `Lucerna-VOL11-JA-KO-web.pdf`.
  Badge pairing visible every page (footer + 해설 gloss + Korean
  band subtitles).
- Trend/fact sources: core KIT + `hidden_files/w01/trend-ja.md`
  (researched 2026-12-28); no new facts introduced in the Korean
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
VOL.12 preview; P8 test + 150 answers with Korean notes.

## TO-FILL (7, carried verbatim, Japanese bridges unchanged)

1. P1 Daihakai day share-price movement — after Jan 4 trading.
2. P3 turning-twenty ceremony scenes — after Jan 10–11 ceremonies.
3. P3 Kōhaku result — after Dec 31 broadcast.
4. P4 Spring High volleyball champions — after Jan 10 finals.
5. P4 Hanazono champion — after Jan 7 final.
6. P4 university rugby champion — after Jan 10 final.
7. P4 Hakone Ekiden overall winner — after Jan 3 return leg.

Nothing pre-written. Grep: text.md 7, pdftotext print 7, web 7.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-ja-ko/`
(translations.json 217 entries, map.json 217 entries / 468
replacements, apply_map.py two-phase count-verified, seam_scan.py,
render_locked.sh, registry.tsv, gate logs, raw PDFs). Python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

1. Copy core sources/assets to edition dir; apply_map replaces only
   the Chinese explanation layer with Korean. Font layer: W53 ja-ko
   `svglib.py` verbatim (reader face SC → KR, `_kr_index`, TTC index
   JP=0 core / KR=1 reader, families Noto Serif/Sans CJK JP + KR,
   `_D5_READER="cjk"`, Hangul + reader-layer Han → KR, core Japanese
   → JP — dual JP+KR, never single-face, no SC/TC); Hangul word-token
   wrap, NO_START += `.,!?%)`; KR kern-off measurement, D2
   trailing-space fix kept, D2c KR per-glyph rounded advance, D2d
   Hangul junction guard (`_JUNCTION_GAP` 1.2 px).
2. `run.py` → 8 SVG, TOTAL 150, zero warnings.
3. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d` (mkdir,
   owner.txt read back before rendering, MemAvailable 2,262 MB at
   claim; released own lock only): `render.py` → cards 1950×2700
   (4× supersampled) + raw print PDF;
   `tools/webpdf.py svg <scratch>/web-raw.pdf`.
4. Print: `tools/jpeg_passthrough.py` + `tools/font_dedup.py`.
   Web: `tools/flate_to_jpeg.py --quality 80`.
5. Text: `textmd.py . 2027-w01-ja-ko 2027-w01-ja-ko.text.md
   "Lucerna 일본어 주간지 VOL.11 — 仕事始めの月曜、街が動き出す・二十歳のつどい・七草"`
   (from source literals, not PDF).

## Measurements / gates

- run.py TOTAL 150, zero FLOW/HEAD/BOX/OPTION warnings. Flow ends:
  P1-quiz 2524/2540, P8-keys 2351/2540.
- freeze baseline (core): 8/8 SVG byte-identical, core unchanged.
- freeze diff vs core: added CJK 3,171 = Hangul Korean explanation
  layer + ideographic spaces + re-segmented Japanese headwords
  （仕事始め/窓口/成人の日/節目/成年年齢/二十歳/成人式/連覇 fragments)
  — adjudicated, no new Japanese core text. Added Latin strings 1
  (`84. C — 10` run fragment at a Hangul boundary).
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff
  [137, 138, 139, 140] (Korean translation keys, expected).
  P8 answer max baseline y=2530.35 (true SVG text y, footer
  excluded), answer minimum font size 13.3 px.
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 0 DEFECT (48 titles, 637 body lines).
- spill_sweep: 0 SPILL (185 OBSERVE).
- ja-core-checks: golden PHRASE=1 each, kinsoku [], TO-FILL=7,
  VOL.11=10, VOL.10=0.
- Seam scan (bidirectional, whole book, SVG run coordinates,
  true-ink bearings): 515 Hangul↔non-Hangul no-space junctions,
  minimum ink gap 1.14 px = 0.85 pt, none below the 0.5 pt gate,
  none negative; D2/D2c/D2d active in svglib.
- pdftotext print = web byte-identical, 54,730 B each (>0);
  8 pages both, 1462.5×2025 pt. TO-FILL 7 each.
- Web flate q80 render diff (72 dpi mean abs): mean 0.000098,
  worst page 0.000377 ≤ 0.0005. Print raw→final mean 0.000130,
  worst 0.000479 ≤ 0.0005; text layer byte-identical.
- pdffonts: print Noto Sans/Serif CJK JP + KR only (no SC/TC);
  web Lucerna-prefixed JP + KR likewise. Every font
  embedded/subset/ToUnicode = yes/yes/yes on both PDFs.
  Dual-layer verified.
- All 8 cards viewed full-size; clean (see proofread-round1.md).
  여러분 0 in sources/SVG (singular 당신은요? throughout).

## Deliverables SHA-256

- `2027-w01-ja-ko.text.md` 39,310 B
  `8908eb35fe003cec9cce60308165a11650edcb040e4e00c199cc2bcc7b17e245`
- `Lucerna-VOL11-JA-KO.pdf` 802,662 B
  `209f5730f7f1a78985197c8ad41e21badbcedbbab503ef9a34de2f7ff210e19a`
- `Lucerna-VOL11-JA-KO-web.pdf` 1,599,416 B
  `ac43468972a216d40d9429d4740047119241def93df8ba5c9da9d2994f039446`
- `ABSTRACT.txt` 494 B (Korean single line, no ASCII double quotes)
  `3fb36882324f5f99dfa70bd688c2f81b4172da3056facc4d6de0bd7378b685bb`

## Proofread record

Builder self-proofread round 1 complete; see `proofread-round1.md`.
Not FINAL — independent proofread required (SOP §8), and the 7
TO-FILL bridges must be filled after their events with a full
re-proofread before publication. No insert, commit, push, or
index.json change by this builder.
