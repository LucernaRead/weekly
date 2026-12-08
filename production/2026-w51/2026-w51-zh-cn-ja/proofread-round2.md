# Proofread — Round 2 (independent): W51 2026-w51-zh-cn-ja

- **Edition:** `2026-w51-zh-cn-ja` (target zh-cn, reader ja), VOL.8, 2026-12-14–2026-12-20
- **Proofreader:** independent (did not build or fix this edition). Round 2, 2026-12-08.
- **Checked on:** the rendered product — print PDF, web PDF, 8 SVGs, 8 rendered cards (each opened and looked at), `.text.md`, KIT, FIX-LOG, build sources, core-zh-cn (round-3 FINAL, untouched). Builder's self round-1 claims were re-verified, not taken on faith.
- **Scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-cn-ja-r2-dec08/` (gate logs, three-way script, D2 scan + 16 crops, P8 baseline script).
- **Reference same-native edition:** `2026-w51-en-ja/` verified present (text.md, print/web PDFs, KIT, proofread-round1/2).

## 1. Artifacts verified (SHAs measured by this proofreader)

| Artifact | Size | SHA-256 | Task value |
|---|---|---|---|
| Print PDF `Lucerna-VOL8.pdf` | 28,965,734 B | `a5d7758b03b563401e1e36dc2646a9269f5046d972068583d16b18d87abc1ecd` | match ✓ |
| Web PDF `Lucerna-VOL8.web.pdf` | 3,443,037 B | `bfdbbb44a893e4720c2c3b6e510fe3d162d80c3d424d15ef9417af5d1eeaad6e` | match ✓ |
| `2026-w51-zh-cn-ja.text.md` | 49,342 B | `d6b74fa90de8bcfce6ecbe90942f00fd4ed37f432f5833a76b2bad3a0ec5e50c` | match ✓ |
| `ABSTRACT.txt` | 367 B | `eb75b61b84a9666a66abbe7047d0aba6a9a55cf81a6057ff7829dc2b614c640a` | match ✓ |

All 4 SHAs match the task values exactly. 8 pages each. KIT §3 lists the same build-4 sizes/SHAs (no stale measurements — unlike the core KIT issue noted in core round-3 §8.1).

## 2. Full read (P1–P8 + Answers 1–150)

- **Dates/weekdays** re-verified with `date -d` (Asia/Shanghai): Dec 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 31 Thu, Dec 1 Tue, Dec 5 Sat, Dec 7 Mon, Nov 13 Fri — all match the issue.
- **P6 arithmetic** re-added: 474−343=131, 474−347=127, 347−343=4, 4/343≈1.2%, 347−335=12 — all match.
- **All 5 match-set key groups** verified against the rights order (P2: 开园=b/预售=a/冰雕=c/开板=d; P3: 申遗=b/非遗=c/仪礼=a/组配=d; P4: 雪橇=b/赛道=d/德比=a/总决赛=c; P5: 初试=b/复试=d/报名=c/准考证=a; P6: 报名人数=c/报录比=d/峰值=b/说法=a) — all correct.
- **Model answer Q150 counted by machine: exactly 132 chars** (10+37+23+28+26+8), in the 120–180 range; verbatim in the print PDF.
- **TO-FILL ×3** present and boxed (P3 星光大赏, P4 PMGC/PGC, P5 考后反应), each with Chinese 「截稿前补填，不得预写」 + Japanese line. None stated as fact.
- **Golden sentences 8/8 present.** 「词元登顶」 is 1× in this edition vs 2× in the core — explained, NOT a defect: the core's A2 intro sentence containing it is explanation-layer text replaced by the Japanese gloss (same adjudication as builder self round-1).
- **Fix 3 (builder self round-1) re-verified independently:** all six P2–P7 band titles and five `Level…` sub-lines are Japanese now (`生活　暮らし` / `文化　文化` / `体育　スポーツ` / `青年　若者` / `深读　深読み` / `词语　ことば`; `レベルA2→B1` ×4 + `レベルB1` + `レベルB2`); grep finds no English band/level string in the export (the only "Level" hit is the export header "Levels A2–B2"). Visually confirmed on cards P2–P7.
- **No leftover English in the explanation layer** (deliberate keepers only: `Lucerna editors`, `Dec …` date labels, `VOL.8`/`VOL.9`, `TO-FILL`, acronyms AI/CBA/PMGC/PGC/WCBA, `Token`/`DNA` inside Chinese stems, pinyin).
- **Facts spot-checked against fresh sources (this round):** the 《咬文嚼字》 Dec 1 2026 top-10 list was re-confirmed by web search — order ①词元 ②手搓 ③××友好型 ④新大众×× ⑤夯爆了 ⑥不烧心 ⑦中国购物开箱 ⑧大结果 ⑨一人公司 ⑩中式DNA觉醒; 5 AI-related; 词元登顶; 「画地为牢」落选 + 主编黄安靖 explanation. Matches the edition's keys exactly. (Q39's "21st session" fact per core round-3's fresh-source verification: Dec 1, Xiamen, 21st session.)
- **P8 True/False keys:** A,A,B,B,A,A,B,B — verified against articles.
- **No international politics; no Chinese domestic politics.** Only politics-term hit is 「思想政治理论」, the 考研 exam subject name.

## 3. Gates (all re-run by this proofreader, tools venv python)

| Gate | Result |
|---|---|
| Freeze diff (`tools/freeze.py diff --core-svg … --edition-svg … --strict-cjk`) | rc=1 (expected: Japanese explanations add CJK). Totals reproduce builder's build-4 exactly: **added CJK 4,615; added Latin 152 occ.** Adjudication spot-checked against my own `freeze-diff-r2.json`: added strings are Japanese explanations + re-wrap fragments + P8 key lines (Chinese keys + Japanese notes); removed strings are English/Chinese explanation-layer originals + re-wrap fragments. No core-article loss. Longest added string 29 chars, all Japanese. Fix-3 glosses (暮らし/文化/スポーツ/若者/深読み/ことば/レベル) all present in added. P1 本周词 example sentence removal was already adjudicated in `freeze-adjudication.txt:127` (explanation-layer gloss box). |
| p8 compare (`tools/p8.py compare --total 150`) | **CLEAN** — core 150 noted, edition 150 noted, missing=[] extra=0 keydiff=[] |
| p8 extract | **150/150** noted set |
| Occlusion audit (`tools/occlusion_audit.py`) | selftest OK (all 6 planted classes fired, clean controls silent), **0 flags** |
| Boxtitle (`tools/boxtitle_check.py`) | 35 titles, 653 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** |
| Spill sweep (`tools/spill_sweep.py`) | **0 SPILL, 106 OBSERVE** (19 BELOW / 61 ABOVE / 26 SIDE). Closest candidates spot-checked: ABOVE −20.00 px = the P1 band sub-line above the calendar box; BELOW +37.00 px = next section headings (即学即练 / AI手机走进了日常生活 / 12月20日，星光大赏在海口 / 这一周，先看什么) — all neighbouring elements, none a real spill. |
| Text layer (print vs web `pdftotext`) | **byte-identical**, 48,274 B each; 8 pages each |
| P8 baseline (own PyMuPDF span-origin script) | Last body span baseline **1892.77 pt** (`人以上の芸能人。`), footer 1968.00 pt, **spare 75.23 pt**. P8 min font 9.98 pt (≥ 9.75 required); per-page minima [10.50, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.98]; 0 spans below 9.75 pt on P8. Matches builder's numbers exactly. |
| D2 junction re-scan (corrected gap metric, re-run) | **1,092 intended-space pairs; min gap 1 px, median 7 px; same 16 flags as builder.** All 16 crop-verified by this proofreader: every space is visibly present (P1 vocab `·` separators, 2 px; `A. ` option spaces, 1 px ink gap but clear visual separation; footer `周报 VOL.8`, 1 px, clear gap; P4 `焦点战 jiāodiǎnzhàn`, 2 px, clear). The P4 `NOINK-RIGHT` flag is a dark-band measurement artifact — the band sub-line `雪橇世界杯　CBA一周七赛日` shows wide clear spaces on the card. **No collapsed (zero/negative) space anywhere. D2 gate: PASS.** |
| Three-way keys (own script) | (a) via canonical `p8.py compare`: CLEAN (see above). (b) printed keys vs edition registry: **150/150 match** (Q150 prints as `✓` by design). (c) key-in-article: **FAILS on 3 keys — see §4.** The builder's (c) script is vacuous: it searches the whole `.text.md` *including the Answers section* (so every key trivially matches its own answer line) and skips all numeric keys via `.isalpha()`. My token-aware check excludes stems and the Answers section. |
| Core inheritance | Core layer == round-3 FINAL core (freeze diff proves it; no core-article string added or removed except explanation-layer replacement, adjudicated). |

Note: no "D3" gate is defined in the brief or SOP §8; the key-in-article derivability check above is the closest reading of it and was run independently.

## 4. Issues (3) — all §8.2 answerability defects, all core-inherited

The answers are factually correct (verified against fresh external sources, §2), but they cannot be derived from the printed issue. SOP §8.2 requires every answer to be re-verified "对题面、原文、图表" — against the question, the original text, and the charts. A reader holding only this paper cannot answer these three except by outside knowledge or guessing. Core round-3 only hand re-derived a sample of keys (§3) and did not check answerability; the builder's three-way (c) check that claimed "150 checked, missing=[]" is vacuous (see §3).

### Issue 1 — Q39: session number not in the issue
- **Location:** P3, section C 数字与日期, `content34.py` (core) / P3 card line "中餐申遗在第___届常会上通过评审。"; answer key 39 in P8 answers block: `39. 21 — 委員会の第21回会議。`
- **Defect:** "21届" / "第21" occur **0×** in the whole issue text (the only "21" hits are the time "21:06"). The P3 article says only "通过了联合国教科文组织的评审" — no session number. Worse, the section header promises "3ページの日付と数字で答えましょう" (answer with the dates and numbers from page 3), but page 3 contains no session number.
- **Fix:** add "第21届常会" to the P3 article sentence (e.g. "在第21届常会上通过了……评审"), or change Q39 to a number actually on page 3.

### Issue 2 — Q111: premise word never appears in the issue
- **Location:** P7, B2 column exercises, `content7.py` (core) / P7 card: "「画地为牢」落选了，说明什么？ A. 有人争论，榜单不是人人都同意 · B. 这个词没人用 · C. 这个词是错的"; answer key 111: A.
- **Defect:** 「画地为牢」 occurs **exactly 1×** in the whole issue — inside this question's own stem. The premise (it was a debated candidate that failed to make the Dec 1 list) is stated nowhere in the paper; the B2 column names only 5 of the 10 buzzwords and never mentions the落选 debate. The correct option (A) is not derivable from the printed text.
- **Fix:** add a sentence to the P7 B2 column stating that 「画地为牢」 missed the list and drew debate (e.g. "「画地为牢」没进榜单，还引起了争论。"), or change Q111 to ask about a listed word.

### Issue 3 — Q112: the 10th buzzword is never named in the issue
- **Location:** P7, B2 column exercises, `content7.py` (core) / P7 card: "十大流行语的第十个是___。"; answer key 112: 中式DNA觉醒.
- **Defect:** "中式DNA觉醒" occurs **0×** in the issue body (only in the Answers section). The P7 columns name only 9 of the 10 buzzwords (词元、手搓、××友好型、新大众××、夯爆了、不烧心、中国购物开箱、大结果、一人公司); the 10th is never named. The answer is not derivable from the printed text.
- **Fix:** name the 10th word in the B2 column (list all 10, or add "第十个是中式DNA觉醒"), or change Q112 to ask about a named word.

**Scope note:** all three questions and the P7 B2 column live in the core (`core-zh-cn/content34.py`, `core-zh-cn/content7.py`), so the fix is core-side and affects all zh-cn fan-outs. Fix scope is the coordinator's call; this report only establishes the defects.

**Checked and NOT defects:** Q110 (快照) — the fan-out B2 column gives "スナップショットです", from which a Japanese reader recovers 快照; meaning preserved by translation. The other 5 fill-ins flagged by the strict token test (Q2/Q40/Q131 两, Q37 艺人, Q75 管理类) are false positives — each appears verbatim in the article prose ("比北美早两天", "140多位艺人", "报过两次", "管理类综合能力").

## 5. Card visual check (8/8 viewed)

- **P1:** masthead, headline, lead, calendar, contents, word box, flash quiz — clean. Footer `Lucerna 简体中文周报 VOL.8 中国語テキスト 日本語解説 第1版／共8版` clean.
- **P2:** 冰雪大世界 article + photo, vocab cards, Q11–28 — clean. Band `生活　暮らし`, sub-line `レベルA2→B1` confirmed.
- **P3:** 中餐申遗 article + hotpot photo, 文化小日历, TO-FILL box, Q29–46 — clean.
- **P4:** 雪橇世界杯/CBA article, luge photo, schedule table (all 6 Dec-14 games on one line), TO-FILL box, Q47–64 — clean. The luge photo's cut-off "van…" banner is in the source photo itself, as recorded in core round-3 §6 — not a layout defect.
- **P5:** 考研初试 article + desk photo, checklist, TO-FILL box, Q65–82 — clean.
- **P6:** 347万 deep read + bar chart (2023–2027, bars proportional: 474 > 438 > 388 > 347 > 343), boxes, Q83–100 — clean. Chart source line in Chinese + Japanese 出典 line both present.
- **P7:** A2/B1/B2 columns, 易错诊所, 本周句式, 读者园地 + brush photo, 本周金句 (8), 下期预告 VOL.9 — clean; attribution lines tight to quotes.
- **P8:** A–F test sections, photo, answers 1–150 in 4 columns, legend "すべての注は日本語 ✓= ライティング課題", Q150 model (132字) — clean; last key well clear of the footer (75.23 pt spare).
- No overflow, overlap, truncation, orphan, wrong image, or footer intrusion on any card.

## 6. Observations (not issues)

1. P4 TO-FILL English line omits "Do not invent." (carried from core round-3 §8.2 — Chinese 「不得预写」 is present, instruction unambiguous).
2. VOL.9 preview says 「跨年夜《沙丘3》来了」 — Dec 31 falls in VOL.10 week, not VOL.9 (carried from core round-3 §8.3 — a forward teaser, not a dated claim inside VOL.9).
3. Print PDF is 28,965,734 B (print PDFs are never committed; web PDF is the shipped artifact).

**Verdict: NOT FINAL — 3 issues.**
