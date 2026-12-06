# SYNC-LOG — en-ko · core-en fix6 (F1) · W50 VOL.7

- Date (UTC): 2026-12-05 04:08–04:12 (render + gates); F1 re-verify after script fix.
- Sync: core-en fix6 (F1: P8 Q126 double-correct-answer). Source already synced
  before this round; this round verified + re-rendered.
- NOT a final proofread. Sync complete ≠ final. No re-proof assigned here.
- Lock note: the brief's lock path `tools/render.lock.d` does not exist; the
  real shared lock is `hidden_files/w50/render.lock.d` (same as en-sync-B and
  the KIT reproduce block) and was used. On arrival the lock was held by a
  stale-looking `it-en-fix1-2026-12-05T01:59:14Z` (owner from 01:59 UTC, VM
  rebooted ~02:51, no holder process, no writes to its scratch since 01:59).
  It was NOT touched or removed; it freed by itself at 04:08:19, acquired
  via noclobber, released 04:10:31 after token check.

## Source verification (before render)

- `content8.py:52` — new stem, key B, Korean gloss kept verbatim:
  `("B1", "B", "요금이 443파운드 오릅니다", "The energy bill rises by how much money... A. 26% · B. £443 · C. £100")`
- Old stem `The energy bill rises by...` absent from source.
- Q83 (`content56.py:126`, `The bill rises by... A. £100 · B. £443 · C. £274`) untouched.
- Only `p8-test.svg` changed vs the pre-sync SVG hashes (P1–P7 byte-identical).

## Render (serial, under render lock; TMPDIR under workspace scratch)

- `run.py` rc=0, TOTAL exercises: 150, HEAD/FLOW/BOXTITLE 0.
- `render.py` rc=0, 8 cards + print PDF.
- `webpdf.py` rc=0, 49,485 text bytes.
- `export_text_fanout.py` rc=0, 150 exercises; registry keydiff vs core: [150]
  (Q150 translated "open question" label — pre-existing fan-out state).

## Products (re-rendered 2026-12-05 04:09–04:10 UTC)

| file | bytes | SHA-256 (first 8) |
|---|---|---|
| `The-Lucerna-VOL7-en-ko.pdf` (print) | 18,487,301 | `68fd072f` |
| `The-Lucerna-VOL7-en-ko.web.pdf` (web) | 1,922,473 | `829f90d9` |
| `2026-w50-en-ko.text.md` | 54,368 | `0d0674f0` |
| `svg/` 8 files, `cards/` 8 PNGs | — | re-rendered, see freeze repro 8/8 |

## Gates (all on the final artifacts)

- `gates_post.py`: ALL PASS — run_log_clean; p8_extract noted=85/150;
  p8_compare EXTRA_ONLY (keydiff [150], translated Q150 label);
  freeze_repro 8/8; print/web text posdiff=0 msdiff=0, 8/8 pages;
  pdftotext identical 49,485 B; P8 answer-zone min 11.25pt (≥9.75pt);
  p8_chips core=edition {A2: 6, B1: 12, B2: 4}; §1.1 SVG clean
  (off-palette {}, no gold, 0 stroked rects, VOL.7=11=core).
- `freeze.py diff` core-en → en-ko: rc=0. Diffs are Korean gloss strings only
  (added CJK 1,972; the 160 added Latin strings are re-chunked P8 key
  fragments with glosses interleaved, no English content change).
- `occlusion_audit.py`: 0 flags (selftest OK; NEW vs core: 0).
- `boxtitle_check.py`: 20 titles, 354 body lines, 0 DEFECT, 0 OBSERVE.
- `spill_sweep.py`: 1 SPILL, 172 OBSERVE — the 1 SPILL is the known
  core-inherited P1 +10.4px item (`Palace. (p. 5)`), recorded, not fixed.
- `verify_f1.py` (five layers): ALL PASS 17/17 after fixing the script's
  L3/L4 PDF checks — PyMuPDF's sorted extraction interleaves the
  reader-language options label between stem and options
  (`...money... / 선택지: / A. 26% ...`) and drops the spaces inside the
  Korean gloss (`요금이443파운드오릅니다`), so the exact strings never occur
  in extracted PDF text although the page renders them correctly (SVG L2 +
  visual P8 card confirm). L3/L4 now check the stem in two contiguous parts
  and the note with all whitespace squashed. New stem present / old stem
  absent in source, SVG, print P8, web P8, .text.md; key B; Q83 intact
  everywhere. Same fix applies to zh-cn / zh-tw (same extraction shape).
- QC cards: 8/8 visually checked (P1–P8 + 2 crops) — no overflow, no overlap,
  no footer intrusion; P8 Q126 shows the new stem; keys end above footer.

## Logs

- `hidden_files/w50/scratch-en-sync-C/`: `build-ko-rerun.log`,
  `render-ko.log`, `webpdf-ko.log`, `export-ko.log`, `gates-ko.log`,
  `freeze-diff-ko.log`, `occlusion-ko.log`, `boxtitle-ko.log`,
  `spill-ko.log`, `verify-f1-ko.log`, `qc-ko.log`, `lock-wait-ko.log`,
  `sync-ko-run.log`, `sync_C.sh`, `verify_f1.py`,
  `gates/gates-ko.json`, `gates/p8-extract-ko.json`,
  `gates/p8-compare-ko.json`, `gates/freeze-diff-ko.json`,
  `gates/occlusion-ko.json`, `gates/spill/2026-w50-en-ko.json`,
  `gates/qc-ko/` (8 cards + 2 crops).
- Prior round (attempt 19, 2026-12-05 01:06–01:07): `export_text_fanout.py`,
  `gates_post.py`, `qc_cards.py`, `sync_one.sh` (superseded by `sync_C.sh`),
  `svg-sha256.pre-ko.txt` (pre-sync SVG hashes, used for the P8-only diff).
