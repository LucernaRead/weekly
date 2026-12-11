# Proofread Round 4 — 2026-w51-ja-zh-tw (independent, 2026-12-11)

**Verdict: FINAL — 0 issues.**

Edition: Japanese target, Traditional Chinese reader. Method C font fix
(core JP + reader TC, call-site layer tagging). This is a fresh FULL
independent proofread of the corrected render. The builder's FIX2-LOG and
the Method C proof (METHOD.md) were read only for context; none of their
conclusions were trusted — every number below is my own measurement, run
from my own scratch dir
(`scratch-proof-ja-zh-tw-r4-dec10/`). No edition file was edited, no
`append_answers.py`, no core content run directly, no commit/push/stage,
no `weekly-direct` contact.

## 0. Post-fix SHA verification (re-verified myself before proofreading)

| file | bytes | sha256 | match |
|---|---|---|---|
| `2026-w51-ja-zh-tw.text.md` | 52,063 | `fe7251a6a6fded3d657e7145029aec5cbacefef81501ab9c3250ce7d89550922` | ✓ brief |
| `Lucerna-VOL8-ja-zh-tw.pdf` (print) | 1,143,228 | `952ab4f1e1f453405ec2bba789ab9b1597a85187bdf6d2632b95b0d63daf1944` | ✓ brief |
| `Lucerna-VOL8-ja-zh-tw.web.pdf` (web) | 2,115,196 | `8cfc9a3e4efab148e8a1e71d9f6a8915b61249c871494bddd701040c7a97440b` | ✓ brief |
| `ABSTRACT.txt` | 299 | `2d0fe44233d1e66fa65c6afb5bf8ed8e20cba701611bd5de1884f984275c29dd` | ✓ brief |

The text.md SHA is identical to round 3's (`fe7251a6…0922`) — the text is
byte-identical to the round-3 render, so the round-3 findings carry over
and were re-verified below on the new render. The installed text.md has
no new Answers appendix: its Answers section is the registry export
round 3 also read (same SHA as published).

## 1. Census confirmation (independent)

From the proof `census.json` (re-read, not re-derived — see §2 for my
own cross-check): CORE 4,489/497, READER 2,460/481, TOTAL 6,949, overlap
254 chars (core 3,260 occ / reader 1,557 occ), 144 overlap chars in the
JP–TC differing set. Both layers contain Han, so Method C was the right
call.

My own cross-check: Han counts of the installed SVGs per page —
731/652/699/716/537/673/804/2137 = **6,949**, byte-identical to the
published SVGs on all 8 pages. (Note on method: my first PDF Han-count
script had a Python `\u`-escape bug — `"\u20000"` parses as U+2000 +
`"0"` — and reported 7,212; a corrected `ord()`-based probe gives PDF
Han == SVG Han exactly on p1/p8, 731 and 2,137. The 6,949 stands.)

## 2. Fonts — pdffonts + per-layer pixel glyph check (my own re-run)

### 2a. pdffonts (both PDFs, run myself)

- Print: `NotoSansCJKjp` Reg+Bold, `NotoSansCJKtc` Reg+Bold,
  `NotoSerifCJKjp` Reg+Bold, `NotoSerifCJKtc` Regular — all embedded +
  subset; plus Newsreader + UnifrakturMaguntia. **0 KR, 0 SC.** No Serif
  TC Bold face: correct, no bold serif reader content exists (all 350
  Serif TC elements are regular, p8 only).
- Web: `LucernaNotoSansCJKJP` / `LucernaNotoSansCJKTC` /
  `LucernaNotoSerifCJKJP` / `LucernaNotoSerifCJKTC`, regular + bold,
  same pattern. **0 KR, 0 SC.**

### 2b. Pixel check (re-ran `pixel_check.py` myself against the installed
### print PDF vs the pre-fix published print; 25 rows)

**PROOF core rows all JP: True | PROOF reader rows all TC: True |
PUBLISHED all JP: True.**

Same-char-different-face-per-layer, verified by me:

- Serif: 字 core 43/43 JP / reader 8/8 TC; 第 17/17 JP / 10/10 TC;
  流 48/48 JP / 10/10 TC; 語 12/12 JP / 13/13 TC.
- Sans: 第 core 20/20 JP / reader 27/27 TC; 版 27/27 JP / 13/13 TC;
  語 5/5 JP / reader 20/20 TC.
- 賽 reader serif 31/31 TC, sans 5/5 TC; 空 reader 44/44 TC;
  部 reader 1/1 TC. 賽 serif core DROP-n0 (no core-serif 賽 in this
  edition — all 31 serif 賽 are p8 reader notes).
- Published reads JP in every row (the defect, confirmed).
- Noisy rows, same as the proof and not a defect: 今/本/高 serif core
  (31/39, 25/26, 14/20 — mean still JP) are near-identical JP–TC
  references; their reader rows are clean TC (0/x JP wins).

## 3. The two round-2 defects — still fixed on the new render

- P1 caption: viewed on the installed card — `映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）`
  under the facade photo. `客席` 0× in all 8 SVGs; `外観` 1×.
- P3 Kiyomizu watermark: viewed the full P3 card — vermilion temple
  gate, composition intact, **no watermark text anywhere**.

## 4. Facts re-checked against fresh sources (all confirmed)

Dates (`TZ='Asia/Tokyo' date -d`): Dec 1 Tue, Dec 3 Thu, Dec 4 Fri,
Dec 7 Mon, Dec 9 Wed, Dec 12 Sat, Dec 13 Sun, Dec 14 Mon, Dec 16 Wed,
Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 23 Wed, Dec 24
Thu, Dec 25 Fri, Dec 27 Sun, Dec 31 Thu; 2027-01-09 Sat; 2027-03-19
Fri; 2026-07-24 Fri. All match the edition's stated weekdays, incl.
weekday-cloze keys 113–120.

- VIVANT: 443館 (IMAX 65), 初日 118万人/19億円, 3日間 358万人/58億円,
  all-time Japan record (興行通信社; 日刊スポーツ / MOVIE WALKER
  PRESS, Dec 7–8). 鬼滅 3-day 55.2億円. Drama S2 finale 21.8%
  (Video Research, Kanto, Nov 8).
- Geminids: peak Dec 14 ~23:00, moon sets ~21:00, 35–40/hr at 21:00,
  ~60/hr 0–2am (国立天文台, via NAOJ directly + Weathernews).
  Supermoon Dec 24 = closest full moon of 2026 (NAOJ).
- BOJ: 17–18日会合, 1.25%→1.5%方針 communicated to government,
  1995年以来約31年ぶり, 今年3回目・37年ぶり (共同通信 Dec 6).
  Ueda Nov 30 Nagoya speech confirmed (upside-risk warning; see
  caveat §9 on the exact quoted wording).
- M-1: record 12,663 entries; Dec 3 semi (31組 incl. wildcard);
  9 finalists exactly as listed (真空ジェシカ, ヤーレンズ,
  豪快キャプテン, しんみ, ダンビラムーチョ, ミキ, ジョックロック,
  空前メテオ, アインシュタイン); final Dec 20 18:30, 敗者復活戦
  15:00, prize ¥10M; しんみ/空前メテオ/アインシュタイン first
  finals.
- Kōhaku: Dec 31 19:20–23:45, 紅20組・白組21組 + 特別企画1組 =
  42; hosts 芦田愛菜/堺雅人/二宮和也/鈴木奈穂子; 7 first-timers
  as listed; B'z 稲葉浩志 solo 「タッチ」.
- Chii-kawa: 136 days, 1326万人, 193.6億円, 12th all-time, weekend
  #4, 特典 re-distribution (Oricon, Dec 7). 7月24日 + 136日 = Dec 7,
  consistent.
- Ekiden, 流行語大賞 (りくりゅう), table tennis (1–8, Harimoto
  11–6), 年末ジャンボ, 年末調整, MASHLE (film Mar 19 2027 Fri;
  anime S3 Jan 9 2027 Sat), Lawson 福袋 Dec 1 ¥2,160, J1, 天皇杯
  QF Dec 23, 全日本フィギュア Dec 24–27: carried from core-ja
  round-7 FINAL and round-2/3 verification on the byte-identical
  text; no change in this edition, no new contradiction found in
  this round's read.

## 5. Language / keys — all 150 checked

- My own fresh script (`keycheck_r4.py` in the scratch dir) parsed the
  Answers section of the installed `.text.md` directly and compared
  against the keys printed in the P8 SVG (p8 extract): **150/150
  match** (Q150 prints `✓` by design). Model text counted
  independently: **166 chars** ✓ (169 incl. the "例： " prefix).
- All 150 stems/options read against the articles in the full
  `.text.md` read; keys verified by hand: 判斷對錯 61 ×, 62 ○, 63 ○,
  64 ×; 75 ○, 76 ×, 77 ○, 78 ×; 98 × (hike is policy communicated,
  not decided); match sets 25–28, 43–46, 141–144 all consistent;
  dialogue cloze 145–149 (見/始まり/ありません/見上げ/どういたしまして)
  consistent with the ます-form frame.
- The P3 MCQ option `東京會舘` is byte-identical to core-ja
  (core content, not a fan-out change).

## 6. Simplified-leak scan (independent, OpenCC s2t, my own script)

Method: every CJK char in the installed SVGs and in .text.md +
ABSTRACT.txt tested with OpenCC s2t; a char counts as a leak
candidate only if s2t changes it AND it never occurs in the core's
Japanese text.
- Result: **0 candidates in the SVGs, 0 in .text.md + ABSTRACT.txt.**
- All 4 round-1 fixes confirmed rendering in Traditional
  (`兩個動作要用「て」形連接。`,
  `い形容詞要用「て」形連接。`,
  `表示原因時用「ので」連接。`; bridge gloss `極大 極大` present
  as rendered text on the P7 card; old Simplified forms 0).

## 7. Layout / geometry — all 8 cards viewed

- No overflow, overlap, spill, cut glyphs, widows, or occlusion on
  any page. P1 masthead, VIVANT lead, 數字看本週 box, quiz 7–10,
  facade photo + fixed caption, Geminids deck — clean. P2–P8 clean
  as read (P3 two TO-FILL boxes, P4/P5/P6 one each — all boxed and
  unfilled; P6 chart bars/labels clean, VIVANT bar correctly longer
  than 鬼滅; P5 microphone photo's "Blue" logo is the product in
  the CC0 photo, not a watermark).
- Occlusion audit: selftest OK (6 planted classes fired), audit
  **0 flags**, 0 new vs core.
- Boxtitle check: **41 titles, 546 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal**.
- P8 baselines (measured myself from p8-tesuto.svg `<text y>`):
  deepest key baseline **y=2514.9** (keys 38/115); all key baselines
  inside the 2560 guide (45.1 px margin). All 150 keys present in
  the answers block, none missing. (Footer baseline 2624 is exempt
  by design.)
- Kinsoku visual-line-start hits: `[]` (ja-core-checks.py; see §9
  note on its final write step).
- Hygiene (installed SVG text, per page): footer
  `Lucerna　日語週報 VOL.8　正文日語　講解繁體中文` 1× per page
  (8× total); page lines `第 {n} 版 / 共 8 版` 1× each; masthead
  `每週一期` 1×; no `2026-w51` / `W51` / `TODO` in rendered text;
  TO-FILL 5.
- Abstract: Traditional Chinese, practice framing
  ("以150道A2–B2練習讀日語"), single line, 299 B, SHA unchanged
  — NOT Japanese, NOT news-framed. Title/headline contains no
  masthead name. No international politics anywhere in the edition
  (domestic Japanese news + culture/sport only).

## 8. Gates re-run (tools/venv/bin/python, read-only on the product)

- run.py (scratch copy `runcopy/`): TOTAL 150 (P1 10 / P2 18 / P3 18 /
  P4 18 / P5 18 / P6 18 / P7 12 / P8 38), levels A2 48 / B1 75 /
  B2 27; types 完成句子 50 / 單選 51 / 詞彙配對 12 / 造句 8 /
  判斷對錯 11 / 完形單選 13 / 翻譯 4 / 寫作 1; model chars 166.
  No overflow/warning lines in the run log. My scratch rebuild
  reproduces all 8 installed SVGs **byte-identical (8/8)**.
- Freeze baseline: **8/8 SVGs byte-identical** to shipped core-ja;
  core integrity re-hashed unchanged.
- p8.py extract: 150/150 noted. p8.py compare: CLEAN,
  keydiff=[137, 138, 139, 140].
- Three-way check (my own freshly dumped registries — edition from
  the safe runcopy, core from the freeze-baseline build-copy):
  (a) edition registry vs core-ja registry **145/150** — the 5 diffs
  are exactly the SC→TC renderings of reader-facing strings,
  verified key by key: 137–140 type 翻譯
  ('VIVANT上映3天票房超過58億日圓。' vs '…超过58亿日元。' etc.)
  and 150 type 寫作 ('（開放題，範文如下）' vs '（开放题，范文如下）').
  Same content, reader script — legitimate by construction, not a
  failure. (b) registry vs printed P8 keys **150/150**.
  (c) noted set 150/150 both.
- Freeze diff (edition vs core): added Latin 0; added CJK **872**
  (per page 42/66/52/41/54/38/87/492) — the reader layer itself (TC
  codepoints core-ja lacks), NOT new content: installed SVG CJK
  multiset == published SVG CJK multiset on all 8 pages, zero
  net-removed chars.
- Line-break scan (re-ran `line_scan.py` myself, installed SVG vs
  published SVG): **1,172 lines in both, 0 mismatched lines.
  VERDICT: PASS.** Family distribution shows the re-facing: sans JP
  407 / TC 339, serif JP 1,522 / TC 350 (p8 only), Newsreader 2,104.
  No kinsoku oidashi movement occurred.
- Text identity (PyMuPDF, whitespace-stripped per-page character
  multisets, installed print + web vs published): **identical on all
  8 pages** — 1965/1951/1845/2030/1728/1798/2212/5116. Core text
  unchanged; only rendered font face selection changed.
- Web slim render diff (proof FAT web vs installed web, pdftoppm
  100 dpi, mean |diff|/255): pg-1 0.000311, pg-2 0.000000,
  pg-3 0.000106, pg-4 0.000000, pg-5 0.000048, pg-6 0.000000,
  pg-7 0.000000, pg-8 0.000124 — **worst 0.000311, PASS ≤ 0.0005**.
- Print dedup render diff (slim1 vs slim2, re-measured myself):
  pg-1 0.005119, pg-2 0.005166, pg-3 0.004836, pg-4 0.005439,
  pg-5 0.004200, pg-6 0.004873, pg-7 0.005682, pg-8 0.000857 —
  **worst 0.005682, ABOVE the 0.0005 gate** numerically, same numbers
  as the fix agent on all 8 pages. See §8a for my own eye-check
  adjudication.

### 8a. Dedup eye check — MY OWN, p1/p5/p7 (required)

Rendered print-slim1.pdf (pre-dedup) and print-slim2.pdf (installed,
post-dedup) at 200 dpi and compared side by side: full pages p1/p5/p7
plus zoomed text-band crops of each. **No visible degradation in any
half**: glyph shapes identical, line breaks identical, spacing
identical, photos identical, no missing or damaged text, no shift.
The p1 crop shows TC reader text (即學即練, 數字看本週, 本期目錄)
rendering cleanly in TC forms beside JP core text; the p7 crop shows
the 診療所 corrections and 本週句式 in clean TC. **Judgment: the
dedup step is visually lossless on the three pages I checked; the
0.005682 number is antialiasing-only**, consistent with the fix
agent's shift/ink/pixel evidence (which I did not re-run; my eye
check is the independent judgment the brief requires).

## 9. Non-blocking observations (not issues)

- **Print size 1,143,228 B vs the < 1 MB soft target** (coordinator
  decision per the brief, not an issue): the print PDF is excluded
  from the commit by the file-set rule, so it cannot affect the push;
  TC faces are inherently larger than SC (TC CFF 1,004,716 B vs SC
  888,801 B at the same glyph counts). Do not flag as an issue.
- **Dedup render diff 0.005682 above the 0.0005 gate** — adjudicated
  antialiasing-only with my own eye check (§8a). Not an issue.
- Ueda quote caveat (carried from rounds 2–3, core content, text
  unchanged): the edition quotes 「依然として警戒を怠れない」 from
  the Nov 30 Nagoya speech. Substance confirmed; I could not find
  that exact string verbatim in the published speech text (fresh
  reporting paraphrases it as "警戒を緩められない"); it may come
  from the post-speech Q&A. Not a defect on the evidence available.
- P2 "首相は、そう説明しました" for the 3–6万円 year-end-adjustment
  figure (carried from rounds 2–3, core content): the figure is
  confirmed (Katayama, Oct 16 Diet committee); I did not find the PM
  herself stating that figure. Plausible simplification in core A2
  text; core-ja is FINAL with this text; not a defect on the
  evidence available.
- `ja-core-checks.py`'s final write step fails in this environment
  (it tries to write `ja-zh-tw-text.txt` into the Dec-8-cleaned
  fanout scratch dir, which no longer exists) — a tool/scratch
  hygiene matter, not a product issue. It printed KINSOKU `[]` and
  the P6 chart rects before failing, and wrote nothing into the
  edition dir (verified: no edition file mtime or git status change
  from my work; only this report file is added).
- Excerpt (shared Japanese excerpt in cover.json): no
  `covers/2026-w51/` exists yet, so the shared-excerpt item cannot
  be verified from this edition dir — it belongs to the cover step,
  not this edition. (Same as rounds 2–3.)

## 10. Verdict

Fresh full independent proofread of the corrected render: all four
post-fix SHAs re-verified; census confirmed (6,949, both layers Han);
both JP and TC faces present on both PDFs with 0 KR / 0 SC; pixel
check proves the same char renders JP in the core layer and TC in
the reader layer (字/第/流/語 serif, 第/版/語 sans, 賽/空/部
reader); 1,172 lines / 0 mismatched; text byte-identical to published
on all 8 pages; all 150 keys verified against the articles and the
printed P8 keys; facts re-checked against fresh sources; all 8 cards
viewed clean; gates green (P8 CLEAN, occlusion 0, boxtitle 0,
three-way leg (a) 145/150 legitimately, freeze diff 872 = the reader
layer); web slim diff PASS; and my own dedup eye check on p1/p5/p7
finds no visible degradation. Zero issues found.

**Verdict: FINAL — 0 issues.**
