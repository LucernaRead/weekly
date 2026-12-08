# Self-proofread round 1 (builder) — 2026-w51-zh-cn-ja

**This is a SELF-proofread by the builder, NOT an independent proofread.
It does NOT certify FINAL.** Independent proofread is still required
before insertion (repo AGENTS.md).

Date: 2026-12-08. Edition: `2026-w51-zh-cn-ja` (target zh-cn, reader ja),
built from core-zh-cn (round-3 independent proofread FINAL, 0 issues,
2026-12-07). Build 4 artifacts. Method: full read of the exported
`2026-w51-zh-cn-ja.text.md` (1,417 lines, 49,342 B) + visual check of all
8 rendered cards (half-scale P1–P8, plus P1 top and P8 bottom full-scale,
plus crops for every D2 flag).

## Text read (P1–P8 + Answers 1–150)

- **1 issue class found — fixed in build 4 (fix 3):** the six P2–P7 band
  titles still carried their English gloss and the five band sub-lines
  still started with English `Level...` (生活 Life / 文化 Culture /
  体育 Sport / 青年 Youth / 深读 Deep read / 词语 Language focus).
  Fixed: 11 replacements, map 287 → 293 entries; re-verified edition ==
  core + map exactly (0 differences).
- **Verified, no issues:**
  - All dates/weekdays with `date -d` (Asia/Shanghai): Dec 14 Mon,
    15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 31 Thu — all match.
  - P6 arithmetic re-added: 474−343=131, 347−343=4, 474−347=127,
    347/343−1≈1.2%, 347−335=12 — all match.
  - All 150 keys checked against the articles; all 5 match-set key
    groups verified against rights order (P2: 开园=b/预售=a/冰雕=c/
    开板=d; P3: 申遗=b/非遗=c/仪礼=a/组配=d; P4: 雪橇=b/赛道=d/
    德比=a/总决赛=c; P5: 初试=b/复试=d/报名=c/准考证=a; P6:
    报名人数=c/报录比=d/峰值=b/说法=a).
  - TO-FILL ×3 present (boxes + Japanese lines + P1 press line).
  - Model text 132 chars. P8 True/False keys: A,A,B,B,A,A,B,B.
    P8 model answer matches core MODELO.
  - Golden sentences: 7 of 8 are 2× in the edition export; 「词元登顶」
    is 1× — explained, NOT a defect: the P7 A2 intro paragraph is
    explanation-layer text (core: "Words for this week:... 词元登顶了
    — Token is number one." → Japanese "流行語トップ10は12月1日に
    発表され、词元が1位になりました"), so the Chinese phrase
    legitimately disappears from the paragraph; the golden-sentence box
    itself is verbatim. (Core .text.md has it 2×.)
  - No leftover English in the explanation layer (map verification +
    leftover check; deliberate keepers: `Lucerna editors`, `Dec ...`
    date labels, `VOL.8`/`VOL.9`, `TO-FILL`, acronyms AI/CBA/PMGC/PGC/
    WCBA, `Token`/`DNA` inside Chinese stems, pinyin).

## Card visual check (8/8 viewed)

- P1: masthead, headline, lead, calendar, quiz Q7–10, footer — clean.
- P2: 冰雪大世界 article + photo, boxes, vocab cards, Q11–28 — clean.
- P3: 中餐申遗 article + photo, 文化小日历, TO-FILL box, Q29–46 — clean.
- P4: 雪橇世界杯/CBA article + luge photo, 体育小日历, TO-FILL box,
  CBA 赛程 schedule, Q47–64 — clean.
- P5: 考研初试 article + photo, boxes, TO-FILL box, Q65–82 — clean.
- P6: 347万 deep read + bar chart (2023–2027), boxes, Q83–100 — clean.
- P7: A2/B1/B2 columns, 易错诊所, 本周句式, 读者园地 + brush photo,
  本周金句 (8), 下期预告 VOL.9 — clean; attribution lines inside
  columns, tight to quotes.
- P8: A–F test sections, photo, 答案 1–150 in 4 columns, legend
  "すべての注は日本語 ✓= ライティング課題", Q150 "✓ 自由課題 —
  Fセクションのモデル解答を参照（132字）" clear of the footer — clean.
- No overflow, overlap, truncation, orphan, wrong image, or footer
  intrusion on any card. P8 last key baseline 1892.77 pt, footer
  1968.00 pt, spare 75.23 pt.

## D2

- 1092 intended-space pairs; corrected-metric scan: 16 flags, every one
  crop-verified as a present-but-tight space (min gap 1 px, no
  zero/negative gap anywhere); r4-style 86 flags all an int(b.x)
  boundary artifact. No collapsed spaces. See `d2-adjudication.txt`
  in scratch. D2 gate: PASS.

## Conclusion

After fix 3 (build 4): **CLEAN — no open issues found by this
self-proofread.** All gates green (freeze 8/8, freeze diff adjudicated,
p8 extract 150/150 + compare CLEAN, occlusion 0, boxtitle 0 DEFECT,
spill 0 SPILL, three-way 150/150 on (a)/(b)/(c), D2 PASS, 8/8 cards
viewed clean). Awaiting independent proofread; not FINAL.
