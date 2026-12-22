# WEEKLY-KIT — 2026-w53-zh-tw-ko (VOL.10)

Target Traditional Chinese, reader native Korean. 8 pages,
2026-12-28–2027-01-03. Fan-out from core-zh-tw (independent round 4
FINAL; core four SHA in SYNC-LOG.md). Headline 「一個午夜，兩座城市，三天連假」.
150 exercises (A2 44 / B1 74 / B2 32; pages 10/18/18/18/18/18/12/38;
MCQ key balance A 27 / B 29 / C 23; P8 writing model 136 chars).
Contents, images/licences, charts: as core KIT, unchanged.

Insert seed (sibling 2026-w53-zh-tw-de frontmatter): exercises=150;
excerpt 「12月31日星期四午夜，台北101放360秒煙火，香港維港放15分鐘。一個午夜，兩座城市用兩種煙火迎接2027年；倒數結束，台灣和香港一起放三天連假。」

TO-FILL: 24 markers exactly as core (P1×2 P2×2 P3×1 P4×13 P5×6;
[TO-FILL 2027-01-01] / [TO-FILL 2027-01-03] / [TO-FILL 2026-12-27]),
none pre-filled. Verified in SVG, .text.md and both PDFs (24 each).

## Build

- Explanation layer natively Korean (해요체), applied by count-verified
  literal map (scratch `hidden_files/w53/scratch-zh-tw-ko/map.json`,
  315 rules) via exec Python only; build sources never hand-edited
  with write/edit tools.
- Dual CJK layering: core TC face (TTC index 3), reader KR face
  (TTC index 1), Method C markers; svglib.py verbatim from W52
  zh-tw-ko, bslib4.py mark_reader/seg_title ported. Badge visible P1
  subline and every footer: 繁體中文正文　한국어 해설.
- Reproduce: `run.py` → `checks.py` → freeze/p8/occlusion/boxtitle/
  spill → `export_zhtw_textmd.py` → render under atomic
  `tools/render.lock.d` (owner.txt, own lock only, memory ≥500 MB;
  claimed 2026-12-22T06:42Z, avail 1,719 MB) `render.py` +
  `tools/webpdf.py` → `flate_to_jpeg.py --quality 80` +
  `font_dedup.py` for print and web.

## Gates (all re-run after final fix round)

- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE. checks.py CHECKS PASS (8 golden quotes ×2,
  SIMP_ONLY_HITS [], P4 dots / P6 bars exact).
- Freeze: baseline core integrity OK (8 SVGs re-hashed unchanged);
  diff added CJK 3,839 = Hangul explanation layer (Hangul total
  3,839, core 0); Noto Serif CJK TC nodes identical to core page by
  page (1,336 nodes, 0 added/removed) — core Traditional Chinese
  frozen verbatim. TC sans removals are English-era furniture only
  (英文講解 badge, gloss-bar ｜, word-box Chinese, footer 第/版/共）.
  Only Han on KR face: quoted 「倒數」 word box; no Hangul on TC.
- P8 compare: CLEAN, 150 noted both, missing=[] extra=0 keydiff=[].
  Answer min 13.0 px = 9.75 pt; last baseline y=2542.16, footer band
  2580, margin 37.84 px. P8 note crop viewed: notes 1–150 printed.
- Occlusion audit 0 flags (positive control fired). Boxtitle 79
  titles 0 DEFECT/OBSERVE/marginal. Spill 0 SPILL (236 OBSERVE).
  Style check badge mismatches none. PDF edge scan 8 pages 0 TOUCH /
  0 NEAR.
- Seam bidirectional scan 1,873 junctions, no advance overlap < −1
  unit; narrow Korean spaces adjudicated as W52 precedent (see
  proofread-round1.md).
- .text.md internal-semantics grep: 0 hits all classes (serif/sans,
  colour codes, font names, SOP/proofread/lint/scratch/freeze/
  registry/occlusion/cover/excerpt/abstract/insert/commit/push).
- PDFs 8 pages, 1462.5×2025 pt. pdffonts: CJK faces TC + KR only,
  no SC/JP, every font emb/sub/uni yes. pdftotext -layout print =
  web byte-identical; raw = final at each slimming stage.
  Render diff raw vs final max 0.000384 ≤ 0.0005 (8 pages, 36 dpi).
- Visual QA: all 8 cards viewed page by page; band/P1-head Chinese
  halves and P7 widow fixed and re-rendered.
- ABSTRACT.txt Korean, single line, no ASCII double quotes.

## Deliverables (SHA-256)

- `2026-w53-zh-tw-ko.text.md` c2da4cfcc1a54275010dac9ff9407c254d06669e780a673b5174634671987d9d, 54,635 B
- `Lucerna-VOL10-zh-tw-ko.pdf` e70d41ac9aa11067046cdfacc667ed8042e9b47b6d36c66b1445add8f3514633, 1,204,523 B
- `Lucerna-VOL10-zh-tw-ko-web.pdf` f6c9946d6e2590439f1f1ad0fb04161c5aea86c2c005c435fba53ee27221a81f, 968,784 B
- `ABSTRACT.txt` 89c65b545ca5a2021a4b80ff7e90bcee3fb32cb15a16162b8dae0fd13321110a, 577 B

Self-proofread: proofread-round1.md (not FINAL). Independent
proofreading still required. Not inserted, not committed, not
pushed; index.json untouched.
