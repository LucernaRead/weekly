NOT FINAL — W53 封面独立重校（整轮全量复校，2026-12-21）

范围：SOP.md 全文（附则五封面规范）、上一轮报告 23 条、cover.json、IMAGE-CREDITS.md、12 核心 WEEKLY-KIT + P1–P7 原文、tools/cover.mjs LIMITS；12 读者语 teaser/caption/alt ×12、more 摘要 72×12、word 释义 12×12、页标题 ×12 全量重读；84 图逐张打开看（拼板 + 放大图在 scratch qc/）；新图 17 张中抽核 9 张到 Wikimedia Commons 原页；自跑 `node tools/cover.mjs 2026-w53`（RC=0，写 12 html）与 checkCover（0 problems）；en/ja/zh-tw 三读者语本地预览截图目检。只写本报告，未改 cover.json，未发布。

## 上一轮 23 条逐项验证（全部关闭）
1. zh-tw excerpt 已恢复逐字：「12月31日星期四午夜，台北101放360秒煙火，…」与核心 P1 逐字一致，无「2026年」。✔
2. ja more[4] 12 读者语全部带 JTB 预测限定（forecast/Prognose/Prévision/预测/預測/전망/予測では等），无过去时已然表述。✔
3. pt more[3] 12 读者语全部为 ENEM 成绩/结果（results/Ergebnisse/résultats/notas/结果等），无「一月考试」。✔
4. it more[4] 12 读者语全部为参议院 28–30 日审议、31 日期限。✔
5. es more[4] 12 读者语全部保留养老金 +3.5% 待国会确认限定（awaiting Congress / à la espera del Congreso / 尚待國會確認等）。✔
6. ja word.gloss.it 已改「gli staffettisti」。✔
7. it more[3].summary.fr 已改「25 chansons restent secrètes jusqu'au festival, du 16 au 20 février à l'Ariston」；同型扩大核其余 11 语，均通顺。✔
8. zh-cn teaser.de 已改「Viele in China reisen, nordwärts zum Eis, südwärts zur Wärme」；es/pt 已改回 mucha gente / muita gente 量级；同型扩大核其余 9 语，无夸大。✔
9. zh-cn more[1].summary.ja 已改「年越し番組」，无未译中文词。✔
10. es-2 已换跑步图（Egmond 半程马拉松，CC0）。✔
11. pt-2 已换跑步图（Enschede 马拉松，CC0）。✔
12. nl-2 已换速滑图（Thialf 速滑，CC0，Commons 原页核实作者 Eric Koch for Anefo）。✔
13. fr-2 已换法国足球图（1924 法比比赛，Agence Rol，PD，Commons 原页核实）。✔
14. ko-2 已换篮球图（1952 荷兰对比利时篮球，CC0，Commons 原页核实，无横幅字/日期戳）。✔
15. zh-tw-1 已换烟火图（Firework Bouquet，CC0）。✔
16. ko-4 已换计算器/桌面图（CC0），配数字/工资条目。✔
17. ru-3 已换信封图（Letter pro，CC0，Commons 原页核实作者 Jotahin）。✔
18. es-4 已换 Puerta del Sol 图（CC0，Commons 原页核实作者 Joost Evers / Anefo）。✔
19. zh-tw-4 已换台北101夜图（CC0，Commons 原页核实作者 Syced）。✔
20. fr-3 已换游戏手柄图（Gamepad Joel，PD，Commons 原页核实作者 Mzacha）；fr-5 已换无字笔记本+钢笔图（CC0）。✔
21. es-3 已换无 logo 手机图（放大目检，屏上无品牌字）；zh-cn-3 已换毛笔图（CC0，Commons 原页核实作者 Gary Todd）；ja-1 已换无 logo 麦克风图（放大目检无 Blue 标）；ko-3 改用 notes.jpg 同源图（与 ja-3/zh-tw-5 同源重复已裁定可接受）。✔
22. zh-tw lead 图下缘英文题字带已裁掉，放大目检无题字。✔
23. IMAGE-CREDITS.md 全量对账：84/84 记录的尺寸与字节数与实际文件逐一相符，无不符项。✔

## 整轮全量核（通过项）
- 12 读者语同一套 12 条（含本语区）；headline 12/12、excerpt 12/12、more[0..5] 标题 72/72 与核心 P1–P7 原文逐字一致（脚本归一化空白后在核心 content/text.md 中逐条命中）；more 页锚点 2–7、word 页锚点（it=7，其余=1）、pages 7 个版名与核心栏目对应；checkCover 0 problems，LIMITS 全过。
- 12 语文本全量重读：限定词保留（JTB 预测、待国会确认）、未来事件不写已然、简繁读者语本地化差异在（週/星期、雪梨/悉尼、伯斯/珀斯、計程車/出租车等）、无内部结构语义（周次/语言代码/占位/链接/流程词扫描零真命中）、无国际政治（fr pages「Politique」为法国国内版名）；摘要数字与核心逐一对得上（时间写法 20:45/8.45 p.m. 类格式差异除外）。
- 84 图逐张看：槽位尺寸全对（lead 与 more[0,3,4,5] 1200×800、more[1,2] 800×800），全 ≤400KB（最大 pt.webp 335,922 B）；IMAGE-CREDITS 84/84 来源行齐、大小/尺寸与实际文件全量相符；新图抽核 9/17 到 Commons 原页（fr-2、fr-3、es-2、es-4、nl-2、ru-3、ko-2、zh-cn-3、zh-tw-4），许可（PD/CC0）与作者与记录一致；精确重复仅 ja-3/zh-tw-5 一组（已裁定可接受）。
- 预览 en/ja/zh-tw 截图：12 article 齐、无溢出、无导航/搜索/芯片/页脚/CTA，12 份 html 交互标签（nav/button/form/input/footer/a）计数均为 0。

## 问题清单（本轮新发现 2 条）
1. nl / more[0].summary.ru / 「Четверг, 31 декабря: очереди за оliebollen и новогодняя лотерея.」/ 词内混排：首字母是西里尔 о（U+043E），其余 liebollen 是拉丁字母——应改纯拉丁「oliebollen」（或俄语转写）。全量混排扫描仅此一处真命中。
2. zh-tw-2（more[2]「連假球場不休息，職籃週末開打」配图）/ 图为一百多年前骑马打篮球的老照片，画面主体是马匹与骑手，且图内有大号手写英文题字「SHOOTING FOR THE BASKET / BASKET BALL, DURLAND'S / 310-11」/ 核心 P4 有图注解释「騎馬打籃球（資料照片）」，但封面 more 条目无图注字段，读者只见马匹配台湾职篮标题/摘要，运动与地点双误导，且违 SOP 图内无文字——换普通篮球图（可参照 ko-2 的 CC0 篮球图路子），或至少裁掉题字并换可辨篮球画面。

结论：NOT FINAL。上一轮 23 条全部关闭；本轮新发现问题 1–2 修复后，须再整轮全量复校至零问题才可判 FINAL。
