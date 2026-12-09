# SLIM-LOG — 2026-w51-ko-en web PDF slim (2026-12-09)

Method: `tools/flate_to_jpeg.py` q80, same pixel dimensions, no rescale
(same as the ko-es / ko-it slim pattern). Print PDF, text.md and all other
files untouched. No commit, no push, no lint run by this agent.

## Finding: already slim — NO replacement made

The web PDF was already slim at build 4 (run-log 2026-12-08 21:49 UTC:
"ko-en build 4 完成（自校 CLEAN，PDF 已压）"). `pdfimages -list` on the
original shows all 6 images already DCTDecode JPEG (`enc jpeg`), with the
exact same dimensions and byte sizes as ko-it's slimmed output
(626x470 71.7K, 303x260 16.2K, 303x170 13.2K, 303x221 20.0K, 950x521 80.0K,
303x94 6169B). There were no Flate raw images to re-encode.

## Before (original `Lucerna-VOL8-web.pdf`, still in place in this dir)

- SHA256: `686d5e190b0032c58ca4cf9c759a0c1722d67bde86b465e1c38122e97e1f7837`
- Size: 1,328,401 bytes
- `pdfimages -list`: 6 images, all DCTDecode JPEG (`enc jpeg`)

## Slimming attempt

- `flate_to_jpeg.py orig.web.pdf slim.web.pdf --quality 80`
- Swapped: 0, already JPEG: 6, skipped: 0
- Output: 1,328,401 bytes (100.0% of input) — zero bytes saved.
  The tool output SHA is `899ce8b8e7fd9abf7e570ae2a59dfd94ac58ec27fb5c2715cf02050224a789e1`
  (pikepdf re-serialization only; pixel content identical, see verification).
- Deliberately NOT copied over the production file: replacing would churn
  the round-3 FINAL-verified SHA (`686d5e19…7837`, verified in run-log
  2026-12-08 22:31 UTC) for zero size benefit. The publish agent should
  use the ORIGINAL SHA below.

## After (unchanged — `Lucerna-VOL8-web.pdf` in this dir)

- SHA256: `686d5e190b0032c58ca4cf9c759a0c1722d67bde86b465e1c38122e97e1f7837`
- Size: 1,328,401 bytes (unchanged)

## Verification (all three PASS, run on the tool output vs the original)

(a) pdftotext byte-identical, plain AND -layout:
    `cmp orig-plain.txt slim-plain.txt` -> identical (52,901 B each);
    `cmp orig-layout.txt slim-layout.txt` -> identical (108,263 B each).
(b) Render diff (pdftoppm -r 100, mean abs diff per page, gate 0.0005):
    p-1..p-8 all 0.000000; WORST=0.000000 PASS.
    The 0.000000 was distrusted and checked, not taken on faith:
    re-ran renderdiff.py (same result); all 8 old/new PNG pairs are
    byte-identical (md5); control cross-page diff (old p-1 vs new p-2)
    = 0.139582, proving the comparison pipeline detects real differences.
    Genuine zero: no image bytes changed, so renders are pixel-identical.
(c) p8 compare (`tools/p8.py compare --core-p8 core-ko/svg/p8-siheom.svg
    --edition-p8 2026-w51-ko-en/svg/p8-siheom.svg --total 150`): CLEAN,
    150 noted = 150 noted, missing=[], extra_count=0,
    keydiff=[137, 138, 139] (same informational translation re-aim as
    ko-it / ko-es, not a defect).

## Publish SHA (unchanged)

`686d5e190b0032c58ca4cf9c759a0c1722d67bde86b465e1c38122e97e1f7837`
(1,328,401 B) — the round-3 FINAL-verified web PDF.

Scratch (copies, logs, renders):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-slim-ko-en-dec09/`
