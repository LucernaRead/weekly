NOT FINAL — W53 封面独立重校 round3（整轮全量复校，2026-12-21）

范围：SOP.md 全文（附则五封面规范）、前两轮报告（23 条 + 2 条）、cover.json、IMAGE-CREDITS.md、12 核心 WEEKLY-KIT + P1–P7 原文（content12/34/56/7 与 text.md）、tools/cover.mjs LIMITS；12 读者语 teaser/caption/alt ×12、more 摘要 72×12、word 释义 12×12、页标题 ×12 全量重读；84 图逐张打开看（6 张拼板在 scratch qc/）；许可逐张对 IMAGE-CREDITS；自跑 `node tools/cover.mjs 2026-w53`（RC=0，写 12 html）与 checkCover（0 problems）；en/ja/zh-tw 三读者语本地预览截图目检。只写本报告，未改 cover.json，未发布。

## 修复项验证关闭（round2 的 2 条）
1. nl more[0].summary.ru 已改纯拉丁「oliebollen」（首字母 U+006F）；全表混排扫（西里尔/希腊/拉丁混排 token）为 0。✔
2. zh-tw-2 已换普通篮球比赛图（室内跳球、无马匹、无图内文字）；IMAGE-CREDITS 记录 Wikimedia Commons File:Internationaal basketbaltoernooi in de RAI… Bestanddeelnr 910-8009.jpg — Joop van Bilsen / Anefo, CC0，本轮到 Commons 原页核实作者与 CC0 许可一致。✔

## 整轮全量核（通过项）
- 12 读者语同一套 12 条（含本语区）；headline 12/12、excerpt 12/12、more[0..5] 标题 72/72 与核心 P1–P7 原文逐字一致（归一化空白后在核心 content/text.md 中逐条命中）；more 页锚点 2–7、word 页锚点（it=7，其余=1）、pages 7 个版名与核心栏目对应；checkCover 0 problems，LIMITS 全过。
- 12 语文本全量重读：原生度、事实与限定词保留（JTB 预测、养老金待国会确认、ENEM 成绩、参议院 28–30 日审议+31 日期限等前轮修复均在）、未来事件不写已然、简繁读者语本地化差异在（週/星期、雪梨/悉尼、伯斯/珀斯、計程車/出租车等；简繁完全同文仅 ko caption「海上的日出」一处，字形本同）、无内部结构语义（周次/语言代码/占位/链接/流程词扫描零真命中）、无国际政治（fr pages「Politique」为法国国内版名）；跨读者语数字一致性扫无事实分歧（差异均为日期/时间格式与拼写数字）。
- 84 图逐张看：与条目不误导、无水印/logo/题字（前轮裁定接受的小招牌/书脊字/版画签名维持原裁定）；槽位尺寸全对（lead 与 more[0,3,4,5] 1200×800、more[1,2] 800×800），全 ≤400KB（最大 pt.webp 335,922 B）；IMAGE-CREDITS 84/84 来源行齐、尺寸/字节与实际文件全量相符；精确重复仅 ja-3/zh-tw-5 一组（已裁定可接受）。
- 预览 en/ja/zh-tw 截图：12 article 齐、无溢出、无导航/搜索/芯片/页脚/CTA，12 份 html 交互标签（nav/button/form/input/footer/a/script）计数均为 0。

## 问题清单（本轮新发现 1 条）
1. pt / more[3].summary.ko / 「브라질 연휴 영화와 1월에 나오는 ENEM 결과, 새 방송 이야기예요。」/ 韩语句以日式全角句号「。」（U+3002）结尾，其余全部韩语字段均用西式句号「.」——改「…이야기예요.」。全表标点专项扫（韩语字段含「。/、」、日/中字段含 ASCII 句号、拉丁字段含「。」）仅此一处真命中。

结论：NOT FINAL。前两轮 25 条全部关闭；本轮新发现问题 1 修复后，须再整轮全量复校至零问题才可判 FINAL。
