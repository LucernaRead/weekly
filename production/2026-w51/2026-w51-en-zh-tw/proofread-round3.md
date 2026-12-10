# Proofread — round 3 (independent) — 2026-w51-en-zh-tw (VOL.8)

**Verdict: NOT FINAL — 3 issues.**

Edition `2026-w51-en-zh-tw`, English core with Traditional Chinese explanations.
Round 3 is a fresh full proofread from scratch on the already-published,
correction-fixed edition (published 2026-12-08; fix re-rendered 2026-12-10).
Proofreader: independent of builder and fix agent. Only what I verified
myself on the rendered成品 counts as evidence below; builder/fix-agent
reports were treated as claims to re-check, not as evidence.

## 0. Files verified (SHA-256, re-computed by me)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-en-zh-tw.text.md` | 50,457 | `cd41e1b004def6fcfa5e7efde40e566d6cbb5768f5f0dcb71f32b6b9f412e000` |
| `The-Lucerna-VOL8-en-zh-tw.pdf` (print) | 17,524,696 | `bd0fb1200550425f27b7d9925d6e5312b428029405be95033a480aa50b5f71b8` |
| `The-Lucerna-VOL8-en-zh-tw.web.pdf` | 806,513 | `202de71163f5f55db1e8d231c6b98e08852b3cf4870fd5bbf9c8a024bd62db25` |
| `ABSTRACT.txt` | 338 | `8c929b66769c69647c30b563e157fe1a89b777d251d26d27d147948d993d0ef9` |

All four match the coordinator-verified SHAs in the brief.

## 1. Verification of the 3 correction fixes — ALL LANDED

**Fix 1 — TC fonts only. PASS.**
- `pdffonts` on the print PDF: every CJK subset is `NotoSansCJKtc` /
`NotoSerifCJKtc`, 0 `CJKsc` (19 CJK subsets before the fix, all SC).
- `pdffonts` on the web PDF: `LucernaNotoSansCJKTC-*` /
`LucernaNotoSerifCJKTC-*` only, 0 `CJKsc`.
- All 8 SVGs: `font-family` is only `Newsreader`, `Noto Sans CJK TC`,
`Noto Serif CJK TC`, `UnifrakturMaguntia`; no `CJKsc` anywhere.
- Spot-checked rendered TC glyphs on the pages: 讀/頭條/講註/隱祕 all in
Taiwan standard forms (e.g. P6 講註「互聯網的隱祕部分」).

**Fix 2 — 隱祕, 隱秘 0. PASS.**
- `隱祕` present: `text.md:687`, `content56.py:110`
（「the dark web = 互聯網的隱祕部分。」）.
- `隱秘` count: 0 in `text.md`, 0 in `content56.py`, 0 in all 8 SVGs.

**Fix 3 — web PDF re-slimmed 7/7 DCTDecode. PASS.**
- `pdfimages -list` on the web PDF: 7/7 `jpeg`, 0 Flate.
- Size 2,130,319 → 806,513 B (37.9%), matches SLIM-LOG.md.
- Render diff re-run by me (web-orig-flate vs shipped slim, pdftoppm
100 dpi, mean abs diff / 255 — the web-vs-slim gate): p1 0.000327,
p2 0.000187, p3 0.000231, p4 0.000217, p5 0.000187, p6 0.000000,
p7 0.000058, p8 0.000105; worst **0.000327 ≤ 0.0005 — PASS**
(identical numbers to SLIM-LOG.md, independently reproduced).

## 2. Full proofread (SOP §8, from scratch)

### 2a. Full text read — all 8 pages, print PDF + web PDF + text.md

Read the whole `text.md` (1,344 lines) and cross-checked against the
rendered pages. English core layer: no spelling, agreement, conjugation,
punctuation, duplication or truncation errors found. Every Chinese
explanation was checked against the article text it glosses: every
glossed word genuinely occurs in the article; no explanation introduces
facts outside the core paper.

Core-vs-edition check (my own, not the tools'): line-by-line comparison
of `core-en/2026-w51-en.text.md` against the edition text — all 202
non-verbatim lines are instruction / gloss / answer-note / furniture
lines legitimately rendered in Chinese (plus the core header); **no
article narrative sentence is missing or altered**, including the single
long readers'-corner paragraph (rendered in Chinese on P7). Freeze diff
(§3) independently confirms the same.

### 2b. All 150 answers recomputed

Recomputed every answer against its stem, the article, and the chart:
- Numbering: 1–150 continuous, no gaps/duplicates. Per-page split:
P1 1–10, P2 11–27, P3 28–45, P4 46–63, P5 64–81, P6 82–99,
P7 100–111, P8 112–150. Exercise-stem lines: 116 `EXERCISE:` +
40 `MATCH:` (= 20 matching questions) + cloze 112–119 + dialogue
145–149 + writing 150 = 150. ✓
- All five matching blocks re-paired letter-by-letter (P2 D, P3 C,
P4 C, P5 C, P8 F): every key is the correct definition. ✓
- Arithmetic: 1,059,000 + 477,000 = 1,536,000 ✓; £2,166 − £1,723 =
£443 ✓; £443/£1,723 ≈ 25.7% ≈ 26% ✓; 64/65 economists ✓;
1,536,000 > 2 × 750,000 ✓; Dec 19 + 6 days = Dec 25 ✓;
Dec 21 → Dec 25 is 4 days ✓; Dec 7 → Dec 19 is 12 days ✓.
- Weekdays re-verified with `date` (Europe/London): Dec 6 Sun,
Dec 7 Mon, Dec 10 Thu, Dec 11 Fri, Dec 12 Sat, Dec 13 Sun,
Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat,
Dec 20 Sun, Dec 21 Mon, Dec 24 Thu, Dec 25 Fri, Nov 19 Thu,
Dec 4 Fri, Dec 1 Tue, Dec 5 Sat, Jan 1 2027 Fri, Jan 3 Sun,
Jan 4 Mon, Jan 5 Tue, Jan 6 Wed — **every weekday/date pair in the
edition matches**. ✓
- Cross-page references: IN THIS ISSUE (p.2–p.8 titles + levels) matches
the actual pages; "Page 5 has the darts", "Page 3 has the films",
"Page 4" Ashes ref, P8 writing "VOL.9 (page 7, 'Readers' Corner')"
all correct. P7 readers'-corner promise (VOL.7 promised letters from
VOL.8; none arrived; example letter explicitly marked as editorial
demo, unsigned, no city) matches the core text. MODEL 99 words
(verify.py count; 80–100 required). P8 last key row y=2558.78, clear
of the footer rule (2596). ✓
- One non-defect noted while checking: the P8 printed answers use the
short-note form (e.g. "65. D", "71. accounts") while `text.md` carries
the full registry notes — this is identical in `core-en` (its P8 SVG
also abbreviates), i.e. house behaviour, not a discrepancy.

### 2c. 8 pages + 8 cards viewed

Rendered the print PDF to PNG (72 dpi) and viewed all 8 pages, plus all
8 `cards/*.png` (identical to the PDF pages). No overflow, no overlap,
no text struck through by rules, no Chinese line clipped or cut, no
footer intrusion on any page — including the font-switched pages (TC
glyphs render cleanly at the same widths). Image credits present on
every photo (Wembley, Mill Stream, Rialto, Ashes urn, Ally Pally,
Samuel Johnson, Main Reading Room). The "CE." fragment at the left edge
of the Ally Pally photo (P5) is part of the source photo itself, not a
layout defect. The six boxes are the established
pre-print placeholders ("The six results above will be filled in before
printing", P6) — noted, not flagged.

### 2d. Simplified-leftover scan — clean (except pre-adjudicated items)

OpenCC `s2t` scan over `text.md`, all five `content*.py`, `ABSTRACT.txt`
and all 8 SVGs: the only characters that convert are 台 → 臺 and
吃 → 喫. Both are pre-adjudicated NOT defects (Taiwan standard usage:
台灣/平台, 吃飯/看電影吃的). No simplified-only character remains.
A mainland-wording battery (視頻/軟件/網絡/打印/質量/屏幕/鼠標/光盤/
U盤/寬帶/公交/地鐵/出租車/摩托/土豆/西紅柿/黃瓜/玉米/激活/定制/
會員/水平/約會/寒假/洗手間/衛生間/饅頭/普通話/大陸) returned zero hits.

### 2e. Taiwan-usage adjudication

**Issue 1 — 搜索 ×3 → 搜尋. (DECIDED: issue.)**
Taiwan's standard term is 搜尋 (Google Taiwan / Google Trends UI:
搜尋熱度）; 搜索 is mainland usage. All three occurrences sit in the
P1 "SEARCHES OF THE WEEK" Google Trends box, i.e. the most visible
spot in the paper, and they are a direct cascade of the zh-cn sibling's
搜索. Fix: 搜尋 in all three.

**Issue 2 — 概率 ×1 → 機率. (DECIDED: issue.)**
Taiwan's standard term for probability is 機率 (school mathematics,
statistics); 概率 is the mainland term. The Q84 answer note is the only
occurrence; the P6 chart itself uses English ("about 75% chance"), so
only the note needs changing. Fix: 機率.

**Issue 3 — 賬號 ×4 + 賬單 ×2 → 帳號 / 帳單. (DECIDED: issue — new
finding of this round, same cascade class as Issues 1–2.)**
Taiwan's standard written forms are 帳號 / 帳單 / 帳戶 (MOE standard
font table; all Taiwan banks, government and commercial usage). 賬 is a
legitimate traditional character, but it is not Taiwan's habitual form
for "account/bill" — and this edition's 賬 is a mechanical 1:1
conversion of the zh-cn sibling's 账号 / 账单 (sibling lines 579, 1173,
1185, 1193, 1215, 1299 are the exact sources). Decisive internal
evidence: the week's own sibling zh-tw editions use 帳 —
`2026-w51-it-zh-tw` text.md:679 「預算法案與高漲的帳單」 (its zh-cn
sibling: 账单) and `2026-w51-pt-zh-tw` text.md:1225 「錢進到帳戶裡」.
Fix: 帳號 ×4, 帳單 ×2 (see issue list).

**Reviewed and accepted (not issues):**
- 計算機系統 ×2 (text.md:687, 795; content56.py:110, content7.py:23):
Taiwan's everyday word for computer is 電腦, but 計算機系統 has real
Taiwan currency in technical/educational usage (計算機概論,
計算機系統結構, 計算機中心）, so this gloss is defensible as written.
Not flagged.
- Pre-adjudicated, not re-flagged per brief: 平台's 台, 看電影吃的 吃,
信息庫, 曼城 in ABSTRACT.
- 互聯網 (text.md:687): acceptable Taiwan usage. 加息: used in Taiwan
financial writing. 灰燼杯 / 測試賽 / 飛鏢 / 舞動奇蹟: standard
Taiwan sports renderings.

## 3. Mechanical gates — re-run by me

- `verify.py`: **rc=0, VERIFY ALL PASS** (80 PASS / 0 FAIL; MODEL 99
words; P8 floor 11.25pt; registry freeze vs core-en 150/150, only the
Q150 translated label differs; notes translated 120/150; chart and
date arithmetic PASS). Run in the edition dir (build copy + edition
dir both rc=0 per fix agent; I re-ran the edition-dir run).
- `tools/p8.py compare` (edition vs core-en): **EXTRA_ONLY**,
missing=[], extra_count=26, keydiff=[150]; core 74 noted / edition
100 noted; extra list identical to the pre-fix baseline.
- `tools/occlusion_audit.py`: selftest OK (all 6 classes fired, clean
controls silent); edition svg: **0 flags**.
- `tools/freeze.py diff`: TOTAL added CJK **1,701** chars; TOTAL added
Latin **185** strings — same totals as the pre-fix baseline. I sampled
the added Latin strings: all gloss prefixes ("a verdict = "),
VOL furniture, and P8 answer annotations — explanation layer only.
Removed strings are core instruction/gloss/furniture lines replaced
by their Chinese equivalents; no article sentence was removed.
- `pdftotext` print vs web PDF: byte-identical, default mode 46,512 B
and `-layout` mode 100,250 B.
- Gate outputs saved in scratch `gates-summary.txt` (+ `freeze-diff.json`).

## 4. Issues (3)

**Issue 1 — 搜索 → 搜尋 (×3, P1 Google Trends box).**
- `content12.py:70`: `p.text(..., "世界正在搜索什麼",...)` → 「世界正在搜尋什麼」
- `content12.py:84`: `"搜索熱度在一天中會變化。"` → 「搜尋熱度在一天中會變化。」
- `content12.py:85`: `"相對熱度，並非精確搜索次數。"` → 「相對熱度，並非精確搜尋次數。」
- Rendered: `text.md:75, 89, 91`; `svg/p1-front.svg` (3×). Fix in
`content12.py` and re-render.

**Issue 2 — 概率 → 機率 (×1, Q84 answer note).**
- `content56.py:128`: `f.ex("B2", "讀圖表", "C", "市場認為加息概率約為75%",...)`
→ 「市場認為加息機率約為75%」
- Rendered: `text.md:1211`; `svg/p8-test.svg` (1×). Fix in
`content56.py` and re-render.

**Issue 3 — 賬號 → 帳號 (×4), 賬單 → 帳單 (×2).**
- `content56.py:26` (P5 gloss, `text.md:579`): 「你在網站上的賬號」
→ 「你在網站上的帳號」
- `content56.py:31` (Q65 note, `text.md:1173`): 「Meta刪除了153.6萬個賬號」
→ 「Meta刪除了153.6萬個帳號」
- `content56.py:45` (Q71 note, `text.md:1185`): 「你在網站上的賬號」
→ 「你在網站上的帳號」
- `content56.py:59` (Q75 matching, `text.md:1193`): 「賬號 b」 → 「帳號 b」
- `content56.py:132` (Q86 note, `text.md:1215`): 「自1月起能源賬單為2166英鎊」
→ 「自1月起能源帳單為2166英鎊」
- `content8.py:54` (Q128 note, `text.md:1299`): 「能源賬單漲至2166英鎊」
→ 「能源帳單漲至2166英鎊」
- Rendered: `svg/p5-youth.svg` (gloss, 1×), `svg/p8-test.svg` (Q75/Q86/Q128,
3×). The Q65/Q71 notes appear in `text.md` (site body) only — the P8
printed answers use the short form there, matching core-en. Fix in
`content56.py` + `content8.py` and re-render.

All three issues are Taiwan-usage wording in the Chinese explanation
layer; the English core layer is untouched by them (no core change
needed). After the fix, the edition must be re-rendered and re-proofread
a full round from scratch per SOP §8 rule 4.

**Verdict: NOT FINAL — 3 issues.**
