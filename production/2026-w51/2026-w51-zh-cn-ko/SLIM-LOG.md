# SLIM-LOG — 2026-w51-zh-cn-ko · web PDF Flate → JPEG (q80)

- Date: 2026-12-09 (UTC 10:53 slim run; file replaced same session)
- Edition: `2026-w51-zh-cn-ko` (ZH-CN text · KO explanations), VOL.8
- Basis: R5 FINAL, 2026-12-08 23:54 UTC, 0 issues (`proofread-round5.md` verdict
  "FINAL — 0 issues"); all 4 SHAs re-verified against production files before slimming.
- File: `Lucerna-VOL8-zh-cn-ko-web.pdf` (suffixed filename, unchanged)
- Tool: `tools/flate_to_jpeg.py --quality 80` (q80, same dimensions, no rescale),
  run with `tools/venv/bin/python`. Scratch:
  `hidden_files/w51/scratch-slim-zh-cn-ko-dec09/`

## Before → after

| | bytes | SHA-256 |
|---|---|---|
| Before (unslimmed) | 3,137,166 | `13ce6ac79194377d1fd771f881347be2cb8027e1ab4c21ee91d4a50ef3492cbc` |
| After (slimmed) | 1,822,649 | `fde0989a7f4f44f96286819bdbf786a8229d5d168ebf96611e90b2adb8ca39b8` |

- 7 images swapped, 0 already JPEG, 0 skipped (58.1% of input size):
  626x470 RGB, 303x227 RGB, 303x457 RGB, 303x227 RGB, 303x227 RGB,
  303x404 RGB, 303x202 RGB. All 7 now `DCTDecode`, same pixel dimensions.
- **New web PDF SHA for publish: `fde0989a7f4f44f96286819bdbf786a8229d5d168ebf96611e90b2adb8ca39b8`
  (1,822,649 B).** The old SHA `13ce6ac7…` is superseded — do not use it.

## Verification (all three PASS)

1. **Text layer byte-identical** — `pdftotext` plain and `-layout` output
   identical before/after (plain SHA `80be09bc44e506b616433099ce0009e1ae14552cb9f7f029ba58e144e67ce42f`,
   layout SHA `09acd56b6e3a7dc28e00051eba48a12e650fd5eac838b1a7e80c7cfdf5f7cde0`).
2. **Render diff worst 0.000297 ≤ 0.0005 gate — PASS** — 150 dpi `pdftoppm`
   renders, per-page mean abs diff: p1 0.000297, p2 0.000152, p3 0.000088,
   p4 0.000084, p5 0.000079, p6 0.000000, p7 0.000037, p8 0.000069.
   p6 reads 0.000000 legitimately: it carries no images (verified via pikepdf
   XObject scan — 0 images on p6 in both files; 1 image on each other page).
   Script: `renderdiff.py` in the scratch dir (ko-it pattern, scratch path fixed
   to this edition). `pdfimages -list` is broken in this VM (prints usage
   regardless), so image placement was checked with pikepdf instead.
3. **P8 compare CLEAN — PASS** — `tools/p8.py compare --total 150
   --core-p8 production/2026-w51/core-zh-cn/svg/p8-ceyan.svg
   --edition-p8 production/2026-w51/2026-w51-zh-cn-ko/svg/p8-ceyan.svg`:
   core 150 noted, edition 150 noted, `status: CLEAN missing=[] extra_count=0
   uncertain=[] keydiff=[]`, exit 0.

## Unchanged files (re-verified after replacement)

- `2026-w51-zh-cn-ko.text.md` — 50,661 B, `88686a6b…feb4a128` ✓
- `Lucerna-VOL8-zh-cn-ko.pdf` (print) — 26,436,519 B, `7ded0df3…bd42b98a` ✓
- `ABSTRACT.txt` — 328 B, `dfee8aee…9627cd` ✓

## Notes

- No commit, no push, no other edition touched. Publish agent: use the new
  web SHA above (`fde0989a…`, 1,822,649 B) in the edition md / index.
