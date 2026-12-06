# SYNC-LOG — en-ru · core-en fix6 (F1) · W50 VOL.7

- Date (UTC): 2026-12-05 04:37–04:43 (render + gates); lock acquired 04:39:33, released 04:42:07.
- Sync: core-en fix6 (F1: P8 Q126 double-correct-answer). Source already synced
  2026-12-02 22:23 by the previous agent; this round verified + re-rendered.
- NOT a final proofread. Sync complete ≠ final. No re-proof assigned here.

## Source verification (before render)

- `content8.py:52` — new stem, key B, Russian gloss kept verbatim:
  `("B1", "B", "счёт: +£443", "The energy bill rises by how much money... A. 26% · B. £443 · C. £100")`
- Old stem `The energy bill rises by...` absent from source (0 occurrences in `content8.py`).
- Q83 (`content56.py:126`, `The bill rises by... A. £100 · B. £443 · C. £274`) untouched.

## Lock waits

- Tools lock (`weekly-git/tools/render.lock.d/`): held by live agent
  `it-en-fix1b` (its gates child `python - <it-ja text.md>` hung on stdin since
  04:15 — heredoc went to `tee`, not to python; not rendering, not my process,
  not touched). Waited 252 s for its release (04:35:47), then the lock was
  instantly re-taken by the `it-sync-B-nl` waiter; waited a further 58 s for
  the second release (04:37:09). Total tools-lock wait 310 s.
- Goals lock (`hidden_files/w50/render.lock.d/`): held by
  `core-fr-telethon-fix` while rendering; `sync_one_safe.sh` acquired it
  04:39:33 after 137 s of 1 s polling (20-min cap, no stale-removal).
- Memory before render: available 780 MB (≥500 MB gate).

## Render (serial, under render lock; TMPDIR under workspace scratch)

- `run.py` rc=0, TOTAL exercises: 150, HEAD/FLOW/BOXTITLE 0.
- `render.py` rc=0, 8 cards + print PDF.
- `webpdf.py` rc=0, 52,045 text bytes.
- `export_text_fanout.py` rc=0, 150 exercises; registry keydiff vs core: [150]
  (Q150 translated "open question" label — pre-existing fan-out state).

## Products (re-rendered 2026-12-05 04:39–04:42 UTC)

| file | bytes | SHA-256 (first 8) |
|---|---|---|
| `The-Lucerna-VOL7-en-ru.pdf` (print) | 17,131,196 | `6e6b6a5a` |
| `The-Lucerna-VOL7-en-ru.web.pdf` (web) | 1,836,942 | `c2d4c5a6` |
| `2026-w50-en-ru.text.md` | 59,418 (1,333 lines) | `43b622b9` |
| `svg/` 8 files, `cards/` 8 PNGs (9,603,414 B total) | — | re-rendered, see freeze repro 8/8 |

Full SHAs: print
`6e6b6a5a8a10101a3d8aa7c59cfc3e73a4b0de7b47a52981cbf4723fedc7cb8e`;
web
`c2d4c5a633247bd1b276e7e6cc82d94163fe303a15c0b7ad6d161c8e92f4f18e`;
text.md
`43b622b9ee10f0fa21a11305ee28ee9e10c1b295568a27a5c0f717302192b979`.

## Gates (all on the final artifacts)

- `gates_post.py`: ALL PASS — run_log_clean; p8_extract noted=76/150;
  p8_compare EXTRA_ONLY (keydiff [150], translated Q150 label — accepted
  verdict per gate); freeze_repro 8/8; print/web text posdiff=0 msdiff=0,
  8/8 pages; pdftotext identical 52,045 B; P8 answer-zone min 11.25pt
  (≥9.75pt); p8_chips core=edition {A2: 6, B1: 12, B2: 4}; §1.1 SVG clean
  (off-palette {}, no gold, 0 stroked rects, VOL.7=11=core).
- Core `freeze.py baseline` 8/8 on record from 2026-12-02
  (`scratch-en-sync-B/freeze-baseline-core.log`, post-fix core build);
  this round ran the per-edition `freeze.py diff` core-en → en-ru: rc=0.
  Diffs are Russian gloss strings only (added CJK chars are 9× U+3000
  separators, 1 per page — fan-out baseline).
- `occlusion_audit.py`: 0 flags (selftest OK; NEW vs core: 0).
- `boxtitle_check.py`: 20 titles, 351 body lines, 0 DEFECT, 0 OBSERVE.
- `spill_sweep.py`: 1 SPILL, 181 OBSERVE — the 1 SPILL is the known
  core-inherited P1 +10.4px item (`Palace. (p. 5)`), identical to core-en
  and to nl/pt; recorded, not fixed.
- `verify_f1.py` (five layers): ALL PASS 17/17. New stem present / old stem
  absent in source, SVG, print P8, web P8, .text.md; key B; gloss
  `счёт: +£443`; note `126. B (счёт: +£443)` in print/web P8 keys;
  `.text.md` line `126. [B1] Выбор ответа — B (счёт: +£443)`; Q83 intact
  in source and .text.md.
- New-stem / old-stem occurrence counts (whole-document, whitespace-normalised):
  print PDF new=1 old=0; web PDF new=1 old=0; `.text.md` new=1 old=0.
- `.text.md` Answers appendix: distinct 150 (1–150, missing none, extra none).
- QC cards: 8/8 visually checked (P1–P8 + p1-top-crop + p8-bottom-crop) —
  no overflow, no overlap, no footer intrusion; P8 Q126 shows the new stem;
  P8 keys end cleanly above the footer; P1 banner/headline spacing clean.
  (P1/P4/P5 `TO BE FILLED IN` boxes are core-inherited placeholders.)

## Logs

- `hidden_files/w50/scratch-en-sync-B/`: `build-ru-rerun.log`,
  `render-ru.log`, `webpdf-ru.log`, `export-ru.log`, `gates-ru.log`,
  `freeze-diff-ru.log`, `occlusion-ru.log`, `boxtitle-ru.log`,
  `spill-ru.log`, `verify-f1-ru.log`, `qc-ru.log`, `lock-wait-ru.log`;
  JSON under `gates/` (`gates-ru.json`, `freeze-diff-ru.json`,
  `occlusion-ru.json`, `p8-extract-ru.json`, `p8-compare-ru.json`,
  `spill/`); QC images under
  `hidden_files/w50/scratch-en-fanout-B/gates/qc-ru/`.
