# FIX3-LOG — W51 nl-en, José Marquês → José Marques spelling fix

- Agent: `fix-nl-en-marques-dec08`
- Time: 2026-12-09 02:36–02:48 UTC
- Defect: parent-ordered Marquês sweep — the P4 darts paragraph misspelled
  a real person's surname as `José Marquês` (with circumflex). The player
  is José Marques — parent-verified independently (Sportradar, official
  draw coverage / eventmasters, livescore, Wikipedia's 2027 PDC draw
  table, freetips, bazeonline, dartsreport — all "Van Gerwen vs José
  Marques, Fri 18 Dec evening"). The core-nl text is a genuine
  misspelling of a real person's surname. Fix IN-MAP in this edition
  only, core untouched.
- Core: `core-nl`, untouched. Verified: core SVG hashes byte-identical
  to the KIT record (p1 `27735b43…`, p2 `26584c5c…`, p3 `02d6929e…`,
  p4 `4366f750…`, p5 `c52310e9…`, p6 `7c73db94…`, p7 `5e38be21…`,
  p8 `bf19aa8e…`); freeze baseline 8/8 identical; core `content34.py`
  still carries `Marquês` 1× (left as-is — core is read-only).
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-en-marques-dec08/`
  (`fix_marques.py`, `run.log`, `svg-hashes-before.txt`,
  `svg-hashes-after.txt`, `export_text_fix3.py`, `core-registry.json`,
  `text-before-fix3.md`, `export.log`, `checks.log`,
  `render_driver.sh`, `render.log`, `render-driver.out`,
  `raw-print.pdf`, `raw-web.pdf`, `raw-print.txt`,
  `raw-print-layout.txt`, `raw-web.txt`, `raw-web-layout.txt`,
  `slim-print1.log`, `slim-print2.log`, `slim-web.log`,
  `print-jpeg.pdf`, `print-slim.pdf`, `web-slim.pdf`,
  `slim-print.txt`, `slim-print-layout.txt`, `slim-web.txt`,
  `slim-web-layout.txt`, `run_gates.sh`, `gates.log`,
  `gates-driver.out`, `freeze-base.log`, `freeze-diff.json`,
  `freeze-diff.log`, `p8-extract.log`, `p8-extract.json`,
  `p8-compare.log`, `p8-compare.json`, `occlusion.log`,
  `occlusion-real.log`, `occlusion.json`, `boxtitle.log`,
  `spill.log`, `style.log`, `edge.log`, `d2.log`,
  `d2-scan-fix3.py`, `d2v2-print.json`, `d2v2-web.json`,
  `d2v2-core-print.json`, `keycheck_fix3.py`,
  `keycheck_fix3.log`, `keycheck.log`,
  `span_overlap_scan_fix3.py`, `span-overlap.log`,
  `p8baseline.log`, `print.txt`, `print-layout.txt`, `web.txt`,
  `web-layout.txt`, `verify_fix3.py`, `verify-fix3.log`,
  `card-web-4-4.png`).
- Method: the one `.py` edit via exec-Python replacement script,
  asserted exact 1× and compile-checked; never edited `.py` sources
  with write/edit tools. No git, no publish, no commit.

## The fix (content34.py:126, in-map, edition only)

`José Marquês` → `José Marques` (one word, one occurrence).

- `2026-w51-nl-en.text.md` — re-exported with the builder's export
  script (my copy `export_text_fix3.py`); diff vs pre-fix is exactly
  one line (line 479, the darts paragraph). 1,355 lines, 55,675 bytes
  (1 byte fewer: ê is 2 bytes UTF-8, e is 1).
- `svg/p4-sport.svg` — regenerated; hash `99dc1664…` → `c31675b7…`.
  All other SVGs byte-identical to the R3 build (p1 `e4972416…`,
  p2 `91e762d5…`, p3 `4753fdc6…`, p5 `e33a24be…`, p6 `273c5ad6…`,
  p7 `64155462…`, p8 `a6180366…`).
- FIX2 P1 strip fix intact: `content12.py:15` still reads
  `p.text(950, 92, "ELKE WEEK IN HET NEDERLANDS　REAL DUTCH WEEKLY", …)`.
  Direct span measurement on both final PDFs: `WEEKLY` ends x=934.1 pt,
  `WEEK` (of `WEEK VAN …`) starts x=950.6 pt → **16.5 pt clear gap**,
  baseline y=69.0 pt, identical in print and web. `checks.py` PASS,
  incl. `TOPSTRIP gap to WEEK VAN 25.1 min 20`.

## Verification of the fix (after the re-render)

- `Marquês` 0× in: `2026-w51-nl-en.text.md`, `svg/p4-sport.svg`,
  print PDF text layer, web PDF text layer.
- `Marques` 1× in each: text.md line 479, p4 SVG, print text layer,
  web text layer — exactly where it should be, nowhere else.
- P4 card viewed (144 dpi, from the WEB PDF, `card-web-4-4.png`):
  the darts paragraph reads "Michael van Gerwen tegen José Marques
  (vrijdag 18 december, avondsessie)" with no reflow damage; the
  inherited adjudicated P4 boxtitle overflow is unchanged; exercises
  47–64 fit; photo + caption correct.

## Render lock (protocol note)

Render driver `render_driver.sh` (5 s tight foreground poll, 480
attempts). At start the lock was held live by `fanout-nl-zh-tw-dec08`
(pid 7090, render.py running) — waited. That holder released by
deleting ONLY `owner.txt` (the lock dir stayed); my driver claimed
the empty dir at 02:41:17Z, render.py rc=0, webpdf.py rc=0, and
released at 02:43:25Z by deleting ONLY `owner.txt` — the lock
directory itself was never removed.

## Slimming (builder's method re-applied)

- Raw render: print 20,271,942 B, web 1,558,499 B.
- Print: `jpeg_passthrough.py` (A4×150 q80) → 437,673 B, then
  `font_dedup.py` → **406,494 B**.
- Web: `flate_to_jpeg.py` q80 only (never font_dedup on web) →
  **431,918 B** (27.7% of raw). All 8 images DCTDecode (pdfimages
  -list: 8 image XObjects, 8 jpeg).
- Verification before installing: pdftotext raw vs slimmed
  byte-identical for BOTH PDFs, plain AND `-layout`; slimmed print vs
  web byte-identical, **52,860 B** (FIX2 was 52,861 B — 1 B fewer from
  ê→e, as expected).

## Gates re-run (all on the final render)

| gate | result |
|---|---|
| run.py | TOTAL 150, 0 overflow; by level A2 47 / B1 71 / B2 32; by page 10/18/18/18/18/18/12/38; model words 98 |
| checks.py | PASS — incl. `TOPSTRIP gap to WEEK VAN 25.1 min 20` |
| freeze.py baseline (core self-reproduction) | 8/8 SVGs byte-identical; core integrity intact |
| freeze.py diff core vs edition, `--strict-cjk` | rc=1 (tool fails on ANY added CJK); added CJK = 9, all U+3000 (2 on p1, 1 each other page); added Latin = 447 — was 446 in R3; the +1 is exactly the fix (`tegen José Marques (vrijdag 18` now differs from the core's `Marquês` string) |
| p8.py extract (edition P8) | noted set 150/150 |
| p8.py compare vs core | CLEAN, missing=[], extra_count=0, **keydiff=[137, 138]** exactly as sanctioned |
| occlusion_audit.py | real run (no `--selftest` — that flag runs ONLY the selftest): selftest OK (all 6 planted classes fired), **0 flags**; core 0; NEW vs core 0 |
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

Inherited adjudications stand, untouched: P4 boxtitle OBSERVE +40.5 px,
keydiff=[137, 138], Q46/Q59/Q85/Q45, 5 TO-FILL, TOPSTRIP gate.
`FIX-LOG.md` and `FIX2-LOG.md` untouched. `ABSTRACT.txt` unchanged
(SHA identical to build 2).

## New SHAs (final, slimmed)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-nl-en.text.md` | 55,675 | `0d90817af41e68d6c5c84ac904dddd02fb73ab63d0ce8733e0e0d374ed15c231` |
| `Lucerna-VOL8.pdf` (print, slimmed) | 406,494 | `ada1352c3d2bc2478fbbb41861ccae9b865d74ab65072a6443c668c8d7550874` |
| `Lucerna-VOL8.web.pdf` (web, slimmed) | 431,918 | `ea80861e8ef63befe7b9c7674fad1b2db085a70ad42c4cdb89ad12370e62dbdc` |
| `ABSTRACT.txt` | 485 | `acc823761c375c5d9f7d88a43778cca71102632374908fc050b4594d495cbf24` (unchanged) |

## Handoff

Fix is in-map and minimal (one word in `content34.py:126` + re-export +
re-render). A fresh proofread round (R4) should re-verify: the new SHAs
above, `Marquês` 0× / `Marques` 1× in text.md, P4 SVG and both PDF text
layers, and that no other page changed (p1/p2/p3/p5/p6/p7/p8 SVG hashes
identical to R3). Nothing published, committed, or pushed.
