# SYNC-LOG — en-zh-cn · core-en fix6 (F1) · W50 VOL.7

- Date (UTC): 2026-12-05 04:29–04:31 (render + gates).
- Sync: core-en fix6 (F1: P8 Q126 double-correct-answer). Source already synced
  before this round; this round verified + re-rendered.
- NOT a final proofread. Sync complete ≠ final. No re-proof assigned here.
- Lock: acquired 04:29:48 after ~16 min in a rotating queue (fr-sync-D →
  it-sync-A → it-sync-C-zh-tw → zh-cn-de-fix1b2 → it-zh-cn-fix1 →
  de-ko-fix3b → it-sync-A → zh-cn-de-fix1b2-gates → me); released 04:31:09
  after token check. No owner.txt touched.

## Source verification (before render)

- `content8.py:52` — new stem, key B, Simplified-Chinese gloss kept verbatim:
  `("B1", "B", "账单上涨443英镑", "The energy bill rises by how much money... A. 26% · B. £443 · C. £100")`
- Old stem `The energy bill rises by...` absent from source.
- Q83 (`content56.py:126`, `The bill rises by... A. £100 · B. £443 · C. £274`) untouched.
- Only `p8-test.svg` changed vs the pre-sync SVG hashes (P1–P7 byte-identical).

## Render (serial, under render lock; TMPDIR under workspace scratch)

- `run.py` rc=0, TOTAL exercises: 150, HEAD/FLOW/BOXTITLE 0.
- `render.py` rc=0, 8 cards + print PDF.
- `webpdf.py` rc=0, 48,195 text bytes.
- `export_text_fanout.py` rc=0, 150 exercises; registry keydiff vs core: [150]
  (Q150 translated "open question" label — pre-existing fan-out state).

## Products (re-rendered 2026-12-05 04:30–04:31 UTC)

| file | bytes | SHA-256 (first 8) |
|---|---|---|
| `The-Lucerna-VOL7-en-zh-cn.pdf` (print) | 17,850,945 | `362ce44b` |
| `The-Lucerna-VOL7-en-zh-cn.web.pdf` (web) | 1,975,701 | `54202f19` |
| `2026-w50-en-zh-cn.text.md` | 52,190 | `d20f3b52` |
| `svg/` 8 files, `cards/` 8 PNGs | — | re-rendered, see freeze repro 8/8 |

## Gates (all on the final artifacts)

- `gates_post.py`: ALL PASS — run_log_clean; p8_extract noted=101/150;
  p8_compare EXTRA_ONLY (keydiff [150], translated Q150 label);
  freeze_repro 8/8; print/web text posdiff=0 msdiff=0, 8/8 pages;
  pdftotext identical 48,195 B; P8 answer-zone min 11.25pt (≥9.75pt);
  p8_chips core=edition {A2: 6, B1: 12, B2: 4}; §1.1 SVG clean
  (off-palette {}, no gold, 0 stroked rects, VOL.7=11=core).
- `freeze.py diff` core-en → en-zh-cn: rc=0. Diffs are Simplified-Chinese
  gloss strings only (added CJK 1,738; the 182 added Latin strings are
  re-chunked P8 key fragments with glosses interleaved, no English content
  change).
- `occlusion_audit.py`: 0 flags (selftest OK; NEW vs core: 0).
- `boxtitle_check.py`: 20 titles, 234 body lines, 0 DEFECT, 0 OBSERVE.
- `spill_sweep.py`: 1 SPILL, 152 OBSERVE — the 1 SPILL is the known
  core-inherited P1 +10.4px item (`Palace. (p. 5)`), recorded, not fixed.
- `verify_f1.py` (five layers): ALL PASS 17/17 with the L3/L4 fix from the
  ko round (PDF extraction interleaves the reader-language options label
  and drops gloss spacing; stem checked in two parts, note whitespace-
  squashed). New stem present / old stem absent in source, SVG, print P8,
  web P8, .text.md; key B; Q83 intact everywhere.
- QC cards: 8/8 visually checked (P1–P8 + 2 crops) — no overflow, no overlap,
  no footer intrusion; P8 Q126 shows the new stem; keys end above footer
  (P8 keys flow ends y=2571, visual crop confirms clearance; occlusion 0).

## Logs

- `hidden_files/w50/scratch-en-sync-C/`: `build-zh-cn-rerun.log`,
  `render-zh-cn.log`, `webpdf-zh-cn.log`, `export-zh-cn.log`,
  `gates-zh-cn.log`, `freeze-diff-zh-cn.log`, `occlusion-zh-cn.log`,
  `boxtitle-zh-cn.log`, `spill-zh-cn.log`, `verify-f1-zh-cn.log`,
  `qc-zh-cn.log`, `lock-wait-zh-cn.log`, `sync-zh-cn-run.log`,
  `gates/gates-zh-cn.json`, `gates/p8-extract-zh-cn.json`,
  `gates/p8-compare-zh-cn.json`, `gates/freeze-diff-zh-cn.json`,
  `gates/occlusion-zh-cn.json`, `gates/spill/2026-w50-en-zh-cn.json`,
  `gates/qc-zh-cn/` (8 cards + 2 crops).
- Prior round (attempt 19, 2026-12-05 01:06–01:07): `svg-sha256.pre-zh-cn.txt`
  (pre-sync SVG hashes, used for the P8-only diff).
