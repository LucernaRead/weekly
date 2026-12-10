# Proofread — round 4 (independent) — 2026-w51-en-zh-tw (VOL.8)

**Verdict: FINAL — 0 issues.**

Edition `2026-w51-en-zh-tw`, English core with Traditional Chinese explanations.
Round 4 is a fresh full proofread from scratch on the already-published,
correction-fixed edition (published 2026-12-08; fix round 2 re-rendered
2026-12-10). Proofreader: independent of builder and fix agent. Only what I
verified myself on the rendered成品 counts as evidence below; builder /
fix-agent / round-3 reports were treated as claims to re-check, not as
evidence.

## 0. Files verified (SHA-256, re-computed by me)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-en-zh-tw.text.md` | 50,457 | `bc7005353a5b8998d521e7ab4a795754da0c6feb8c60598591d0fc29f9a58d4b` |
| `The-Lucerna-VOL8-en-zh-tw.pdf` (print) | 17,524,698 | `60cbeea7da5d555d876518883922ee663134388c3be3c536fb814c239f4fd18b` |
| `The-Lucerna-VOL8-en-zh-tw.web.pdf` | 806,298 | `5f7ec382007f5cf32699cdc27285b52ddb3d7a205e0b47deb893239a296ad1f0` |
| `ABSTRACT.txt` | 338 | `8c929b66769c69647c30b563e157fe1a89b777d251d26d27d147948d993d0ef9` |

All four match the coordinator-verified SHAs in the brief.

## 1. Verification of the round-2 fixes — ALL LANDED

**Fix 1 — 搜尋 ×3 → 搜尋. PASS.**
- `text.md`: 搜尋 ×3 (lines 75, 89, 91); 搜索 ×0. `content12.py`: 搜尋 ×3,
  搜索 ×0. `svg/p1-front.svg`: 搜尋 ×3, 搜索 ×0. Print and web PDF text
  layers: 搜尋 ×3, 搜索 ×0. Rendered P1 card viewed: 「世界正在搜尋什麼」
  + 「搜尋熱度在一天中會變化。相對熱度，並非精確搜尋次數。」 fits in the
  box, no overflow.

**Fix 2 — 概率 ×1 → 機率. PASS.**
- `text.md:1211`: 機率 ×1 (Q84 note); 概率 ×0 everywhere (`text.md`,
  all `content*.py`, all 8 SVGs, both PDF text layers). P8 card viewed:
  Q84 key reads 「84. C (市場認為加息機率約為75%)」 in full.

**Fix 3 — 賬 ×6 → 帳號 ×4 + 帳單 ×2. PASS.**
- `text.md`: 帳號 ×4 (lines 579, 1173, 1185, 1193), 帳單 ×2 (lines 1215,
  1299); 賬 ×0. `content*.py`: 帳號 ×4, 帳單 ×2, 賬 ×0. SVGs: 帳號 ×2
  (P5 gloss + P8 Q75; the Q65/Q71 notes are `text.md`-only, the P8 printed
  answers use the short form there, matching core-en), 帳單 ×2, 賬 ×0.
  Both PDF text layers: 帳號 ×2, 帳單 ×2, 賬 ×0. Rendered P5 card viewed:
  gloss 「an account = 你在網站上的帳號」 in full; P8 card viewed:
  「75. b (帳號 b)」, 「86. A (自1月起能源帳單為2166英鎊)」,
  「128. B (能源帳單漲至2166英鎊)」 all in full.

**Fix 0 (round 1) — TC fonts only, still holding. PASS.**
- `pdffonts` on the print PDF: every CJK subset is `NotoSansCJKtc` /
  `NotoSerifCJKtc`, 0 `CJKsc`. `pdffonts` on the web PDF:
  `LucernaNotoSansCJKTC-*` / `LucernaNotoSerifCJKTC-*` only, 0 `CJKsc`.
- 隱祕 ×1 (`text.md:687`, P6 gloss 「互聯網的隱祕部分」), 隱秘 ×0
  everywhere.

## 2. Full proofread (SOP §8, from scratch)

### 2a. Full text read — all 8 pages, print PDF + web PDF + text.md

Read the whole `text.md` (1,343 lines) and cross-checked against the
rendered pages. English core layer: no spelling, agreement, conjugation,
punctuation, duplication or truncation errors found. Every Chinese
explanation was checked against the article text it glosses: every glossed
word genuinely occurs in the article; no explanation introduces facts
outside the core paper.

Core-vs-edition check (my own, not the tools'): `diff` of
`core-en/2026-w51-en.text.md` against the edition text — 203 core-only
lines, 205 edition-only lines, all of them instruction / gloss / answer-note
/ furniture lines legitimately rendered in Chinese (plus the core header).
Programmatic check: every core line ≥120 chars that is not an answer line
appears verbatim in the edition text except 6 lines, and all 6 are gloss /
instruction / readers'-corner lines legitimately rendered in Chinese on P7
(the two readers'-corner paragraphs, three word-gloss lines, one "AND YOU?"
prompt). **No article narrative sentence is missing or altered.** Answer
keys vs core: 150/150 identical except Q150, whose label is the expected
translation (「開放題——見寫作框；範文在框內」 vs core's English label).

### 2b. All 150 answers recomputed

Recomputed every answer against its stem, the article, and the chart:
- Numbering: 1–150 continuous, no gaps/duplicates (Answers section).
  Per-page split: P1 1–10, P2 11–27, P3 28–45, P4 46–63, P5 64–81,
  P6 82–99, P7 100–111, P8 112–150. Exercise-stem lines: 116 `EXERCISE:` +
  40 `MATCH:` (= 20 matching questions) + cloze 112–119 + dialogue 145–149
  + writing 150 = 150. ✓
- All five matching blocks re-paired letter-by-letter (P2 D, P3 C, P4 C,
  P5 C, P8 F): every key is the correct definition. ✓
- Arithmetic: 1,059,000 + 477,000 = 1,536,000 ✓; £2,166 − £1,723 =
  £443 ✓; £443/£1,723 ≈ 25.7% ≈ 26% ✓; 64/65 economists ✓;
  1,536,000 > 2 × 750,000 ✓; Dec 19 + 6 days = Dec 25 ✓ (Strictly final
  → Christmas special); Dec 21 → Dec 25 is 4 days ✓; Dec 7 → Dec 19 is
  12 days ✓ ("Three finals, twelve days": Dec 7, 12, 13, 19 — 12 days
  Dec 7→Dec 19); Ireland 2–0 second leg, 3–0 aggregate ✓; Test Dec 17–21
  is five days ✓; 32.5m pre-release units, $3.79bn day-one vs $4.7bn
  first-week estimate (distinct figures, not conflated) ✓.
- Weekdays re-verified with `date` (Europe/London): Dec 6 Sun, Dec 7 Mon,
  Dec 10 Thu, Dec 11 Fri, Dec 12 Sat, Dec 13 Sun, Dec 15 Tue, Dec 16 Wed,
  Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 24 Thu,
  Dec 25 Fri, Nov 5 Thu, Nov 19 Thu, Dec 1 Tue, Dec 4 Fri, Dec 5 Sat,
  Jan 1 2027 Fri, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue, Jan 6 Wed — **every
  weekday/date pair in the edition matches**. ✓
- Cross-page references: IN THIS ISSUE (p.2–p.8 titles + levels) matches
  the actual pages; "Page 3 has the films", "Page 5 has the darts",
  "Page 4" Ashes ref, P8 writing "VOL.9 (page 7, 'Readers' Corner')"
  all correct. P7 readers'-corner promise (VOL.7 promised letters from
  VOL.8; none arrived; example letter explicitly marked as editorial
  demo, unsigned, no city) matches the core text. All 8 P7 golden
  sentences verified verbatim against their source articles (P1, P2, P3,
  P4, P5, P6 ×2, P3). MODEL 99 words (80–100 required; my own count
  excluding standalone em-dash tokens agrees with verify.py). P8 last key
  row y=2558.78, clear of the footer rule (2596). ✓
- P8 printed answers use the short-note form while `text.md` carries the
  full registry notes — identical in `core-en` (its P8 SVG also
  abbreviates), i.e. house behaviour, not a discrepancy.
- Checked and accepted (not an issue): "City lodged an appeal on
  October 1" (P1) is verbatim from `core-en` line 39, identical in all
  siblings; the article says the *full* 958-page verdict was *published*
  on December 6, which leaves room for an earlier announced decision, so
  it is not a demonstrable error — and it is core-layer text this edition
  must not alter unilaterally. Not flagged.

### 2c. 8 pages + 8 cards viewed

Rendered the print PDF to PNG (72 dpi) and viewed all 8 pages, plus all
8 `cards/*.png`. No overflow, no overlap, no text struck through by rules,
no Chinese line clipped or cut, no footer intrusion on any page — including
the font-switched pages and the three fix-touched pages (P1/P5/P8).
Image credits present on every photo (Wembley, Mill Stream, Rialto, Ashes
urn, Ally Pally, Samuel Johnson, Main Reading Room). The "CE." fragment at
the left edge of the Ally Pally photo (P5) is part of the source photo
itself, not a layout defect. The six TO-FILL boxes (T1–T6) are the
established pre-print placeholders — noted, not flagged. The P7 drills
intro line wraps across the column break ("/ Adelaide / phone / mortgage /
would / were 。" at the top of column 3) — normal column flow, sentence
intact, not a defect.

### 2d. Simplified-leftover scan — clean (except pre-adjudicated items)

OpenCC `s2t` scan (py-opencc) over `text.md`, all five `content*.py`,
`ABSTRACT.txt` and all 8 SVGs: the only characters that convert are
台 → 臺 (×2: Q66 note 「某個平台」) and 吃 → 喫 (×3: Q148 note
「看電影吃的」). Both are pre-adjudicated NOT defects (Taiwan standard
usage: 台灣/平台, 吃飯/看電影吃的). No simplified-only character remains.
A mainland-wording battery (視頻/軟件/網絡/打印/質量/屏幕/鼠標/光盤/
寬帶/公交/地鐵/出租車/摩托/土豆/西紅柿/黃瓜/玉米/激活/定制/會員/水平/
約會/寒假/洗手間/衛生間/饅頭/普通話/大陸/搜索/概率/賬/博客/程序/
服務器/文件夾/數據) returned zero hits across `text.md`, `content*.py`,
`ABSTRACT.txt` and all 8 SVGs.

### 2e. Taiwan-usage adjudication

Sibling对照: of the 201 CJK-bearing lines in the edition text, 17 are
byte-identical to a line in the en-zh-cn sibling — all 17 are lines whose
every CJK character is shared between the two scripts (e.g. 「快照，12月初：」,
answer notes 「完成句子 — opens (open → opens)」, 「冬至在星期一」), i.e.
no simplified carry-over; the OpenCC scan above independently proves no
simplified-only character survives. The three round-3 issues are fixed
(§1); no new Taiwan-usage issue found in this round.

**Reviewed and accepted (not issues):**
- Pre-adjudicated, not re-flagged per brief: 平台's 台, 看電影吃的 吃,
  信息庫, 曼城 in ABSTRACT.
- 計算機系統 ×2 (`text.md:687, 795`): Taiwan technical/educational usage
  (計算機概論, 計算機系統結構), defensible as written. Not flagged.
- 互聯網 (`text.md:687`): acceptable Taiwan usage. 加息: used in Taiwan
  financial writing. 灰燼杯 / 測試賽 / 飛鏢 / 舞動奇蹟: standard Taiwan
  sports renderings.

## 3. Mechanical gates — re-run by me

- `verify.py`: **rc=0, VERIFY ALL PASS** (80 PASS / 0 FAIL; MODEL 99
  words; P8 floor 11.25pt; registry freeze vs core-en 150/150, only the
  Q150 translated label differs; notes translated 120/150; chart and
  date arithmetic PASS).
- `tools/p8.py compare` (edition vs core-en): **EXTRA_ONLY**,
  missing=[], extra_count=26, keydiff=[150]; core 74 noted / edition
  100 noted; extra list identical to the pre-fix baseline
  ([1, 3, 4, 5, 7, 11, 12, 13, 14, 15, 19, 21, 31, 32, 33, 38, 41, 47,
  49, 50, 52, 54, 64, 69, 89, 102]).
- `tools/occlusion_audit.py`: selftest OK (all 6 classes fired, clean
  controls silent); edition svg: **0 flags**; core svg: 0 flags.
- `tools/freeze.py diff`: TOTAL added CJK **1,701** (per page
  138/164/129/118/122/132/310/588); TOTAL added Latin **185** strings —
  same totals as the pre-fix baseline. I sampled the added Latin strings:
  all gloss prefixes, VOL furniture, and P8 answer annotations —
  explanation layer only. Removed strings are core instruction/gloss/
  furniture lines replaced by their Chinese equivalents; no article
  sentence was removed.
- `pdftotext` print vs web PDF: byte-identical, default mode 46,512 B
  and `-layout` mode 100,250 B.
- `pdfimages -list` on the web PDF: 7/7 `jpeg`, 0 Flate.
- Render diff re-run by me (web-orig-flate from the fix-round-2 scratch
  vs shipped slim, pdftoppm 100 dpi, mean abs diff / 255 — the web-vs-slim
  gate): p1 0.000327, p2 0.000229, p3 0.000231, p4 0.000217, p5 0.000207,
  p6 0.000000, p7 0.000081, p8 0.000133; worst **0.000327 ≤ 0.0005 — PASS**
  (worst page p1 reproduces SLIM-LOG exactly; the other pages differ from
  SLIM-LOG only in the fourth decimal place, all far below the gate).
- Gate outputs saved in scratch
  `hidden_files/w51/scratch-proof-en-zh-tw-r4-dec09/` (`verify.log`,
  `p8-compare.json/.log`, `occlusion*.json/.log`, `freeze-diff.json/.log`,
  `print.txt`, `web.txt`, `renderdiff/`).

## 4. Issues (0)

None. The three round-3 issues are fixed and verified landed (§1); the
full from-scratch re-proofread found no new issue.

**Verdict: FINAL — 0 issues.**
