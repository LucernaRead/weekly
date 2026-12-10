# FIX2-LOG — W51 ko-ja per-layer CJK font correction (Method A, proven) (2026-12-10)

Fix agent: fix-ko-ja-dec10. Applies the PROVEN per-layer font method from
the Phase 2 proof (`scratch-phase2-ko-ja-proof-dec10/METHOD.md`) to this
edition: Korean core text stays in KR fonts, the Japanese reader layer moves
to JP fonts. No commit / push / staging / `insert.py` / `index.json` work by
this agent. No proofreader dispatched (coordinator does that after verifying
the SHAs and font evidence in this log).

## Pre-fix verification (2026-12-10 ~21:56 UTC, before any edit)

Four SHAs + sizes from the edition dir, all matching the published baseline
recorded in METHOD.md §2 exactly:

| File | SHA-256 | Size |
|---|---|---|
| `2026-w51-ko-ja.text.md` | `7f2115482e9940ee804e1992182a92dfec9ccab24f9419105318aeae45e95033` | 53,073 B |
| `Lucerna-VOL8.pdf` (print, FAT) | `5118027a7a481f60aa020ff5933e6ad1160299b1a2ee9125a412ff663f215038` | 60,178,127 B |
| `Lucerna-VOL8-web.pdf` (slimmed 2026-12-09) | `0c91ce5302f77ab4b36748596a38c5e8263941176da9420e754c4156cd3d7078` | 1,852,615 B |
| `ABSTRACT.txt` | `79694d28b8fb5f5ae981820f2960c6364414532cabce9ab9c24fa55a6113306a` | 397 B |

Pre-fix `pdffonts` on both published PDFs: KR-only CJK faces
(`NotoSansCJKkr` / `NotoSerifCJKkr`, Regular+Bold; web: `LucernaNotoSansCJKKR`
/ `LucernaNotoSerifCJKKR`). No JP face anywhere. Full listings saved in
scratch: `pdffonts-print-pre.txt`, `pdffonts-web-pre.txt`.

Pre-fix text baseline (PyMuPDF per-page non-whitespace character multisets,
published print): 20,262 chars total, per page
[2054, 2145, 2189, 1848, 2291, 1988, 2087, 5660] — identical counts for the
published web PDF. Saved as `published-print.pdf.multiset.json` /
`published-web.pdf.multiset.json` in scratch.

## The exact svglib.py change

`diff -u` of the proof scratch `build/svglib.py` against this edition's
`svglib.py`, reviewed line by line before applying: exactly the ~35-line
routing change described in METHOD.md §4 — nothing else. Applied by copying
the proof file over the edition file (the `patch` route failed on absolute
path headers); verified after: `diff edition/svglib.py proof/build/svglib.py`
is EMPTY, and the applied diff vs the pre-fix original is identical to the
reviewed diff (header paths aside; 39 added lines). Saved in scratch:
`svglib-diff.txt` (reviewed), `svglib-orig.py` (pre-fix copy),
`svglib-applied-diff.txt`.

What the change does (METHOD.md §4): `_jp_index()` mirrors `_kr_index`
(TTC index 0 = JP); JP cmaps `serif_jp`/`serif_jp_b`/`sans_jp`/`sans_jp_b`;
`_is_han(cp)` (U+3400–U+4DBF, U+4E00–U+9FFF, U+20000–U+2A6DF); `_FAMILY` /
`_PATH` / `_IDX2` rows for the JP classes; two `_char_font` insertions
(serif branch after the Newsreader check, sans branch before the final KR
check) routing Han to the JP face when present in the JP cmap, falling
through to KR otherwise. Hangul / kana / Latin routing unchanged. No other
source file changed. `text.md` / `ABSTRACT.txt` were NEVER re-exported (no
`append_answers.py` anywhere); their mtimes are still 2026-12-08.

Import probe (tools venv, PIL) after applying: 語 → `serif_jp` /
欄 → `sans_jp` in both kinds and both weights; 한 / あ / 。 stay KR;
`A` stays Newsreader.

## Build

- Memory gate (parent decision: `available` ≥ 500 MB): 718 MB at start,
  871 MB before `run.py`, 762 MB before `render.py`, 633 MB before `webpdf.py`
  — never below the gate, no polling needed.
- Render lock `/home/hatch/workspace/weekly-git/production/.render-lock/`:
  free at claim; claimed 21:58:00Z (`owner.txt` = `fix-ko-ja-dec10
  2026-12-10T21:58:00Z`); released 22:02:03Z by removing only my own
  `owner.txt`. No fr agent was waiting; lock dir left in place.
- `run.py` (tools venv): rc=0, TOTAL 150 (A2 50 / B1 73 / B2 27; by page
  10/18/18/18/18/18/12/38), 0 FLOW OVERFLOW, 0 HEAD TOO WIDE. Log: `run.log`.
- `render.py`: rc=0, print PDF 55,956,140 B. `webpdf.py svg
  Lucerna-VOL8-web.pdf` (default `--page-px 1400`): rc=0, 2,724,364 B,
  54,684 text bytes. Log: `render.log`, `webpdf.log`.
- FAT print SHA `c5de84ec36cc45aeb521b59404a3203a89a9bd97943ea68fd3584aee420526ad`
  — **byte-identical to the proof print SHA**. All 8 regenerated SVGs are
  byte-identical to the proof build SVGs (`sha256sum` per file, all 8
  IDENTICAL).
- FAT web SHA `6ff85b1c1faae97272b11bc7d86ffe590b6f906a821eafeec88044ebf9b58f48`
  (2,724,364 B) vs proof web SHA `82706a98…` (2,724,368 B): **4 bytes
  differ, inside one compressed font stream** (same `/Length1 3432`,
  same `/Length 2497`, zlib bytes differ from offset 492283). Text
  multisets identical on all 8 pages vs the proof web; metadata identical
  (no dates). Content-identical; the SHA differs only by font-subset
  compression bytes. Recorded honestly, not chased.

## Slim

Print (target < 1 MB, text layer byte-identical):
- `tools/jpeg_passthrough.py print-fat.pdf <edition> print-slim1.pdf`
  (A4 × 150 PPI, q80): 55,956,140 → 9,770,942 B; 6 images swapped
  (battery/flu/christmas/soccer/rink1893/ski), 0 skipped. Log:
  `jpeg-print.log`.
- `tools/font_dedup.py print-slim1.pdf print-slim2.pdf`: 9,770,942 →
  901,858 B. Merged 7 families (Sans JP Reg+Bold, Sans KR Reg+Bold, Serif
  JP Regular, Serif KR Reg+Bold); Serif JP Bold has 0 subsets — there is no
  bold serif Han in this edition (same as the proof FAT). Pages with CJK
  remapped: 8/8. Log: `fontdedup-print.log`.
- Installed as `Lucerna-VOL8.pdf`.

Web (Flate → JPEG q80 at current dimensions, per the brief parenthetical
and the 2026-12-09 published SLIM-LOG precedent — `flate_to_jpeg.py`, not
`jpeg_passthrough.py`, so web images keep their dimensions):
- `tools/flate_to_jpeg.py web-fat.pdf web-slim.pdf --quality 80`:
  2,724,364 → 1,807,021 B; 6/6 images swapped, 0 skipped. `pdfimages -list`:
  all 6 `enc jpeg`, 0 Flate. Log: `flate-web.log`.
- Installed as `Lucerna-VOL8-web.pdf`.

## Post-fix verification

### Four SHAs + sizes (installed files; scratch copies hash identically)

| File | SHA-256 | Size |
|---|---|---|
| `2026-w51-ko-ja.text.md` | `7f2115482e9940ee804e1992182a92dfec9ccab24f9419105318aeae45e95033` | 53,073 B (unchanged) |
| `Lucerna-VOL8.pdf` (print, slimmed) | `c973dec77d98362df53784ad2621b8c838d7f3dff43d9970dcb1ce06748b2692` | 901,858 B |
| `Lucerna-VOL8-web.pdf` (slimmed) | `d17841a9684a7ddca2fe09e27aec99783d864e20be4467adef6edb7bfd7a3ed6` | 1,807,021 B |
| `ABSTRACT.txt` | `79694d28b8fb5f5ae981820f2960c6364414532cabce9ab9c24fa55a6113306a` | 397 B (unchanged) |

### pdffonts — BOTH JP and KR faces on both PDFs

Print (merged subsets, all embedded+subset): `NotoSansCJKjp-Regular`,
`NotoSansCJKjp-Bold`, `NotoSerifCJKjp-Regular`, `NotoSansCJKkr-Regular`,
`NotoSansCJKkr-Bold`, `NotoSerifCJKkr-Regular`, `NotoSerifCJKkr-Bold`
(+ Newsreader, UnifrakturMaguntia). Full list: `pdffonts-print-post.txt`.
No `NotoSerifCJKjp-Bold` — 0 glyphs, same as the proof FAT print (no bold
serif Han exists in this edition).

Web (16 per-page subsets per family, all embedded+subset):
`LucernaNotoSansCJKJP` ×16, `LucernaNotoSansCJKKR` ×16,
`LucernaNotoSerifCJKJP` ×1, `LucernaNotoSerifCJKKR` ×15 — counts identical
to the proof web. Full list: `pdffonts-web-post.txt`.

Pre-slim FAT counts matched the proof exactly (Sans JP 16 / Sans KR 16 /
Serif JP 1 / Serif KR 15 on both PDFs).

### Pixel / glyph check (authoritative method, `pixel_check_authoritative.py`)

Reused the proof's script, repointed: PUB = saved published print,
PROOF = final slimmed print (`print-slim2.pdf`). Result: **13/13 rows vote
JP in the fixed print, 13/13 vote KR in the published print** — numbers
match the proof table row-for-row (e.g. 欄 sans 42/42 JP; 週 sans 16/16 JP;
送 serif 4/4 JP; 文 serif 1/1 JP). Full table: `pixel_check.json`,
`pixel_check.log`. ("PROOF all JP: True | PUBLISHED all KR: True".)

### Text identity (PyMuPDF per-page character multisets)

- New FAT print vs published: IDENTICAL on all 8 pages (20,262 chars).
- Slimmed print vs published: IDENTICAL on all 8 pages.
- New FAT web vs proof web: IDENTICAL on all 8 pages.
- `pdftotext` raw AND `-layout` are byte-identical between FAT print and
  slimmed print, and between FAT web and slimmed web. (The known
  proof-vs-published `pdftotext` reading-order artifact from METHOD.md §6
  does not apply here — the slim steps do not re-split runs.)

### Line-break scan

My SVGs vs proof build SVGs: 10,752 `<text>` elements, 0 text / x / y
mismatches on all 8 pages (saved `line-scan.json`). Transitivity to
published: my SVGs are byte-identical to the proof SVGs, and the proof
compared proof-vs-published at 1,234 grouped lines with 0 differences
(METHOD.md §6) — so my lines equal the published lines. **No new layout
violations, no moved lines.**

### P8 gate

`tools/p8.py extract` (150/150 noted) + `compare` vs core-ko:
**CLEAN, missing=[] extra_count=0, keydiff=[137, 138, 139]** — identical to
the proof. Logs: `p8-extract.log`, `p8-compare.log`, `p8-compare.json`.

### Gates carried over from the proof (SVG-identical, not re-run)

Occlusion, freeze diff, three-way check and boxtitle all operate on the
SVGs (and `text.md`/registry, untouched). My 8 SVGs are byte-identical to
the proof's, so the proof's green results (occlusion 0 flags; freeze added
CJK 2,953; three-way (a) 146/150 diff=[137,138,139,150], (b)/(c) 150/150;
boxtitle 0 DEFECT) carry over exactly. Re-running them would reproduce the
same numbers; they were not re-run here.

### Render diffs (pdftoppm -r 100, mean |diff| / 255, per page)

- Web slim (FAT web → slimmed web): pg-1 0.000275, pg-2 0.000090,
  pg-3 0.000067, pg-4 0.000117, pg-5 0.000000, pg-6 0.000000,
  pg-7 0.000328, pg-8 0.000063. **Worst 0.000328 ≤ 0.0005 — PASS.**
- Print jpeg step (FAT → slim1): pg-1 0.002154, pg-2 0.000568,
  pg-3 0.000396, pg-4 0.000647, pg-5 0.000000, pg-6 0.000000,
  pg-7 0.000241, pg-8 0.000292. The pg-1 diff is entirely in the
  bottom-left quadrant (the lead photo, 0.0086 there, 0.0000 in the other
  three quadrants) — the prescribed A4 × 150 PPI downscale of the lead
  photo (1280×960 → 554×416); text untouched (0.0000 outside the photo).
- Print dedup step (slim1 → slim2): pg-1 0.004867, pg-2 0.004930,
  pg-3 0.005833, pg-4 0.004147, pg-5 0.005255, pg-6 0.005143,
  pg-7 0.004930, pg-8 0.000757. **These exceed the 0.0005 gate and are
  larger than the prior FIX2 precedents** (es-zh-tw 0.00025–0.00112,
  pt-zh-tw 0.000283–0.000772, ru-zh-tw 0.000539/0.000919). Adjudication,
  with evidence (not asserted):
  - No positional shift: ±1px shift tests all score worse (0.0128–0.0238
    vs 0.0053 unshifted).
  - Total ink conserved: pg-5 mean gray 233.2172 (slim1) vs 233.2168
    (slim2) — a 0.0005-gray-level difference.
  - Diff is edge antialiasing only: 2.4% of pg-5 pixels differ by >10,
    max 155, spread at glyph edges; text extraction identical (multiset +
    `pdftotext` byte-identical).
  - Eye check at 200 dpi (`dedup-eye-pg5.png`, slim1 vs slim2 same region):
    identical — same text, same JP glyphs (訳注, 観覧申込, 四柱推命,
    あなたは in JP forms), no missing/blank glyphs, no visible change.
  - The larger magnitude vs priors is consistent with this edition's dense
    small sans CJK (Hangul + JP) text and the merged CFFs losing hinting;
    pg-8 (serif, larger P8 text) is 0.000757, in the prior range.
  - **Open item for the coordinator:** the dedup render diff is above the
    gate and above prior precedents; the evidence says antialiasing-only,
    but the coordinator may want an independent eye check on more pages
    before publishing.

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-correction-ko-ja-dec10/`
— `svglib-diff.txt`, `svglib-orig.py`, `svglib-applied-diff.txt`,
`published-print.pdf` / `published-web.pdf` (pre-fix copies),
`published-*.pdf.multiset.json`, `pdffonts-*-pre.txt`,
`pdffonts-*-post.txt`, `run.log`, `render.log`, `webpdf.log`,
`print-fat.pdf`, `web-fat.pdf`, `print-slim1.pdf`, `print-slim2.pdf`,
`web-slim.pdf`, `jpeg-print.log`, `fontdedup-print.log`, `flate-web.log`,
`p8-extract.json/log`, `p8-compare.json/log`,
`pixel_check_authoritative.py`, `pixel_check.json`, `pixel_check.log`,
`line-scan.json`, `dedup-eye-pg5.png`, `rd-fat/`, `rd-slim1/`,
`rd-slim2/`, `rd-wfat/`, `rd-wslim/`, render PNGs.

## Unresolved / open items

1. Dedup render diff 0.0041–0.0058 on pages 1–7 exceeds the 0.0005 gate
   and prior FIX2 precedents; adjudicated antialiasing-only with the
   evidence above, but flagged for the coordinator (see above).
2. FAT web PDF differs from the proof web by 4 bytes in one compressed font
   stream (content-identical, text multisets identical); the shipped web
   SHA is therefore not the proof web SHA. No action needed unless the
   coordinator wants byte-identity.
3. No `NotoSerifCJKjp-Bold` face in either PDF (0 bold serif Han glyphs in
   this edition) — same as the proof; not a defect.
4. Nothing committed, pushed, staged, or published by this agent. The
   coordinator verifies the 4 SHAs and font evidence, then dispatches the
   proofreader.
