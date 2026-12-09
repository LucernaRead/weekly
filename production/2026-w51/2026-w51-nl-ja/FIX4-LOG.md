# FIX4-LOG — W51 nl-ja, R4 fix (Q105 space + P2 kinsoku reflow), 2026-12-09

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-nl-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-ja-r4-dec08/`
Basis: build 7 (R4 independent proofread NOT FINAL, 2 issues, 2026-12-09 02:12 UTC;
edition in the publish queue, NOT yet published — this fix runs BEFORE its push,
FINAL-but-unpublished branch of the correction flow; no correction commit needed).
Core: core-nl round-3 FINAL, **not touched** (all `*.py` mtimes still 2026-12-07;
freeze baseline 8/8 byte-identical, core SVGs re-hashed unchanged by the run).
No commit, no push (fix build only). A fresh proofread round (R5) follows.

## Starting SHAs verified (before any edit)

All four matched the task spec exactly. Note: the brief's "57,026 B" for text.md
is the build-6 size; the file on disk was 57,024 B with the stated SHA
`c070960b…` — SHA is authoritative, no discrepancy.

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-nl-ja.text.md` | 57,024 | `c070960bfb36aee2336ea1916e215a8fb850404231b979f87d16672b0c36ccd0` |
| `Lucerna-VOL8.pdf` (print) | 26,259,510 | `c061b29017e181fc58a35db05258a232d49bd5639a7d62ec3654107ca5e324dd` |
| `Lucerna-VOL8.web.pdf` (web) | 2,024,378 | `9b67b86fae2837c0378f953697656d84d8d02e2ab2645f0a2f3624aae9de5834` |
| `ABSTRACT.txt` | 540 | `23cecac2ed4592a5360ec0b43bffc2e6cf8215ffe40a8f852fdf4d74f276eadb` |

## Fix 1 — Q105 missing space after the ASCII colon (`content7.py:37` only)

- Change (via a Python replacement script — no hand edit):
  `wij + zullen:zullen horen` → `wij + zullen: zullen horen` (one space).
- Simulation-first (edition's own `text_w`, 13.5 pt serif, 422.5 px column):
  old line 234.9 px, new line **238.2 px** — matches R4's measurement exactly,
  no rewrap risk. The note is registry-only; the P7 stem/body wraps separately
  and is unchanged.
- Build-8 SVG dump: one node changed, same position (x=989.0, y=2238.12):
  `105. zullen — wij + zullen: zullen horen`. Neighbouring Q106/Q107 keep
  their Japanese colons. 2× crop `crop-p8-q105-fix8-2x.png` confirms visually.
- `text.md:1267` now reads `105. [B1] 文の完成 — zullen (wij + zullen: zullen horen)`.
  text.md 57,024 → **57,025 B** (+1 byte = the added space).

## Fix 2 — P2 "EN JIJ?" box kinsoku reflow (`svglib.py` `wrap()`, NO string change)

- Defect: the Japanese prompt wrapped as `…文書いて送` / `ってね。` — the last
  line started with small kana っ (U+3063). Simulation with the edition's own
  `wrap()` (20 pt sans, CW−44 = 378.5 px) reproduced it exactly before the fix.
- Fix: `wrap()` gains the kinsoku line-start rule (FIX4, `svglib.py`, edition
  copy only — core untouched). `_NO_START` = small hiragana/katakana kana,
  ー, 》/〉, closing punctuation 。、，．）」』！？. Dutch dashes (—/–) are
  deliberately NOT in the set: a leading em/en dash is normal Dutch
  punctuation (R4 adjudicated all 21 dash-start lines as non-violations).
  When the greedy break would strand a forbidden character at a line start,
  the break moves one CJK character earlier (the preceding character moves
  down with it).
- Simulation-first on the patched `wrap()` (before touching any source):
  P2 prompt → `…文書いて` / `送ってね。`, still **4 lines**; P5 prompt,
  P2 Dutch prompt, a Dutch dash continuation, and the Q105 answers line all
  **unchanged**.
- Trial run in a scratch build-copy first: `run.py` rc=0, TOTAL 150; SVG diff
  vs build 7 showed ONLY the two intended line changes on P2 and the one
  Q105 line on P8 (other 6 pages byte-identical). Only then was the same
  fix applied to the real edition dir; its SVGs match the trial byte-for-byte.
- Build-8 SVG dump: P2 lines at y=1484.73 `文書いて` and y=1513.13 `送ってね。`,
  same baselines, same 4-line count → box height unchanged
  (P2 col3 ends 1518.75, box bottom 1518.8; next box at 1618). 2× crops
  `crop-p2-enjij-fix8-2x.png` (prompt lines) and `crop-p2-enjij-box-fix8-2x.png`
  (whole box) confirm visually.
- The P5 EN JIJ? box is untouched: `p5-jongeren.svg` byte-identical to build 7;
  its prompt still ends `文書いて送ってね。` on one line (x=1461.5, y=1033.45).
- No source string changed for this fix, so `text.md` carries no Fix-2 change
  (the prompt string at text.md:247 is byte-identical).

## Kinsoku sweep (own run, R4's corrected-set script verbatim)

- Script: `kinsoku_r4.py` copied from the R4 scratch, unmodified. CANNOT_START
  includes small kana, ー, 》/〉, dashes, ellipsis, closing punctuation.
- Result: **total visual lines 1,683; raw flags 21; real violations 0.**
  The 21 raw flags are exactly R4's 21 adjudicated dash-starts (Dutch article
  continuations, P8 `— PAGINA N —` furniture, Q145–149 dash-prefixed stems) —
  same pages, same lines, same text. The っ violation is gone; no new flag
  of any kind appeared.

## Build + gates (build 8)

- `run.py`: rc=0, TOTAL **150** (A2 47 / B1 71 / B2 32; per page
  10/18/18/18/18/18/12/38; model essay 98 words); 0 FLOW OVERFLOW /
  HEAD TOO WIDE / BOX TITLE TOO WIDE. Flow end positions: P8-keys still ends
  2505/2560; P8-ex 854.5; P8 photo placed 870.5.
- `.text.md` re-exported (`export_text_fanout.py`): **57,025 B**, 150 exercises,
  registry keydiff vs core [137, 138, 150].
- `freeze.py baseline` (core rebuild): **8/8 SVGs byte-identical**, rc=0
  (core p1 hash `27735b43…`, p8 `bf19aa8e…` — identical to builds 6–7).
- `freeze.py diff --strict-cjk`: rc=1 (EXPECTED, ja-reader pattern); added CJK
  **3,303** (unchanged from build 7); added Latin **62** (unchanged).
  Adjudication re-run on the build-8 JSON (`freeze_verify8.py`,
  `freeze_words8.py`): (a) added CJK 334 distinct, **0 outside the 265-pair
  map values**; (b) added Latin 57 distinct / 62 total, **0 with no word in
  core words ∪ map**; (c') Dutch-word multiset: **0 unexplained**
  (12 changed words, all map-explained).
- `p8.py extract`: noted set **150/150**; `p8.py compare`: **CLEAN**
  (missing=[] extra_count=0 keydiff=[137, 138] — the two translation keys, expected).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired); real run
  **0 flags, 0 NEW vs core**.
- `boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** (P4 `SPEELRONDE 16: NOG ONBEKEND`
  +40.5 px — inherited from core, unchanged, non-blocking per adjudication).
- `spill_sweep.py`: **1 SPILL, 95 OBSERVE** (the inherited P2 SPILL
  `'lijnnummers IC, ICD en S.'` BELOW +7.77 px — identical in core, unchanged,
  non-blocking per adjudication). Tool rc=1 is the SPILL-present exit, as in
  builds 5–7.
- Three-way key check (`three_way8.py`, build-8 run): (a) registry vs core
  **147/150**, diffs only Q137/Q138 (translation answers) and Q150 (writing key);
  (b) registry vs printed keys **149/150**, only Q150 (registry
  `（自由課題、モデル文は下記）` vs printed `✓` — by design, same as pt-ja/en-ja).
- Key-in-article (`key_in_article8.py`, R2's script, re-run on build-8 text.md):
  **0 unexplained** (Q39–Q42 perfectum, Q46 2000−19=1981, Q59 `scoorde`
  conjugation all derived-and-verified).
- `style_check.py` (print PDF + svg/): rc=0; 8 pages; P8 min font 10.12 pt
  (floor 9.75); badges 144 total, 0 mismatches, Latin-only; paper #fbfaf6
  present; VOL.4/5 counts 0. (Fills outside the palette are photo pixels.)
- `pdf_edge_scan.py`: rc=0; **8 pages, 0 TOUCH, 0 NEAR**.
- Render (build 8): lock claimed 02:26:38Z (attempt 25; memory available
  1775 MB, gate ≥ 500 MB; holder before me: fix-nl-de-r2-dec08),
  `render.py` rc=0, print PDF renamed to `Lucerna-VOL8.pdf` 26,259,511 B,
  `webpdf.py` rc=0, web PDF 2,024,389 B, lock released 02:29:44Z (owner.txt
  only — directory intact), driver exit 0.
- Web-PDF slim (builder's method, `tools/jpeg_passthrough.py` on the web PDF):
  **swapped 0, skipped 8** — webpdf.py already embeds the images as downscaled
  JPEGs (303 px wide), and none matches a source JPEG byte-exactly, so there
  is nothing to swap (same result on the build-7 web PDF, tested first).
  Output 2,024,464 B (100.0% of input) was discarded; the shipped web PDF is
  the webpdf.py output, unchanged.
- `pdftotext` print vs web (no `-layout`, same invocation as builds 6–7):
  **55,811 B each, byte-identical** (text md5 `b3ebbc15478b7dce99ab4df849b91b75`
  both). Sorted-line diff build-7→build-8 print text shows exactly the two
  intended changes (Q105 space; P2 prompt reflow lines) and nothing else.
- P8 print-PDF last line: SVG max answer y 2551.30 (unchanged); print-PDF page 8
  last answer span `38. stembus — stembus =` yMax 1916.16 pt, footer top
  1953.2 pt — **37.1 pt clear** (R4's baseline method: ~55 pt); P8 min font
  13.5 pt SVG = 10.12 pt print (floor 9.75).
- D2 re-test PASS: no `Lucernaオランダ語` / `minimumleeftijd最低年齢` /
  `CULTUUR文化` in the print text layer; boundary strings
  (`de minimumleeftijd 最低年齢`,
  `137. ブマは12月17日の期限に間に合わない。`) present; the fixed line
  `wij + zullen: zullen horen` present, the old jammed form absent.
- FIX2 re-verification (both fixes still intact): **P8 Q62** single baseline
  y=2055.92, `62. Niet waar — 不正解：フェイエノールトは0−1で負けた`; Q63
  directly below at y=2085.58. **P5 item 3:** line 1 y=565.84
  `3. Deel je Wrapped op sociale media`; line 2 y=620.40
  `（SNSで年間まとめをシェアしよう）`. 2× crops `crop-p8-q62-fix8-2x.png`
  and `crop-p5-item3-fix8-2x.png` confirm visually. (Note: R4's
  `crop_r4.py` script lists stale crop coordinates for these two items —
  Q62 is at x=538.5, item 3 at x=1007.0, in both build 7 and build 8; the
  R4 crop PNG files themselves show the right regions, only the script's
  numbers are stale. The FIX4 crops above use the corrected coordinates.)
- 8-card visual check: P2 and P8 cards viewed in full at build 8 (the two
  changed pages) — clean, no overflow/overlap/truncation; P2 EN JIJ? box
  reflow reads naturally with room to spare; Q105 space reads correctly.
  Pages 1, 3–7 SVGs are byte-identical to build 7 — their build-7 cards stand.

## Left as-is (inherited from the core, NOT fixed — same as builds 5–7)

P2 SPILL (identical in core); P4 boxtitle OBSERVE +40.5 px; P8 short tails Q134 `所` /
Q136 `的語` / Q98 `＋目的語` / Q140 `の動詞` (same Qs as core); 5 TO-FILL items;
Q150 registry-vs-print by design; 21 dash-start lines (Dutch layer, not kinsoku
violations). See FIX-LOG.md / coordinator-adjudication-round1.md.

## New SHAs (build 8)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-nl-ja.text.md` | 57,025 | `f371d243d386f7b54012ed6b60a66c7d262b10ca6ada6d3750d8662e25b36d7f` |
| `Lucerna-VOL8.pdf` (print) | 26,259,511 | `b3907056b989e93e76e693ef148291a0ff33dac7ffd083517e2dc09613735448` |
| `Lucerna-VOL8.web.pdf` (web) | 2,024,389 | `8d262b63c27cffd431e5e4f2a4de6ebe5892cc497912f5f6aea07e229728f215` |
| `ABSTRACT.txt` | 540 | `23cecac2ed4592a5360ec0b43bffc2e6cf8215ffe40a8f852fdf4d74f276eadb` (unchanged) |

## Core untouched

Only two source files changed, both in the edition dir only:
`content7.py:37` (one space) and `svglib.py` (`wrap()` kinsoku rule + `_NO_START`).
No core-nl file was opened for editing; core-nl `*.py` mtimes are 2026-12-07.
