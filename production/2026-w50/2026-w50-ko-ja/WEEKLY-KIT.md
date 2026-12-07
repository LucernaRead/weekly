# WEEKLY-KIT — Lucerna 韓国語週刊 VOL.7 · 韩语扩散版（W50，读者语：日语）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：韩语（ko）。读者语：日语
（Japanese）。本版为 ko 核心（`production/2026-w50/core-ko/`，round4 零问题定稿，
填数前）的扩散版：韩语正文一字不动（freeze diff + freeze baseline 见 §7），讲解层
（题目讲解、词汇注释、语法点、范文点评、读者园地说明等一切面向读者的解释文字）
按读者母语日语原生重写，非机翻、非核心中文讲解层搬运。**已定稿（proofread-round2.md，2026-12-05，结论：定稿（pre-fill）——fix5 后复核，零问题；TO-FILL 待 12 月 6 日填数，填数后另走一轮确认）。**（原句：构建者自查本，不是最终定稿——最终定稿由独立校对员复核（round1 另派）。）**瘦身重渲染进行中，重渲染后须重校。**

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Noto Serif CJK JP / Noto Sans CJK JP、日语讲解层）。刊名 Lucerna
  （韩语无冠词，不加冠词，SOP §1）。VOL.7（台账 `production/volumes.json`：
  2026-W50=7，协调员分配，本构建未动）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
  `content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、`render.py`
  复用 ko 核心构建代码（讲解层经 `scratch-ko-fanout-C/map_ko.py` 映射表替换，
  日语字形 JP）。刊头副标为「本文は韓国語　解説は日本語」。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 51 / B1 72 / B2 27。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。按题型：
  穴埋め 48 / 選択問題 52 / 組み合わせ 16 / 空所補充 13 / 文を作る 8 /
  文型変換 4 / 正誤 4 / 翻訳 4 / 作文 1（与核心一致，题型名按读者语本地化）。
  范文 156 字（核心实测，扩散未动）。
- P8 答案最小字号：9.975 pt（SOP §1.1 下限 9.75 pt；低于 11.25 pt 目标，按 §1.1
  步骤 4 放行并记录；与核心同值 9.975 pt）。
- 输出：print PDF `Lucerna-VOL7-ko-ja.pdf`（CairoSVG 全量渲染，8 页）；
  web PDF `Lucerna-VOL7-ko-ja-web.pdf`（`tools/webpdf.py`，文字层 53,469 字节，
  与 print PDF 文字层逐字节一致）；文本导出 `2026-w50-ko-ja.text.md`（源码导出，
  42,178 字节，含 Answers 附录 150/150）；`ABSTRACT.txt`（日语读者版摘要，见 §9）。

## 2. 逐版内容（与核心一致；讲解层为日语）

- P1 头版（A2，10 题）：「12월 11일 금요일, 네 가지 소식이 한 번에」。12-11 四件事：
  高考成绩单（T1）+ 韩史考试结果 10:00（T2）+ 首尔冬季庆典开幕（T3）+ 奥克谷计划开业
  （T10）。数字框（11 / 10 / 52 / 09:00 / 14:00）；12-07–12-13 周历 + 来源
  （KICE · 国史编纂委员会 · 首尔市 · K 联赛）；目录；本周词「성적표」；图书馆照片 +
  「바쁜 금요일」+ 简讯框；快问（7–10）。
- P2 生活（A2，18 题）：泡菜最佳时机：江陵 12-12 / 光州 12-13（Weatheri 2026 预报，
  标注 전망일，非确定日）；推迟原因（厄尔尼诺，12-01 偏暖）；滑雪场开业
  （奥克谷 12-11 计划、昆池岩 12 月第二周目标、伊利西安江村 12-04 目标、已开业清单）；
  圣诞市场预约（乐天城 3 轮 12-07 14:00；免费但须预约）。滑雪 + 泡菜日历框；
  泡菜照片第 3 栏；泡菜日历条（江陵 12-12 / 光州 12-13 / 大邱 12-06 / 釜山 2027-01-02）。
- P3 文化（A2→B1，18 题）：冬季庆典灯光步行路线（光化门 → 清溪川，灯笼节约 1.2 km，
  18:00–23:00）+ Unfold X 最后一天 12-09（主题「리얼리티 체크」，14 天，免费）+
  电影『청어』12-09 + 12 月上映表 + SeoulCon 12-29 / 敲钟仪式 12-31 / 溜冰场 12-18 +
  圣诞市场。圣诞照片第 3 栏。
- P4 体育（B1，18 题）：K 联赛 1 最终轮 12-05–06（已踢；比分/排名/亚冠/降级留占位框，
  TO-FILL #1）+ 升降级附加赛（首回合 12-09、次回合 12-12 光州世界杯体育场；
  光州 FC 对首尔衣恋（12-05 决赛大邱 2-0 胜首尔衣恋，大邱升 K1）+ 夺冠回顾 11-28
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
  D 造句 4、E 翻译 4（Q137–139 韩→日、Q140 日→韩）、F 配对 4、G 对话填空 5、
  H 写作 1「12월 11일 금요일, 나의 하루」+ 范文（156 字，在 150–200 字范围内）。

**讲解层（本版特有）**：全部解释文字用日语原生重写，包括 P1 桥接 gloss、每版
练习题干与题型名、词汇注释、P6 图表说明、P7 语法讲解与常见错误点评、P8 每题一句
日语简析与范文点评、读者园地披露。韩语正文、标题、引文、金句一字不动。
日语讲解层字形为 JP（Noto CJK JP）。

## 3. 本周金句（P7，逐字摘自本期 P1–P6；与核心一致，日语译文附后）

1. 「네 가지 소식이 한 번에 와요」——四つのニュースが一度に来た。(1면)
2. 「FC서울은 이미 일곱 번째 우승을 확정했어요」——FCソウルはすでに7回目の優勝を決めた。(4면)
3. 「한능검 결과도 같은 날 나와요」——韓史試験の結果も同じ日に発表される。(1면)
4. 「인기상 수상자는 11월 5일에 정해졌어요」——人気賞の受賞者は11月5日に決まった。(5면)
5. 「전망일은 확정일이 아니에요」——予想日は確定日ではない。(2면)
6. 「확률은 한 달 평균의 범주예요」——確率は1か月の平均の話。(6면)
7. 「서울의 밤에 불빛이 켜져요」——ソウルの夜に明かりがともる。(3면)
8. 「예정과 결과를 나눠야 해요」——予定と結果を分けなければならない。(7면)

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
  光州 FC（K 联赛 1 第 12 名）对 K2 附加赛决赛负者。最终比分、最终排名、亚冠球队与
  降级球队尚无——占位框，TO-FILL #1–2。11-28 夺冠结果绝不写成最终轮结果。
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
- K 联赛最终轮结果 12-05–06：P1 日历注 + P4 占位框（TO-FILL #1）；11-28 夺冠
  （已是事实）作回顾。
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
- 本版图注为日语讲解层所配日语图说（如 P1「도서관에서 공부하는 학생들。…」+ 日语出处行
  「写真：Gary Todd — CC0 (Wikimedia Commons) · 자료 사진」）；图片本身与核心同一文件。

## 6. TO-FILL（待补填清单）与填数流程（与核心一致，原样保留）

建版时（2026-11-30）以下结果尚不存在，全部留明确槽位，正文只写赛程/预告 +
诚实占位句，绝不编造赛果。**源码与 SVG 内无字面 `TO-FILL` 字样**
（本版 8 个 SVG 与 `.text.md` `grep -o TO-FILL` 计数均为 0）——ko 核心的 9 项为
KIT 级占位（核心 KIT），填数轮统一更新：

**F3（核心校对 round1）**：P3 电影 12-02/03/05、P5 回归 12-01–04、P2 滑雪场 12-04/05
三处现在时/将来时表述，印前按 #4/#7 确认事实后改过去时；未确认的改回 예정/목표写法。
不得现在预写。

1. K 联赛 1 最终轮 12-05–06：比分 + 最终排名 + 亚冠球队 + 降级球队。
   （P4 框：「최종전 결과」——比分与排名待印前填。）
   【2026-12-05 fix5 同步已填 Final B：안양 1-0 광주, 제주 3-0 부천, 김천 4-1 포항；제주 7위(54점)、안양 8위(53점)、포항 9위(45점)、김천 10위(44점)、부천 11위(33점)、광주 12위(29점)。Final A/亚冠/降级仍待 12-06 晚填。】
2. K 联赛 2 附加赛决赛 12-05：胜者/负者、降级附加赛对手队名。
   （P4：对手名待 12-05 决赛后定。）
   【2026-12-05 fix5 同步已填：大邱 2-0 胜首尔衣恋，大邱升 K1；首尔衣恋进降级附加赛对光州。】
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

## 7. 构建命令与门禁输出（2026-12-01，C 组接续）

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-ko-ja
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py   # 须取共享渲染锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ Lucerna-VOL7-ko-ja-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python textmd.py . 2026-w50-ko-ja 2026-w50-ko-ja.text.md "Lucerna 韓国語週刊 VOL.7 — 12月11日金曜日と冬の祭り"
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-ko/svg --edition-svg production/2026-w50/2026-w50-ko-ja/svg --json <scratch>/diff-ja2.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/2026-w50-ko-ja/svg/p8-siheom.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-ko/svg/p8-siheom.svg --edition-p8 production/2026-w50/2026-w50-ko-ja/svg/p8-siheom.svg --total 150 --json <scratch>/p8-ja.json
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-ko-ja/svg --json <scratch>/occl-ja2.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w50/2026-w50-ko-ja/svg --json <scratch>/boxtitle-ja2/
tools/venv/bin/python tools/spill_sweep.py production/2026-w50/2026-w50-ko-ja/svg
```

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；按版 P1 10、P2–P6 各 18、
  P7 12、P8 38；按级别 A2 51 / B1 72 / B2 27（`run-ja3.log`）。
  Flow 末端：P1 headline 1706/1828、P1 quiz 2491/2540；P2 ex 2309/2580；
  P3 ex 2113/2580；P4 ex 2053/2580；P5 ex 2284/2580；P6 ex 2224/2580；
  P7 col3 1715.7；P8 ex 531/1252、P8 keys 2457/2540。
- `render.py`：print PDF 72,990,861 字节；8 张 cards（1950×2700）。
  渲染锁 `render_ja.sh`（noclobber 原子取锁、读回验 token、释放前验 token）：
  14:05:49Z 启动，14:14:20Z 取锁（可用内存 1,890 MB ≥ 500 MB 门），14:25:43Z 释放，rc=0。
  14:29 接续员被取消中断时，渲染与 webpdf 均已完成（14:21 print、14:25 web），
  中断落在随后的 `dump_reg.py`（日志 0 字节）；本轮接续未重跑已验证的渲染，
  只续做 registry 导出、文本导出、字号实测、卡片目检与 KIT。
- `webpdf.py`：web PDF 4,125,877 字节，文字层 53,469 字节；字体按当期用字裁切
  （Newsreader、Noto Sans CJK JP、Noto Serif CJK JP、UnifrakturMaguntia；950 去重字符）。
- `freeze.py baseline`：**8/8** SVG 逐字节相同（重跑构建复现；`freeze-ja2.log`）。
  `freeze.py diff`（核心 SVG vs 本版 SVG，`diff-ja2.json`）：新增 CJK 字符 2,893 个，
  全部为日语讲解层（标题、题干、注释、答案简析、页眉页脚——按构造预期）；
  新增拉丁串 11 条中含字母的 8 条逐条裁定：`AAA`（P5 人气奖 gloss）、`VOL.8`
  （P7 下期预告）、`1.2km`（P8 答案 40）、P8 答案简析中的 `Unfold X` ×3、
  `NMIXX` ×2——均为专名/单位，属日语讲解层正常引用，无英文错放。
  删减串为核心中文讲解层（「正文韩语　讲解简体中文」等家具串），按构造预期。
  韩语正文冻结（freeze baseline 8/8 为更强核查）。
- `p8.py extract`：150/150。`p8.py compare`：**CLEAN**（missing=[]、extra_count=0、
  keydiff=[137, 138, 139]——E 翻译题三题的键由中文译文变为日语译文，按构造预期，
  与核心逐题对照一致）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
  **0 flags**（`occl-ja2.json`）。
- `boxtitle_check.py`：**0 DEFECT、0 OBSERVE**（88 titles、1,162 body lines，
  `boxtitle-ja2.log`）。首轮 13:55 曾报 3 DEFECT（P2 两处日历框题超右缘 +75.0/+53.9px、
  P3「月の文化カレンダー」+1.6px）；框题缩短后重跑 run.py，14:00 复跑 0 DEFECT，
  卡片目检三处框题均在框内。
- `spill_sweep.py`：**0 SPILL**（53 boxes、419 candidates、419 OBSERVE，
  `spill-ja2.log`）。
- print/web PDF 文字层：`pdftotext` 各 53,469 字节，`cmp` 逐字节一致
  （`print-ja.txt` / `web-ja.txt`）。
- P8 答案最小字号 **9.975 pt**（PyMuPDF 实测，P8 全页最小 span 与答案区 y>900 最小
  span 同为 9.975 pt；≥ SOP §1.1 下限 9.75 pt，与核心同值）。
- `check_coverage.py`（讲解层映射覆盖，`coverage-ja.log`）：JA 映射 226 条；
  仅缺脚注单字「第」「版」「版／共」3 项，按设计不在映射表内（`bslib4` 单字脚注件）；
  foot-part 断言通过。
- 文本导出：`textmd.py`（核心修后版，md5 `47888bfc…`，fix2/3/4 在位）546 项，
  8 页；`append_answers.py` 附录 Answers 150/150（8 页分组，**1 处工具校验修复**：
  首轮附录校验正则漏计每页首题（8 题，页首「— N.」前缀），内容本身 150 条齐全无误；
  已修校验正则为 `(?:^|· |— )(\d+)\. `，重跑通过；见 §8）。
- 8 卡目检：P1–P8 逐卡读完（见 §8），无溢出、重叠、压页脚、断行、豆腐块。
- 泄漏扫描：`TO-FILL` 在 8 个 SVG 与 `.text.md` 中均为 0 处。

## 8. 自校记录（构建者自查，SOP §8）

- 扩散方式：上一任 ko-fanout-C 已建好三版源码（`apply_fanout.py` + `map_ko.py`
  映射表；家具/字形取 W49 ko-ja 先例；讲解层已映射，ja 226 条 / zh-tw 217 条），
  本轮接续员未重做已核实工作：复用 ja 的 8 SVG（run.py 已跑，TOTAL 150），
  只续做渲染后剩余环节（registry 导出、文本导出、字号实测、卡片目检、KIT）。
- 渲染与门禁分两段：第一段（13:47–14:25）run → render → webpdf → freeze/p8/
  occlusion/boxtitle/spill 全绿；第二段（16:36–16:45）dump_reg → textmd →
  append_answers（1 处校验修复）→ P8 字号 → 8 卡目检 → KIT。两段之间 14:29 的
  取消中断只丢了 dump_reg 的空日志，未动任何成品；dump_reg 重跑的 SVG 与已渲染
  的 8 SVG 逐字节相同（sha256 见 §9，与 freeze-ja2.log 的 produced 哈希一致）。
- 8 卡目检（2026-12-01 16:40 逐卡读完）：P1 头版栏位、数字框、快问均完整；
  P2 两处日历框题在框内（boxtitle 首轮缺陷已修）；P3「12月文化カレンダー」在框内；
  P4 赛程四框完整；P5 回归日历完整；P6 概率表 50/40/10 与 40/40/20 完整，
  首栏断句「대설 안전안내문자는 11월 23일부터」跨栏续接，与核心一致；
  P7 三栏语法 + 易错诊所 + 金句 8 条 + 下期预告完整；P8 测评 A–H 与答案区
  150 条完整，范文 156 字在位。无溢出、重叠、压页脚、断行、豆腐块。
- `append_answers.py` 校验修复：首轮附录校验报 142/150，缺 1/11/29/47/65/83/
  101/113——恰为每页首题，因页首行格式为「**Nページ** — 1. …」而非「· 1. …」，
  校验正则 `(?:^|· )` 漏计；附录内容本身经逐行解析核实为 150 条、编号连续、无重复。
  已修正则并重跑，通过（150/150）。该修只动 scratch 校验脚本，不动附录内容与源码。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json`
  未动；核心文件未动；不做 zh-cn×zh-tw 互向版（与本组无关）。
- 本版 round1 独立校对另派（按任务）。

## 9. 最终文件（2026-12-05 瘦身后实测值；括号内为 sync-B 旧值，已取代）

- `Lucerna-VOL7-ko-ja.pdf`（print）：14,415,102 字节，SHA-256 16573b7ee69921b9b56d5353a051aad7b85fbee33b2c4b76a92aba8ba6712da5（旧值 2026-12-05 sync-B：72,992,117 字节，3158a35e7f1a10d36e43dd0d0aa74fbffd899540b860e64d9759cf84d98a4f1b，已取代；2026-12-01：72,990,861 字节，f10cd9d863a7db1a30c8272c5c8839b58de48c79a27813c0530e783e3f0b0b8d）
- `Lucerna-VOL7-ko-ja-web.pdf`（web）：3,585,998 字节，SHA-256 2fdc4734b2ae1145cfd1a8822a735ff92ee33008c7aa88d1abb9e945079fec0e（旧值 2026-12-05 sync-B：4,129,652 字节，f186b9e81017f5165172d5f7e91828022301c83fb0d02e99b027fe83655d142c，已取代；2026-12-01：4,125,877 字节，76a5a25e7f59ae75c7aeeca1af36864553eb87bf37573441d70e4fb7dcf179a1）
- `2026-w50-ko-ja.text.md`：42,516 字节，SHA-256 f57d32001ccca18c8a032040ac6712dfbb1c1caac5db032d8bfbe9b12cf9fa78（旧值 2026-12-01：42,178 字节，bdab564c5eb6bb70f703d84be68809cd831958f4cd34ac4973549c57a24b4f1a）
- `ABSTRACT.txt`：424 字节，单行，日语读者版摘要，无 ASCII 双引号，SHA-256 709d05ff61c8772c49956e2e2c61ae7dae793b3f691213eec1df0093bb9b8082
- 8 张 `cards/*.png`（1950×2700）：p1-pyoji.png 1,354,991；p2-saenghwal.png 1,172,511；
  p3-munhwa.png 1,180,703；p4-seupocheu.png 976,282；p5-cheongnyeon.png 1,025,214；
  p6-gipi.png 945,673；p7-mal.png 1,845,630；p8-siheom.png 1,545,511。（旧值 sync-B：
  p1 1,417,262；p2 1,217,548；p3 1,212,499；p4 966,263；p5 1,025,214；p6 946,040；
  p7 2,013,207；p8 1,597,797。p5/p6 与瘦身前逐字节相同。）
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码复现；SHA-256）：
  - p1-pyoji.svg: b5baca7f175e7d1b84847c7b2618ec13e56eaf3400ad4f74a062189d8089e2fb（旧 9de1d374…）
  - p2-saenghwal.svg: 15d6bfa70bdbc9cfca5e5936941fad9243b154e38ec000d337fb27bcba29ff13（旧 50bac82c…）
  - p3-munhwa.svg: 63a39cf2c273e59698b8dea79969892ef836f6b55bc3521ac6214318a86eda96（旧 56713d56…）
  - p4-seupocheu.svg: 6314bd9eee4af2ee729a6dd06596ec6f94a86d1ecf0b971342140fe22873bd73（旧 25450a33…）
  - p5-cheongnyeon.svg: 841f09ed6b486df88c8c3a4187f4173f6b2c50763a49acc414b93bd3e26b45fa（未变）
  - p6-gipi.svg: 3261281aa5a8d270ad18484e0150862bf6be5c2c6b7691484bd6bef570ec5bfb（旧 d58ac620…）
  - p7-mal.svg: 6517d6cc81300c81b09c4f2bd1ed9b37efae11cc8b75b327059844c9ca3b38ac（旧 d125e553…）
  - p8-siheom.svg: 5bb9644843daad93492b9e357ee0c35a97261343a2fe2eb853f01d540b6696a7（旧 0052b02c…）
- 瘦身记录：本版 `SLIM-LOG.md`（2026-12-05，A4×150 PPI q80；母带留 core-ko/ko-nl 全分辨率副本）。
- `registry.json`：150 条（dump_reg.py 导出，与 run.py 注册表一致）。
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w50/2026-w50-ko-ja/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-fanout-C/`
  （`run-ja3.log`、`render-ja.log`、`webpdf-ja.log`、`lock-wait-ja.log`、`freeze-ja2.log`、
  `diff-ja2.json`、`p8-ja.json`、`occl-ja2.json`、`boxtitle-ja2.log`、`spill-ja2.log`、
  `print-ja.txt`、`web-ja.txt`、`coverage-ja.log`）。

## core fix6 + evening-fill 同步 (2026-12-06/07, sync agent; 渲染 2026-12-07 02:47–03:02 UTC, 门禁 03:16:09Z)

- 依据：core-ko print `c8b53628d13cd78e` (68,918,442 B), web `0ef3f23088b6c821`, text `533ab23c354fcdbc`。同步内容与核心逐字一致：fix6 时态修正（E1–E5：발매됐어요/나왔어요/개봉했어요；Q67/Q73/Q81 stems，键不变，Q81 键文本本身改）、P5 标题「인기상과 본상이 정해졌어요」、AAA 본상 box（Day-1 대상 + Day-2 대상：TXT/CORTIS/NMIXX/박지훈/김유정/변우석；fix6b 压缩 + trims：去 Disney+ 句、EXO/HUI 短语）、Final A 填数（대전 3-1 울산，강원 1-1 FC서울，전북 2-1 인천；서울 74，대전 59，울산 57，강원 55 (50 GF)，전북 55 (49 GF)，인천 52）、ACL pending 行（서울·대전 본선 직행 확정；울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요；pass-2 trim 去日期）、강등 pending 行、F1 恢复句「장원영은 여섯 번째로 사회를 봤어요」+ Q71 봤어요、F2「12월 18일까지」（正文/日期 box/Q90 选项 A；Q90 注：12月18日までに (already correct, untouched)）。
- 先前修正存活（渲染后 grep 核实）：fix5 同步（Final B、Q55/Q64/Q118 键与注）全在；textmd.py D-标题修补未动；content12/7/8 未动。
- 产物：印版 `Lucerna-VOL7-ko-ja.pdf` 14415013 字节，SHA-256 `2f6dc4486654671d6e77ffaaa7fb385c144113b496ad75ac10f46b298602396f`；网版 `Lucerna-VOL7-ko-ja-web.pdf` 3587674 字节（< 7 MB），SHA-256 `32a49c8862cd0fad878dc7ed2df5f1cab3935e34dd196ad7cfb30aeae3fe75cc`；文本导出 `2026-w50-ko-ja.text.md` 42759 字节 / 1158 行 / 560 项 + Answers 附录 150/150，SHA-256 `39046e116e2e133ec12ec35fbb8cebfcc4d1afda2752a847b069e177e6b09deb`。文字层 pdftotext 印版==网版三模式逐字节一致（default/-layout/-raw：53864/99220/52743）。
- 门禁（`hidden_files/w50/scratch-ko-sync-dec06/run-gates-sync.sh ja`，gates-ja.log，全绿 RC=0）：freeze diff 仅 P3/P4/P5/P6/P8 变化 {P3(2,6) P4(51,27) P5(45,33) P6(2,4) P8(1,1)}（P1/P2/P7 零）；p8 compare CLEAN，keydiff=[81]（预期 Q81 键改）；keycheck mismatches [14, 81, 92, 97, 133, 134, 135, 136, 139, 150]（均为注截断/换行/开放题等既有 artefact 类，韩文键文本本身一致；Q81 亦仅注截断）；occlusion 0；boxtitle defects 0（95 titles）；spill 0；check_core 0 miss；check_gloss 11 miss（既有假阳性集）；F5 SVG 8/8 OK；F8 缺失 0；P8 min font 9.975pt；sweep 0；leakage 0；P8-D 核查通过。
- 说明：run.py 各版均有 1 条 `FLOW OVERFLOW [P4-feature] y=1181 need 98`（与核心 fill pass-2 相同：末列 gloss box 被 clamp 在 y=1180，end y 恒为 1278；occlusion 0 为准，无重叠、无截断）。印版大小因既有 assets 而异（ko-de/es 全分辨率原图约 67.5 MB；ko-en/fr/it/nl/pt 瘦身后约 8.9 MB；ko-ja 14.4 MB）——渲染忠实嵌入既有 assets，本轮未动 assets。未 commit、未 push、未跑 lint --write；定稿与否由独立重校裁决。

## FIX-B (B1/B2) 同步 (2026-12-06/07, sync-B agent; 渲染 2026-12-07 04:48:19 UTC, 门禁 05:11:18Z)

- 依据：core-ko FIX-B print `de39456d1019b928` (68,918,710 B), web `8b81430867502656`, text `81ffe41d0213b0b2`。同步内容与核心逐字一致（content34.py 仅 3 处）：B1 P4 intro 恢复句「FC서울은 이미 일곱 번째 우승을 확정했어요.」（P7 引文 content7.py:123 的唯一原文来源，本版引文本就存在）；B2a :138 ACL tuple「본선 직행 확정」→「본선 진출권 확정」；B2b :139 강등 tuple（最终 1 行式）「강등 팀 — 승강 플레이오프 뒤에 정해져요」→「광주 잔류 — 승강 플레이오프 뒤에 정해져요」（2 行式未用——fix run 1 已证其 +27px 压坏 ru P4）。其余源码未动。
- 产物：印版 `Lucerna-VOL7-ko-ja.pdf` 14415296 字节，SHA-256 `23c51c9d1383f4c143766e0c8911f1d2839e8b427367175eb726f6f93c409d52`；网版 `Lucerna-VOL7-ko-ja-web.pdf` 3587956 字节（< 7 MB），SHA-256 `0bf5990bf5fd3986f6372bd537e824e46b28141bf085f37249bf56792ca6bf65`；文本导出 `2026-w50-ko-ja.text.md` 42825 字节 / 1158 行 / 560 项 + Answers 附录 150/150，SHA-256 `ce79f1e659d69e86f5732195ad00191c9a212e8750fdf8659db831f74a87e89d`。文字层 pdftotext 印版==网版三模式逐字节一致（default/-layout/-raw：53930/99361/52809）。
- 门禁（`hidden_files/w50/scratch-ko-syncB-dec06/run-gates-syncB.sh ja`，gates-ja.log，全绿 RC=0）：freeze baseline prefix deleted by another agent before gates (see SYNC-LOG) — substitute P4-only SVG text check PASS (9/9): B1/B2a/B2b new strings on P4 only, old strings absent everywhere, P7 quote count 1; prefix p8 compare skipped, self-compare CLEAN keydiff=[]；keycheck mismatches 10 [14, 81, 92, 97, 133, 134, 135, 136, 139, 150]（与 8-sync 集完全一致，均为注截断/换行/开放题等既有 artefact 类，韩文键文本本身一致）；occlusion 0；boxtitle defects 0（95 titles）；spill 0；check_core gloss 0 失败、phrases verbatim True、orphan 0；check_gloss 11 miss（8-sync 既有名义值）；F5 SVG 8/8 OK；F8 缺失 0；P8 min font 9.975pt；sweep 0；leakage 0；P8-D 核查通过。
- 说明：run.py 有 1 条 `FLOW OVERFLOW [P4-feature] y=1181 need 98`（与核心 FIX-B run 2 相同：末列 gloss box 被 clamp 在 y=1180；occlusion 0 为准，无重叠、无截断）。本次重渲染使 8-sync 产物上所授 FINAL（如有）失效，须独立重校。未 commit、未 push、未跑 lint --write；定稿与否由独立重校裁决。
