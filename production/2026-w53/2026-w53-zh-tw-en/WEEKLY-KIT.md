# WEEKLY-KIT — W53 zh-tw-en (VOL.10, 2026-12-28–2027-01-03)

## Spec

- Target: Traditional Chinese (`zh-tw`), reader language English (`en`).
  Fan-out of core-zh-tw; core layer frozen verbatim, explanation layer
  in English. No Simplified↔Traditional conversion; zh-cn not consulted.
- Headline: 「一個午夜，兩座城市，三天連假」 (as core).
- 8 pages: P1 front / P2 life / P3 culture / P4 sport / P5 youth /
  P6 deep read + chart / P7 language focus / P8 assessment + keys.
- 150 exercises, continuous 1–150, keys from registry. By page:
  10/18/18/18/18/18/12/38. By level: A2 44 / B1 74 / B2 32. By type:
  單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1. MCQ key
  balance A 27 / B 29 / C 23. P8 writing model 136 chars (120–180).
- Furniture (W52 zh-tw-en precedent; zh-tw family as shipped zh-tw-it):
  P1 badge 繁體中文正文　英文講解 — Traditional Chinese text, English
  notes; footer Lucerna　繁體中文週報 VOL.10　繁體中文正文　英文講解;
  page line 第 N 版／共 8 版； gloss prefix `Notes |`; P8 separators
  `— Page N —`; instruction labels Fill in / Match / Writing.
- CJK font layering: Noto Serif/Sans CJK TC faces for the core layer,
  Newsreader for the English layer; pdffonts verified
  (NotoSerifCJKtc / NotoSansCJKtc in print, LucernaNoto*TC subsets in
  web; no SC/JP face; all embedded/subset/unicode). D2 trailing-space
  fix inherited in svglib.py unchanged.
- zh-tw excerpt seed (family-fixed, publisher use, exercises=150,
  copied verbatim from donor zh-tw-de frontmatter):
  「12月31日星期四午夜，台北101放360秒煙火，香港維港放15分鐘。一個午夜，兩座城市用兩種煙火迎接2027年；倒數結束，台灣和香港一起放三天連假。」

## Fan-out method

- Core `/home/hatch/workspace/weekly-git/production/2026-w53/core-zh-tw/`
  is FINAL (independent proofread round 4, verdict FINAL, 0 findings).
- The core is already in zh-tw-en form (Traditional Chinese body,
  English explanation layer, badge/footer pairing already labelled
  zh-tw × en), so this edition is an independent rebuild in its own
  directory with **zero text changes** to the issue: sources, assets
  copied from the core; SVG, cards, print PDF, web PDF and text.md
  regenerated here. No translation map was needed.
- Sole deviation from core files: ABSTRACT.txt ending rephrased to the
  framework wording "150 exercises built from this week's topics"
  (core: "150 exercises"); English, single line, no ASCII double quote.
- Result: all 8 edition SVGs byte-identical to the core SVGs;
  `2026-w53-zh-tw-en.text.md` byte-identical to the core text.md.
  Print/web PDF bytes differ from the core only by rebuild metadata
  (same byte counts).

## Core four SHA (recomputed at start and end, match core KIT)

- `2026-w53-zh-tw-en.text.md` c9fc505a4c7303d3599d828a5f2ef2307297a435b465e65ce39e65f1a599fea8, 48,810 B
- `Lucerna-VOL10.pdf` ff50ce7906e163a23c01415dcf8ee6d4ae875179d2c8eba3bcc2e2ff564f680a, 1,193,368 B
- `Lucerna-VOL10-web.pdf` 778530007bce05ddeaee061ce3b11fdbb491359927cae93bbc1d1a3304fcb43e, 957,561 B
- `ABSTRACT.txt` c087605bec285e5a7542188d95471aba0b1f78a67ef43cc9d9c52422285f691b, 494 B

## Contents

Identical to core-zh-tw (see its KIT for the full contents, trend and
fact sources, image licences and promise fulfilment). Explanation
layer (glosses, furniture, captions, answer notes) in English;
conventions in SYNC-LOG.md.

## TO-FILL (literal `[TO-FILL YYYY-MM-DD]` markers; never invented)

24 markers in print, exactly as core (text.md count 24 = core 24):
P1×2, P2×2, P3×1 (`[TO-FILL 2027-01-01]`); P4×13
(`[TO-FILL 2027-01-03]` weekend scores, `[TO-FILL 2026-12-27]` W52
follow-ups); P5×6 (`[TO-FILL 2027-01-01]` awards winners,
`[TO-FILL 2027-01-03]` film figures). Items as core KIT list 1–6,
same order, none pre-filled.

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Render under render lock + memory gate (available ≥500 MB) only;
scratch = `hidden_files/w53/scratch-fanout-zh-tw-en/` (gate logs, qc/).

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-tw-en
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
SCR=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-zh-tw-en
$PY run.py                 # content*.py -> svg/, TOTAL 150, zero warnings
$PY checks.py              # quotes 2x, simplified scan, chart geometry
$PY dump_reg.py            # registry (extract JSON from $SCR log stream)
$PY /home/hatch/workspace/weekly-git/tools/freeze.py baseline --build . --core-svg svg --out $SCR/freeze-baseline
$PY /home/hatch/workspace/weekly-git/tools/freeze.py diff --core-svg ../core-zh-tw/svg --edition-svg svg --strict-cjk
$PY /home/hatch/workspace/weekly-git/tools/p8.py compare --core-p8 ../core-zh-tw/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
$PY /home/hatch/workspace/weekly-git/tools/occlusion_audit.py svg
$PY /home/hatch/workspace/weekly-git/tools/boxtitle_check.py .
$PY /home/hatch/workspace/weekly-git/tools/spill_sweep.py .
$PY /home/hatch/workspace/weekly-git/tools/style_check.py Lucerna-VOL10.pdf svg
$PY /home/hatch/workspace/weekly-git/tools/pdf_edge_scan.py .
# claim render lock (atomic mkdir + owner.txt, memory gate), then:
$PY render.py              # cards/*.png + Lucerna-VOL10.pdf (raw print)
cp Lucerna-VOL10.pdf $SCR/print-raw.pdf
$PY /home/hatch/workspace/weekly-git/tools/webpdf.py svg $SCR/web-raw.pdf
# release own lock, then JPEG passthrough + font dedup (print AND web):
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 $SCR/print-raw.pdf $SCR/print-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py $SCR/print-jpeg.pdf Lucerna-VOL10.pdf
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 $SCR/web-raw.pdf $SCR/web-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py $SCR/web-jpeg.pdf Lucerna-VOL10-web.pdf
$PY export_zhtw_textmd.py svg 2026-w53-zh-tw-en.text.md "Lucerna — Traditional Chinese Weekly, VOL.10"
```

## Measurements

- Gates: run.py TOTAL 150 zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE; checks.py PASS (8 golden quotes exactly 2×,
  SIMP_ONLY_HITS [], P4 dots [582.5, 977.0, 1371.5], P6 bars
  [548.0, 634.6, 935.6, 980.0]); freeze baseline 8/8 byte-identical,
  diff --strict-cjk +0/−0 strings every page, added CJK 0, added
  Latin 0; p8 compare CLEAN 150/150 missing=[] extra=0 keydiff=[],
  p8 extract noted set 150/150; occlusion 0 flags (positive control
  fired); boxtitle 46 titles 0 DEFECT / 0 OBSERVE / 0 marginal;
  spill 0 SPILL (140 OBSERVE); style_check rc=0, badges 138 no
  mismatch (palette extras are chart/moth colours, same set as core);
  pdf_edge_scan 8 pages 0 TOUCH / 0 NEAR.
- text.md internal-semantics grep (standalone serif/sans, hex colours,
  font names, build-log fragments saved,/exercises so far/TOTAL
  exercises/MODEL words): 0 hits. Exercise stems, golden-quote source
  page refs (p. 1–6) and page footers complete; matching/cloze stems
  Traditional Chinese, frozen; source-qualifier half-sentences
  retained (e.g. 資料來源 lines, 資料照片非實景 captions).
- Render lock claimed 2026-12-22T13:30:03Z (available 873 MB),
  owner.txt self-verified, released after render+webpdf; only own
  lock touched.
- PDFs: 8 pages, 1462.5×2025 pts. pdftotext -layout print = web =
  raw/JPEG stages byte-identical, 104,576 B each. Slimming: print
  raw 7,051,729 B → JPEG q80 4,667,587 B → final below; web raw
  2,159,239 B → JPEG q80 1,635,825 B → final below. Render diff vs
  raw (72 dpi grey mean abs): print mean 0.000051 max 0.000145;
  web mean 0.000057 max 0.000106 (gate ≤0.0005).
- Font minima per page (PyMuPDF, both PDFs):
  [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt.
  P8 answer minimum 13.0 px = 9.75 pt; last answer baseline
  y=2542.16 (footer band 2580, margin 37.84 px, SVG text nodes).
- Dates/weekdays verified `date -d` Asia/Taipei (Dec 25 Fri,
  Dec 28 Mon, Dec 30 Wed, Dec 31 Thu, Jan 1 Fri, Jan 2 Sat,
  Jan 3 Sun, Jan 4 Mon, Jan 5 Tue, Jan 22 Fri, Jan 24 Sun,
  Feb 25 Thu); arithmetic re-checked (999−360=639, 13:14=794 s,
  30,900−29,500=1,400, 30,900−20,008=10,892, 360 s=6 min,
  106 min=1 h 46, Dec 28→Jan 22=25 days).
- 8 cards viewed page by page; no overflow/overlap/footer
  intrusion; captions match images (sunrise file photo not Taiwan,
  c.1920 harbour archive, horse basketball, notes, old books);
  badge and footer pairing label visible on P1 and every footer.
- SHA-256 / bytes:
  - `2026-w53-zh-tw-en.text.md` c9fc505a4c7303d3599d828a5f2ef2307297a435b465e65ce39e65f1a599fea8, 48,810 B
  - `Lucerna-VOL10.pdf` a7409c02248220552078b01b7e0f16ff086d54de26a3698f52cfada8a6f4e377, 1,193,368 B
  - `Lucerna-VOL10-web.pdf` adfad304d8a0f0291a16bef3ca95afcef0f8a9ec167f513e588a59f5b0806ab2, 957,561 B
  - `ABSTRACT.txt` 2a0c12e02cda0cf02e85888384f0931f3edc421b65365254e7871364d6648c17, 524 B

## Proofread record

Builder self-proofread round 1 complete (full English layer + all
150 keys/notes + dates/arithmetic + 8 cards), 0 findings in this
rebuild; see `proofread-round1.md`. Not self-certified FINAL; a
fresh full independent round is required before FINAL (SOP §8),
after the TO-FILL fill. No insert/commit/push performed;
`index.json` untouched.
