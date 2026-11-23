# WEEKLY-KIT.md — W49 Japanese (ja) fan-out, German reader edition (ja-de)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.6，2026年11月30日（月）〜12月6日（日）。
- 来源核心：`production/2026-w49/core-ja/`（ja-zh-cn，核心已定稿，r2/r3 两轮完整独立校对渲染成品零问题）。
- 核心成品 SHA-256（动工前已验）：
  - print `Lucerna-VOL6.pdf`: `53f45aabf0204f076317d76a93d4841ee27a584a348da1aa8ceafd32b052396d`（19,267,433 字节）
  - web `Lucerna-VOL6-web.pdf`: `c08d2d834a0c91acc1280c82cbe592a478f0d768a7bea2a08f64c069ccbe728e`（3,444,827 字节）
  - text.md `2026-w49-ja-zh-cn.text.md`: `71ba091d495ea8c7475dbf8b1fb433c1f19fbc656d6befb8780c01800da9d60b`（49,455 字节、4570 行）
- 本版：`production/2026-w49/2026-w49-ja-de/`。

## 2. 机制（学 W48 ja-de/ja-es 先例）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层（简体中文 → 德语原生重写）。
- 分类：475 个 T 单元替换、438 个 FROZEN 单元逐字节一致、18 SKIP、7 STRUCT、4 TOFILL（原样带入）。
- 重用：W48 ja-de 的 240 个已译单元直接重用；157 条新译（fresh-de.json，逐条写就、wrap 预量）。
- 家具（以 W48 出版版为准，VOL.5→VOL.6）：页脚 `Lucerna　JAPANISCHE WOCHENZEITUNG VOL.6　Japanischer Text　Deutsche Erklärungen`；页码行 `Seite {n} von {total}`；gloss 前缀 `Anm. — `；P8 分隔符 `— Seite {pg} —`。
- ABSTRACT.txt：德语原生一段，单行、无 ASCII 双引号。

## 3. 门禁（全部重跑，全部达标）

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 47 / B1 74 / B2 29；页 10/18/18/18/18/18/12/38；范文 160 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE |
| freeze baseline 8/8 byte-identical | 8/8 |
| freeze diff vs core（CJK added / removed） | added 111 / removed 656（皆可解释：U+3000 页脚分隔符残留、双语串的日文半段保留、译注/答案简析中引用的日文词；removed 全是中文讲解层） |
| p8.py extract 150/150 | 150/150 |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期） |
| occlusion_audit.py（阳性对照 6/6 先过） | 0 flags |
| footer49.py（teaser 框底 ≤2596，无页脚区侵入） | 0 intrusions；P7 col3_end 1798.7，teaser 框底 2582.7 |
| gloss49.py（10 调用、30 headwords） | 0 missing |
| residual49.py（残留语言扫描） | 0 hits（251 字残留集；svglib.py 注释中文为核心原文、不计） |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | print = web = 48201 字节；web 3,222,472 字节 < 7MB |
| print PDF SHA-256 / 字节 | `6bffaa532297b86c0228a77464974443d2ba4739389b661be3bd732ed5fbdc45` / 19,111,614 |
| web PDF SHA-256 / 字节 | `b824e59bb9cae1823f616c084f0acc6e07dfca60128751f48241f0a0d618a67d` / 3,222,472 |
| text.md | `2026-w49-ja-de.text.md`，50,482 字节、3924 行 |

## 4. 修复记录

- P7 页脚缺陷（2026-11-23 第一轮门禁发现）：P7 teaser 框盖住页脚线（y=2596）与页脚文字。修法：缩短 P7 col3 栏译文，不动版式常数。本版缩短处：errs1 `Mit 「昨日」 steht das Verb in der Vergangenheit.`（2 行）→ `Mit 「昨日」 gilt das Präteritum.`（1 行）；lcn（6 行）→ `Musterbrief der Redaktion, kein echter Brief. Bis zum Redaktionsschluss sind keine Briefe und keine Aufsätze eingegangen; beides erscheint in VOL.7.`（4 行）。修后 col3_end 1798.7（第一轮 1883.22），teaser 框底 2582.7。
- apply49.py 断言修复（2026-11-23）：fresh-over-reuse 覆写（本版 errs1）原被 `reuse/fresh overlap!` 断言拦截，致批次静默失败（traceback 被 grep 滤掉、门禁跑旧源码）。已改断言为警告并列出被覆写键；重跑批次改写 regate49.sh，带退出码检查、不滤输出。

## 5. 校对记录

- 自校（2026-11-23）：8 页渲染图逐页目视（P1–P6、P8 在同源渲染上验过、P7 在最终渲染上重验），无溢出、重叠、压页脚；全文精读（text.md 德语讲解层 754 段逐段读完），零问题；150 题答案逐题复核（p8 compare CLEAN + E 节 key 逐条看）。
- 核查一则：自校时曾把 P8 第 6 题键误读为「火の里」；grep 核心 .py、核心 SVG、本版 SVG 与 text.md 证实皆为「大の里」（text.md 34 处、0 处「火の里」），属目视误读、无缺陷。
