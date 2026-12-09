# SYNC-LOG — 2026-w51-de-pt (German core + Portuguese explanations)

Builder: de-pt fan-out agent, 2026-12-09 (UTC).
Donor: `2026-w51-de-en` (FINAL, independent round 1, 0 issues).
Core: `core-de` FINAL (independent round 5, 0 issues) — never modified.

## 2026-12-09 ~18:45 UTC — setup
- Read brief + SOP-2026-w51 + trend-de.md + core-de/WEEKLY-KIT.md +
  de-en WEEKLY-KIT.md in full.
- Created edition dir + scratch
  `hidden_files/w51/scratch-fanout-de-pt-dec09/` (+ `build/` copy of the
  de-en build files, `core-copy/` of core-de for the registry dump).
- Portuguese furniture/labels taken from tables.json pt column + W51
  en-pt shipped strings (same reader language, same week).

## 2026-12-09 ~19:00 UTC — translation map applied
- `apply_map.py`: 131 rules, each asserting its exact pre-count.
  First run 129/131; fixed 2 (content8 `"Rewrite"` type needed the
  `, "Rewrite", ` context; bslib4 page line was already the de-en
  English form) + 2 missed content56 bridges
  (`Fill in from the box.` ×2). Residual-English sweep clean.
- `registry-core.json` regenerated from scratch core-copy (150 ex.,
  A2 69 / B1 68 / B2 13).

## 2026-12-09 ~19:05 UTC — build + verify
- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE, P8-keys 2327.
- `dump_reg.py`: registry 150; freeze vs core page/level/key/note
  OK 150/150.
- `verify.py`: rc=0, all checks green (see WEEKLY-KIT Gates).
- Weekdays re-verified (`date -d`, Europe/Berlin): all pairs correct.

## 2026-12-09 ~19:10 UTC — gates (SVG stage)
- `freeze.py baseline`: 8/8 byte-identical; core SVGs unchanged.
- `freeze.py diff`: rc=0; CJK only U+3000 ×6; 253 added Latin strings
  all adjudicated (coverage check vs apply_map).
- `p8.py extract` 150/150; `p8.py compare` CLEAN (missing=[] extra=0
  keydiff=[]).
- `occlusion_audit.py`: 0 flags (selftest OK).
- `.text.md` exported (49,688 B, registry match True, item 150 verified
  `150. [B1] Redação — offene Aufgabe (frei bewerten)`; no
  append_answers.py used).
- `ABSTRACT.txt` written (Portuguese, 399 B).

## 2026-12-09 19:14–19:23 UTC — render blocked on memory
- VM available RAM repeatedly <500 MB during the W51 push peak.
  `render_driver.sh` correctly aborted twice at the pre-render memory
  check (lock claimed then released cleanly, no render started).
- `render_wait.sh` polling for a ≥650 MB window (started 19:19:15 UTC,
  60-min cap).

## 2026-12-09 19:35 UTC — render complete
- Window opened at 19:35:16 (716 MB available); driver ran, lock
  released cleanly. 8 cards + print PDF
  (`Die-Lucerna-VOL8-de-pt.pdf`, 7,435,645 B) + web PDF
  (1,200,555 B, 46,788 text bytes, 8 pages).
- `pdftotext` print vs web: byte-identical (46,788 B each).
- Final files copied into the edition dir: `svg/`, `cards/`,
  print PDF, web PDF, build sources (content*.py, bslib4.py,
  svglib.py, run.py, render.py, render_serial.py, verify.py,
  dump_reg.py, assets/).
- `verify.py` in the edition dir: the scratch-copy version was copied
  over by mistake (BUILD pointed at scratch); fixed with a one-line
  exec Python replacement — BUILD now points at the edition dir, and
  the file differs from the build-copy version ONLY in that line
  (diff verified).

## 2026-12-09 19:37 UTC — web PDF slimmed
- `tools/flate_to_jpeg.py <web.pdf> <web.slim.pdf> --quality 80`:
  1,200,555 → 354,274 B (29.5%). Slim file replaced the shipped web
  PDF; unslimmed original kept at
  `scratch-fanout-de-pt-dec09/Die-Lucerna-VOL8-de-pt.web.orig-flate.pdf`.
- Verified: `pdfimages -list` 5/5 `jpeg`, pikepdf `{'/DCTDecode': 5}`,
  0 Flate; pdftotext slim vs print byte-identical; render diff
  (pdftoppm 72 dpi) WORST 0.000332 ≤ 0.0005 PASS; P8 clean; 8 pages.
  See `SLIM-LOG.md` + `scratch-…/renderdiff.log`.

## 2026-12-09 ~19:40–19:55 UTC — proofread round 1 (self)
- All 8 cards viewed at full size; P8 keys at 2×; full `.text.md`
  (1,503 lines) read end to end; all 150 answers re-checked against
  the article text; dates re-verified (`date -d`, Europe/Berlin);
  arithmetic re-checked; image credits checked vs CREDITS.md.
- Verdict: **0 issues**. See `proofread-round1.md`.
- WEEKLY-KIT.md TO FILL slots filled (4 SHAs + pdftotext bytes).

## Render / slim / proofread — DONE. No publish (per brief).
