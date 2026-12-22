# WEEKLY-KIT — W53 Japanese (ja) fan-out, Korean reader edition (ja-ko), VOL.10

- Target Japanese, reader Korean. Week 2026-12-28–2027-01-03, VOL.10,
  8 pages, A2–B2, 150 exercises (A2 48 / B1 75 / B2 27; per page
  10/18/18/18/18/18/12/38; types 빈칸 채우기 50, 객관식 51,
  연결하기 12, 문장 만들기 8, 참/거짓 11, 빈칸 객관식 13, 번역 4,
  작문 1). Japanese core text frozen; explanation layer native Korean
  (해요체, 당신은요? singular as W52 ja-ko). Headline
  `たすきをつなぐ正月、箱根駅伝`.
- Core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-ja/`
  (independent proofread round 4 FINAL). Core four SHA recomputed at
  start, all match core KIT: text
  `17b32f17aab3fdff7792466963a08eab3c0025c7eef63e0936b54eb2a3140701`
  37,106 B; print
  `bbc51212cd92290ca406e315e809fdd52aea350394525c78904099c343df4ef8`
  916,662 B; web
  `9ca82918d7c2fa790ce0a1f1c3e5dce612ab1307377d2cac7413dd8410ab4719`
  1,764,869 B; ABSTRACT
  `64f5c5a1a2726015afcf57cacb1c1bc36a182a7e37857ea254573dab33051295`
  302 B. Seed for insert: exercises=150, excerpt verbatim from
  published sibling 2026-w53-ja-en frontmatter:
  `箱根駅伝の往路は、1月2日に行われます。朝8時に東京の大手町を出て、箱根の芦ノ湖まで走ります。`
- Furniture (W52 ja-ko + W53 de-ko Korean-column precedent): footer
  `Lucerna　일본어 주간지 VOL.10　텍스트는 일본어　해설은 한국어`,
  page line `제 {n} 면 / 총 8 면`, gloss prefix `해설 — `,
  answers pointer `정답은 8면에 있어요`, P8 separator `— 제 {N} 면 —`,
  PDFs `Lucerna-VOL10-JA-KO.pdf` / `Lucerna-VOL10-JA-KO-web.pdf`.
  Badge pairing visible every page (footer + 해설 gloss + Korean
  band subtitles).

## Contents (same as core)

P1 Hakone Ekiden lead + Kōhaku song list + quiz; P2 going home,
hatsumode, first sales; P3 Kōhaku, Record Taisho, joya no kane;
P4 Hakone, New Year Ekiden, high-school soccer/rugby, university
rugby semi-finals; P5 otoshidama rates, year of the sheep;
P6 JTB travel forecast chart, furusato nozei, customs chart;
P7 three-level language focus, error clinic, pattern
〜までに〜てください, editor's example letter, 8 golden phrases,
VOL.11 preview; P8 test + 150 answers with Korean notes.

## TO-FILL (6, carried verbatim, Japanese bridges unchanged)

1. P1 Hakone outbound/return/overall winners — after Jan 2–3.
2. P3 Kōhaku running order + result — after NHK announcement / Dec 31.
3. P3 Record Taisho winning work — after Dec 30 broadcast.
4. P4 Hakone overall winner + seed rights — after Jan 3 return leg.
5. P4 New Year Ekiden winner — after Jan 1 race.
6. P4 University rugby semi-final results — after Jan 2 matches.

Nothing pre-written. Grep: text.md 6, pdftotext print 6, web 6.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-ja-ko/`
(translations.json 224 entries, map.json 262 entries / 465
replacements, apply_map.py two-phase count-verified, patch_lib.py,
patch_junction.py, fix1.py, checks.py, render_diff.py, qc/, gate
logs, fat/raw PDFs). Python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Build sources edited only via exec Python scripts (count assertions).

1. Copy core sources/assets to edition dir; apply_map replaces only
   the Chinese explanation layer with Korean. Font layer: core
   svglib reader face SC → KR (`_kr_index`, TTC index JP=0 core /
   KR=1 reader, families Noto Serif/Sans CJK JP + KR,
   `_D5_READER="cjk"`, Hangul + reader-layer Han → KR, core
   Japanese → JP — dual JP+KR, never single-face, no SC/TC);
   core wrap layer-carry fix kept; Hangul word-token wrap,
   NO_START += `.,!?%)`; KR kern-off measurement, D2 trailing-space
   fix kept, D2c KR per-glyph rounded advance, D2d Hangul junction
   guard (`_JUNCTION_GAP` 1.2 px, de-ko precedent).
2. `run.py` → 8 SVG, TOTAL 150, zero warnings.
3. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d` (mkdir,
   owner.txt `w53-ja-ko-builder pid=45099 2026-12-22T06:10:05Z`
   read back before rendering, MemAvailable 1,389,024 kB at claim,
   1,082,596 kB before render.py, 2,196,368 kB before webpdf;
   released own lock only): `render.py` → cards 1950×2700
   (4× supersampled) + raw print PDF;
   `tools/webpdf.py svg <scratch>/web-raw.pdf`.
4. Print: `tools/jpeg_passthrough.py` (A4 150 PPI cap) +
   `tools/font_dedup.py`. Web: `tools/flate_to_jpeg.py --quality 80`.
5. Text: `textmd.py . 2026-w53-ja-ko 2026-w53-ja-ko.text.md
   "Lucerna 일본어 주간지 VOL.10 — たすきをつなぐ正月、箱根駅伝・紅白歌合戦・除夜の鐘"`
   (from source literals, not PDF).

## Measurements / gates

- run.py TOTAL 150, zero FLOW/HEAD/BOX/OPTION/MATCH warnings.
  Flow ends: P1-quiz 2524/2540, P4-ex 2580/2580, P8-keys 2366/2540.
- freeze baseline (core): 8/8 SVG byte-identical, core unchanged.
- freeze diff vs core: added CJK 3,288 = Hangul 3,271 (Korean
  explanation layer) + ideographic space 7 + 『私の今年の漢字』
  quoted title, 予測 in its own gloss note, 「」 — adjudicated,
  no new Japanese core text; removed kana are run fragments of
  Japanese terms inside the old Chinese notes, re-segmented.
  Added Latin strings 2 (`85. A — JTB `, `99. × — JTB ` run
  fragments at Hangul boundaries).
- p8.py compare: CLEAN, 150/150 noted both sides (note-set equal),
  keydiff [137, 138, 139, 140] (Korean translation keys, expected).
  P8 answer max baseline y=2514.92 (true SVG text y, same as core),
  answer minimum font size 13.3 px. P8 notes crop viewed
  (scratch qc/p8-notes-crop.png): notes 1–150 all printed, no
  footer intrusion.
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 0 DEFECT (48 titles, 613 body lines; one initial
  DEFECT, P1 sources line +30.3 px, fixed by shortening).
- spill_sweep: 0 SPILL (177 OBSERVE; one initial SPILL, P2
  lucky-bag gloss, fixed by shortening).
- ja-core-checks: golden PHRASE=1 each, kinsoku [], TO-FILL=6,
  VOL.10=10, VOL.9=0.
- Seam scan (checks.py, bidirectional, whole book, character
  level): 540 Hangul↔non-Hangul no-space junctions measured from
  SVG run coordinates with true-ink bearings; minimum ink gap
  1.13 SVG units (0.85 pt), none below the 0.5 pt gate; D2d
  junction guard active in svglib.
- pdftotext print = web byte-identical, 53,386 B each (>0);
  8 pages both, 1462.5×2025 pt. TO-FILL 6 each.
- Web flate q80 render diff (72 dpi mean abs): mean 0.000069,
  worst page 0.000187 ≤ 0.0005. Print raw→final mean 0.003419
  (font_dedup subset AA at 72 dpi, as ja-en/W52 ja-ko; text layer
  byte-identical, pages viewed, no glyph damage).
- pdffonts: print Noto Sans/Serif CJK JP + KR only (no SC/TC);
  web Lucerna-prefixed JP + KR likewise. Every font
  embedded/subset/ToUnicode = yes/yes/yes on both PDFs.
  Dual-layer verified.
- .text.md internal-semantics grep: 0 hits for standalone
  serif/sans, colour codes, font names, SOP/proofread/lint/scratch/
  registry/build-log terms (the one `.py` hit is the standard
  export header line, same as published ja-en).
- Dates/weekdays verified `date -d` Asia/Tokyo (Dec 28 Mon,
  29 Tue, 30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun, 4 Mon, 7 Thu,
  10 Sun, 11 Mon) — all match print + ABSTRACT.
- All 8 cards viewed full-size; clean (see proofread-round1.md).
  여러분 0 in sources/SVG/text/PDF (singular 당신은요? throughout).

## Deliverables SHA-256

- `2026-w53-ja-ko.text.md` 37,430 B
  `6e2527c87032966170fd357db96698ce89317755df23de4eea3e39167621727a`
- `Lucerna-VOL10-JA-KO.pdf` 793,827 B
  `41b7215bcc379d745ec5b98d74a894e1595c81e273d388e996cf91c10c2a81b2`
- `Lucerna-VOL10-JA-KO-web.pdf` 1,603,772 B
  `cf2dbfeaad879a79217155d77f53959aaa9b1666cb31f11885dd51b843e7dc36`
- `ABSTRACT.txt` 424 B (Korean single line, no ASCII double quotes)
  `98cba839fc1ed5abfe3813eb7c68119c5c73404f46dd5b29c2e42e5948fa4bb4`

## Proofread record

Builder self-proofread round 1 complete (2 fixes, rebuilt,
re-gated); see `proofread-round1.md`. Not FINAL — independent
proofread required (SOP §8), and the 6 TO-FILL bridges must be
filled after their events with a full re-proofread before
publication. No insert, commit, push, or index.json change by
this builder.
