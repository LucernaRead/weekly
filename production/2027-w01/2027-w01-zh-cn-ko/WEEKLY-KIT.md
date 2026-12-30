# WEEKLY-KIT — 2027-w01 Simplified Chinese (zh-cn) fan-out, Korean reader edition (zh-cn-ko), VOL.11

- Target Simplified Chinese, reader Korean. Week 2027-01-04–01-10, VOL.11,
  8 pages, A2–B2, 150 exercises (A2 59 / B1 65 / B2 26; per page
  10/18/18/18/18/18/12/38; types 完成句子 69, 单选 49, 词汇配对 20,
  完形单选 11, 写作 1, model 133 chars). Chinese core text frozen;
  explanation layer native Korean (해요체, 여러분은요? as W53 zh-cn-ko).
  Headline `小寒遇上冰雪节，哈尔滨开门迎客`. Word of week 年货 niánhuò (P1).
- Core: `/home/hatch/workspace/weekly-git/production/2027-w01/core-zh-cn/`
  FINAL text SHA verified at start:
  `9a90fed8c0285543a4fbc6f9de5bda3ba1739bad9e2662af1bb752fffd509fcc`
  49,534 B (matches dispatch). Core print
  `27bd7c64f335e0428b7993334fc172e9983c3a7c24e977986a38cc1c4494e0ac`
  879,701 B; web
  `0f2c9aa2ceca5ed842ea67205b433157f726ee2dade90b233ea05bc9b2e15e34`
  717,357 B; ABSTRACT
  `56b3993bdf2f0e4bf66d66c553d0a0589ef2e5c16bec9337b49ae629e2e02779` 398 B.
- Reference editions: W53 zh-cn-ko (furniture, KR font layer, PDF naming),
  this week's zh-cn-ja (map method), ja-ko (D2c/D2d junction guard).
  Furniture: masthead badge `简体中文正文　한국어 해설 — 간체 중국어 본문,
  한국어 해설, 한국어 독자를 위한 판`, footer
  `Lucerna　简体中文周报 VOL.11　본문은 간체 중국어　해설은 한국어`,
  page line `제{n}면／전체 {total}면`, gloss prefix `참고｜`,
  answers pointer `답은 8면에 있어요`, P8 separator `— 제 {N} 면 —`,
  PDFs `Lucerna-VOL11-zh-cn-ko.pdf` / `Lucerna-VOL11-zh-cn-ko-web.pdf`.
  Badge pairing visible on masthead and every footer.
- Trend/fact sources: core KIT + `hidden_files/w01/trend-zh-cn.md`;
  no new facts in the Korean layer. Dates/weekdays re-verified
  `date -d` Asia/Shanghai (Jan 4 Mon – Jan 10 Sun, Jan 15 Fri,
  Jan 20 Wed, Feb 6 Sat).

## Contents (same as core)

P1 小寒/冰雪节 lead + calendar + contents + 年货 + briefs + quiz;
P2 back-to-work week, 小寒, 年货 list, Spring Festival travel tickets;
P3 Jan 8 new films, Spring Festival season preview; P4 CBA week + ice
festival; P5 Genshin wish deadline, listening report, annual words;
P6 JD spend-and-save / rebate chart (percentages calculated by Lucerna
from published tiers, labelled); P7 measure words, 先…再…, 满减与口径,
error clinic, editor's example letter, 8 golden phrases, VOL.12 preview;
P8 test + 150 answers with Korean notes.

## TO-FILL (7 items / 8 occurrences, carried verbatim, no answer depends on them)

1. TO-FILL-1 (P1+P6, due 2027-01-04): New Year holiday actual travel total.
2. TO-FILL-2 (P3, due 2027-01-04): New Year's Eve gala final programmes/guests.
3. TO-FILL-3 (P3, due 2027-01-04): final New Year season box office etc.
4. TO-FILL-4 (P4, due 2027-01-10): CBA official fixtures and scores.
5. TO-FILL-5 (P4, due 2027-01-04): New Year climb actual participants.
6. TO-FILL-6 (P5, due 2027-01-04): listening-report sharing heat / chart.
7. TO-FILL-7 (P7, due 2027-01-11): real reader letters / best P8 essay,
   disclosed as deferred to VOL.12.

Nothing pre-written. Grep: text.md 8, pdftotext print 8, web 8.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-zh-cn-ko/`
(build_map.py, map.json 345 entries / 458 replacements, apply_map.py
two-phase count-verified, seam_scan.py, render_pipeline.sh, gate logs,
raw PDFs). Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

1. Copy core sources/assets to edition dir; apply_map replaces only the
   English explanation layer with Korean. Font layer: W53 zh-cn-ko
   `svglib.py` (Hangul → KR face TTC 1, Han core → SC face TTC 2, dual
   SC+KR, never single-face, no TC/JP) plus ja-ko D2c KR per-glyph
   rounded advance, D2d Hangul junction guard (`_JUNCTION_GAP` 1.2 px),
   KR kern-off measurement; D1/D2 space fixes kept.
2. `run.py` → 8 SVG, TOTAL 150, zero warnings (P1 gloss trimmed to fit).
3. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d` (mkdir,
   owner.txt, MemAvailable 1,353 MB at claim 2026-12-28T21:35:33Z;
   released own lock only): `render.py` → cards 1950×2700 + raw print
   PDF; `tools/webpdf.py svg <scratch>/web-raw.pdf`.
4. Print/web: `tools/flate_to_jpeg.py --quality 80` +
   `tools/font_dedup.py`.
5. Text: `dump_reg.py --textmd` → `2027-w01-zh-cn-ko.text.md`.

## Measurements / gates

- run.py TOTAL 150, zero FLOW/HEAD/BOX warnings.
- freeze baseline (core): 8/8 SVG byte-identical, core unchanged.
- freeze diff vs core: added CJK 3,776 = Hangul 3,767 + ideographic
  spaces 7 + 《》 1 pair (Korean note title); added Han ideographs 0 —
  adjudicated, no new Chinese core text. Removed Han only the badge
  line and re-wrapped fragments.
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff [].
  P8 answer minimum font 9.975 pt, last answer baseline 1892.8 pt
  (footer line 1947.0 pt).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 0 DEFECT / 0 OBSERVE / 0 marginal (103 titles,
  904 body lines). spill_sweep: 0 SPILL (214 OBSERVE).
- Seam scan (bidirectional Hangul↔non-Hangul, SVG run coordinates,
  true-ink bearings): 690 junctions, minimum ink gap 1.14 px =
  0.85 pt, none below the 0.5 pt gate, none negative. (Before the
  D2c/D2d port: 300 negative — fixed and re-measured.)
- pdftotext print = web byte-identical, 52,938 B each (>0);
  8 pages both, 1462.5×2025 pt. TO-FILL 8 each.
- Render diff web vs print (72 dpi mean abs): mean 0.000405 ≤ 0.0005,
  worst page P1 0.001609 (large image downscale, as core).
- pdffonts: print Noto Serif/Sans CJK SC + KR + Newsreader +
  UnifrakturMaguntia; web Lucerna-prefixed SC + KR likewise.
  No TC/JP faces. Dual-layer verified.
- All 8 cards viewed full-size; clean (see proofread-round1.md).

## Deliverables SHA-256

- `2027-w01-zh-cn-ko.text.md` 54,067 B
  `a7d341665d28f496cf73e2c2c8eda892ee6d244ad8e272de26bcbb0dfdaff621`
- `Lucerna-VOL11-zh-cn-ko.pdf` 946,197 B
  `2153716834de407ab029543c4327335a98b76c59384552f118a7b8cf918a37b0`
- `Lucerna-VOL11-zh-cn-ko-web.pdf` 783,859 B
  `dd3c80b3bb4dead55b15aa8fc1dcdff61f2ad158ae75c50100d61518efd7f0bd`
- `ABSTRACT.txt` 515 B (Korean single line, no ASCII double quotes)
  `d2e888a37f2d020cc0000b3f3472ad15ca497235da943cc837dcf40e07fc41e3`

## Proofread record

Builder self-proofread round 1 complete; see `proofread-round1.md`.
Not FINAL — independent proofread required (SOP §8), and the 7
TO-FILL bridges must be filled after their events with a full
re-proofread before publication. No insert, commit, push, or
index.json change by this builder.
