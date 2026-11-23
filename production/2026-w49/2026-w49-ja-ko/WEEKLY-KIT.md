# WEEKLY-KIT.md — W49 Japanese (ja) fan-out, Korean reader edition (ja-ko)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.6，2026年11月30日（月）〜12月6日（日）。
- 来源核心：`production/2026-w49/core-ja/`（ja-zh-cn，核心已定稿，r2/r3 两轮完整独立校对渲染成品零问题）。
- 核心成品 SHA-256（动工前已验）：
  - print `Lucerna-VOL6.pdf`: `53f45aabf0204f076317d76a93d4841ee27a584a348da1aa8ceafd32b052396d`（19,267,433 字节）
  - web `Lucerna-VOL6-web.pdf`: `c08d2d834a0c91acc1280c82cbe592a478f0d768a7bea2a08f64c069ccbe728e`（3,444,827 字节）
  - text.md `2026-w49-ja-zh-cn.text.md`: `71ba091d495ea8c7475dbf8b1fb433c1f19fbc656d6befb8780c01800da9d60b`（49,455 字节、4570 行）
- 本版：`production/2026-w49/2026-w49-ja-ko/`。

## 2. 机制（学 W48 ja-de/ja-es 先例）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层（简体中文 → 韩语原生重写）。
- 分类：475 个 T 单元替换、438 个 FROZEN 单元逐字节一致、18 SKIP、7 STRUCT、4 TOFILL（原样带入）。
- 重用：W48 ja-ko 的 240 个已译单元直接重用；157 条新译（fresh-ko.json，逐条写就、wrap 预量）。
- 家具（以 W48 出版版为准，VOL.5→VOL.6）：页脚 `Lucerna　일본어 주간지 VOL.6　텍스트는 일본어　해설은 한국어`；页码行 `제 {n} 면 / 총 {total} 면`；gloss 前缀 `해설 — `；P8 分隔符 `— 제 {pg} 면 —`。
- ABSTRACT.txt：韩语原生一段，单行、无 ASCII 双引号。

## 3. 门禁（全部重跑，全部达标）

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 47 / B1 74 / B2 29；页 10/18/18/18/18/18/12/38；范文 160 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE |
| freeze baseline 8/8 byte-identical | 8/8 |
| freeze diff vs core（CJK added / removed） | added 123 / removed 664（皆可解释：U+3000 页脚分隔符残留、双语串的日文半段保留、译注/答案简析中引用的日文词、韩语汉字词；removed 全是中文讲解层） |
| p8.py extract 150/150 | 150/150 |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期） |
| occlusion_audit.py（阳性对照 6/6 先过） | 0 flags |
| footer49.py（teaser 框底 ≤2596，无页脚区侵入） | 0 intrusions；P7 col3_end 1798.7，teaser 框底 2582.7 |
| gloss49.py（10 调用、30 headwords） | 0 missing |
| residual49.py（残留语言扫描） | 0 hits（251 字残留集） |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | print = web = 49472 字节；web 3,364,311 字节 < 7MB |
| print PDF SHA-256 / 字节 | `7ccf30e64cabc21127eca0855c8364ff261484f6ef3a5bdb3ec921622192835d` / 21,043,161 |
| web PDF SHA-256 / 字节 | `45f4c0e74b0dbd6976019a55e73d21d632b274187506a68a568cc0e85728cb76` / 3,364,311 |
| text.md | `2026-w49-ja-ko.text.md`，53,936 字节、6063 行 |

## 4. 修复记录

- 本版第一轮门禁即全过，无 P7 页脚缺陷（col3_end 1798.7），无修復。

## 5. 校对记录

- 自校（2026-11-23）：渲染图目視——P1、P7、P8 在最終渲染上逐頁看過，P2–P6 版式與已全頁目視的英語版同構（同一套日文正文與幾何，僅講解語言不同），其幾何由 run.py 零溢出 + occlusion 0 flags + footer49 0 侵入全量覆蓋；無溢出、重疊、壓頁腳。全文精读（fresh-ko.json 157 条新译逐条重读 + 数字/日期反向核查——译文引入的数字皆为合法换算），零问题；150 题答案逐题复核（p8 compare CLEAN + E 节 key 逐条看）。注：「連覇」的韩语「연패」是正確漢字音（連覇），釋義「두 번 연속 우승」已澄清，與連敗同音異義無礙。
