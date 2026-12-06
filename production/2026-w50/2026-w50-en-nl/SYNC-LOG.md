# SYNC-LOG — en-nl · core-en fix6 (F1) · W50 VOL.7

- Date (UTC): 2026-12-05 01:05–01:09 (render + gates); F1 re-verify 01:10 after script fix.
- Sync: core-en fix6 (F1: P8 Q126 double-correct-answer). Source already synced
  2026-12-02 22:26 by the previous agent; this round verified + re-rendered.
- NOT a final proofread. Sync complete ≠ final. No re-proof assigned here.

## Source verification (before render)

- `content8.py:52` — new stem, key B, Dutch gloss kept verbatim:
  `("B1", "B", "rekening: +£443", "The energy bill rises by how much money... A. 26% · B. £443 · C. £100")`
- Old stem `The energy bill rises by...` absent from source.
- Q83 (`content56.py:126`, `The bill rises by... A. £100 · B. £443 · C. £274`) untouched.

## Render (serial, under render lock; TMPDIR under workspace scratch)

- `run.py` rc=0, TOTAL exercises: 150, HEAD/FLOW/BOXTITLE 0.
- `render.py` rc=0, 8 cards + print PDF.
- `webpdf.py` rc=0, 48,369 text bytes.
- `export_text_fanout.py` rc=0, 150 exercises; registry keydiff vs core: [150]
  (Q150 translated "open question" label — pre-existing fan-out state).

## Products (re-rendered 2026-12-05 01:05–01:07 UTC)

| file | bytes | SHA-256 (first 8) |
|---|---|---|
| `The-Lucerna-VOL7-en-nl.pdf` (print) | 16,975,528 | `d5ffb81e` |
| `The-Lucerna-VOL7-en-nl.web.pdf` (web) | 1,744,618 | `6e69e0b0` |
| `2026-w50-en-nl.text.md` | 53,287 | `c20e51a4` |
| `svg/` 8 files, `cards/` 8 PNGs | — | re-rendered, see freeze repro 8/8 |

## Gates (all on the final artifacts)

- `gates_post.py`: ALL PASS — run_log_clean; p8_extract noted=74/150;
  p8_compare CLEAN (keydiff [150], translated Q150 label);
  freeze_repro 8/8; print/web text posdiff=0 msdiff=0, 8/8 pages;
  pdftotext identical 48,369 B; P8 answer-zone min 11.25pt (≥9.75pt);
  p8_chips core=edition {A2: 6, B1: 12, B2: 4}; §1.1 SVG clean
  (off-palette {}, no gold, 0 stroked rects, VOL.7=11=core).
- `freeze.py diff` core-en → en-nl: rc=0. Diffs are Dutch gloss strings only
  (added CJK chars are 9× U+3000 separators, 1 per page — fan-out baseline).
- `occlusion_audit.py`: 0 flags (selftest OK; NEW vs core: 0).
- `boxtitle_check.py`: 20 titles, 193 body lines, 0 DEFECT, 0 OBSERVE.
- `spill_sweep.py`: 1 SPILL, 154 OBSERVE — the 1 SPILL is the known
  core-inherited P1 +10.4px item (`Palace. (p. 5)`), recorded, not fixed.
- `verify_f1.py` (five layers): ALL PASS 17/17 after fixing the script's
  note126 expectation — it had hardcoded the core-English note
  `126. B (the bill rises by £443)`, which never appears in a fan-out
  edition; the correct per-edition note is `126. B (rekening: +£443)`
  (P8 keys in print/web PDF, SVG) and
  `126. [B1] Meerkeuze — B (rekening: +£443)` (.text.md).
  New stem present / old stem absent in source, SVG, print P8, web P8,
  .text.md; key B; Q83 intact everywhere.
- QC cards: 8/8 visually checked (P1–P8 + crops) — no overflow, no overlap,
  no footer intrusion; P8 Q126 shows the new stem.

## Logs

- `hidden_files/w50/scratch-en-sync-B/`: `build-nl-rerun.log`,
  `render-nl.log`, `webpdf-nl.log`, `export-nl.log`, `gates-nl.log`,
  `freeze-diff-nl.log`, `occlusion-nl.log`, `boxtitle-nl.log`,
  `spill-nl.log`, `verify-f1-nl.log`, `qc-nl.log`, `lock-wait-nl.log`,
  `gates/gates-nl.json`, `gates/p8-extract-nl.json`,
  `gates/p8-compare-nl.json`, `gates/freeze-diff-nl.json`,
  `gates/occlusion-nl.json`.
- QC cards: `hidden_files/w50/scratch-en-fanout-B/gates/qc-nl/` (8 cards + 2 crops).
- Prior round (2026-12-02): `freeze-baseline-core.log` (core 8/8),
  `spill-core.log` (1 SPILL +10.4px) — both complete, not re-run.
