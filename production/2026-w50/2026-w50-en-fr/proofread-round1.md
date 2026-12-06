# 校对报告 Round 1 — 2026-w50-en-fr（目标英语 · 读者法语 · VOL.7）

**结论：定稿**

本轮为独立全量校对（SOP §8：怀疑视角，在渲染成品上核）。150 题逐题重推、全部日期星期用 `date -d` 核实、事实逐项以公开来源新鲜核实、8 页逐页精读 + 8 卡目检、法语讲解层全量核查、全部标准门禁独立重跑。未发现新的版内缺陷。下列三项为已知核心继承项，不阻定稿；另有一项核心继承观察。

## 产品身份（独立实测）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| 印刷 PDF `The-Lucerna-VOL7-en-fr.pdf` | 16,979,510 B，8 页 | `9a098db19e1e4e80553cb85c825c458023cd2aff184acd952e2aec307aaa1fbf` |
| 网络 PDF `The-Lucerna-VOL7-en-fr.web.pdf` | 1,748,596 B，8 页 | `d17c60ca956549cca7af409da74216a7fb044d705e9cf48239c634820a2898c3` |
| `.text.md` | 54,508 B，1,333 行 | `2439d39f96bae5ae60f17ef6b0301ee930efe3fda86aaf58e45d291045e29b03` |

ABSTRACT.txt 独立复核：法语、单行、无 ASCII 双引号、340 B，sha256 `846818e0e7c975b62804a416cd1129919d0155cbb849dbf9e4265815c81fd4a6`，与 KIT 一致。

## 门禁（全部独立重跑，scratch：`hidden_files/w50/scratch-en-fr-round1/rerun/`）

- `freeze.py diff`（core vs 本版）：rc=0；新增 CJK 9（全为 U+3000 全角空格，SOP §1.1 分隔符）；新增拉丁串 275（法语讲解层）。
- `p8.py extract`：noted set 74/150；`p8.py compare`：**CLEAN**，missing=[]，extra_count=0，keydiff=[150]（Q150 开放题，译法合理）。
- `occlusion_audit.py`：自测 6 类植入全部命中、干净对照静默；本版 **0 flags**，core 0 flags，新增 0。
- `boxtitle_check.py`：20 标题、192 正文行，**0 DEFECT，0 OBSERVE**，0 边缘。
- `spill_sweep.py`：rc=1，34 盒、152 候选，**恰 1 处 SPILL**——P1 IN BRIEF 盒，BELOW +10.40px，「Palace. (p. 5)」；其余 151 项 OBSERVE。卡片目检已目视确认该溢出（见下）。
- 冻结复现（core 构建）：8/8 SVG 逐字节一致；本版复现（`run.py`）：rc=0，TOTAL 150，无 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE，8/8 SVG sha256 一致。
- print/web 文字层：位置差 0、多重集差 0；`pdftotext` print = web = 48,785 B，逐字节一致；逐页 token 数 887/960/1073/896/990/1118/1006/1881，与 KIT 一致。
- P8 答案区最小字号 **11.25pt**（最小值与中位数，135 spans），达 SOP §1.1 目标。
- P8 等级徽章：core A2 6 / B1 12 / B2 4 = 本版 6/12/4，一致。
- §1.1 SVG 规范审计（gates_post.py 方法）：离调色板 {}、无金色、0 描边矩形、VOL.7 计 11 = core 11、纸色 `#fbfaf6` 填充 8、页脚 `·` 0。

## 150 题（逐题重推）

- 题号 1–150 连续，无缺号、无重号（脚本核实）。
- 全部选择题答案对照正文重推：仅 Q126 双正确答案（见已知项）。其余单答案。
- 五组配对题逐字母对照 **SVG 坐标**核对（非 pdftotext 顺序）：P2D（Q24–27）、P3C（Q38–41）、P4C（Q56–59）、P5C（Q74–77）、P8F（Q141–144）——全部正确。
- 键分布：45 道「Choix multiple」A11/B13/C12/D9；另 6 道读图题 Q82–87（D,B,C,D,A,D）；合计 n=51：A12/B14/C13/D12，均衡。
- Q150 范文 97 词（空格分词 99，另 2 个为独立 em dash），在 80–100 词指令内；KIT「97 words」正确。
- P7 全部 8 句金句与本期正文逐字核对（P1、P2、P3×2、P4、P5、P6×2）。
- 算术：£1,723→£2,166 = +£443，443/1723 = 25.7% ≈ Ofgem 自述 +26%；练习账单 £80+£63=£143/月，×12=£1,716，+26% ≈ +£37 → £180/月；Zootropolis 67%：6/3.6 = 1.667。
- 题量对账：116 条 `EXERCISE:` 行 + 8 行内完形 + 5 行内对话空 + 1 写作题 + 20 配对 = 150。

## 日期与事实（全部用 `date -d` 核实星期；事实逐项以公开来源新鲜核实）

- 文中全部日期星期均与 `date -d`（Europe/London）一致，包括：2026-12-13 周日、12-07 周一、12-12 周六、12-06 周日、12-18 周五、12-21 周一、12-23 周三、12-25 周五、2027-01-04 周一、01-05 周二、01-06 周三、11-27 周五、11-24 周二、11-29 周日、11-30 周一、11-25 周三、11-28 周六、11-21 周六、11-23 周一、11-06 周五、12-11 周五、2027-01-03 周日、12-14 周一、2027-01-01 周五。
- SPOTY：12 月 13 日周日、Salford、BBC One/iPlayer 17:45 起；9 奖中 5 项公众投票；短名单 12 月 7 日周一公布；新增 BBC 年度男足球员奖，提名 Bellingham/Kane/Mbappé/Rodri/Yamal，投票 11 月 27 日周五 9 时截止。Kane 获 2026 金球奖（10 月 26–27 日），25 年来首位英格兰人。Josh Kerr 3:42.66 英里世界纪录（7 月 18 日伦敦，11 月 9 日批准）。Amy Hunt 欧锦赛四金（伯明翰）。Matt Weston 冬奥双金（米兰–科尔蒂纳 2026，男子钢架雪车 2 月 13 日 + 混合团体）。McIlroy 大师赛两连冠。Strictly 半决赛 12 月 12 日周六；主持 Emma Willis、Josh Widdicombe、Johannes Radebe；音乐剧周 12 月 5–6 日；决赛 12 月 19 日；Blackpool 11 月 21 日周六，8 对，Tower Ballroom，三组并列 39 分；Lacey Turner 博彩热门。I'm a Celebrity 决赛 listings 为 12 月 7 日周一 21 时 ITV1，ITV 未确认。
- 圣诞冠军：75 届；计票 12 月 18 日周五–12 月 24 日周四 23:59；圣诞日 12 月 25 日周五 BBC Radio 1 13–15 时（Jack Saunders）揭晓，2020 年以来首次圣诞日揭晓；Rodrigo〈take me home (4 christmas)〉首周第 8、个人第 13 支 UK Top 10，发行日 11 月 6 日（Official Charts；维基所记 11 月 5 日 17 时 PT = 11 月 6 日 01:00 GMT，故 Q42「11 月 6 日发行」无误）；Elton John & CMAT〈Step Into Christmas〉；Sam Fender 翻唱为 John Lewis 广告曲；James Blunt〈Another Year〉11 月 27 日发行，Celebrity Traitors 重聚视频，慈善单曲；Jamie Miller 为竞争者；Kylie〈XMAS〉获 2025 年冠军；Wham! 2023、2024 两连冠，博彩热门。Bake Off：Moyin Odeniran，22 岁，Loughton，Essex，系列 17 决赛 11 月 24 日周二胜出，胜 Tom Whittaker 与 Mo Mahir；三项挑战与 KCL 政治经济一等学位均实。Wicked: For Good 次周末 £7.7m、累计 £32.1m；Zootropolis 2 首周末 £6m（618 影院）、较首部 £3.6m +67%、全球三日 $497.2m、动画影史最大开画；上映日 11 月 21 日 / 11 月 28 日。
- 橄榄球决赛周末六场比分全实（Sky Sports）：11 月 27 日周五 意大利 23–21 斐济、爱尔兰 38–14 澳大利亚；11 月 28 日周六 威尔士 40–10 日本、英格兰 8–26 新西兰；11 月 29 日周日 阿根廷 34–26 苏格兰、法国 40–34 南非；Attissogbe 第 85 分钟制胜（无争球争球）；半场法国 20–3；法国升世界第一。WWC 2035：11 月 23 日周一一致通过、唯一申办、「All Together」、英国自 1966 年以来首届世界杯、48 队、104 场、19 个提议场馆（英格兰 14、苏格兰 2、威尔士 2、北爱 1）、最多 22 个、16 座主办城市、FIFA 评分 4.3/5；文中六馆（Wembley、Emirates、Tottenham Hotspur Stadium、Etihad、St James' Park、Old Trafford）均在英格兰名单内；「19 至 22 个场馆」同时覆盖两种口径，无误。
- 飞镖：2026/27 世锦赛 12 月 11 日周五–2027 年 1 月 3 日周日、首次进 Great Hall、每场 5,000+ 观众、128 人、£5m 奖金、冠军 £1m；抽签 11 月 30 日周一；Littler 卫冕、冲击三连冠，2025 决赛 7–3 胜 van Gerwen、2026 决赛 7–1 胜 van Veen；12 月 24–26 日与 31 日休赛。
- 英超第 15 轮全部 10 场与开球时间逐场实：12 月 12 日周六 Fulham–Brentford 15:00、Ipswich–Newcastle 15:00、Liverpool–Leeds 15:00、Man City–Chelsea 17:30；12 月 13 日周日 Arsenal–Bournemouth 14:00、Brighton–Everton 14:00、Sunderland–Forest 14:00、Coventry–Villa 16:30、Palace–Man Utd 19:00；12 月 14 日周一 Hull–Spurs 20:00。
- 火车：DfT 11 月 30 日公告，新时刻表 12 月 13 日周日；每周 700,000+ 座位、2,000+ 班次；Southeastern +1,100 班/周；Northern 约 +70 班/周（多为周日）、曼彻斯特/利物浦/谢菲尔德 +16,000 座；Chiltern 141 班/周、59,481 座（「约 60,000」取整正确）、伦敦–西米德兰兹每小时两班；时刻表每年改两次（5 月、12 月）。
- Royal Mail 圣诞最后寄日全实（royalmail.com）：2nd Class 12 月 18 日周五；Tracked 48 12 月 19 日周六；1st Class / Tracked 24 12 月 21 日周一；Special Delivery Guaranteed 12 月 23 日周三；12 月 25–28 日无收寄（25 日圣诞、26 日节礼日、27 日周日、28 日节礼日补假）。
- Ofgem 价格上限：11 月 25 日周三公布；2027 年 1 月 1 日–3 月 31 日；典型账单 £1,723 → £2,166，+£443（+26%）；2023 年春以来最高季度上限；约 2,000 万户标准可变电价（Ofgem 原文）；£100 Household Energy Payment：一次性、英格兰 council tax A–D 档、经地方议会、2027 年 1 月起、约 2,000 万户、£2.6bn（含下放政府 Barnett 份额），苏格兰、威尔士有类似计划；A–D 档中位家庭今冬实际账单涨 £274（Nesta 分析原文）。
- Poundland：11 月 25 日周三进入管理程序；AlixPartners 接管（Clare Kennedy、Daniel Imison、Kevin Wall）；约 600 店（英爱）；10,000+ 岗位有险；门店照常营业；整体或分拆出售。
- 课程改革：11 月 30 日周一公布；十余年来最大变革；小学每日阅读乐趣时间、中学定期阅读时间；法定 Year 8 阅读检查；2035 年前阅读劣势差距减半；达标率至少 80%（2026 年 75%；非弱势 81% vs 弱势 63%，差 18 点）；公民课小学起必修；数字/媒体/金融素养；小学末口语（oracy）评估，学「disagree agreeably」；机器人/AI/农业等新职业 GCSE 自 2029 年起；全国阅读年转永久全国阅读运动，追加 £650,000；2026 年阅读乐趣五年来首次上升。
- John Lewis 2026 广告「Gloria and Pickles」：第 20 支；Kristin Scott Thomas 饰 Gloria、Paul Whitehouse 为 Pickles 配音；Sam Fender 翻唱 Rolling Stones〈You Can't Always Get What You Want〉，11 月 3 日发行。
- 白色圣诞定义（Met Office）：12 月 25 日 24 小时内观测到一片雪花飘落即算。SPOTY 奖杯：镀银四转塔镜头电视摄像机（「银色电视摄像机」表述准确）。
- 学校圣诞假期：英格兰/威尔士多数 12 月 18 日周五放假、2027 年 1 月 4 日周一返校；北爱 12 月 21 日周一–1 月 1 日周五；苏格兰返校 1 月 5 日周二（格拉斯哥）或 1 月 6 日周三（爱丁堡）。

## 8 卡目检（`cards/p1-front.png` … `p8-test.png`，逐张看过）

- P1：版式干净；**IN BRIEF 盒溢出目视确认**——DARTS 条末行「Palace. (p. 5)」落在米色盒框之外（已知核心继承项，非本版新问题）。其余无重叠、无侵页脚；LIGHTNING QUIZ 行干净；法语层完整（masthead、À la une、Ce que le monde cherche、说明行、页脚「Page 1 sur 8」）。
- P2：干净；Flying Scotsman 配图；THE CALENDAR 盒与正文日期一致；SAY IT 框与练习 A–D 无溢出。
- P3：干净；圣诞树蛋糕配图；COMING SOON、THE CAKE、FIVE SENTENCES 各盒无溢出；法语指令完整。
- P4：干净；1923 年 FA 杯决赛「White Horse Final」配图；MATCHWEEK 15 盒所列 10 场与正文及已核实赛程一致；TO-FILL T4 在位。
- P5：干净；Alexandra Palace 配图；THE DARTS IN NUMBERS（128 人、£5m、£1m、三连冠）正确；THE TREBLE（treble 20 = 60，三 treble 20 = 180）正确；TO-FILL T2 在位。
- P6：干净；A PRACTICE BILL（£80+£63=£143/月、£1,716/年、+26% ≈ +£37 → £180/月）算术正确；READ THE CHART 与练习 Q82–87 一致。
- P7：干净；8 句金句与页码标注一致；ERROR CLINIC（108–111）与 THE DRILLS 词库（8 词对 8 空）一致；READERS' CORNER 与 AN EXAMPLE LETTER 为法语。
- P8：干净；答案区在页脚规则线上方结束；MODEL 文 97 词；答案 112–150 与题干逐项对过（Q126 除外，见已知项）。Q137 答案「The show comes from Salford, live.」——卡片小字上逗号看似句号，print 文字层实为逗号，无误。

## 法语讲解层

- freeze-diff 移除串审计（214 条，全部分类）：25 条标准页眉页脚、1 条 Readers' Corner 行、17 条 `Note:` 注释片段、64 条 P8 答案注释行、107 条已译页眉/栏目/指令行——**无一条为正文**。正文与题干在 core 与本版 SVG 间完全一致。
- 新增串审计（275 条拉丁串）：全部为法语讲解、法语指令、法语注释，或被注释的英语词本身（to vote、a shortlist、a timetable、frost、will、the passive、past simple 等语法术语）、英语专名（SPOTY、Wham!、THE JUNGLE 节目标题）及英语答案正文。英语残留扫描（英语功能词检测）26 项命中均为上述合法情形，**无未译英语说明文字**。
- `.text.md` 与 print 对照：116 条题干经词级匹配全部在 print 文字层中；TO-FILL 4/4 在位；配对题顺序已由 SVG 坐标核实。注：pdftotext 多栏提取会打乱段落顺序，段落级子串比对不适用——以 SVG 层 freeze-diff 与卡片目检为准。

## 已知不阻定稿项（核心继承，填数轮事项）

1. **TO-FILL T1–T4（4/4 在位）**——`.text.md` L45（T1，SPOTY 冠军）、L53（T3，丛林决赛）、L455（T4，第 15 轮赛果）、L563（T2，Strictly 半决赛名单）。填数轮事项。
2. **P1 spill +10.40px**——P1 IN BRIEF 盒，DARTS 条末行「Palace. (p. 5)」溢出盒底（`.text.md` L165–167）。core-en 继承；spill_sweep 与卡片目检双重确认，仅此一处。
3. **Q126 双正确答案**——题干 `.text.md` L959：「The energy bill rises by... A. 26% · B. £443 · C. £100」；A（26%）与 B（£443）均正确，答案行 L1285 标 B。core-en 继承，填数轮修题干。

## 观察（核心继承，不阻定稿，不列为问题）

- **完形填空 Q112–119 键偏斜**：正确答案为 B,B,B,B,B,B,C,C（6×B、2×C、0×A）。core `content8.py` 完形选项位置所致；如需处理，在 core 层打乱正确选项位置。本版不改。

## 方法与范围

- SOP 全文、weekly-git AGENTS.md、本版 WEEKLY-KIT.md、`.text.md` 全文（1,333 行）已通读；事实全部以 2026-12-01/02 新鲜检索核实，未沿用旧报告结论；门禁全部用共享工具独立重跑，未用手写替代；只读校对，未改任何版文件，未 import 本版 `content*.py`。
