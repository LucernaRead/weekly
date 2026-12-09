# FIX3-LOG — W51 nl-ja, Q105 fullwidth-colon fix, 2026-12-09

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-nl-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-ja-dec08/`
Basis: build 6 (R3 independent proofread FINAL, 0 issues, 2026-12-09 01:30 UTC;
edition in the publish queue, NOT yet published — this fix runs BEFORE its push,
FINAL-but-unpublished branch of the correction flow; no correction commit needed).
Core: core-nl round-3 FINAL, **not touched** (all `*.py` mtimes still 2026-12-07;
freeze baseline 8/8 byte-identical, core SVGs re-hashed unchanged by the run).
No commit, no push (fix build only). A fresh proofread round (R4) follows.

## Defect — P8 Q105 note carries a leftover fullwidth colon in the Dutch fragment

- Coordinator-verified (same defect class nl-es R2 found): the Dutch example
  fragment `wij + zullen：zullen horen` used U+FF1A FULLWIDTH COLON where the
  fragment is entirely Dutch. Locations: `content7.py:37`, `text.md:1267`,
  `svg/p8-toets.svg` (standalone `：` text node at x=1156.2, y=2238.12).
- Fix (`content7.py:37` ONLY, via a Python replacement script — no hand edit):
  `wij + zullen：zullen horen` → `wij + zullen:zullen horen` (ASCII `:`).
- Scope guard — the other fullwidth colons are legitimate Japanese punctuation
  in the reader layer and were NOT touched:
  - `content7.py` U+FF1A count 12 → 11 (only line 37 changed; lines 39/41/53/
    55/57/67/68/81/87/120/122 are Japanese glosses/notes, unchanged).
  - `2026-w51-nl-ja.text.md` U+FF1A count 44 → 43 (only line 1267 changed).
  - `svg/p8-toets.svg` U+FF1A total 28 → 27; the standalone Dutch-fragment
    `>：<` node 1 → 0. The remaining 27 are Japanese-layer (`正解：`, `の複数形：`,
    `の現在形：`, etc.). Note: the task brief's "p8 SVG ： count must go 1→0"
    refers to that single standalone node, not the page total — recorded here
    precisely so R4 does not misread it.
  - After the fix the Q105 line renders as ONE text node
    `105. zullen — wij + zullen:zullen horen` (previously split into 3 nodes
    around the fullwidth colon); the neighbouring Q106 line keeps its Japanese
    colon (`de Eerste Kamer は単数：zal stemmen`) — see 2× crop
    `scratch-fix-nl-ja-dec08/crop-p8-q105-fix7-2x.png`.

## Build + gates (build 7)

- `run.py`: rc=0, TOTAL 150 (A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38;
  model essay 98 words); 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
  Flow end positions byte-identical to build 6 (diff of the flow lines: empty).
  P8-keys still ends 2505/2560; P8-ex 854.5; P8 photo placed 870.5.
- `.text.md` re-exported (`export_text_fanout.py`): 57,024 B (was 57,026; −2 B =
  the 3-byte fullwidth colon → 1-byte ASCII colon), 150 exercises, registry
  keydiff vs core [137, 138, 150].
- `freeze.py baseline` (core rebuild): **8/8 SVGs byte-identical**, rc=0
  (core hashes identical to build 6: p1 `27735b43…`, p8 `bf19aa8e…`).
- `freeze.py diff --strict-cjk`: rc=1 (EXPECTED, ja-reader pattern); added CJK
  **3,303** (unchanged from build 6 — the fix removes no CJK); added Latin **62**
  (build 6: 61; +1 because the ASCII colon makes the Q105 fragment count as an
  added Latin string). Adjudication re-run on the build-7 JSON
  (`freeze_verify7.py`, `freeze_words7.py`): (a) added CJK 334 distinct,
  **0 outside the 265-pair map values**; (b) added Latin 57 distinct / 62 total,
  **0 with no word in core words ∪ map**; (c') Dutch-word multiset:
  **0 unexplained**.
- `p8.py extract`: noted set **150/150**; `p8.py compare`: **CLEAN**
  (missing=[] extra_count=0 keydiff=[137, 138] — the two translation keys, expected).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired); real run
  **0 flags, 0 NEW vs core**.
- `boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** (P4 `SPEELRONDE 16: NOG ONBEKEND`
  +40.5 px — inherited from core, unchanged, non-blocking per adjudication).
- `spill_sweep.py`: **1 SPILL, 95 OBSERVE** (the inherited P2 SPILL
  `'lijnnummers IC, ICD en S.'` BELOW +7.77 px — identical in core, unchanged,
  non-blocking per adjudication). Tool rc=1 is the SPILL-present exit, as in
  builds 5–6.
- Three-way key check (`three_way_check5.py`, build-7 run): (a) registry vs core
  **147/150**, diffs only Q137/Q138 (translation answers) and Q150 (writing key);
  (b) registry vs printed keys **149/150**, only Q150 (registry
  `（自由課題、モデル文は下記）` vs printed `✓` — by design, same as pt-ja/en-ja);
  (c) key-in-article 44 checked, missing only Q59 `scoorde` (conjugation, known).
- Key-in-article (`key_in_article_r2.py`, R2's script, re-run on build-7 text.md):
  **0 unexplained** (Q39–Q42 perfectum, Q46 2000−19=1981, Q59 `scoorde`
  conjugation all derived-and-verified).
- Kinsoku sweep (own run, R2's method verbatim — `kinsoku_r2.py` copied from the
  R2 scratch, unmodified): **total visual lines 1,683; violations 0.**
  (Build 6: 1,683 lines, 0 violations — the re-render introduced none; line
  count unchanged because the one-character fix does not re-wrap any line.)
- Render (build 7): lock claimed 01:54:20Z (attempt 163; memory available
  1560 MB, gate ≥ 500 MB; holders before me: fanout-nl-pt, fix-nl-es-r2,
  fix-zh-cn-ja-r3, fix-nl-ko, fanout-nl-de, fanout-nl-zh-cn, fanout-nl-ru),
  `render.py` rc=0, print PDF renamed to `Lucerna-VOL8.pdf` 26,259,510 B,
  `webpdf.py` rc=0, web PDF 2,024,378 B, lock released 01:55:28Z, driver exit 0.
- `pdftotext` print vs web (no `-layout`, same invocation as build 6):
  **55,810 B each, byte-identical**. Sorted-line diff build-6→build-7 print text
  shows exactly ONE content change: the Q105 colon (`：` → `:`).
- P8 print-PDF last line: SVG max answer y 2551.30 (unchanged); print-PDF page 8
  last answer span `38. stembus — stembus =` baseline y=1913.48 pt, footer baseline
  y=1968.0 pt — 54.5 pt clear; P8 min font 13.5 pt SVG = 10.12 pt print (floor 9.75).
- D2 re-test PASS: no `Lucernaオランダ語` / `minimumleeftijd最低年齢` /
  `CULTUUR文化` in the print text layer; boundary strings
  (`de minimumleeftijd 最低年齢`,
  `137. ブマは12月17日の期限に間に合わない。`) present; the fixed line
  `wij + zullen:zullen horen` present in the text layer.
- Visual check: P8 card viewed in full at build 7 — clean, no overflow/overlap/
  truncation; Q105 line reads `105. zullen — wij + zullen:zullen horen`;
  photo placed; answers end clear of the footer. (Only P8 changed; pages 1–7
  SVGs are untouched by this fix — their build-6 cards stand.)

## Left as-is (inherited from the core, NOT fixed — same as builds 5–6)

P2 SPILL (identical in core); P4 boxtitle OBSERVE +40.5 px; P8 short tails Q134 `所` /
Q136 `的語` / Q98 `＋目的語` / Q140 `の動詞` (same Qs as core); 5 TO-FILL items;
Q150 registry-vs-print by design. See FIX-LOG.md / coordinator-adjudication-round1.md.

## New SHAs (build 7)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-nl-ja.text.md` | 57,024 | `c070960bfb36aee2336ea1916e215a8fb850404231b979f87d16672b0c36ccd0` |
| `Lucerna-VOL8.pdf` (print) | 26,259,510 | `c061b29017e181fc58a35db05258a232d49bd5639a7d62ec3654107ca5e324dd` |
| `Lucerna-VOL8.web.pdf` (web) | 2,024,378 | `9b67b86fae2837c0378f953697656d84d8d02e2ab2645f0a2f3624aae9de5834` |
| `ABSTRACT.txt` | 540 | `23cecac2ed4592a5360ec0b43bffc2e6cf8215ffe40a8f852fdf4d74f276eadb` (unchanged) |

## Core untouched

Only one source line changed, in the edition dir only: `content7.py:37`.
No core-nl file was opened for editing; core-nl `*.py` mtimes are 2026-12-07.
