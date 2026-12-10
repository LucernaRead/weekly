**Verdict: FINAL — 0 issues.**

# Independent proofread round 3 — 2026-w51-ru-ja (correction proofread, FIX2 + FIX3)

**Role:** independent proofreader (round 3). I did not build or fix this edition.
**Scope:** the FIX3 build (post font SC→JP + kinsoku pull-down), published edition,
build 7 lineage. Round 2 FINAL is superseded by the two corrections; this round
re-verifies both fixes on the rendered product and does one fresh full proofread
from scratch (SOP §8). The fix agents' logs were read only as pointers to what
changed — every claim below was re-verified by me, in my own scratch runs and
by my own eyes on the rendered cards.
**Date:** 2026-12-10 UTC. **Method:** full read of `2026-w51-ru-ja.text.md`
(878 lines) + visual check of all 8 rendered cards at full size + 3 zoomed
crops + all mechanical gates re-run myself. Rebuild-sensitive runs
(`verify-ru-ja.py`, registry dumps) executed in a scratch copy of the edition
(`hidden_files/w51/scratch-proof-ru-ja-r3-dec09/edition-copy/`); the edition
directory itself was only read. No render was needed (shipped SVGs/cards/PDFs
already present); the render lock was never taken.
**Scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ru-ja-r3-dec09/`

## 0. SHAs re-verified (unchanged at end of round)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-ru-ja.text.md` | 65,102 | `a8fa890d1ba02cb780df41664625068eeb3b7e36b6e900a36057ed08f505c1ca` |
| `Lucerna-VOL8-ru-ja.pdf` (print, slimmed) | 856,602 | `5223ef62a2338bb63b915779f698f6fb4ea672380b8724d398717177090d3115` |
| `Lucerna-VOL8-ru-ja-web.pdf` (web, slimmed) | 1,056,725 | `8f9f40677142810e60341e182c028266eae48308a69f257f2fc00072dea536a2` |
| `ABSTRACT.txt` | 543 | `e2262f3ccc740b29571c7df65e677af81f5c29bf250af1de1bdebd141114ea63` |

All four match the brief. `git status` shows no modification to the edition dir
by this round. Both PDFs: 8 pages, 1462.5×2025 pts.

## 1. FIX2 (font SC → JP) — VERIFIED

- `pdffonts` on the print PDF: **3 CJKjp faces, 0 SC** (`NotoSansCJKjp`,
  `NotoSerifCJKjp`); on the web PDF: **16 CJKJP, 0 CJKSC**.
- SVG font-family census (my `verify-ru-ja.py` run): **222 Serif JP + 278 Sans
  JP, 0 SC**; `svglib._IDX` all 0 (JP TTC face), families `Noto Serif CJK JP` /
  `Noto Sans CJK JP`.
- No tofu / wrong-glyph text visible on any of the 8 cards; Japanese glosses
  render in JP forms throughout (spot-checked P1–P8).

## 2. FIX3 (kinsoku pull-down) — VERIFIED ON THE RENDERED PRODUCT

**P8 key 138 — fixed, confirmed from the shipped SVG runs and by eye.**
Shipped `p8-test.svg`:
- y=1806.73: `138. В финале Гран-при только одна россиянка — Трусова. —`
  — the line now ends with `—`, no stranded `「`.
- y=1821.42: `「только одна」＝唯一の` — the quoted note now opens with `「`
  and sits whole on one line.
Zoomed 2× card crop (`crop-p8-key138-r3.png` in my scratch) confirms the same
visually; key 139 below is unaffected. The fix path checks out in code:
`content8.py:71–72` source strings intact (no source-string rewrite);
`svglib.py:277–342` carries `_NO_START` / `_NO_END` pull-downs in `wrap()`.
`.text.md` is byte-identical to the pre-fix backup; my fresh registry dump vs
the pre-fix registry: **0 differing entries, all 150 keys identical**;
registry vs core mismatch exactly **[150]** (deliberate translated Q150 key,
same as build 7). PDF text layer is 59,906 B (1 byte less than FIX2 — the
reflowed `「` moves the `pdftotext` line break by one character; character
content unchanged, confirmed by the 0-diff text.md and registry).

**The 57 old-flag adjudications — independently re-verified, all 57
non-violations.** I re-ran the sweep myself on the shipped SVGs
(`kinsoku_ruja.py`, my own run): **1,551 visual lines, 57 raw flags,
0 strict-notes** — the same 57 as FIX2 minus key 138. I then adjudicated all
57 with **two independent methods of my own**, after finding and fixing a
measurement bug in my first attempt (PIL widths must be divided by the
supersample `SCALE=4`; the uncorrected version overstated widths 4×):
1. Width-measured segment reconstruction (true PIL ink/advance widths per run,
   runs merged into visual lines where the measured gap ≤ 30 px):
   **0 real violations**.
2. Per-character pinpoint check (locate the flagged char inside its run; a flag
   is real only if the char is run-initial/final with no neighbour run within
   30 px at the same baseline): **55 non-violations, 0 real**; the 2 flags the
   pinpoint script could not locate by x (`P7 y=417` and `y=811.03`, both
   `「`) were resolved by direct run inspection — y=417 `「` is mid-line
   (`日付：「17 декабря」は生格。`, followed immediately by `17 `); y=811.03
   `「` opens the gloss-column line (`「на коньках」であって「на коньки」`),
   i.e. a line start, not a line end.
Breakdown of the 57: 52 START-CLOSING, all Latin punctuation (`. , : ! ?`) in
Russian text — contents-list `Стр.` abbreviations, sentence-final periods,
section-head and caption colons — zero Japanese visual lines start with a
Japanese closing character; 5 END-OPENING `「` on P7, all bucket-grouping
artifacts (line-start `「`, mid-line `「`, or the gloss column's opening `「`
concatenated onto the Russian exercise line by the 4-bucket grouping).
**0 true kinsoku violations in the whole edition.**

## 3. P7 "どこで" mid-word split — ADJUDICATED: NOT AN ISSUE

Confirmed in the render: P7 gloss line y=600.52 ends `…「на катке」—ど` and the
next line y=627.04 begins `こで？` (zoomed crop `crop-p7-dokode-r3.png`).
This is **not a defect**. Japanese line-breaking (JIS X 4051) permits breaks
between kana characters; Japanese has no keep-a-word-together rule — a word
split across two adjacent lines in the same gloss block is standard Japanese
typesetting, and no SOP rule prohibits it. It is not kinsoku (no prohibited
character at either edge), the two halves are adjacent lines in one block,
and the gloss itself (`「на каток」—どこへ？「на катке」—どこで？`) correctly
explains the куда/где contrast. No action.

## 4. Full proofread — .text.md read in full (878 lines)

- **Russian core layer:** spelling, stress marks (Пётр, Трусова, ёлка),
  gender/number agreement (`9 серебряных и 4 бронзовые`, `3 золотые`,
  `назвало Корнева`), verb forms (`идёт/покажут/начался/играет`,
  `выиграл/повторил/забил/прозвучал`), punctuation, no repeated words, no
  truncated sentences. All clean. Core-vs-edition freeze diff adjudicated by
  me (§6): no core Russian sentence changed; removed strings are all short
  fragments of the core's Russian explanation layer.
- **Japanese explanation layer:** every gloss checked against its headword —
  all headwords genuinely occur in the article text; glosses are all-Japanese,
  accurate (`чемпионат — 優勝を決める大会`, `метель — 風を伴う雪`,
  `масс-спектрометрия — 成分を分析する方法`, `геном — すべての遺伝情報`,
  `загадывать — 過程 · загадать — 結果`, `антирекорд — 最悪の記録`,
  `пустыня — 水がなく砂の多い場所`), and introduce no facts outside the core
  reporting. P7 clinic corrections are all correct (`с 17 декабря` genitive,
  `на каток` directional, `на коньках` instrumental, `Чемпионат пройдёт в
  Челябинске` word order, `метель` ← `мести` etymology).
- **P7 quotes (ФРАЗЫ НЕДЕЛИ):** all 8 are verbatim from this issue's own
  articles (machine check: each ×2 in the SVGs) with correct page numbers
  (P1/P1/P2/P3/P4/P4/P5/P6).
- **All 150 answers re-checked:** numbering continuous 1–150 (machine +
  manual); inline keys vs Answers appendix cross-checked by script — **0
  real mismatches** (3 apparent ones are parser artifacts: Q56/Q127 notes
  contain ` — `, Q150 is the free-writing task whose appendix entry points to
  the model essay by design). Every key re-verified against its question,
  article, or chart, including all arithmetic: chart 34+27+21+18 = 100;
  16 medals = 3+9+4; 11-day holiday 31 Dec–10 Jan; 5 weekdays / 2 weekend
  days; 44.66 / 49.96 / 21.31 / 10:3 / 1600th game; model essay 86 words
  (machine-counted, covers all 7 days Mon–Sun).
- **Facts spot-verified fresh by me (live sources):** Trusova the only Russian
  woman in the 2026 Grand Prix Final (Chongqing, 10–13 Dec; multiple reports
  incl. TASS via BRICS24, RBC Sport) — Q125/Q138 correct; Gretzky's 21-game
  goal drought, 31 Dec 1996–19 Feb 1997 — Q60/P4 correct. Palladium paper
  (Nature Communications 11 Sep 2026; Skoltech news 2 Dec) as verified in
  round 2 with DOI — the corrected sentence is exactly right. Weekdays
  re-checked with `date -d` (Europe/Moscow): 14 Mon, 15 Tue, 16 Wed, 17 Thu,
  18 Fri, 19 Sat, 20 Sun, 30 Dec Wed, 11 Jan 2027 Mon — all match the text.
- **No international politics** anywhere in the issue. **No internal
  labels/codes** on reader-facing pages (only `TO-FILL` markers, inherited —
  see §8).

## 5. Visual check — all 8 cards viewed in full + 3 zoom crops

P1–P8 all viewed at full size: no overflow, overlap, truncation, orphaned
lines, tofu, wrong image, or footer intrusion. Masthead, badges (135, all
fills correct), images + credits (P1 Red Square, P2 rink pavilion, P7
Pushkin portrait, P8 Morozko/Bilibin) all present and correctly captioned.
P6 chart bars 34/27/21/18 render at the right relative lengths; calendar
14–20 with correct weekday labels; P8 answers block complete through key 82
(last key baseline y=2557.448, unchanged) with the Morozko illustration and
caption in place. P8 key 138 area zoom-verified (§2); P7 y=600 gloss
zoom-verified (§3); P5 `КТО` box title zoom-verified (§8, clean).

## 6. Gates — ALL RE-RUN BY ME (my own logs in scratch)

| gate | result |
|---|---|
| `verify-ru-ja.py` (scratch copy) | rc=0, **27 PASS, FAILURES: none** (TOTAL 150; A2 41 / B1 84 / B2 25; by page 10/18/18/18/18/18/12/38; model 86 words; P8 floor 9.75 pt) |
| edition `gates.py` | rc=0, **17/17 PASS** |
| `check_core.py` | rc=0, **GOLDEN 8, BAD 0, gloss fails 0**, same-baseline collisions 0; orphan `」`-initial runs 15 (same known class as build 7 — run-starts, not line-starts; the reflowed key 138 second line contributes the `」＝唯一の` run-start at y=1821) |
| `p8.py compare` (core vs edition) | rc=0, **CLEAN** — 150/150 noted both sides, missing=[] extra=0 keydiff=[] |
| `occlusion_audit.py` | selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**; core 0; NEW vs core 0 |
| `freeze.py baseline` (core rebuild) | rc=0, **8/8 SVGs byte-identical**; core SVGs unchanged by the run |
| `freeze.py diff` (core vs edition) | rc=0; added CJK **2,268** (per page 108/264/186/181/197/224/335/773), added Latin 66 — identical to FIX2, line for line. My adjudication: added CJK are all Japanese explanation-layer strings; added Cyrillic are only P7 quoted headwords (`метель`, `на`, `чемпионат`) and P8 Morozko-caption fragments (`Морозко`, `Иван Билибин`, `иллюстрация`…) — by design; **0 long Cyrillic strings removed** on any page (removed = short fragments of the core's Russian explanation layer) |
| `boxtitle_check.py` | rc=1 (tool exit on flags): **1 DEFECT + 1 OBSERVE** — see §8, both adjudicated non-defects |
| `spill_sweep.py` | rc=0, **0 SPILL, 203 OBSERVE** (all false positives, same as build 7) |
| `style_check.py` | rc=0; badges 135, 0 mismatches, Latin-only; paper #fbfaf6 |
| `pdf_edge_scan.py` | rc=0, **8 pages, 0 TOUCH, 0 NEAR** |
| `pdftotext` print vs web | **byte-identical** (plain 59,906 B and layout) — web PDF has a real text layer |
| Simplified-residue scan (OpenCC s2t-changing AND not EUC-JP-encodable) | rendered text (8 SVGs + .text.md + ABSTRACT.txt): **0 chars, 0 occurrences**; build sources: 8 occurrences / 5 distinct chars, all inside `svglib.py` code comments (never rendered, pre-existing) |
| Scratch-copy rebuild | all 8 SVGs **byte-identical** to the shipped SVGs |

## 7. Reader-facing / SOP §8 items

- 8 pages, 150 exercises, footer + page line on all 8 pages. Title
  `17 ДЕКАБРЯ — ДЕНЬ БОЛЬШОГО КИНО И БАЛЕТА!` (42 non-space chars ≤ 56), no
  masthead name; excerpt in Russian; pairing badge visible on P1 masthead.
- ABSTRACT (Japanese, practice-framed, 150問, real topics, A2–B2) ✓.
- Dialogue section G (Q145–149): the dialogue is presented as the cloze
  exercise itself (turns with blanks), consistent with the edition's design;
  answers check out against the turns.

## 8. Inherited knowns — NOT issues (disclosed, unchanged from build 7)

- **TO-FILL ×10**, carried verbatim from core (GP Final results, Moscow
  weather, Navka show reviews, First Channel Cup scores, KHL derby score,
  `Ёлки 13` box office). Same 10 as rounds 1–2; no invented temperatures,
  scores, or results anywhere.
- **Registry freeze mismatch [150]** — deliberate translated Q150 key.
- **boxtitle 1 DEFECT + 1 OBSERVE:** P1 `[BODY] 2026 ` +16.7px and P5
  `[TITLE] КТО` +40.3px. I re-checked both myself: the `КТО` runs sit at
  **identical coordinates in core and edition** (x=1735.0 / 1853.3, y=738.5)
  — the tool's "regression vs core" is its own comparison artifact — and the
  zoomed crop shows `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО` fully inside its box,
  visually clean. P1 `2026 ` is the same inherited core geometry. Tool
  artifacts, not defects.
- **P8 answers floor 9.75 pt** — exactly at the SOP §1.1 floor, as in build 7.
- **P8 keys end col 3, y=2174.89; Morozko ends 2516.49** — unchanged from FIX2.

## 9. Edition untouched by this proofread

All rebuild-sensitive runs executed in the scratch copy; the 4 SHAs above were
re-verified after the round and are identical to the task statement. No commit,
no push, no index.json change, no weekly-direct change, nothing published.
No render was run (none needed); render lock never taken.

**Verdict: FINAL — 0 issues.**
