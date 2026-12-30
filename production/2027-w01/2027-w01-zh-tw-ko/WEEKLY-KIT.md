# WEEKLY-KIT — 2027-w01 Traditional Chinese (zh-tw) fan-out, Korean reader edition (zh-tw-ko), VOL.11

- Target Traditional Chinese (Taiwan usage), reader Korean. Week
  2027-01-04–01-10, VOL.11, 8 pages, A2–B2, 150 exercises
  (A2 44 / B1 74 / B2 32; per page 10/18/18/18/18/18/12/38; types
  單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1, model
  126 chars; MCQ keys A27 B29 C23). Chinese core frozen verbatim;
  explanation layer native Korean (해요체). Headline
  「午夜搶票，春節先到行事曆」. Word of week 搶票 (P1, Korean gloss).
- Core: `/home/hatch/workspace/weekly-git/production/2027-w01/core-zh-tw/`
  FINAL text SHA verified at start:
  `4da8b7f99be6fbef477c225143a6709c2e26cd73e7e6cef1d1b1f6ce043cbf9d`
  48,154 B (matches dispatch, incl. P6 sync sentence
  「比連假前多兩天、後多一天，共多三天」 verbatim in source).
  Core print `3f3566f669bd0fa11e2b82ee3cfed4ab4b8035d8f7993743dab97664c3ec2289`
  894,051 B; web `fc2d6ede4c4cdfc7e57650eb0ffcf540e641a2bfae700f7eda5baa14935b7d89`
  901,529 B; ABSTRACT
  `983efb6379021e4430135d89773cf8201be14d46a377577265232d68a763fec6` 471 B.
- Reference editions: W53 zh-tw-ko (Method C TC+KR layer, furniture),
  this week's zh-cn-ko (seam scan, D2d junction guard), zh-tw-de
  (family layout). Badge visible P1 subline and every footer:
  繁體中文正文　한국어 해설　번체 중국어 본문, 한국어 해설.
  Footer page line 제{n}면 / 총 8면, gloss prefix 해설｜,
  instr 빈칸 채우기 / 짝 맞추기, P8 separator — {n}면 —,
  PDFs `Lucerna-VOL11-zh-tw-ko.pdf` / `Lucerna-VOL11-zh-tw-ko-web.pdf`.
- Trend/fact sources: core KIT + `hidden_files/w01/trend-zh-tw.md`;
  no new facts in the Korean layer. Dates/weekdays re-verified
  `date -d` Asia/Taipei (Jan 4 Mon, Jan 5 Tue, Jan 9 Sat, Jan 10 Sun,
  Jan 17 Sun, Jan 20 Wed, Jan 21 Thu, Jan 22 Fri, Jan 23 Sat,
  Jan 24 Sun, Jan 31 Sun, Feb 4 Thu, Feb 5 Fri, Feb 6 Sat,
  Feb 10 Wed, Feb 11 Thu — all as printed).

## Contents (same as core)

P1 Spring Festival ticket lead + calendar + word 搶票 + quiz 1–10;
P2 ticket order/payment, 小寒， 尾牙， 年貨， 寒假； P3 WinterFest
final night, 刈包， Taipei/HK New Year shopping, 進補， 送神/清屯；
P4 Hong Kong Tennis Open, Taiwan pro basketball, marathon preview,
timeline Jan 4–10; P5 YOASOBI Taipei Dome, GSAT lookup Jan 5 vs
viewing Jan 21, countdown; P6 transport numbers, bars 7/10/11/21;
P7 A2 ticket words, B1 exam words, B2 Taiwan/HK contrast, error
clinic, 先……再…… frame, readers' corner disclosure, 8 golden
quotes, VOL.12 preview; P8 test + 150 answers with Korean notes.

## TO-FILL (31 markers, carried verbatim, no answer depends on them)

As core KIT inventory: [TO-FILL 2026-12-27] ×4, [TO-FILL 2027-01-01]
×6, [TO-FILL 2027-01-03] ×9, [TO-FILL 2027-01-05] ×2,
[TO-FILL 2027-01-10] ×10. Nothing pre-written. Grep: SVG 31,
text.md 31, pdftotext print 31, web 31.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-zh-tw-ko/`
(build_map.py, map.json 256 rules / 348 replacements, apply_map.py
two-phase count-verified, fix1–fix4.py, seam_scan.py,
render_pipeline.sh, gate logs, raw PDFs).
Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

1. Copy core sources/assets to edition dir; svglib.py/bslib4.py from
   W53 zh-tw-ko (Method C: core Han → TC face TTC 3, reader Korean →
   KR face TTC 1, layer markers; never single-face). apply_map
   replaces only the English explanation layer with Korean.
2. Fix rounds: (1) caption credits shortened to one line
   (Commons/Unsplash) after occlusion COVER on P2/P5; (2) D2
   boundary pad extended to Hangul syllables; (3) one P5 match note
   reworded; (4) D2d junction guard ported (ink gap ≥1.2 px at
   Hangul boundaries; core has no Hangul, geometry unchanged).
3. `run.py` → 8 SVG, TOTAL 150, zero FLOW/HEAD/BOX warnings.
   `checks.py` PASS (quotes 2× each, SIMP_ONLY_HITS [] on TC-face
   nodes, chart dots/bars exact).
4. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d` (mkdir,
   owner.txt, MemAvailable 591 MB at claim 2026-12-28T22:09:12Z;
   released own lock only): `render.py` → cards 1950×2700 + raw
   print PDF; `tools/webpdf.py svg <scratch>/web-raw.pdf`;
   `tools/flate_to_jpeg.py --quality 80` + `tools/font_dedup.py`
   for print and web.
5. Text: `export_zhtw_textmd.py svg 2027-w01-zh-tw-ko.text.md
   "Lucerna 번체 중국어 주간지 VOL.11 — 자정 표 구매, 춘절은 달력에 먼저"`.

## Measurements / gates

- freeze baseline (core): 8/8 SVG byte-identical, core unchanged.
- freeze diff vs core: added CJK 4,406 = Hangul explanation layer
  plus 51 Han glyphs quoted inside Korean glosses (e.g. 창표（搶票）,
  웨이아（尾牙）) and re-wrap fragments — adjudicated, no new
  Chinese core text. Noto Serif CJK TC nodes identical to core
  (1,404 nodes, 0 added/removed): core Traditional Chinese frozen
  verbatim. TC sans removals are English-era furniture only.
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff [].
  P8 answer minimum font 13.0 px = 9.75 pt; last answer baseline
  y=2542.16, footer 2624, margin 81.84 px.
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 0 DEFECT / 0 OBSERVE / 0 marginal (77 titles,
  1,333 body lines). spill_sweep: 0 SPILL (241 OBSERVE).
- Seam scan (bidirectional Hangul↔non-Hangul + Han↔Latin/digit,
  SVG run coordinates, true-ink bearings): 2,126 junctions,
  minimum ink gap 0.88 px = 0.66 pt, none below the 0.5 pt gate,
  none negative. (Before D2/D2d port: 4 negative — fixed.)
- pdftotext -layout print = web byte-identical, 96,507 B each (>0);
  raw vs final text identical for both chains. 8 pages both,
  1462.5×2025 pt. TO-FILL 31 each.
- flate_to_jpeg render diff (72 dpi mean abs, raw vs jpeg print):
  mean 0.000004, worst page 0.000024 ≤ 0.0005.
- pdffonts: print Noto Serif/Sans CJK TC + KR + Newsreader
  (+DejaVu bold, CairoFont); web Lucerna-prefixed TC + KR likewise.
  No SC/JP faces. Dual-layer verified, all emb/sub/uni yes.
- All 8 cards viewed full-size; clean (see proofread-round1.md).

## Deliverables SHA-256

- `2027-w01-zh-tw-ko.text.md` 56,443 B
  `842d058f76757e868630aee38c374c208e0e1517dac25ec51dc6fe68ca7a2554`
- `Lucerna-VOL11-zh-tw-ko.pdf` 1,129,424 B
  `2eac794732a424c5bddf96eb97a8117266d0733433cd272dc976db42c0425c6c`
- `Lucerna-VOL11-zh-tw-ko-web.pdf` 932,081 B
  `4bf164c1f29d89d78f12e72ea627aa6d0004d2b2548325485f8dd949aa7260c3`
- `ABSTRACT.txt` 522 B (Korean single line, no ASCII double quotes)
  `9189ad631fef6474024dbdb0359bb54d51c4a8b95ad17fc2d4e7af20c61a3c56`

## Proofread record

Builder self-proofread round 1 complete; see `proofread-round1.md`.
Not FINAL — independent proofread required (SOP §8), and the 31
TO-FILL markers must be filled after their events with a full
re-proofread before publication. No insert, commit, push, or
index.json change by this builder.
