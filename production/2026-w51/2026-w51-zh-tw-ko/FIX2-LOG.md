# FIX2-LOG — W51 zh-tw-ko (VOL.8), Method C CJK font correction (2026-12-11)

Fix agent: fix-zh-tw-ko-dec11. Applies the PROVEN Method C proof diff
(scratch `scratch-methodc-zh-tw-ko-proof-dec10/`, METHOD.md + CENSUS.md)
to the installed production copy. No proofreading of my own work here —
a FRESH independent proofreader follows; this fix round does NOT
self-certify FINAL. No commit, no push, weekly-direct untouched.

## The defect (census v1 FINAL)

- Core zh-tw (Traditional Chinese), reader ko (Korean). Published build
  rendered ALL Han in the TC face; the 6 reader-layer Han instances
  (越×4, 待×1, 補×1) must render in the KR face.
- Census TOTAL 7,525 Han occurrences = published PDF count exactly.
  CORE 7,519 occ / 817 distinct; READER 6 occ / 3 distinct.
  The sweep's 98/60 is a heuristic artifact (difflib misattributes P7
  TC article paragraphs differing editorially from zh-tw-ja) — NOT chased.
- The 6 reader Han live: 越×2 in the P7 句式 fill-in, 越×2 in the 句式
  box title/head, 待×1 + 補×1 in the '本週天氣（待補）' box title.
- KR_FORM is EMPTY — Hangul is the only reader signal.
- Faces: core TC TTC idx 3 (`_IDX` UNCHANGED — unlike zh-tw-ja, the core
  face does NOT move), reader KO TTC idx 1 (new `_KR`).

## Fix applied (proof diff, 7 files)

Applied the proof `build/` diff to the installed copy, EXCLUDING the OUT
repointing lines (scratch-only scaffolding — installed OUT was already
correct). Verified with `diff` per file: `bslib4.py` and `svglib.py`
byte-identical to proof; each `content*.py` differs from proof ONLY in
its OUT line (installed absolute `expanduser` path preserved).

- `svglib.py`: `_ko_index` + `_KR` (idx 1); `serif_kr`/`serif_kr_b`/
  `sans_kr`/`sans_kr_b` cmap rows; `Noto Serif/Sans CJK KR` families;
  `_is_han`, `LAYER_READER` U+E000 / `LAYER_CORE` U+E001; `_char_font`
  layer-aware (fail-safe falls through to TC); `_runs` consumes markers;
  `wrap()` marker-merge post-pass LAST; `Page.text` letter-spacing counts
  emitted run chars only. (This edition's `_D5_READER = "latin"`; the
  Dec 7 D2 trailing-space fix in `Page.text` is preserved — the proof
  diff was taken against the installed svglib.py that already had it.)
- `bslib4.py`: Method C section before `# ---------------- images
  ----------------` (`KR_FORM` empty, `TC_TERMS` 50, helpers,
  `seg_title`/`seg_note`/`seg_key`/`seg_prose`/etc., mirroring census.py
  v1 exactly). Wiring at THIS edition's Flow-variant choke points:
  `Flow.para` (P8 keys → `seg_key`, else `seg_prose`), `Flow.head` →
  `seg_title`, `Flow.box` (title `seg_title`, paras `seg_prose`,
  segmented BEFORE measuring), `Flow.ex` / `Flow.match_set` (body/opts/
  lefts/rights `seg_prose`, instr `mark_reader`, segmented BEFORE
  measuring), `caption` → `seg_prose`, `BSPage4.band`/`foot` (explicit
  core/reader split). No `seg_gloss` (no " · " pair glosses).
- `content12/34/56/7/8.py`: 87 direct `p.text`/`p.para` call sites
  AST-wrapped (sans → `seg_title`, serif → `seg_prose`); the one
  `family="UnifrakturMaguntia"` masthead call skipped. OUT lines NOT
  carried over (see above).

## Builds and artifacts

- Freeze baseline (core-zh-tw): **8/8 byte-identical**; shipped core
  SVGs unchanged.
- `run.py`: **TOTAL 150, rc 0, 0 warnings** (no FLOW OVERFLOW / TOO WIDE).
  Registry A2 44 / B1 74 / B2 32; by page 1:10, 2–6:18, 7:12, 8:38.
- All 8 rebuilt SVGs **byte-identical to the proof build SVGs**. Only
  p1/p2/p7 differ from published, as expected (p1: the space run; p2:
  待補; p7: 越). p3–p6/p8 byte-identical to published.
- `render.py`: FAT print PDF 13,695,757 B, sha256
  `7749b048e89f2211f7bf163bb5e0834135dfb08598ddb5fe26ef51624b980125`
  — reproduces the proof FAT reference EXACTLY.
- Slimming (established procedure: `tools/jpeg_passthrough.py` JPEG
  passthrough + A4 × 150 PPI q80, then `tools/font_dedup.py`):
  13,695,757 B → 5,315,893 B (6 images swapped: rain/monet/basketball/
  harbour/books/notes, all re-encoded at A4 placement size) →
  **1,052,277 B** final print PDF. Text byte-identical at each step
  (per-page multiset diff 0 vs FAT, all 8 pages). Print PDF is excluded
  from the commit; 1,052,277 B is just over the 1,000,000 B soft target
  and ACCEPTED as-is per the campaign rule.
- `webpdf.py`: web PDF **2,429,837 B**, 54,251 text bytes — same size as
  the proof web reference. sha256
  `083cc508e85bccb49eda8f59324dcc5978d5173649b36f546c19571532e0970b`
  (differs from the proof's `a2d19a9f…`: webpdf.py output is not
  byte-deterministic across runs — 1.5M bytes differ in compressed
  stream encoding — but the rebuild is verified content-identical:
  per-page text multisets 0 diff vs proof web, font tables identical
  incl. subset tags and object IDs, 100-DPI render diff 0.000000 on all
  8 pages vs proof web).
- text.md UNCHANGED: sha256
  `3d53924256e1562737a05c289dc27e36764204a4ec654ff9b5b0fd083ed0a1ca`
  (= published text SHA). ABSTRACT.txt unchanged
  (`963c73927dbd9820c4fc221eda273264ecb8bbaa9baca527091802dec7b17c08`).

### Final artifacts (installed)

- Print PDF `Lucerna-VOL8-zh-tw-ko.pdf`: 1,052,277 B, sha256
  `b6260cc52fc93d7559955df6a41f51c7a27227a6c52d12458e1c8631fd447894`
- Web PDF `Lucerna-VOL8-zh-tw-ko-web.pdf`: 2,429,837 B, sha256
  `083cc508e85bccb49eda8f59324dcc5978d5173649b36f546c19571532e0970b`
- text.md: 3d53924256e1562737a05c289dc27e36764204a4ec654ff9b5b0fd083ed0a1ca
  (unchanged from published)

## Gates (all re-run on the rebuilt installed artifacts, 2026-12-11)

- Freeze baseline: **8/8** byte-identical (core-zh-tw).
- Freeze diff (core → installed SVGs): added CJK 5,052 total, all
  Hangul (reader layer); added Han distinct inside added strings **216
  ⊆ census core set (817) — zero new distinct Han**; added Latin
  strings 56 (same reader-layer-Latin class as the proof: LINE, NT$,
  TPBL, IMAX, INFINITY VISION). `freeze-diff.json` identical to the
  proof's (pages equal).
- P8 extract/compare: **CLEAN**, 0 keydiffs; noted set 150/150.
  Three-way: (a) registry vs core 150/150; (b) registry vs printed keys
  150/150 (Q150 printed key '✓' by design); (c) noted set edition
  150/150, core 150/150. Registry re-dumped fresh from the installed
  dir (150; same breakdown as run.py); SVGs re-verified byte-identical
  to proof after the dump.
- Occlusion scan: **0 flags** (selftest OK; core 0, NEW vs core 0).
- Boxtitle: **0 DEFECT** (59 titles, 1,605 body lines).
- Spill sweep: **0 SPILL** (42 boxes, 212 candidates, all OBSERVE).
- Text multiset identity (PyMuPDF, per page): my print == published
  print **0 diff**; my web == published web **0 diff**; my print == my
  web **0 diff** (all 8 pages, 22,487 chars total per PDF).
- Line scan (installed SVGs vs published SVGs): **1,249/1,249 lines,
  1 mismatched line** — the EXPECTED artifact, reproduced exactly:
  p1 line 37, y=1558.2, one extra trailing space run on the P1 second
  gloss line (zero ink, line count unchanged 82/82, PDF text identical).
  Same adjudication as the proof; no fix applied. New families: Noto
  Sans CJK KR ×3, Noto Serif CJK KR ×2 elements (p2: 1 sans KR; p7:
  2 serif KR + 2 sans KR).
- Kinsoku line scan (1,249 lines): **1 flag** — p7 line y=367.9 ends
  with halfwidth '(' ("…참가 제한("). PRE-EXISTING: the line is
  byte-identical in the published SVG (same wrap, same text); the fix
  changed nothing here. Not a new finding.
- Render diffs (PyMuPDF, 100 DPI), FAT print vs published print:
  p1 0, **p2 0.003606, p7 0.002394**, p3–p6/p8 0; mean 0.000750 —
  reproduces the proof EXACTLY. Both nonzero pages are the pages
  carrying the 6 reader Han, both below the adjudicated antialiasing
  band (0.0041–0.0058).
- Slim-vs-FAT confinement: all slim-vs-FAT pixel diffs lie INSIDE
  image rects (0 differing pixels outside images on any page); p1/p6
  pixel-identical. Glyph rendering is untouched by slimming.
- My final (slim) print vs published print: p1 0, p2 0.205374,
  p3 0.136574, p4 0.119216, p5 0.109952, p6 0, p7 0.048282,
  p8 0.052993 — these are the 6 downscaled JPEGs only (see confinement
  check above), not glyph changes.
- Print-vs-web parity (my final PDFs): 0.562549 / 0.131396 / 0.085408 /
  0.076468 / 0.081538 / 0.000401 / 0.034073 / 0.038207. p1 and p6 are
  EXACTLY equal to the published build's own parity (0.562549 /
  0.000401); p2–p5/p7/p8 differ from the proof's FAT parity only
  because the print-side JPEGs are now downscaled while the web side
  is unchanged — recorded, not chased.
- `pdffonts` print AND web: **TC + KO faces only, 0 SC, 0 JP**.
  Print: NotoSerif/SansCJKtc + NotoSerif/SansCJKkr (+ Newsreader,
  DejaVu, CairoFont). Web: LucernaNotoSerif/SansCJKTC +
  LucernaNotoSerif/SansCJKKR (1 serif KR + 2 sans KR subsets).
  (One `pdffonts` grep hit "JPOULO+Newsreader" is a random subset-tag
  prefix, not a JP face — the bare-substring trap.)
- Pixel check (`pixel_check.py`, adapted from proof; 7 rows, all
  decisive — identical scores to the proof run):
  越 serif core → TC (n=12), 越 serif reader → KR (2/2),
  越 sans reader → KR (2/2), 待 sans reader → KR (1/1),
  補 sans reader → KR (1/1), 待 serif core → TC (n=2),
  補 serif core → TC (n=1). Published reads TC in every row
  (the defect). Same char 越 reads TC in core and KR in reader,
  same family.
- Eye check (my print PDF renders, p1/p5/p7 + P7 句式 close-up):
  p1 clean; p5 clean (photo slightly softer at 100-DPI preview from
  the A4 150-PPI downscale, fine at page scale); p7 clean at
  full-page scale; 句式 close-up text crisp, no clipping/overlap/
  degradation; the two fill-in 越 render in the KR face (confirmed
  at glyph scale by the pixel check). No visible degradation anywhere.

## Notes / deviations

- Web PDF SHA differs from the proof reference (see above): content
  verified identical by text (0 diff), fonts (identical tables) and
  render (0.000000 all pages). webpdf.py is not byte-deterministic;
  this is a rebuild property, not a content difference.
- `pixel_check.py` as copied from the proof writes its JSON to
  `{S}/pixel_check.json` (the PROOF scratch dir), so my run overwrote
  the proof's `pixel_check.json`. No content lost: my run's log is
  byte-identical to the proof's log (every score identical), so the
  overwritten JSON holds exactly the proof's values. My copy is saved
  in my scratch dir as well.
- Render lock: claimed 12:14:25 UTC in
  `tools/render.lock.d/owner.txt` (both lock dirs were empty, no render
  process running); memory AVAILABLE 971–1,228 MB at each render step
  (≥500 MB gate; free never reaches 500 MB, not used, caches not
  dropped). Lock released after all gates (owner.txt removed).
- Proof scratch NOT deleted, NOT modified except the `pixel_check.json`
  overwrite noted above (values identical).
- No commit, no push, weekly-direct untouched. A FRESH independent
  proofreader follows.

## Scratch contents

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-zh-tw-ko-dec11/`
— `svg-published-backup/` (published SVGs, pre-fix),
`published-baseline-shas.txt`, `core-baseline/` (freeze 8/8),
`run.log`, `render.log`, `jpeg_passthrough.log`,
`print-fat.pdf` (FAT print, proof-SHA reference),
`print-slim.pdf`, `print-dedup.pdf`, `font_dedup.log`,
`textcheck-slim.log`, `textcheck-dedup.log`, `webpdf.log`,
`web-new.pdf`, `freeze-diff.json`, `p8-extract.json`,
`p8-compare.json`, `registry.json`, `dump_reg.py`,
`three_way_check.py`, `occlusion.json`, `boxtitle/`, `spill/`,
`text-multiset.log`, `line_scan.py`, `line_scan.log`,
`kinsoku_scan.py`, `kinsoku.log`, `render-diff.log`,
`render-diff-fat.log`, `slim-image-confinement.log`,
`pixel_check.py`, `pixel_check.log`, `pixel_check.json`,
`eye-mine-p1.png`, `eye-mine-p5.png`, `eye-mine-p7.png`,
`eye-mine-p7-jushi.png`, `eye-pub-p1.png`, `eye-pub-p5.png`,
`eye-pub-p7.png`, `eye-pub-p7-jushi.png`.
