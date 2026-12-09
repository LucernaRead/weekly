# Proofread — Round 4 (independent): W51 2026-w51-zh-cn-ja

- **Edition:** `2026-w51-zh-cn-ja` (target zh-cn, reader ja), VOL.8, 2026-12-14–2026-12-20
- **Proofreader:** independent (did not build or fix this edition). Round 4, 2026-12-09.
- **Checked on:** the rendered product — print PDF, web PDF, 8 SVGs, 8 rendered cards (each opened and looked at), `.text.md`, KIT, FIX-LOG, FIX1-LOG, FIX2-LOG, core-zh-cn (untouched). Builder's and fix agents' claims were re-verified, not taken on faith.
- **Scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-cn-ja-r4-dec08/` (gate logs, own kinsoku scripts, 10 × 2× crops, own key-check + P8-baseline scripts).
- **Context:** edition already PUBLISHED. FIX1 fixed 2 kinsoku violations; R3 found 2 MORE (》 line-starts in P1); FIX2 fixed those with a one-word reword. This round re-confirms FINAL or finds issues; a correction commit follows after R4 FINAL.

## 1. Artifacts verified (SHAs measured by this proofreader)

| Artifact | Size | SHA-256 | Task value |
|---|---|---|---|
| Print PDF `Lucerna-VOL8.pdf` | 28,965,581 B | `b8d739aa1e1701ace65c058086d224202418b03c0c4131e745353cc41d2b8662` | match ✓ |
| Web PDF `Lucerna-VOL8.web.pdf` | 3,442,894 B | `42e0761c712abaef181ae2b7fadfa0be0dd923c4e690fc5b9588fd47bf2900df` | match ✓ |
| `2026-w51-zh-cn-ja.text.md` | 49,324 B | `7a93405efcab93f7677334d62f7328c62c55ab2d088ebe41a883392179a534f0` | match ✓ |
| `ABSTRACT.txt` | 367 B | `eb75b61b84a9666a66abbe7047d0aba6a9a55cf81a6057ff7829dc2b614c640a` | match ✓ |

All 4 SHAs match the task values exactly. 8 pages each.

## 2. FIX2 fix re-verified on the rendered page

The one reword (`content12.py:45`, also `.text.md:49`): `贺岁档里，不只有复联5：` → `贺岁档里，还有复联5：`. Confirmed present in source and text; old string `贺岁档里，不只有复联5` occurs **0×** in sources, SVGs, `.text.md`, and print/web text (it survives only as quotation inside the R3 report and FIX2-LOG, which are records). New string 1× in each of `.text.md`, print text, web text.

Rendered P1 paragraph (SVG line dump + 2× crops `r4-p1-col1.png`, `r4-p1-col2.png`), still **5 lines**:

- col 1 y=1746.3: `贺岁档里，还有复联5：《偷偷藏不住》` — title whole on the line
- col 1 y=1782.7: `讲两个年轻人的暗恋；《马兰花开的声` — starts with 讲
- col 1 y=1819.2: `音》取材冬奥开闭幕式背后的留守儿` — 》 mid-line, NOT a violation
- col 2 y=810.2: `童；演唱会电影《五月天5525大电影》，` — title whole on the line
- col 2 y=846.7: `也在贺岁档等你。` — starts with 也

Both R3 violations are gone. No line anywhere in the edition starts with 》 or 〉 (see §5).

## 3. FIX1 fixes re-verified still intact

- **P7 B2 para (content7.py:49):** rendered 5 lines, unchanged: `2026年の流行語トップ10は、まさにその年` / `のスナップショットです。10のうち5つは` / `AIに関係しています——词元、手搓、××友好` / `型、新大众××、一人公司。AIが人々の働き` / `方を変え、言葉も変わりました。` — スナップショット whole on line 2. Crop `r4-p7-fix.png` confirms.
- **P6 gloss (content56.py:142):** rendered 4 lines, unchanged: `注釈｜bàomíng rénshù 报名人数— 志願` / `者数· bàolùbǐ 报录比— 志願者数と入学者` / `の比率· fēngzhí 峰值— ピーク· guǎi 拐—` / `（トレンドが）転じること。` — dash ends line 3, line 4 starts with `（` (explicitly allowed). Crop `r4-p6-gloss.png` confirms.
- **Q98 key note:** P8 answers print `98. d — 报录比= 志願者数と入学者の比率、d`, identical to the gloss; `.text.md:757` and `:1313` carry the new string; old string `志願者数と入学者数の比率` occurs 0× in SVGs, `.text.md`, and print text.

## 4. Gates (all re-run by this proofreader, tools venv python)

| Gate | Result |
|---|---|
| Freeze baseline (`tools/freeze.py baseline`, core-zh-cn) | **8/8** SVG SHA match; shipped core SVGs unchanged by the run |
| Freeze diff (`tools/freeze.py diff --strict-cjk`) | rc=1 (expected: Japanese explanations add CJK). **Added CJK 4,610; added Latin 152** — identical totals to R3. Only P1 string churn differs (+71/−63 vs R3 +65/−57; edition CJK 1481 vs 1482 = the reword, 不/只/还 all in the core inventory, so the added-CJK multiset is unchanged). Adjudication: explanation-layer only, no core-article loss |
| p8 extract | **150/150** noted set |
| p8 compare (`tools/p8.py compare --total 150`) | **CLEAN** — core 150 noted, edition 150 noted, missing=[] extra=0 keydiff=[] |
| Occlusion audit (`tools/occlusion_audit.py`) | selftest OK (all 6 planted classes fired, clean controls silent), real run **0 flags** |
| Boxtitle (`tools/boxtitle_check.py`) | 35 titles, 653 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** |
| Spill sweep (`tools/spill_sweep.py`) | **0 SPILL, 106 OBSERVE** (same count as R2/R3; closest candidates are neighbouring elements, none a real spill) |
| Text layer (print vs web `pdftotext`) | **byte-identical**, 48,256 B plain each (85,682 B each with `-layout`) |
| P8 baseline (own PyMuPDF span-origin script) | Last body span baseline **1892.77 pt**, footer 1968.00 pt, **spare 75.23 pt**. P8 min font 9.98 pt (≥ 9.75 required); per-page minima [10.50, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.98] — matches R2/R3 exactly |
| run.py (under render lock, claimed 01:56:06Z, released 01:56:35Z — owner.txt only deleted, lock directory left in place) | **0 overflow** — rc=0, 0 FLOW OVERFLOW / HEAD TOO WIDE; TOTAL **150** (A2 60 / B1 64 / B2 26; by page 10/18/18/18/18/18/12/38), identical to FIX2 build. Re-run reproduced all 8 SVGs **byte-identical** (SHA snapshot before/after). Memory available 1,158 MB at claim (≥ 500 MB gate). Lock note: the lock was held by fix-nl-ja when I arrived; it freed and I claimed immediately — no empty-dir removal was needed this round |
| Full 150-key token-aware key-in-article check (own script `keycheck_r4.py`, stems + Answers section excluded) | 141 mechanical pass; 1 hand (Q150 writing, skipped by design); 8 automated FAILs — all resolved, see §6. **No NEW key-in-article failure from the fix.** |

## 5. Kinsoku sweep (own scripts, fresh — NOT FIX1's or FIX2's)

- **Method:** each page SVG's `<text>` grouped by 4-column bucket (starts 88/538/989/1440) + baseline-y clustering (gap ≤ 2.0 px), fragments concatenated in x order; flag any visual line starting with a line-start-forbidden char or ending with an opening bracket. `CANNOT_START` includes 》 (U+300B) and 〉 (U+3009) plus —/–/―/… and small kana (ぁぃぅぇぉっゃゅょゎ / ァィゥェォッャュョヮヵヶ), the gaps in FIX1's sweep and in `wrap()`'s `NO_START`. A second, stricter pass (rounded-y grouping) was run to check the first pass merged nothing away.
- **Coverage:** pass 1: **1,193 visual lines** (P1 138, P2 136, P3 126, P4 140, P5 116, P6 124, P7 134, P8 279), 14 raw flags. Strict pass: 1,328 lines, same 14 flags. (Line totals differ from R3 by 1 in each pass — P6 124 vs 125 — a clustering merge in a chart-label area; both passes agree on the same 14 flag sites, so nothing is hidden by grouping.)
- **Adjudication of the 14 raw flags — 0 real violations**, each confirmed by SVG line dump AND 2× crop (crops `r4-p4-y1304.png`, `r4-p6-y1512.png`, `r4-p7-y2379-wide.png`, `r4-p8-dialogue.png`, `r4-p8-header.png` in scratch; the 8 P8 headers share one pattern, the 3 P8 dialogue markers another):
  - P4 y=1304 `–四川，…` — wide-line artifact: crop shows the schedule line `广东–四川` continuous across the full width; the `–` is mid-line.
  - P6 y=1512 `…教育部（` — wide-line artifact: crop shows `教育部（2026年11月13日公布）` continuous mid-line.
  - P7 y=2378.8 `))` — wide-line artifact: wide crop shows `((6ページ))` intact on one visual line.
  - P8 y=243.5 / y=343.8 `— …？— …` — deliberate dialogue turn markers (Q148/Q149).
  - P8 y=1259.1 `— 12月16日…` — deliberate dialogue turn marker (Q147).
  - P8 `— 第Nページ —` ×8 (y=1397.3, 1598.4, 1655.9, 1715.3, 2145.9, 2203.7, 2263.1, 2521.7) — deliberate answer-key section headers.
- The 2 R3 violations are gone; no line anywhere starts with 》 or 〉 in either pass.

## 6. Key-in-article check detail (own script `keycheck_r4.py`)

- 150 answers parsed, 0 missing. 20 match-set questions (Q25–28, 43–46, 61–64, 79–82, 97–100); 130 EXERCISE stems map sequentially to the other 130 questions (incl. Q150's writing prompt).
- 8 automated FAILs, all resolved by hand review against the article lines:
  - **Q39 / Q111 / Q112** — the 3 already adjudicated in R2 as O-7/O-8/O-9 (non-blocking, core-inherited, answers factually correct; `coordinator-adjudication-round2.md`). Verified still the same: `21届`/`第21` occurs only in the Q39 answer line itself; `画地为牢` 1× = the Q111 stem; `中式DNA觉醒` 1× = the Q112 answer line. NOT re-raised as new issues.
  - **Q69** (check artifact): article line 623 `准考证早就开放下载了，没打的，赶紧打。` — key A derivable. My whole-run token `准考证没打` does not occur verbatim; the article's wording is `没打的，赶紧打`.
  - **Q100** (check artifact): MATCH block lines 857–870 lists terms 报名人数/报录比/峰值/说法 with glosses `别人说的话，不一定是真的` / `曲线最高的那一点` / `报考的人数` / `报考人数和录取人数的比` — 说法 pairs with a; my check required term + `—` on one line, but match-sets use separate MATCH: lines. Article :761 `“考研又热了”，是说法` supports the pairing.
  - **Q116** (check artifact): article :353/:361 `报的不是一道菜` — key B (错) correct. My T/F detection missed this stem because it carries `(A. 对 · B. 错)`.
  - **Q117** (check artifact): article :477 `在延庆国家雪车雪橇中心“雪游龙”举行` — key A (对) correct.
  - **Q120** (check artifact): article :785 `报名人数不是录取人数` — key B (错) correct.
- T/F Q113–120 hand-verified against articles: 113-A (12月16日上映), 114-A (预售破1亿), 115-B (1月5日是开幕式不是开园日), 116-B (报的不是一道菜), 117-A (延庆“雪游龙”), 118-A (初试12月19–20日), 119-B (347万 > 343万), 120-B (报名人数不是录取人数). All correct.
- P6 arithmetic re-verified: 474−343=131, 474−347=127, 347−335=12, 4/343≈1.2%. Q150 model answer is exactly 132 characters including punctuation, as claimed on P8.

## 7. Full read of text.md (1,417 lines) + facts/dates

- Weekdays verified with `date -d`: 12月1日 Tuesday, 12月14日 Monday, 12月16日 Wednesday, 12月19日 Saturday, 12月20日 Sunday, 12月31日 Thursday — all match the edition.
- 12月4日开预售 → 12月16日上映 is 12 days, as stated. CBA/考研/冰雪 dates internally consistent across P1 calendar, articles, and exercises.
- Fresh-source checks: 复联5 12月16日中国内地上映、领先北美两天, and 贺岁档 Nov 27 start, are corroborated by the Dec 3, 2026 Sina report retrieved this round. See Observations for the one figure that could not be verbatim-confirmed (44.06亿).
- D2: the trailing-space fix is present in this edition's `svglib.py` (~line 529, same text as core-ko). The changed paragraph contains no spaces and no trailing-space run; its only Latin is the digit in `复联5`. The P1 crops show `复联5：《偷偷藏不住》` rendering with the digit clear, no collapsed spacing.

## 8. Card visual check (8/8 viewed)

- **P1:** masthead, headline, lead, calendar, contents, word box, flash quiz, photo + caption — clean; FIX2 paragraph verified in place (see §2).
- **P2:** 冰雪大世界 article + photo, vocab cards, Q11–28 — clean.
- **P3:** 中餐申遗 article + hotpot photo, 文化小日历, TO-FILL box, Q29–46 — clean.
- **P4:** 雪橇世界杯/CBA article, luge photo, schedule table, TO-FILL box, Q47–64 — clean.
- **P5:** 考研初试 article + desk photo, checklist, TO-FILL box, Q65–82 — clean.
- **P6:** 347万 deep read + bar chart (bar lengths proportional: 474 > 438 > 388 > 347 > 343), boxes, Q83–100 — clean; fixed gloss verified in place.
- **P7:** A2/B1/B2 columns, 易错诊所, 本周句式, 读者园地 + brush photo, 本周金句 (8), 下期预告 VOL.9 — clean; fixed para verified in place; `((6ページ))` attribution intact.
- **P8:** A–F test sections, photo, answers 1–150 in 4 columns (Q98 note in new wording), Q150 model — clean; last key well clear of the footer (75.23 pt spare).
- No overflow, overlap, truncation, orphan, wrong image, or footer intrusion on any card.

## 9. Observations (not issues)

1. **44.06亿 (复联4内地票房) — not verbatim-confirmed, not refuted.** Fresh search this round: the 2019 first run is reported at 42.38–42.55亿 (Wikipedia: 中國票房最終累計42.39億人民幣; 钜亨: 42.5亿). The Sept 25, 2026 re-release (加码臻享版) earned 40.41M yuan on day 1 in China and the cumulative had already crossed 43亿 by Sept 26 (IT之家, via 猫眼). 44.06亿 implies ~1.5亿 from the re-release by early December — consistent with the reported crossing of 43亿 one day into the re-release, but no retrieved source states 44.06 verbatim. The figure is used consistently in the article, the P1 numbers box, Q4, and the P8 answer, and it is core-inherited content that passed the core's 3 FINAL rounds and R1–R3. Recorded here for the coordinator, not raised as an issue.
2. **金句「词元登顶」is a condensation, not a verbatim excerpt.** The P7 header claims the 8 金句 are taken from this issue's articles as-is (そのまま). Seven are verbatim substrings of article sentences; 「词元登顶」 occurs only in the 金句 itself — P7 says `词元が1位になりました`. The meaning is accurate and traceable to the P7 sentence. Pre-existing core content, passed by R1–R3; recorded, not raised as an issue.
3. R2 observations carried: P4 TO-FILL English line omits "Do not invent."; VOL.9 preview's 《沙丘3》 falls in VOL.10 week, not VOL.9 (forward teaser, not a dated claim inside VOL.9).
4. Q39/Q111/Q112 remain as adjudicated (O-7/O-8/O-9, non-blocking); no new key-in-article failure.
5. Print PDF is 28,965,581 B (print PDFs are never committed; web PDF is the shipped artifact).

## 10. Issues

None.

**Verdict: FINAL — 0 issues.**
