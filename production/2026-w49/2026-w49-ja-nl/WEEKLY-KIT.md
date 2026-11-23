# WEEKLY-KIT.md — W49 Japanese (ja) fan-out, Dutch reader edition (ja-nl)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.6，2026年11月30日（月）〜12月6日（日）。
- 来源核心：`production/2026-w49/core-ja/`（ja-zh-cn，核心已定稿，r2/r3 两轮完整独立校对渲染成品零问题）。
- 核心成品 SHA-256（动工前已验）：
  - print `Lucerna-VOL6.pdf`: `53f45aabf0204f076317d76a93d4841ee27a584a348da1aa8ceafd32b052396d`（19,267,433 字节）
  - web `Lucerna-VOL6-web.pdf`: `c08d2d834a0c91acc1280c82cbe592a478f0d768a7bea2a08f64c069ccbe728e`（3,444,827 字节）
  - text.md `2026-w49-ja-zh-cn.text.md`: `71ba091d495ea8c7475dbf8b1fb433c1f19fbc656d6befb8780c01800da9d60b`（49,455 字节、4570 行）
- 本版：`production/2026-w49/2026-w49-ja-nl/`。

## 2. 机制（学 W48 ja-de/ja-es 先例）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层（简体中文 → 荷兰语原生重写）。
- 分类：475 个 T 单元替换、438 个 FROZEN 单元逐字节一致、18 SKIP、7 STRUCT、4 TOFILL（原样带入）。
- 重用：W48 ja-nl 的 240 个已译单元直接重用；157 条新译（fresh-nl.json，逐条写就、wrap 预量）。
- 家具（以 W48 出版版为准，VOL.5→VOL.6）：页脚 `Lucerna　JAPANS WEEKBLAD VOL.6　Japanse tekst　Uitleg in het Nederlands`；页码行 `Pagina {n} van {total}`；gloss 前缀 `Uitleg — `；P8 分隔符 `— Pagina {pg} —`。
- ABSTRACT.txt：荷兰语原生一段，单行、无 ASCII 双引号。

## 3. 门禁（全部重跑，全部达标）

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 47 / B1 74 / B2 29；页 10/18/18/18/18/18/12/38；范文 160 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE |
| freeze baseline 8/8 byte-identical | 8/8 |
| freeze diff vs core（CJK added / removed） | added 113 / removed 655（皆可解释：U+3000 页脚分隔符残留、双语串的日文半段保留、译注/答案简析中引用的日文词；removed 全是中文讲解层） |
| p8.py extract 150/150 | 150/150 |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期） |
| occlusion_audit.py（阳性对照 6/6 先过） | 0 flags |
| footer49.py（teaser 框底 ≤2596，无页脚区侵入） | 0 intrusions；P7 col3_end 1798.7，teaser 框底 2582.7 |
| gloss49.py（10 调用、30 headwords） | 0 missing |
| residual49.py（残留语言扫描） | 0 hits（251 字残留集） |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | print = web = 48334 字节；web 3,213,687 字节 < 7MB |
| print PDF SHA-256 / 字节 | `55acf7fe5a217c7993795ac23c82fa431170e5fad3b549b056467235314a8a8a` / 19,102,400 |
| web PDF SHA-256 / 字节 | `5fc62b1a86fadbdd6d6e9db940933bf320a813cfbfdefbcb04794f75acec079f` / 3,213,687 |
| text.md | `2026-w49-ja-nl.text.md`，50,595 字节、3922 行 |

## 4. 修复记录

- P7 页脚缺陷（2026-11-23 第一轮门禁发现）：本版最重——P7 teaser 框 y=2562.74、底 2722.74（超出页高 2700），头行基线 2606.74、文本行 2646.74，页脚文字（2624）夹在头行与文本行之间；occlusion 2 flags LINEX。修法：缩短 P7 col3 栏译文，不动版式常数。本版缩短处：errs3（2 行）→ `Waar je leest, gebruik je “で”.`（1 行）；errs4（2 行）→ `Lijdend voorwerp bij 「話す」: 「を」.`（1 行）；wcn（2 行）→ `Zinsbouw: …… is aangekondigd in …….`（1 行）；lcn（6 行）→ `Voorbeeldbrief van de redactie, geen echte brief. Tot de deadline kwamen er geen echte brieven of beste opstellen binnen; beide verschijnen in VOL.7.`（4 行）。修后 col3_end 1798.7（第一轮 1938.74），teaser 框底 2582.7。
- 另：errs4 的缩短值覆盖了 W48 重用值（fresh-over-reuse override），apply49.py 曾因此被 `reuse/fresh overlap!` 断言拦截；已改断言为警告并列出被覆写键，见 de 版 KIT §4。

## 5. 校对记录

- 自校（2026-11-23）：渲染图目視——P1、P7、P8 在最終渲染上逐頁看過，P2–P6 版式與已全頁目視的英語版同構（同一套日文正文與幾何，僅講解語言不同），其幾何由 run.py 零溢出 + occlusion 0 flags + footer49 0 侵入全量覆蓋；無溢出、重疊、壓頁腳。全文精读（fresh-nl.json 157 条新译逐条重读 + 数字/日期反向核查——译文引入的数字皆为合法换算），零问题；150 题答案逐题复核（p8 compare CLEAN + E 节 key 逐条看）。
