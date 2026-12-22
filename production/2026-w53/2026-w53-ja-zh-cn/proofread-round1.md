# Proofread round 1 (builder self) — 2026-w53-ja-zh-cn VOL.10

Not FINAL. Independent proofread still required (SOP §8), and
publication requires the post-event TO-FILL fill + full
re-proofread.

Scope: SOP + fan-out brief + core KIT (round-4 FINAL) + W52
ja-zh-cn furniture/ABSTRACT framework read; core four SHA
recomputed and matched KIT before/after; full visible text read
page by page (text.md 1,031 lines + 8 cards viewed full-size);
all gates re-run by builder (logs in scratch-fanout-ja-zh-cn).

Findings: zero new defects.

- Japanese core frozen: sources cmp-identical to core except
  render.py BASE/print name; 8 SVGs byte-identical; freeze diff
  --strict-cjk +0/−0, added CJK 0, added Latin 0.
- Explanation layer all Simplified Chinese, hedges retained
  (P1「来源与日期见各篇文章，非精确统计」in print; JTB 预测≠実績;
  約300万人と言われます; 見込み/ごろ/約). No Japanese
  explanation residue; no simplified/traditional mixing.
- Fonts dual-layer JP core + SC explanation; kana-in-SC 0,
  simplified-only-in-JP 0, TC/KR 0; pdffonts JP+SC both PDFs.
- Answers three-way 150/150: registry n=1..150 notes 150,
  P8 noted set 150/150, p8 compare vs core CLEAN keydiff [].
  Spot re-derivation: chart 88–93 (69.9/64.7/61.7/49.5/39.9/
  68.5), match P2 25–28 c/d/a/b, P3 43–46 c/d/a/b, P8 141–144
  d/c/a/b, weekday cloze 113–120, writing model 150 chars.
- Dates/weekdays `date -d` Asia/Tokyo all agree (Dec 28 Mon …
  Jan 3 Sun, Jan 4 Mon, Jan 10 Sun, Jan 11 Mon).
- text.md internal grep all zero classes; occlusion 0;
  boxtitle 0 DEFECT; spill 0 SPILL; P8 baseline 2514.92,
  min answer font 13.3 px; pdftotext print=web 49,608 B.
- Cards 8/8 clean: no overflow/overlap/footer intrusion;
  images match captions/credits.

Retained (by design, not defects):
- 6 TO-FILL bridges (P1×1, P3×2, P4×3), fill after events.
- text.md exporter drops P1 source-line hedge half-line
  「，非精确统计」(present in print SVG/PDF); identical in core
  and published ja-de donor, not hand-edited.
- Large white space in some columns (core template geometry).
