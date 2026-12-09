# SYNC-LOG — 2026-w51-de-nl (build, 2026-12-09)

Fan-out build of `2026-w51-de-nl` (German core + Dutch-reader
explanations) from FINAL `core-de`, donor `2026-w51-de-en`. Built
2026-12-09, all times UTC. No publishing (no insert/commit/push, no
`index.json` edits). `core-de` never modified.

## Timeline

- 13:08 EST task received; brief, SOP-2026-w51, trend-de.md, core-de
  WEEKLY-KIT.md read in full. Core facts recorded: 150 exercises
  (A2 69 / B1 68 / B2 13), lead «Vier Kerzen, ein Finale», 6 TO-FILL,
  P8 answers at 9.75pt floor, MUSTER 100 words. Core print SHA-256
  `cc4747e5988dfa8b6ecc26e4349ecdf1dba219245d0360e4e3276b90b2839b5d`
  (7,428,649 B); core web
  `1a85075675f315d10bbee968f27be59456519e09f94b08020b844c8856b88bd0`
  (1,193,560 B).
- Copied de-en build sources to the edition dir (content*.py, bslib4.py,
  svglib.py, run.py, render.py, render_serial.py, verify.py, dump_reg.py,
  assets/); no render products copied.
- `apply_map_nl.py`: 121 rules, 286 replacements, all counts asserted.
  Leftover-English grep over content*.py + bslib4.py: empty. Diff vs
  core-de reviewed: every added string Dutch explanation/furniture,
  every removed string German explanation/furniture.
- Adapted `verify.py` (Dutch footer/`Pagina N van 8`/subtitle/top-band/
  MUSTER regex, CORE_REG path, forbidden list extended with English
  leftovers) and `dump_reg.py` (output path) via exec Python
  replacements only.
- Regenerated `registry-core.json` from a scratch copy of core-de
  (`scratch-…/core-reg/`, assets symlinked): 150, by page
  10/18/18/18/18/18/12/38, levels A2 69 / B1 68 / B2 13.
- `run.py` in scratch build copy: TOTAL 150, zero FLOW OVERFLOW / TOO
  WIDE. Flow ends match de-en/core (P8-keys 2327).
- `dump_reg.py`: registry 150/150; freeze vs core (page/level/key/note):
  0 mismatches. Dutch types: Invuloefening 55 / Meerkeuze 52 /
  Woorden koppelen 12 / Juist of onjuist 8 / Zinnen bouwen 13 /
  Herschrijven 4 / Dialoog 5 / Schrijven 1.
- `verify.py`: rc=0 (see WEEKLY-KIT.md for the full checklist).
- Render 18:26:01–18:26:37Z under the shared lock
  (`render_driver.sh`, owner `w51-fanout-de-nl-dec09`, 5 s tight poll,
  ≥300 MB per-page floor; memory 1197–1266 MB available at render
  time): 8 cards + print PDF + web PDF; lock released cleanly, no
  foreign lock touched. Print PDF 7,428,844 B; web PDF (unslimmed)
  1,193,792 B.
- Mechanical gates, all green: `freeze.py baseline` 8/8 SVGs
  byte-identical; `freeze.py diff` added CJK 6 (all U+3000), added Latin
  255, every string reviewed (`freeze-strings-review.txt`, 432 lines);
  `p8.py extract` 150/150, `p8.py compare` CLEAN; `occlusion_audit.py`
  0 flags (selftest OK).
- Web PDF slimming (~18:29Z): unslimmed measured 5/5 Flate first, then
  `flate_to_jpeg.py --quality 80`: 5/5 swapped, 1,193,792 B → 347,511 B
  (29.1%); verified 5/5 DCTDecode (`pdfimages -list` + pikepdf),
  `pdftotext` print vs slim byte-identical, P8 9.75pt on both, render
  diff worst 0.000259. See `SLIM-LOG.md`. Shipped web PDF is the
  slimmed file; unslimmed copy kept only in scratch
  (`web-unslimmed.pdf`).
- Copied finals into the edition dir: `svg/` (8), `cards/` (8 PNGs),
  print PDF, slimmed web PDF.
- `ABSTRACT.txt` written (Dutch, single line, 386 B).
- `.text.md` exported (48,802 B, 150 exercises, registry keydiff []).
  (The `P8 image height -2813.0` line in `export.log` is the known
  stub-arithmetic artifact, text-export only.)
- Self-proofread round 1: full `print-layout.txt` read end to end, all
  8 cards viewed, P8 keys at 2× (both halves), P2 RECHNEN region and
  P6 ZAHLEN box at 2×; weekday pairs re-verified with `date -d`
  (Europe/Berlin); answers numbering re-checked programmatically
  (150/150). **0 issues.** See `proofread-round1.md`.
- Removed one stray `__pycache__/svglib.cpython-312.pyc` from the
  edition dir (created by the export script's import; de-en has none).
- Wrote `proofread-round1.md`, `WEEKLY-KIT.md`, this `SYNC-LOG.md`.
- Final verification: all 4 SHAs + byte sizes re-measured from the
  shipped files (see WEEKLY-KIT.md); `pdftotext` print vs web
  identical; P8 9.75pt on both; 8 pages.

## Final files (SHA-256, lowercase)

- Print `Die-Lucerna-VOL8-de-nl.pdf`: 7,428,844 B,
  `54f1697aec39b9dfcff70a7d8c8456f012d1795ae42c129a4fdef21895ff0850`
- Web `Die-Lucerna-VOL8-de-nl.web.pdf` (slimmed): 347,511 B,
  `adbc6f87245fb22ce759caa1a38b848a45352b7c9ba31b54776f9a9f32020f29`
- `2026-w51-de-nl.text.md`: 48,802 B,
  `9f7c08773bcb6edffb171794b7dc3812b253ff12bbcd858ae6fb92eb1e11458b`
- `ABSTRACT.txt`: 386 B,
  `f9c3d9939cf9b6549cc7e6b16f8f0b22ae0638505b4a776f83278b4adb53b56e`

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-de-nl-dec09/`
(`apply_map_nl.py`, `build/`, `core-reg/`, `registry.json`,
`registry-core.json`, `run.log`, `verify.log`, `render.log`,
`render_driver.sh`, `freeze-baseline.log`, `freeze-diff.log`,
`freeze-diff.json`, `freeze-strings-review.txt`, `p8-extract.log`,
`p8-compare.log`, `occlusion.log`, `occlusion.json`, `slim.log`,
`slim-verify.log`, `export.log`, `print-layout.txt`, `rendercmp/`,
`web-unslimmed.pdf`, 2× crops.)

## Open items

None. Verdict: FINAL-candidate, 0 issues in the full proofread round.
Ready for independent proofreading. No publishing done.
