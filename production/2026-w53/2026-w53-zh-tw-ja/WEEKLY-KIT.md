# WEEKLY-KIT — 2026-w53-zh-tw-ja

Target Traditional Chinese, reader native Japanese. VOL.10,
2026-12-28 to 2027-01-03. 8 pages, 150 exercises
(by page 10/18/18/18/18/18/12/38; A2 44/B1 74/B2 32;
單選67/完成句子54/配對16/完形單選12/寫作1; MCQ keys A27/B29/C23).
Headline: 一個午夜，兩座城市，三天連假.
Masthead badge: 繁體中文正文　日本語解説 (visible, P1 + every footer).
Status: independent round 2 NOT FINAL (6 findings); fix round applied
all 6 (FIX-LOG.md) + full re-render + builder self-check.
NOT FINAL, NOT published. Independent full re-proofread required.

## Deliverables (four SHA)
- 2026-w53-zh-tw-ja.text.md 53,894 B
  a6c55de26f2f569347bada0d7097dae244810de5cb9dd1593193e9396b87ca9a
- Lucerna-VOL10-zh-tw-ja.pdf 1,394,814 B
  6bf39f73494a00f6e7c7d38cb69c9c5c30edd8f19e060237ae2a7830dc38bfb8
- Lucerna-VOL10-zh-tw-ja-web.pdf 1,159,064 B
  49170d0f53c8828c8e3774101472e6cd701a98e3a440e705d7709e885701c2e1
- ABSTRACT.txt 558 B (Japanese, single line)
  c317683e487d64b6b18aefb8a3061d7e9adc75d003cd89c83bf3f56b6c219c75

Plus true sources (content12/34/56/7/8.py, bslib4.py, svglib.py, run.py,
render.py, checks.py, export_zhtw_textmd.py, dump_reg.py), assets/,
8 SVG, cards/ (8 PNG), SYNC-LOG.md, proofread-round1.md,
proofread-round2-independent.md, FIX-LOG.md.

## Core (read-only, FINAL independent round 4)
- 2026-w53-zh-tw-en.text.md 48,810 B c9fc505a4c7303d3599d828a5f2ef2307297a435b465e65ce39e65f1a599fea8
- Lucerna-VOL10.pdf 1,193,368 B ff50ce7906e163a23c01415dcf8ee6d4ae875179d2c8eba3bcc2e2ff564f680a
- Lucerna-VOL10-web.pdf 957,561 B 778530007bce05ddeaee061ce3b11fdbb491359927cae93bbc1d1a3304fcb43e
- ABSTRACT.txt 494 B c087605bec285e5a7542188d95471aba0b1f78a67ef43cc9d9c52422285f691b

Contents pointer: core WEEKLY-KIT (P1 Taipei 101 360s + Victoria Harbour
15min; P2 metro 42h/sunrise/Spring Festival tickets; P3 fireworks seconds,
WinterFest; P4 TPBL/P. LEAGUE+ + W52 follow-up; P5 Ultimate Song Chart
awards, Mayday film, GSAT; P6 minimum wage NT$29,500 to 30,900;
P7 word layers/error clinic/frame/readers' corner/golden quotes;
P8 test A-F, writing model 136 chars).

## Publisher seed
excerpt (zh-tw family, verbatim): 12月31日星期四午夜，台北101放360秒煙火，香港維港放15分鐘。一個午夜，兩座城市用兩種煙火迎接2027年；倒數結束，台灣和香港一起放三天連假。
exercises=150. Frontmatter copied verbatim from donor zh-tw-de/it/ru
at publish time (not builder step).

## TO-FILL (24, exactly as core, never pre-written)
P1x2, P2x2, P3x1 [TO-FILL 2027-01-01]; P4x13 [TO-FILL 2027-01-03]
weekend scores + [TO-FILL 2026-12-27] W52 follow-ups; P5x6
[TO-FILL 2027-01-01] awards + [TO-FILL 2027-01-03] film figures.
Six item groups as core KIT list 1-6.

## Build reproduction
Python: /home/hatch/workspace/weekly-git/tools/venv/bin/python
1. run.py (TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE)
2. checks.py; freeze.py baseline+diff --strict-cjk; p8.py compare;
   occlusion_audit.py svg; boxtitle_check.py .; spill_sweep.py .
3. Render under atomic render.lock.d (owner.txt verified own, released
   own; memory available >=500MB): render.py, then
   tools/webpdf.py svg <scratch>/web-raw.pdf
4. flate_to_jpeg.py --quality 80 + font_dedup.py on print AND web
5. export_zhtw_textmd.py svg 2026-w53-zh-tw-ja.text.md "Lucerna — 繁体字中国語週刊 VOL.10"

## Self-check gates (fix round re-measured 2026-12-21/22)
- run.py rc=0, TOTAL 150, zero warnings; MODEL chars 136.
- checks.py PASS: phrases 2x, SIMP_ONLY_HITS [] (TC-face nodes),
  P4 dots [582.5, 977.0, 1371.5], P6 bars [548.0, 634.6, 935.6, 980.0].
- freeze baseline 8/8 byte-identical, core integrity re-hashed.
  strict-CJK diff rc=1, added CJK 4,355 = Japanese explanation layer
  (adjudicated, same class as W52 zh-tw-ja 4,422). TC-face SVG node
  diff: removals = English badge/page line/gloss prefix + word-of-week
  paragraph (translated); additions = badge run splits + one ・ run
  split. Core Traditional Chinese text frozen.
- p8 compare CLEAN 150/150, keydiff=[] (writing key translated label).
- occlusion_audit 0 flags; boxtitle 48 titles 0 DEFECT (count differs
  from core 46 by JP/TC run splits); spill 0 SPILL.
- Seam scan character-level both directions: 2,900 junctions each
  direction, min gap -0.08px (rounding), 0 overlap flags (<-0.5px).
  Kinsoku 0 line-start violations.
- Dual CJK layering: SVG census Noto Serif/Sans CJK TC + JP only
  (JP sans 837 nodes, TC serif 1,337); pdffonts print/web TC+JP only,
  no SC/KR face, all embedded/subset/ToUnicode yes.
- pdfinfo 8 pages 1462.5x2025pt both PDFs. pdftotext -layout
  print = web = raw stages byte-identical (90,634 B), TO-FILL 24 each.
- Final vs raw render diff (72dpi grey mean abs, q80 JPEG + font_dedup):
  print max 0.000145, web max 0.000106, gate <=0.0005.
- .text.md internal-semantics grep 0 per class (serif/sans lines,
  colour codes, font names, SOP/proofread/lint/scratch/freeze/registry).
- P8 answer min 13.0px = 9.75pt, last baseline y=2542.16, footer
  band 2580, margin 37.84px. P8 notes full-coverage crop visually
  checked; all 8 cards viewed page by page.
- Weekdays verified date -d Asia/Taipei; arithmetic re-checked
  (999-360=639; 13:14=794s; 30,900-29,500=1,400; 1,400/29,500=4.745%).

## Exceptions / adjudications
- Freeze strict-CJK rc=1 adjudicated above (Japanese layer).
- PDF names use slug suffix (zh-tw-de/it convention).
- svglib _is_jp extended with Japanese punctuation codepoints so
  《》/―― render on JP face, not TC.
- Print PDF 1.39MB > 1MB due to dual CJK subsets (family-normal).

## Proofread record
proofread-round1.md = builder self-proofread, 4 findings fixed.
proofread-round2-independent.md = NOT FINAL, 6 findings; FIX-LOG.md
= fix round applying all 6 + re-render + self-check gates above.
Independent full re-proofread still required for FINAL.
