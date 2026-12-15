FINAL — zero issues in this full independent round.

# Proofread independent round 1 — 2026-w52-ja-zh-cn VOL.9

Date: 2026-12-14. Fresh skeptical pass per brief-proofreader.md.
Read in full: SOP.md, weekly-git/AGENTS.md, WEEKLY-KIT.md,
SYNC-LOG.md, builder proofread-round1.md, ABSTRACT.txt, and the
complete visible text (text.md P1–P8) against all 8 cards viewed
full-size. Core-ja is the same Japanese + Simplified-Chinese form
(round-4 FINAL); this edition was NOT passed on sameness — the
Simplified explanation layer was re-read sentence by sentence
against the Japanese. No edition files changed except this report;
nothing inserted/committed/pushed.

## Four SHA — recomputed, all match dispatch/KIT exactly

- text 38,325 B `2350bdcd0d3aa54d62913e34a9150b75a0d6d4b07fa8a289d05dedca8e7aa81c`
  (first line: `# Lucerna 日语周报 VOL.9 — M-1グランプリ新王者・今年の漢字「嵐」・全日本フィギュア`)
- print 916,947 B `de93aedc9cbaece3d1a6f6845f388fc3753b080abc69c55e21b75ac284022159`
- web 1,732,768 B `775454f384b057d644d21f64683fe288e4e5ea74b0c520e3663f148030775529`
- ABSTRACT 357 B `6552c7689405203926f2ff3e0e9648a0593b07e67f5855da3c39225191a63b87`
  (single Simplified line, no ASCII double quotes; VOL.9/A2–B2/150题 true)

## Explanation layer (Simplified Chinese, native) — checked, clean

- 優勝→冠军 (P4 gloss; P8 notes 冠军奖金/男女单人冠军优先入选2027世锦赛代表）, not 赛事.
- 風物詩→季节的风物 (P3); 冬至→一年中白天最短的一天 (P2/P7/Q101/Q142).
- 男女各58校→男女各58所学校 (Q50 note); scope men+women each, not total.
- 品目→167个品目 (P6/Q83/Q112/Q140); Q96 note「2027年到4月已知的涨价4,144个品目」
  keeps the announced/known scope of 分かっています.
- 〜までに (P7 clinic + frame): 表示期限要用「までに」/在……之前请……;
  deadline-inclusive reading consistent with P2 27日までに出してください
  and Q19 note. No まで/までに confusion anywhere.
- P7 reader letter complete: example labelled in Japanese and Chinese
  （编辑部示例信，非真实来信；上期最佳作文未收到，VOL.10刊登。新主题：《我的今年汉字》）;
  no invented real letter. Preview (VOL.10) promises match that disclosure
  （红白12月31日、箱根1月2·3日、大学橄榄球半决赛1月2日、仕事始め1月4日）.
- Golden phrases P7: 8, verbatim from this issue (ja-core-checks PHRASE=1×8),
  Chinese renderings accurate, page refs 第1/1/2/3/4/5/6/7面 correct.
- あなたは？→你呢？(P2/P3/P5) second person consistent; no person drift.
- Traditional residue: none in explanation/furniture/ABSTRACT. Traditional-
  looking characters （紅語約時選開東風題後書間話愛編頂長問結練個認館順進熱門魚龍運）
  all occur only inside Japanese core words/proper nouns （紅白、東京會舘、門真市、木原龍一）.
- Gloss words all present in page text; qualifiers kept （約/史上最多/初めて/
  優先して/分かっています/報道されています/予定） in body, questions and notes.

## Exercises / answers — all 150 re-derived

Registry dumped and counted by me: 150 continuous, per page
10/18/18/18/18/18/12/38; levels A2 48 / B1 75 / B2 27; types
完成句子50 单选51 词汇配对12 造句8 判断对错11 完形单选13 翻译4 写作1;
单选 keys A17/B17/C17 — all exactly as KIT states. Badges on cards match
registry levels. Every key re-derived from stem/body/chart (P8 printed
answers read in full): no wrong key, no ambiguous stem found.
Q31 key A=42 （红组21组＋白组21组，特别企画2个另计） matches P3 body.
Arithmetic re-checked: 45,473/218,570=20.8%, 45,473/17,076≈2.7倍，
167<217, 20,368>2万， 5.6億 vs 7.5億 ≈25%減， 100円+11%=111円.
P6 chart bars proportional to 45,473/17,076/11,606.

## Facts / dates

Weekdays verified `TZ=Asia/Tokyo date -d`: Dec 14 Mon, 20 Sun, 21 Mon,
22 Tue （冬至）, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 29 Tue,
31 Thu; Jan 2 Sat, 3 Sun, 4 Mon, 10 Sun — every printed weekday agrees.
Internal fact consistency (names, counts, schedules, cross-refs
2面・4面/3面/7面/8面， contents box) checked page by page; external facts
are the core's, fresh-checked in core round 4, content byte-identical here.
TO-FILL exactly 5, verbatim (P1 M-1 champion; P3 紅白曲目； P4 フィギュア優勝者；
P4 駅伝優勝校； P4 天皇杯結果） in text.md, SVG and pdftotext; no invented
winners/quotes/polls. No international politics.

## Mechanical gates — re-run by me

- occlusion_audit: selftest OK, **0 flags**.
- boxtitle_check: 35 titles, 490 body lines, **0 DEFECT** (box right edges clean).
- spill_sweep: 35 boxes, **0 SPILL** (145 OBSERVE).
- p8.py compare vs core: **CLEAN**, 150/150 noted both sides,
  missing=[] extra_count=0 keydiff=[] (note-set equal).
- freeze.py diff --strict-cjk: +0/−0 strings every page, added CJK 0,
  added Latin 0; 8 SVGs byte-identical to core (cmp re-verified after
  registry dump; four SHA unchanged).
- ja-core-checks: PHRASE=1×8, kinsoku [], TO-FILL=5, VOL.9=10, VOL.8=0.
- PDFs: 8 pages both, 1462.5×2025 pt; pdftotext print = web
  byte-identical, 51,255 B each.
- pdffonts: JP + SC dual layer in both PDFs (print NotoSans/SerifCJKjp +
  NotoSans/SerifCJKsc; web Lucerna-prefixed JP + SC). No wrong-glyph spots
  on cards; CJK↔Latin junctions clean (P6「約 2.7倍」, P7「作文は 8面です」).
- 8 cards viewed full-size: no overflow, overlap, footer intrusion, or
  caption/image mismatch (microphone P1, osechi P2, Kiyomizu-dera P3,
  Tokyo Tower P8; CC0 credits printed).

## Verdict

FINAL. Zero issues in this independent round; the 5 TO-FILL items remain
to be filled at their stated dates before publication, as KIT records.
