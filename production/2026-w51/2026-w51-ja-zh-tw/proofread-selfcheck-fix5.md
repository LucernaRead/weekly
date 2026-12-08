# Builder self-check — Fix 5 (P1 caption + P3 watermark), 2026-12-08

**Status: BUILDER SELF-CHECK ONLY. This is NOT an independent proofread
round and does NOT make the edition FINAL. A fresh independent round-3
proofread is still to come (dispatched separately by the coordinator).**

Scope: full read of the rebuilt P1 + P3 cards (full-page + 2× crops),
gates, and SHA table. P2/P4–P8 were not re-read (their SVGs are
byte-unchanged; their cards are byte-identical to the pre-fix render).

## P1 (rebuilt) — read in full

- Masthead, lead 『VIVANT』, Geminids mini-feature, briefs, quiz 7–10,
  footer — all present, no overflow, no layout shift vs the pre-fix card.
- Facade photo (cinema-opera.jpg) with caption underneath, read at 2×:
  「映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）」,
  credit 「写真：Renhour48 — CC0（Wikimedia Commons）」.
- `外観` 1× / `客席` 0× in the p1 SVG, the `.text.md` (line 147), and
  both PDF text layers.

## P3 (rebuilt) — read in full

- Kanji of the Year + Kōhaku articles, calendar, あなた box, exercises
  29–46 — all present, no overflow, no layout shift.
- Kiyomizu photo (top right, x=1439.5 y=200 w=422.5 h=290, unchanged):
  read full-frame at 2× and the bottom strip at 2× — vermilion temple
  building, composition intact, **no watermark text anywhere**.
  Control: the pre-fix asset's bottom strip (kept in the fix scratch)
  shows "REDMI NOTE 13 PRO" + "2026.06.18 06:49" clearly legible.
- P3 text diff vs the old SVG (excl. data URIs): 0 lines. Embedded image
  bytes hash to `4c0b0ace…` (the core r6 cropped file, 960×668).

## Gates (re-run after the fix)

- `gates_fix_zh_tw.py`: **17/17 PASS** — run_log_clean, p8_extract
  150/150, p8_compare CLEAN keydiff=[137,138,139,140], p8_keydist 64
  (A24/B23/C17), freeze_repro 8/8, print_web_text posdiff=0 msdiff=0,
  pdftotext_identical 49,854 B, p8_fontsize min 9.98 pt, p8_chips = core,
  s11_svg, spill 0, occlusion 0 (0 new vs core), boxtitle 0 DEFECT,
  ja_core_checks rc=0, ja_core_bandscan rc=0.
- Freeze diff vs core: Latin added 0; added CJK is the Traditional
  explanation layer only; `客席` 0×.
- P8 true baseline (SVG `<text y>`, footer excluded): #150 y=2381.3,
  deepest y=2514.9 (keys 38, 115) — inside the 2560 guide.
- D2 (`d2_scan_all.py`): 2,012 junctions, swallowed spaces 0, log
  byte-identical to the builder's baseline.
- D3 (`junction_scan_fix.py`): 2,367 junctions; 804 AT-RISK + 42 TOUCHING
  raw model flags, 0 COLLAPSED-risk (same pessimistic family as ja-pt's
  613); only fix-related line is P1 y=2252, now `映画館の外観。『` →
  `VIVANT` (raqm 1.0 / mid 1.0).
- ABSTRACT.txt: Traditional Chinese, practice-framed, 299 B, SHA
  unchanged — no rewrite needed.

## SHA table (new builds)

- Print PDF `Lucerna-VOL8-ja-zh-tw.pdf`: 988,564 B,
  `b7cc5827748aa6992c1c590eec4f295fb6767e0fd936b3e9cbc805281d358118`
  (<1 MB).
- Web PDF `Lucerna-VOL8-ja-zh-tw.web.pdf`: 2,735,065 B,
  `22d240f56c34dc6284217fc23904651d341c0cc1910c672d5a75d61b1ec5512c`
  (real text layer; pdftotext identical to print, 49,854 B).
- `.text.md`: 52,063 B,
  `fe7251a6a6fded3d657e7145029aec5cbacefef81501ab9c3250ce7d89550922`
  (diff vs shipped file: exactly one line, the P1 caption).
- ABSTRACT.txt: 299 B,
  `2d0fe44233d1e66fa65c6afb5bf8ed8e20cba701611bd5de1884f984275c29dd`
  (unchanged).

## Verdict (builder)

Both round-2 defects are fixed and verified in the rendered output.
No other content changed (only p1/p3 SVGs + p1/p3 cards + the two PDFs
+ `.text.md` + KIT/FIX-LOG differ; p2/p4–p8 cards byte-identical).
**Ready for the fresh independent round-3 proofread.**
