# Proofread — Round 3 (independent): W51 2026-w51-zh-cn-ja

- **Edition:** `2026-w51-zh-cn-ja` (target zh-cn, reader ja), VOL.8, 2026-12-14–2026-12-20
- **Proofreader:** independent (did not build or fix this edition). Round 3, 2026-12-09.
- **Checked on:** the rendered product — print PDF, web PDF, 8 SVGs, 8 rendered cards (each opened and looked at), `.text.md`, KIT, FIX-LOG, FIX1-LOG, core-zh-cn (round-3 FINAL, untouched). Builder's and FIX1 agent's claims were re-verified, not taken on faith.
- **Scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-cn-ja-r3-dec08/` (gate logs, own kinsoku scripts + strict second pass, 10 × 2× crops, key-check script, P8 baseline script).
- **Context:** edition already PUBLISHED. FIX1 (kinsoku sweep) fixed 2 violations in-map; this round re-confirms FINAL or finds issues; a correction commit follows after R3.

## 1. Artifacts verified (SHAs measured by this proofreader)

| Artifact | Size | SHA-256 | Task value |
|---|---|---|---|
| Print PDF `Lucerna-VOL8.pdf` | 28,965,714 B | `ad1846fe1f437c21a3d490776b46dcbe16e642940fb572df780e794cb64424ee` | match ✓ |
| Web PDF `Lucerna-VOL8.web.pdf` | 3,443,009 B | `6eac8a89b6288c7bf010921005c64ecaf590c83849815f7b6fcb63817043da0b` | match ✓ |
| `2026-w51-zh-cn-ja.text.md` | 49,327 B | `f9002ea72d32975f3a514d51c6f85e3b52c987dfd233370d38a94d38e6059e21` | match ✓ |
| `ABSTRACT.txt` | 367 B | `eb75b61b84a9666a66abbe7047d0aba6a9a55cf81a6057ff7829dc2b614c640a` | match ✓ |

All 4 SHAs match the task values exactly. 8 pages each.

## 2. FIX1 fixes re-verified on the rendered page

Both FIX1 fixes confirmed present and correct (SVG line dumps + 2× crops + full cards):

- **Fix 1 — P7 B2 para (content7.py:49):** rendered 5 lines, unchanged count:
  `2026年の流行語トップ10は、まさにその年` / `のスナップショットです。10のうち5つは` /
  `AIに関係しています——词元、手搓、××友好` / `型、新大众××、一人公司。AIが人々の働き` /
  `方を変え、言葉も変わりました。` — スナップショット whole on line 2, no line starts with small ッ. Crop `r3-p7-fix.png` confirms.
- **Fix 2 — P6 gloss (content56.py:142):** rendered 4 lines, unchanged count:
  `注釈｜bàomíng rénshù 报名人数— 志願` / `者数· bàolùbǐ 报录比— 志願者数と入学者` /
  `の比率· fēngzhí 峰值— ピーク· guǎi 拐—` / `（トレンドが）転じること。` — the dash now ends line 3, line 4 starts with `（` (explicitly allowed). Crop `r3-p6-fix.png` confirms.
- **Q98 key note (content56.py:251):** P8 answers print `98. d — 报录比= 志願者数と入学者の比率、d`, identical to the gloss; `.text.md:757` and `:1313` carry the new string; old string `志願者数と入学者数の比率` occurs 0× in SVGs, `.text.md`, and print text.

## 3. Gates (all re-run by this proofreader, tools venv python)

| Gate | Result |
|---|---|
| Freeze baseline (`tools/freeze.py baseline`, core-zh-cn) | **8/8** SVG SHA match; shipped core SVGs unchanged by the run |
| Freeze diff (`tools/freeze.py diff --strict-cjk`) | rc=1 (expected: Japanese explanations add CJK). **Added CJK 4,610; added Latin 152** — reproduces FIX1-LOG exactly (build 4: 4,615; −5 = this fix: P7 −3, P6 gloss −1, Q98 note −1). Adjudication: explanation-layer only, no core-article loss |
| p8 compare (`tools/p8.py compare --total 150`) | **CLEAN** — core 150 noted, edition 150 noted, missing=[] extra=0 keydiff=[] |
| p8 extract | **150/150** noted set |
| Occlusion audit (`tools/occlusion_audit.py`) | selftest OK (all 6 planted classes fired, clean controls silent), **0 flags** |
| Boxtitle (`tools/boxtitle_check.py`) | 35 titles, 653 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** |
| Spill sweep (`tools/spill_sweep.py`) | **0 SPILL, 106 OBSERVE** (same count as R2; closest candidates are neighbouring elements, none a real spill) |
| Text layer (print vs web `pdftotext`) | **byte-identical**, 48,259 B plain each (85,682 B each with `-layout`) |
| P8 baseline (own PyMuPDF span-origin script) | Last body span baseline **1892.77 pt**, footer 1968.00 pt, **spare 75.23 pt**. P8 min font 9.98 pt (≥ 9.75 required); per-page minima [10.50, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.98] — matches R2 exactly |
| run.py (under render lock, claimed 01:40:00Z, released 01:40:29Z) | **0 overflow** — rc=0, 0 FLOW OVERFLOW / HEAD TOO WIDE; TOTAL **150** (A2 60 / B1 64 / B2 26; by page 10/18/18/18/18/18/12/38), identical to FIX1 build. Re-run reproduced all 8 SVGs **byte-identical** (SHA snapshot before/after). Lock note: the lock dir sat empty and ownerless (created 01:34, no owner.txt, no render activity) for 6+ min, blocking two other waiters (fanout-nl-pt attempt 166/480, fix-nl-es holder=[unknown]); I removed only the empty dir with `rmdir` (no files, no process touched) and claimed it immediately with my own owner.txt, then released cleanly with owner still mine. |
| Full 150-key token-aware key-in-article check (own script, stems + Answers section excluded) | 128 mechanical pass; 9 hand-resolved as derivable (see §4); 8 T/F keys hand-verified (A,A,B,B,A,A,B,B — match articles); Q150 writing skipped by design. **Only fails: Q39 / Q111 / Q112 — the 3 already adjudicated in R2 as O-7/O-8/O-9 (non-blocking, core-inherited, answers factually correct). No NEW key-in-article failure from the fix.** |

## 4. Key-in-article check detail (own script `keycheck_r3.py`)

- 150 answers parsed, 0 missing. 20 match-set questions (Q25–28, 43–46, 61–64, 79–82, 97–100); 130 EXERCISE stems map sequentially to the other 130 questions (incl. Q150's writing prompt).
- Automated FAILs that hand review cleared as derivable (literal-substring artifacts of the check, not defects): Q69 (article: “没打的，赶紧打。”), Q86 (article: “‘考研又热了’，是说法。”), Q100 (match-set `MATCH:` lines present; pairings verified: 报名人数=c / 报录比=d / 峰值=b / 说法=a), Q101 (B2 column gives 词元＝トークン; A/C eliminable), Q105 (B2 column: “××は空欄で、いろいろな言葉が入ります”), Q107 (B2 column: “海外のクリエイターが中国での買い物を動画で紹介すること”), Q109/Q130 (article: “10のうち5つはAIに関係しています”), Q142 (P8 passage: “小林去电影院看《复仇者联盟5》”), Q14 (article: “1月5日是第43届哈尔滨国际冰雪节的开幕式”).
- T/F Q113–120 hand-verified against articles: 113-A (12月16日上映), 114-A (预售破1亿), 115-B (1月5日是开幕式不是开园日), 116-B (报的不是一道菜), 117-A (延庆“雪游龙”), 118-A (初试12月19–20日), 119-B (347万 > 343万), 120-B (报名人数不是录取人数). All correct.
- The 3 remaining fails are R2's Q39/Q111/Q112, already adjudicated non-blocking (coordinator-adjudication-round2.md, O-7/O-8/O-9). They are NOT re-raised here as new issues.

## 5. Kinsoku sweep (own scripts, fresh — NOT the FIX1 agent's)

- **Method:** each page SVG's `<text>` grouped by 4-column bucket (starts 88/538/989/1440) + baseline-y clustering (gap ≤ 2.0 px), fragments concatenated in x order; flag any visual line starting with a closing punctuation / small kana / dash or ending with an opening bracket. Character set: JIS X 4051 line-start set (。、，．）〕］｝」』〙〛〉》：；？！・ + small kana + dashes + ASCII `)]}»`) and line-end opening brackets. A second, stricter pass (rounded-y grouping, no running-mean drift) was run to check the first pass merged nothing away.
- **Coverage:** pass 1: **1,194 visual lines** (P1 138, P2 136, P3 126, P4 140, P5 116, P6 125, P7 134, P8 279), 15 raw flags. Strict pass: 1,327 lines, 16 raw flags (= the same 15 + P7 `))`, which pass 1 missed only because ASCII `)` was not in its start set). No other flags hidden by grouping.
- **Adjudication of the 16 raw flags:**
  - **2 CONFIRMED violations — see §6 (Issues 1–2).**
  - 14 not violations, each confirmed by SVG line dump AND 2× crop (crops `r3-*.png` in scratch):
    - P4 y=1304 `–四川，…` — wide-line artifact: crop shows the schedule line `广东–四川` continuous across the full width; the `–` is mid-line.
    - P6 y=1512 `…教育部（` — wide-line artifact: crop shows `教育部（2026年11月13日公布）` continuous mid-line.
    - P7 y=2378.8 `))` — wide-line artifact: crop shows `((6ページ))` intact on one visual line.
    - P8 y=243.5 / y=343.8 `— …？— …` — deliberate dialogue turn markers (Q148/Q149).
    - P8 y=1259.1 `— 12月16日…` — deliberate dialogue turn marker (Q147).
    - P8 `— 第Nページ —` ×8 (y=1397.3, 1598.4, 1655.9, 1715.3, 2145.9, 2203.7, 2263.1, 2521.7) — deliberate answer-key section headers.
  - The 13 sites FIX1 adjudicated as non-violations were all re-found by my sweep (12 directly + P7 `))` via the strict pass) and independently re-verified — none taken on trust.
- **Why FIX1's sweep missed the 2 violations:** its `CANNOT_START` set (`scratch-kinsoku-zh-cn-ja-dec08/kinsoku_sweep_zhcnja.py:28-33`) contains `»` but NOT `》` (U+300B) or `〉` (U+3009), although its own header comment claims the set is “JIS X 4051 line-head / line-end forbidden chars”. JIS X 4051's line-start prohibition explicitly includes the closing brackets `〉》` (confirmed against the JIS X 4051 sets tabulated in the Wikipedia “Line breaking rules in East Asian languages” article and loclint's JIS X 4051 summary: closing brackets `)]｝〕〉》」』】〙〗〟'"｠»` may not start a line; Simplified-Chinese line-breaking rules likewise list `〉》` among characters not allowed at a line start). The renderer's own `wrap()` `NO_START` set (`svglib.py:256,282`: `。、，．！？：；）」』】}),.:;!?`) likewise lacks `》` (and `—` / small kana — the gap FIX1 already noted). The omission is a gap in the check, not a scope decision.

## 6. Issues (2) — kinsoku, P1 article text, core-inherited

Both lines are in the P1 article paragraph `content12.py:45` (edition sources; the identical strings and identical rendered lines exist byte-identically in `core-zh-cn/svg/p1-touiban.svg`, so the wrap is core-inherited — the same paragraph wraps the same way in the core). Both were visually confirmed on the full P1 card as well as in 2× crops.

### Issue 1 — P1, line starts with closing book-title mark 》 (film title split)
- **Location:** P1, col 2 (x=538.5), baseline y=846.7; source `content12.py:45`.
- **Rendered lines (serif, col 2):** `童；演唱会电影《五月天5525大电影` / `》，也在贺岁档等你。`
- **Defect:** the film title 《五月天5525大电影》 is split across the line break and its closing mark 》 strands at the head of line 2. 》 (U+300B) is a JIS X 4051 line-start-forbidden closing bracket, and Simplified-Chinese line-breaking rules likewise forbid 》 at a line start.
- **Fix suggestion (in-map, core untouched — same pattern as FIX1):** reword/shorten the sentence in the edition's `content12.py:45` so the title no longer splits with 》 at a line head (e.g. shorten the clause before 《五月天5525大电影》, or move the title earlier in the sentence); simulate with the renderer's `wrap()` first and verify the rendered lines directly — `wrap()`'s `NO_START` does not contain 》, so the simulation must check the output lines, not rely on `NO_START`. Re-render P1 + both PDFs, re-run all gates + a fresh kinsoku sweep = 0 violations.

### Issue 2 — P1, line starts with closing book-title mark 》 (film title split)
- **Location:** P1, col 1 (x=88.0), baseline y=1782.7; source `content12.py:45` (same paragraph as Issue 1).
- **Rendered lines (serif, col 1):** `贺岁档里，不只有复联5：《偷偷藏不住` / `》讲两个年轻人的暗恋；《马兰花开的` / `声音》取材冬奥开闭幕式背后的留守儿`
- **Defect:** the film title 《偷偷藏不住》 is split across the line break and its closing mark 》 strands at the head of line 2. Same rule as Issue 1.
- **Fix suggestion:** same paragraph reword as Issue 1 (one fix to `content12.py:45` can clear both, since both splits are in the same paragraph — verify by simulation + re-render that neither title still splits). Note the third title in the same paragraph, 《马兰花开的声音》, splits as `《马兰花开的` / `声音》…` — its 》 lands mid-line, which is NOT a violation.

**Scope note:** the identical wrap exists in core-zh-cn P1 and therefore presumably in all 11 zh-cn fan-outs; the fix decision (in-map for this edition vs core-side + re-fan-out vs adjudication) is the coordinator's. This report only establishes the defects. Systemic follow-up worth the coordinator's attention: add 》 and 〉 (and the already-known — / small kana) to the renderer's `wrap()` `NO_START` and to the sweep's `CANNOT_START` set, so the next cycle cannot ship this class again.

## 7. Card visual check (8/8 viewed)

- **P1:** masthead, headline, lead, calendar, contents, word box, flash quiz, photo + caption — clean except Issues 1–2 above (both visible on the full card).
- **P2:** 冰雪大世界 article + photo, vocab cards, Q11–28 — clean.
- **P3:** 中餐申遗 article + hotpot photo, 文化小日历, TO-FILL box, Q29–46 — clean.
- **P4:** 雪橇世界杯/CBA article, luge photo, schedule table, TO-FILL box, Q47–64 — clean.
- **P5:** 考研初试 article + desk photo, checklist, TO-FILL box, Q65–82 — clean.
- **P6:** 347万 deep read + bar chart, boxes, Q83–100 — clean; fixed gloss verified in place.
- **P7:** A2/B1/B2 columns, 易错诊所, 本周句式, 读者园地 + brush photo, 本周金句 (8), 下期预告 VOL.9 — clean; fixed para verified in place; `((6ページ))` attribution intact.
- **P8:** A–F test sections, photo, answers 1–150 in 4 columns (Q98 note in new wording), Q150 model — clean; last key well clear of the footer (75.23 pt spare).
- No overflow, overlap, truncation, orphan, wrong image, or footer intrusion on any card besides the two kinsoku issues.

## 8. Observations (not issues)

1. R2's Q39/Q111/Q112 remain as adjudicated (O-7/O-8/O-9, non-blocking); no new key-in-article failure.
2. R2 observations carried: P4 TO-FILL English line omits "Do not invent."; VOL.9 preview's 《沙丘3》 falls in VOL.10 week, not VOL.9 (forward teaser, not a dated claim inside VOL.9).
3. Print PDF is 28,965,714 B (print PDFs are never committed; web PDF is the shipped artifact).

**Verdict: NOT FINAL — 2 issues.**
