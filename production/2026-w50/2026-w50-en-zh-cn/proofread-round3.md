# 独立校对 Round 3 — 2026-w50-en-zh-cn

- 版次：2026-w50，刊期 2026-12-07–2026-12-13，VOL.7；目标语 English，读者母语 Simplified Chinese。
- 校对轮次：round 3，全量重校（非抽查）。校对时间：2026-12-05 06:18–06:25 EST（11:18–11:25 UTC）。
- 校对原因：round 2（2026-12-02 13:28，结论定稿）之后，core-en fix6（P8 Q126 双正确答案修复）于 2026-12-05 04:29–04:31 UTC 重渲染，三产物 SHA 全变，round 2 报告过期。按 SOP §8，定稿仅当一整轮全量校对零问题，故从头再做一整轮。
- SOP：`/home/hatch/workspace/weekly-git/SOP.md`（323 行，规范为准）。
- Scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-zh-cn-round3/`（本轮全部核查输出均在此目录下重跑，非复用 round 2 日志）。

## 结论：定稿

按 SOP §8，一整轮全量校对**零新问题**，即算定稿。本轮：

- fix6 的 Q126 修复在源码、SVG、印刷 PDF、网页 PDF、.text.md **五层全部落地**，旧题干零残留，歧义已消除（K3 **关闭**，见 §二、§九）。
- 150 题逐题重推：与 core 注册表 150/150 对应，级别 150/150 一致；无缺题、无错键（§三）。
- 全部 26 个带星期日期 `date -d` 核实，0 不符（§四）。
- 全部事实用 2026-12-05 新鲜公开来源再核实：无一处与印文矛盾；12 月 2–5 日间新发生的事件（丛林淘汰、Strictly 第 10 周结果等）均未进入印文，不构成矛盾（§五）。
- 8 张卡片逐张目检：无溢出、无重叠、无页脚侵入（§六）。
- 机械门禁全部在本轮 scratch 下重跑：**ALL PASS**（§七）。
- 英语目标语层与简体中文讲解层审计：简体-only 扫描 0 命中，残留标记 0，ABSTRACT 一致（§八）。
- 继承项逐项复核：K1–K6、O1 均与 round 2 记录一致，无变化；新增观察 O2 一项（§九）。

**仍待付印前处理（非定稿阻碍，与 round 2 相同处置）：K1 TO-FILL T1–T4 须在付印前补填并再校对**（core-KIT 既定要求）。新增注意：补填 T3 时须同时修订 P1 正文中已过期的 "but ITV has not confirmed the date" 一句（见 O2）。

## 一、三产物 SHA 核实（与 SYNC-LOG 给定值逐字节一致）

核实对象为 2026-12-05 04:29–04:31 UTC fix6 重渲染的当前产物（`SYNC-LOG.md` 记录一致）：

| 产物 | SHA-256 | 大小 | mtime（UTC） |
|---|---|---|---|
| 印刷 PDF `The-Lucerna-VOL7-en-zh-cn.pdf` | `362ce44b7f5b5c27e873b231dd747f030e98f18a8961f9b95f29faf09c8dbce7` | 17,850,945 B | Dec 5 04:30 |
| 网页 PDF `.web.pdf` | `54202f195cf78f5eb2b41300e447bf146504f3f649fa9b8ab425772bca3bcc66` | 1,975,701 B | Dec 5 04:31 |
| 文本 `2026-w50-en-zh-cn.text.md` | `d20f3b52f79b05dccd90857180c6242244a49de197b5b5e6f6f43d572c808f8b` | 52,190 B（1,333 行，全文已读） | Dec 5 04:31 |

SVG/cards 于 04:29–04:30 重渲染。SYNC-LOG 记录：与重渲染前相比，仅 `p8-test.svg` 变化，P1–P7 字节一致（Q126 只在 P8）。Freeze baseline 本轮重跑：core-en 8/8 SVG 字节一致；core P8 哈希现为 `756ec0cd…`（round 2 为 `9eb46649…`，符合预期——Q126 修复改动了 core P8）。

## 二、fix6 Q126 五层落地核验（本轮独立重跑）

- 新题干 `("B1", "B", "账单上涨443英镑", "The energy bill rises by how much money... A. 26% · B. £443 · C. £100")`（`content8.py:52`）在**源码、SVG P8、印刷 PDF、网页 PDF、.text.md 五层全部存在**；旧题干 `The energy bill rises by...` 在五层**零命中**。
- 歧义已消除："by how much money" 只问金额，A 项 26% 是比率、非金额；C 项 £100 与图表的 £443 矛盾；唯一正确答案 B（£443）。P8 卡片目检确认新题干完整显示（§六）。
- Q83（`content56.py:126`，`The bill rises by... A. £100 · B. £443 · C. £274`）未动，源码与 .text.md 中完好。
- F1–F4（round 1 修复）本轮五层重验：新字符串五层全在，旧字符串五层零命中。F1 的 SVG 核查须做 run-joining：P1 y=1040.05 的两个 `<text>` 节点拼接为 `提示：to vote = 选择；a shortlist = 名单。`（朴素子串查找会因跨节点而失败，属已知核查方法问题，非产物问题）。

## 三、150 题逐题重推

- 150 题答案 vs core 注册表（`hidden_files/w50/scratch-en/registry.json`，150 条）：**150/150 找到，0 缺失，级别 150/150 一致**。唯一"不匹配"为 Q150 开放写作题——注册表键为英文描述，.text.md 键为其中文翻译，合法（与 round 2 相同）。
- EXERCISE+MATCH 行数 = 156（116 + 40；20 道配对题占 40 行）。TO-FILL 4，TO BE FILLED IN 4（即 K1 的 T1–T4）。
- 完形填空 112–119 独立重推：112 Sunday（12 月 13 日为星期日）、113 writes、114 starts、115 has、116 start、117 writes、118 changes、119 watches——均与印出答案键一致。
- 理解题答案逐项对文章重推（抽样列举）：Q20 B（Southeastern +1,100）、Q21 A（Fri, Dec 18）、Q22 C（Dec 25–28 无投递）、Q23 B（Fri, Dec 18）、Q28 D（Dec 18–Dec 24）、Q29 A（Dec 25）、Q30 D（Number 8）、Q31 C（Nov 24）、Q32 D（618 cinemas）、Q33 C（second weekend）、Q46 B（40–34）、Q47 A（85th minute）、Q48 D（8–26）、Q49 C（48 teams）、Q50 A（1966）、Q51 D（5:30 p.m.）、Q64 A（Fri, Dec 11）、Q65 D（£1m）、Q66 B（7–1）、Q67 C（Sat, Dec 12）、Q68 A（two new routines）、Q69 D（three days）、Q82 B（£2,166）、Q83 B（£443）、Q84 C（£100）、Q85 D（80%）、Q86 A（63%）、Q87 D（600 shops）、Q88 A（energy bills rise）、Q89 B（bands A–D in England）、Q90 B（Year 6）、Q91 B（Nov 25）、Q92 B（open for now）、Q93 A（what changed after press time）、Q120 C（128）、Q121 B（Sun, Dec 13）、Q122 C（48）、Q123 B（Sat, Nov 28）、Q124 A（Fri, Dec 18）、Q125 B（Dec 24）、Q126 B（£443）、Q127 D（Nov 25）、Q128 C（Sat, Dec 5）、Q129 A（a student）、Q130 C（Monday, Dec 7）、Q131 C（a dart）、Q132 B（SPOTY）、Q141–144 配对（final→c、shortlist→d、timetable→b、try→a）——全部与印出答案键一致。
- Q149 软歧义（"See you tomorrow!" vs "soon"）未变，属 core KIT 已知非缺陷（K4，见 §九）。

## 四、日期核实（`date -d`，Europe/London）

26 个带星期的日期，**0 不符**。其中 21 个属 2026 年；5 个 1 月日期按语境属 2027 年（刊期为 2026 年 12 月 7–13 日，1 月在其后）：2027-01-01 星期五（北爱假期结束）、2027-01-03 星期日（飞镖决赛）、2027-01-04 星期一（学校开学）、2027-01-05 星期二 / 2027-01-06 星期三（苏格兰）。核查日志：`scratch-en-zh-cn-round3/dates-r3.log`；脚本 `verify_dates.py`。

## 五、事实新鲜核查（2026-12-05 实测，多源）

以下事实全部用 2026-12-05 当日公开来源再核实，与印文一致。来源链接仅列本轮工具输出中逐字可得的 URL；其余按 round 2 惯例注明出版方与核查点，不臆造链接。

- **SPOTY**：12 月 13 日星期日，Salford MediaCity，BBC One + iPlayer 17:45，9 奖中 5 奖公众投票，短名单 12 月 7 日公布；新增 BBC Men's Footballer of the Year，提名 Bellingham / Kane / Mbappé / Rodri / Yamal；投票 11 月 27 日 9:00 截止；Kane 赢得 2026 金球奖。（BBC）
- **Strictly Blackpool 11 月 21 日**：三方并列 39 分——Cach Mercer & Maddie Ingoldsby Jive "Mambo No. 5"（9, 10, 10, 10）、Tabby Stoecker & Mark Karmalita Charleston、John Nellis & Katya Jones Viennese Waltz；新主持 Emma Willis、Josh Widdicombe、Johannes Radebe；半决赛 12 月 12 日星期六 18:30、结果 12 月 13 日星期日；Musicals Week 四分之一决赛 12 月 5 日星期六 19:05、结果 12 月 6 日星期日 19:15；决赛 12 月 19 日；Lacey Turner 大热门（2/5、4/7）领先 Tabby Stoecker（3/1）；半决赛每对跳两支全新舞蹈。（BBC / Strictly 官方）
- **I'm a Celebrity 决赛**：12 月 7 日星期一 21:00–22:40，ITV1/ITVX（节目表、Capital、tvtoday 均一致）。**自 round 2 以来的新情况**：bet365 新闻（约 12 月 3 日更新）称 ITV 现已正式确认决赛日期——印文 "but ITV has not confirmed the date" 在 11 月 30 日付印时为真，现已过期，见 O2。12 月 2–5 日的淘汰（Leomie Anderson 11 月 30 日首位出局；Ade Adepitan 12 月 1 日；Jack Skipper 12 月 2 日；Mariella Frostrup + Claire Sweeney 12 月 3/4 日双淘汰；Joanna Page + AJ Odudu 出局，剩最后五人）均未写入印文，不构成矛盾。
- **票房**（Screen Daily）：Wicked: For Good 第二周末 £7.7m（11 月 28–30 日），累计 £32.1m；Zootropolis 2 £6m（618 家影院），较 2016 年首部 £3.6m 增 67%，全球三日 $497.2m，史上动画片最大开画。
- **Christmas No.1**（Official Charts Company）：第 75 届，计票 12 月 18 日星期五–12 月 24 日星期四 23:59，12 月 25 日圣诞节 BBC Radio 1 13:00–15:00 揭晓，为 2020 年以来首次圣诞节当日揭晓；Olivia Rodrigo "take me home (4 christmas)" 首周 No.8，第 13 首 UK Top 10；Elton John & CMAT "Step Into Christmas"；James Blunt "Another Year" 11 月 27 日；Jamie Miller；Hawkstone Farmers Choir（BGT 冠军，"Let's Raise A Glass"）；Wham! 2023+2024 连冠，Kylie "XMAS" 赢 2025，Wham! 为博彩热门；Sam Fender 翻唱为 John Lewis 广告 "Gloria and Pickles" 之歌。
- **Ofgem 能源上限**（Ofgem 官方新闻稿，11 月 25 日）：+26%，2027 年 1 月 1 日–3 月 31 日，£1,723→£2,166，+£443，约 2,000 万户标准可变 tariff；£100 Household Energy Payment，约 2,000 万户，英格兰 A–D 档；£2.6bn 总成本——本轮新增核实：HM Treasury Budget 2026 及 Hansard（2026-11-30）均确认 £2.6bn（含向 devolved 政府的 Barnett 份额），与印文 "The cost is £2.6 billion" 一致。链接：https://www.moneysavingexpert.com/news/2026/10/council-tax-100-energy-support-payment/ ；https://hansard.parliament.uk/commons/2026-11-30/debates/2611305000032/BankWindfallTaxation 。Nesta：中位冬季账单涨 £274，£100 补贴后仍缺 £174。
- **课程改革**（gov.uk + BBC）：DfE 11 月 28 日宣布，Lucy Powell 11 月 30 日星期一议会公布；小学每日阅读乐趣时间、中学定期阅读时间；Year 8 法定阅读检查；2035 年前阅读差距减半；80% 达标目标（2026 年为 75%）；81% 非弱势 vs 63% 弱势（差距 18 个百分点）；£650,000 National Year of Reading → National Reading Movement；阅读乐趣 2026 年为 2021 年以来首次上升；小学末 oracy 评估（Year 6 教师评估）。本轮新增核实：公民课小学起必修、数字/媒体/金融素养贯穿课程、新职业 GCSE（机器人、AI、农业等）自 2029 年 9 月起引入、Progress 8 改制——均与印文一致。链接：https://www.ukfactcheck.com/article/619/powell-unveils-vocational-gcses-in-robotics-and-ai-as-tories-say-standards-will-fall
- **Poundland**（BBC）：11 月 25 日星期三进入 administration，AlixPartners（Kennedy、Imison、Wall），英爱约 600 店、10,000–11,000 岗位有风险，店铺照常营业，业主 Gordon Brothers（2025 年 6 月 £1 收购）。
- **Nations Championship 决赛**（ESPN / AP / BBC）：法国 40–34 南非，11 月 29 日星期日，Twickenham，半场 20–3，Attissogbe 第 85 分钟制胜 try（uncontested scrum，Dupont 参与），双方各 4 个 try，法国升世界第一，观众 64,017。
- **2035 女足世界杯**（thefa.com，11 月 23 日）：FIFA 特别大会一致通过（acclamation）、唯一申办、"All Together"、48 队、104 场、19 座拟用球场 + 3 座 = 22 座、16 城市、FIFA 评分 4.3/5、英国自 1966 年以来首届世界杯。印文 "19 to 22 stadiums in 16 cities" 逐字准确。
- **Bake Off**（BBC）：Moyin Odeniran，22 岁，Loughton, Essex，第 17 季，决赛 11 月 24 日星期二，击败 Tom Whittaker 与 Mo Mahir；柑橘庆典蛋糕、九个 crème brûlée 甜甜圈、英国风光 showstopper；KCL 政治经济专业，以一等学位毕业。
- **飞镖**（PDC）：2026 年 12 月 11 日–2027 年 1 月 3 日，首次用 Great Hall，128 人，£5m 奖金、冠军 £1m；Littler 2026 年决赛 7–1 胜 van Veen（2026 年 1 月 3 日）；抽签 11 月 30 日星期一（首轮对手 Christian Kist）；12 月 24/25/26/31 日无比赛。
- **Royal Mail**（官方 PDF）：2nd Class 12 月 18 日星期五、Tracked 48 12 月 19 日星期六、1st Class/Tracked 24 12 月 21 日星期一、Special Delivery Guaranteed 12 月 23 日星期三；12 月 25、26、28 日无收寄/投递（12 月 27 日为星期日，本就无服务）——印文 "Dec 25 to Dec 28" 准确。
- **铁路**（DfT 11 月 30 日；Chiltern 新闻稿 11 月 17 日）：12 月 13 日星期日起每周 700,000+ 座位、2,000+ 班次；Southeastern 每周 +1,100；Northern 约 70 班（多为周日），曼彻斯特/利物浦/谢菲尔德 16,000+ 座位；Chiltern 约 60,000/周（工作日 10,000+、周六 5,000+、周日 3,500+，工作日新增 25 班，伦敦–伯明翰每小时两班）。
- **Matchweek 15**（premierleague.com）：全部 10 场开球时间逐字准确——12 月 12 日星期六：Fulham–Brentford、Ipswich–Newcastle、Liverpool–Leeds 15:00、Man City–Chelsea 17:30；12 月 13 日星期日：Arsenal–Bournemouth、Brighton–Everton、Sunderland–Forest 14:00、Coventry–Villa 16:30、Palace–Man Utd 19:00；12 月 14 日星期一：Hull–Spurs 20:00。
- **Josh Kerr**：3:42.66，2026 年 7 月 18 日伦敦 Diamond League，打破 El Guerrouj 3:43.13（保持 27 年）。（World Athletics）
- **Matt Weston**：Milano Cortina 2026 冬奥双金（男子 skeleton + 首届混合团体，与 Tabitha Stoecker）。
- **Rory McIlroy**：2026 年 Masters 冠军（2026 年 4 月 12 日），连续第二年，领先 Scheffler 一杆，12-under 276。
- **Amy Hunt**：Birmingham 2026 欧锦赛四金（100m、200m、4x100m、混合 4x100m），史上首位单届欧锦赛四金选手。
- **学校假期**：英格兰/威尔士多数学校 12 月 18 日星期五放假、2027 年 1 月 4 日星期一返校；北爱假期 12 月 21 日–1 月 1 日；苏格兰 1 月 5 日星期二或 1 月 6 日星期三返校（格拉斯哥 1 月 5 日、爱丁堡 1 月 6 日）——与印文逐字一致，印文自带 "Check your own school — the dates change from place to place" 的提醒亦准确。链接：https://www.dayoutwiththekids.co.uk/hub/parenting/uk-school-holidays
- **Met Office 天气**：11 月末冷雪、12 月初温和潮湿多风、气温高于均值数度、西风强降雨、苏格兰高山外极不可能下雪、月中高压或带来夜霜与雾、白圣诞定义为圣诞节当日见一片雪花飘落、"too early to say"——与 core KIT 记录一致，未发现矛盾来源；天气为预报性陈述，按 KIT 来源处理。

## 六、8 版逐版看图（cards P1–P8 全 viewed）

- **P1**：干净。F1 单行在位（`提示：to vote = 选择；a shortlist = 名单。`）。K2 溢出仍在原位：IN BRIEF 框内 "Palace. (p. 5)" 一行超出米色框底约 10px，可读、无重叠（见 §九 K2）。T1、T3 盒在位。页脚 "第1版／共8版"。
- **P2**：干净。Q17 空格换行为已知排版模式（`→` 后换行填空），非缺陷。页脚 "第2版／共8版"。
- **P3**：干净。Q42/Q44 空格换行为已知模式。图片+图注干净。页脚 "第3版／共8版"。
- **P4**：干净。T4 盒在位；MATCHWEEK 15 侧栏时间与正文一致。Q60–63 空格换行为已知模式。页脚 "第4版／共8版"。
- **P5**：干净。T2 盒在位。图片+图注干净。Q79 空格换行为已知模式。页脚 "第5版／共8版"。
- **P6**：干净。F2 单行在位（`提示：账单只是一个数字——直到要付它。`）。图表、练习账单、三数框均干净。页脚 "第6版／共8版"。
- **P7**：干净。F3 金句行单行在位（`金句（原句）——学会它们，你也能这样写。`）；F4 读者来信段无行首标点、无溢出；Johnson 画像+图注干净。Q101 空格换行为已知模式。页脚 "第7版／共8版"。
- **P8**：干净。**Q126 新题干完整显示**：`The energy bill rises by how much money... A. 26% · B. £443 · C. £100`。答案附录四栏均在页脚之上结束，无侵入。Q133/Q136 空格换行为已知模式。页脚 "第8版／共8版"。

8 版均无溢出、无重叠、无页脚侵入。

## 七、机械门禁独立重跑（全部在本轮 scratch 下重跑）

| 门禁 | 本轮结果 |
|---|---|
| `gates_post.py zh-cn` | **OVERALL: ALL PASS**（run_log_clean HEAD=0 FLOW=0 BOXTITLE=0，TOTAL 150；p8_extract noted=101/150；p8_compare EXTRA_ONLY keydiff=[150]；freeze_repro 8/8；print/web 文字层 8/8 页 posdiff=0 msdiff=0；pdftotext 48,195 B 一致；P8 答案区最小字号 11.25pt（中位 11.25pt，425 spans，达 SOP §1.1 目标）；P8 级别 chips core=edition {A2:6, B1:12, B2:4}；§1.1 SVG 审计 off-palette={}、无 gold、0 stroked rects、VOL.7=11=core、paper_fills=8、footer_dot=0）。日志 `gates/gates-all-r3.log` |
| `freeze.py baseline`（core-en） | 8/8 SVG 字节一致；core P8 哈希现为 `756ec0cd…`（round 2 为 `9eb46649…`，Q126 修复所致，符合预期） |
| `freeze.py diff` core→edition | 与 round 2 **逐字节一致**：新增 CJK 1,738、新增 Latin 182（`--strict-cjk` rc=1 为 core-vs-edition 的预期返回值） |
| `occlusion_audit.py` | 自测通过（6 类 planted 缺陷全触发、干净对照静默）；**0 flags**；core 0；NEW vs core 0；JSON 与 round 2 一致 |
| `boxtitle_check.py` | 20 标题、234 正文行，**0 DEFECT、0 OBSERVE、0 marginal** |
| `spill_sweep.py` | **1 SPILL**——即已知继承项 K2（P1 +10.40px，`Palace. (p. 5)`），152 OBSERVE |
| `orphan_scan.py` | 24 个行首 "—" 项，**与 round 2 逐字节一致**；0 个 "。" 孤儿（rc=1 为该工具"发现孤儿"的退出码，与 round 2 相同） |
| `sweep_one.py zh-cn` | **0 flags**（right>1890 或 y>2690），JSON 与 round 2 一致 |
| p8 extract/compare | JSON 与 round 2 一致；P8 token 数现为 1703（round 2 为 1700，+3 为 Q126 新题干所致） |

## 八、英语目标语层与简体中文讲解层审计

- ABSTRACT.txt（314 B）："读2026年12月7日至13日的真实英语新闻学英语：SPOTY年度体坛人物评选、《舞动奇迹》半决赛、丛林决赛、飞镖世锦赛、圣诞冠军单曲之争、冬季能源账单。The Lucerna英语周报VOL.7，A2–B2分级，150道练习，简体中文讲解，边读新闻边学英语。"——与本版内容一致。
- 简体-only 扫描：繁体独用字在 .text.md 与全部 SVG 中 **0 命中**。
- 残留扫描：TODO / FIXME / Lorem / XXX / TBD **0 命中**；"VOL.6" 出现 1 次，为 P7 Readers' Corner 的合法行（"VOL.6承诺自VOL.7起刊登读者来信"），非残留；正文无 SOP / insert.py / cover.json 引用。
- 家具：`译注｜` 11 处，`提示：` 12 处；8 张卡片页脚 "第n版／共8版" 目检全部在位。
- Freeze-diff 身份：新增 CJK 全部为讲解层（家具、译注、提示、练习说明、答案注释），题干、文章、答案键的英文原文零删改（与 round 2 分类结论一致）。

## 九、已知继承项逐项复核

- **K1 TO-FILL T1–T4（4/4 仍在位，付印前补填 + 再校对，core-KIT 既定要求）**：T1 SPOTY 短名单+获奖者（P1）、T2 Strictly 半决赛名单（P5）、T3 丛林决赛日期+获奖者（P1）、T4 Matchweek 15 赛果（P4）。截至 12 月 5 日，全部结果仍在未来（SPOTY 12 月 7/13 日、Strictly 名单 12 月 6 日、丛林决赛 12 月 7 日、Matchweek 15 12 月 12–14 日），补填机制仍然有效。
- **K2 P1 溢出 +10.40px（`Palace. (p. 5)`）**：仍在原位，core 继承项，可读无重叠，非本版可改，不阻定稿。
- **K3 Q126 双正确答案：已关闭。** fix6 新题干 "by how much money" 只容 B（£443）为正确答案，五层落地、旧题干零残留（§二）。本轮结论：**K3 关闭**。
- **K4 Q149 软歧义**（"See you tomorrow!" vs "soon"）：未变，core KIT O5 已知非缺陷。
- **K5 P8 答案流 2571/2560**（超流限 11px；core 2493）：观察项，未变；无页脚侵入（occlusion 0 flags；末行答案基线约 2558.8，距页脚约 65px）。
- **K6 刊头 "·" 分隔符**（"英语周报 · VOL.7 · …"）：core 家具，未变。
- **O1 P2 THE CALENDAR "·" 分隔符**：core 原文，未变。
- **O2（本轮新增观察，非缺陷）**：P1 正文句 "but ITV has not confirmed the date"——11 月 30 日付印时为真；约 12 月 3 日起 ITV 已正式确认丛林决赛日期（bet365 新闻），该句现已过期。**处置**：不改当前产物（付印前 T3 补填本就要重写该盒）；补填 T3 时须同时把该句改为已确认的表述，并再校对。属 K1 补填步骤的一部分，不单独成问题。

## 十、问题清单

- **新问题：0。**
- 继承项：K1（付印前补填 T1–T4 + 再校对；补填 T3 时同步修订 O2 句式）；K2、K4、K5、K6、O1 为 core 继承项/已知项，非本版可改，不阻定稿；K3 已关闭。
- 观察项：O2（见 §九）。

## 附：核查输出位置

- 本报告：`production/2026-w50/2026-w50-en-zh-cn/proofread-round3.md`
- Round 3 scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-zh-cn-round3/`（`gates/` 下 `gates-all-r3.log`、`freeze-baseline-r3.log`、`freeze-diff-r3.json/.log`、`occlusion-r3.json/.log`、`boxtitle-r3.log`、`spill-r3.log`、`orphan-r3.json/.log`、`sweep-r3.log`、`sweep-zh-cn.json`、`p8-extract-zh-cn.json`、`p8-compare-zh-cn.json`、`gates-zh-cn.json`；`verify_r3.py`、`verify-r3.json`；`verify_dates.py`、`dates-r3.log`；`build-zh-cn.log` 为 fix6 渲染日志副本）
- 旧报告：`proofread-round2.md`（2026-12-02 13:28，定稿，已过期——fix6 重渲染后 SHA 全变）、`proofread-round1.md`。
- SYNC-LOG：`production/2026-w50/2026-w50-en-zh-cn/SYNC-LOG.md`（fix6 渲染 2026-12-05 04:29–04:31 UTC）。
