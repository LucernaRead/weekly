# WEEKLY-KIT — Lucerna Semanário coreano VOL.7 · 韩语扩散版（W50，读者语：葡萄牙语）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：韩语（ko）。读者语：葡萄牙语
（Portuguese）。本版为 ko 核心（`production/2026-w50/core-ko/`，round5 零问题定稿，
fix5 前）的扩散版：韩语正文一字不动（freeze diff + freeze baseline 见 §7），讲解层
（题目讲解、词汇注释、语法点、范文点评、读者园地说明等一切面向读者的解释文字）
按读者母语葡萄牙语原生重写，非机翻、非核心中文讲解层搬运。构建者自查本，不是最终定稿——
最终定稿由独立校对员复核。

**状态（2026-12-05）：ko sync-B 已完成（fix5 同步 + 重渲染 18:12–18:17 UTC，
门禁全过，见 §7）。round1（2026-12-05）未定稿，唯一问题 R1-1（升降级附加赛次回合
日期写错 12-13）已由 core-ko fix5 修正并同步进本版；**round2 已完成并定稿（proofread-round2.md，2026-12-05 18:45 UTC，结论：定稿——本轮零问题；定稿范围为当前这套产物，TO-FILL 待填项按 KIT 既定流程印前填入）。**（原句：round2 正在并行跑，本 KIT 写时盘上尚无 round2 报告。）**瘦身重渲染进行中，重渲染后须重校。**本 KIT 为新建（ko-pt 从未建 KIT）；产物指纹以
ko sync-B SYNC-LOG.md §5 ko-pt 节为准，本 KIT §9 数值已在盘上 sha256sum 复核，
与 SYNC-LOG 逐字节一致。**

**原图已瘦身（2026-12-05 20:29–20:32 UTC，ko-it 先例：A4×150 PPI q80）：本版 6 张原图
12,691,329 B → 244,835 B，print PDF 67,490,933 B → 8,913,914 B，web PDF 3,722,236 B →
3,178,589 B；文字层 md5 逐字节相同、.text.md 逐字节相同、门禁重跑全过（见 §7 瘦身小节与
SLIM-LOG.md）。全分辨率母带留磁盘（core-ko 及其他 ko-* 版硬链接，未动）。瘦身后须再做
一轮全量校对（round2 已定稿计入台账，瘦身后重校另派）。**

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
橄榄 #46581f、Newsreader、Noto Serif CJK KR / Noto Sans CJK KR、葡萄牙语讲解层）。
刊名 Lucerna（韩语无冠词，不加冠词，SOP §1）。VOL.7（台账
`production/volumes.json`：2026-W50=7，协调员分配，本构建未动）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
`content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、`render.py`
复用 ko 核心构建代码（讲解层经 ko-fanout-B2 替换，葡萄牙语字形）。
页脚：`Lucerna　SEMANÁRIO COREANO VOL.7　Texto em coreano　Explicações em português`
（`bslib4.py:67`）。刊头副标为「Texto em coreano　Explicações em português」。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案；`registry.json` 实测计数）。
按级别：A2 51 / B1 72 / B2 27。按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、
P7 12、P8 38。按题型：Completar 48 / Escolha múltipla 52 / Ligar 16 /
Texto com lacunas 13 / Formar frases 8 / Transformar 4 / Verdadeiro ou falso 4 /
Traduzir 4 / Escrever 1（与核心一致，题型名按读者语本地化）。
范文 156 字（核心实测，扩散未动；`run-ko-pt.log` model chars: 156）。
- P8 答案最小字号：9.975 pt（SOP §1.1 下限 9.75 pt；低于 11.25 pt 目标，按 §1.1
步骤 4 放行并记录；与核心同值 9.975 pt；PyMuPDF 实测 775 spans，答案区 329 spans
最小/中位同为 9.975 pt）。
- 输出：print PDF `Lucerna-VOL7-ko-pt.pdf`（CairoSVG 全量渲染，8 页）；
web PDF `Lucerna-VOL7-ko-pt-web.pdf`（`tools/webpdf.py`，文字层与 print PDF
文字层逐字节一致，pdftotext 三模式见 §7）；文本导出 `2026-w50-ko-pt.text.md`
（源码导出，42,268 字节，1,153 行，558 项，含 Answers 附录 150/150）；
`ABSTRACT.txt`（葡萄牙语读者版摘要，411 字节，见 §9）。

## 2. 逐版内容（与核心一致；讲解层为葡萄牙语）

- P1 头版（A2，10 题）：「12월 11일 금요일, 네 가지 소식이 한 번에」。12-11 四件事：
高考成绩单（T1）+ 韩史考试结果 10:00（T2）+ 首尔冬季庆典开幕（T3）+ 奥克谷计划开业
（T10）。数字框「숫자로 보는 금요일　Sexta-feira」；12-07–12-13 周历 + 来源
（KICE · 国史编纂委员会 · 首尔市 · K 联赛）；周历第 4 项
「12월 12일(토) — 개막식 18:00, NMIXX 나고야 쇼케이스, 승강 PO 2차전」、
第 5 项「12월 13일(일) — 광주 김장 적기」（12-13 仅为光州泡菜日，非附加赛日）；
目录；本周词「성적표」；图书馆照片 + 「바쁜 금요일」+ 简讯框；快问（7–10）。
- P2 生活（A2，18 题）：泡菜最佳时机：江陵 12-12 / 光州 12-13（Weatheri 2026 预报，
标注 전망일，非确定日）；推迟原因（厄尔尼诺，12-01 偏暖）；滑雪场开业
（奥克谷 12-11 计划、昆池岩 12 月第二周目标、伊利西安江村 12-04 目标、已开业清单）；
圣诞市场预约（乐天城 3 轮 12-07 14:00；免费但须预约）。滑雪框题
「스키장 개장 달력　Aberturas」、泡菜框题「김장 적기 달력　Kimjang」；
泡菜日历条（江陵 12-12 / 光州 12-13 / 大邱 12-06 / 釜山 2027-01-02）。
- P3 文化（A2→B1，18 题）：冬季庆典灯光步行路线（光化门 → 清溪川，灯笼节约 1.2 km，
18:00–23:00）+ Unfold X 最后一天 12-09（主题「리얼리티 체크」，14 天，免费）+
电影『청어』12-09 + 12 月上映表 + SeoulCon 12-29 / 敲钟仪式 12-31 / 溜冰场 12-18 +
圣诞市场。框题「12월 문화 달력　Calendário cultural」；圣诞照片第 3 栏。
- P4 体育（B1，18 题）：K 联赛 1 最终轮 12-05–06（Final B 已填：안양 1-0 광주,
제주 3-0 부천, 김천 4-1 포항；顺位 제주 7위 54점、안양 8위 53점、포항 9위 45점、
김천 10위 44점、부천 11위 33점、광주 12위 29점——fix5 同步；Final A / 亚冠 /
降级留占位框，TO-FILL #1）+ 升降级附加赛（首回合 12-09 周三 19:00 首尔衣恋主场、
次回合 12-12 周六 14:00 光州世界杯体育场；光州 FC 对首尔衣恋（12-05 决赛大邱 2-0
胜首尔衣恋，大邱升 K1）——fix5 同步）+ 夺冠回顾 11-28（FC 首尔 4-1 大田，
27,477 观众，孙政范 2 球，时隔 2016 年 10 年首冠，通算第 7 冠，第 33 轮已锁定）。
赛程图：4 框（12-05 / 12-06 / 12-09 / 12-12）。足球照片第 3 栏。
- P5 青年（B1，18 题）：AAA 2026 高雄 12-05–06（人气奖 11-05 已定，列出；大奖留占位框，
TO-FILL #3）+ 12 月首周回归（EXO-KASE 12-01、IVE/ONF 12-02、Code Kunst 12-03、
Mark 12-04——均按预定写，TO-FILL #4）+ NMIXX 日本出道 12-09 + 名古屋 showcase
12-12–13 + SBS 歌谣大战 12-24–25（观览申请截止 12-02）。回归日历 + 寒假框
（756 校抽样，因校而异）第 3 栏；框题「12월 청년 숫자　Números jovens」；无照片。
- P6 深读（B2，18 题）：「포근한 겨울, 왜 갑자기 추워져요?」（超强厄尔尼诺冬季展望：
12 月偏暖 50% / 接近 40% / 偏冷 10%；1 月 40/40/20；概率是月平均，非逐日预报）+
「수능 뒤의 시간표」（12-07 16:00 韩史考试异议审议 → 12-11 结果 → 수시 12-18 前 →
정시 2027-01-04–07）+ 泡菜时机推迟原因（气温标准 vs 偏暖的 12-01）。概率表
（气象厅 11-23 展望，注明来源）；框题「수능 뒤의 날짜　Depois do CSAT」；
日期清单末行「승강 2차전 — 12월 12일」（fix5 同步）；无图。
- P7 精讲（A2→B2，12 题）：A2「부터/까지」（庆典期间）、B1「예정/결과」区分
（开业、决赛、成绩公布）、B2「목표/예정」区分；易错诊所（「12월 11일」空格；
「개장를」→「개장을」；「겨울는」→「겨울은」；「성적표을」→「성적표를」）；
句型「~할 수 있다」；读者园地编辑部示例信 + 披露（无真实来信，承诺顺延 VOL.8）；
泡菜照片 2；8 条本周金句，全部逐字摘自本期正文（见 §3）；下期预告 VOL.8
（溜冰场 12-18、两部电影 12-16、SBS 歌谣大战 12-24–25、圣诞节、来信/优秀作文）。
- P8 测评＋答案（38 题）：A 年表 8、B 常识 8、C 迷你阅读 4（민준이的一周）、
D 造句 4、E 翻译 4（Q137–139 葡→韩、Q140 韩→葡）、F 配对 4、G 对话填空 5、
H 写作 1「12월 11일 금요일, 나의 하루」+ 范文（156 字，在 150–200 字范围内）。

**讲解层（本版特有）**：全部解释文字用葡萄牙语原生重写，包括 P1 桥接 gloss、每版
练习题干与题型名、词汇注释、P6 图表说明、P7 语法讲解与常见错误点评、P8 每题一句
葡萄牙语简析与范文点评、读者园地披露。韩语正文、标题、引文、金句一字不动。

## 3. 本周金句（P7，逐字摘自本期 P1–P6；与核心一致，葡萄牙语译文附后；`content7.py:119–126`）

1. 「네 가지 소식이 한 번에 와요」——Quatro notícias chegam juntas。(1면)
2. 「FC서울은 이미 일곱 번째 우승을 확정했어요」——O FC Seul já garantiu o sétimo título。(4면)
3. 「한능검 결과도 같은 날 나와요」——Os resultados do exame de história coreana também saem no mesmo dia。(1면)
4. 「인기상 수상자는 11월 5일에 정해졌어요」——Os vencedores do prémio de popularidade foram decididos a 5 de novembro。(5면)
5. 「전망일은 확정일이 아니에요」——O dia previsto não é um dia certo。(2면)
6. 「확률은 한 달 평균의 범주예요」——A probabilidade é uma média mensal。(6면)
7. 「서울의 밤에 불빛이 켜져요」——As noites de Seul acendem-se。(3면)
8. 「예정과 결과를 나눠야 해요」——É preciso distinguir previsto e resultado。(7면)

## 4. 趋势 / 事实来源（与核心一致，见核心 KIT；要点复述）

- 趋势池：`goals/lucernaread-social-media-operations/hidden_files/w50/trends/ko.md`
（16 项，T1–T16）。不编造比分、获奖者、分数线；赛程与发售均按预定写（예정/목표）。
- 12-11 四件事（T1–T3、T10）：高考成绩——在校生当天在校领取；毕业生/检定考试合格者
线上 09:00 起，在校生线上 14:00 起，成绩证明 18:00 起；线上领取至 2027-01-07 18:00；
정시报名 2027-01-04–07（KICE 2027 高考实施计划，2026-07-01）。韩史考试第 81 届
（11-28 周六考，仅高级）：异议审议结果 12-07 周一 16:00（预定），结果 12-11 周五 10:00；
高级分数线 1 级 80+ / 2 级 70+ / 3 级 60+；2027 年起 9 级公务员韩国史科目改由韩史考试 3 级+替代。
首尔冬季庆典 12-11 周五–2027-01-31（52 天），主题「판타지아 서울」；统合开幕式
12-12 周六 18:00 光化门广场；首尔之光光化门 12-11–2027-01-10（主题「윤슬, 시간의 수면」）、
光化门市场 12-11–2027-01-10、灯笼节 12-11–2027-01-31（清溪川约 1.2 km，18:00–23:00）、
首尔广场溜冰场 12-18–2027-02-09。奥克谷计划 12-11 开业（2027-02-20 闭场计划）。
- **光化门市场开业日冲突**：有报道写 12-04；本报从首尔市官方通告（12-11），趋势池已标注
印前复核（TO-FILL #7 覆盖开业核查）。
- K 联赛（T4）：最终轮 Final B 12-05 周六 / Final A 12-06 周日，均为 14:00（W49 KIT）。
第 37 轮已踢：11-28 周六 FC 首尔主场 4-1 大田（27,477 观众，孙政范 2 球），夺冠；
FC 首尔时隔 2016 年 10 年首冠，通算第 7 冠，第 33 轮已锁定。K 联赛 2：水原三星
（冠军）+ 水原 FC 直接升级。升级半决赛 12-02；附加赛决赛 12-05 16:30。降级附加赛：
首回合 12-09 周三 19:00（K2 球队主场），次回合 12-12 周六 14:00 光州世界杯体育场——
光州 FC（K 联赛 1 第 12 名）对 K2 附加赛决赛负者。**次回合是 12-12（周六），不是
12-13：K 联赛 12 月 4 日公告，多源已验；12 月 13 日（周日）是光州 김장（泡菜）活动
的日期，是另一个日期，不要混淆。**最终比分、最终排名、亚冠球队与降级球队尚无——
占位框，TO-FILL #1–2。11-28 夺冠结果绝不写成最终轮结果。
- AAA 2026（T5）：12-05 周六–12-06 周日，高雄国家体育场，台湾；两天约 10 万席已售罄；
Disney+ 独家直播；主持 12-05 子瑜·成韩彬，12-06 张员瑛（连续第 6 年）·池昌旭。
人气奖 11-05 已定（男团 Stray Kids、女团 NMIXX、男 solo 林英雄、女 solo 子瑜、
男演员 边佑锡、女演员 金惠奫）。大奖尚未公布——占位框，TO-FILL #3。
- 回归（T6）：12-01 周二 18:00 EXO-KASE（Kai·世勋小分队）出道迷你『Waking Up The City』
（7 首）；同日 Apink·辉人·HUI『Christmas Recipe』、AKMU『The Guest』。12-02 周三 18:00
IVE『Renegade』、ONF 特别专辑『White』。12-03 周四 Code Kunst 6 辑『Prankstar』
（14 首）。12-04 周五 Mark 2 辑『WINDMILL』（12 首）、金钟炫单曲。均按预定写；
发售确认是 TO-FILL #4。12-05–07 不编造发售。
- NMIXX（T7）：日本出道精选辑『N=MIXX』12-09 周三（12 首：6 首日语版 + 6 首原创）；
东京代代木 showcase 11-07–08 先行；名古屋 showcase 12-12 周六–12-13 周日。
- 泡菜（T8）：Weatheri 2026 预报（10-08 发布）：江陵 12-12 周六、光州 12-13 周日；
标准日均 ≤4°C + 清晨最低 ≤0°C；首尔时机 11-30（已过）、大邱 12-06、釜山 2027-01-02。
预报日，非确定日——报内明说；绝不用过去时写。
- 天气（T9）：气象厅 3 个月展望 11-23：厄尔尼诺自 2026 年 5 月起，12 月达峰；
12 月气温偏暖 50% / 接近 40% / 偏冷 10%；1 月偏暖/接近各 40%、偏冷 20%；
12 月/2 月降水量达到或高于常年各 40%。提醒：北极海冰减少 + 欧亚积雪可能带来骤冷/暴雪；
大雪安全短信 11-23 起扩大至 227 个市郡区（每小时 5 cm 阈值）。12-01 实况：全国偏暖
（首尔 5–13°C、釜山 13–20°C）。概率是月平均，绝不写成「12 月全月都暖」。
- 滑雪（T10）：奥克谷 12-11 计划；昆池岩 12 月第二周目标（11-18 晚首次造雪，
早鸟票售至 12-06）；伊利西安江村 12-04 目标；已开业：Mona 龙平 + 凤凰公园 11-22、
High1 11-24（提前）、茂朱德裕山 11-27、阿尔卑西亚 11-28、Wellihilli 12-05。
「목표」与「예정」不是确定日——报内明说去之前查官方通告；开业确认是 TO-FILL #7。
- 文化（T11–T13）：Unfold X 2026，11-26–12-09，14 天，无闭幕日，文化站首尔 284，
主题「리얼리티 체크 (Reality Check)」（不重复 W49 主题错误），免费，无须预约，
11:00–19:00（最晚入场 18:30），8 国 / 28 队 / 29 件作品。电影『청어』12-09 周三上映
（11-30 乐天影院世界塔制作报告会）。12 月其他上映：12-02『내일의 민재』·『러브 와이파이 궁』、
12-03 蜡笔小新剧场版、12-05 Baby Shark 圣诞特别篇。12-16『듄: 파트 3』+『어벤져스: 둠스데이』
在刊期外——仅一行预告。乐天城圣诞市场 11-19–2027-01-03（19 世纪英格兰主题）；
3 轮预约 12-07 周一 14:00（供 12-18–2027-01-03 到访）；免费但须预约。新世界总店
媒体立面 11-06–2027-01-31，每日 17:00–24:00；现代首尔 H 村 11-10–12-31。
圣诞节 12-25 周五为公休日。
- 青年（T14–T15）：SBS 歌谣大战 30 周年，12-24 周四–12-25 周五，高阳 KINTEX，
44 队，首次两日版；观览申请 12-02 周三 23:59 截止；主持 12-24 安宥真·延俊·圣灿，
12-25 智秀·运学·申惟。寒假因校而异（无全国统一日期）：756 校抽样（11-09）——
小学/高中最多自 12-28 当周起，中学最多自 2027-01-04 当周起；大学更早
（成均馆 12-19、高丽 12-21、首尔/延世 12-22）。
- 趋势池 §4 已排除（未用）：一切国际政治；12-03 戒严 2 周年 / 电影『비상계엄 12.3』；
国内政治/司法热点；高考作弊数（108/98，冲突）；任何分数线/状元数；2026 世界杯抽签
「12-05」（实为 2025-12-05，旧闻）；KOSPI/数据中心/Anthropic IPO；BTS ARIRANG 雅加达
12-26–29（刊期外）；太妍 4 辑 11-30（刊期前一天）；沙丘 3 / 复联 12-16 作主打
（仅预告）；寒假「12-07 开始」（无统一日期）；光化门市场 12-04 说法（见上冲突注）。

## W49 承诺兑现（与核心一致）

- 12-11 结果（高考成绩 + 韩史考试结果）：P1 头条 + P6 时间表。日期时间已定；结果本身
尚不存在，是 TO-FILL #6（报内无任何分数线）。
- 首尔冬季庆典开幕：P1 + P3（12-11 开幕，12-12 18:00 统合仪式）。
- 滑雪消息：P2（奥克谷 12-11 计划、昆池岩 12 月第二周目标、伊利西安 12-04 目标——
均标注 목표/예정）。
- 读者来信 / P8 优秀作文：无来信 → P7 再次示例信 + 披露，承诺顺延 VOL.8
（P7 预告现承诺 VOL.8：溜冰场 12-18、两部电影 12-16、SBS 歌谣大战 12-24–25、
圣诞节、来信/优秀作文）。
- K 联赛最终轮结果 12-05–06：P1 日历注 + P4 占位框（TO-FILL #1）；Final B 已由 fix5
填入，Final A 待 12-06 晚；11-28 夺冠（已是事实）作回顾。
- AAA 颁奖 12-05–06：P5 大奖占位框（TO-FILL #3）；人气奖（11-05）作为事实列出。
- EXO-KASE / Mark 专辑：P5 按预定写（TO-FILL #4）。

## 5. 图片（与核心一致，6 张，全部 PD/CC0；见 `assets/CREDITS.md`）

| 版 | 图片 | 许可 / 署名 |
|---|---|---|
| P1 | `assets/study.jpg`——图书馆里学习的学生，2017 年 | CC0，Gary Todd |
| P2 | `assets/kimchi-making.jpg`——做泡菜的手 | CC0，Anattadairy |
| P3 | `assets/christmas.jpg`——汝矣岛纯福音教会圣诞树与灯光，2016 年 12 月 | CC0，Striker9498 |
| P4 | `assets/soccer.jpg`——20 世纪初美国足球队，Bain | Public domain，Bain News Service |
| P7 | `assets/kimchi-making2.jpg`——做泡菜的手（另一帧） | CC0，Anattadairy |
| P8 | `assets/ski.jpg`——龙平度假村滑雪坡，2013 年 3 月 | CC0，Kalatpadai |

- 6 张图 2026-11-30 经 Wikimedia Commons API 复核（与 W49 副本逐字节相同，sha256 已核），
图注如实写照片内容与拍摄时间，资料照片标注「자료 사진」。
- 本版图注为葡萄牙语讲解层所配葡萄牙语图说；图片本身与核心同一文件。
- **未瘦身（实测 2026-12-05）：6 张原图共 12,691,329 B——ski.jpg 4,949,685 B、
christmas.jpg 3,290,046 B、soccer.jpg 2,318,706 B、kimchi-making.jpg 855,244 B、
kimchi-making2.jpg 817,517 B、study.jpg 460,131 B（`stat` 实测）——与 ko-it 瘦身前
12.7MB 同量级。print PDF 因此 67,490,933 B。入仓前须先瘦身（ko-it 先例
12.7MB→245KB，A4×150 PPI q80），瘦身后重渲染、重跑全部机械门禁、再做一轮全量校对。**

## 6. TO-FILL（待补填清单）与填数流程（与核心一致，原样保留）

建版时（2026-11-30）以下结果尚不存在，全部留明确槽位，正文只写赛程/预告 +
诚实占位句，绝不编造赛果。**源码与 SVG 内无字面 `TO-FILL` 字样**
（本版 8 个 SVG 与 `.text.md` `grep -o TO-FILL` 计数均为 0，2026-12-05 实测）——
ko 核心的 9 项为 KIT 级占位（核心 KIT），填数轮统一更新：

**F3（核心校对 round1）**：P3 电影 12-02/03/05、P5 回归 12-01–04、P2 滑雪场 12-04/05
三处现在时/将来时表述，印前按 #4/#7 确认事实后改过去时；未确认的改回 예정/목표写法。
不得现在预写。

1. K 联赛 1 最终轮 12-05–06：比分 + 最终排名 + 亚冠球队 + 降级球队。
（P4 框：「최종전 결과」——比分与排名待印前填。）

2. K 联赛 2 附加赛决赛 12-05：胜者/负者、降级附加赛对手队名。
（P4：对手名待 12-05 决赛后定。）

3. AAA 2026 大奖含各大奖，12-05–06。（P5 框：「본상」——获奖者尚未公布。）
4. EXO-KASE（12-01）· IVE（12-02）· Code Kunst（12-03）· Mark（12-04）发售确认
（是否按预定发售？）。F3：已确认发售 → P5 现在时（「발매돼요」「나와요」）改过去时
（「발매됐어요」「나왔어요」）；未确认 → 改回 예정/목표写法。P3 电影 12-02/03/05
（「개봉해요」「개봉할 예정이에요」）同理，印前确认上映后改「개봉했어요」。
5. 韩史考试异议审议结果 12-07 16:00——有无答案变更？
6. 12-11 当日新闻（高考 + 韩史考试发布日）——只用官方已公布事实；分数线除非官方已公布。
7. 伊利西安江村（12-04 目标）· Wellihilli（12-05）· 奥克谷（12-11 计划）开业确认；
昆池岩开业日通告。（另按官方通告复核光化门市场 12-11 开业日。）
F3：确认后 P2 表述随事实改过去时（「문을 열었어요」等）；未确认 → 改回 예정/목표写法。
8. 12-07–13 实际天气（首尔实际气温 vs 泡菜标准）——12-01 偏暖，预报与实况须分开。
9. 读者来信 / P8 优秀作文——如有则用；如无，保留示例信 + 披露，承诺顺延 VOL.8。

填数流程：填数人在对应 `content*.py` 的槽位填入数字/结果（保留「临时/正式」
标注与来源），重跑 `run.py`＋`render.py`，复跑 §7 全部门禁（freeze、p8 compare、
occlusion 0 标记、print/web 文字一致、P8 字号），确认无残留占位后再交独立校对。

## 7. 构建命令与门禁输出（ko sync-B 渲染 2026-12-05 18:12:28–18:17:35 UTC；门禁 GATES_RC=0）

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-ko-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py # 须取共享渲染锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ Lucerna-VOL7-ko-pt-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python textmd.py. 2026-w50-ko-pt 2026-w50-ko-pt.text.md "# VOL.7 · Korean text · Portuguese explanations"
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-fanout-B2/append_answers_b2.py pt 2026-w50-ko-pt.text.md
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-ko/svg --edition-svg production/2026-w50/2026-w50-ko-pt/svg --json <scratch>/diff-pt.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/2026-w50-ko-pt/svg/p8-siheom.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-ko/svg/p8-siheom.svg --edition-p8 production/2026-w50/2026-w50-ko-pt/svg/p8-siheom.svg --total 150 --json <scratch>/p8-pt.json
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-ko-pt/svg --json <scratch>/occl-pt.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w50/2026-w50-ko-pt/svg --json <scratch>/boxtitle-pt/
tools/venv/bin/python tools/spill_sweep.py production/2026-w50/2026-w50-ko-pt/svg
```

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；按版 P1 10、P2–P6 各 18、
P7 12、P8 38；按级别 A2 51 / B1 72 / B2 27（`run-ko-pt.log`，`scratch-ko-pt-render/`）。
Flow 末端：P1 headline 1706/1828、P1 quiz 2491/2540；P2 ex 2309/2580；
P3 ex 2113/2580；P4 ex 2053/2580；P5 ex 2284/2580；P6 ex 2224/2580；
P7 a2 1181、b1 1187、b2 1214；P8 ex 531/1252、P8 keys 2428/2540。
- `render.py`：print PDF 67,490,933 字节；8 张 cards（1950×2700），18:14–18:15 重生成。
渲染锁：首轮 17:37 被 exec-service 重启杀掉（SIGTERM ~17:54，锁未取到）；重试
18:12:28Z 取锁（token `ko-pt-render-20261205T1740Z`，可用内存 635 MB ≥ 500 MB 门，
等锁 205×5s），18:17:35Z 释放，rc=0。run.py / dump_reg.py / render.py /
webpdf.py / textmd.py / append_answers_b2.py 全部 rc=0。
- `webpdf.py`：web PDF 3,722,236 字节（< 7 MB）。字体按当期用字裁切
（Newsreader、Noto Sans CJK KR、Noto Serif CJK KR、UnifrakturMaguntia；
`webpdf-ko-pt.log`）。
- `freeze.py baseline`：**8/8** SVG 逐字节相同（自源码重建；`gates-ko-pt.json`）。
`freeze.py diff`（sync-B 前 → sync-B 后，`freeze-diff-ko-pt.json`）：改动页仅
[1, 2, 4, 6, 8]（P1 13→12、P2 지남→지난、P4 Final B 填入 + PO 对手 + 12일、
P6 13→12、P8 Q55/Q118/Q64）；P3、P5、P7 零改动。
round1 独立核实：韩语核心与 fix4 后核心逐字一致（freeze diff + 源码 Hangul
多重集核对，见 `proofread-round1.md`）。
- `p8.py extract`：150/150。`p8.py compare`（sync-B 前 → 新）：**CLEAN**
（keydiff=[55]——Q55 键 13→12，按 fix5 预期）；`p8.py compare`（核心 → 本版）：
**CLEAN**（keydiff=[137, 138, 139]——E 翻译题三题的键为葡萄牙语译文，按构造预期，
Q137–139 葡→韩、Q140 韩→葡）；self-compare CLEAN（keydiff=[]）。
- `occlusion_audit.py`：自检 OK；**0 flags**。
- `boxtitle_check.py`：**0 DEFECT、0 OBSERVE**（95 titles、1,108 body lines）。
- `spill_sweep.py`：**0 SPILL**（53 boxes、387 candidates、387 OBSERVE）。
- print/web PDF 文字层：`pdftotext` 三模式逐字节一致（default 52,637 /
-layout 105,620 / -raw 51,621 字节）；PyMuPDF 逐页一致 8/8。
- P8 答案最小字号 **9.975 pt**（PyMuPDF 实测，775 spans；答案区 y≥996.0、
329 spans 最小/中位同为 9.975 pt；≥ SOP §1.1 下限 9.75 pt，与核心同值）。
- `keycheck`（registry vs P8）：150 题号连续；6 处 mismatch，全部为已知折行
artefact（Q81/Q132/Q134/Q135/Q138/Q139，后缀均在续行中找到），真实 mismatch 0。
- `check_core.py`：0 issues。`check_gloss.py`：11 项 miss，逐项核对均为误报
（与 ko-it sync-B 同集：指示行与屈折形，字符串在 SVG 文本中连续存在）。
- `f5_svgcheck`：190/190 选项整行在渲染 SVG 中，split 0。
`f8_check`：51 处源码调用点字符串全部在场，0 缺失；答案键形行泄漏 0。
- 文本导出：`textmd.py`（sync-B 补丁版，md5 `25e9e3b2…`，P8 D 标题在位；
补丁见 SYNC-LOG.md §2）558 项，8 页；`append_answers_b2.py` 附录 Answers
150/150（8 页分组，registry 150 项 fresh）。
- 8 卡目检（渲染 agent，P4 + P8 逐卡读完，见 §8）：P4 Final B 框 + PO 段 +
fixtures + Q64 a 正确，无溢出；P8 Q118 "(A. 9 · B. 12)"、D "문장 만들기"
Q133–136、答案区 "55. 12"、"118. B"、"64. a" 正确，无溢出。
- 泄漏扫描：`TO-FILL` 在 8 个 SVG 与 `.text.md` 中均为 0 处（2026-12-05 实测）。
- 门禁总结果：`run_gates_syncb.py ko-pt`，**ALL GATES PASS，GATES_RC=0**
（`scratch-ko-sync-b/gates-ko-pt.json`、`gates-ko-pt.log`）。

**瘦身重渲染（2026-12-05 20:29:33–20:32:28 UTC，见版内 `SLIM-LOG.md` 与
`scratch-ko-pt-slim/`）：**6 张原图按 print PDF 嵌入 PPI → A4×150 PPI q80 重编码
（study 556×371、kimchi-making 269×202、christmas 269×151、soccer 269×197 L、
kimchi-making2 843×632、ski 447×140；LANCZOS；os.replace 断链，母带未动）。
等锁 404×1s（锁主 ru-de-build → ko-ja-slim），20:29:33 取锁（token
`ko-pt-slim-2026-12-05T20:22:40Z-pid27543`，可用内存 1,111 MB ≥ 500 MB 门）；
run.py / dump_reg.py / render.py / webpdf.py / textmd.py / append 全部 rc=0。
**释放 bug 与手动释放：**外层 `wait-render-release.sh` 的释放检查用外层 pid 的 token，
与内层实际写入 owner.txt 的 token（pid27543）恒不匹配，渲染完报 LOCK CHANGED、退出 6、
锁未释放；已按协调员指令核对 owner.txt 与 `lock-token.txt` 逐字节一致后手动 `rm owner.txt`
释放（锁已空，队列未挡）。`textmd.py` + 重建的 `append_answers_pt.py`（原
`scratch-ko-fanout-B2/append_answers_b2.py` 已被清盘，重建版已验与现版 `.text.md`
逐字节相同）重导出 `.text.md` 逐字节不变。
核验：print/web 文字层 md5 全文 + 逐页 8/8 相同（`826fcf2e…`）；150dpi 渲染差
print p1 0.001506 / p2 0.000667 / p3 0.000415 / p4 0.000573 / p5 0 / p6 0 / p7 0.003216 /
p8 0.000303，web 各页 ≤0.001763——图区外差值全页 0.000000、无图页 p5/p6 精确为 0，
超 0.0005 代理门的部分 100% 在图区内（纯降尺寸柔化，文字/矢量零变化）；8 卡逐张目检
干净；门禁重跑：freeze baseline 8/8、freeze diff 仅 fan-out 讲解层差异（与 ko-it 同型，
CJK +12 / Latin +431）、p8 150/150 compare CLEAN（keydiff=[137,138,139]，与 ko-it 相同）、
occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、P8 最小字号 9.975 pt / 775 spans、
check_core 0 issues、check_gloss 11 miss（与 sync-B 同集误报）；插仓 commit 实测
3,739,804 B ≤ 约 5MB 门。SVG 仅图页（p1–p4、p7、p8）因内嵌 base64 图字节变化，
p5/p6 逐字节相同。

## 8. 自校记录与校对史（构建者自查 + 独立校对，SOP §8）

- 扩散方式：ko-fanout-B2 于 2026-12-02 构建本版源码（`build-all-resume.log`：
pt run.py OK 18:38:22 UTC，dump_reg.py OK registry 150；`cand-pt.json`、
`diff-pt.json`、`run-pt.log` 在 `scratch-ko-fanout-B2/`）。
- 同步史（ko sync-B，2026-12-05，见 `scratch-ko-sync-b/SYNC-LOG.md` §5 ko-pt 节）：
core-ko fix5 14 处改动已同步（`apply_fix5.py`，每处断言一次命中）：M1 PO 次回合
13일→12일（P1 日历第 4 项 += "승강 PO 2차전"、P6 日期框、Q55/Q64/Q118 键与选项
13→12）、M2 Final B 填入（P4 比分行 + 顺位行）、대구 2-0（P4 PO 段整段替换，
대구升 K1、首尔衣恋进降级附加赛）、`(지남)`→`(지난)`。同步后门禁全绿
（`run_gates_syncb.py`，GATES_RC=0）；textmd.py 补丁已装（md5 `25e9e3b2…`，
P8 D 标题在位，其余 11 处节标题一并恢复，diff 仅为 12 处 fix5 替换 + Final B +1 行
+ 11 个节标题 22 行）。
- 校对史：
- round1（2026-12-05，`proofread-round1.md`）：**未定稿，1 处中等事实错误 R1-1**——
K 联赛升降级附加赛 2차전日期写错（纸面 12월 13일周日，官方已定 12월 12일周六
14:00），遍及正文 6 处 + 3 道题的答案键，其中 Q118 的两个选项里根本没有正确答案。
R1-1 不是 ko-pt 一版的笔误，是核心层事实错误（源头在趋势池 T4/T16，引用的韩文
维基百科昇降 일정页 26 天未更新），core-ko 与全部 11 个 ko 讲解版均含此错。
除 R1-1 外，round1 150 题逐题独立重推、全部事实与日期星期外部再核实、8 卡逐版
目检、全部机械门禁独立复跑，未发现其他问题；葡萄牙语讲解层逐项核对无误。
round1 校对的是 sync-B 前产物（print 67,489,737 B，`77941569…`；web 3,718,875 B，
`62586875…`；.text.md 41,868 B / 1,130 行，`0502c227…`——见
`scratch-ko-sync-b/products-pre-ko-pt.sha`）。
- fix5 同步（2026-12-05 18:12–18:17 UTC 重渲染）：R1-1 已修——源码 14 处替换 +
重渲染 + 门禁全过（§7）。`.text.md` 较 round1 版 +24 行净增（11 个恢复的节标题、
fix5 内容行、附录 Q55 13→12），且与 scratch-ko-textmd-check-4 的
`ko-pt-final.text.md` 逐字节相同（`cmp` clean）。
- round2（进行中）：独立校对第 2 轮正在并行跑；本 KIT 写时盘上尚无 round2 报告。
round2 的门禁独立重跑文件已在盘（`scratch-ko-pt-round2/gates-ko-pt.log`，
18:38–18:42，含 freeze/p8/keycheck/occlusion/boxtitle/spill/F5/F8/字号/
print-web 文字一致重跑）。**本版目前不是定稿，不得交付**——定稿须等 round2
一整轮零问题（SOP §8）；且.text.md 与 PDF/SVG 均为新构建，按 SOP §8 须重校。
- 携带项（未定稿原因与待填项）：
- **round2 待出**（进行中）：R1-1 修复核实 + 全量重校。
- **Final A / ACL·강등 / AAA 本상 占位**（12-06 晚填入，填后须 round3 重校）：
Final A（12-06）比分/顺位 + ACL 出线队/降级队（`content34.py:136–137`），
AAA 本상（`content56.py:27`），占位句「인쇄 시점에 채워요」原样在位。
- 其余 TO-FILL（#5 韩史审议 12-07、#6 12-11 新闻、#8 12-07–13 实际天气、#9 读者来信）
仍待定。
- **原图瘦身待做**（见 §1 状态行与 §5）：入仓前须先瘦身，否则包超 ~5MB 门。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json`
未动；核心文件未动；不做 zh-cn×zh-tw 互向版（与本组无关）。

## 9. 最终文件（2026-12-05 瘦身后实测值；旧值留括号内注明已取代；本节原 sync-B 值见各行括号）

- `Lucerna-VOL7-ko-pt.pdf`（print）：8,913,914 字节，SHA-256 1ac5bad97b7b1988e8a6f0945e607fd35843d3f48b3441f5132de7d4330d095c（已取代 sync-B 值：67,490,933 字节，eb0e5ee8b5d7ff400ef009549340e36daed9c8e6ff2e7eeac82292018c3264ee）
- `Lucerna-VOL7-ko-pt-web.pdf`（web）：3,178,589 字节，SHA-256 6f37fc1eeb15266e5a3dcb45198376d87c4280216f8d2f683c9a841bc9475244（已取代 sync-B 值：3,722,236 字节，7e928c31754b0d05edcf8771c87bc255a150c2783cbb3dbb34e80391fcac99cb）
- `2026-w50-ko-pt.text.md`：42,268 字节，1,153 行，SHA-256 e6dc11b1f384910582e1ea544b1c216a1f2a56a980760ed9426ccd42f797d820（瘦身前后逐字节相同；旧值 sync-B 前：41,868 字节，1,130 行，0502c227404fe5c79bacaa2e13d4f3e15bda70010e78c1966b825f5c83486fe0；与 scratch-ko-textmd-check-4 `ko-pt-final.text.md` 逐字节相同）
- `ABSTRACT.txt`：411 字节，单行，葡萄牙语读者版摘要，SHA-256 360aa6756c7fc3cc7ee9bf78e38d2440262eecff8512d6443db9833f98ef472d
- 8 张 `cards/*.png`（1950×2700）：p1-pyoji.png 1,345,857；p2-saenghwal.png 1,134,165；
p3-munhwa.png 1,143,314；p4-seupocheu.png 964,989；p5-cheongnyeon.png 990,390；
p6-gipi.png 933,997；p7-mal.png 1,788,735；p8-siheom.png 1,356,759。
（已取代 sync-B 值：1,406,452 / 1,165,312 / 1,176,087 / 994,110 / 990,390 / 933,997 /
1,955,608 / 1,408,380；p5/p6 逐字节相同）
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码复现；SHA-256，2026-12-05 瘦身后实测）：
- p1-pyoji.svg: 9ac6e739b7ebd41f8db547a463f02a85cafec424c6b25e5a59d091daf10957f5
- p2-saenghwal.svg: 93894c89aa2ac101c2146cde78210361e98e294453c1d990aaf67b1c173057de
- p3-munhwa.svg: 06c4b207368a572c0e2608a08d0bb4fdd0e0653ca1e44009be4842f241669749
- p4-seupocheu.svg: fe1b2041528f9c9f17912efbc86336bb3b38a4c6f42ac891ad340ef5ef262aa0
- p5-cheongnyeon.svg: a43bfce37a866ec953da81bad59c25f109acc4c16b566a6211e754db40908338
- p6-gipi.svg: fc012b584e9fdd0293eac9fef85dfbbd2f69d81230a42db66abcb7dae82bd955
- p7-mal.svg: 184169a053d644e4217c8c1b6b50899ce5e8136c162ec88f36b88367b268c989
- p8-siheom.svg: b4fc13e1fc775f08ae0705dc4eb46e47cd4b613539316e1a59bc7a5cbddd108a
（已取代 sync-B 值：p1 19e79eed…、p2 486f8bab…、p3 2e117cf2…、p4 e7097a90…、p7 cda7b9c5…、
p8 8347090b…；p5/p6 与 sync-B 值相同。SVG 仅图页因内嵌 base64 图字节变化，文字层不变。）
- `registry.json`：150 条（dump_reg.py 导出，与 run.py 注册表一致；`registry.json` 实测计数）。
- 注意：web PDF 的 SHA 不可复现（fontTools 子集化顺序随进程变化，见 SYNC-LOG.md §4）——
print/web 一致性以文字层 + 对象比对为准，永不用 web SHA 比对。
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
`production/2026-w50/2026-w50-ko-pt/`；门禁日志在
`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-sync-b/`
（`SYNC-LOG.md`、`gates-ko-pt.json`、`gates-ko-pt.log`、`run_gates_syncb.py`、
`freeze-diff-ko-pt.json`、`products-after-ko-pt.sha`、`svg-after-ko-pt.sha`、
`render-ko-pt.log`、`print-ko-pt-*.txt`、`web-ko-pt-*.txt`）、
`scratch-ko-pt-render/`（`WORK-LOG.md`、`run-ko-pt.log`、`render-ko-pt.log`、
`webpdf-ko-pt.log`、`textmd-ko-pt.log`、`append-ko-pt.log`、`dumpreg-ko-pt.log`、
`sync-log-ko-pt-section.md`）与 `scratch-ko-pt-round2/`（门禁独立重跑
`gates-ko-pt.log`、`gates-run.log`）、`scratch-ko-pt-slim/`（瘦身日志
`WORK-LOG.md`、瘦身脚本 `slim.py`、渲染 `render-slim.log`、门禁 `gates-slim.json`、
核验 `verify-slim.json`、基线 `before/`）。

## core fix6 + evening-fill 同步 (2026-12-06/07, sync agent; 渲染 2026-12-07 02:47–03:02 UTC, 门禁 03:18:59Z)

- 依据：core-ko print `c8b53628d13cd78e` (68,918,442 B), web `0ef3f23088b6c821`, text `533ab23c354fcdbc`。同步内容与核心逐字一致：fix6 时态修正（E1–E5：발매됐어요/나왔어요/개봉했어요；Q67/Q73/Q81 stems，键不变，Q81 键文本本身改）、P5 标题「인기상과 본상이 정해졌어요」、AAA 본상 box（Day-1 대상 + Day-2 대상：TXT/CORTIS/NMIXX/박지훈/김유정/변우석；fix6b 压缩 + trims：去 Disney+ 句、EXO/HUI 短语）、Final A 填数（대전 3-1 울산，강원 1-1 FC서울，전북 2-1 인천；서울 74，대전 59，울산 57，강원 55 (50 GF)，전북 55 (49 GF)，인천 52）、ACL pending 行（서울·대전 본선 직행 확정；울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요；pass-2 trim 去日期）、강등 pending 行、F1 恢复句「장원영은 여섯 번째로 사회를 봤어요」+ Q71 봤어요、F2「12월 18일까지」（正文/日期 box/Q90 选项 A；Q90 注：até 18 de dezembro）。
- 先前修正存活（渲染后 grep 核实）：fix5 同步（Final B、Q55/Q64/Q118 键与注）全在；textmd.py D-标题修补未动；content12/7/8 未动。
- 产物：印版 `Lucerna-VOL7-ko-pt.pdf` 8913612 字节，SHA-256 `5442b9f11cbe7ec50923038e254cc8db9843ab7fbb2c75c31027196a279373a0`；网版 `Lucerna-VOL7-ko-pt-web.pdf` 3180334 字节（< 7 MB），SHA-256 `19920cc328525258a1a9ac141c4c01b1c488682148ea5a7ace1bc9be1de25e37`；文本导出 `2026-w50-ko-pt.text.md` 42511 字节 / 1158 行 / 560 项 + Answers 附录 150/150，SHA-256 `11c783d9f2d2d6c0db13be1a4a804550d9775374bbffb1ced3b6f0fcf0081051`。文字层 pdftotext 印版==网版三模式逐字节一致（default/-layout/-raw：52857/106842/51856）。
- 门禁（`hidden_files/w50/scratch-ko-sync-dec06/run-gates-sync.sh pt`，gates-pt.log，全绿 RC=0）：freeze diff 仅 P3/P4/P5/P6/P8 变化 {P3(2,6) P4(51,27) P5(45,33) P6(3,5) P8(2,2)}（P1/P2/P7 零）；p8 compare CLEAN，keydiff=[81]（预期 Q81 键改）；keycheck mismatches [81, 132, 134, 135, 138, 139, 150]（均为注截断/换行/开放题等既有 artefact 类，韩文键文本本身一致；Q81 亦仅注截断）；occlusion 0；boxtitle defects 0（102 titles）；spill 0；check_core 0 miss；check_gloss 11 miss（既有假阳性集）；F5 SVG 8/8 OK；F8 缺失 0；P8 min font 9.975pt；sweep 0；leakage 0；P8-D 核查通过。
- 说明：run.py 各版均有 1 条 `FLOW OVERFLOW [P4-feature] y=1181 need 98`（与核心 fill pass-2 相同：末列 gloss box 被 clamp 在 y=1180，end y 恒为 1278；occlusion 0 为准，无重叠、无截断）。印版大小因既有 assets 而异（ko-de/es 全分辨率原图约 67.5 MB；ko-en/fr/it/nl/pt 瘦身后约 8.9 MB；ko-ja 14.4 MB）——渲染忠实嵌入既有 assets，本轮未动 assets。未 commit、未 push、未跑 lint --write；定稿与否由独立重校裁决。

## FIX-B (B1/B2) 同步 (2026-12-06/07, sync-B agent; 渲染 2026-12-07 04:55:22 UTC, 门禁 05:15:09Z)

- 依据：core-ko FIX-B print `de39456d1019b928` (68,918,710 B), web `8b81430867502656`, text `81ffe41d0213b0b2`。同步内容与核心逐字一致（content34.py 仅 3 处）：B1 P4 intro 恢复句「FC서울은 이미 일곱 번째 우승을 확정했어요.」（P7 引文 content7.py:123 的唯一原文来源，本版引文本就存在）；B2a :138 ACL tuple「본선 직행 확정」→「본선 진출권 확정」；B2b :139 강등 tuple（最终 1 行式）「강등 팀 — 승강 플레이오프 뒤에 정해져요」→「광주 잔류 — 승강 플레이오프 뒤에 정해져요」（2 行式未用——fix run 1 已证其 +27px 压坏 ru P4）。其余源码未动。
- 产物：印版 `Lucerna-VOL7-ko-pt.pdf` 8913892 字节，SHA-256 `d5fb9e239a8c53511c8d149b9b7d068244485b6d09ee6a0ee6e2d0883da1a1c3`；网版 `Lucerna-VOL7-ko-pt-web.pdf` 3180604 字节（< 7 MB），SHA-256 `03e41eb635494e1e5f8d3326d040d4865350ffce2bf19d313140a0fa48974499`；文本导出 `2026-w50-ko-pt.text.md` 42577 字节 / 1158 行 / 560 项 + Answers 附录 150/150，SHA-256 `7287a5b5033eefc0601cb27f9ec8d2e26769100e9b70ebdec9f1203fde8b7624`。文字层 pdftotext 印版==网版三模式逐字节一致（default/-layout/-raw：52923/106998/51922）。
- 门禁（`hidden_files/w50/scratch-ko-syncB-dec06/run-gates-syncB.sh pt`，gates-pt.log，全绿 RC=0）：freeze baseline prefix deleted by another agent before gates (see SYNC-LOG) — substitute P4-only SVG text check PASS (9/9): B1/B2a/B2b new strings on P4 only, old strings absent everywhere, P7 quote count 1; prefix p8 compare skipped, self-compare CLEAN keydiff=[]；keycheck mismatches 7 [81, 132, 134, 135, 138, 139, 150]（与 8-sync 集完全一致，均为注截断/换行/开放题等既有 artefact 类，韩文键文本本身一致）；occlusion 0；boxtitle defects 0（102 titles）；spill 0；check_core gloss 0 失败、phrases verbatim True、orphan 0；check_gloss 11 miss（8-sync 既有名义值）；F5 SVG 8/8 OK；F8 缺失 0；P8 min font 9.975pt；sweep 0；leakage 0；P8-D 核查通过。
- 说明：run.py 有 1 条 `FLOW OVERFLOW [P4-feature] y=1181 need 98`（与核心 FIX-B run 2 相同：末列 gloss box 被 clamp 在 y=1180；occlusion 0 为准，无重叠、无截断）。本次重渲染使 8-sync 产物上所授 FINAL（如有）失效，须独立重校。未 commit、未 push、未跑 lint --write；定稿与否由独立重校裁决。
