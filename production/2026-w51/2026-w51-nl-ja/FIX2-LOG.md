# FIX2-LOG — W51 nl-ja, round-2 fix (kinsoku × 2), 2026-12-09

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-nl-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-ja-r2-dec08/`
Basis: build 5 (R2 proofread `proofread-round2-independent.md`, verdict NOT FINAL — 2 kinsoku issues).
Core: core-nl round-3 FINAL, **not touched** (only `content34.py` + `content56.py` in the
edition dir changed; core-nl `*.py` mtimes still 2026-12-07; current core SVG hashes
match the freeze-baseline run exactly — see §"Core untouched").
No commit, no push (fix build only).

## Defect 1 — P8 Q62 answer note starts its continuation line with 、 (fan-out-introduced)

- R2 location: `svg/p8-toets.svg`, Q62 note, col 2, baselines y=2055.92 / y=2071.58;
  line 2 began `、勝ったのではない`.
- Fact check (before fixing): P4 article — "Feyenoord verloor verrassend met 1–0 bij
  hekkensluiter Willem II." Feyenoord lost 0–1 away at Willem II, so the R2 suggestion
  is factually correct. The "not won" is already carried by `Niet waar` + "lost 0–1".
- Fix (`content34.py`, the Q62 registry note — the only place the note string lives):
  `不正解：フェイエノールトは0−1で負けたのであって、勝ったのではない`
  → `不正解：フェイエノールトは0−1で負けた`
- Simulation-first (edition's own `wrap()`, 13.5 pt / 422.5 px): old wraps to 2 lines
  (line 1 416.8 px, line 2 `、勝ったのではない`); new wraps to **1 line, 349.5 px**.
- Build-6 SVG dump: `62. Niet waar — 不正解：フェイエノールトは0−1で負けた` on one
  baseline y=2055.92; Q63 directly below at y=2085.58 (the core's Q63 position).
  2× crop `scratch-fix-nl-ja-r2-dec08/crop-p8-q62-fix6-2x.png` confirms visually.

## Defect 2 — P5 "ZO DOE JE MEE" item 3 line ends with （ (inherited-pattern wrap, fixed in-map)

- R2 location: `svg/p5-jongeren.svg`, P5 col 3, baseline y=565.84; line 1 ended
  `…op sociale media（`, line 2 began `SNS…`. Per coordinator decision this is fixed
  IN-MAP (kinsoku is a parent-mandated defect class; visible Japanese typography),
  core-nl untouched. The wrap point is fixed by the shared Dutch stem, which cannot
  change — so the fix re-flows the edition's own gloss, not the stem.
- Simulation-first (edition's own `wrap()`, 21 pt / 386.5 px inner width). Tried and
  rejected:
  - Shortening the gloss (`（SNSでシェアしよう）`, `（SNSで年間まとめをシェア）`):
    line 1 still ends with （ — stem+（ is 367.8 px and the next token never fits in
    the remaining 18.7 px.
  - Shrinking item 3 to 20 pt: line 1 still ends with （ (`SNS` token still misses
    the line: 350.4 px + SNS > 386.5 px).
  - Accepted: split item 3 into two box paras — stem alone on line 1 (346.8 px),
    whole parenthetical `（SNSで年間まとめをシェアしよう）` on line 2 (356.7 px, 1 line).
    Line-start （ is explicitly not a violation (R2).
- Fix (`content56.py`, ZO DOE JE MEE box):
  `("3. Deel je Wrapped op sociale media（SNSで年間まとめをシェアしよう）", …)`
  → two paras:
  `("3. Deel je Wrapped op sociale media", "serif", False, INK, 21, 1.36),`
  `("（SNSで年間まとめをシェアしよう）", "serif", False, INK, 21, 1.36),`
- Cost: box grows exactly one line (+26.0 px; P5-main flow 902 → 928, bottom 1560 —
  632 px headroom). Box rect y=270.48 h=483.6 (bottom 754.1); gloss box follows at
  y=766.08 (12 px gap, as designed); no overlap.
- Build-6 SVG dump: line 1 `3. Deel je Wrapped op sociale media` y=565.84;
  line 2 `（SNSで年間まとめをシェアしよう）` y=620.40. 2× crops
  `scratch-fix-nl-ja-r2-dec08/crop-p5-item3-fix6-2x.png` (+ whole-box
  `crop-p5-box-fix6-2x.png`) confirm visually; full P5 card viewed clean.

## Kinsoku sweep (own run, R2's method verbatim)

- Script: `scratch-fix-nl-ja-r2-dec08/kinsoku_r2.py` (copied from R2's scratch,
  unmodified) — every `<text>` node grouped by (page, column, rounded baseline y);
  columns by the real starts 88.0 / 538.5 / 989.0 / 1439.5; flags any line starting
  with a closing punctuation (。、，, etc.) or ending with an opening bracket
  (（ ([ { 「『 etc.). Short kana/kanji tails are not violations; line-start （ is not.
- Result: **total visual lines 1,683; violations 0.** (Build 5: 1,684 lines, 2 violations.)
  The line count drops by 1 because Q62 went from 2 lines to 1; P5 item 3 stays 2 lines.

## Build + gates (build 6)

- `run.py`: rc=0, TOTAL 150 (A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38;
  model essay 98 words); 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
  P5-main 928, P6-main 1534, P8-ex 854.5, P8 photo placed 870.5, P8-keys 2505
  (bottom 2560). Note: P8-keys still ends 2505 — the 15.66 px saved by Q62 is
  absorbed inside P8 col 2 (Q63 moves up 15.66 px to the core's position; cols 3–4
  start at the same items, so their layout is byte-identical to build 5).
- `.text.md` re-exported (`export_text_fanout.py`): 57,026 B (was 57,066; −40 B =
  the shortened Q62 note), 150 exercises, registry keydiff vs core [137, 138, 150].
- `freeze.py baseline` (core rebuild, gates.sh invocation `--build core-nl
  --core-svg core-nl/svg`): **8/8 SVGs byte-identical**, rc=0.
  NOTE on hash values: this run records core p1 hash `27735b43…`, while the
  builder's/R2's baseline logs record `3a5e27ec…` — that is a method difference,
  not a core change. The builder/R2 baselined the *edition* dir (their
  build-copy holds `2026-w51-nl-ja.text.md`); this run baselined core-nl
  (build-copy holds `2026-w51-nl-nl.text.md`). The current core SVGs hash
  exactly to this run's values (verified after the run).
- `freeze.py diff --strict-cjk`: rc=1 (EXPECTED, zh→ja pattern); added CJK **3,303**
  (build 5: 3,316; −13 net = the dropped Q62 note characters); added Latin **61**.
  Adjudication re-run on the build-6 JSON (`freeze_verify6.py`, `freeze_words_r2.py`):
  (a) added CJK 334 distinct, **0 outside the 265-pair map values**;
  (b) added Latin 56 distinct / 61 total, **0 with no word in core words ∪ map**;
  (c') Dutch-word multiset: **0 unexplained**.
- `p8.py extract`: noted set **150/150**; `p8.py compare`: **CLEAN**
  (missing=[] extra_count=0 keydiff=[137, 138] — the two translation keys, expected).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired); real run
  **0 flags, 0 NEW vs core**.
- `boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** (P4 `SPEELRONDE 16: NOG ONBEKEND`
  +40.5 px — inherited, unchanged).
- `spill_sweep.py`: **1 SPILL, 95 OBSERVE** (the inherited P2 SPILL, unchanged).
- Key-in-article (`key_in_article_r2.py`, R2's script, re-run on build-6 text.md):
  150 keys parsed; **58/64 article keys token-attested + 6 derived-and-verified**
  (Q39–Q42 perfectum, Q46 2000−19=1981, Q59 `scoorde` conjugation);
  **0 unexplained**.
- Render (build 6): lock claimed 01:19:14Z (attempt 82; holders before me:
  kinsoku-zh-cn-ja-dec08, fanout-nl-en-dec08, fix-pt-en-r3-dec08; memory
  available 1991 MB, gate ≥ 500 MB), `render.py` rc=0, print PDF renamed to
  `Lucerna-VOL8.pdf` 26,259,515 B, `webpdf.py` rc=0, web PDF 2,024,389 B,
  lock released 01:21:08Z, driver exit 0.
- `pdftotext` print vs web: **55,812 B each, byte-identical**. (Build 5: 55,836 B.
  Sorted-line diff build-5→build-6 print text shows ONLY the two intended
  changes — Q62 one line, item 3 reflowed; the remaining diff lines are
  pdftotext column-ordering noise on P5 from the reflow.)
- P8 print-PDF last line: SVG max answer y 2551.30 (unchanged); print-PDF page 8
  last answer span `38. stembus — stembus =` baseline y=1913.48 pt, footer baseline
  y=1968.0 pt — 54.5 pt clear; P8 min font 13.5 pt SVG = 10.12 pt print (floor 9.75).
- D2 re-test PASS: no `Lucernaオランダ語` / `minimumleeftijd最低年齢` / `CULTUUR文化`
  in the print text layer; boundary strings (`de minimumleeftijd 最低年齢`,
  `137. ブマは12月17日の期限に間に合わない。`) present.
- 8-card visual check: P5 and P8 cards viewed in full at build 6 (the two changed
  pages) — clean, no overflow/overlap/truncation; P8 Q62 one line, photo placed,
  answers end clear of the footer. Freeze-diff JSON build 5→build 6: pages 1–7
  byte-identical; only page 8 differs, and only by the Q62 note characters
  (net −13 CJK). Page 5's text multiset is unchanged — the item-3 fix moved only
  line breaks.

## Left as-is (inherited from the core, NOT fixed — same as build 5)

P2 SPILL (identical in core); P4 boxtitle OBSERVE +40.5 px; P8 short tails Q134 `所` /
Q136 `的語` / Q98 `＋目的語` / Q140 `の動詞` (same Qs as core); P5 C-bridge tail `置く。`;
5 TO-FILL items; Q150 registry-vs-print by design. See FIX-LOG.md / R2 report.

## New SHAs (build 6)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-nl-ja.text.md` | 57,026 | `184240940765fd2a33decad212e472764e00551c942ec085e7adf906d8b678a5` |
| `Lucerna-VOL8.pdf` (print) | 26,259,515 | `028fbb6efdcc686fc35d3bce05fa20a82e32876eab868b1e552d9736a11696fb` |
| `Lucerna-VOL8.web.pdf` (web) | 2,024,389 | `0ffac5da666b792b576559e8260f10ef56409f5612cf48904c358c7680707f38` |
| `ABSTRACT.txt` | 540 | `23cecac2ed4592a5360ec0b43bffc2e6cf8215ffe40a8f852fdf4d74f276eadb` (unchanged) |

## Core untouched

Only two source lines changed, both in the edition dir:
`content34.py` (Q62 note) and `content56.py` (P5 item 3 split). No core-nl file was
opened for editing; core-nl `*.py` mtimes are 2026-12-07. (Core-nl SVG mtimes show
2026-12-09 01:18 — a byte-identical re-save by another agent's baseline rebuild;
hashes verified unchanged against this run's baseline values.)
