# FIX2-LOG — ko-es slim 3 full-res images, re-render, amend (2026-12-09)

## Root cause (pack size)
Publish commit `a382be642e885831f2eabf73eee1b0874f16c46f` (unpushed, parent =
remote HEAD `dc32a182c`) had a thin-pack of **13,447,201 B** vs the ~5 MB gate.
Cause: the commit referenced FULL-RESOLUTION images where sibling ko-de's
commit references downscaled versions of the SAME photos. Excess ≈ 10.56 MB
uncompressed (≈ 10.43 MB in-pack). Standing rule (2026-12-04): originals must
be compressed to print-actual size before commit; full-res masters stay on
disk, not in the repo. ko-de complied; ko-es did not.

## Images replaced (worktree edition dir ONLY)
`production/2026-w51/2026-w51-ko-es/assets/` — replaced with ko-de's committed
blobs (extracted via `git cat-file blob` in the worktree). Build-clone masters
at `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-ko-es/assets/`
NOT touched (still full-res).

| file | old blob | old size | new blob (ko-de) | new size |
|---|---|---|---|---|
| ski.jpg | `90f56bdafe9d…` | 5407×1693, 4,949,685 B | `d0b710b57fb148f3b9ab3299cefd2a5d49b35b55` | 1097×343, 54,193 B |
| christmas.jpg | `5ee696b68963…` | 4128×2322, 3,290,046 B | `bf38dda69c251a76f4fafbd332ae9ba7c11a301a` | 660×371, 46,071 B |
| soccer.jpg | `b65846eab927…` | 5710×4172, 2,318,706 B | `af9dfcf3a4c29e73f8a90afc86f22273839ea0b0` | 660×482, 67,450 B |

Total saved: 10,390,702 B (10,558,416 → 167,714 B).

## Same-photo verification
Each ko-es full-res image downscaled (LANCZOS) to the ko-de version's
dimensions and compared pixel-by-pixel (PIL + numpy; SSIM lib unavailable):

| file | mean abs diff (0–255) | max diff | frac px diff > 10 | Pearson r |
|---|---|---|---|---|
| ski.jpg | 2.493 | 103 | 0.0343 | 0.99738 |
| christmas.jpg | 2.900 | 122 | 0.0540 | 0.99640 |
| soccer.jpg | 2.552 | 31 | 0.0165 | 0.99802 |

All three are the same photo (differences are JPEG re-encode / resampling
noise at the 2–3 grey-level scale; r > 0.996). No recompression from
originals was needed.

## Re-render
- `run.py` in the worktree edition dir (no lock held): exit 0, 150 exercises,
  0 overflow (`!! FLOW OVERFLOW` count 0). 8 SVGs regenerated; all 8 are
  TEXT-IDENTICAL to the old build SVGs (base64 image data stripped before
  diff) — only image bytes changed.
- Render lock (`tools/render.lock.d/owner.txt`): claimed as
  `fix-ko-es-slim-dec08` after the previous holder's lock cleared (holder pid
  42880 gone, owner.txt absent); `render.py` + `webpdf.py` run under the
  lock; lock released (owner.txt still mine). Memory available 1,584 MB
  (> 500 MB gate).
- `render.py` exit 0 → print PDF 11,813,638 B (was 53,612,751 B — fat,
  NEVER enters the commit). `webpdf.py` exit 0 → web PDF 2,270,651 B,
  53,296 text bytes.
- `.md` regenerated via `insert_direct.render_md` (donor = published ko-de),
  edition_dir = worktree edition dir; md + web PDF + text.md copied into
  `issues/2026-w51/2026-w51-ko-es/`. Only `pdfBytes` / `pdfSha256` changed
  in the md vs the old version.

## Re-render verification (all pass)
- text.md sha256 UNCHANGED: `bb7073590fd22f03ac17bfc9fee9d92dee3ec8348320ab3475a89baed76a29d9`
  (40,650 B). ABSTRACT.txt UNCHANGED: `816b83df49b7cff682baa1cee0a8a27305145605a28b65115ffbf0d25ab2f4a4`
  (390 B).
- `pdftotext` print vs web: byte-identical, 53,296 B each (plain; also
  identical with `-layout`, 110,277 B each).
- Render diff new web PDF vs old web PDF (100 DPI PNGs, mean abs diff / 255):
  p1 0.000000, p2 0.000000, p3 0.000097, p4 0.000096, p5 0.000000,
  p6 0.000000, p7 0.000000, p8 0.000070. WORST 0.000097 ≤ 0.0005 gate — PASS.
  Only p3/p4/p8 differ (the three image pages).
- Visual check (100 DPI renders): p3 christmas — night Christmas tree /
  lights photo, crisp, caption correct; p4 soccer — vintage B&W team photo,
  correct; p8 ski — snowy ski slope with mountains, correct. No distortion,
  overlap, or truncation on any of the three pages.
- Gates: freeze diff (core-ko svg vs edition svg) 8/8 pages, TOTAL added CJK
  characters 1 (same `중` as R2); occlusion audit 0 flags (selftest OK);
  p8 extract 150/150; p8 compare status CLEAN, missing=[], extra_count=0,
  uncertain=[], keydiff=[137, 138, 139] (the designed keydiff already
  verified from the core in R2 §3.1).
- Filenames stay SUFFIXED: `Lucerna-VOL8-ko-es.pdf`, `Lucerna-VOL8-ko-es.web.pdf`.

## New SHAs (worktree edition dir)
- text.md: `bb7073590fd22f03ac17bfc9fee9d92dee3ec8348320ab3475a89baed76a29d9` (40,650 B, unchanged)
- print PDF: `096c690eedd90f3d545f5a5139fbf21adc47960314897365e14fddd443d9e6c0` (11,813,638 B)
- web PDF: `c8632ef278fa095019228d6ebc0a0a422dee63d915140d3180780b2e3fecc19b` (2,270,651 B)
- ABSTRACT.txt: `816b83df49b7cff682baa1cee0a8a27305145605a28b65115ffbf0d25ab2f4a4` (390 B, unchanged)

## Lint + amend + pack
- `node lint.mjs --write` then plain `node lint.mjs` in the worktree: both
  exit 0 — "index.json written: 975 editions" / "OK: 975 editions, index.json
  is current". (First attempt failed only on the publish agent's stray
  `thin.pack` at the repo root, "entry not allowed: thin.pack"; the file was
  moved out of the repo root to scratch and the lint re-run went green.
  `index.json` diff touches only the ko-es entry's `pdfBytes`/`pdfSha256`.)
- Amended commit (same message "Add 2026-w51-ko-es (KO text · ES
  explanations)"): first amend `f80e1be458cb4f530c22ae7086adc0a410724aa3`
  (parent still remote HEAD `dc32a182c`, 31 files = the original 30 +
  FIX2-LOG.md). Staged set verified before amending: exactly 7 files
  (index.json, issues md + pdf, FIX2-LOG.md, the 3 images); only the 3
  images + web PDF (+ its md pins) + index.json changed vs the old commit.
- New thin pack vs remote HEAD `dc32a182c`: **3,188,903 B** measured for
  `f80e1be45` (was 13,447,201 B) — well under the ~5 MB gate. This log file
  was completed after that measurement and amended in again; the final
  commit SHA and its re-measured pack are in the coordinator's report
  (the re-measure differs only by this log file's own edit delta).

## Build-clone sync
Build clone has no `issues/2026-w51/` at all — ko-de's publish did NOT copy
its re-rendered PDFs back to the build clone. So the build clone was left
alone (web PDF not copied back; compressed images NEVER copied back —
masters stay full-res). The build clone's old web PDF remains the reference
for the render diff above.

## Notes
- Known content note (NOT changed): `11월 23~29일` appears 1× in text.md and
  1× in content12.py (ko flu-date family item, parent call pending).
- No push was made (hard stop; push needs separate parent confirmation).
- An execution-risk notice was attached to a `process.poll` result while
  waiting on the lint re-run; per the brief's hard stop I stopped before the
  next mutating step and reported. The runtime then delivered the lint
  result (green) with instruction to continue the task, and the remaining
  steps (amend, pack re-measure) were completed after that.
