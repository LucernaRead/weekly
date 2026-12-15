# WEEKLY-KIT — W52 Japanese (ja) fan-out, Korean reader edition (ja-ko), VOL.9

- Target Japanese, reader Korean. Week 2026-12-21–2026-12-27, VOL.9,
  8 pages, A2–B2, 150 exercises (A2 48 / B1 75 / B2 27; per page
  10/18/18/18/18/18/12/38; types 빈칸 채우기 50, 객관식 51,
  연결하기 12, 문장 만들기 8, 참/거짓 11, 빈칸 객관식 13, 번역 4,
  작문 1). Japanese core text frozen; explanation layer native Korean.
  Headline `M-1グランプリ、新王者が決定`. Q31 key A = 42
  （홍팀 21＋백팀 21, 특별 기획 2개 별도）.
- Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ja/`.
  Core four SHA recomputed, match core KIT: text
  `2350bdcd0d3aa54d62913e34a9150b75a0d6d4b07fa8a289d05dedca8e7aa81c`
  38,325 B; print
  `26867896ba1cbe5fbf8a0ebc583ac11838c712b0cf0c7c6c3916e5dca46b8bf2`
  916,947 B; web
  `74f12d2b6470b1806214cad2eec2482df1b70fbe3bceaa2da9f18bb1a4c8736d`
  1,732,763 B; ABSTRACT
  `6552c7689405203926f2ff3e0e9648a0593b07e67f5855da3c39225191a63b87`
  357 B.
- Takeover: predecessor builder was killed by restart drain mid-render
  (sources/SVG/gates/text/ABSTRACT done, p1 card only). Takeover
  verified the existing work, fixed 2 residue items (see
  proofread-round1.md), rebuilt, re-gated, rendered all 8 cards + PDFs.
  Furniture: footer `Lucerna　일본어 주간지 VOL.9　텍스트는 일본어
  해설은 한국어`, page line `제 {n} 면 / 총 8 면`, gloss prefix
  `해설 — `, P8 separator `— 제 {N} 면 —`, PDFs
  `Lucerna-VOL9-JA-KO.pdf` / `Lucerna-VOL9-JA-KO-web.pdf`.

## Contents (same as core)

P1 M-1 lead + kanji 「嵐」 + quiz; P2 weekday Christmas, solstice
（동지）, New Year cards; P3 kanji of the year + Kōhaku preview;
P4 figure skating, ekiden, Emperor's Cup （천황배 8강전）; P5 Bondoro
stickers, Chiikawa, buzzwords; P6 December price rises (167 품목）
+ kanji-vote chart; P7 three-level language focus, error clinic,
pattern 〜までに〜てください （그날 포함）, editor's example reader
letter (complete, with disclosure), 8 golden phrases, VOL.10 preview;
P8 test + 150 answers with Korean notes.

## TO-FILL (5, carried verbatim, Japanese bridges unchanged)

1. P1 M-1 champion name/result — after Dec 20 final.
2. P3 Kōhaku song list — when NHK announces.
3. P4 figure-skating champions — after Dec 26/27.
4. P4 high-school ekiden men's + women's champion schools — after Dec 20.
5. P4 Emperor's Cup quarter-final results — after Dec 23.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ja-ko/`
(map.json + apply_map.py two-phase count-verified; run/gate/render logs).
Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Edition dir `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ja-ko/`.

1. Copy core sources/assets; apply_map replaces only the Chinese
   explanation layer with Korean. Font layer: `svglib.py` reader face
   SC → KR (`_kr_index`, families Noto Serif/Sans CJK KR,
   `_D5_READER="cjk"`, Hangul + reader-layer Han routed to KR, core
   Japanese to JP — dual JP+KR, never single-face); D2 trailing-space
   fix kept from core.
2. `run.py` → 8 SVG, TOTAL 150, zero warnings.
3. Render under lock `/home/hatch/workspace/weekly-git/tools/render.lock.d`
   (predecessor's same-edition claim inherited in place after pid-death
   verification, owner.txt rewritten, available 1,338 MB ≥ 500 MB;
   own lock released after): `render.py` → cards 1950×2700
   (4× supersampled) + raw print PDF; `tools/webpdf.py svg
   <scratch>/web-raw.pdf`.
4. Print: `tools/jpeg_passthrough.py` (A4 150 PPI cap) +
   `tools/font_dedup.py`. Web: `tools/flate_to_jpeg.py --quality 80`
   (q85 not needed — see diff below; recorded here per dispatch).
5. Text: `textmd.py . 2026-w52-ja-ko 2026-w52-ja-ko.text.md
   "Lucerna 일본어 주간지 VOL.9 — M-1グランプリ新王者・今年の漢字「嵐」・全日本フィギュア"`
   (from source literals; title fixed in R2 fix, was headline only).

## Measurements / gates

- run.py TOTAL 150, zero FLOW/HEAD/BOX/OPTION/MATCH warnings.
- freeze baseline (core, predecessor): 8/8 SVG byte-identical.
- freeze diff vs core: added CJK 3,289 (R2 fix; was 3,290) (Hangul explanation layer +
  quoted core vocab 敗者復活/値上げ/ゆず湯/満月/家計 + ideographic
  spaces; adjudicated, no new target content); added Latin 8 strings
  (M-1/km segmentation inside Korean notes).
- p8.py compare: CLEAN, 150/150 noted both sides (note-set equal),
  keydiff [137, 138, 139, 140] (Korean translation keys, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 0 DEFECT (48 titles, 568 body lines).
- spill_sweep: 0 SPILL (201 OBSERVE).
- ja-core-checks: golden PHRASE=1 each, kinsoku [], TO-FILL=5,
  VOL.9=10, VOL.8=0.
- pdftotext print = web byte-identical, 55,046 B each (>0); 8 pages both.
  Compression steps leave text byte-identical (raw/slim/q80 all 55,046 B).
- Web flate q80 render diff (72 dpi mean abs, R2 rebuild): mean
  0.000069, worst page 0.000187 ≤ 0.0005 — q85 not required.
  Print raw→slim (jpeg-passthrough + font-dedup) 72 dpi diff mean
  0.003561 (dedup font AA/hinting at 72 dpi; page visually identical,
  text byte-identical). Text layers unchanged by compression.
- pdffonts: print Noto Sans/Serif CJK JP + KR (no SC/TC);
  web Lucerna-prefixed JP + KR likewise. Dual-layer verified.
- P8 answer max baseline y=2530.35 (true SVG text y, footer rule
  2596), answer minimum font size 13.3 px.
- Dates/weekdays verified `date -d` Asia/Tokyo (Dec 20 Sun … 27 Sun,
  31 Thu; Jan 2 Sat, 3 Sun, 4 Mon).
- All 8 cards viewed full-size; clean (see proofread-round1.md).

## Deliverables SHA-256

- `2026-w52-ja-ko.text.md` 38,651 B
  `4767f6b6f695cea3f1348044a249c692b7a132a8c51d0ac7902269c120c17eaa`
- `Lucerna-VOL9-JA-KO.pdf` 779,910 B
  `01c49fae0406d5a79fbf25ffdeaa948d44c3786297c9e887ed8a8c1d575c9f22`
- `Lucerna-VOL9-JA-KO-web.pdf` 1,576,802 B
  `8d48ede1a7bb5546732eb101add8234a1242ea65bc3e4be5d5039d0ac414dd87`
- `ABSTRACT.txt` 433 B (Korean single line, no ASCII double quotes)
  `718b6101e6dcbb919dc17fe94c1ce132ef61e4510247a1b0df1553b9f3cc54fd`

## Proofread record

Builder self-proofread round 1 complete (2 fixes, rebuilt, re-gated);
see `proofread-round1.md`. Independent PROOFREAD-R2 NOT FINAL (2 items)
fixed by R2 fix agent: (1) text.md title line now Korean masthead form
`Lucerna 일본어 주간지 VOL.9 — M-1グランプリ新王者・今年の漢字「嵐」・全日本フィギュア`;
(2) P2/P5 And-you person unified singular 당신의 (여러분 removed
edition-wide, 0 left in sources/SVG/text/PDF). Whole edition clean
re-rendered (8 SVG/cards, print+web), all gates re-run green (run TOTAL
150 zero warnings; p8 CLEAN keydiff [137,138,139,140]; occlusion 0;
boxtitle 0 DEFECT; spill 0; JP+KR dual fonts; TO-FILL 5 verbatim).
Not FINAL — independent re-proofread required (SOP §8). No insert,
commit, push, or index.json change.
