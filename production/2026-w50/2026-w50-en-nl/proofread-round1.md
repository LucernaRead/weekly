# Round 1 独立校对报告 — 2026-w50-en-nl（VOL.7，刊期 2026-12-07–2026-12-13）

**结论：定稿（阻塞问题 0 个）**

校对员：round-1 独立校对（新派、怀疑视角）。校对范围：print/web PDF、`.text.md`、KIT、8 张卡片、core-en 对照；150 题逐题独立重推（不抄 P8 答案），全部日期 `date -d` 核实，事实逐项以 2026-12-01 公开来源新鲜核实，机械门禁全部独立重跑。工作目录 `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-nl-round1/`（门禁输出均带 `r1-` 前缀）。

## 已知项（不阻定稿，填数轮处理）

### 已知-1：TO-FILL T1–T4（4 处，按设计未填）
- 位置：P1（SPOTY 冠军）、P3（Strictly 半决赛名单）、P7（丛林决赛日期）、P8 相关题。
- 证据：`.text.md` 与 PDF 文字层中 TO-FILL 均为 4 处，"TO BE FILLED IN" 4 处，一致。结果产生日为 12-06/07/12–14，填数轮事项。
- 修法：填数轮按实际结果填入，勿编造。

### 已知-2：P1 spill `Palace. (p. 5)` +10.40px
- 位置：P1 IN BRIEF 框，末行超出框底 10.40px。
- 证据：`spill_sweep.py` 本版 1 处 SPILL；core-en 同法重跑复现完全相同的 1 处 SPILL（+10.40px），属 core-en 继承项。卡片目视：该行与下方 LIGHTNING QUIZ 带无碰撞，阅读无碍。
- 修法：填数轮随 core-en 一并处理。

### 已知-3：Q126 双正确答案（core-en 继承缺陷）
- 位置：P8 B Q126："The energy bill rises by… A. 26% · B. £443 · C. £100"。
- 证据：独立重推：Ofgem 公布 2027-01-01 起典型账单 £1,723 → £2,166，涨幅 +26% 且 +£443，二者皆对。A、B 均正确。已列入 en 核心填数轮清单，本版只记录。
- 修法：填数轮由 core-en 统一修（改题干或选项），本版随 core 改。

## 观察（1 项，不阻定稿，供协调员确认是否为 W50 全周设计）

### 观察-1：P7 Readers' Corner 英文段落未载入，标题无荷兰语注；与 W49 双语格式不同，但为 W50 全周一致做法
- 位置：P7 READERS' CORNER 段、AN EXAMPLE LETTER 说明、P1–P8 各栏目标题。
- 证据：
  - core-en P7 有英文段 "VOL.6 promised real letters from VOL.7. No letters arrived by press time. … will appear here from VOL.8." 及英文说明 "This letter is written by the editor, only to show the shape. …"。本版 `.text.md`、print PDF 文字层（grep "promised real letters" 0 命中）均只有荷兰语译文（"VOL.6 beloofde echte brieven vanaf VOL.7. …" / "Deze brief is door de redactie geschreven, …"），英文正文缺失。
  - freeze diff P7 `removed_strings` 逐行证实：上述英文段落及 "Golden sentences (the paper's own words) —" 等英文说明被荷兰语替换，无英文保留。
  - 标题亦然：W49 为双语标题（"IN BRIEF　Kort nieuws"、"THE TOOLBOX　Gereedschap"、"READERS' CORNER　Brieven"）；W50 本版标题仅英文（"IN BRIEF"、"THE TOOLBOX"、"READERS' CORNER"），无荷兰语注。
  - 非本版独有：同法抽查 2026-w50-en-de、2026-w50-en-fr，P7 格式完全一致（德语/法语独占段落、标题无读者语注）。属 W50 全周生产格式，非 en-nl 单版错误。
  - 内容正确性不受影响：荷兰语译文准确完整，VOL.6→VOL.7→VOL.8 承诺链连续正确（VOL.6 承诺 VOL.7 起登真信；VOL.7 称截止时无来信，承诺顺延至 VOL.8；与 W49 VOL.6 的 "Real letters … will appear here from VOL.7" 衔接无误，SOP §10 连续性通过）；英文例信正文（"Dear Lucerna, I read the darts story…"）完整保留。
- 修法：不由本版 round-1 定夺。请协调员确认：若 W50 全周设计即为"栏目标题仅英文、社内说明仅读者语"，则本项关闭；若要求恢复 W49 双语格式，则须全周统一改，不只改本版。SOP 全文未见强制双语标题或英文社内说明的条款，故不列为阻塞问题。

## 事实核实（2026-12-01 新鲜公开来源，全部通过）

- 橄榄球 Nations Championship 决赛周：法国 40–34 南非（11-29 周日，Twickenham；Attissogbe 80+5 分钟制胜，法国 13 人应战；半场 20–3；南非曾 34–33 反超）；周五意大利 23–21 斐济、爱尔兰 38–14 澳大利亚；周六威尔士 40–10 日本、英格兰 8–26 新西兰；周日阿根廷 34–26 苏格兰。（Sky Sports / AFP / rugby.com.au 等）
- WWC 2035：FIFA 11-23 周一特别大会 acclamation 通过，英国唯一申办方；48 队、104 场；19 座拟用球场（英格兰 14、苏格兰 2、威尔士 2、北爱 1），上届英国办世界杯为 1966 年；FIFA 评分 4.3/5。（thefa.com 等）
- SPOTY：12-13 周日 17:45，BBC One + iPlayer，Salford；短名单 12-07 周一公布；9 奖中 5 项公众投票；新增 BBC 年度男足奖（Bellingham、Kane、Mbappé、Rodri、Yamal）；投票 11-27 周五 9:00 截止。
- Kane 获 2026 金球奖，25 年来首位英格兰人（上次 Owen 2001）；Josh Kerr 一英里世界纪录 3:42.66（伦敦，2026-07）+ 英联邦运动会一英里金牌；Matt Weston 冬奥钢架雪车单人+混合团体双金（米兰-科尔蒂纳 2026）；Amy Hunt 伯明翰 2026 欧锦赛四金（100m、200m、女 4×100m、混合 4×100m）；McIlroy 大师赛两连冠、一杆胜 Scheffler。
- Strictly 2026：主持 Emma Willis、Josh Widdicombe、Johannes Radebe（三人首次）；半决赛 12-12 周六、结果 12-13 周日；音乐剧周 12-05 周六、结果 12-06 周日；Blackpool 11-21 周六 Tower Ballroom、8 对；榜首并列 39/40 三对；Lacey Turner 夺冠热门 4/6；决赛 12-19 周六。
- 飞镖 2027 世锦赛：12-11 至 01-03，Alexandra Palace，首次进 Great Hall（19 年后离开 West Hall）；128 人；£5m 奖金池、冠军 £1m；Littler 卫冕（2026 决赛 7–1 胜 van Veen，2025 决赛 7–3 胜 van Gerwen）；12-24/25/26/31 休赛；PDC 确认每场容量超 5,000 人、共 36 场、18 万张票——"more than 5,000 fans in every session" 属实。
- 圣诞冠军单曲 2026：第 75 届；计分周 12-18 周五至 12-24 周四 23:59；12-25 圣诞日 BBC Radio 1 13:00–15:00 揭晓（2020 年以来首次圣诞日揭晓）；Rodrigo "take me home (4 christmas)" 首登第 8 位、其第 13 首 UK Top 10；Elton John & CMAT "Step Into Christmas"；Sam Fender 翻唱 Stones "You Can't Always Get What You Want" 为 John Lewis 广告曲；Jamie Miller 为竞争者；Hawkstone Farmers Choir（新科 Britain's Got Talent 冠军）第二热门；Wham! "Last Christmas" 2023、2024 年冠军、博彩热门；Kylie "XMAS" 获 2025 年冠军。
- Rodrigo 发行日：单曲 11-05 17:00 PT（= 11-06 01:00 GMT）发行，Universal Music Canada 标注 11-06；本题 "(release) her single on November 6" 对英国读者成立，不列问题。
- Wicked: For Good / Zootropolis 2：Wicked 次周末 £7.7m、累计 £32.1m，11-21 上映；Zootropolis 2 £6m、618 家影院、较首部 2016 年开画 £3.6m 涨 67%；全球三日 $497.2m，影史动画开画纪录；首部 2016 年全球超 $10 亿、奥斯卡最佳动画长片；Ke Huy Quan 配音 Gary De'Snake。
- Bake Off 第 17 季：Moyin Odeniran（22 岁，Loughton，Essex，King's College London 政治经济学生）11-24 周二 Channel 4 决赛夺冠，胜 Tom Whittaker、Mo Mahir；决赛题：柑橘庆典蛋糕、9 个焦糖布丁甜甜圈、致敬英国标志性风景的 showstopper；拍摄期间获学位一等。
- 火车：DfT 11-30 公布，新时刻表 12-13 周日起；每周 2,000+ 班次、70 万+ 座位（公营运营商）；Southeastern 约 1,100 班次/周；Northern 约 70 班次/周（多为周日）、16,000+ 座位、曼彻斯特/利物浦/谢菲尔德；Chiltern 141 班次/周、59,481 座位（≈60,000）、伦敦–西米德兰兹每小时两班；时刻表每年两改（5 月/12 月）。
- Royal Mail 圣诞最后寄出日：二等 12-18 周五；Tracked 48 12-19 周六；一等 + Tracked 24 12-21 周一；Special Delivery Guaranteed 12-23 周三；"12-25–28 无收派"与 12-25 周五圣诞、12-26 周六节礼日、12-27 周日、12-28 周一补假一致。
- Ofgem 限价：11-25 周三公布，2027-01-01 起典型双燃料直接扣款账单 £1,723 → £2,166（+26%、+£443、≈+£37/月）；2023 年春以来最高；约 2,000 万户标准可变 tariff；£100 Household Energy Payment（英格兰 Council Tax A–D 档，经地方议会，2027-01 起；苏格兰/威尔士/北爱类似安排），总成本 £2.6bn（财相 Healey 预算演讲原话）；Nesta：A–D 档家庭冬季账单中位数较去年冬涨 £274（计入 £100 后仍有 £174 缺口）。
- Poundland：11-25 周三进入破产管理，AlixPartners（Clare Kennedy、Daniel Imison、Kevin Wall）接管；英国+爱尔兰约 600 店；约 11,000 岗位受影响（本版 "10,000+ jobs at risk" 在各源 10,500–12,000 区间内，成立）。
- John Lewis 2026 圣诞广告 "Gloria and Pickles"（第 20 届）：Kristin Scott Thomas 饰 Gloria、Paul Whitehouse 配音 Pickles；Sam Fender 翻唱 Rolling Stones "You Can't Always Get What You Want" 为配乐；11-03 上线。
- 学校圣诞假：英格兰/威尔士多数 12-18 周五放假、2027-01-04 周一返校；苏格兰 Glasgow 01-05 周二、Edinburgh 01-06 周三返校；北爱 12-21 至 01-01。
- 课纲改革：DfE 11-28/29 公布、11-30 周一提交议会（教育大臣 Lucy Powell）；十余年来最大改革；小学每日阅读乐趣时间、中学定期阅读时间；Year 8 法定阅读检查；2035 年前阅读差距减半；达标率目标 ≥80%（2026 年 75%；非弱势 81% vs 弱势 63%，差 18 点）；公民课小学起法定（含"disagree agreeably"，Geoff Barton 原话，已核实）、小学末 oracy 评估（Year 6 教师评估）；新职业 GCSE（机器人、AI、农业等）2029 年起；National Year of Reading 转永久 National Reading Movement，追加 £650,000；2026 年阅读乐趣率五年首升。
- I'm a Celebrity 2026：决赛列于 12-07 周一 21:00 ITV1，ITV 未确认——与本版 T3 的"未确认"表述一致，属实。
- James Blunt "Another Year"：11-27 周五发行，MSF 慈善单曲，伦敦酒吧星光视频（Celebrity Traitors 同伴出镜）。
- White Christmas 定义：Met Office 官方定义——12 月 25 日 24 小时内观测到一片雪花飘落即算，属实。
- 日期：`date -d`（Europe/London）核实 2026-12-07 周一、12-13 周日、12-12 周六、12-06 周日、12-11 周五、12-18 周五、12-21 周一、12-23 周三、12-25 周五、12-28 周一、2027-01-04 周一、01-05 周二、01-06 周三、11-25 周三、11-27 周五、11-29 周日、11-30 周一、11-24 周二、11-23 周一、11-21 周六、11-28 周六、12-14 周一、2027-01-03 周日、11-06 周五、11-05 周四，全部正确。
- 练习内审：题号 1–150 连续；每页题数 10/17/18/18/18/18/12/39，合计 150；P8 分区 A 112–119、B 120–128、C 129–132、D 133–136、E 137–140、F 141–144、G 145–149、H 150，共 39；配对题（P2 D、P3 C、P4 C、P5 C、P8 F）映射全对；完形 112–119、drills 100–107、error clinic 108–111 全对；对话 145–149 全对（145 圣诞、146 周一、147 周五、148 邮票、149 明天）；练习账单数学 £80+£63=£143/月、×12=£1,716/年、26% ≈ +£37/月 → £180；图表数与正文一致（£2,166、+26%、£443、£100、75%→80%、81% vs 63%、600 店）；模范作文 97 词（KIT 称 80–100 词，符）；P7 八句金句逐句核对本期正文原文及页码归属，全对；交叉引用全对（P1→p.5 舞者、P2→p.5 飞镖/p.1 投票、P4→p.5 飞镖、IN THIS ISSUE 页码、P8 H→VOL.8 p.7 Readers' Corner、P7 NEXT WEEK 日期：Strictly 决赛 12-19 周六、计分周 12-18 周五、学校 12-18 周五放假）；荷兰语讲解层抽查无误（"rooster c"、"hosten c"、"would+ ww"、"kansarme leerlingen"、"bewindvoering"、"het perfecte bezoek" 等）。

## 机械门禁（全部独立重跑，输出见 scratch 目录 `r1-` 前缀文件）

| 门禁 | 结果 |
|---|---|
| freeze baseline（core 自复现） | 8/8 SVG 逐字节一致（`r1-freeze-baseline.log`） |
| freeze diff（core vs 本版） | 新增 CJK 共 9，全为 U+3000（P1 2 个、其余每页 1 个，家具分隔符，非新增中文文本）；新增 Latin 273，全为荷兰语讲解层（已逐条查验）；removed_strings 非空——P7 的英文社内段落被荷兰语替换（见观察-1），其余移除均为英文家具被荷兰语替换，属预期 |
| p8 extract（本版 P8） | noted set 74/150（`r1-p8-extract-nl.json`） |
| p8 compare（core vs 本版） | CLEAN，missing=[]，extra=0，keydiff=[150]（Q150 key 翻译，合法）（`r1-p8-compare-nl.json`） |
| occlusion audit（真实审计，带 `--core`） | 0 flags，core 0，NEW vs core 0（`r1-occlusion-nl.json`）。注：前任的 occlusion 用了 `--selftest`（该 flag 在审计前短路，什么都没审），其 "0 flags" 不是真实审计；本次为首次真实审计 |
| boxtitle_check | 0 DEFECT，0 OBSERVE，0 marginal（20 标题，193 正文行）（`r1-boxtitle-nl.log`） |
| spill_sweep | 本版 1 SPILL（P1，已知-2）；core-en 同法复现相同 1 处（`r1-spill-nl.log` / `r1-spill-core.log`） |
| print/web 文字层 | `pdftotext` 各 48,354 B，`cmp` 逐字节一致，均为 8 页（`r1-print.txt` / `r1-web.txt`） |
| P8 最小字号 | PyMuPDF 实测 P8 287 spans，最小 11.25pt，中位 15.0pt，0 spans < 11.25pt，达 SOP §1.1 目标 11.25pt（`r1-p8-font.log`） |
| .text.md ↔ PDF 文字层 | 504 行内容行核对，仅 1 处"未命中"为假阳性：P1 kicker "ENGELS WEEKBLAD · VOL.7 · SPOTY · STRICTLY · THE JUNGLE" 在 PDF 中以字母间隔形式存在，print/web 均有，core-en 同样；答案附录 150 题号齐全，抽查 key（2. Salford、16. More trains…、42. Olivia Rodrigo released…、126. B +£443）均在 P8 文本中；TO-FILL 4 处 md 与 PDF 一致 |

## 卡片目视（8 张全看）

P1–P8：无溢出、重叠、页脚侵入、截字。P1 IN BRIEF "Palace. (p. 5)" 行位于框缘（已知 spill，阅读无碍，与下方 LIGHTNING QUIZ 带无碰撞）。P2 SAY IT 条注位置正常。P3 Q32 选项 A "618 films" 为有效干扰项（films vs cinemas）。P6 Q82 选项 B £1,716 为练习账单数，故意干扰项。P8 答案附录清晰，150 题齐全。目视无缺陷。

## 未做事项（按任务红线）

未改版文件、未 commit、未 push、未跑 `lint --write`、未取渲染锁、未直接 import 本版 `content*.py`。无须渲染的门禁缺口：无。
