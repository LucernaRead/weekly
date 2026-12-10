# Independent proofread round 5 — 2026-w51-nl-zh-tw

Independent proofreader (R5, different person from the FIX5 fixer). Date:
2026-12-10. Edition: Dutch target, Traditional Chinese reader (VOL.8).
FIX5 build (SC→TC font correction only: `svglib.py` TTC index 2→3).
All checks re-run from scratch on the FIX5 files; nothing taken on trust
from the fix agent's log, from R4, or from the sweep report. Kinsoku sweep:
not applicable (zh-tw reader, no Japanese text); Chinese line-break rules
used instead (see §2).

**Verdict: FINAL — 0 issues.**

## 1. SHA verification — all four match the brief exactly

| File | Size | SHA-256 | Match |
|---|---|---|---|
| `2026-w51-nl-zh-tw.text.md` | 42,801 B | `08f95cc8882ab39d9f61780745e4ca4a9fdcd73b9aa4575d8ff5b91a3fdc4c59` | ✓ |
| `Lucerna-VOL8-nl-zh-tw.pdf` (print, slim) | 808,575 B | `7697dd68f2b99c5db6e650c94700d215bcd65e6ef8109479a92e0ea8582a67de` | ✓ |
| `Lucerna-VOL8-nl-zh-tw.web.pdf` (web, slim) | 913,915 B | `9672b8ab17f97cffa7c77ecb8c82aca007ea4c47e190887be9a3f9ab0d39e67a` | ✓ |
| `ABSTRACT.txt` | 381 B | `0d94c8a563e464b5e17f29ac95ab63aa752a26fc7281e691499e9706c76b692a` | ✓ |

ABSTRACT.txt: Traditional Chinese, one line, no ASCII double quotes, real
topics (Buma, Top 2000, Eredivisie, Serious Request, fatbike,
Belastingplan) + A2–B2 + 150 exercises. ✓

## 2. FIX5 — font correction verified from scratch

- `svglib.py` diff vs the fixer's pre-fix backup: exactly the six
  font-face lines (11/15/25/49/52/76–77, `_sc_index`→`_tc_index`,
  `endswith("SC")`→`endswith("TC")`, families → Noto Serif/Sans CJK TC).
  No other source file differs. ✓
- `2026-w51-nl-zh-tw.text.md` byte-identical to the pre-fix backup
  (42,801 B, same SHA); `registry.json` SHA unchanged
  (`4c7cab7b556bf3895fbe579286158383d58d219d8694d62754956115de200272`).
  No source string was rewritten; answers set unchanged (§6). ✓
- `pdffonts` print: 4 merged CJK faces
  (`NotoSansCJKtc`/`NotoSerifCJKtc` Regular + Bold), **0 CJK SC**.
  Web: all CJK faces `LucernaNoto*CJKTC-*`, **0 CJKSC**. ✓
- SVG census: 380 `font-family="Noto Sans CJK TC"` + 336
  `font-family="Noto Serif CJK TC"` (716 total), **0 SC**. ✓
- `pdfimages -list`: print 8/8 JPEG (DCTDecode), web 8/8 JPEG. ✓
- Text layer: print raw text == pre-fix print text, byte-identical
  (52,198 B); `pdftotext -layout` print == web, byte-identical
  (113,174 B); web raw is 52,197 B. The 1-byte gap is a single extra
  blank line in print at line 10 (0-indexed 9, P1 masthead area) —
  verified at the identical position in the pre-fix pair, and pre-fix
  web == post-fix web byte-identical. Pre-existing webpdf.py artifact,
  not a regression. ✓
- **Pixel proof — independent recount, own script** (sweep method:
  each distinct CJK char in the pre-fix web text rendered with Noto
  Serif CJK Regular TTC index 2 vs 3 at 60 pt, any pixel difference):
  **176 distinct chars / 908 occurrences**. The differing-char set is
  identical to the fixer's `differing-chars-web.json`, and per-char
  occurrence counts match exactly. **Adjudication: the fixer's
  176/908 is confirmed; the sweep's 171/899 is the outlier.** The
  sweep report does not publish its per-edition char list, so the
  exact cause of its 5-char / 9-occurrence shortfall cannot be
  determined from available artifacts; two independent runs with the
  stated method agree exactly at 176/908, and the count only
  quantifies the defect — the fix itself is proven by the font
  evidence above plus the visual check below.
- Reference diffs (own renders, Noto Sans CJK Regular 60 pt,
  full-canvas mean abs diff / 255): 週 0.0292, 聖 0.0277, 過 0.0242,
  閣 0.0033. Same ordering and magnitude pattern as the fixer's
  (0.0681 / 0.0541 / 0.0545 / 0.0083); the fixer's values are ~2.3×
  larger, i.e. a different normalisation window, not a different
  glyph result. Conclusion identical: 週/聖/過 differ substantially,
  閣 is near-identical.
- **Visual TC proof on the shipped cards (own crops, own SC/TC
  reference renders):** 週 in P1 `每週一期`, 過 in P4
  `用過去時補全。`, and 聖/誕/會 in P1 `聖誕休會。` all render in
  Traditional forms — two-dot 辶 on 週 and 過, matching the TC
  reference, not the one-dot SC reference. ✓
- **Line-break scan — own script** (parse shipped SVGs, group
  `<text>` runs by exact y into visual lines with PIL-measured run
  widths, split columns on > 30 px gaps; Chinese rules only:
  `。、，．！？：；）」』】》` must not start a line,
  `（(［｛〈《「『【` must not end one): **387 CJK-bearing segments,
  0 violations** — the segment count reproduces the fixer's exactly.
  The P3 `用現在完成時補全（` case is confirmed a non-violation:
  the full visual line is `用現在完成時補全（hebben/zijn）。`
  (also seen on the P3 card), （ mid-line. ✓
- **Simplified scan — own curated SC-only probe set** (chars whose
  proper Traditional form is always different: 讀說語馬龍發頭過
  這還進遠運連讓邊風雲電廣廠產廳歷壓憂慶義習飛氣為門問
  間開關東車軍農寫買賣與專業樂歡觀現理認識話誠請課誰調
  謝動會傳轉輪軟輕輩輛較輔圖畫歸當盡應並從眾復劉齊齒龜
  彎龔): **0 hits** in text.md, print text layer, web text layer,
  all 8 SVGs, and ABSTRACT.txt. ✓

## 3. Resume-build / gates re-run from scratch

- `run.py` re-run on a scratch copy of the edition sources: rc=0,
  TOTAL 150 (A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38;
  types 完成句子 64 / 單選 45 / 詞彙配對 8 / 判斷對錯 7 / 造句 8 /
  完形單選 13 / 翻譯 4 / 寫作 1), 0 `!!` overflow markers; all 8
  SVGs + registry.json byte-identical to shipped. No render.py run
  (not needed: the shipped cards were the visual evidence); render
  lock never claimed, fr grid untouched. Memory stayed ≥ 500 MB
  available throughout (lowest observed 510 MB at start). ✓
- `p8.py compare` (core vs edition P8): **CLEAN**, missing=[]
  extra_count=0 uncertain=[] keydiff=[48, 124, 137, 138] — the
  expected set (FIX3 48/124 + inherited conversion keys 137/138). ✓
- `freeze.py diff --strict-cjk`: TOTAL added CJK 996 (unchanged from
  R3/R4), added Latin strings 12. The tool labels this
  "STRICT-CJK FAIL" because any added CJK fails its strict flag; the
  content is the expected reader-layer replacement (core-nl ships a
  Simplified-Chinese reader layer; this edition replaces it with
  Traditional). **My own adjudication** (opencc s2t multiset
  comparison of added vs removed strings, per page): **0 unexplained
  added, 0 unexplained removed.** Residuals, all explained:
  footer swap (`LUCERNA DUTCH WEEKLY` → `LUCERNA ` +
  `荷蘭語週刊 正文荷蘭語 講解繁體中文`, 8 pages); F2
  `tegen José Marquês` → `tegen José Marques`; FIX3 `48. A — ` /
  `124. A — ` / `0–1 ` → `48. B — ` / `124. B — ` / `1–0 `; Q105
  merged run `105. zullen — wij + zullen: zullen horen` (ASCII
  colon) replacing the two split runs; opencc conversion artifacts
  (纔/裏/公佈) where the edition correctly uses the Taiwan forms
  才/裡/公布. No Dutch article string added or removed. ✓
- `occlusion_audit.py` (real run, selftest OK — all 6 planted classes
  fired, clean controls silent): **0 flags, NEW vs core: 0**. ✓
- `boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** — P4
  `SPEELRONDE 16: NOG ONBEKEND` +40.5 px right, inherited from core
  (core-nl run itself: same title, same +40.5 px, as a DEFECT there).
  Extends into blank margin, overlaps nothing (confirmed on the P4
  card). ✓
- `spill_sweep.py`: **1 SPILL, 90 OBSERVE** — the SPILL is the P2
  facts-box last line `lijnnummers IC, ICD en S.`, +7.77 px below
  the box bottom at x=1461.5 y=1107.5, identical at identical
  coordinates in core-nl (core run: same 1 SPILL / 90 OBSERVE).
  Lands on plain white paper, overlaps nothing (confirmed on the P2
  card). ✓
- `style_check.py` (print PDF + svg/): exit 0. Badges 144 total
  (A2 44 / B1 71 / B2 29), per page 10/15/18/18/18/18/12/35, **no
  mismatches**, badge non-ASCII none; min font P1–P7 11.62 pt,
  P8 10.12 pt; paper #fbfaf6 present. ✓
- `pdftotext -layout` print vs web: **byte-identical** (113,174
  bytes each). Both PDFs 8 pages, 1462.5×2025 pt. ✓

## 4. FIX3 / FIX4 survive (re-verified)

- Q48/Q124 keys B in every layer: registry, text.md appendix
  (48. B / 124. B), P8 SVG printed keys (`p8.py extract`: edition
  150/150 noted; Q48 prints 'B', Q124 prints 'B'), print + web PDF
  text layers. Stale "48. A" / "124. A": 0 occurrences in either PDF
  text layer. Q47 stays B. Q62 "Niet waar" re-verified: the stem
  says Feyenoord *won* 1–0, the article says they *lost* 1–0, so
  the key is correct under either notation reading. ✓
- FIX4 paragraph present at text.md line 763 and printed in full on
  the P7 card between the B1 intro and the bridge line
  ("Let op: zullen verandert met het onderwerp. … «Morgen ga ik
  naar de kerstmarkt.»"). Item 150 intact in its ✓ form:
  `150. ✓ 範文見本版 H 區（98 詞）`. ✓
- F2 fix survives: `Marquês` 0× / `José Marques` 1× in text.md,
  P4 SVG, print + web text layers; core-nl still `Marquês`
  (correct — in-map fix only). ✓

## 5. Full read + fact checks

- Read all of `2026-w51-nl-zh-tw.text.md` (1022 lines) end to end.
- Weekdays re-verified with `date -d` (Europe/Amsterdam): Fri 20 Nov,
  Mon 23 Nov, Mon 30 Nov, Tue 1 Dec, Wed 2 Dec, Fri 4 Dec, Sun 6 Dec,
  Mon 7 Dec, Tue 8 Dec, Fri 11 Dec, Sat 12 Dec, Sun 13 Dec, Mon 14 Dec,
  Tue 15 Dec, Wed 16 Dec, Thu 17 Dec, Fri 18 Dec, Sat 19 Dec, Sun 20 Dec,
  Thu 24 Dec 2026; Sun 29 Nov (1st Advent), Sun 20 Dec (4th Advent —
  Advent Sundays 29 Nov, 6, 13, 20 Dec ✓); Sun 3 Jan, Mon 4 Jan 2027,
  Sun 28 Feb 2027 — all match the edition's claims. ✓
- Internal arithmetic: PSV 35 / Ajax 32 / Twente 30 / Heerenveen 30 /
  AZ 27 / Feyenoord 26, "zes clubs, negen punten verschil" (35−26=9) ✓;
  Belastingplan Tweede Kamer 76–74 = 150 ✓; chart 41+29+18+12=100,
  41+29=70 ✓; 2000−19=1981 ✓.
- Spot-checked the VVD "negen senatoren" claim (P6) against live
  sources: confirmed — VVD holds 9 of 75 Eerste Kamer seats
  (Wikipedia "Senate (Netherlands)": Government VVD (9); Belastingplan
  coverage: "De negen VVD-senatoren"). ✓
- TO-FILL: literal string 0× in text.md. All previews present as
  previews, none silently filled: Top 2000 top 10 ("nog niet vast —
  je leest hem in VOL.9", P3), full list Mon 14 Dec (result to VOL.9),
  Belastingplan vote Tue 15 Dec (preview P1/P6, result to VOL.9),
  MD16 results (`SPEELRONDE 16: NOG ONBEKEND`, "De uitslagen lees je
  in VOL.9"), reader letters (editor's example from Joris + disclosure
  + VOL.9 promise, P7), Christmas holidays Sat 19 Dec–Sun 3 Jan
  (P1/P2). ✓
- Traditional vs Simplified: zero leakage (§2 simplified scan). The
  P5 `爲` (U+7232) in `爲 Serious Request 點歌` is a legitimate
  Traditional variant, not Simplified. ✓
- Fullwidth colons: 15 in text.md, all legitimate Chinese punctuation
  inside Chinese prose. Zero fullwidth colons inside any Dutch
  fragment. Q105 prints ASCII colon in both PDFs and the P8 SVG. ✓
- P7 golden sentences: 8/8 verbatim from this issue with correct page
  attributions (P1×2, P2×2, P3, P4, P5, P6) and Chinese translations;
  BRIEVEN VAN LEZERS letter is the labelled editor's example,
  in-column, tight to the quote. ✓
- P6 chart disclaimer "OEFENDATA — verzonnen cijfers" present in
  Dutch and Chinese. ✓
- No internal labels / week numbers / language codes inside the
  printed pages (the single grep hit for "cover" is the legitimate
  Dutch word in "brengen covers uit de Top 2000", P3). Footer reads
  `De Lucerna 荷蘭語週報 VOL.8 LUCERNA 荷蘭語週刊 正文荷蘭語
  講解繁體中文`. ✓
- Core-level factual claims already FINAL'd in core-nl were not
  re-litigated in this round; nothing in FIX5 touched them, and the
  freeze diff proves the Dutch article text is byte-identical to
  core-nl (§3).

## 6. All 150 answers re-verified (own three-way script)

Registry keys vs text.md Answers appendix vs printed P8 keys
(`p8.py extract`): **0 diffs for Q1–149**; Q150 prints '✓';
numbering 1–150 complete, none missing or duplicated. Every answer
was additionally checked against its stem/article in the full read
(§5): P1 quiz (Q7 B, Q8 B, Q9 A, Q10 B), P2–P7 exercises (incl.
matching Q25–28 a/b/c/d and Q141–144 a/b/c/d, perfectum forms,
als-sentences, Q105 merged run), P8 A–H (incl. Q113–120 date/number
blanks, Lisa reading Q129–132, sentence building Q133–136,
translations Q137–140 with the TC full-sentence keys, dialogue
Q145–149). Chart arithmetic, 76–74 vote, and 35−26=9 re-verified
above. Model essay: 98 whitespace tokens (96 word tokens + 2
em-dash tokens), inside the 80–100 range; "98 詞" marker correct
under the builder's whitespace-token count. No new key issue found.

## 7. Issues

None.

## 8. Card review (all 8 viewed at full size)

- **P1:** clean. Masthead, headline, agenda, contents, word of the
  week, Binnenhof 1934 photo + caption/credit, Raad van State box,
  In het kort, Bliksemquiz; footer correct; no overflow/overlap.
  週 in `每週一期` renders TC (two-dot 辶, §2 crop).
- **P2:** clean. Westertoren photo matches caption; exercises 11–28
  all present. The inherited spill line (`lijnnummers IC, ICD en S.`)
  sits just below its box bottom on plain white paper, readable,
  overlapping nothing.
- **P3:** clean. Canal-boat photo matches the Light Festival caption;
  exercises 29–46 present. (Large white gap in column 3 below
  LEZEN EN LUISTEREN is core-identical layout whitespace, not a
  defect.) `用現在完成時補全（hebben/zijn）。` renders on one line.
- **P4:** clean. 1912 Oranje team photo matches caption; darts
  paragraph prints `José Marques` with unchanged line breaks; Q48
  stem renders cleanly with options unchanged
  (`A. 0–1 · B. 1–0 · C. 1–1`). The inherited boxtitle overflow
  (`SPEELRONDE 16: NOG ONBEKEND`, +40.5 px) extends into the blank
  right margin, overlapping nothing. 過 in `用過去時補全。` renders
  TC (two-dot 辶, §2 crop).
- **P5:** clean. Robinson island photo (palms + blue bay) matches
  caption; exercises 65–82 present.
- **P6:** clean. Chart bars 41/29/18/12 with labels + invented-figures
  disclaimer; cyclists photo matches caption; fatbike 3-kenmerken
  box; exercises 83–100 present.
- **P7:** clean. The restored paragraph prints in full between the
  B1 intro and the bridge line, with no reflow damage to neighbouring
  blocks. 8 golden sentences verbatim with translations + page
  attributions; BRIEVEN VAN LEZERS example letter labelled,
  in-column, tight to the quote; bookshop photo matches caption;
  VOLGENDE WEEK band; exercises 101–112 present. Q105 prints with
  ASCII colon.
- **P8:** clean layout. Sections A–H all present; fountain-pen photo
  matches caption; model essay present; ANTWOORDEN lists all 150
  answers by page; "48. B — 費耶諾德客場 1–0 負於威廉二世" and
  "124. B — 費耶諾德客場 1–0 負於威廉二世" render cleanly with clean
  neighbours; "150. ✓ 範文見本版 H 區（98 詞）" present; answers
  block ends well clear of the footer.

## 9. Observations (non-blocking, for the coordinator)

- WEEKLY-KIT.md still carries the fix1 SHAs; FIX5-LOG.md is the
  authoritative record for this build. The KIT should be brought
  current at insert time, not by editing it here. The pinned
  `pdfBytes`/`pdfSha256` must be updated via the normal insert/lint
  flow when the edition is (re-)inserted (new: print 808,575 B,
  `7697dd68…a67de`; web 913,915 B, `9672b8ab…e67a`).
- The same Q48/Q124 key error persists in core-nl and the other 10 nl
  editions (core untouched by design). A sweep of those is for the
  coordinator to decide.
- `append_answers.py`'s `key.startswith("(")` test misses fullwidth `（`
  (registry entry 150). If the append script is ever re-run for this
  edition without first fixing that test, item 150 regresses to
  `（開放題，範文如下）`. Worth a one-line fix in the shared tool, for
  the coordinator to decide.
- The two inherited core quirks (P4 boxtitle +40.5 px, P2 spill
  +7.77 px) are defects in core-nl itself; they are not this
  edition's to fix in-map.
- Pixel-proof adjudication note: the sweep's 171/899 could not be
  reproduced — its per-edition differing-char list was not published,
  so the exact cause of its 5-char shortfall is undetermined. Two
  independent runs with the stated method (fixer + this round) agree
  exactly at 176/908, set and per-char counts included.

## 10. Scratch logs (independent R5 runs)

All in
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-zh-tw-r5-dec09/`:
`print-r5.txt` / `web-r5.txt` / `print-layout-r5.txt` /
`web-layout-r5.txt` (pdftotext extracts),
`pixel-recount-r5.py` + `differing-r5-web.json` (pixel proof),
`linebreak-scan-r5.py` + `linebreak-r5.json` (line-break scan),
`p8-compare-r5.json`, `p8-extract-ed-r5.json`,
`freeze-diff-r5.json`, `occlusion-r5.json`,
`run-r5.log` + `rerun/` (scratch build copy; shipped SVG/registry
hashes in `shipped-svg-sha.txt`), `boxtitle-r5.log`,
`boxtitle-core-r5.log`, `spill-r5.log`, `spill-core-r5.log`,
`style-r5.log`, `crop-zhou-p1.png` / `crop-guo-p4.png` /
`crop-sheng-p1.png` (TC glyph crops), `ref-sc-tc.png` (SC/TC
reference renders).
Nothing in the edition dir was modified except this report.
