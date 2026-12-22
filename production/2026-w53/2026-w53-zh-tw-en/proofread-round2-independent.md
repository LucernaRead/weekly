FINAL

# Proofread round 2 (independent) — W53 zh-tw-en VOL.10

Independent proofread on the rendered edition (8 cards viewed page by
page + SVG/text layer + both PDFs), suspicion-first, no files changed
except this report, nothing published. 0 findings. The 24 TO-FILL
markers are carried verbatim as dispatched and are not findings; the
post-fill text will need its own round per SOP §8.

## Frozen core / language layers

- 8/8 edition SVGs byte-identical to core-zh-tw SVGs;
  `freeze.py diff --strict-cjk` +0/−0 strings on every page, added
  CJK 0, added Latin 0. Traditional Chinese body frozen verbatim.
- Simplified-only scan: `checks.py` PASS, SIMP_ONLY_HITS []; no
  simplified residue seen on any card.
- pdffonts: print NotoSerifCJKtc / NotoSansCJKtc + Newsreader;
  web LucernaNotoSerifCJKTC / LucernaNotoSansCJKTC + LucernaNewsreader;
  no SC/JP face in either PDF; all embedded/subset/unicode.
- Explanation layer fully English (Notes blocks, furniture, captions'
  credit lines, P8 answer notes "Notes in English"); badge
  繁體中文正文　英文講解 / Traditional Chinese text, English notes on
  P1, footer pairing on all 8 pages. No other-language explanation
  residue.
- Matching stems (25–28, 43–46, 61–64, 79–82) and cloze/fill stems
  Traditional Chinese, frozen with the core.
- Source-qualifier half-sentences retained: 資料來源 lines (P1/P4/P6)
  and 資料照片（非…實拍） captions (P2 sunrise not Taiwan, P3 c.1920
  harbour not this year's fireworks, P4/P5/P7/P8 file photos), each
  with English photo credit (CC0 / Public domain).

## text.md / ABSTRACT

- Internal-semantics grep = 0 hits: standalone serif/sans, hex
  colours, font names (Noto/Newsreader/Unifraktur/DejaVu), build-log
  fragments (saved, / exercises so far / TOTAL exercises / MODEL),
  stream labels P*-col*, FLOW OVERFLOW / HEAD TOO WIDE, font-family.
  (Lowercase "writing model" / "model above" are the P8 writing-model
  label, not build log.)
- Exercise stems present in order; golden-quote source refs
  p. 1, p. 2 (×2), p. 3, p. 4, p. 5 (×2), p. 6 complete (8 quotes,
  each exactly 2× in SVG text per checks.py); page footers
  第N版／共8版 for N=1–8 all present; text.md byte-identical to core.
- ABSTRACT.txt: English, single line, no ASCII double quote, ends
  with the framework wording "150 exercises built from this week's
  topics".

## Answers / dates / arithmetic

- Registry total 150 (A2 44 / B1 74 / B2 32; by page
  10/18/18/18/18/18/12/38); P8 `p8.py compare` CLEAN, core 150 noted
  = edition 150 noted, missing=[] extra=0 keydiff=[] — note-set
  150/150. Keys spot-re-derived against stems/articles/chart on all
  8 cards (incl. Q15 Alishan 5:30, Q60/Q126 day intervals, Q84/Q85
  wage differences, Q120/Q143 sunrise times); no mismatch.
- Dates/weekdays re-verified `date -d` Asia/Taipei: Dec 25 Fri,
  Dec 28 Mon, Dec 30 Wed, Dec 31 Thu, Jan 1 Fri, Jan 2 Sat,
  Jan 3 Sun, Jan 4 Mon, Jan 5 Tue, Jan 22 Fri, Jan 24 Sun,
  Feb 25 Thu — all as printed (incl. every （週X）/星期X claim in
  the text layer).
- Arithmetic re-checked: 999−360=639; 13分14秒=794秒;
  30,900−29,500=1,400; 30,900−20,008=10,892; 360秒=6分鐘;
  106分=1小時46分; 10−3=7; Dec 28→Jan 22=25 days; Dec 30→Jan 3=4;
  Dec 31→Jan 3=3. Writing model 136 chars (120–180).

## Mechanical gates (re-run independently)

- occlusion_audit: 0 flags (positive control fired, all six classes).
- boxtitle_check: 46 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- checks.py PASS (8 golden quotes 2×, simplified scan clean, P4
  timeline dots and P6 bar widths exact).
- pdftotext -layout print = web byte-identical, 104,576 B each;
  both PDFs 8 pages, 1462.5×2025 pts.
- 8 cards viewed: no overflow, overlap, footer intrusion or
  CJK↔Latin eaten spaces; captions match images.

## TO-FILL

24 markers, exactly as core, none pre-filled: P1×2, P2×2, P3×1,
P4×13, P5×6 (SVG and text.md counts agree).

## Four SHA (recomputed, match KIT and dispatch)

- `2026-w53-zh-tw-en.text.md`
  c9fc505a4c7303d3599d828a5f2ef2307297a435b465e65ce39e65f1a599fea8,
  48,810 B
- `Lucerna-VOL10.pdf`
  a7409c02248220552078b01b7e0f16ff086d54de26a3698f52cfada8a6f4e377,
  1,193,368 B
- `Lucerna-VOL10-web.pdf`
  adfad304d8a0f0291a16bef3ca95afcef0f8a9ec167f513e588a59f5b0806ab2,
  957,561 B
- `ABSTRACT.txt`
  2a0c12e02cda0cf02e85888384f0931f3edc421b65365254e7871364d6648c17,
  524 B

## Findings

0. Verdict FINAL for this pre-fill state.
