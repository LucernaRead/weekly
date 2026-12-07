# WEEKLY-KIT — Lucerna 韩语周报 VOL.7 · 韩语扩散版（W50，读者语：简体中文）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：韩语（ko）。读者语：简体中文
（Chinese Simplified）。本版为 ko 核心（`production/2026-w50/core-ko/`，round4 零问题定稿，
填数前）的扩散版：韩语正文一字不动（freeze diff + freeze baseline 见 §7），讲解层
（题目讲解、词汇注释、语法点、范文点评、读者园地说明等一切面向读者的解释文字）
为核心的简体中文讲解层原样保留——本版即核心的读者语版本，非另译。构建者自查本，
不是最终定稿——最终定稿由独立校对员复核（round1 另派）。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Noto Serif CJK KR / Noto Sans CJK KR）。刊名 Lucerna
  （韩语无冠词，不加冠词，SOP §1）。VOL.7（台账 `production/volumes.json`：
  2026-W50=7，协调员分配，本构建未动）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
  `content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、`render.py`
  复用 ko 核心构建代码（讲解层即核心简体中文讲解层，未映射改写；字形 KR）。
  页脚为「Lucerna　韩语周报 VOL.7　LUCERNA KOREAN WEEKLY　正文韩语　讲解简体中文」。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 51 / B1 72 / B2 27。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。按题型：
  完成句子 48 / 单选 52 / 词汇配对 16 / 完形单选 13 / 造句 8 /
  句型转换 4 / 判断 4 / 翻译 4 / 写作 1（与核心一致）。
  范文 156 字（核心实测，扩散未动）。
- P8 答案最小字号：9.975 pt（SOP §1.1 下限 9.75 pt；低于 11.25 pt 目标，按 §1.1
  步骤 4 放行并记录；与核心同值 9.975 pt）。
- 输出：print PDF `Lucerna-VOL7-ko-zh-cn.pdf`（CairoSVG 全量渲染，8 页）；
  web PDF `Lucerna-VOL7-ko-zh-cn-web.pdf`（`tools/webpdf.py`，文字层 50,166 字节，
  与 print PDF 文字层逐字节一致）；文本导出 `2026-w50-ko-zh-cn.text.md`（源码导出，
  41,454 字节，含 Answers 附录 150/150）；`ABSTRACT.txt`（简体中文读者版摘要，见 §9）。

## 2. 逐版内容（与核心一致；讲解层为简体中文）

- P1 头版（A2，10 题）：「12월 11일 금요일, 네 가지 소식이 한 번에」。12-11 四件事：
  高考成绩单（T1）+ 韩史考试结果 10:00（T2）+ 首尔冬季庆典开幕（T3）+ 奥克谷计划开业
  （T10）。数字框（11 / 10 / 52 / 09:00 / 14:00）；12-07–12-13 周历 + 来源
  （KICE · 国史编纂委员会 · 首尔市 · K 联赛）；目录；本周词「성적표」；图书馆照片 +
  「바쁜 금요일」+ 简讯框；快问（7–10）。
- P2 生活（A2，18 题）：泡菜最佳时机：江陵 12-12 / 光州 12-13（Weatheri 2026 预报，
  标注 전망일，非确定日）；推迟原因（厄尔尼诺，12-01 偏暖）；滑雪场开业
  （奥克谷 12-11 计划、昆池岩 12 月第二周目标、伊利西安江村 11-28 / Wellihilli 12-04
  已开业）；
  圣诞市场预约（乐天城 3 轮 12-07 14:00；免费但须预约）。滑雪 + 泡菜日历框；
  泡菜照片第 3 栏；泡菜日历条（江陵 12-12 / 光州 12-13 / 大邱 12-06 / 釜山 2027-01-02）。
- P3 文化（A2→B1，18 题）：冬季庆典灯光步行路线（光化门 → 清溪川，灯笼节约 1.2 km，
  18:00–23:00）+ Unfold X 最后一天 12-09（主题「리얼리티 체크」，14 天，免费）+
  电影『청어』12-09 + 12 月上映表 + SeoulCon 12-29 / 敲钟仪式 12-31 / 溜冰场 12-18 +
  圣诞市场。圣诞照片第 3 栏。
- P4 体育（B1，18 题）：K 联赛 1 最终轮 12-05–06（Final B 比分/排名已填，见 §10；
  Final A 比分/排名、亚冠/降级留占位框，TO-FILL #1 余项）+ 升降级附加赛（首回合
  12-09 首尔衣恋主场、次回合 12-12 周六 14:00 光州世界杯体育场；光州 FC 对首尔衣恋——
  大邱 12-05 决赛 2-0 胜衣恋直接升级）+ 夺冠回顾 11-28
  （FC 首尔 4-1 大田，27,477 观众，孙政范 2 球，时隔 2016 年 10 年首冠，通算第 7 冠，
  第 33 轮已锁定）。赛程图：4 框（12-05 / 12-06 / 12-09 / 12-12）。足球照片第 3 栏。
- P5 青年（B1，18 题）：AAA 2026 高雄 12-05–06（人气奖 11-05 已定，列出；大奖留占位框，
  TO-FILL #3）+ 12 月首周回归（EXO-KASE 12-01、IVE/ONF 12-02、Code Kunst 12-03、
  Mark 12-04——均按预定写，TO-FILL #4）+ NMIXX 日本出道 12-09 + 名古屋 showcase
  12-12–13 + SBS 歌谣大战 12-24–25（观览申请截止 12-02）。回归日历 + 寒假框
  （756 校抽样，因校而异）第 3 栏；无照片。
- P6 深读（B2，18 题）：「포근한 겨울, 왜 갑자기 추워져요?」（超强厄尔尼诺冬季展望：
  12 月偏暖 50% / 接近 40% / 偏冷 10%；1 月 40/40/20；概率是月平均，非逐日预报）+
  「수능 뒤의 시간표」（12-07 16:00 韩史考试异议审议 → 12-11 结果 → 수시 12-18 前 →
  정시 2027-01-04–07）+ 泡菜时机推迟原因（气温标准 vs 偏暖的 12-01）。概率表
  （气象厅 11-23 展望，注明来源）；无图。
- P7 精讲（A2→B2，12 题）：A2「부터/까지」（庆典期间）、B1「예정/결과」区分
  （开业、决赛、成绩公布）、B2「목표/예정」区分；易错诊所（「12월 11일」空格；
  「개장를」→「개장을」；「겨울는」→「겨울은」；「성적표을」→「성적표를」）；
  句型「~할 수 있다」；读者园地编辑部示例信 + 披露（无真实来信，承诺顺延 VOL.8）；
  泡菜照片 2；8 条本周金句，全部逐字摘自本期正文；下期预告 VOL.8
  （溜冰场 12-18、两部电影 12-16、SBS 歌谣大战 12-24–25、圣诞节、来信/优秀作文）。
- P8 测评＋答案（38 题）：A 年表 8、B 常识 8、C 迷你阅读 4（민준이的一周）、
  D 造句 4、E 翻译 4（Q137–139 韩→中、Q140 中→韩）、F 配对 4、G 对话填空 5、
  H 写作 1「12월 11일 금요일, 나의 하루」+ 范文（156 字，在 150–200 字范围内）。

**讲解层（本版特有）**：全部解释文字为核心的简体中文讲解层，包括 P1 桥接 gloss、每版
练习题干与题型名、词汇注释、P6 图表说明、P7 语法讲解与常见错误点评、P8 每题一句
中文简析与范文点评、读者园地披露。韩语正文、标题、引文、金句一字不动。
简体中文讲解层字形为 KR（Noto CJK KR，与核心一致）。

## 3. 本周金句（P7，逐字摘自本期 P1–P6；与核心一致，中文译文附后）

1. 「네 가지 소식이 한 번에 와요」——四条消息一起来了。(1面)
2. 「FC서울은 이미 일곱 번째 우승을 확정했어요」——FC首尔已经确定了第七次夺冠。(4面)
3. 「한능검 결과도 같은 날 나와요」——韩史考试结果也在同一天公布。(1面)
4. 「인기상 수상자는 11월 5일에 정해졌어요」——人气奖获奖者于11月5日确定。(5面)
5. 「전망일은 확정일이 아니에요」——展望日不是确定日。(2面)
6. 「확률은 한 달 평균의 범주예요」——概率是一个月平均的范畴。(6面)
7. 「서울의 밤에 불빛이 켜져요」——首尔的夜晚亮起了灯光。(3面)
8. 「예정과 결과를 나눠야 해요」——要区分预定和结果。(7面)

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
  首回合 12-09 周三 19:00（首尔衣恋主场），次回合 12-12 周六 14:00 光州世界杯体育场——
  光州 FC（K 联赛 1 第 12 名）对首尔衣恋（大邱 12-05 决赛 2-0 胜衣恋直接升级）。
  Final B 比分/排名已填（sync fix5，见 §10）：安养 1-0 光州、济州 3-0 富川、金泉 4-1
  浦项；济州 7位 54分、安养 8位 53、浦项 9位 45、金泉 10位 44、富川 11位 33、光州
  12位 29。Final A 比分/排名、亚冠球队与降级球队尚无——占位框，TO-FILL #1（余项）。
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
  早鸟票售至 12-06）；伊利西安江村 11-28 已开业（原 12-04 目标提前）；已开业：Mona 龙平 + 凤凰公园 11-22、
  High1 11-24（提前）、茂朱德裕山 11-27、阿尔卑西亚 11-28、Wellihilli 12-04 09:00。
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
- 滑雪消息：P2（奥克谷 12-11 计划、昆池岩 12 月第二周目标、伊利西安 11-28 /
  Wellihilli 12-04 已开业——均已按事实写）。
- 读者来信 / P8 优秀作文：无来信 → P7 再次示例信 + 披露，承诺顺延 VOL.8
  （P7 预告现承诺 VOL.8：溜冰场 12-18、两部电影 12-16、SBS 歌谣大战 12-24–25、
  圣诞节、来信/优秀作文）。
- K 联赛最终轮结果 12-05–06：P1 日历注 + P4 框（Final B 已填，sync fix5；Final A
  待 12-06 晚，TO-FILL #1 余项）；11-28 夺冠（已是事实）作回顾。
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
- 本版图注为简体中文讲解层所配中文图说（如 P1「도서관에서 공부하는 학생들。…」+ 中文出处行
  「사진: Gary Todd — CC0 (Wikimedia Commons) · 자료 사진」）；图片本身与核心同一文件。

## 6. TO-FILL（待补填清单）与填数流程（与核心一致，原样保留）

建版时（2026-11-30）以下结果尚不存在，全部留明确槽位，正文只写赛程/预告 +
诚实占位句，绝不编造赛果。**源码与 SVG 内无字面 `TO-FILL` 字样**
（本版 8 个 SVG 与 `.text.md` `grep -o TO-FILL` 计数均为 0）——ko 核心的 9 项为
KIT 级占位（核心 KIT），填数轮统一更新：

**F3（核心校对 round1）**：P3 电影 12-02/03/05、P5 回归 12-01–04、P2 滑雪场 12-04/05
三处现在时/将来时表述，印前按 #4/#7 确认事实后改过去时；未确认的改回 예정/목표写法。
不得现在预写。

1. K 联赛 1 最终轮 12-05–06：比分 + 最终排名 + 亚冠球队 + 降级球队。
   （P4 框：「최종전 결과」——Final B 已填，sync fix5 2026-12-05：安养 1-0 光州、
   济州 3-0 富川、金泉 4-1 浦项；济州 7位 54分、安养 8位 53、浦项 9位 45、金泉 10位 44、
   富川 11位 33、光州 12位 29。Final A + 亚冠/降级待 12-06 晚。）
2. K 联赛 2 附加赛决赛 12-05：胜者/负者、降级附加赛对手队名。
   （已填，sync fix5：大邱 2-0 首尔衣恋，大邱直接升级；降级附加赛对手=首尔衣恋。）
3. AAA 2026 大奖含各大奖，12-05–06。（P5 框：「본상」——获奖者尚未公布。）
4. EXO-KASE（12-01）· IVE（12-02）· Code Kunst（12-03）· Mark（12-04）发售确认
   （是否按预定发售？）。F3：已确认发售 → P5 现在时（「발매돼요」「나와요」）改过去时
   （「발매됐어요」「나왔어요」）；未确认 → 改回 예정/목표写法。P3 电影 12-02/03/05
   （「개봉해요」「개봉할 예정이에요」）同理，印前确认上映后改「개봉했어요」。
5. 韩史考试异议审议结果 12-07 16:00——有无答案变更？
6. 12-11 当日新闻（高考 + 韩史考试发布日）——只用官方已公布事实；分数线除非官方已公布。
7. 伊利西安江村（11-28 已开业）· Wellihilli（12-04 09:00 已开业）· 奥克谷（12-11 计划）开业确认；
   昆池岩开业日通告。（另按官方通告复核光化门市场 12-11 开业日。）
   【已核实，core fix4 2026-12-02：Elysian 11-28、Wellihilli 12-04 均已写入正文；奥克谷/昆池岩仍待通告。】
   F3：确认后 P2 表述随事实改过去时（「문을 열었어요」等）；未确认 → 改回 예정/목표写法。
8. 12-07–13 实际天气（首尔实际气温 vs 泡菜标准）——12-01 偏暖，预报与实况须分开。
9. 读者来信 / P8 优秀作文——如有则用；如无，保留示例信 + 披露，承诺顺延 VOL.8。

填数流程：填数人在对应 `content*.py` 的槽位填入数字/结果（保留「临时/正式」
标注与来源），重跑 `run.py`＋`render.py`，复跑 §7 全部门禁（freeze、p8 compare、
occlusion 0 标记、print/web 文字一致、P8 字号），确认无残留占位后再交独立校对。

## 7. 构建命令与门禁输出（2026-12-01，C 组接续）

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-ko-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py   # 须取共享渲染锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ Lucerna-VOL7-ko-zh-cn-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python textmd.py . 2026-w50-ko-zh-cn 2026-w50-ko-zh-cn.text.md "Lucerna 韩语周报 VOL.7 — 12월 11일 금요일과 겨울 축제"
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w50/core-ko --core-svg production/2026-w50/core-ko/svg --out <scratch>/freeze-zh-cn2
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-ko/svg --edition-svg production/2026-w50/2026-w50-ko-zh-cn/svg --json <scratch>/diff-zh-cn2.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/2026-w50-ko-zh-cn/svg/p8-siheom.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-ko/svg/p8-siheom.svg --edition-p8 production/2026-w50/2026-w50-ko-zh-cn/svg/p8-siheom.svg --total 150 --json <scratch>/p8-zh-cn2.json
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-ko-zh-cn/svg --json <scratch>/occl-zh-cn2.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w50/2026-w50-ko-zh-cn --json-dir <scratch>/boxtitle-zh-cn2/
tools/venv/bin/python tools/spill_sweep.py production/2026-w50/2026-w50-ko-zh-cn --json-dir <scratch>/spill-zh-cn2/
```

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；按版 P1 10、P2–P6 各 18、
  P7 12、P8 38；按级别 A2 51 / B1 72 / B2 27（`run-zh-cn2.log`）。
  Flow 末端：P1 headline 1706/1828、P1 quiz 2491/2540；P2 ex 2309/2580；
  P3 ex 2113/2580；P4 ex 2053/2580；P5 ex 2284/2580；P6 ex 2224/2580；
  P7 col3 1715.7；P8 ex 531/1252、P8 keys 2366/2540。
- `render.py`：print PDF 68,917,679 字节，SHA-256 与核心 round4 print 版逐字节一致
  （`fe3024fb…`，见 §9）——本版讲解层即核心简体中文讲解层，print 与核心同值是预期内
  的一致性核验。8 张 cards（1950×2700）。
  渲染锁 `render_zh-cn.sh`（noclobber 原子取锁、读回验 token、释放前验 token）：
  20:00:55Z 启动，20:09:47Z 取锁（可用内存 878 MB ≥ 500 MB 门），20:11:33Z 释放，rc=0。
  取锁前等了 fr-es-sync 一轮（约 9 分钟）。ED_DIR 逐行核验确指 `2026-w50-ko-zh-cn`。
- `webpdf.py`：web PDF 3,989,710 字节，文字层 49,996 字节；字体按当期用字裁切
  （Newsreader、Noto Sans CJK KR、Noto Serif CJK KR、UnifrakturMaguntia；981 去重字符）。
- `freeze.py baseline`：**8/8** SVG 逐字节相同（重跑构建复现；`freeze-zh-cn2.log`）。
  `freeze.py diff`（核心 SVG vs 本版 SVG，`diff-zh-cn2.json`）：新增 CJK 字符 0 个，
  新增拉丁串 0 条——与核心逐字一致（本版讲解层即核心讲解层），按构造预期。
  韩语正文冻结（freeze baseline 8/8 为更强核查）。
- `p8.py extract`：150/150。`p8.py compare`：**CLEAN**（missing=[]、extra_count=0、
  keydiff=[]——与核心逐题一致）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
  **0 flags**（`occl-zh-cn2.json`）。
- `boxtitle_check.py`：**0 DEFECT、0 OBSERVE**（88 titles、1,076 body lines，
  `boxtitle-zh-cn2.log`）。
- `spill_sweep.py`：**0 SPILL**（53 boxes、402 candidates、402 OBSERVE，
  `spill-zh-cn2.log`）。
- print/web PDF 文字层：`pdftotext` 各 49,996 字节，`cmp` 逐字节一致
  （`print-zh-cn.txt` / `web-zh-cn.txt`）。
- P8 答案最小字号 **9.975 pt**（PyMuPDF 实测，P8 全页最小 span 与答案区 y>900 最小
  span 同为 9.975 pt；≥ SOP §1.1 下限 9.75 pt，与核心同值）。
- 文本导出：`textmd.py`（核心修后版，md5 `47888bfc…`，fix2/3/4 在位）546 项，
  8 页；`append_answers.py` 附录 Answers 150/150（8 页分组，`第N面` 标签）。
- 8 卡目检：P1–P8 逐卡读完（见 §8），无溢出、重叠、压页脚、断行、豆腐块。
- 泄漏扫描：`TO-FILL` 在 8 个 SVG 与 `.text.md` 中均为 0 处。

## 8. 自校记录（构建者自查，SOP §8）

- 扩散方式：上一任 ko-fanout-C 已建好三版源码（`apply_fanout.py` + `map_ko.py`
  映射表；家具/字形取 W49 先例；zh-cn = core + OUT，即核心简体中文讲解层原样），
  本轮接续员未重做已核实工作：run.py 全量重跑（TOTAL 150，0 溢出）→ 渲染 →
  webpdf → registry 导出、文本导出、全部门禁、字号实测、卡片目检、KIT。
- 渲染事故与重跑（2026-12-01 17:14–17:17，上一任）：`render_zh-cn.sh` 由
  `render_ja.sh` 经 sed 生成，ED_DIR 仍硬编码 ko-ja，驱动误渲染了 ja 版，并在 ja 目录
  写出一个错名的 `Lucerna-VOL7-ko-zh-cn-web.pdf`（实为 ja 内容）。已核实 ja 成品逐字节
  未变（print `f10cd9d8…`、web `76a5a25e…`、cards p1 `75cf844c…` 与 KIT 一致，确定性
  重渲染）；错名文件已删；本轮接续前逐行核验驱动 ED_DIR 确指 ko-zh-cn 后才重跑
  （另修正 token 字符串中残留的 `-ja-`）。driver3（17:27）被服务重启杀死时
  render.py 刚起步（cards 只出到 p4），其孤儿锁已自清；本轮重跑为全量 run + render +
  webpdf，未复用中断轮的半成品。
- 8 卡目检（2026-12-01 20:12–20:15 逐卡读完）：P1 头版栏位、数字框、快问、图书馆照片与图注
  均完整；P2 泡菜日历框、日历条、泡菜照片完整；P3 灯光路线、电影表、圣诞照片完整；
  P4 赛程四框、足球照片完整；P5 回归日历、寒假框完整；P6 概率表 50/40/10 与 40/40/20
  完整，日期框完整，首栏断句「대설 안전안내문자는 11월 23일부터」跨栏续接，与核心一致；
  P7 三栏语法 + 易错诊所 + 金句 8 条 + 下期预告完整；P8 测评 A–H 与答案区
  150 条完整，范文 156 字在位。无溢出、重叠、压页脚、断行、豆腐块。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json`
  未动；核心文件未动；不做 zh-cn×zh-tw 互向版（与本组无关）。
- 本版 round1 独立校对另派（按任务）。

## 9. 最终文件（2026-12-06 14:53 实测值，sync fix6 后）

- `Lucerna-VOL7-ko-zh-cn.pdf`（print）：68,919,184 字节，SHA-256 4c7e9182245572725cf22625b4564a40c0124d615e9718a8fc8da2977b1fb4fd（与 core-ko fix6 print 版逐字节一致，见 §11）
- `Lucerna-VOL7-ko-zh-cn-web.pdf`（web）：3,993,593 字节，SHA-256 8e523ccb78daffd8e61cac4452b7ac93a3adf52b42739cc7a6b4cfdc62c89b7b
- `2026-w50-ko-zh-cn.text.md`：41,402 字节，1,154 行，SHA-256 7f53940a3a401b442f2520613af2ee5de877c3b25f3867e68ba439dbede3d853
- `ABSTRACT.txt`：302 字节，单行，简体中文读者版摘要，无 ASCII 双引号，SHA-256 cc7f8669c78c1d5a8652087a0a85bf68399ebebe510f712896a9ed850e15aa1f
- 8 张 `cards/*.png`（1950×2700）：p1-pyoji.png 1,408,449；p2-saenghwal.png 1,164,941；
  p3-munhwa.png 1,164,863；p4-seupocheu.png 980,721；p5-cheongnyeon.png 953,014；
  p6-gipi.png 925,943；p7-mal.png 1,963,610；p8-siheom.png 1,481,652。
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码复现；SHA-256）：
  - p1-pyoji.svg: ad96bfa308eae1a7f12b58a7b0b01ef6e6ba0495006c34119dbcbadaf292b37a
  - p2-saenghwal.svg: c1546b1a8430e3a0f73a82f7733346c54be1455aa8d238f50bc61c643d92a884
  - p3-munhwa.svg: 0bee810acb9bedf2efe57005555cb6d0167b0ab4034c393395cf76e31d3dc028
  - p4-seupocheu.svg: 3d6b7cc21a486cd6d8089330469fb00e19271d8b5c4a020977fc8877ac51e05f
  - p5-cheongnyeon.svg: ef9df802ad5beacff1d210f73908f69ce8e2fbfeb5f96a53d56f8fb9291119be
  - p6-gipi.svg: fcb779e4fe31523d736f8d82be73a1bcd27027f315b3e476d10bdf699c2efecc
  - p7-mal.svg: 99fa7dfb81ec592332b366c45be4819d70641ef93a0215e2723dd79498d44ea8
  - p8-siheom.svg: dac74d7561aea2729ce53f4d11c88df5e66cb377bfc605736d6b64e23d288946
- `registry.json`：150 条（dump_reg.py 导出，与 run.py 注册表一致）。
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w50/2026-w50-ko-zh-cn/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-fanout-C/`
  （`run-zh-cn2.log`、`render-zh-cn.log`、`webpdf-zh-cn.log`、`lock-wait-zh-cn.log`、`freeze-zh-cn2.log`、
  `diff-zh-cn2.json`、`p8-extract-zh-cn2.log`、`p8-zh-cn2.json`、`occl-zh-cn2.json`、`boxtitle-zh-cn2.log`、`spill-zh-cn2.log`、
  `print-zh-cn.txt`、`web-zh-cn.txt`、`dump-reg-zh-cn2.log`、`textmd-zh-cn.log`）。

## 10. core fix5 同步（2026-12-05，sync-C；日志见 scratch-ko-sync-c/SYNC-LOG.md）

- 同步内容（只同步核心 fix5，不校对）：M1 升降级附加赛次回合 12월 13일→12월 12일
  （周六）14:00 光州世界杯体育场（P1 日历/简讯、P4 正文/赛程图/달력框、P6 日期框、
  Q55 键 13→12、Q64 选项 a、Q118 选项 B.13→B.12）；Final B 填数（安养 1-0 光州、
  济州 3-0 富川、金泉 4-1 浦项；济州 7位 54分、安养 8位 53、浦项 9位 45、金泉 10位 44、
  富川 11位 33、光州 12位 29）+ 对手首尔衣恋（大邱 12-05 决赛 2-0 胜衣恋直接升级）；
  错字 `(지남)`→`(지난)`。冬假句未动（F5 裁定：ko-zh-tw 正确，ko-zh-cn F5 为范畴错误）；
  滑雪日期未动（fix4 已修：Elysian 11-28、Wellihilli 12-04 09:00）；Final A /
  ACL / AAA 大奖占位未动，待 12-06 晚。
- textmd.py 导出修补（与 ko-ru / ko-zh-tw 三版同一补丁，md5 `47888bfc…` →
  `b6efd893…`）：全局去重吞掉了跨页重复的小节标题，P8 "D 문장 만들기"（Q133–136）
  及 P3/P4/P5 的 A/B/C/D 标题在 `.text.md` 中缺失；改为按（页，标题）去重。
  重导出后 `.text.md` 1,129→1,153 行，新增的 24 行全部是恢复的标题（11 个）+
  Final B 第二行；其余内容与 fix5 改动逐行对应。ko-de 的旧 `.text.md` 仍缺 P8 D
  标题，待其 owner 重导出；core-ko 的 textmd.py 副本未动。
- 渲染：锁 `ko-sync-C-fix5-zh-cn-20261205T1433Z-pid-23251`，14:33:15Z 立即取锁
  （内存 1,605 MB），run/dump_reg/render/webpdf/textmd/append_answers 全 rc=0，
  14:40:29Z 释放。print PDF 与 core-ko fix5 版逐字节一致（SHA `de73bbd2…`，
  68,918,938 B），web PDF 3,993,117 B（< 7 MB）。
- 门禁全绿（`run-gates-c.sh`，2026-12-05 15:00 UTC）：freeze baseline 8/8；
  freeze diff 仅 fix5 改动（P1 13→12、P2 지남→지난、P3 0、P4 Final B + PO 日期 +
  对手、P5 0、P6 13→12、P7 0、P8 Q55 键 + Q118 选项）；p8 extract 150/150，
  compare CLEAN，keydiff=[55]（即 Q55 键改动）；keycheck 1 mismatch = Q134
  nominal（已知，fix2 起）；occlusion 0 flags；boxtitle 88 标题 0 DEFECT；
  spill 53 框 0 SPILL；check_core gloss fails 0 / orphan 0；check_gloss 15 miss
  全部误报（与 round1 同数）；F5 选项 190/190 无折行；F8 51 处调用点 0 缺失；
  P8 最小字号 9.975 pt；sweep 0 flags；print/web 文字层三模式逐字节一致
  （default 50,166 B、-layout 92,250 B、-raw 49,030 B）；P8 D 节标题核查通过；
  卡片目检 P1/P2/P4/P6/P8：Final B 框、PO 段落、日历、Q64/Q118/Q55 键均正确，
  无溢出/重叠/页脚侵入。
- round1 未动项（见 SYNC-LOG §5）：F3 余项（Final A + AAA 大奖，待 12-06 晚）、
  F4 时态更新、F5（非缺陷，不动）。

## 11. core fix6 同步（2026-12-06，fix6 + fix6b；日志见 scratch-ko-fix6-dec06/FIX6-LOG.md）

- 同步内容（只同步核心 fix6，不校对）：R4 时态修正（P5 回归段 발매돼요/나와요→발매됐어요/나왔어요；P3 电影段 개봉해요/개봉할 예정이에요→개봉했어요；Q67/Q73 题干 나와요→나왔어요，键 A / "3" 不变；Q81 键 + 拆分提示 나와요→나왔어요）；AAA Day-1 填数（대상：专辑 ATEEZ、舞台 RIIZE、音乐偶像 ITZY、男演员金宣虎、女演员高允贞；Day-2 待晚间填）；P5 标题改为「AAA 2026 — 인기상과 1일 차 본상이 정해졌어요」。
- fix6b 溢出修复（门禁查出，见下）：8 行 AAA 框使 P5 feature 溢出 350px（16 TEXTX 旗标压在数字框上）；框改为 1 行流动句（대상 5 项 + 待填行，3 个视觉行），导语删 Disney+ 独播句与「第六次主持」句，回归段删「카이와 세훈이 만든」「크리스마스 프로젝트」。Best Artist（歌手/演员）+ 新人奖（LNGSHOT、OURBIRTHDAY）已核实但因版面从框中删去（无题考查），已报协调员；晚间 Day-2 填数须保持同样紧凑（框约 3 行），不得恢复 8 行列表。
- 渲染：fix6b 重渲 2026-12-06 14:53 UTC 完成（wait-and-render.sh v2，锁 + 内存 ≥500MB 门）；run/render/webpdf/dump_reg/textmd/append_answers 全 rc=0。print PDF 与 core-ko fix6 版逐字节一致（SHA `4c7e9182…`，68,919,184 B），web PDF 3,993,593 B（< 7 MB）。
- 门禁全绿（`run-gates-fix6.sh zh-cn`，2026-12-06 16:45 UTC）：freeze baseline 8/8；freeze diff 仅 fix6 改动（P1/P2/P4/P6/P7 为 0，P3 +2/−6，P5 +32/−35，P8 +1/−1）；p8 extract 150/150，compare CLEAN，keydiff=[81]（即 Q81 键改动）；keycheck 1 mismatch = Q134 nominal（已知）；occlusion 0 flags；boxtitle 88 标题 0 DEFECT；spill 53 框 0 SPILL；check_core gloss fails 0 / orphan 0；check_gloss 15 miss 全部误报（与 fix5 同数）；F5 选项 190/190 无折行；F8 51 处调用点 0 缺失；P8 最小字号 9.975 pt；sweep 0 flags；print/web 文字层三模式逐字节一致（default 50,124 B、-layout 91,885 B、-raw 48,976 B）；P8 D 节标题核查通过；卡片目检 P5：AAA 框紧凑、数字框干净、无重叠（core-ko 卡片同版式；本版 P5 卡片亦目检通过）。
- 未动项：A6 §4.7（争议措辞，未动，见 FIX6-LOG）；Final A + AAA Day-2 待晚间填（FIX6-LOG §6，Final A 已预先核实比分/排名/ACL）。

## 12. Evening fill（2026-12-06/07；日志见 scratch-ko-fill-dec06/FILL-LOG.md）

- 同步内容（只同步核心 evening fill，不校对）：K League Final A 填数（대전 3-1 울산、강원 1-1 FC서울、전북 2-1 인천；FC서울 74、대전 59、울산 57、강원 55（50 득점）、전북 55（49 득점）、인천 52；ACL 仅 서울·대전 本线直通已定，울산·강원 待 코리아컵 决赛后定——brief 的「울산 PO + 강원 ACL2」已证伪，未印；강등 待 승강 PO 后定）+ AAA Day-2 填数（대상：歌手 TXT、歌曲·音乐先锋 CORTIS、表演 NMIXX、男演员 朴志训、女演员 金裕贞、男演员 边佑锡；P5 标题改为「AAA 2026 — 인기상과 본상이 정해졌어요」）+ F1（P5 导语恢复「장원영은 여섯 번째로 사회를 봤어요.」，Q71 题干 봐요→봤어요）+ F2（「12월 18일 이전에」→「12월 18일까지」五处：正文、P6 日期框、Q90 选项 A、registry note、Answers note；键 A 不变）。P4 填后溢出，4 处 trim（ACL 日期、강등队名+日期、导语 FC서울 句、왜 段尾句；GF 平分保留）；pass 2 的 FLOW OVERFLOW 警告按构造仍在（왜 gloss 框钳在 1180–1266，练习卡从 1268 起，1.8px 间隙，occlusion 0，见 FILL-LOG §5）。
- **本版「渲染缺陷」诊断：误报，非缺陷。** 本版内容文件与 core-ko 逐字节相同（仅 OUT 路径行）；core 的 SVG 本已带简体译注（p7-mal.svg 231 汉字）。Pass 2 核实：8 页 SVG 与 core 全部逐字节相同；p7 231 汉字含「语言」；印版 PDF 与 core 逐字节相同（SHA `c8b53628…`，68,918,442 B）——这是相同输入的正确确定性结果，不是渲染失败。网版 PDF 差 5 B（压缩流元数据）；.text.md 不同（Answers 附录 + 中文 registry notes）。
- 渲染：pass 2 02:24–02:26 UTC（wait-and-render.sh，锁 + 内存 ≥500MB 门）；run/dump_reg/render/webpdf/textmd/append_answers 全 rc=0。印版 PDF 68,918,442 B，sha256 `c8b53628d13cd78e2180831d7ba261cf1865fa1ba421958df09214a93a2368ab`（与 core 相同，见上）；网版 PDF 3,994,518 B，sha256 `fe47989f7e548a6a7462469427f29644f790e6468975888a5f0011ec7f30ad16`；.text.md 41,697 B / 1,158 行，sha256 `91218c2d4e24a48ac359c351b832404b6d49a51e1eefbd3d4720a640f8b9b3bf`。
- 门禁全绿（`run-gates-fill.sh zh-cn`，2026-12-06 02:34 UTC）：freeze baseline 8/8；freeze diff 仅 fill 改动（P1/P2/P3/P7 为 0，P4/P5/P6/P8 变）；p8 extract 150/150，compare CLEAN，keydiff=[]；keycheck 1 mismatch = Q134 nominal（已知）；occlusion 0 flags；boxtitle 95 标题 0 flags；spill 53 框 0；check_core 1 miss（'진출권'，误报）；check_gloss 16 miss 全部误报（15 已知 + 新词 '진출권'）；F5 选项 190/190 无折行；F8 0 缺失；P8 最小字号 9.975 pt；sweep 0 flags；印/网文字层三模式逐字节一致（default 50,377 B、-layout 93,827 B、-raw 49,266 B）；P8 D 节标题核查通过；卡片目检 P4/P5（core-ko 同版式已目检通过；本版 SVG 与 core 逐字节相同）。
- 未动项：无。未 commit、未 push、未跑 lint --write。

## 13. FIX-B（2026-12-06/07；日志见 scratch-ko-fixB-dec06/FIXB-LOG.md）

- 修复 round4 的 2 项阻塞问题（均为 evening fill 引入的 core 层回归；FILL-LOG §7 称 B2 为误报是错的——「진출권과」全版不存在）：B1——P4 导语恢复「FC서울은 이미 일곱 번째 우승을 확정했어요.」（P7 金句的唯一逐字来源，content7.py:123）；B2——ACL 句「本线直行确定」→「本线 진출권 确定」、강등句「강등 팀 — 승강 플레이오프 뒤에 정해져요」→「광주 잔류 — 승강 플레이오프 뒤에 정해져요」（광주 12 名 vs 首尔依恋德升降 PO 12月 9/12 日决定光州能否留在 K1；两句均为 1 行、框 0 增长；第一版 2 行写法曾使 ru 版 P4 重叠 7 处，已废弃）。gloss 行 :141 未动。
- 本版内容文件与 core-ko 逐字节相同（仅 OUT 路径行）；8 页 SVG 与 core 全部逐字节相同（已验）；p7 231 汉字。印版 PDF 与 core 逐字节相同（SHA `de39456d…`，68,918,710 B）——这是相同输入的正确确定性结果。网版 PDF 3,994,789 B，sha256 `a1b91cd933c2b8fa95cfc125160fe3e00d250b608f17cc6dd7aaccaa87b160c8`；.text.md 41,763 B / 1,158 行，sha256 `1f898e595ad464d5f8d5d6070e944a06122abd5384ac5d61f969da67ef46c5c6`。
- 渲染：03:40–03:42 UTC（wait-and-render.sh，锁 + 内存 ≥500MB 门）；run/dump_reg/render/webpdf/textmd/append_answers 全 rc=0。
- 门禁全绿（`run-gates-fixB.sh zh-cn`）：freeze 基线 8/8；freeze diff 仅 P4（余页为 0）；p8 extract 150/150，compare CLEAN，keydiff=[]；keycheck 1 mismatch = Q134 nominal（已知）；occlusion 0 flags；boxtitle 0 flags；spill 0；**check_core gloss fails 0（原 1），phrases all verbatim: True（原 False），orphan 0；check_gloss 15 miss（原 16，回归 round3 标称值）**；F5 选项 190/190 无折行；F8 0 缺失；P8 最小字号 9.975 pt；sweep 0 flags；印/网文字层三模式逐字节一致（default 50,443 B、-layout 93,971 B、-raw 49,332 B）；P8 D 节标题核查通过；卡片 P4（core-ko 同版式已目检通过；本版 SVG 与 core 逐字节相同）。
- 未动项：无。未 commit、未 push、未跑 lint --write。**本次重渲使本版 round3 FINAL 失效**（授予定稿针对修前产品；新 SHA 见上）。修完 ≠ 定稿，须全新一轮全量校对（zh-cn round4，另派）。
