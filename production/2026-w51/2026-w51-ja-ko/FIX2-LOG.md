# FIX2-LOG — W51 ja-ko per-layer CJK font correction (Method A, target JP, core layer) (2026-12-11)

Fix agent: fix-ja-ko-dec10. Applies the PROVEN Method A per-layer font
method from the Phase 2 proof
(`scratch-phase2-ko-ja-proof-dec10/METHOD.md`) to this edition: the
Japanese CORE layer moves from KR faces to JP faces (TTC index 0); the
Korean reader layer (Hangul) is unaffected. Direction reversed from the
ko-* editions: here the core is the wrong layer, the reader needs no
change. No commit / push / staging / `insert.py` / `index.json` work by
this agent. No proofreader dispatched (coordinator does that after
verifying the SHAs and font evidence in this log).

## Pre-fix verification (2026-12-11 ~02:22–02:28 UTC, before any edit)

Four SHAs + sizes from the edition dir, all matching the brief's
coordinator-verified values exactly:

| File | SHA-256 | Size |
|---|---|---|
| `2026-w51-ja-ko.text.md` | `6a44fcb001a088ece9f21d379f27352896c918f4992948cb20f99b556502d979` | 57,030 B |
| `Lucerna-VOL8-JA-KO.pdf` (print, slimmed) | `fefd4f96c87431a01db9dcb24d66bf009f2eaefe76b40d06f74005b6b18164cf` | 870,814 B |
| `Lucerna-VOL8-JA-KO-web.pdf` (slimmed) | `a662f32f7ad0cdcc531871e7a259facf9af73e6ea8b999e71350db44bb40f2c2` | 2,546,898 B |
| `ABSTRACT.txt` | `4227d40a002bf4cd63afba0fc14067d03a68c8a30d2b9fb7e88e54f934509e9d` | 241 B |

Pre-fix `pdffonts` on both published PDFs: KR-only CJK faces
(`NotoSansCJKkr` / `NotoSerifCJKkr`, Regular+Bold; web:
`LucernaNotoSansCJKKR` / `LucernaNotoSerifCJKKR`). No JP face anywhere.
Full listings saved in scratch: `pdffonts-print-pre.txt`,
`pdffonts-web-pre.txt`.

Sweep count reproduced exactly: **472 / 60** (JP–KR differing-set Han in
the published web AND print PDFs, top 勝 48、公 44、漢 34) — matches the
2026-12-09 sweep report.

Pre-fix text baseline (PyMuPDF per-page non-whitespace character
multisets, published print = published web): 19,336 chars total, per page
[1972, 1989, 1877, 2055, 1790, 1849, 2302, 5502]. Saved as
`published-print.pdf.multiset.json` /
`published-web.pdf.multiset.json` in scratch. `pdftotext` baselines:
`pub-print.txt` / `pub-web.txt` (52,602 B each).

No KDCA flu-date string in this edition (0 occurrences in text.md and
content files) — no date fix needed. Published SVGs saved in scratch
(`published-svg/`, SHAs in `published-svg-shas.txt`) before the rebuild.

## Census gate (mandatory, before applying the method)

Dynamic rendered-text census (`census.py`, adapted from the proof's,
run against a scratch copy of the edition with the ORIGINAL svglib):
4,458 Han occurrences / 498 distinct chars; JP-cmap coverage complete
(0 missing in serif/sans, regular+bold, index 0); kana and Hangul
rendering unchanged by the method.

Layer attribution — two views, both recorded honestly:

1. **Naive string containment** (any rendered string holding Hangul):
   core-no-Hangul 4,137 occ; mixed bilingual strings (Hangul+kana+Han)
   213 occ; Hangul+Han strings (no kana) 108 occ. Every one of the ~89
   mixed/reader strings was inspected individually (full lists in
   `census.json`): ALL of the Han is Japanese vocabulary, names, or
   sentences quoted or glossed inside Korean explanations — e.g.
   興行収入, 減税, 給付金, 風物詩, 発着点, 政策金利, 来週,
   紅白歌合戦, 初出場, 前田真剣佑, 流星群, 言語化, 酷暑日, 敗者復活,
   利上げ, 「見に行く」, 今年の漢字, 清水寺, 日銀, 高校駅伝 — plus
   bilingual section headers (Japanese title + Korean translation on one
   line) and P8 keys (Japanese sentence + Korean grammar note). **Zero
   Korean Hanja anywhere**: Korean words are all Hangul.
2. **Sweep-method layer split** (`layer_split.py`, the sweep's own
   content-based definition: reader = CJK in content spans differing
   from EVERY same-target sibling ja-zh-cn/ja-zh-tw; core = full text
   minus reader): **reader-layer Han = 2 occurrences / 2 distinct chars
   (収 ×1, 語 ×1), 0 in the JP–KR differing set**; core-layer Han =
   4,456 occ / 498 distinct, differing **472 / 60** — exactly the sweep
   number. The Japanese terms quoted in Korean lines are shared with the
   sibling editions, so they land in CORE, not reader, by content.

Adjudication (for the coordinator): the brief's literal "reader layer
has 0 Han" does not hold under string containment (321 Han occ sit in
strings that also hold Hangul), and holds to within 2 occurrences under
the sweep's content-based split — but those 2 chars are Japanese words
with JP/KR-identical glyphs (0 differing), and there is **no Han
belonging to the reader language at all**. Method A therefore misroutes
nothing: every Han char in this edition is Japanese and its correct face
is JP. This is NOT Method C territory — Method C exists to separate
core-locale Han from reader-locale Han, and there is no reader-locale Han
here (routing the 2 reader-span chars to KR by call-site tagging would
be wrong for Japanese words, and invisible either way). METHOD.md §9
already classifies ja-ko as Method A on exactly this basis ("every Han
is core Japanese; reader has no Han to misroute"). Proceeded with Method
A on that evidence; the coordinator verifies before dispatching the
proofreader.

## The exact svglib.py change

`diff -u` of the pre-fix original (`svglib-orig.py` in scratch) against
the edition file, reviewed line by line before rendering: exactly the
~35-line routing change described in METHOD.md §4, adapted to THIS
file's structure — **not** a blind paste of the ko-edition diff. Saved in
scratch: `svglib-applied-diff.txt` (+38/−3 lines; the −3 are
`_FAMILY`/`_IDX2` line reformatting only).

Adaptation notes (this file differs from the ko editions):

- It has an `_IDX2` mapping keyed by (kind, bold, cls) used in `_pil`
  (line ~197): added JP rows
  `("serif", False/True, "serif_jp")` and
  `("sans", False/True, "sans_jp")` from `_JP` (TTC index 0), so `_pil`
  resolves the JP classes to TTC index 0. No change to `_pil` itself.
- `_jp_index()` mirrors `_kr_index` (face name ending "JP");
  `_JP = {p: _jp_index(p) ...}` mirrors `_IDX`.
- JP cmaps `serif_jp` / `serif_jp_b` / `sans_jp` / `sans_jp_b`
  (TTC index 0); `_is_han(cp)` (U+3400–U+4DBF, U+4E00–U+9FFF,
  U+20000–U+2A6DF); `_FAMILY` entries `"Noto Serif CJK JP"` /
  `"Noto Sans CJK JP"`; `_PATH` rows for both kinds × bold × JP classes.
- Two `_char_font` insertions: serif branch after the Newsreader check,
  sans branch before the final KR CJK check (after the fix2-quote and D5
  reader routing, which Han never matches):
  `if _is_han(cp) and cp in _CMAP["serif_jp_b" if bold else "serif_jp"]: return "serif_jp"`
  (and the `sans_jp` analogue). Fall-through to KR, then DejaVu, if a Han
  char is missing from the JP cmap. Hangul / kana / Latin routing
  unchanged. No other source file changed. `text.md` / `ABSTRACT.txt`
  were NEVER re-exported (no `append_answers.py` anywhere); their SHAs
  are unchanged (see post-fix table).

Import probe (tools venv, PIL) after applying: 語 / 欄 / 勝 / 漢 / 公 /
分 / 週 / 文 → `serif_jp` / `sans_jp` in both kinds and both weights,
width 28.0 at 28pt (= 1em, same as KR); 한 / あ / 。 stay KR/serif/sans
as before; `A` stays Newsreader; fix2 quote “ in sans still routes to
`news`. (`。` in sans → `sans` is the original behavior, unchanged —
it is not Han.)

## Build

- Memory gate (parent decision: `available` ≥ 500 MB): 998 MB at start,
  999 MB before `run.py`, 965 MB after, 838 MB before `render.py`,
  824 MB after, 847 MB after `webpdf.py` — never below the gate, no
  polling needed.
- Render lock `/home/hatch/workspace/weekly-git/production/.render-lock/`:
  free at claim; claimed 02:32:00Z (`owner.txt` = `fix-ja-ko-dec10
  2026-12-11T02:32:00Z`); released 02:33:24Z by removing only my own
  `owner.txt` (lock dir left in place). No fr agent was waiting.
- `run.py` (tools venv): rc=0, TOTAL 150 (A2 48 / B1 75 / B2 27; by page
  10/18/18/18/18/18/12/38), 0 FLOW OVERFLOW, 0 HEAD TOO WIDE. Log:
  `run.log`.
- `render.py`: rc=0, FAT print PDF 10,611,935 B. Log: `render.log`.
- `webpdf.py svg Lucerna-VOL8-JA-KO-web.pdf` (default `--page-px 1400`):
  rc=0, FAT web 2,403,774 B, 52,601 text bytes; log mentions
  `LucernaNotoSerifCJKJP-Bold`. Log: `webpdf.log`.
- FAT print SHA `95c248dda32cf6b7b09af24af43075baff851de45909df70fb67df43c1fa7285`
  (10,611,935 B); FAT web SHA
  `d92c69cc4a84b679dad020864df977a84345f06e4c76f0858d9fb7424eb7ca0a`
  (2,403,774 B). Saved in scratch as `print-fat.pdf` / `web-fat.pdf`.

## Slim

Print (target < 1 MB, text layer byte-identical):
- `tools/jpeg_passthrough.py print-fat.pdf <edition> print-slim1.pdf`
  (A4 × 150 PPI, q80): 10,611,935 → 5,435,332 B. Log:
  `jpeg-print.log`.
- `tools/font_dedup.py print-slim1.pdf print-slim2.pdf`: 5,435,332 →
  879,594 B. Merged 8 families (Sans JP Reg+Bold, Sans KR Reg+Bold,
  Serif JP Reg+Bold, Serif KR Reg+Bold); pages with CJK remapped: 8/8.
  Log: `fontdedup-print.log`.
- Installed as `Lucerna-VOL8-JA-KO.pdf`.

Web (Flate → JPEG q80 at current dimensions — `flate_to_jpeg.py`, so web
images keep their dimensions):
- `tools/flate_to_jpeg.py web-fat.pdf web-slim.pdf --quality 80`:
  2,403,774 → 1,563,932 B; 4/4 images swapped, 0 skipped.
  `pdfimages -list`: all 4 `enc jpeg`, 0 Flate. Log: `flate-web.log`.
- Installed as `Lucerna-VOL8-JA-KO-web.pdf`.

## Post-fix verification

### Four SHAs + sizes (installed files; scratch copies hash identically)

| File | SHA-256 | Size |
|---|---|---|
| `2026-w51-ja-ko.text.md` | `6a44fcb001a088ece9f21d379f27352896c918f4992948cb20f99b556502d979` | 57,030 B (unchanged) |
| `Lucerna-VOL8-JA-KO.pdf` (print, slimmed) | `3575f788912a4dd7d878933b593c926aaac64725bbacb3b2bc2939a35647ee4b` | 879,594 B |
| `Lucerna-VOL8-JA-KO-web.pdf` (slimmed) | `04dd39b94a08dac1e00ed6744b6013bf0f06ffe2285adfbf7635ceb819e8a75b` | 1,563,932 B |
| `ABSTRACT.txt` | `4227d40a002bf4cd63afba0fc14067d03a68c8a30d2b9fb7e88e54f934509e9d` | 241 B (unchanged) |

### pdffonts — BOTH JP and KR faces on both PDFs, 0 SC, 0 TC

Print FAT: Sans JP 16 / Sans KR 16 / Serif JP 15 / Serif KR 15 subsets.
Print slimmed (merged, all embedded+subset): `NotoSansCJKjp-Regular`,
`NotoSansCJKjp-Bold`, `NotoSerifCJKjp-Regular`,
`NotoSerifCJKjp-Bold`, `NotoSansCJKkr-Regular`,
`NotoSansCJKkr-Bold`, `NotoSerifCJKkr-Regular`,
`NotoSerifCJKkr-Bold` (+ Newsreader, UnifrakturMaguntia). Full lists:
`pdffonts-print-fat.txt`, `pdffonts-print-post.txt`.
Web (both FAT and slimmed): `LucernaNotoSansCJKJP` ×16,
`LucernaNotoSansCJKKR` ×16, `LucernaNotoSerifCJKJP` ×15,
`LucernaNotoSerifCJKKR` ×15. Full lists: `pdffonts-web-fat.txt`,
`pdffonts-web-post.txt`.

### Pixel / glyph check (authoritative method, `pixel_check_authoritative.py`)

Adapted from the proof's script (PUB = published print, PROOF = final
slimmed print; 13 rows: 勝/公/漢/分/都/校/連/送/週/文 serif,
週/者 sans, 習 sans bold). Result: **13/13 rows vote JP in the fixed
print, 13/13 vote KR in the published print**. Full table:
`pixel_check.json`, `pixel_check.log`. One correction during target
selection, recorded honestly: 文 sans was first included but votes an
exact tie (JP == KR = 1,374,366) — 文 is identical JP vs KR in the Sans
face (METHOD.md §7 warned it differs Serif-only), so it is not a valid
target and was replaced with 者 sans (5/5 JP). Proof rows e.g. 勝 serif
43/43 JP, 漢 serif 31/31 JP, 週 sans 12/12 JP, 習 sans bold 6/6 JP.

### Text identity (PyMuPDF per-page character multisets)

- New FAT print vs published: IDENTICAL on all 8 pages (19,336 chars).
- Slimmed print (slim1 and slim2) vs published: IDENTICAL on all 8 pages.
- New FAT web vs published web: IDENTICAL on all 8 pages.
- Slimmed web vs published web: IDENTICAL on all 8 pages.
- `pdftotext` is byte-identical between FAT print and slimmed print, and
  between FAT web and slimmed web (slim steps do not re-split runs). The
  published-vs-FAT `pdftotext` difference (52,602 vs 52,601 B) is the
  known reading-order artifact from run-splitting (METHOD.md §6): the P1
  masthead strap `毎週、日本語で　매주　日本人が読んでいる日本語を読む`
  clusters differently across lines; multiset identical, no content change.

### Line-break scan

New SVGs vs published SVGs (`line_scan.py`, grouped lines):
**1,171 lines both sides, 0 text differences, 0 y differences, 0
line-start x differences** — zero layout shifts. Element count grew
6,076 → 9,544 (run splits, expected and harmless). Saved:
`line-scan.json`.

### P8 gate

`tools/p8.py extract` (150/150 noted) + `compare` vs core-ja:
**CLEAN, missing=[] extra_count=0, keydiff=[137, 138, 139, 140]** —
identical to the pre-fix published SVG's compare (re-run in scratch:
`p8-compare-published.log`) and to the expected value recorded in
FIX-LOG.md ("keydiff [137, 138, 139, 140], E stems, expected"). Logs:
`p8-extract.log`, `p8-compare.log`, `p8-compare.json`.

### Render diffs (pdftoppm -r 100, mean |diff| / 255, per page)

- Web slim (FAT web → slimmed web): pg-1 0.000311, pg-2 0.000000,
  pg-3 0.000106, pg-4 0.000000, pg-5 0.000048, pg-6 0.000000,
  pg-7 0.000000, pg-8 0.000124. **Worst 0.000311 ≤ 0.0005 — PASS.**
- Print jpeg step (FAT → slim1): pg-1 0.002730, pg-2 0.000000,
  pg-3 0.000735, pg-4 0.000000, pg-5 0.000368, pg-6 0.000000,
  pg-7 0.000000, pg-8 0.001034. All of it is photo-only: pg-1 diff is
  entirely in the bottom-left quadrant (the lead photo, 0.0109 there,
  0.0000 in the other three quadrants); pg-3 entirely top-right, pg-8
  entirely top-right — the prescribed A4 × 150 PPI downscale of photos;
  text untouched (0.0000 outside the photos).
- Print dedup step (slim1 → slim2): pg-1 0.005030, pg-2 0.005229,
  pg-3 0.004932, pg-4 0.005470, pg-5 0.004422, pg-6 0.004902,
  pg-7 0.005741, pg-8 0.000903. **These exceed the 0.0005 gate** (same
  magnitude as ko-ja FIX2's 0.0041–0.0058). Adjudication, with evidence
  (not asserted):
  - No positional shift: ±1px shift tests all score worse (pg-5:
    0.0096–0.0171 vs 0.0044 unshifted; pg-1: 0.0133–0.0220 vs 0.0050).
  - Total ink conserved: pg-5 mean gray 231.5014 (slim1) vs 231.5013
    (slim2); pg-1 225.9328 vs 225.9329.
  - Diff is edge antialiasing only: 1.99% (pg-5) / 2.32% (pg-1) of pixels
    differ by >10, max 156, spread at glyph edges; text extraction
    identical (multiset + `pdftotext` byte-identical FAT vs slim2).
  - Eye check at 200 dpi (`eye-slim1-5.png` vs `eye-slim2-5.png`, pg 5):
    identical — same text, same JP glyphs (優勝賞金, 決勝, 記録づくめ,
    前田真剣佑, 興収), no missing/blank glyphs, no visible change.
  - Magnitude consistent with ko-ja FIX2 (dense small sans CJK text,
    merged CFFs losing hinting); pg-8 (serif, larger P8 text) is 0.000903.
  - **Open item for the coordinator:** the dedup render diff is above the
    gate; the evidence says antialiasing-only, but the coordinator may
    want an independent eye check on more pages before publishing.

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-correction-ja-ko-dec10/`
— `svglib-diff.txt` (reviewed), `svglib-orig.py` (pre-fix copy),
`svglib-applied-diff.txt`, `published-print.pdf` / `published-web.pdf`
(pre-fix copies), `published-*.pdf.multiset.json`, `pdffonts-*-pre.txt`,
`pdffonts-*-fat.txt`, `pdffonts-*-post.txt`, `pub-print.txt` /
`pub-web.txt` / `fat-print.txt` / `fat-web.txt`, `published-svg/` +
`published-svg-shas.txt`, `census.py` / `census.json`,
`layer_split.py` / `layer_split.json`, `line_scan.py` /
`line-scan.json`, `run.log`, `render.log`, `webpdf.log`,
`print-fat.pdf`, `web-fat.pdf`, `print-slim1.pdf`, `print-slim2.pdf`,
`web-slim.pdf`, `jpeg-print.log`, `fontdedup-print.log`,
`flate-web.log`, `p8-extract.json/log`, `p8-compare.json/log`,
`p8-compare-published.json/log`,
`pixel_check_authoritative.py`, `pixel_check.json`,
`pixel_check.log`, `eye-slim1-5.png`, `eye-slim2-5.png`,
`rd-fat/`, `rd-slim1/`, `rd-slim2/`, `rd-wfat/`, `rd-wslim/`,
render PNGs.

## Unresolved / open items

1. Dedup render diff 0.0044–0.0057 on pages 1–7 exceeds the 0.0005 gate
   (same range as ko-ja FIX2); adjudicated antialiasing-only with the
   evidence above, but flagged for the coordinator (see above).
2. Census-gate adjudication: see "Census gate" — reader layer holds 2 Han
   occurrences by the sweep's content-based split (収, 語 — Japanese
   words, 0 differing), 321 by naive string containment (all Japanese
   terms quoted in Korean lines); zero Korean Hanja; Method A misroutes
   nothing. Coordinator to confirm the adjudication.
3. Pre-existing TO-FILL on p5 (M-1 winner, Dec 20 — visible in the
   pg-5 eye-check renders: "TO-FILL：12月20日（日）の決勝の後に…"):
   part of the known 609-TO-FILL campaign, not touched by this fix.
4. Nothing committed, pushed, staged, or published by this agent. The
   coordinator verifies the 4 SHAs and font evidence, then dispatches the
   proofreader.
