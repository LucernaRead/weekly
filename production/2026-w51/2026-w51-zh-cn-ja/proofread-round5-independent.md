# Proofread — Round 5 (independent): W51 2026-w51-zh-cn-ja correction

**Verdict: FINAL — 0 issues.**

- **Edition:** `2026-w51-zh-cn-ja` (target zh-cn, reader ja), VOL.8, 2026-12-14–2026-12-20
- **Proofreader:** independent (did not build or fix this edition). Round 5, 2026-12-11.
- **Checked on:** the corrected render — Method C font fix (core SC + reader JP, call-site layer tagging). Print PDF, web PDF, 8 SVGs, 8 rendered cards (each opened and looked at), `.text.md`, FIX3-LOG, METHOD.md, core-zh-cn (untouched). Builder's, fix agent's and coordinator's claims were re-verified, not taken on faith.
- **Scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-cn-ja-r5-dec10/` (own census run, own pixel/line/kinsoku/key/three-way scripts, gate logs, dedup comparison sheets + 100%-scale zoom crops).
- **Context:** edition already PUBLISHED. Round 4 was FINAL — 0 issues on the pre-fix render. This round re-proofs the corrected render in full and re-confirms the round-4 findings still hold. No edition file was edited; `append_answers.py` was not run; no commit/push/staging/`insert.py`/`index.json`/weekly-direct contact.

## 1. Artifacts verified (SHAs measured by this proofreader)

| Artifact | Size | SHA-256 | Task value |
|---|---|---|---|
| `2026-w51-zh-cn-ja.text.md` | 49,324 B | `7a93405efcab93f7677334d62f7328c62c55ab2d088ebe41a883392179a534f0` | match ✓ |
| Print PDF `Lucerna-VOL8.pdf` | 1,141,974 B | `4a69e32aefde251a4141a3f1eeef275a5cf5546b902aa421a5208d3daf0ade85` | match ✓ |
| Web PDF `Lucerna-VOL8.web.pdf` | 2,398,447 B | `3446a338b0e80a156c9325e1bb9e86792215770fbc05bf1df15c4ccdaa11bba1` | match ✓ |
| `ABSTRACT.txt` | 367 B | `eb75b61b84a9666a66abbe7047d0aba6a9a55cf81a6057ff7829dc2b614c640a` | match ✓ |

All 4 SHAs match the task values exactly. 8 pages each. The installed `text.md` is byte-identical to the published one (same SHA, 49,324 B) — no Answers appendix was added; it carries only the Answers section it always had.

## 2. Census (re-run by this proofreader from a private copy of the proof census)

Re-ran the proof `census.py` (v2, repointed to my own scratch; the build copy verified byte-identical to the methodc pristine copy except regenerated `__pycache__`). Reproduced **exactly**:

- **CORE 6,989 occ / 746 distinct; READER 1,909 occ / 361 distinct; overlap 197 chars (core 3,318 / reader 1,180 occ); 91 overlap chars in the JP–SC differing set; `JP_FORM'` 130 chars; `SC_TERMS` 48 auto + 9 hand; 515 rendered source strings; 233 mixed strings.**
- Both layers contain Han, so Method C (per-layer fonts) was the right call. (Note: my first run used a renamed script file, which broke the census's `caller_file()` detection — P8 keys fell into plain `para` and the totals came out wrong. Renaming the copy back to `census.py` reproduced the proof numbers exactly, including per-method layer counts and the overlap char set. The wrong first run was discarded, not reported.)

## 3. Fonts (independently re-verified)

- **`pdffonts` print:** `NotoSansCJKsc-Bold/Regular`, `NotoSansCJKjp-Bold/Regular`, `NotoSerifCJKsc-Bold/Regular`, `NotoSerifCJKjp-Regular` (1 merged subset each) + Newsreader + UnifrakturMaguntia. **SC + JP, 0 KR, 0 TC.**
- **`pdffonts` web:** `LucernaNotoSansCJKSC-Bold/Regular`, `LucernaNotoSansCJKJP-Bold/Regular`, `LucernaNotoSerifCJKSC-Bold/Regular`, `LucernaNotoSerifCJKJP-Regular` + Newsreader + UnifrakturMaguntia. **SC + JP, 0 KR, 0 TC.**
- **Pixel check (own re-run of the proof `pixel_check.py`, repointed: proof = installed print, published = pristine pre-fix print): 10/10 rows decisive.** Installed print core rows all SC, reader rows all JP; published reads SC in every row (the defect). Same-char-different-face-per-layer confirmed for all four demo chars:

| char | family | core (n, verdict) | reader (n, verdict) |
|---|---|---|---|
| 第 | serif | 52 SC | 4 JP |
| 入 | serif | 10 SC | 10 JP |
| 数 | serif | 75 SC | 11 JP |
| 空 | sans | 5 SC | 79 JP |
| 第 | sans | 14 SC | 8 JP |

- Kana/Latin routing unchanged (Newsreader spans identical in the line scan; no Latin/Kana face changes).
- SVG source itself shows the split (e.g. P7 y=465.4: `量詞`/`大切` in `Noto Sans CJK JP`, `一个词元` in `Noto Sans CJK SC`).

## 4. FIX2 / FIX1 fixes re-verified still intact on the new render

- **P1 FIX2 reword:** `贺岁档里，还有复联5：《偷偷藏不住》` present on the P1 card (col 2, first line); old string `贺岁档里，不只有复联5` occurs 0× in `.text.md` and print/web text.
- **P7 FIX1 B2 para:** `2026年の流行語トップ10は、まさにその年のスナップショットです。10のうち5つはAIに関係しています——词元、手搓、××友好型、新大众××、一人公司。` present on the P7 card.
- **P6 FIX1 gloss:** `报名人数— 志願者数· bàolùbǐ 报录比— 志願者数と入学者の比率` present on the P6 card.
- **Q98 key note:** P8 answers print `98. d — 报录比 = 志願者数と入学者の比率、d`, matching the gloss.

## 5. Gates (all re-run by this proofreader, tools venv python)

| Gate | Result |
|---|---|
| `run.py` (render lock claimed 09:16:52 UTC, released 09:17:10 UTC, owner.txt only; memory available 998 MB) | **TOTAL 150** (A2 60 / B1 64 / B2 26; by page 10/18/18/18/18/18/12/38; types 完成句子 69 / 单选 49 / 词汇配对 20 / 完形单选 11 / 写作 1), **0 overflow**, rc=0; re-run reproduced all 8 SVGs **byte-identical** |
| Freeze baseline (`tools/freeze.py baseline`, core-zh-cn) | **8/8** SVG SHA match; shipped core SVGs unchanged by the run |
| Freeze diff (`--strict-cjk`) | rc=1 (expected: Japanese explanations add CJK). **Added CJK 4,610; added Latin 152** — identical totals to R3/R4. Explanation-layer only, no core-article loss |
| p8 extract | **150/150** noted set |
| p8 compare (`tools/p8.py compare --total 150`) | **CLEAN** — core 150 noted, edition 150 noted, missing=[] extra=0 keydiff=[] |
| Three-way key check (own script `threeway_r5.py`, registry regenerated in-process from current build sources) | (a) registry vs core registry **150/150**; (b) registry vs keys printed in current P8 SVG **150/150** (Q150 prints `✓` by design); (c) noted set **150/150**; (d) registry vs installed `text.md` Answers **149/149** (excl. Q150) |
| Occlusion audit (`tools/occlusion_audit.py`) | selftest OK (all 6 planted classes fired, clean controls silent), real run **0 flags** |
| Boxtitle (`tools/boxtitle_check.py`) | 65 titles, 909 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** |
| Spill sweep (`tools/spill_sweep.py`) | **0 SPILL, 194 OBSERVE** — every OBSERVE is a neighbouring element (ABOVE/BELOW/SIDE at 24–60 px), none a real spill. (194 vs R4's 106: Method C splits runs into more elements, hence more neighbour candidates; the gate is SPILL count.) |
| Text layer (print vs web, PyMuPDF whitespace-stripped char multisets) | **identical on all 8 pages** — 2086/1878/1824/2087/1608/1764/2104/4855, exactly the pre-fix baseline. No text change. (`pdftotext` raw/layout may differ by reading order from run-splitting; the multiset is the check.) |
| P8 baseline | Last body span bottom 1895.62 pt, footer 1968.00 pt, **spare 72.38 pt**. P8 min font 9.98 pt (≥ 9.75 required); per-page minima [10.50, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.98] — matches R2–R4 |
| Web render diff (own script, PyMuPDF @100 dpi, FAT web vs installed slim web) | Worst **0.000347** (p1 0.000347, p2 0.000169, p3 0.000101, p4 0.000099, p5 0.000084, p6 0.000000, p7 0.000038, p8 0.000076) — **PASS ≤ 0.0005**. (The fix agent's pdftoppm figure was 0.000153; same order, different rasterizer; p6 is 0.000000 in both — the image-less page.) |
| Line-break scan (own re-run of proof `line_scan.py`, pristine SVGs vs new SVGs) | **1,148 lines, 0 mismatched — PASS.** New families: Sans JP 555 elements, Serif JP 500 elements (was 0 JP). No line moved, no reflow. |

## 6. Kinsoku sweep (own scripts, fresh — NOT FIX1's, FIX2's, or the proof's)

- **Pass 1 (rounded-y grouping): 1,148 visual lines, 6 raw flags** — all P8 deliberate markers: 1 dialogue turn marker (y=1259.1 `— 12月16日看什么电影？…`) and 5 `— 第Nページ —` answer-key section headers (merged with adjacent answer lines by the grouping).
- **Pass 2 (stricter: 4-column bucket + y clustering, gap ≤ 2.0 px): 1,437 visual lines, 41 raw flags.** Every flag adjudicated by SVG line dump as a bucket/wide-line fragmentation artifact, not a violation:
  - P4 y=656.8 `…全球锦标赛（` — the full visual line is `（PMGC）和PUBG全球锦标赛（PGC）总决…`; the `（` is mid-line, split by my column bucket at x=989.
  - P6 y=1512 `…教育部（` — full line `…数据来源：教育部（2026年11月13日公布）。报名人数不是录取人数…`; `（` mid-line (same as R4).
  - P7 y=465.4 / 495.1 `…词元（` / `…流行语（` — full lines `量詞も大切です：一个词元（1トークン）、一句流行语（1つの流行語）、一部手机（1台のスマホ）。`; `（` mid-line.
  - P4 schedule fragments (`–北控，吉林–广厦…`, `–北京`, `–辽宁…`) — fragments of the full-width schedule lines (`12月14日星期一：广州–北控，…`); `–` mid-line (same as R4).
  - Remaining `：`/`——`/`、`/`。`/`）` fragments — continuations of single visual lines split across columns by the bucketing.
  - P8 flags — the 8 `— 第Nページ —` headers + 3 dialogue turn markers, all deliberate.
- **No line anywhere starts with 》 or 〉 or a small kana; no line ends with a genuinely dangling opening bracket. 0 real violations.** The line scan (§5) independently proves no line changed vs the pristine SVGs, which R4 swept clean.

## 7. Dedup eye check (own, required — p1/p5/p7 at 200 dpi)

- **Method:** pdftoppm (poppler) renders of the pre-dedup slim print vs the installed dedup print at 200 dpi; stacked same-region comparison sheets + 100%-scale zoom crops (`dedup-p{1,5,7}-compare.png`, `dedup-p{1,5,7}-zoom.png` in scratch). 200-dpi mean |diff|/255: **p1 0.001490, p5 0.001147, p7 0.002607** — same magnitude as the fix agent's p3 0.001499, shrinking with resolution vs the 100-dpi 0.0035–0.0073, the signature of edge rasterization, not wrong/missing glyphs.
- **Eye judgment: NO visible degradation on any of the three pages.** In all three zoom crops, top (slim) vs bottom (dedup) show identical characters, identical layout and line breaks, no missing/shifted/wrong glyph; at 100% scale the two halves are indistinguishable. The text layer is byte-identical (§5) and the line scan is 0-mismatch, so no reflow occurred.
- (Method note: my first comparison used PyMuPDF renders and read exactly 0.000000 — MuPDF's rasterizer renders both font subsets identically, so it cannot see the hinting difference. I discarded it and redid the check with pdftoppm, which shows the real, antialiasing-level diff consistent with the fix agent's numbers.)

## 8. Full read of text.md (1,417 lines) + facts/dates

- Read the entire `.text.md` (SHA unchanged since R4, so the content is exactly what R4 read and passed FINAL; re-read in full anyway).
- Weekdays verified with `date -d`: 12月1日 Tuesday, 12月14日 Monday, 12月16日 Wednesday, 12月19日 Saturday, 12月20日 Sunday, 12月31日 Thursday — all match the edition.
- Arithmetic re-verified: 474−343=131, 474−347=127, 347−335=12, 4/343≈1.2%. Q150 model answer is 132 characters including punctuation.
- Fresh external corroboration this round:
  - **复联5:** Sina/IT之家 Dec 2026 reports — 12月16日中国内地上映, 领先北美两天 (北美12月18日), 预售12月4日开启, 截至12月5日21:06预售票房突破1亿元, 贺岁档11月27日–12月31日总票房已超3亿元. All match.
  - **中餐申遗:** Wikipedia/新华社/China Daily — 2026年12月1日, 福建厦门, 联合国教科文组织第21届常会, 列入人类非物质文化遗产代表作名录, 中国共46个项目 (世界第一), 涵盖82个子项. All match, including Q39's 第21届常会.
  - **考研:** 教育部11月13日公布 — 2027年报名人数347万, 2026年343万 (+4万), 2023年474万峰值, 2024年438万, 2025年388万; 考试2026年12月19–20日, 19日上午思想政治理论/管理类综合能力. All match, including the full five-year series.
- **Key-in-article check (own script `keycheck_r5.py`): 150 answers parsed, 0 missing; 1 direct miss — Q112 `中式DNA觉醒` (0× in body).** This is the already-adjudicated O-9 non-blocking observation (`coordinator-adjudication-round2.md`: Q39/Q111/Q112 are NON-BLOCKING, core-inherited, answers factually correct). Q112's answer is confirmed factually correct externally (the 10th 2026 buzzword is 中式DNA觉醒 — the P7 B2 text names only 5 of the 10). Not re-raised as a new issue. All other 149 keys occur in the article body. T/F Q113–120 hand-verified against the articles: all correct.

## 9. Card visual check (8/8 viewed)

- **P1:** masthead, headline, lead, calendar, contents, word box, flash quiz, photo + caption — clean; FIX2 paragraph verified in place.
- **P2:** 冰雪大世界 article + photo, vocab cards, Q11–28 — clean.
- **P3:** 中餐申遗 article + hotpot photo, 文化小日历, TO-FILL box, Q29–46 — clean.
- **P4:** 雪橇世界杯/CBA article, luge photo, schedule table (wide lines continuous), TO-FILL box, Q47–64 — clean.
- **P5:** 考研初试 article + desk photo, checklist, TO-FILL box, Q65–82 — clean.
- **P6:** 347万 deep read + bar chart (bar lengths proportional: 474 > 438 > 388 > 347 > 343), boxes, Q83–100 — clean; fixed gloss verified in place.
- **P7:** A2/B1/B2 columns, 易错诊所, 本周句式, 读者园地 + brush photo, 本周金句 (8), 下期预告 VOL.9 — clean; fixed para verified in place; `((6ページ))` attribution intact.
- **P8:** A–F test sections, photo, answers 1–150 in 4 columns (Q98 note in new wording), Q150 model — clean; last key well clear of the footer (72.38 pt spare).
- No overflow, overlap, truncation, orphan, wrong image, or footer intrusion on any card.

## 10. Observations (not issues)

1. **Print size 1,141,974 B** — over the 1,000,000-byte soft target and over 1 MiB. Per the brief this is a coordinator decision, not an issue (print PDF excluded from the commit by the file-set rule; CJK CFF 825,044 B dominates). Not flagged.
2. **44.06亿 (复联4内地票房) — not verbatim-confirmed, not refuted** (carried from R4). Fresh sources: 2019 first run reported at 42.38–42.55亿; the Sept 25, 2026 re-release earned 40.41M yuan on day 1 and the cumulative had already crossed 43亿 by Sept 26. 44.06亿 implies ~1.5亿 from the re-release by early December — consistent, but no retrieved source states 44.06 verbatim. Core-inherited content, passed core's 3 FINAL rounds and R1–R4. Recorded, not raised as an issue.
3. **金句「词元登顶」is a condensation, not a verbatim excerpt** (carried from R4). The P7 header claims the 8 金句 are taken from this issue's articles as-is; seven are verbatim substrings, 「词元登顶」 occurs only in the 金句 itself — P7 says `词元が1位になりました`. Meaning accurate and traceable. Pre-existing core content, passed by R1–R4; recorded, not raised as an issue.
4. R2 observations carried: P4 TO-FILL English line omits "Do not invent."; VOL.9 preview's 《沙丘3》 falls in VOL.10 week, not VOL.9 (forward teaser, not a dated claim inside VOL.9).
5. Q39/Q111/Q112 remain as adjudicated (O-7/O-8/O-9, non-blocking); no new key-in-article failure.
6. Dedup render diff above the 0.0005 gate at 100 dpi (0.0035–0.0073) is adjudicated antialiasing-only by the evidence in §7 (shrinks with resolution, text byte-identical, 0 line mismatches, eye check clean on p1/p5/p7) — not an issue.

## 11. Issues

None.

**Verdict: FINAL — 0 issues.**
