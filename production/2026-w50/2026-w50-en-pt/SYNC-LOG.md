# SYNC-LOG — en-pt · core-en fix6 (F1) · W50 VOL.7

- Date (UTC): 2026-12-05 01:49–01:53 (render + gates; lock waited 01:37–01:49
  under heavy contention, 1s tight poll).
- Sync: core-en fix6 (F1: P8 Q126 double-correct-answer). Source already synced
  2026-12-02 22:26 by the previous agent; this round verified + re-rendered.
- NOT a final proofread. Sync complete ≠ final. No re-proof assigned here.

## Source verification (before render)

- `content8.py:52` — new stem, key B, Portuguese gloss kept verbatim:
  `("B1", "B", "a conta sobe £443", "The energy bill rises by how much money... A. 26% · B. £443 · C. £100")`
- Old stem `The energy bill rises by...` absent from source.
- Q83 (`content56.py:126`, `The bill rises by... A. £100 · B. £443 · C. £274`) untouched.

## Render (serial, under render lock; TMPDIR under workspace scratch)

- `run.py` rc=0, TOTAL exercises: 150, HEAD/FLOW/BOXTITLE 0.
  (P8-keys flow ended y=2571 vs nominal bottom 2560 — 11px over the flow
  bottom, still above the footer line at y=2596; occlusion audit 0 flags.)
- `render.py` rc=0, 8 cards + print PDF.
- `webpdf.py` rc=0, 48,553 text bytes.
- `export_text_fanout.py` rc=0, 150 exercises; registry keydiff vs core: [150]
  (Q150 translated "open question" label — pre-existing fan-out state).

## Products (re-rendered 2026-12-05 01:51–01:52 UTC)

| file | bytes | SHA-256 (first 8) |
|---|---|---|
| `The-Lucerna-VOL7-en-pt.pdf` (print) | 16,982,278 | `3bb5df73` |
| `The-Lucerna-VOL7-en-pt.web.pdf` (web) | 1,751,356 | `e32749d6` |
| `2026-w50-en-pt.text.md` | 54,093 | `54e1afd2` |
| `svg/` 8 files, `cards/` 8 PNGs | — | re-rendered, see freeze repro 8/8 |

## Gates (all on the final artifacts)

- `gates_post.py`: ALL PASS — run_log_clean; p8_extract noted=75/150;
  p8_compare EXTRA_ONLY (baseline-expected; keydiff [150], translated Q150
  label); freeze_repro 8/8; print/web text posdiff=0 msdiff=0, 8/8 pages;
  pdftotext identical 48,553 B; P8 answer-zone min 11.25pt (≥9.75pt);
  p8_chips core=edition {A2: 6, B1: 12, B2: 4}; §1.1 SVG clean
  (off-palette {}, no gold, 0 stroked rects, VOL.7=11=core).
- `freeze.py diff` core-en → en-pt: rc=0. Diffs are Portuguese gloss strings
  only (added CJK chars are 9× U+3000 separators, 1 per page — fan-out baseline).
- `occlusion_audit.py`: 0 flags (selftest OK; NEW vs core: 0).
- `boxtitle_check.py`: 20 titles, 191 body lines, 0 DEFECT, 0 OBSERVE.
- `spill_sweep.py`: 1 SPILL, 151 OBSERVE — the 1 SPILL is the known
  core-inherited P1 +10.4px item (`Palace. (p. 5)`), recorded, not fixed.
- `verify_f1.py` (five layers): ALL PASS 17/17. New stem present / old stem
  absent in source, SVG, print P8, web P8, .text.md; key B; Q83 intact.
  P8 keys note `126. B (a conta sobe £443)`; .text.md
  `126. [B1] Escolha múltipla — B (a conta sobe £443)`.
  (Script's note126 expectation was fixed during the nl round: it had
  hardcoded the core-English note, which never appears in a fan-out edition.)
- QC cards: 8/8 visually checked (P1–P8) — no overflow, no overlap,
  no footer intrusion; P8 Q126 shows the new stem.

## Logs

- `hidden_files/w50/scratch-en-sync-B/`: `build-pt-rerun.log`,
  `render-pt.log`, `webpdf-pt.log`, `export-pt.log`, `gates-pt.log`,
  `freeze-diff-pt.log`, `occlusion-pt.log`, `boxtitle-pt.log`,
  `spill-pt.log`, `verify-f1-pt.log`, `qc-pt.log`, `lock-wait-pt.log`,
  `gates/gates-pt.json`, `gates/p8-extract-pt.json`,
  `gates/p8-compare-pt.json`, `gates/freeze-diff-pt.json`,
  `gates/occlusion-pt.json`.
- QC cards: `hidden_files/w50/scratch-en-fanout-B/gates/qc-pt/` (8 cards + 2 crops).
- Prior round (2026-12-02): `freeze-baseline-core.log` (core 8/8),
  `spill-core.log` (1 SPILL +10.4px) — both complete, not re-run.
