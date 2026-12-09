# Web PDF slim — 2026-w51-pt-zh-cn

Date: 2026-12-09 (UTC). Tool: `tools/flate_to_jpeg.py --quality 80`
(same method as the ko-es slim-fix). Only the web PDF was touched;
print PDF, text.md and everything else unchanged. No commit/push/lint
run by this agent.

## File

- Web PDF: `Lucerna-VOL8.web.pdf`
- Old SHA256: `bf8113f36c4878539aa9c2ba8b0811a17fe0f39c4d3972f1a32141b892605309`
- Old size: 1,318,884 B
- New SHA256: `74dedeee667cc43cd64c76be375c56518a459b990d1b6151c3fc17ab4ceaacce`
- New size: 739,957 B (56.1% of original; saved 578,927 B)

## What changed

All 5 image XObjects re-encoded Flate raw pixels → JPEG q80 at the
exact same pixel dimensions (no rescale):

- p1 626x505 gray: 316,130 B → 68,869 B
- p3 186x140 RGB: 78,120 B → 10,955 B
- p5 303x202 RGB: 183,618 B → 20,170 B
- p7 186x257 RGB: 143,406 B → 18,815 B
- p8 303x224 RGB: 203,616 B → 19,895 B

`pdfimages -list` after: all 5 images `enc=jpeg`, 0 Flate remain.

## Verification (all on the slimmed copy, before replacement)

(a) `pdftotext` slimmed vs original: plain byte-identical AND `-layout`
    byte-identical (48,556 bytes each).
(b) Render diff (pdftoppm -r 100, mean abs diff per page, ko-es method):
    p-1 0.000252, p-2 0.000000, p-3 0.000287, p-4 0.000000,
    p-5 0.000163, p-6 0.000000, p-7 0.000128, p-8 0.000067.
    WORST=0.000287, gate 0.0005 → PASS.
(c) `tools/p8.py compare --core-dir .../core-pt --edition-dir ...`
    `--target pt --total 150`: `status: CLEAN missing=[] extra_count=0
    uncertain=[] keydiff=[98]` — keydiff [98] is the edition's own
    deliberate keydiff recorded in FIX2-LOG.md. P8 page text extracted
    from the slimmed PDF is byte-identical to the original's (150
    numbered items present).

Scratch (copies, logs, renders):
`hidden_files/w51/scratch-slim-pt-zh-cn-dec09/`
