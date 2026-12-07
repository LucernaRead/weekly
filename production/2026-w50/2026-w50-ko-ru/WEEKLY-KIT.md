# WEEKLY-KIT — Lucerna Корейский еженедельник VOL.7 · 韩语扩散版（W50，读者语：俄语）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：韩语（ko）。读者语：俄语
（Russian）。本版为 ko 核心（`production/2026-w50/core-ko/`，round4 零问题定稿，
填数前）的扩散版：韩语正文一字不动（freeze diff + freeze baseline 见 §7），讲解层
（题目讲解、词汇注释、语法点、范文点评、读者园地说明等一切面向读者的解释文字）
按读者母语俄语原生重写，非机翻、非核心中文讲解层搬运。构建者自查本，不是最终定稿——
最终定稿由独立校对员复核。

**状态（2026-12-05）：fix1 已渲染（见 FIX1-LOG.md），R4 待 core-ko fix6，须 round4
重校后定稿。本 KIT 为新建（ko-ru 从未建 KIT）；产物指纹以 FIX1-LOG.md 为准，
本 KIT §9 数值已在盘上 sha256sum 复核，与 FIX1-LOG.md 逐字节一致。**

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
橄榄 #46581f、Noto Serif CJK KR / Noto Sans CJK KR、俄语讲解层）。刊名 Lucerna
（韩语无冠词，不加冠词，SOP §1）。VOL.7（台账 `production/volumes.json`：
2026-W50=7，协调员分配，本构建未动）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
`content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、`render.py`
复用 ko 核心构建代码（讲解层经 B2 机具替换：`transform_b2.py` 载入映射表 `tables_ru50.py`，该表由 `gen_tables.py` 自手工译文 `ru_values.py` 生成，均在 `hidden_files/w50/scratch-ko-fanout-B2/`；俄语字形。旧句“讲解层经 `scratch-ko-fanout-B2/map_ko.py` 映射表替换”不实——B2 目录内无 `map_ko.py`（全盘核查仅 `scratch-ko-fanout-B/map_ko.py` 与 `scratch-ko-fanout-C/map_ko.py` 存在，且 B 版映射表只含 it/pt/nl 三语、无 ru 键）；ko-pt KIT 员在 B2 未找到该文件属实。2026-12-05 订正。）页脚：`Lucerna　КОРЕЙСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.7　Тексты на корейском
Объяснения на русском`（`bslib4.py:67`）。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 51 / B1 72 / B2 27。
按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。按题型：
вставить 48 / выбор ответа 52 / сопоставление 16 / клоуз-тест 13 /
составление предложений 8 / преобразование 4 / верно / неверно 4 /
перевод 4 / сочинение 1（与核心一致，题型名按读者语本地化）。
范文 156 字（核心实测，扩散未动；round3 独立重数 156 字，去空格计数）。
- P8 答案最小字号：9.975 pt（SOP §1.1 下限 9.75 pt；低于 11.25 pt 目标，按 §1.1
步骤 4 放行并记录；与核心同值 9.975 pt）。
- 输出：print PDF `Lucerna-VOL7-ko-ru.pdf`（CairoSVG 全量渲染，8 页）；
web PDF `Lucerna-VOL7-ko-ru-web.pdf`（`tools/webpdf.py`，文字层与 print PDF
文字层逐字节一致，三模式见 §7）；文本导出 `2026-w50-ko-ru.text.md`（源码导出，
44,621 字节，1,153 行，558 项，含 Answers 附录 150/150）；`ABSTRACT.txt`（俄语
读者版摘要，655 字节，见 §9）。

## 2. 逐版内容（与核心一致；讲解层为俄语）

- P1 头版（A2，10 题）：「12월 11일 금요일, 네 가지 소식이 한 번에」。12-11 四件事：
高考成绩单（T1）+ 韩史考试结果 10:00（T2）+ 首尔冬季庆典开幕（T3）+ 奥克谷计划开业
（T10）。数字框「Пятница в цифрах」（fix1 R3 补全，原「Пятница」）；12-07–12-13
周历 + 来源（KICE · 国史编纂委员会 · 首尔市 · K 联赛）；目录；本周词「성적표」；
图书馆照片 + 「바쁜 금요일」+ 简讯框；快问（7–10）。日历第 4 项含「승강 PO 2차전」
（fix5 同步，12-12），第 5 项「12월 13일(일) — 광주 김장 적기」。
- P2 生活（A2，18 题）：泡菜最佳时机：江陵 12-12 / 光州 12-13（Weatheri 2026 预报，
标注 전망일，非确定日）；推迟原因（厄尔尼诺，12-01 偏暖）；滑雪场开业
（奥克谷 12-11 计划、昆池岩 12 月第二周目标、伊利西安江村 12-04 目标、已开业清单）；
圣诞市场预约（乐天城 3 轮 12-07 14:00；免费但须预约）。滑雪框题「Открытия склонов」、
泡菜框题「Календарь кимчжана」（fix1 R3 补全）；泡菜日历条（江陵 12-12 / 光州 12-13 /
大邱 12-06 / 釜山 2027-01-02）；「알고 있나요」框「서울 김장 적기: 11월 30일 (지난)」
（fix5 同步，`(지남)`→`(지난)`）；邀请框 вы-form（fix1 R1）。
- P3 文化（A2→B1，18 题）：冬季庆典灯光步行路线（光化门 → 清溪川，灯笼节约 1.2 km，
18:00–23:00）+ Unfold X 最后一天 12-09（主题「리얼리티 체크」，14 天，免费）+
电影『청어』12-09 + 12 月上映表 + SeoulCon 12-29 / 敲钟仪式 12-31 / 溜冰场 12-18 +
圣诞市场。框题「Календарь культуры」（fix1 R3 补全）；圣诞照片第 3 栏；邀请框 вы-form
（fix1 R1）。电影段仍为现在时（R4，见 §6/§8）。
- P4 体育（B1，18 题）：K 联赛 1 最终轮 12-05–06（Final B 已填：안양 1-0 광주,
제주 3-0 부천, 김천 4-1 포항；顺位 제주 7위 54점、안양 8위 53점、포항 9위 45점、
김천 10위 44점、부천 11위 33점、광주 12위 29점——fix5 同步；Final A / 亚冠 /
降级留占位框，TO-FILL #1）+ 升降级附加赛（首回合 12-09、次回合 12-12 光州世界杯
体育场；光州 FC 对首尔衣恋（12-05 决赛大邱 2-0 胜首尔衣恋，大邱升 K1）——fix5
同步）+ 夺冠回顾 11-28（FC 首尔 4-1 大田，27,477 观众，孙政范 2 球，时隔 2016 年
10 年首冠，通算第 7 冠，第 33 轮已锁定）。赛程图：4 框（12-05 / 12-06 / 12-09 /
12-12）。足球照片第 3 栏。
- P5 青年（B1，18 题）：AAA 2026 高雄 12-05–06（人气奖 11-05 已定，列出；大奖留占位框，
TO-FILL #3）+ 12 月首周回归（EXO-KASE 12-01、IVE/ONF 12-02、Code Kunst 12-03、
Mark 12-04——均按预定写，TO-FILL #4；时态为现在时，R4）+ NMIXX 日本出道 12-09 +
名古屋 showcase 12-12–13 + SBS 歌谣大战 12-24–25（观览申请截止 12-02）。回归日历 +
寒假框（756 校抽样，因校而异）第 3 栏；邀请框 вы-form（fix1 R1）；无照片。
- P6 深读（B2，18 题）：「포근한 겨울, 왜 갑자기 추워져요?」（超强厄尔尼诺冬季展望：
12 月偏暖 50% / 接近 40% / 偏冷 10%；1 月 40/40/20；概率是月平均，非逐日预报）+
「수능 뒤의 시간표」（12-07 16:00 韩史考试异议审议 → 12-11 结果 → 수시 12-18 前 →
정시 2027-01-04–07）+ 泡菜时机推迟原因（气温标准 vs 偏暖的 12-01）。概率表
（气象厅 11-23 展望，注明来源）；「이번 주의 날짜」框末行「승강 2차전 – 12월 12일」
（fix5 同步）；无图。
- P7 精讲（A2→B2，12 题）：A2「부터/까지」（庆典期间）、B1「예정/결과」区分
（开业、决赛、成绩公布）、B2「목표/예정」区分；易错诊所（「12월 11일」空格；
「개장를」→「개장을」；「겨울는」→「겨울은」；「성적표을」→「성적표를」）；
句型「~할 수 있다」；读者园地编辑部示例信 + 披露（无真实来信，承诺顺延 VOL.8）；
泡菜照片 2；8 条本周金句，全部逐字摘自本期正文（见 §3）；下期预告 VOL.8
（溜冰场 12-18、两部电影 12-16、SBS 歌谣大战 12-24–25、圣诞节、来信/优秀作文）。
- P8 测评＋答案（38 题）：A 年表 8、B 常识 8、C 迷你阅读 4（민준이的一周）、
D 造句 4、E 翻译 4（Q137–139 韩→俄、Q140 俄→韩）、F 配对 4、G 对话填空 5、
H 写作 1「12월 11일 금요일, 나의 하루」+ 范文（156 字，在 150–200 字范围内）。

**讲解层（本版特有）**：全部解释文字用俄语原生重写，包括 P1 桥接 gloss、每版
练习题干与题型名、词汇注释、P6 图表说明、P7 语法讲解与常见错误点评、P8 每题一句
俄语简析与范文点评、读者园地披露。韩语正文、标题、引文、金句一字不动。
俄语讲解层用 вы-form 称呼读者（fix1 R1：三处邀请框「А ты?」→「А вы?」，
`grep "А ты" content*.py` = 0；唯一旧形 `content7.py:119`「Четыре новости пришли
сразу.」为过去时动词，非 ты-form）。

## 3. 本周金句（P7，逐字摘自本期 P1–P6；与核心一致，俄语译文附后）

1. 「네 가지 소식이 한 번에 와요」——Четыре новости пришли сразу。(1면)
2. 「FC서울은 이미 일곱 번째 우승을 확정했어요」——ФК «Сеул» уже обеспечил себе седьмой титул。(4면)
3. 「한능검 결과도 같은 날 나와요」——Результаты HanNeungGeom тоже объявят в тот же день。(1면)
4. 「인기상 수상자는 11월 5일에 정해졌어요」——Лауреаты приза зрительских симпатий определены 5 ноября。(5면)
5. 「전망일은 확정일이 아니에요」——Дата прогноза — не определённая дата。(2면)
6. 「확률은 한 달 평균의 범주예요」——Вероятность — это среднемесячный показатель。(6면)
7. 「서울의 밤에 불빛이 켜져요」——Ночью в Сеуле зажглись огни。(3면)
8. 「예정과 결과를 나눠야 해요」——Нужно различать запланированное и результат。(7면)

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
光州 FC（K 联赛 1 第 12 名）对 K2 附加赛决赛负者（fix5 同步：原 12-13 改为 12-12，
官方 12-04 公布 + 韩媒 12-05 一致报道，round3 已再核）。Final B 比分/顺位已由 fix5 填入
（见 §2 P4）；Final A 比分、最终排名、亚冠球队与降级球队尚无——占位框，TO-FILL #1–2。
11-28 夺冠结果绝不写成最终轮结果。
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
- 本版图注为俄语讲解层所配俄语图说（如 P8「용평리조트의 스키 슬로프. 스키 시즌이
시작됐어요. 2013년 3월에 찍은 사진이에요.」+ 俄语出处行
「사진: Kalatpadai — CC0 (Wikimedia Commons) · 자료 사진」）；图片本身与核心同一文件。

## 6. TO-FILL（待补填清单）与填数流程（与核心一致，原样保留）

建版时（2026-11-30）以下结果尚不存在，全部留明确槽位，正文只写赛程/预告 +
诚实占位句，绝不编造赛果。**源码与 SVG 内无字面 `TO-FILL` 字样**
（本版 8 个 SVG 与 `.text.md` `grep -o TO-FILL` 计数均为 0，round3 已核）——ko 核心的
9 项为 KIT 级占位（核心 KIT），填数轮统一更新：

**F3（核心校对 round1）**：P3 电影 12-02/03/05、P5 回归 12-01–04、P2 滑雪场 12-04/05
三处现在时/将来时表述，印前按 #4/#7 确认事实后改过去时；未确认的改回 예정/목표写法。
不得现在预写。**本版即 R4**：P5 回归段（`content56.py:31` 나와요×3 + 발매돼요×1）
与 P3 电影段（`content34.py:20` 개봉해요×2 + 개봉할 예정이에요×1）仍为现在/将来时，
12-01–05 的专辑/电影均已发行/上映；牵连题目改时态时须同步核对题干与键
（Q67/Q73/Q81 等用 "나와요" 提问专辑发行日；Q81 键为造句题范文句，亦须同步）。
处理：core-ko fix6，12-06 晚与 TO-FILL 填入轮一并处理。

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

## 7. 构建命令与门禁输出（fix1 渲染 2026-12-05 17:57–18:11 UTC；门禁 18:12–18:15 UTC）

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-ko-ru
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py # 须取共享渲染锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ Lucerna-VOL7-ko-ru-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python textmd.py. 2026-w50-ko-ru 2026-w50-ko-ru.text.md "# VOL.7 · Korean text · Russian explanations"
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-fanout-B2/append_answers_b2.py. ru 2026-w50-ko-ru.text.md
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-ko/svg --edition-svg production/2026-w50/2026-w50-ko-ru/svg --json <scratch>/diff-ru.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/2026-w50-ko-ru/svg/p8-siheom.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-ko/svg/p8-siheom.svg --edition-p8 production/2026-w50/2026-w50-ko-ru/svg/p8-siheom.svg --total 150 --json <scratch>/p8-ru.json
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-ko-ru/svg --json <scratch>/occl-ru.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w50/2026-w50-ko-ru/svg --json <scratch>/boxtitle-ru/
tools/venv/bin/python tools/spill_sweep.py production/2026-w50/2026-w50-ko-ru/svg
```

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；按版 P1 10、P2–P6 各 18、
P7 12、P8 38；按级别 A2 51 / B1 72 / B2 27（`run-ru.log`）。
Flow 末端：P1 headline 1703/1828、P1 quiz 2491/2540；P2 ex 2309/2580；
P3 ex 2113/2580；P4 ex 2053/2580；P5 ex 2284/2580；P6 ex 2224/2580；
P7 a2 1181、b1 1187、b2 1214；P8 ex 531/1252、P8 keys 2490/2540。
- `render.py`：print PDF 67,581,452 字节；8 张 cards（1950×2700）。
渲染锁：前任 17:44:41Z 取锁（token `ko-ru-fix1-20261205T173417Z-pid-83966`），
render 进行中被 17:54:29Z 运行时重启杀掉；续作复核 holder 已死、按 stale 锁规则
移除本版旧锁，17:57:28Z 重起，18:06:35Z 取到新锁
（token `ko-ru-fix1-20261205T175728Z-pid-3640`，可用内存 1,505 MB），
18:11:56Z 释放，rc=0。run.py / dump_reg.py / render.py / webpdf.py /
textmd.py / append_answers_b2.py 全部 rc=0。
- `webpdf.py`：web PDF 3,811,095 字节（< 7 MB），文字层与 print 逐字节一致（三模式见下）。
- `freeze.py baseline`：**8/8** SVG 逐字节相同（自源码重建；fix1 门禁与 round3 独立重跑
均 8/8）。
`freeze.py diff`（fix1 前 → fix1 后）：仅 R1/R3 词串增减（P1 «в/цифрах»、
P2 «Календарь/склонов/кимчжана» + вы-form、P3 «Календарь» + вы-form、P5 вы-form）；
CJK 各页总数不变，latin_added 0。
- `p8.py extract`：150/150。`p8.py compare`（fix1 前 vs 后）：**CLEAN**（keydiff=[]）；
self-compare CLEAN（keydiff=[]）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
**0 flags**。
- `boxtitle_check.py`：**0 DEFECT、0 OBSERVE**（91 titles、1,370 body lines）。
- `spill_sweep.py`：**0 SPILL**（53 boxes、442 candidates、442 OBSERVE）。
- print/web PDF 文字层：`pdftotext` 三模式逐字节一致（default 59,415 / 59,415；
-layout 109,557 / 109,557；-raw 58,402 / 58,402）。
- P8 答案最小字号 **9.975 pt**（PyMuPDF 实测，P8 全页最小 span 与答案区最小/中位
同为 9.975 pt；≥ SOP §1.1 下限 9.75 pt，与核心同值）。
- `keycheck`（registry vs P8）：12 处 mismatch，全部为已知解析/折行 artefact
（Q81 答注截断、Q130–132 长俄语答注折行、Q133–136 答注折行、Q137–139 " — "
解析切分、Q150 写作题 "✓" 措辞），与 round1/round2 同集；键全部一致，P8 题号 0 缺失。
- `check_core.py`：gloss fails 0；P7 短语 8/8 原文；orphan 0。
`check_gloss.py`：11 项 miss，逐项核对均为误报（与 round1/round2 同集：
指示行与屈折形，字符串在 SVG 文本中连续存在）。
- `f5_svgcheck`：190/190 选项整行在渲染 SVG 中，split 0。
`f8_check2`：51 处源码调用点字符串全部在场，0 缺失；答案键形行泄漏 0。
`sweep`（overflow）：0 flags。`verify_products`：ALL PRODUCT CHECKS PASS。
`check_p8d`：PASS（P8 "D 문장 만들기" 恰出现一次，C<D<E 顺序）。
- 文本导出：`textmd.py`（sync-C 补丁版，md5 `b6efd893d31469da3fa74a4b869e79fa`，
P8 D 标题在位；补丁见 SYNC-LOG.md §2）558 项，8 页；`append_answers_b2.py`
附录 Answers 150/150（8 页分组，registry 150 项 fresh）。
- `.text.md` diff（pre-fix1 → fix1）：恰好 7 行改动——4 个框标题（R3）+ 3 处 ты→вы
（R1），其余一字未动。
- 8 卡目检：P1–P8 逐卡读完（round3，见 §8），无溢出、重叠、压页脚、断行、豆腐块。
- 泄漏扫描：`TO-FILL` / `TODO` / `FIXME` / `VOL.6` / `2026-w49` / `지남` / `А ты`
在 SVG 文本节点、print/web 文字层、`.text.md` 中均为 0；VOL.7 正常。
SVG 内 "W49" 命中 ×6 全部位于 base64 图片数据内，`<text>` 节点中 0 命中。

## 8. 自校记录与校对史（构建者自查 + 独立校对，SOP §8）

- 同步史（ko-sync-C，2026-12-05 14:18–14:47 UTC，见 SYNC-LOG.md）：core-ko fix5
13 处改动已同步（`apply_fix5_c.py`，13 处 × 3 版 = 39，全部 exact-match 一次命中）：
M1 PO 12日（P1 日历第 4 项 += ", 승강 PO 2차전"、P6 日期框、Q55/Q64/Q118 键与选项
13→12）、M2 Final B（P4 比分行 + 顺位行）、대구 2-0（P4 PO 段整段替换，대구升 K1、
首尔衣恋进降级附加赛）、`(지남)`→`(지난)`。同步后门禁全绿（`run-gates-c.sh`，
ko-ru gates done 14:56:28Z）；textmd.py 补丁已装（md5 `b6efd893…`，P8 D 标题在位，
其余 11 处节标题一并恢复，diff 仅为 12 处 fix5 替换 + Final B +1 行 + 11 个节标题
22 行）。
- 校对史：
- round1（2026-12-05）：未定稿，5 项（F1、F2、R1–R3；R1 ты/вы、R2 ABSTRACT、
R3 框标题——见 FIX1-LOG.md）。
- round2（2026-12-05）：未定稿，R1/R2/R3/R4（R4 为核心层时态，fix1 范围外）。
- fix1（2026-12-05 ~16:20 源码修复 + 17:57–18:11 UTC 重渲染）：只修 R1/R2/R3；
R4 未动，TO-FILL 未动。门禁 27 RC=0 全过（`ALL GATES ko-ru fix1 DONE
2026-12-05T18:15:50Z`，`scratch-ko-ru-fix1/gates-ru.log`）。
- round3（2026-12-05，fix1 渲染后）：**未定稿（NOT FINAL），0 新发现，仅剩 R4**
（中等，round2 遗留）。fix1 裁决：R1/R2/R3 全部核实修好（五层一致）。机械门禁
独立重跑全部通过（`ALL GATES ko-ru round3 DONE 2026-12-05T18:24:29Z`，27 RC=0）。
150 题三方重推（registry ↔ P8 ↔.text.md Answers）150/150 在位；8 卡逐张目检通过。
- 携带项（未定稿原因与待填项）：
- **R4**（中等，核心层时态）：P5 回归段与 P3 电影段 12-01–05 已发行/上映内容仍用
现在/将来时；牵连题 Q67/Q73/Q81 待核。处理：core-ko fix6，12-06 晚与 TO-FILL
填入轮一并处理；改后重渲染、重跑全部机械门禁、再做一轮全量校对（round4）。
- **Final A / ACL·강등 / AAA 本상 占位**（12-06 晚填入，填后须 round4 重校）：
Final A（12-06）比分/顺位 + ACL 出线队/降级队（`content34.py:136–137`），
AAA 本상（`content56.py:27`），占位句「인쇄 시점에 채워요」原样在位。
- 其余 TO-FILL（#5 韩史审议 12-07、#6 12-11 新闻、#8 12-07–13 实际天气、#9 读者来信）
仍待定。
- 非缺陷确认（round3）：F5 冬假句原样在位（core 裁定非缺陷）；Q110 键 A 沿用 core
round5 裁定；Q150 范文 156 字；P4 配图图注诚实。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json`
未动；核心文件未动；不做 zh-cn×zh-tw 互向版（与本组无关）。

## 9. 最终文件（fix1 渲染后，2026-12-05 18:11 UTC 实测值；本 KIT 新建时已在盘上复核）

- `Lucerna-VOL7-ko-ru.pdf`（print）：67,581,452 字节，SHA-256 8027676cce7fc963471c336839a8f8b3b7f924668536a30e57ad41f5ecdaa4de
- `Lucerna-VOL7-ko-ru-web.pdf`（web）：3,811,095 字节，SHA-256 1496b7ca12d72ae24d1bcc32b1d835505e02b155530b2b36cd28e5e8d6182b41
- `2026-w50-ko-ru.text.md`：44,621 字节，1,153 行，SHA-256 7b55bf86763201a922b7617d1bbf97691c1428e84fa27fce68b68eb817dac292
- `ABSTRACT.txt`：655 字节，俄语读者版摘要（fix1 R2 重写后：«длится 52 дня»、
«в Канныне и Кванджу наступает лучшее время для кимчжана»、
«а также итоги AAA; 150 упражнений от A2 до B2»）
- 8 张 `cards/*.png`（1950×2700）：
p1-pyoji.png 1,409,137；p2-saenghwal.png 1,187,058；p3-munhwa.png 1,192,147；
p4-seupocheu.png 1,003,357；p5-cheongnyeon.png 1,019,565；p6-gipi.png 939,827；
p7-mal.png 2,002,545；p8-siheom.png 1,595,221。
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码复现；SHA-256）：
- p1-pyoji.svg: fe64bc34486bb01f7eb580bf4c59b6022d8490db9580214998a45c8edb846d6e
- p2-saenghwal.svg: 807bd2bb01dfc1309bfacdcdb2014538d4ce50de469203a7ebd9242f55314a95
- p3-munhwa.svg: 2abffbb0aa4e354f284dee465d9dcbe7c2be9d7b2746c0cc72dfff1ebaf88d8e
- p4-seupocheu.svg: d2debdbe4983f242478c74db6f45409a746874c3fac6364bf345fa170c201a56
- p5-cheongnyeon.svg: 71845aec0b06f016e444f694b05dba283bce0f1172c99565e386c358b77b47fc
- p6-gipi.svg: 5c9bd9aecf616078b4904e7ebd5258c6e7d6595857340bfb210559531afd88ec
- p7-mal.svg: 6e92ade9bfdbbd4bac73649d18fe1dfeba76c5434f12905036905a092a58cc13
- p8-siheom.svg: dd71fd73a771da14249da9f7f5fa50211a396a31a565f43e2fca369666819c53
- `registry.json`：150 条（dump_reg.py 导出，与 run.py 注册表一致）。
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
`production/2026-w50/2026-w50-ko-ru/`；门禁日志在
`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-ru-fix1/`
（`gates-ru.log`、`run-gates-fix1.sh`、`run-ru.log`、`render-ru.log`、`webpdf-ru.log`、
`textmd-ru.log`、`append-ru.log`、`svg-prefix-fix1/`、`textmd-prefix-fix1.md`、
`textmd-diff-fix1.txt`）、`scratch-ko-ru-round3/`（`gates-ru.log`、
`run-gates-round3.sh`、`reg_vs_textmd.py`）与 `scratch-ko-sync-c/`（`SYNC-LOG.md`、
`apply_fix5_c.py`、`patch_textmd.py`、`gates-ru.log`）。

## 10. FIX-B（2026-12-06/07；日志见 scratch-ko-fixB-dec06/FIXB-LOG.md）

- 修复 evening fill 引入的 core 层回归 2 项（B1/B2；FILL-LOG §7 称 B2 为误报是错的——「진출권과」全版不存在）：B1——P4 导语恢复「FC서울은 이미 일곱 번째 우승을 확정했어요.」（P7 金句的唯一逐字来源，content7.py:123）；B2——ACL 句「本线直行确定」→「本线 진출권 确定」、降级句「강등 팀 — 승강 플레이오프 뒤에 정해져요」→「광주 잔류 — 승강 플레이오프 뒤에 정해져요」（광주 12 名 vs 首尔依恋德升降 PO 12月 9/12 日决定光州能否留在 K1；两句均为 1 行、框 0 增长；第一版 2 行写法曾使本版 P4 重叠 7 处，已废弃）。gloss 行 :141 未动（俄语译注「진출권 = выход в следующий этап · 잔류 = сохранение места · …」原样保留）。
- 印版 PDF 67,581,426 B，sha256 `54263483414d527c3c8019165d5aa9080ae5743e46ee43c4d4911a9850ab884c`；网版 PDF 3,813,281 B，sha256 `b9abb5f142d890d845db9ad9ad0a07f11a70434b536d8e651bc3297a61b7bedd`；.text.md 44,930 B / 1,158 行，sha256 `a5f02ef9f51bfd20e2f2f568d28060f3f5b974f63916d19324b98205b88bdf61`。印版与 core 不同（俄语讲解层，预期；core 印版 68,918,710 B，sha256 `de39456d…`）。
- 渲染：FIX-B run 2（wait-and-render.sh，锁 + 内存 ≥500MB 门）；产品文件 03:39–03:40 UTC，FIXB-LOG §6 确认 03:44:58 UTC。
- 门禁全绿（round6 独立重跑，28 个 RC=0）：freeze 基线 8/8；freeze diff 仅 P4；p8 extract 150/150，compare CLEAN，keydiff=[]；keycheck 11 处 [81, 130–139] 已知 artefact；occlusion 0；boxtitle 0；spill 0；check_core gloss fails 0，phrases all verbatim: True，orphan 0；check_gloss 11 miss（round5 同集误报）；F5 选项 190/190 无折行；F8 0 缺失；P8 最小字号 9.975 pt；印/网文字层三模式逐字节一致（default 59,704 B、-layout 110,426 B、-raw 58,708 B）；卡片 P4 目检通过（run-1 重叠缺陷已消失）。
- 本次重渲使本版 round5 FINAL 失效（授予定稿针对修前产品；新 SHA 见上）。round6 全量重校已定稿（FINAL，零问题）。
- 本节由 batch-10 直发前补记（FIXB-LOG §7 称本版“无 KIT”有误——KIT 自 2026-12-05 即存在，仅缺 FIX-B 记录；本次补记）。未 commit、未 push、未跑 lint --write。
