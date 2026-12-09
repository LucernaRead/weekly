# FIX4-LOG — W51 nl-en, Q48/Q124 Feyenoord score key fix

- Agent: `fix-nl-en-q48-dec08`
- Time: 2026-12-09 06:19–06:52 UTC
- Defect: genuine error against the core-nl source. The Dutch article
  (`content34.py:121`) says Feyenoord "verloor verrassend met 1–0 bij
  hekkensluiter Willem II" — lost 1–0 AT Willem II, home-first score
  (Willem II 1, Feyenoord 0). Q48 and Q124 both carried key A with the
  note "Feyenoord lost 0–1 away at Willem II", i.e. the wrong option and
  the wrong score. Correct key is B, correct note uses 1–0.
  Precedent: nl-zh-tw FIX3 did exactly this (key B, note 1–0) and
  passed R3 FINAL.
- Core: `core-nl`, untouched. Verified: core SVG hashes byte-identical
  to the pre-fix record (p1 `27735b43…`, p2 `26584c5c…`, p3 `02d6929e…`,
  p4 `4366f750…`, p5 `c52310e9…`, p6 `7c73db94…`, p7 `5e38be21…`,
  p8 `bf19aa8e…`); freeze baseline 8/8 identical; core `content34.py`
  still carries `Marquês` 1× and its own Q48/Q124 keys still A (left
  as-is — core is read-only, fix is in-map in this edition only).
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-en-q48-dec08/`
  (`fix_q48_q124.py`, `fix.log`, `pre-shas.txt`, `post-shas.txt`,
  `svg-hashes-before.txt`, `svg-hashes-after.txt`,
  `core-svg-hashes-before.txt`, `core-svg-hashes-after.txt`,
  `text-before-fix4.md`, `export_text_fix4.py`, `export.log`,
  `core-registry.json`, `run.log`, `checks.log`,
  `render_driver.sh`, `render.log`, `render-driver.out`,
  `raw-print.pdf`, `raw-web.pdf`, `raw-print.txt`,
  `raw-print-layout.txt`, `raw-web.txt`, `raw-web-layout.txt`,
  `slim-print1.log`, `slim-print2.log`, `slim-web.log`,
  `print-jpeg.pdf`, `print-slim.pdf`, `web-slim.pdf`,
  `slim-print.txt`, `slim-print-layout.txt`, `slim-web.txt`,
  `slim-web-layout.txt`, `render_diff.py`, `render-diff.log`,
  `run_gates.sh`, `gates.log`, `gates-driver.out`,
  `freeze-base.log`, `freeze-diff.json`, `freeze-diff.log`,
  `p8-extract.json`, `p8-extract.log`, `p8-compare.json`,
  `p8-compare.log`, `occlusion.log`, `occlusion.json`,
  `occlusion-real.log`, `occlusion-core.json`,
  `occlusion-core-real.log`, `boxtitle.log`, `spill.log`,
  `style.log`, `edge.log`, `d2.log`, `d2-scan-fix4.py`,
  `d2v2-print.json`, `d2v2-web.json`, `d2v2-core-print.json`,
  `keycheck_fix4.py`, `keycheck.log`, `keycheck_fix4.log`,
  `span_overlap_scan_fix4.py`, `span-overlap.log`,
  `p8baseline.log`, `print.txt`, `print-layout.txt`, `web.txt`,
  `web-layout.txt`, `verify_fix4.py`, `verify-fix4.log`,
  `card-web-1.png` … `card-web-8.png`).
- Method: the two `.py` edits via exec-Python replacement script
  (`fix_q48_q124.py`), each asserted exact 1× and compile-checked;
  never edited `.py` sources with write/edit tools. No git, no
  publish, no commit, no lint --write, no index.json edits.

## Pre-fix verification (on disk, before any edit — matched the brief)

| check | result |
|---|---|
| Q48 `content34.py:161` | key `"A"`, note `"Feyenoord lost 0–1 away at Willem II"` — to fix |
| Q124 `content8.py:39` | key `"A"`, note `"Feyenoord lost 0–1 away at Willem II"` — to fix |
| Q47 `content34.py:159` | key `"B"`, `"PSV won 2–1 away at AZ"` — stays B |
| Q62 `content34.py:195` | `"False: Feyenoord lost 0–1, they did not win"` — untouched (subject-first reading, not wrong) |
| text.md answer lines | 1151: `48. … — A (Feyenoord lost 0–1 …)`; 1303: `124. … — A (Feyenoord lost 0–1 …)`; 1179: Q62 unchanged |
| Dutch article `content34.py:121` | `"Feyenoord verloor verrassend met 1–0 bij hekkensluiter Willem II"` — confirms B / 1–0 |
| `Marquês` / `Marques` | `Marquês` 0× / `Marques` 1× in text.md, `content34.py`, all 8 SVGs (p4 only), both PDF text layers — already fixed in FIX3, nothing to do this round |
| Latest proofread | R4 `proofread-round4-independent.md` — **FINAL, 0 issues** |
| FIX logs on disk | `FIX-LOG.md`, `FIX2-LOG.md`, `FIX3-LOG.md` present, untouched |

## The fix (in-map, edition only)

- `content34.py:161` (Q48): key `"A"` → `"B"`, note
  `"Feyenoord lost 0–1 away at Willem II"` →
  `"Feyenoord lost 1–0 away at Willem II"` (only the score digits
  flipped; wording and en-dash style kept).
- `content8.py:39` (Q124): same two changes, same wording.
- `2026-w51-nl-en.text.md` — re-exported with the builder's export
  script (copy `export_text_fix4.py`); diff vs pre-fix is exactly
  two lines (1151, 1303). 1,355 lines, 55,675 bytes (same size: the
  replacements are byte-length-preserving). New SHA
  `b0537bb0712cb5e496f424766ce793b3f2e7950836e1fe1b8607f1288d10a671`.
  Registry keydiff vs core is now `[48, 124, 137, 138]` (deliberate
  [48, 124] + inherited [137, 138]).
- `svg/p8-toets.svg` — regenerated; hash `a6180366…` → `57a7750f…`.
  All other SVGs byte-identical to the FIX3 build (p1 `e4972416…`,
  p2 `91e762d5…`, p3 `4753fdc6…`, p4 `c31675b7…`, p5 `e33a24be…`,
  p6 `273c5ad6…`, p7 `64155462…`). Only P8 changes: the question stems
  carry no key/note, so P4 is byte-identical.
- FIX3 P1 strip fix intact: direct span measurement on both final
  PDFs: `WEEKLY` ends x=934.1 pt, `WEEK` (of `WEEK VAN …`) starts
  x=950.6 pt → **16.5 pt clear gap**, baseline y=69.0 pt, identical
  in print and web. `checks.py` PASS, incl. `TOPSTRIP gap to WEEK
  VAN 25.1 min 20`.

## Verification of the fix (after the re-render)

- Answer key on P8 (viewed on the card): `48. B – Feyenoord lost
  1–0 away at Willem II`; `124. B – Feyenoord lost 1–0 away at
  Willem II`; `62. Niet waar – False: Feyenoord lost 0–1, they did
  not win` (untouched); `47. B – PSV won 2–1 away at AZ`.
- P4 card viewed: article still reads "Feyenoord verloor
  verrassend met 1–0 bij hekkensluiter Willem II"; Q48 stem
  "A. 0–1 · B. 1–0 · C. 1–1" unchanged; darts paragraph still
  "Michael van Gerwen tegen José Marques".
- Text layer counts (both final PDFs): `"Feyenoord lost 1–0"` 2×
  (Q48 + Q124), `"Feyenoord lost 0–1"` 1× (Q62 only),
  `Marquês` 0×, `Marques` 1×.

## Render lock (protocol note)

Render driver `render_driver.sh` (5 s tight foreground poll, 480
attempts). At start the lock was held live by sibling Q48 fix
agents for other nl-* editions (pt → fr → es → de → ja → zh-cn →
ko → it in turn, each ~2–3 min) — waited. My driver claimed the
empty dir at 06:41:04Z, render.py rc=0, webpdf.py rc=0, and released
at 06:43:24Z by deleting ONLY `owner.txt` — the lock directory
itself was never removed (verified empty dir afterwards).

## Slimming (builder's method re-applied, as in FIX3)

- Raw render: print 20,271,957 B, web 1,558,527 B. Raw web images
  were Flate (pdfimages `image` enc, 8 images) → slimming required.
- Print: `jpeg_passthrough.py` (A4×150 q80) → 437,688 B, then
  `font_dedup.py` → **406,509 B**.
- Web: `flate_to_jpeg.py` q80 only (never font_dedup on web) →
  **431,946 B** (27.7% of raw). All 8 images DCTDecode (pdfimages
  -list: 8 image XObjects, 8 jpeg).
- Verification before installing: pdftotext raw vs slimmed
  byte-identical for BOTH PDFs, plain AND `-layout`; slimmed print
  vs web byte-identical, **52,860 B** (same as FIX3 — the fix is
  byte-length-preserving); render diff raw vs slim web (100 dpi,
  mean abs diff): worst page 0.000337 ≤ 0.0005 gate (p7 highest,
  p1 0.000210, p8 0.000064).

## Gates re-run (all on the final render)

| gate | result |
|---|---|
| run.py | TOTAL 150, 0 overflow; by level A2 47 / B1 71 / B2 32; by page 10/18/18/18/18/18/12/38; model words 98 |
| checks.py | PASS — incl. `TOPSTRIP gap to WEEK VAN 25.1 min 20` |
| freeze.py baseline (core self-reproduction) | 8/8 SVGs byte-identical; core integrity intact |
| freeze.py diff core vs edition, `--strict-cjk` | rc=1 (tool fails on ANY added CJK); added CJK = 9, all U+3000 (2 on p1, 1 each other page); added Latin = 447 — unchanged from FIX3 |
| p8.py extract (edition P8) | noted set 150/150 |
| p8.py compare vs core | CLEAN, missing=[], extra_count=0, **keydiff=[48, 124, 137, 138]** — deliberate [48, 124] + inherited [137, 138] |
| occlusion_audit.py | real run (no `--selftest`): selftest OK (all 6 planted classes fired), **0 flags**; core 0; NEW vs core 0 |
| boxtitle_check.py | 25 titles, 233 body lines, **0 DEFECT, 1 OBSERVE** (P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px, inherited from core, core=40.5 — not fixed, per adjudication) |
| spill_sweep.py | 26 boxes, **0 SPILL, 73 OBSERVE** |
| style_check.py (print PDF + svg/) | rc=0; min font p1–p7 11.62 pt, p8 10.12 pt; badges 144 (A2 44 / B1 71 / B2 29), 0 mismatches; CJK in visible text 0 |
| pdf_edge_scan.py | 8 pages, **0 TOUCH, 0 NEAR** |
| D2 scan (d2-scan v2, R3's script) | print **0**, web **0** adjacencies, 0 SPACE verdicts; core-print 69 (reference only, the core's Chinese layer) |
| Full 150-key token-aware check (R3's `keycheck_r3.py`, re-run) | STRICT 135 / LOOSE 7 / DESIGN 1 / UNGROUNDED 7 = 150 accounted for; the 7 UNGROUNDED are the adjudicated classes (Q39–42 present perfect, Q46 `1981` computed, Q59 `scoorde`, Q138 `points` translation key); Q150 DESIGN |
| Whole-document span-overlap scan (R3's script) | **0 overlapping pairs, print and web** (the script's `WEEKLY … WEEK` print line picks the `WEEK` inside the middle gloss, x=538.2 — same quirk as R3's log; the direct measurement above gives the true 16.5 pt gap) |
| P8 last baseline (measured, SVG max non-footer text y) | **2551.30** (`38. stembus — stembus = ballot bus`), unchanged from R3; footer clearance 44.70 px |
| Printed keys in print PDF (pdftotext, answers block) | answer numbers 1–150 all present, missing=[] |
| pdftotext print vs web (final installed PDFs) | **byte-identical, 52,860 B**, plain AND `-layout` |
| pdfinfo | both PDFs 8 pages, 1462.5 × 2025 pt |
| All 8 cards viewed (144 dpi, from the final WEB PDF) | P1–P8 clean, no overflow/overlap; P4 article + Q48 stem + Q62 + Marques paragraph verified by eye; P8 answers 48/124 = B + 1–0 verified by eye |

Process note: the shared `run_gates.sh` from FIX3 ends with a
heredoc answer-numbers check (`$PY - file | tee log <<EOF`) whose
heredoc feeds `tee`, leaving `python -` blocked on open stdin — the
gates driver hung there after every other gate had completed. I
killed the hung driver (rc=143, all 12 gates already logged) and ran
the answer-numbers check directly (150 present, none missing); the
occlusion real run was likewise run separately afterwards (0 flags).
Nothing else was affected.

Inherited adjudications stand, untouched: P4 boxtitle OBSERVE +40.5 px,
keydiff=[137, 138] (now [48, 124, 137, 138] with the deliberate fix),
Q46/Q59/Q85/Q45, 5 TO-FILL, TOPSTRIP gate.
`FIX-LOG.md`, `FIX2-LOG.md`, `FIX3-LOG.md` untouched. `ABSTRACT.txt`
unchanged (SHA identical to FIX3). No disk-quota error at any point
(45 GB free at end).

## Pre/post SHAs

| file | bytes | pre-fix sha256 | post-fix sha256 |
|---|---|---|---|
| `2026-w51-nl-en.text.md` | 55,675 | `0d90817af41e68d6c5c84ac904dddd02fb73ab63d0ce8733e0e0d374ed15c231` | `b0537bb0712cb5e496f424766ce793b3f2e7950836e1fe1b8607f1288d10a671` |
| `Lucerna-VOL8.pdf` (print, slimmed) | 406,509 | `ada1352c3d2bc2478fbbb41861ccae9b865d74ab65072a6443c668c8d7550874` | `b633ef0ef86c72934c5485e7bd3d9890505de9dba4e340beabf7309c5770995f` |
| `Lucerna-VOL8.web.pdf` (web, slimmed) | 431,946 | `ea80861e8ef63befe7b9c7674fad1b2db085a70ad42c4cdb89ad12370e62dbdc` | `944d70876dea2551168ed09f8f32fd5103afc4b1b8b40fbc965f1f8053db6dfa` |
| `ABSTRACT.txt` | 485 | `acc823761c375c5d9f7d88a43778cca71102632374908fc050b4594d495cbf24` | `acc823761c375c5d9f7d88a43778cca71102632374908fc050b4594d495cbf24` (unchanged) |

## Handoff

Fix is in-map and minimal (two lines: `content34.py:161` +
`content8.py:39` + re-export + re-render). A fresh proofread round
(R5) should re-verify: the new SHAs above, Q48/Q124 = B + 1–0 in
text.md, P8 SVG and both PDF text layers, Q47 = B and Q62 untouched,
and that no other page changed (p1–p7 SVG hashes identical to FIX3).
Nothing published, committed, or pushed.
