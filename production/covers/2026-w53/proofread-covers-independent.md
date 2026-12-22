NOT FINAL — W53 封面独立校对（整轮全量，2026-12-21）

范围：SOP.md 全文（附则五封面规范）、cover.json、IMAGE-CREDITS.md、12 核心 WEEKLY-KIT + P1–P7 原文（content12/34/56/7）、tools/cover.mjs LIMITS；12 读者语 teaser/caption/alt、more 摘要 72×12、word 释义 12×12、页标题 ×12 全量读；84 图逐张打开看（拼板在 scratch qc/）；许可逐张对 IMAGE-CREDITS 与各 core KIT/CREDITS（W52 补图查 W52 KIT）；自跑 `node tools/cover.mjs 2026-w53`（RC=0，写 12 html）与 checkCover（0 problems）；en/ja/zh-tw 三读者语本地预览截图目检（12 article、无溢出、无导航/搜索/芯片/页脚/CTA，交互标签 0）。只写本报告，未改 cover.json，未发布。

## 结构核（通过项）
- 12 读者语同一套 12 条（含本语区）；headline 12/12 与核心 P1 逐字一致且 ≤LIMITS；excerpt 11/12 为 P1 开头整句逐字（zh-tw 例外，见问题 1）；more[0..5] 对应 P2–P7、标题逐字（fr more5 为 P7 栏目副题）、页锚点 2–7 全部正确；word 页锚点正确（it=7，其余=1 且词在 P1）；pages 7 个版名与核心栏目对应。checkCover 0 problems，字段 LIMITS 全过。
- 无内部结构语义（周次/语言代码/占位/链接/流程词扫描零命中，真命中无）；无国际政治内容（fr pages「Politique」为法国国内版名，合规）；简繁读者语有本地化差异（週/星期、雪梨/悉尼、伯斯/珀斯、計程車/出租车、級別/级别等），未见纯转码痕迹。
- 图片尺寸槽位全对（lead 与 more[0,3,4,5] 1200×800、more[1,2] 800×800），84 张全 ≤400KB（最大 pt.webp 335,922 B）。
- 许可 84/84 找到来源行（PD/CC0）；zh-tw-3 teatro_real1890.jpg 精确许可行已确认：W52 core-es KIT「1890 年 Teatro Real 舞会版画（560×414，78,279 B，q75）| PD，承 W51 已核文件压缩版；图说署名 dominio público (Wikimedia Commons)」；de-2 fussball1905 许可在 W52 core-de KIT（unknown 1905, public domain），W53 KIT 只记「copied, unused」。

## 问题清单（target / 字段 / 原文 / 应改）

### 文本
1. zh-tw / excerpt / 「2026年12月31日星期四午夜，台北101放360秒煙火，香港維港放15分鐘。…」/ 核心 P1 原文无「2026年」：「12月31日星期四午夜，台北101放360秒煙火，…」——非逐字，删「2026年」。
2. ja / more[4].summary 全 12 读者语 / 如 en「Year-end travel in Japan: fewer travellers, but spending at a record high.」、ja「費用は最高になりました」、ko「비용은 가장 높아졌어요」、zh「花费却创了新高」/ 核心 P6 明示 JTB 数字是「予測」不是「実績」（「まだ起きていない旅行の予測です」），封面丢限定词且多语用过去时写成已发生结果——各语加「预测/ forecast」限定并改非过去时。
3. pt / more[3].summary 除 zh-cn/zh-tw 外 10 读者语 / 如 en「January brings exams and a new reality show」/ 核心 P5 是 ENEM 成绩 1月18日公布（as notas saem），不是一月考试；zh 两版「考试结果」正确——其余 10 语改「exam results」义。
4. it / more[4].summary 全 12 读者语 / 「Rome, 28 to 31 December: the Senate examines the 2027 budget law」/ 核心 P6：参议院 28–30 日审议、31 日为批准期限——改「28 to 30 December … deadline 31st」义，各语同步。
5. es / more[4].summary 全 12 读者语 / 「pensions up 3.5 percent」平述 / 核心 P6 明示养老金 decreto-ley「aún espera la convalidación del Congreso… sin darlo por cerrado」——保留「待国会确认」限定，或改述为已公布数字。
6. ja / word.gloss.it / 「la fascia di stoffa che i staffettisti passano…」/ 语法错：应为「gli staffettisti」。
7. it / more[3].summary.fr / 「25 chansons restent secrètes jusqu'au 16 au 20 février」/ 法语不通：应为「jusqu'au festival, du 16 au 20 février」一类。
8. zh-cn / teaser.de「Viel China ist unterwegs」不自然；teaser.es「media China viaja」、teaser.pt「metade da China viaja」把核心「很多人」夸大为「半个中国」/ 改回「many people」量级并顺德语。
9. zh-cn / more[1].summary.ja / 「中国各地で晚会とコンサートと映画があります」/ 「晚会」是未译中文词混入日语——改「年越し番組」等日语说法。

### 图片（误导，必须换）
10. es-2：美国足球队合影（球衣 USA、图内字 U.S. SOCCER TEAM）配圣西尔维斯特跑——运动与国家双误导，换跑步图。
11. pt-2：荷兰 1912 足球队合影配 São Silvestre 15km 跑——同上，换。
12. nl-2：公路越野自行车（PDM 队服字样）配标题「Maandag finales in Thialf」速滑决赛——运动误导，换速滑图（P4 虽有 veldrijden，但标题/摘要讲的是速滑）。
13. fr-2：米兰 San Siro 球场配 Ligue 1/Top 14——地点暗示错误（意大利），换法国球场/橄榄球图。
14. ko-2：意大利 Siena 篮球馆（横幅 TICINO 等意大利字 + 日期戳）配安养篮球迎新年——地点误导，换。
15. zh-tw-1：Copacabana 夜海滩配「最長的煙火不在台北」——巴西地点暗示且无烟火，换台湾/香港烟火类图。
16. ko-4：流感病毒电镜图配 more[4]「1月1日起改变的数字/最低工资」——主题误导（流感只是 P6 侧栏），换数字/工资类图。
17. ru-3：韩国圣诞建筑（十字架+韩式招牌）配「给严寒老人的信」——地点误导，换。
18. es-4 Westertoren（阿姆斯特丹地标）配西班牙工资/养老金条目——地点暗示错误，换（见弱匹配裁定）。
19. zh-tw-4 Colmar 圣诞市集（阿尔萨斯半木屋）配台湾最低工资条目——地点暗示错误，换。
20. fr-3 演唱会人群配 more[3]「一月游戏」——活动误导（条目无演唱会），换游戏类图；fr-5 图内广告字「THE SWAN PEN」为品牌文字，换无字图。
21. es-3 / zh-cn-3 手机屏「Ne」logo、ja-1 / ko-3 麦克风 Blue logo：小图标/品牌字入图，换无 logo 图或裁掉（手机屏小图标已披露，裁定不接受原样）。
22. zh-tw lead 图内英文题字「HONG KONG FROM THE HARBOUR」可见——历史照片题字，SOP 图内无文字，建议裁掉下缘题字带。

### 记录准确性
23. IMAGE-CREDITS.md 6 张大小与实际文件不符（修复后未更新）：en-3 记 24344 实 95584；fr-2 记 39820 实 100954；nl 记 189404 实 203796；ja-1 记 38586 实 34366；ja-2 记 88232 实 83910；ko-3 记 40116 实 42122。更新记录。

## 已披露弱点逐项裁定
- 跨 target 重复图 7 组（实测同源：phone es-3/zh-cn-3、manzoni it-4/ru-5、notes ja-3/zh-tw-5、concert fr-3/ko-1、microphone ja-1/ko-3、rink ru-2/ko-5、mountain ja-2/zh-cn-2，另 sunrise ko/zh-tw-0、books en-5/ja-5 近似）：重复本身不误导单条读者，可接受；但其中 phone/microphone 带 logo（问题 21）、manzoni 肖像见下，须处理者只因内容不因重复。
- es-4 Westertoren：必须换（问题 18，地点暗示荷兰）。
- ru-4 Rialto（蒙特利尔 Rialto 剧院立面）：画面为通用古典立面、无可辨地点标记，配工资数字不误导，可接受。
- pt-4 Gramado：巴西本国城镇教堂配巴西工资条目，不误导，可接受。
- zh-tw-4 Colmar：必须换（问题 19）。
- es-2 足球队合影：必须换（问题 10）。
- ko-2 篮球馆横幅字：必须换（问题 14，意大利横幅+日期戳）。
- 手机屏小图标：不接受原样（问题 21，裁屏或换图）。
- 小源图放大 it-1/it-3/it-4 略软：可接受（目检可辨、无误导）；同类 en-1（221px 源）、es-0、it-0 等放大亦软但可辨，一并接受，建议后续优先换大源。
- 另裁定可接受的弱匹配：en-3 奥克兰 Sky Tower（条目含新西兰 Gisborne 节）、en-4 Johnson 肖像（honours 主题）、it-4 Manzoni 肖像（意大利条目；ru-5 同图配俄语语言条目则人物暗示不当，建议 ru-5 换）、ja-2 山地徒步（箱根山区）、ja-3 笔记本（弱）、zh-cn-4 哈尔滨冰雕（出行目的地）、de-4 德累斯顿市集、fr-0 阿尔卑斯雪山、fr-4 斯特拉斯堡街景（小招牌）、es-0 起泡酒、nl-5 猫与油球、ko-5/ru-2 冰场、zh-cn-0 上海夜景。

结论：NOT FINAL。文本问题 1–9、图片问题 10–22、记录问题 23 全部修复后，须整轮全量复校至零问题才可判 FINAL。
