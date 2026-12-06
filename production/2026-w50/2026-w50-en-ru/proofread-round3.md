# 校对报告 Round 3 — 2026-w50-en-ru（定稿）

- 版：`2026-w50-en-ru`（目标语 English，读者母语 Russian；VOL.7；刊期 2026-12-07–2026-12-13）
- 校对日期：2026-12-05（UTC 11:00–12:30 左右）
- 校对员：独立重校（round 3），只校对、不改源码、不重渲染、不 commit、不 push
- 报告路径：`production/2026-w50/2026-w50-en-ru/proofread-round3.md`

## 结论：定稿 ✅

**本轮全量校对零问题：0 个硬缺陷，0 个次要问题。** 按 SOP §8，本版可以定稿。

## 为什么需要 round 3

- Round 2（2026-12-01 20:13）结论是定稿，但之后重渲染过（2026-12-05 04:40–04:42 UTC），三产物 SHA 全变，旧报告过期。
- 重渲染原因：core-en fix6（F1）——P8 Q126 题干双正确答案，旧题干 `The energy bill rises by...`（选项 26% / £443 / £100）中 26% 与 £443 都对；新题干 `The energy bill rises by how much money...`，只剩 £443 一个正确答案（见 SYNC-LOG.md）。
- 本轮核实：与 round 2 文本层逐字节比对，**唯一内容变化就是 Q126 题干**（print/web 各 1 处，行 812–813）。其余全部内容与 round 2 一致。

## 本轮校对的三产物（SHA、mtime 已核实）

| 产物 | SHA-256 | 大小 | mtime (UTC) |
|---|---|---|---|
| 印刷 PDF `The-Lucerna-VOL7-en-ru.pdf` | `6e6b6a5a8a10101a3d8aa7c59cfc3e73a4b0de7b47a52981cbf4723fedc7cb8e` | 17,131,196 B | 2026-12-05 04:40:56 |
| 网页 PDF `The-Lucerna-VOL7-en-ru.web.pdf` | `c2d4c5a633247bd1b276e7e6cc82d94163fe303a15c0b7ad6d161c8e92f4f18e` | 1,836,942 B | 2026-12-05 04:42:06 |
| 正文 `2026-w50-en-ru.text.md` | `43b622b9ee10f0fa21a11305ee28ee9e10c1b295568a27a5c0f717302192b979` | 59,418 B，1,333 行 | 2026-12-05 04:42:10 |

- 印刷与网页文本层逐字节相同（raw 各 52,045 B，`cmp` 一致）；8 页文字层全部相同。
- 卡片 p1–p8 均为 2026-12-05 04:39–04:40 重渲染。

## 问题清单

**无问题。**（硬缺陷 0，次要问题 0。）

## 已执行的检查

### 1. 机械门禁（独立重跑，全部通过；与 round 2 数值完全一致）

驱动脚本：`hidden_files/w50/scratch-en-ru-round3/gates_round3.sh`，日志 `logs/gates-round3-driver.log`。

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline` | 8/8 SVG 逐字节一致；core SVG 未被改动 |
| `freeze.py diff` core-en → en-ru | p1 +130/−19，p2 +157/−28，p3 +110/−23，p4 +111/−24，p5 +102/−24，p6 +108/−23，p7 +284/−46，p8 +375/−75；新增 CJK 9 个（全为 U+3000 分隔符，每页 1 个）；新增拉丁字符串 155 个——全部是俄语讲解层；无英文正文被删改 |
| `p8.py compare` | EXTRA_ONLY，missing=[]，extra=[41, 77]（已裁定接受），keydiff=[150]（Q150 开放写作题，key 面向读者语——合理） |
| `p8.py extract` | 标注题 76/150（与 round 2 / fix1 相同集合） |
| `occlusion_audit.py` | 自测通过（6 类 planted 缺陷全触发，干净对照全静默）；本版 0 标记，core 0 标记，NEW vs core 0 |
| `boxtitle_check.py` | 20 个标题，351 行正文，0 DEFECT，0 OBSERVE，0 边缘 |
| `spill_sweep.py` | 本版 1 SPILL——P1 `Palace. (p. 5)` +10.4px（box 底 2290.0，文字 y=2300.4），181 OBSERVE；core-en 完全相同的 1 SPILL——core 继承的已知非缺陷，在待填清单上，不阻塞定稿 |
| P8 答案区最小字号（`p8_fontsize.py`，与 `tools/gates.py` 同 y0=1328 公式） | 最小 11.25pt，中位 11.25pt，304 个 span——通过（≥9.75pt 下限，达到 11.25pt 目标） |
| 印刷/网页文字层 | 8/8 页相同 |

### 2. 150 题逐题独立重推

全文 1,333 行通读；150 题全部从题干独立重推，与 registry 的 key 全部一致，包括全部 5 组配对题（P2 24–27 c/a/b/d；P3 38–41 b/d/a/c；P4 56–59 b/d/c/a；P5 74–77 c/b/d/a；P8 141–144 c/d/b/a）、完形填空 112–119、对话 145–149。

- **Q126（本次唯一改动）**：新题干 `The energy bill rises by how much money... A. 26% · B. £443 · C. £100`，key B（£443）是唯一金钱答案；26% 是百分比，£100 是补贴。旧双正确答案缺陷已消除。卡片 P8 上新题干可见；答案区 `126. B (счёт: +£443)` 在印刷/网页文字层一致。
- **Q83 未动且仍正确**：`The bill rises by... A. £100 · B. £443 · C. £274`，key B——三个选项全是金额，只有 £443 是涨幅，无歧义。
- 附录编号 1–150 连续；fix1 的全部修复仍在位：`.text.md` Q31 `Мойин выиграл`、Q38 `Чарт b`、Q148 `stamps = марки`、P2 注释 `расписание поездов`；印刷文字层 0 次出现 `английскомWEEK`、`АНГЛИЙСКИЙТЕКСТ`、`Диаграмма`；`письма` 出现 3 次，全部合理（"настоящие письма"×2、"см. блок письма"）。
- TO-FILL T1–T4 全部在位（4/4，已标注，非缺陷：SPOTY 名单/得主、Strictly 半决赛名单、丛林决赛日期/得主、Matchweek 15 赛果）。
- 算术复核：P6 练习账单 80+63=143，×12=1,716，26% ≈ £37 → £180；P2 700,000/7=100,000/天；P3 6.0/3.6=1.667 → 67%；P6 £443/£1,723=25.7% ≈ 26%；P8 范文 97 词（目标 80–100，程序计数）。
- 交叉引用：P1 IN THIS ISSUE 标题/级别/页码全部与实际页一致；IN BRIEF (p.4)/(p.4)/(p.5) 正确；"Page 5 has the darts, page 1 has the votes" 正确；P7 NEXT WEEK VOL.8 日期一致（Strictly 决赛 Sat Dec 19、计票周 Fri Dec 18、学校 Fri Dec 18）；8 条 Golden Sentences 逐字核对原文、页码归属正确；Readers' Corner 承诺链准确（VOL.6 承诺自 VOL.7 起登真实来信；截稿前无来信；承诺顺延至 VOL.8）；ABSTRACT.txt 498 B、单行、无 ASCII 双引号、俄语、内容准确。

### 3. 全部日期星期（`date -d`，TZ=Europe/London，逐一核实）

Dec 7 Mon、Dec 13 Sun、Dec 12 Sat、Dec 6 Sun、Nov 27 Fri、Nov 24 Tue、Nov 28 Sat、Nov 30 Mon、Nov 21 Sat、Nov 23 Mon、Nov 29 Sun、Nov 25 Wed、Nov 6 Fri、Dec 18 Fri、Dec 21 Mon、Dec 23 Wed、Dec 25 Fri、Dec 24 Thu、Dec 28 Mon、Jan 4 2027 Mon、Jan 5 Tue、Jan 6 Wed、Jan 1 2027 Fri、Jan 3 2027 Sun、Dec 14 Mon、Dec 11 Fri、Dec 19 Sat、Dec 1 Tue、Dec 20 Sun、Dec 26 Sat、Jul 18 2026 Sat——**全部与版面说法一致**。

### 4. 全部事实用新鲜公开来源再核实（2026-12-05 新搜，非引用 round 2）

每组均无出入：

- **SPOTY**：Sun Dec 13 17:45，Salford（MediaCity/dock10），BBC One + iPlayer；名单 Mon Dec 7 公布（截至 Dec 5 尚未公布）；9 奖中 5 项公众投票；新增 BBC 年度男足奖提名 Bellingham / Kane / Mbappé / Rodri / Yamal；投票 Fri Nov 27 9 a.m. 截止；Kane 2026 年获金球奖。来源：sideaction.co.uk、sportinglife.com、tvrader.uk、englandfootball.com。
- **Bake Off**：Moyin Odeniran，22 岁，Loughton，第 17 季，决赛 Tue Nov 24，击败 Tom Whittaker、Mo Mahir；柑橘庆典蛋糕 / 9 个焦糖布丁甜甜圈 / 英国风光造型蛋糕；伦敦国王学院政治经济学，一等学位。来源：channel4.com、BBC、Independent、Radio Times。
- **2035 女足世界杯**：Mon Nov 23 确认，FIFA 特别大会，唯一 "All Together" 申办、全票通过，4.3/5，48 队，16 城，19–22 座球场（FA 列 22 座候选、他源 19 座——版面 "19 to 22" 覆盖两者），英国自 1966 年以来首届世界杯；2031 美国/墨西哥/哥斯达黎加/牙买加。来源：thefa.com、thestadiumbusiness.com。
- **Ofgem**：Wed Nov 25 公布，+26%，£1,723→£2,166（+£443），2027-01-01–03-31；约 2000 万户标准可变电价（Ofgem 原文 "around 20 million" SVT 户）；£100 家庭能源补贴惠及约 2000 万户 A–D 级（英格兰，1 月起），£2.6bn 方案；Nesta：A–D 级中等家庭实际冬季账单上涨 £274。来源：ofgem.gov.uk、the-gazette.co.uk、baba-int.com、britishbulletin.com；另见 PA 通稿（"highest quarterly energy bills since the second quarter of 2023"）：https://www.glasgowtimes.co.uk/news/national/26760527.energy-bills-going-can/ 、https://www.leighjournal.co.uk/news/national/26761555.households-face-nightmare-christmas-energy-bills-soar-26/ 、https://www.bbntimes.com/environment/energy-bills-to-jump-26-in-january-what-the-2-166-price-cap-means-for-households 、https://www.business-live.co.uk/retail-consumer/nightmare-before-christmas-energy-bills-34962987 、https://www.resolutionfoundation.org/press-releases/thinly-spread-support-will-leave-struggling-households-behind-as-energy-bills-surpass-2022-crisis-levels-in-january/
- **Poundland**：Wed Nov 25，AlixPartners，约 600 家店，约 11,000 岗位有风险（版面 "more than 10,000" 是保守正确说法），门店照常营业。来源：retailgazette.co.uk、insightdiy.co.uk。
- **电影**：Wicked: For Good 第二周末 £7.7m（Nov 28–30），累计 £32.1m，Nov 21 上映；Zootropolis 2 £6m（618 家影院），比 2016 年首部 £3.6m 高 67%，全球 3 天 $497.2m / 5 天 $556m，史上最大动画开画；Gary De'Snake 由 Ke Huy Quan 配音；首部（2016）全球超 $10 亿、获奥斯卡最佳动画长片。来源：screendaily.com。
- **Royal Mail**：2nd Class Fri Dec 18、Tracked 48 Sat Dec 19、1st Class/Tracked 24 Mon Dec 21、Special Delivery Wed Dec 23；Dec 25–28 无收发（Dec 28 为替补节礼日银行假日）。来源：royalmail.com PDF、moneysavingexpert.com。
- **Strictly**：半决赛 Sat Dec 12 18:30（S24E23），新主持 Emma Willis / Josh Widdicombe / Johannes Radebe，两支新舞，结果 Sun Dec 13；Musicals Week Sat Dec 5（结果 Sun Dec 6），决赛 Sat Dec 19；Blackpool Sat Nov 21，8 对，三方并列 39/40——Cach Mercer & Maddie Ingoldsby Jive "Mambo No. 5"、Tabby Stoecker Charleston、John Nellis Viennese Waltz；Lacey Turner 赔率第一、Tabby Stoecker 第二。来源：BBC 节目页、oddschecker.com、leighjournal.co.uk。
- **I'm a Celebrity**：第 26 季 Mon Nov 16 21:00 ITV1，11 名营员 + Leigh Francis 第 3 集（Wed Nov 18）迟到加入，AJ Odudu 第 3 集回归，首次公众淘汰 Mon Nov 30（Leomie Anderson），决赛节目单列 Mon Dec 7 21:00（ITV 未确认——版面如实写了这一点）。来源：tvrader.uk、energyradio.uk。
- **Nations finals weekend 六场比分**：France 40–34 South Africa（Sun Nov 29，Twickenham，半场 20–3，Attissogbe 85 分钟制胜达阵、无争议 scrum，各 4 次达阵，法国升世界第一）；Italy 23–21 Fiji；Ireland 38–14 Australia；Wales 40–10 Japan；England 8–26 New Zealand；Argentina 34–26 Scotland。来源：ESPN、TSN/AP、welshdragonrugby.co.uk。
- **铁路**：DfT Nov 30 公布，新时刻表 Sun Dec 13，每周 700,000+ 座位、2,000+ 班次，Southeastern 每周 +1,100，Northern 每周约 +70（多为周日，曼彻斯特–利物浦–谢菲尔德 +16,000 座），Chiltern 每周近 60,000 座 + 25 个工作日班次 + 伦敦–西米德兰兹每小时两班，时刻表每年改两次（5 月/12 月）。来源：railway-news.com、theroutemap.co.uk、press.chilternrailways.co.uk。
- **课程改革**：Mon Nov 30 公布，教育大臣 Lucy Powell，十余年来最大修订，小学每日阅读乐趣时间 / 中学定期阅读时间，Year 8 法定阅读检查，2035 年前阅读劣势差距减半，≥80% 达预期标准（2026 年为 75%），£650,000 全国阅读年 → 永久全国阅读运动，阅读乐趣 2026 年五年来首次上升，公民课小学起必修，小学末口语评估，2029 年起新职业 GCSE（机器人、AI、农业），仅英格兰。来源：DfE 经 theheadteachersreport.com、fonetti.com、schoolsnortheast.org。
- **圣诞 No.1**：第 75 届，计票周 Fri Dec 18–Thu Dec 24 23:59，圣诞日 Fri Dec 25 BBC Radio 1 官方榜 13–15 时揭晓，2020 年以来首次圣诞日揭晓；Rodrigo "take me home (4 christmas)" 首周 No. 8、第 13 首英国 Top 10，Fri Nov 6 发行；Elton John & CMAT "Step Into Christmas"；Sam Fender 翻唱 = John Lewis "Gloria and Pickles" 广告曲；James Blunt "Another Year" Nov 27 发行；Jamie Miller 候选；Hawkstone Farmers Choir 赢得 2026 BGT（决赛 Sat May 30——见下方"记录更正"）；Wham! "Last Christmas" 2023/2024 年 No.1、赔率第一；Kylie "XMAS" 2025 年夺冠。来源：officialcharts.com、Apple Music、farmersguardian.com。
- **飞镖**：抽签 Mon Nov 30，Littler 对 Kist，128 名选手，£5m 奖金、冠军 £1m，Dec 11–Jan 3，首次移师 Great Hall（在 West Hall 19 年后），每场 5,000+ 观众；Littler 19 岁，2026 决赛 7–1 胜 van Veen，2025 年 7–3 胜 van Gerwen；三连冠将是 Phil Taylor（2004–2006）以来首人。来源：sportinglife.com、flashscore.ca。
- **Matchweek 15 全部 10 场 + 开球时间**：Sat Dec 12 Fulham–Brentford、Ipswich–Newcastle、Liverpool–Leeds 15:00、Man City–Chelsea 17:30；Sun Dec 13 Arsenal–Bournemouth、Brighton–Everton、Sunderland–Forest 14:00、Coventry–Villa 16:30、Palace–Man Utd 19:00；Mon Dec 14 Hull–Spurs 20:00。来源：premierleague.com。
- **体育纪录**：Josh Kerr 一英里世界纪录 3:42.66，伦敦钻石联赛 Sat Jul 18 2026，打破 El Guerrouj 3:43.13（1999）；Amy Hunt 伯明翰 2026 欧锦赛四金（100m、200m、4×100m、混合 4×100m），欧锦赛单届四金第一人；Matt Weston 米兰-科尔蒂纳 2026 冬奥双金（男子钢架雪车 + 与 Tabitha Stoecker 的混合团体钢架雪车）；McIlroy 2026 大师赛 Apr 12 夺冠，12-under 276，领先 Scheffler 一杆，连续第二件绿夹克。来源：watchathletics.com、guinnessworldrecords.com、Sunday Times、pgatour.com。
- **学校假期**：英格兰/威尔士多数学校 Fri Dec 18 放假，Mon Jan 4 2027 返校；苏格兰 Glasgow Tue Jan 5、Edinburgh Wed Jan 6；北爱假期 Dec 21–Jan 1。来源：dayoutwiththekids.co.uk、maxie.family。
- **阅读差距 81%/63%**：DfE KS2 2025/26 官方统计（非弱势 81%、弱势 63%、总体 75%、18 个百分点差距）——round 2 已核实，本轮接受。
- **天气（P2）**：Met Office 2026-11-30 展望（"December begins on a very mild and wet note…heavy rain…high pressure…frost and fog from Dec 7"）与版面 P2 天气段一致。来源：metoffice.gov.uk 博客、londonstar.uk。
- **P2 DID YOU KNOW**：700,000/7=100,000/天；时刻表每年改两次；white Christmas = 圣诞日看到一片雪花飘落——全部正确。

### 5. 8 张卡片目检（逐版看图）

p1-front、p2-life、p3-culture、p4-sport、p5-youth、p6-deep、p7-lang、p8-test——**8/8 干净**：无溢出、无重叠、无页脚侵入、图片与图注齐全。

- P1：顶行与副 kicker 词间分开（见像素复测）；TO-FILL T1/T3 在位；IN BRIEF "Palace. (p. 5)" 行可读（已知 +10.4px 溢出，见 §已知非缺陷）；LIGHTNING QUIZ 7–10 齐全；页脚 "Страница 1 из 8"。
- P2：Flying Scotsman 图 + 图注；Q11–27 齐全；页脚正常。
- P3：Q38 卡片上已是 `a chart`；圣诞树蛋糕图 + 图注；Q28–45 齐全。
- P4：TO-FILL T4 在位；Matchweek 15 赛程框；1923 年足总杯决赛人群图（"White Horse Final"）+ 图注；Q46–63 齐全。
- P5：TO-FILL T2 在位；Alexandra Palace 图 + 图注；Q64–81 齐全。
- P6：Q82–99 齐全；练习账单框、图表、"highest quarterly cap since the spring of 2023" 均在版。
- P7：8 条 Golden Sentences 齐全、页码归属正确；Samuel Johnson 肖像 + 图注；Readers' Corner 承诺链在版；Q100–111 齐全。
- P8：**Q126 新题干在版**（`The energy bill rises by how much money... A. 26% · B. £443 · C. £100`）；答案区在页脚上方干净收尾；范文（97 词）与国会图书馆 Main Reading Room 图在版；Q150 答案 `открытый вопрос: см. блок письма` 在位。

### 6. P1 像素复测（两处 fix1 接缝，当前卡片重测）

复用 round 2 脚本 `scratch-en-ru-round2/measure_p1_round2.py`，日志 `logs/p1-measure-round3.log`：

| 接缝 | 本轮 | Round 2 | fix1 | 要求 |
|---|---|---|---|---|
| 顶行 `английском` 与 `WEEK` 之间 | **127 px** | 127 px | 126 px | ≥8 px |
| 副 kicker `АНГЛИЙСКИЙ` 与 `ТЕКСТ` 之间 | **17 px** | 17 px | 16 px | 与邻近 U+3000 间隙 19 px 同量级 |

文字层已无粘连词；像素复测确认两处接缝干净。

## 已知非缺陷（不阻塞定稿）

1. P1 IN BRIEF `Palace. (p. 5)` +10.4px 溢出——core-en 同款同值，core 继承的已知非缺陷，在待填清单上。
2. TO-FILL T1–T4（4/4 在位，已标注）——截稿前待填项，按流程印前填入。
3. `p8.py compare` keydiff [150]——Q150 为开放写作题，key 面向读者语，合理。
4. `p8.py compare` extra [41, 77]——已裁定接受的标注题。

## 观察项（非缺陷，留给协调员）

1. **WEEKLY-KIT.md 主产品表仍是 round 2 的 SHA**（print `6c6ff18c…`、web `76ef9e80…`、text `4ef001e6…`）；新产物 SHA 只记录在 KIT 第 239–240 行的 sync 附录里（`6e6b6a5a…` / `c2d4c5a6…` / `43b622b9…`）。版面本身不受影响；KIT 主表由协调员在入仓时刷新。
2. **Round 2 报告的一处记录错误**：round 2 报告称 BGT 决赛为 "Sun May 31"；新鲜来源确认 2026 BGT 决赛为 **Sat May 30**（`date -d`：2026-05-30 为星期六，2026-05-31 为星期日）。版面正文本身未写 BGT 决赛日期，故不是版面缺陷，仅更正 round 2 的记录。
3. **"highest quarterly cap since the spring of 2023"（P6）**：与 PA 通稿的表述一致（"the highest quarterly energy bills since the second quarter of 2023" / "highest level for three-and-a-half years"）；含义是自 2023 年春季峰值以来最高，属标准新闻表述，非缺陷。

## 历史回顾（本轮复核）

- Round 1（2026-12-01）：5 个硬缺陷 + 4 个次要项；fix1 全部修复（P1 版头间距×2、P8 Q38 `Диаграмма`→`Чарт`、Q148 `stamps = письма`→`stamps = марки`、附录 Q31 `Мойин выиграла`→`Мойин выиграл`、P2 注释→`расписание поездов`、Q40/41/75/76/77 注释音译、Q106 注释改写、Q74 注释补字母）。
- Round 2（2026-12-01）：全部 9 项修复复核通过，结论定稿。
- 本轮 round 3：确认全部 9 项修复仍在位；唯一新增改动 Q126（core-en fix6）已验证正确；全量重校零问题。

## 证据与工作文件

- 门禁驱动日志：`hidden_files/w50/scratch-en-ru-round3/logs/gates-round3-driver.log`
- P1 像素复测日志：`hidden_files/w50/scratch-en-ru-round3/logs/p1-measure-round3.log`
- 文字层：`hidden_files/w50/scratch-en-ru-round3/print.txt`、`web.txt`（与 round 2 文本层比对：唯一差异为 Q126 题干）
- P8 字号脚本：`hidden_files/w50/scratch-en-ru-round3/p8_fontsize.py`
