# FIX-LOG — 2026-w52-ko-en (round-2 finding F1)

Date: 2026-12-14. Fixer round for `proofread-round2-independent.md` F1
(NOT FINAL, 1 defect class, 2 locations). No insert/commit/push;
weekly-direct untouched; core-ko untouched (four SHA re-verified before
and after, unchanged).

## Change (English explanation layer only, 2 answer notes)

- Q74 (`content56.py:102`): `지수 — Jisoo hosts a year-end music show
  first.` → `지수 — Jisoo hosts a year-end music show for the first
  time.` (stem `연말 가요 축제 진행이 처음인 사람은 ___예요`; P5 prose
  `지수가 연말 가요 축제 진행을 맡는 것은 처음이에요` — first time, not
  sequence among the six hosts.)
- Q112 (`content7.py:54`): `A — Jisoo hosts a year-end show first.` →
  `A — Jisoo hosts a year-end show for the first time.` (stem
  `지수에게 처음인 일은 무엇이에요?`; P7 prose `지수가 연말 진행을 맡는
  것은 처음이에요`.)

Count-verified literal replacements (1 each, two-phase). Korean core
text, keys, numbering untouched; TO-FILL 7 lines byte-identical to core
before and after.

## Same-class sweep (whole English layer)

All `first` / 처음 / 첫 occurrences in content12/34/56/7/8 checked
against their Korean stems/prose, plus all 150 answer notes and the
English gloss/instruction strings for order/comparison/negation
mistranslations. No other defect found:

- Correct order sense kept: `The first Gayo Daejeon night is December
  24.` (첫날), P8 cloze `First night: December 24.`
- Correct first-time sense already present: `Two nights for the first
  time (this year).` ×2, matching entries `가요대전 = two nights for
  the first time` ×2, glossline `처음으로 for the first time`, P7 quote
  and Q139 key `The Gayo Daejeon runs for two days for the first time.`
- 첫 시즌/첫해 options: keys/notes correct (`Season 6 is the final
  season.`, `An Yu-jin hosts for the fifth year.`).
- 마지막 날 `last day of the break` ×2, 가장/최다 `most`, -이래
  `since`, 오래간만 `long time no see` all match their Korean.
- No other English note contradicts its Korean stem/prose or the
  round-2 corrections (P7 error clinic re-checked: unchanged, correct).

## Rebuild / re-render

- `run.py` rc 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE warnings;
  P8 keys flow ends col 3 y=2413 (bottom 2540), unchanged.
- `dump_reg.py` 150; `textmd.py` 558 items — text.md byte-identical to
  before (answer notes are not in text.md): 40,404 B
  `c93907dbe8cab98a316fa98f005cf173bc786be12026e102cb6e9a94d3406d58`.
- Render lock claimed after 2,237 one-second waits (high concurrency;
  no other lock touched), MemAvailable 2,010 MB at claim (≥500 MB gate);
  `render.py` rc 0 (8 cards, print raw 7,568,641 B), `webpdf.py` rc 0
  (web raw 2,018,481 B); own lock released.
- Slimmed as before: print flate_to_jpeg q80 + font_dedup; web
  flate_to_jpeg q80. No q85 needed.

## P8 column fit (notes lengthened)

Both notes stay on one line in their columns (PyMuPDF span bboxes,
SVG px): Q74 line x 588.7–920.6, next column starts 989.0 (68 px
clear); Q112 line x 989.0–1325.2, next column starts 1439.5 (114 px
clear). P8 card crop viewed: both lines clean, no overlap, no wrap,
`지수 — Jisoo` boundary spaced. Lowest answer-area text bottom
2533.9 SVG px vs footer rule 2580; P8 min font 9.98 pt (floor 9.75).

## Gates (re-run after fix)

- `p8.py compare`: CLEAN, missing=[], extra=0, keydiff=[137, 138, 139]
  (unchanged); noted set 150/150.
- `freeze.py diff`: added CJK 11 (P7 quoted Korean, as before), added
  Latin strings 495 — identical totals to pre-fix.
- `occlusion_audit.py`: 0 flags (selftest fired), NEW vs core 0.
- `boxtitle_check.py`: 102 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- `spill_sweep.py`: 52 boxes, 0 SPILL (374 OBSERVE).
- `check_core.py`: gloss fails 0, orphan 0; `check_gloss.py`: same 3
  hyphen-headword false positives (-부터/-까지/-이래) as core.
- PDFs: 8 pages each, 1462.5×2025 pt. pdftotext print = web
  byte-identical, 51,915 B; slimmed = raw text byte-identical both.
  Printed Q74/Q112 lines verified in extracted text.
- Raster mean-abs diff raw vs slimmed at 100 dpi: print max 0.000083,
  web max 0.000278 (both ≤0.0005).
- Fonts (pdffonts, print + web): Newsreader + Noto Serif/Sans CJK KR +
  UnifrakturMaguntia only; no SC face.
- D2 boundaries intact in text layer: `'Christmas Tree'는`,
  `'Christmas Recipe'와`, `(DDP)의`.
- ABSTRACT.txt untouched: 389 B, English single line, no ASCII double
  quotes, `2848959ad46f0ec538e58960217579f95d71b367c0c78e8b0cfacb3e4fd78aef`.

## New four SHA

- text.md: 40,404 B
  `c93907dbe8cab98a316fa98f005cf173bc786be12026e102cb6e9a94d3406d58`
  (unchanged)
- print PDF: 585,368 B
  `c18514d550b819ab30dcdf348638e85e01422656209d352c0c74138dd45966b2`
- web PDF: 1,175,204 B
  `b93e5781f0334f4233e41cfac163376cc766bb7aed757910b76af225383b396f`
- ABSTRACT.txt: 389 B
  `2848959ad46f0ec538e58960217579f95d71b367c0c78e8b0cfacb3e4fd78aef`
  (unchanged)

Core four SHA unchanged: text 39,888 B `cd5d8747…f1ef`; print
725,160 B `13fff154…958`; web 1,494,217 B `ac66fdc6…8e6`; ABSTRACT
320 B `491789d0…dd1`.

Scratch: `hidden_files/w52/scratch-fix-ko-en/` (build/render/gate logs,
raw renders, P8 crop). A fresh full independent proofreading round is
still required before FINAL.
