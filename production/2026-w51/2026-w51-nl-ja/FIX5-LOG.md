# FIX5-LOG — W51 nl-ja, Marquês sweep (one word, in-map), 2026-12-09

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-nl-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-ja-marques-dec08/`
Basis: build 8 (FIX4 build; R4 NOT FINAL, 2 issues, both fixed in FIX4).
Core: core-nl round-3 FINAL, **not touched** (core-nl `content34.py:126` still
reads `Marquês`; all core-nl `*.py` mtimes still 2026-12-07; freeze baseline
8/8 byte-identical, core SVGs re-hashed unchanged by the run).
No commit, no push (fix build only). A fresh proofread round (R5) follows.

## Starting SHAs verified (before any edit)

All four matched the task spec exactly.

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-nl-ja.text.md` | 57,025 | `f371d243d386f7b54012ed6b60a66c7d262b10ca6ada6d3750d8662e25b36d7f` |
| `Lucerna-VOL8.pdf` (print) | 26,259,511 | `b3907056b989e93e76e693ef148291a0ff33dac7ffd083517e2dc09613735448` |
| `Lucerna-VOL8.web.pdf` (web) | 2,024,389 | `8d262b63c27cffd431e5e4f2a4de6ebe5892cc497912f5f6aea07e229728f215` |
| `ABSTRACT.txt` | 540 | `23cecac2ed4592a5360ec0b43bffc2e6cf8215ffe40a8f852fdf4d74f276eadb` |

## Fix — one word (`content34.py:126` only)

- Change (via a Python replacement script — no hand edit; the script refuses
  unless `Marquês` occurs exactly once in `content34.py` and nowhere else
  in the edition's `*.py`): `José Marquês` → `José Marques` (circumflex
  dropped from the surname). The P4 darts paragraph now reads
  "… en Michael van Gerwen tegen José Marques (vrijdag 18 december,
  avondsessie)."
- Evidence (parent-verified independently): the player is José Marques —
  Sportradar, the official draw coverage (eventmasters), livescore,
  Wikipedia's 2027 PDC draw table, freetips, bazeonline and dartsreport,
  all "Van Gerwen vs José Marques, Fri 18 Dec evening". The core-nl text
  is a genuine misspelling of a real person's surname. Fix IN-MAP in this
  edition only, core untouched.
- Simulation-first (edition's own `wrap()`/`text_w`, 24 pt serif, CW=422.5):
  ê and e measure identically (12.14 px each), full-paragraph width
  unchanged (5,109.0 px both); 14 lines both, identical breaks, only line 13
  differs (`tegen José Marques (vrijdag 18`). No rewrap risk.
- Trial run in a scratch build-copy first: `run.py` rc=0, TOTAL 150; SVG diff
  vs build 8 showed ONLY `p4-sport.svg` differing, and inside it exactly
  one text node (`tegen José Marquês (vrijdag 18` →
  `tegen José Marques (vrijdag 18`). Only then was the same fix applied to
  the real edition dir; its SVGs match the trial byte-for-byte.
- Build-9 SVG dump: P4 line at x=989.0, y=661.76
  `tegen José Marques (vrijdag 18`; the paragraph keeps its 14 lines.
  2× crops `crop-p4-darts-fix9-2x.png` (the Marques line) and
  `crop-p4-darts-full-fix9-2x.png` (whole paragraph) confirm visually;
  the slimmed-web-PDF P4 page render `web9-flate-p4.png` confirms the same
  line in the shipped web PDF.
- `text.md:479` now reads `… en Michael van Gerwen tegen José Marques
  (vrijdag 18 december, avondsessie).` text.md 57,025 → **57,024 B**
  (−1 byte: ê is 2 bytes UTF-8, e is 1).

## FIX4 re-verification (both fixes still intact — verified, not assumed)

- **(1) Q105 spaced colon:** `content7.py:37` still
  `wij + zullen: zullen horen`; `text.md:1267` still
  `105. [B1] 文の完成 — zullen (wij + zullen: zullen horen)`; P8 SVG node
  unchanged (x=989.0, y=2238.12). 2× crop `crop-p8-q105-fix9-2x.png`
  confirms visually.
- **(2) P2 EN JIJ? kinsoku reflow:** edition-local `svglib.py` still carries
  the FIX4 `wrap()` patch (`_NO_START` at lines 204–240); P2 SVG lines still
  `文書いて` (y=1484.73) / `送ってね。` (y=1513.13), same baselines, still
  4 lines, box height unchanged. 2× crop `crop-p2-enjij-fix9-2x.png`
  confirms visually. No hand-edit of any SVG was needed or done.

## Build + gates (build 9)

- `run.py`: rc=0, TOTAL **150** (A2 47 / B1 71 / B2 32; per page
  10/18/18/18/18/18/12/38; model essay 98 words); 0 FLOW OVERFLOW /
  HEAD TOO WIDE / BOX TITLE TOO WIDE.
- `.text.md` re-exported (`export_text_fanout.py`): **57,024 B**, 150 exercises,
  registry keydiff vs core [137, 138, 150] (unchanged).
- `freeze.py baseline` (core rebuild): **8/8 SVGs byte-identical**, rc=0
  (core p1 hash `27735b43…`, p8 `bf19aa8e…` — identical to builds 6–8).
- `freeze.py diff --strict-cjk`: rc=1 (EXPECTED, ja-reader pattern); added CJK
  **3,303** (unchanged from build 8); added Latin **63** (was 62 — the +1 is
  exactly the changed line `tegen José Marques (vrijdag 18`, now differing
  from the core line; P4 added Latin 3, was 2).
  Adjudication re-run on the build-9 JSON (`freeze_verify9.py`,
  `freeze_words9.py`): (a) added CJK 334 distinct, **0 outside the 265-pair
  map values**; (b) added Latin 58 distinct / 63 total, **0 with no word in
  core words ∪ map**; (c') Dutch-word multiset: **15 changed words** (was 12)
  — the 3 new ones are all this fix: `Marqu` 1→0, `Marques` 0→1, `s` 4→3
  (the regex tokenises `Marquês` as `Marqu`+`s`, `Marques` as one token;
  token total 6,009→6,008 for the same reason). The script's "UNEXPLAINED 2"
  is just `Marqu`/`Marques` — the parent-ordered spelling correction itself,
  not a defect. All other 13 changed words are map-explained, as in build 8.
  (c) removed-strings list gains exactly one entry, the core line
  `tegen José Marquês (vrijdag 18` — the wrap fragment this fix removes.
- `p8.py extract`: noted set **150/150**; `p8.py compare`: **CLEAN**
  (missing=[] extra_count=0 keydiff=[137, 138] — the two translation keys, expected).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired); real run
  **0 flags, 0 NEW vs core**.
- `boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** (P4 `SPEELRONDE 16: NOG ONBEKEND`
  +40.5 px — inherited from core, unchanged, non-blocking per adjudication).
- `spill_sweep.py`: **1 SPILL, 95 OBSERVE** (the inherited P2 SPILL
  `'lijnnummers IC, ICD en S.'` BELOW +7.77 px — identical in core, unchanged,
  non-blocking per adjudication). Tool rc=1 is the SPILL-present exit, as in
  builds 5–8.
- Three-way key check (`three_way9.py`, build-9 run): (a) registry vs core
  **147/150**, diffs only Q137/Q138 (translation answers) and Q150 (writing key);
  (b) registry vs printed keys **149/150**, only Q150 (registry
  `（自由課題、モデル文は下記）` vs printed `✓` — by design, same as pt-ja/en-ja).
- Key-in-article (`key_in_article9.py`, re-run on build-9 text.md):
  **0 unexplained** (Q39–Q42 perfectum, Q46 2000−19=1981, Q59 `scoorde`
  conjugation all derived-and-verified).
- `style_check.py` (print PDF + svg/): rc=0; 8 pages; P8 min font 10.12 pt
  (floor 9.75); badges 144 total, 0 mismatches, Latin-only; paper #fbfaf6
  present; VOL.4/5 counts 0. (Fills outside the palette are photo pixels.)
- `pdf_edge_scan.py`: rc=0; **8 pages, 0 TOUCH, 0 NEAR**.
- Render (build 9): lock claimed 02:53:59Z (attempt 73; memory available
  1419 MB, gate ≥ 500 MB; holders before me in the queue: fix-nl-en-marques,
  fix-nl-de-r3, fix-nl-ru-marques, fix-nl-pt-marques),
  `render.py` rc=0, print PDF renamed to `Lucerna-VOL8.pdf` 26,259,458 B,
  `webpdf.py` rc=0, web PDF (pre-slim) 2,024,331 B, lock released 02:56:20Z
  (owner.txt only — directory intact), driver exit 0.
- Web-PDF slim — **FIX4's claim corrected by direct measurement.** FIX4
  reported jpeg_passthrough swapped 0 "because webpdf.py already embeds
  downscaled JPEGs". Per-image inspection of the build-9 web PDF (PyMuPDF,
  each image XObject's /Filter): all **8/8 images are FlateDecode**
  (0 DCTDecode; the 104 raw `/FlateDecode` hits in the file are the 8 image
  streams plus content streams). webpdf.py does downscale the photos
  (303 px wide, two at 626 px) but embeds them as Flate-encoded raw pixels,
  not JPEG — which is exactly why jpeg_passthrough finds nothing to swap
  (it needs byte-exact source-JPEG matches; swapped 0 again on build 9).
  Per the task, `tools/flate_to_jpeg.py` q80 was applied instead:
  **swapped 8/8, skipped 0**, same pixel dimensions, output **897,750 B
  (44.3% of the 2,024,331 B webpdf.py output)**. The slimmed web PDF is the
  shipped one; the webpdf.py output SHA is recorded below as the
  intermediate. (Print PDF images are likewise Flate — print is untouched,
  as always; only the web PDF is slimmed.)
- `pdftotext` print vs web (final slimmed web PDF): **55,810 B each,
  byte-identical** (text md5 `c24fbc6eb198b5f37fd1f01ac1782417` both).
  Sorted-line diff build-8→build-9 print text shows exactly the one
  intended change (the Marques line) and nothing else. The slimmed web PDF
  was also rendered (P1 + P4 at 100 dpi, `web9-flate-p1.png` /
  `web9-flate-p4.png`): 8 pages, all 8 photos intact, P4 darts line reads
  correctly.
- P8 print-PDF last line: SVG max numbered-answer y 2551.30 (unchanged);
  print-PDF page 8 last answer span `38. stembus — stembus =` yMax 1916.16 pt,
  footer top 1953.2 pt — **37.1 pt clear** (same as build 8); P8 min font
  13.5 pt SVG = 10.12 pt print (floor 9.75).
- D2 re-test PASS: no `Lucernaオランダ語` / `minimumleeftijd最低年齢` /
  `CULTUUR文化` in the print text layer; boundary strings
  (`de minimumleeftijd 最低年齢`,
  `137. ブマは12月17日の期限に間に合わない。`,
  `wij + zullen: zullen horen`) present; the fixed line `José Marques`
  present, `Marquês` absent.
- `Marquês` count after re-render: text.md **0**, P4 SVG **0**, all 8 SVGs
  **0**, print text layer **0**, web text layer **0**. `Marques` appears
  exactly once in each: text.md:479, P4 SVG line y=661.76, both PDF text
  layers (the darts line).

## Kinsoku sweep (own run, R4's corrected-set script verbatim)

- Script: `kinsoku_r4.py` copied from the R4 scratch, unmodified. CANNOT_START
  includes small kana, ー, 》/〉, dashes, ellipsis, closing punctuation.
- Result: **total visual lines 1,683; raw flags 21; real violations 0.**
  The 21 raw flags are exactly R4's/FIX4's 21 adjudicated dash-starts (Dutch
  article continuations, P8 `— PAGINA N —` furniture, Q145–149 dash-prefixed
  stems) — same pages, same lines, same text. No new flag of any kind.

## Left as-is (inherited from the core, NOT fixed — same as builds 5–8)

P2 SPILL (identical in core); P4 boxtitle OBSERVE +40.5 px; P8 short tails Q134 `所` /
Q136 `的語` / Q98 `＋目的語` / Q140 `の動詞` (same Qs as core); 5 TO-FILL items;
Q150 registry-vs-print by design; 21 dash-start lines (Dutch layer, not kinsoku
violations). See FIX-LOG.md / coordinator-adjudication-round1.md.

## New SHAs (build 9)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-nl-ja.text.md` | 57,024 | `9e2c3e73bebc1caee112d0ec274391229a275865a9533499ecee9fed864da86e` |
| `Lucerna-VOL8.pdf` (print) | 26,259,458 | `348705096e7c5130f06dda39b6c3b8c4fea85fe7ac06054f8c51a0d226dbd26e` |
| `Lucerna-VOL8.web.pdf` (web, flate-slimmed, shipped) | 897,750 | `01fe8e72f5367a60b5e345efc8490e741588eaf777b5195870ad0fac873dafe3` |
| `ABSTRACT.txt` | 540 | `23cecac2ed4592a5360ec0b43bffc2e6cf8215ffe40a8f852fdf4d74f276eadb` (unchanged) |

Web PDF intermediate (webpdf.py output, before flate_to_jpeg — not shipped):
2,024,331 B, sha256 `2eb05bebe08770897527fed7c17443a462211b104faa070f87c814e4b734cd2b`.

## Core untouched

Only one source file changed, in the edition dir only:
`content34.py:126` (one word). No core-nl file was opened for editing;
core-nl `*.py` mtimes are 2026-12-07, and core-nl still reads `Marquês`.
