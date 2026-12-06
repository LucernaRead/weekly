# W50 en-ko 第 1 轮独立校对报告

**结论：未定稿（NOT FINALISED）**

原因只有一条：TO-FILL T1–T4 按设计尚未填数（结果截至 2026-12-01 不存在）。除填数外，**零内容缺陷**；唯一 spill 为 core-en 继承的已知项。本版须填数、重渲染后，再做一轮全量校对（SOP §8 循环规则；core-en 第 6 轮同样 NOT FINALISED 待填数）。

- 校对员：第 1 轮独立校对（fanout-C 成品），2026-12-01
- 校对对象：`production/2026-w50/2026-w50-en-ko/`
  - print SHA `186ff7a297ec7346f0c55c9c363874f0842401ab4362a34004302805578d024f`
  - web SHA `a9251f956e67f0bd7115f49121cd695beffd56e2344c39a667117af8476dea37`
  - `.text.md` SHA `7b5b7c299f5a29b4e83e12e1c7dae21681ced0ee5f0253b1aa73cbe3f34210c2`
  - 核心：`core-en/`（print SHA `d7ae494e…af4d`）
- SOP：本地 `SOP.md`（commit 1462daca；git fetch 失败、隧道断，以本地版为准）
- 本轮 scratch：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-ko-round1/`（`gates/` 为 -r1 新日志；`text_compare_r1.py`、`text_compare2_r1.py` 为本轮独立文本对照脚本）

## 问题清单

### 待填数（按设计，非缺陷）

| 项 | 内容 | 结果产生时间 |
|---|---|---|
| T1 | SPOTY 短名单 + 冠军 | 短名单 Mon Dec 7 公布；冠军 Sun Dec 13 晚揭晓 |
| T2 | Strictly 准决赛名单 | Musicals Week Sun Dec 6 结束，名单随后产生 |
| T3 | 丛林决赛日期 + 冠军 | listings 为 Mon Dec 7 21:00 ITV1，ITV 未官方确认 |
| T4 | Matchweek 15 赛果 | Sat Dec 12 – Mon Dec 14 踢完 |

填数后须重渲染，再做一轮全量校对。

### 已知继承项（非本版缺陷）

- **spill 1 项**：P1「Palace. (p. 5)」BELOW +10.4px（box 1439.5,1874.0,422.5,416.0），core-en 继承，属填数轮项。本轮 `spill-ko-r1.log` 第 61 行已确认本体，无新增 spill。

### 内容缺陷：0 项

## 核查结果

### 1. 150 题逐题重推

全部重推无误：答案与正文一致；配对题、语法题、完形、对话均核对无误。

- P8 模范文逐词数过 = **97 词**（要求 80–100，刊载一致）。
- P6 练习账单算术：£80+£63=£143/月 ≈ £1,716/年；+26% ≈ +£37 → £180/月 ✓。
- P7 八句金句均与本期正文逐字一致，页码标注（P1–P6、P3 两次）正确。
- P1–P8 页码 / 跨版引用（“Page 5 has the darts”等）一致。
- P8 答案区：150/150 题号齐全（本轮独立提取）；Q112 Sunday、Q115 have、Q116 start、Q127 D（Nov 25，与 P6 一致）、Q145 Christmas、Q149 tomorrow。
- 韩语讲解层抽查通顺正确；Readers' Corner 与 W49 VOL.6 承诺连续性已用 grep 核实：W49 称 VOL.5 承诺 VOL.6 起登真实读者来信、无信到达、延至 VOL.7；W50 称 VOL.6 承诺 VOL.7 起登信、无信到达、延至 VOL.8——连续无误；“AN EXAMPLE LETTER”已明确标注为编辑部所写示范、非真实读者来信。

### 2. 日期星期（`date -d`，Europe/London，2026-12-01）

全部一致：Dec 7 Mon、Dec 13 Sun、Dec 12 Sat、Dec 6 Sun、Dec 18 Fri、Dec 21 Mon、Dec 23 Wed、Dec 25 Fri、Dec 28 Mon、Jan 4 Mon、Jan 5 Tue、Jan 6 Wed、Nov 27 Fri、Nov 24 Tue、Nov 28 Sat、Nov 29 Sun、Nov 30 Mon、Nov 23 Mon、Nov 25 Wed、Nov 6 Fri、Nov 21 Sat、Dec 11 Fri、Jan 3 Sun、Dec 14 Mon、Dec 24 Thu、Dec 19 Sat、Nov 26 Thu、Jan 1 Fri。

### 3. 事实新鲜核实（browser.search，2026-12-01，公开来源）

全部已核实无误；本轮新核实（接上轮）与疑点结案如下：

- **Q42 疑点结案——无误**：练习称 Olivia Rodrigo 单曲“released on November 6”。此前一版 Energy Radio 页面曾读作 5 日；当前版 Energy Radio 页面明写 “released on 6 November”，Spotify 榜单天数亦佐证（11 月 29 日为第 24 天 → 首日 11 月 6 日）。Official Charts：首周 No.8、其第 13 支 UK Top 10 ✓。
- **Ofgem**：Wed Nov 25 公布，2027-01-01–03-31 涨 26%，典型户 £1,723 → £2,166（+£443），Direct Debit 双燃料；约 2000 万户在 SVT（Which/Ofgem：2026 年 10 月约 2000 万 SVT、1000 万固定价）；“最高季度 cap 自 2023 年春以来”与“三年新高 / highest since 2023”一致。
- **£100 Household Energy Payment**：Budget Oct 28 宣布，Chancellor John Healey；英格兰 A–D 税级、经地方议会、2027 年 1 月起（gov.uk 指引：自 2027 年 1 月 4 日起发放）、约 2000 万户、成本 £2.6bn（含 Barnett 份额；英格兰部分 £2.2bn）+ £100m 自由裁量基金。苏格兰/威尔士经 Barnett 获相应拨款（正文“run similar schemes”为合理简化）。
- **£274**：Nesta（Nov 25）原文逐字一致——“The median household in bands A-D will face a real terms bill rise of £274 this winter”；£100 仅抵小部分；E 级以上中位涨 £455、无补贴。
- **课程改革**：Mon Nov 30 议会公布（gov.uk Nov 28 预告）：小学每日阅读、Year 8 法定阅读检查、2035 年前阅读劣势差距减半、达标率 ≥80%（2026 年 75%；非弱势 81% vs 弱势 63%）、£650,000 将 National Year of Reading 转为永久 National Reading Movement、阅读乐趣 2026 年五年来首次上升、公民课小学起必修、小学末口语（oracy）评估、“disagree agreeably”原话、新职业 GCSE（机器人、AI、农业）2029 年起（分阶段自 2029 年 9 月）。
- **Poundland**：Wed Nov 25 进入破产管理，AlixPartners 接管，约 600 家店（英+爱），就业风险各源 10,500–12,000（正文“more than 10,000”安全），门店暂营业。
- **橄榄球 Nations Championship 决赛周**：六场比分全部核实——Italy 23–21 Fiji、Ireland 38–14 Australia（Fri Nov 27）、Wales 40–10 Japan、England 8–26 New Zealand（Sat）、Argentina 34–26 Scotland、France 40–34 South Africa（Sun Nov 29，Twickenham，半场 20–3，Attissogbe 85 分钟制胜 try，法国升世界第一，双方各 4 try）；六场全在 Twickenham。
- **FIFA 2035 女足世界杯**：Mon Nov 23 非常 FIFA 大会鼓掌通过、唯一申办方、48 队、评分 4.3/5、申办名 “All Together”、英国自 1966 年以来首办世界杯。**“19 to 22 stadiums in 16 cities”结案——无误**：申办共列 22 座场馆（16 城），其中 19 座提交 FIFA 评估，另 3 座可能追加；正文的区间写法准确。
- **BBC Men's Footballer of the Year**：投票 Fri Nov 27 09:00 截止（BBC Sounds 原文）；五人名单 Bellingham/Kane/Mbappé/Rodri/Yamal；新设奖项，冠军于 SPOTY 揭晓。
- **飞镖抽签**：Mon Nov 30 完成（17:02 公布），Littler 首轮对 Christian Kist；Great Hall 首次启用、“每场 5,000+ 观众”（live-darts 写 5,000/场，另一源写 5,200+；正文“more than 5,000”安全）；128 人、£5m 总奖金/冠军 £1m；12 月 24/25/26/31 休赛。
- **Royal Mail 12 月 25–28 日**：无收件/派送（多源一致，29 日恢复正常）；Boxing Day Sat Dec 26，替补银行假日 Mon Dec 28。
- **学校假期**：英格兰/威尔士多数 Fri Dec 18 放假、Mon Jan 4 返校；北爱 Dec 21–Jan 1；苏格兰 Glasgow Tue Jan 5、Edinburgh Wed Jan 6 返校——与正文一致。
- 上轮已核实（SPOTY、Strictly、丛林、John Lewis、铁路时刻表、圣诞冠军单曲、Bake Off、电影票房、英超 Matchweek 15 赛程、飞镖世锦赛）均无误，不再复述；详见本轮工作记录。

### 4. 8 页逐版看图（cards/*.png，1950×2700）

逐页目检：无溢出、无重叠、无压页脚；图片与出处均正确。

- P1：masthead + kicker（VOL.7 SPOTY STRICTLY THE JUNGLE）清晰；TO-FILL T1/T3 框明确；SPOTY 奖杯图（Parrot of Doom，public domain）；IN BRIEF 三条页码引用正确。
- P2：Flying Scotsman 图（图注 “Mjirlam — public domain, via Wikimedia Commons”；曾疑为拼写错误，已放大裁图核实为 **Mjirlam**，与 KIT、源文件、SVG、PDF 文字层一致，且多独立来源证实该 Commons 用户名拼写正确——无误）；练习 Q11–27 排版齐整。
- P3：圣诞树蛋糕图（Sarah Stierch，CC0）；Q42（Nov 6）、Q44（Nov 21）与核实一致。
- P4：1923 White Horse Final 图（Unknown author，public domain）；MATCHWEEK 15 框赛程与 NBC 一致；TO-FILL T4 框明确。
- P5：Alexandra Palace 老照片（Mark Crombie，public domain）；TO-FILL T2 框明确；Q64–81 齐整。
- P6：练习账单与图表数字与正文一致；算术已验。
- P7：Samuel Johnson 肖像（Sir Joshua Reynolds，public domain）；Readers' Corner VOL.6→VOL.8 连续性正确；NEXT WEEK VOL.8。
- P8：Main Reading Room 图（Carol M. Highsmith，public domain）；Cloze 112–119、MC 120–132、Sentences、Paraphrase、Words、Dialogue、Writing 150 齐整；答案区四栏小字完整。

### 5. `.text.md` 与 PDF 文字层逐行对照（本轮独立脚本）

- **print ≡ web**：8 页逐页 token 多重集完全一致（pw_diff=0）。
- **`.text.md` vs print**：差异全部可解释，无内容词缺失——
  - 练习类型标签（exercise/match/객관식/문장 완성/빈칸 채우기 等）只在 `.text.md` 出现，PDF 以版式呈现；
  - 级别 chips（A2/B1/B2）只在 PDF 文字层出现，`.text.md` 不逐题标注；
  - 韩语词在 PDF 文字层常无空格拼接（token 化假象）；按韩语**字符**多重集比对：P1–P7 `.text.md` 字符零缺失；
  - P8 的大差额源于 `.text.md` 附全量 150 题答案登记（含韩语简析），而 PDF P8 只印紧凑答案键——p8.py compare 门禁已覆盖答案键一致性（见下）。
  - 33 个真实栏目标题全部在 print 文字层中（上轮“5 个标题缺失”为我方误用自拟标题串所致，已纠正）。
  - P1 masthead kicker（VOL.7/SPOTY/STRICTLY/JUNGLE）与 P7 Readers' Corner 的 “VOL.” 单 token 提取差异为字母间距排版所致，内容目检在版（见 §4）。

### 6. 机械门禁独立重跑（本轮 -r1 新日志，`gates/`）

| 门禁 | 结果 |
|---|---|
| freeze baseline | rc=0，**8/8 SVG 字节一致**；core SVG 跑后重哈希未变（未取渲染锁） |
| freeze diff | 新增 CJK 字符 1972、新增拉丁串 160——全部为韩语讲解层 |
| p8 extract | noted set **85/150** |
| p8 compare | **EXTRA_ONLY**；missing=[]；extra=[1, 4, 6, 9, 19, 41, 71, 73, 90, 95, 100]；keydiff=[150]（Q150 键已译，合理） |
| occlusion_audit | rc=0，自检 OK（6 类 planted 全触发、干净对照静默），**0 flags**；core 0；NEW vs core 0 |
| boxtitle_check | rc=0，20 titles、354 body lines，**0 DEFECT、0 OBSERVE、0 marginal** |
| spill_sweep | rc=1，34 boxes、173 candidates、**1 SPILL**（即已知继承项 P1「Palace. (p. 5)」+10.4px）、172 OBSERVE |
| sweep_one ko | rc=0，**0 flags**（right>1890 或 y>2690） |

## 下一步

1. 待 T1–T4 结果产生（Dec 6/7/12–14），填数、重渲染。
2. 填数后重渲染，再做一轮全量校对（SOP §8 循环规则）。
3. 本轮无其他待修项。
