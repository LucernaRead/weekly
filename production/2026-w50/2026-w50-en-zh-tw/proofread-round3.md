# 校对报告 round3 — 2026-w50-en-zh-tw

- 版：2026-w50-en-zh-tw（目标语英语，读者繁体中文，VOL.7，刊期 2026-12-07–13）
- 校对员：round3 独立校对（完整一轮，2026-12-05）
- 结论：**定稿（本轮零问题）**

## 结论

**定稿。本轮全量校对零问题。** round2 的定稿结论所依据的产物已过期（fix1 时代 SHA），本轮针对 2026-12-05 04:45–04:46 重渲染的当前产物从头重做一整轮：150 题逐题重推全部正确——含新题干 Q126（F1 修复后，B 为唯一正确答案，双正确答案问题已消除）；fix1 六处全部在位；全部日期星期 `date -d` 核实无误；全部事实簇用 2026-12-05 新鲜公开来源再核实属实；8 张当前卡片逐版目检无溢出／重叠／压页脚；全部机械门禁独立重跑通过；繁体中文讲解层审计干净；TO-FILL T1–T4 全部在位。

已知 core-en 继承项 1 项（P1 spill +10.40px，见末节），与 round1/round2 相同状态，在位，不阻定稿。

## 产物 SHA（本轮复测，与 SYNC-LOG 一致；round2 的 SHA 已过期）

| 产物 | SHA-256 | 大小 | 页数 |
|---|---|---|---|
| 印刷 PDF `The-Lucerna-VOL7-en-zh-tw.pdf` | `daed0c27fa66e9dc20bc3e3df0ab50fea22a8e8f75fb8955e76b3810121c1481` | 17,889,801 B | 8 |
| 网页 PDF `The-Lucerna-VOL7-en-zh-tw.web.pdf` | `4597091f8a03164c0e156f2a31de20484c015c780e09dc50fd76c26c19b8d41a` | 2,039,586 B | 8 |
| 文本 `2026-w50-en-zh-tw.text.md` | `5064a4418fa41a1cbe54d98a996b3b201c4a5b1c2fc8d5b2fddc7fec297a21ac` | 52,469 B | 1,333 行 |

渲染时间：SVG 04:44:44–04:45:00、print PDF 04:45:49、web PDF 04:46:44、`.text.md` 04:46:48（均为 2026-12-05 UTC）。P1–P7 SVG 与 fix1 时代逐字节相同（仅 `p8-test.svg` 变，见 SYNC-LOG；本轮 freeze diff 日志与 round2 逐字节相同，佐证）。

## 问题清单

无。本轮未发现问题。

## 1. 自 round2 起的唯一内容变化：Q126（F1）五层核实

core-en fix6 把 Q126 题干由 `The energy bill rises by…` 改为 `The energy bill rises by how much money... A. 26% · B. £443 · C. £100`，key 仍为 B。旧题干下 A（26%）与 B（£443）均为正确答案；新题干问“多少钱”，A 是百分比、不是钱，B 为唯一正确答案。五层逐项核对：

- 源码 `content8.py:52`：`("B1", "B", "帳單上漲 443 英鎊", "The energy bill rises by how much money... A. 26% · B. £443 · C. £100")`，旧题干源码中已消失。
- SVG `p8-test.svg`：y=838.25 `The energy bill rises by how much money...`，y=867.98 `A. 26% · B. £443 · C. £100`。
- print PDF：新题干全文检索 1 处，旧题干 0 处。
- web PDF：新题干全文检索 1 处。
- `.text.md`：新题干在；答案 `126. [B1] 選擇題 — B (帳單上漲 443 英鎊)`；P8 卡片目检新题干在位。
- Q83（`content56.py:126`，`The bill rises by... A. £100 · B. £443 · C. £274`）未动，答案仍为 B（£443）——两题问法不同（Q83 问“涨多少”且选项全为金额；Q126 问“多少钱”且 A 为百分比），不冲突。

## 2. fix1 六项逐项复核（全部在位）

print PDF 去空白全文检索：六处新串 6/6 在，旧串 0 处（与 FIX1-LOG 一致；P1–P7 SVG 未变，故坐标结论沿用 round2）：

1. P1 提示 `最終入圍名單。` 在；旧 `最終名單。` 不在。
2. P6 提示 `不得不付它為止。` 在；旧 `不得不付它。` 不在。
3. P7 金句 `這樣寫出來。` 在；旧 `這樣寫。` 不在。
4. P7 譯註 `現在簡單式，即使說的是未來。` 在；旧 `——即使說的是未來` 不在。
5. P7 讀者來信 `兌現承諾：請把你的來信` 在；旧 `截稿時未收到來信。本版` 不在。
6. P8 答案 150 `開放題：見寫作框；範文在框內` 在；旧 `開放題——見寫作框` 不在。

## 3. 150 题逐题独立重推

- `.text.md` 全文 1,333 行逐行通读（P1–P8 + 答案 1–150）。
- Answers 节编号 1–150 连续无缺重（正则抽取 150 个，恰为 1–150）。
- 每页题量与 KIT 一致：P1 10（1–10）、P2 17（11–27）、P3 18（28–45）、P4 18（46–63）、P5 18（64–81）、P6 18（82–99）、P7 12（100–111）、P8 39（112–150），合计 150（MATCH 行按配对组折算：P2/P3/P4/P5 各 8 行 = 4 题；P8 F 组 8 行 = 4 题）。
- 逐题按题干／正文／图表重推，全部正确。抽查要点：Q5/Q6（five/votes）、Q19/Q37/Q42/Q44/Q66/Q70/Q73/Q81/Q83/Q95/Q96/Q112–119 完形、Q126（新题干，见 §1）、Q141–144 配对、Q145–149 对话、Q150 开放写作；配对组 24–27、38–41、56–59、74–77、141–144 全部一致；P7 drills 8 个词库词（vote/charts/starts/shortlist/was/would/whether/streams）各用一次；8 句 P7 金句与来源页逐字核对（P1/P2/P3/P4/P5/P6/P6/P3，全部逐字一致）；P1「IN THIS ISSUE」页码正确；P2 日历日期一致；Q115（trains have）、Q116（darts start）、Q118（shops change）主谓一致正确。
- 算术复核：£1,723→£2,166 = +£443 = 25.7% ≈ 26% ✓；练习账单 £80+£63=£143/月 = £1,716/年，+26% ≈ £37/月 → £180 ✓；700,000/7 = 100,000 座位／天 ✓；阅读差距 81% vs 63% = 18 个百分点 ✓；6/3.6 = 1.667 ≈ +67% ✓。
- 范文 MODEL：与 core 文本逐字相同；空白切分 99 词（含 2 个独立 `—` 标记），去标点标记后 97 词，与 KIT「97 words」一致，落在题目要求的 80–100 词内。
- 英语拼写／标点通读：未发现拼写错误、重复词、截断句。Q81 “The public is voting every night.” 为现在进行式专项改写题，属可接受的临时习惯用法（与 round2 结论一致），非本版问题。
- Q145 “Will it arrive by Christmas?”（对话：First Class 12 月 18 日寄出，星期一到达，圣诞节前）与 Q149 “See you tomorrow!” 语义通顺。

## 4. 全部日期星期核实

`date -d`（Europe/London）逐一核对文中全部日期星期，全部一致：12 月 5 日周六、12 月 6 日周日、12 月 7 日周一、12 月 11 日周五、12 月 12 日周六、12 月 13 日周日、12 月 14 日周一、12 月 18 日周五、12 月 19 日周六、12 月 20 日周日、12 月 21 日周一、12 月 23 日周三、12 月 25 日周五、12 月 28 日周一、2027 年 1 月 1 日周五、2027 年 1 月 3 日周日、2027 年 1 月 4 日周一、1 月 5 日周二、1 月 6 日周三、11 月 5 日周四、11 月 6 日周五、11 月 21 日周六、11 月 23 日周一、11 月 24 日周二、11 月 25 日周三、11 月 27 日周五、11 月 28 日周六、11 月 29 日周日、11 月 30 日周一、10 月 26 日周一、10 月 28 日周三、7 月 18 日周六、5 月 30 日周六。

## 5. 事实新鲜核实（2026-12-05 联网，全部属实）

本轮对全部事实簇用新鲜公开来源再核实（round1 于 2026-12-02 全量核查过；本轮独立重查，来源链接见本节末）：

- **Ofgem 价格上限**：2026 年 11 月 25 日公布，2027 年 1 月 1 日–3 月 31 日 £1,723→£2,166（+26%，+£443），多源一致（Ofgem 通稿／EnergySwitch／Go.Compare）。£100 一次性能源补贴：约 2,000 万户英格兰 A–D 档家庭，1 月起发放，苏格兰／威尔士另有类似计划；£2.6bn 为全英合计口径（与 round1 核实一致）。
- **Poundland**：2026 年 11 月 25 日周三进入管理程序，AlixPartners 接管（Clare Kennedy、Daniel Imison、Kevin Wall），约 600 店、10,000+ 岗位，门店暂营业。
- **Nations Championship 决赛周**：六场比分全部逐场核对一致——决赛 11 月 29 日 Twickenham 法国 40–34 南非（半场 20–3；Attissogbe 第 85 分钟制胜，uncontested scrum 后；双方各 4 个达阵；法国升世界第一）；季军赛英格兰 8–26 新西兰（11 月 28 日周六）；第五名爱尔兰 38–14 澳大利亚、第十一名意大利 23–21 斐济（11 月 27 日周五）；第九名威尔士 40–10 日本（11 月 28 日）；第七名阿根廷 34–26 苏格兰（11 月 29 日）。六场全部在 Twickenham。
- **Strictly 第 24 季**：主持 Emma Willis、Josh Widdicombe、Johannes Radebe；音乐剧周 12 月 5 日周六、结果 12 月 6 日周日，半决赛 12 月 12 日周六、结果 12 月 13 日周日，决赛 12 月 19 日周六；Blackpool 11 月 21 日三对并列 39 分（Cach Mercer & Maddie Ingoldsby Jive《Mambo No. 5》、John Nellis & Katya Jones、Tabby Stoecker & Mark Karmalita），八对参赛；Maddie Ingoldsby 为本季新职业舞者；剩余六对含 Lacey Turner & Vito Coppola、Tabby Stoecker & Mark Karmalita。
- **Bake Off 第 17 季**：Moyin Odeniran（22 岁，Loughton，King's College London 政治经济系，一等学位）11 月 24 日周二夺冠，亚军 Tom Whittaker、Mo Mahir；决赛三项为 citrus celebration cake、九个 crème brûlée doughnuts、British landscapes showstopper。
- **飞镖**：Littler 7–1 胜 van Veen 夺 2026 世锦赛（2026 年 1 月 3 日决赛，Alexandra Palace；2025 年决赛 7–3 胜 van Gerwen）；2026–27 届 12 月 11 日–2027 年 1 月 3 日，首次移师 Great Hall，128 人，£5m 奖金池，冠军 £1m，抽签 11 月 30 日周一；三连冠上次为 Phil Taylor（2004–2006）；Littler 2026 年 12 月时 19 岁。
- **票房**：Screen Daily：《Wicked: For Good》次周末 £7.7m、累计 £32.1m；《Zootropolis 2》£6m（618 影院，较首部 £3.6m +67%），全球三日 $497.2m（52 个市场）、五日 $556.4m 为动画影史最大开画；首部 2016 年全球 $10 亿+、奥斯卡最佳动画长片。
- **SPOTY**：2026 年 12 月 13 日周日 17:45 Salford 直播（BBC One／iPlayer）；短名单 12 月 7 日周一公布；九奖中五奖由公众投票；新增 BBC Men's Footballer of the Year，提名 Bellingham、Kane、Mbappé、Rodri、Yamal（11 月 19 日公布），投票 11 月 27 日周五 9 点截止；Kane 为 25 年来首位赢得金球奖的英格兰人；文中提到的候选人（Kane、Amy Hunt、Josh Kerr、Matt Weston、Littler、McIlroy）与博彩热门名单一致。
- **Royal Mail 圣诞末班**：二等 12 月 18 日周五，一等／Tracked 24 12 月 21 日周一，特快 12 月 23 日周三（另 Tracked 48 为 12 月 19 日周六，文中未提及，不影响）。
- **Matchweek 15**：10 场赛程与开球时间与 premierleague.com 逐场一致（12 月 12 日周六 Fulham–Brentford、Ipswich–Newcastle、Liverpool–Leeds 15:00，Man City–Chelsea 17:30；12 月 13 日周日 Arsenal–Bournemouth、Brighton–Everton、Sunderland–Forest 14:00，Coventry–Villa 16:30，Palace–Man Utd 19:00；12 月 14 日周一 Hull–Spurs 20:00）。
- **国家课程改革**：11 月 30 日周一公布（DfE 咨询，Lucy Powell 向议会陈述），小学每日／中学每周阅读时间、Year 8 法定阅读检查、2035 年阅读劣势差距减半、达标率 ≥80%（2026 年 75%，非弱势 81% vs 弱势 63%）、£650,000 全国阅读运动、公民课小学必修、oracy 评估、2029 年起新职业 GCSE（机器人／AI／农业）；阅读乐趣五年来首次上升。
- **2035 女足世界杯**：11 月 23 日周一 FIFA 特别大会确认（唯一申办，一致通过；「All Together」；48 队 104 场；19–22 座球场 16 城；申办评分 4.3/5；1966 年以来英国首办世界杯；Wembley、Emirates、Tottenham Hotspur Stadium、Etihad、St James' Park、Old Trafford 均在申办名单内）。
- 其余 round1 已核事实（金球奖 Kane、Olivia Rodrigo 圣诞单曲 11 月 6 日首周第 8、圣诞冠军 75 届／计票周 12 月 18–24 日／12 月 25 日揭晓／Wham! 2023–2024／Kylie《XMAS》2025、John Lewis《Gloria and Pickles》／Sam Fender 翻唱、Elton John & CMAT、James Blunt 11 月 27 日、Hawkstone Farmers Choir 5 月 30 日夺 BGT、Josh Kerr 3:42.66、Amy Hunt 欧锦赛四金、Matt Weston 钢架雪车双金、McIlroy 大师赛连庄、12 月 13 日铁路调图 700,000 座位）本轮通读时未发现与已知事实矛盾之处；刊期为未来事件的表述（SPOTY／Strictly／丛林／Matchweek 15）均以 TO-FILL 占位，未作断言。

来源链接（本轮检索返回的原文链接，逐字复制）：Ofgem https://www.ofgem.gov.uk/press-release/energy-price-cap-rise-26-january-2027、https://www.energyswitch.co.uk/guides/energy-bills-rise-january-2027/；Poundland https://www.insightdiy.co.uk/news/poundland-enters-administration-putting-over-10000-jobs-at-risk/17071.htm；Nations 决赛 https://e.espncdn.com/rugby/story/_/id/50636952/france-south-africa-nations-championship-thriller、决赛周 https://welshdragonrugby.co.uk/nations-championship-2026-final-placings.html；Strictly https://swikblog.com/strictly-come-dancing-2026-musicals-week/、https://www.leighjournal.co.uk/leisure/national/26751218.three-couples-land-near-perfect-score-strictly-come-dancing/；Bake Off https://www.channel4.com/press/news/great-british-bake-series-17-final、https://en.wikipedia.org/wiki/The_Great_British_Bake_Off_series_17；飞镖 http://www.skysports.com:443/darts/news/13489993/world-darts-championship-2026-luke-littler-thrashes-gian-van-veen-in-final-to-retain-title-at-alexandra-palace；票房 https://www.screendaily.com/news/wicked-for-good-holds-uk-ireland-box-office-lead-while-zootropolis-2-opens-with-6m/5211513.article、https://www.screendaily.com/news/zootopia-2-has-massive-497m-opening-at-global-box-office-wicked-for-good-reaches-393m/5211484.article；SPOTY https://www.prolificnorth.co.uk/news/rodri-kane-and-bellingham-in-the-frame-as-shortlist-revealed-for-inaugural-bbc-spoty-mens-footballer-of-the-year/、https://www.sportinglife.com/other-sports/news/spoty-tv-times-format-nominees-and-odds-for-bbc-sports-personality-of-the-year/235646；Royal Mail https://www.forestryjournal.co.uk/news/26778817.royal-mail-confirms-christmas-exemption-stamp-rule/；英超 https://www.premierleague.com/en/news/4675097/all-380-fixtures-for-2026-27；课改 https://theheadteachersreport.com/2026/12/02/the-new-national-curriculum-consultation-what-school-leaders-and-governors-need-to-know/；女足世界杯 http://www.thefa.com/news/2026/nov/23/united-kingdom-to-host-fifa-womens-world-cup-2025-20262311。

## 6. 8 张卡片逐张目检（当前渲染，2026-12-05 04:45–04:46）

P1–P8 整张卡片全部看过。P1 刊头／横幅／页脚干净（除已知继承 spill 外）；P2 干净（飞镖图＋出处齐全）；P3 干净（蛋糕图＋图注＋出处齐全；提示「五句話——誰…」的 `——` 位于行中）；P4 干净（1923 年足总杯决赛图＋出处齐全；T4 框在位）；P5 干净（Alexandra Palace 图＋出处齐全；T2 框在位）；P6 干净（提示「上限限制的是價格，不是你的帳單。」句号贴住行末；「帳單只是一個數字——直到你不得不付它為止。」句号贴住行末）；P7 干净（Samuel Johnson 肖像图＋出处齐全；三处 fix1 均已确认；金句「這樣寫出來。」、譯註「式，即使說的是未來。」、來信「承諾：請把你的來信」均无行首孤标点）；P8 干净（新 Q126 题干在位；答案区流至页脚上方无侵入，Q150 在末行；MODEL 框与国会图书馆主阅览室图＋出处齐全）。无溢出／重叠／压页脚／图片缺出处。

## 7. 机械门禁（独立重跑，全部通过）

重跑环境：`hidden_files/w50/scratch-en-zh-tw-round3/gates/`；生产产物未动（freeze repro 沿用 sync 轮结论，见下）。

- `gates_post.py`：**OVERALL ALL PASS（9/9）**。run_log_clean（HEAD=0 FLOW=0 BOXTITLE=0，total150=True，用的 sync 轮 build 日志副本）；p8_extract 96/150；**p8_compare EXTRA_ONLY，missing=[]，extra 22 = [1,2,3,4,6,8,11,14,15,19,41,47,65,68,71,73,90,92,95,96,100,101]，keydiff=[150]**（与 fix1／round2 结论一致）；print_web_text 8/8 页 posdiff=0 msdiff=0（P1 802/802，P2 866/866，P3 1007/1007，P4 828/828，P5 925/925，P6 1043/1043，P7 814/814，P8 1717/1717——P8 较 round2 的 1714 多 3 个 token，系 Q126 新题干所致）；pdftotext 两版完全一致（48,193 B）；**P8 答案区最小字号 11.25pt，中位 11.25pt，spans=398**（SOP §1.1 目标 11.25pt，下限 9.75pt）；p8_chips core=edition={A2:6, B1:12, B2:4}；§1.1 SVG 审计 off-palette={}，gold=False，stroked_rects=0，VOL.7=11（core 11），paper_fills=8，footer_dot=0。
- **关于 p8_compare 的说明**：SYNC-LOG 称 stock `tools/p8.py` 会报 SHORT（missing=[150]，因 `FOOTER_RE` 只认 `版` 页脚），须打补丁才得 EXTRA_ONLY。本轮用当前仓库工具直接跑出 EXTRA_ONLY，原因是工作树里的 `tools/p8.py` 已有一次未提交改动（2026-11-30 W50 de core：`FOOTER_RE` 增加不区分大小写的 `lucerna` 匹配，zh-tw 页脚 `The Lucerna 英語週報…` 含 Lucerna，故页脚行被正确剔除、Q150 的 note 得以识别）。本轮未改动该工具；门禁结论以当前工具实测为准，EXTRA_ONLY 为真绿。`git status` 显示该改动仍为未提交状态，是否入仓由工具负责人定夺，与本版内容无关。
- `freeze.py diff`：rc=0；新增 CJK 1,733 字，新增拉丁串 184——与 round2 的 freeze-diff 日志逐字节相同（core 亦已同步 fix6，故 core→edition 差分不变）；全部为繁体中文讲解层，无正文移除。
- `freeze.py` repro：本轮未重跑（任务禁令：不重渲染）。sync 轮在其 `gates-zh-tw.log` 中已对当前产物确立 freeze repro 8/8（`[PASS] freeze_repro: run rc=0 match=8/8`）；`gates_post.py` 本轮 freeze_repro 项为 SKIPPED-no-rerender（与 round1/round2 同款处理）。
- `occlusion_audit.py`：自检通过（6 类植入全部触发，干净对照静默）；**0 flags**，core 0，NEW vs core 0。
- `sweep_one.py`（右缘 >1890 或 y>2690）：**0 flags**。
- `boxtitle_check.py`：20 标题，233 正文行，**0 DEFECT，0 OBSERVE**。
- `spill_sweep.py`：34 boxes，155 candidates，**1 SPILL**（已知继承项 P1 +10.40px，见末节），154 OBSERVE。
- `scan_orphans.py`：本版 1,413 行，**DEFECT 0**；core-en 对照 1,438 行，DEFECT 0。排除类（非缺陷，与 core 模式一致）：P8 页分隔 `— 第N頁 —` ×8；`·` 开头行 ×5（P1/P3 选择题分隔换行、P8 答案分隔换行，core 亦有 5 行同类）。

## 8. 繁体中文讲解层审计

- freeze diff 移除串均为家具／题干说明／译注层英文原文，无正文移除（与 round2 逐字节相同的 diff 日志）。
- 简体字扫描（严格字表，含 为说读写听译证赛动运会几经对观视给龙马鸟鱼气风云电团员务处备复杂难尔罗达过还进长广问门关这发头边东乐欢买卖）：**0 命中**。
- 讲解层逐项对照：全部繁体中文译注／提示与所注正文逐项核对（P1 vote/shortlist；P2 timetable/seat/frost/parcel；P3 chart/single/stream；P4 try/scrum/host；P5 defend/treble/checkout；P6 price cap/bill/gap；P7 vote/chart 及语法注；答案注 1–150），词义与正文一致，无错注、无漏注。
- ABSTRACT.txt：327 B，单行，无 ASCII 双引号，繁体中文，含 SPOTY／Strictly／丛林／飞镖／圣诞冠军／能源账单、VOL.7、A2–B2、150 道练习。
- core 指纹核对：盘上 core-en 当前产物 print `5ec73ee0…`、web `6206b79a…`、text `c3344bab…`，与 core-en 自身 KIT（:987–988）及 core proofread-round7.md 一致——为 fix6 后的 core。本版 KIT「Deliverables」节所列 core 指纹（`d7ae494e…`）为 fix5 时代，已过期（KIT 卫生问题，非本版内容问题；本版 KIT 的 Sync 节已列当前产物 SHA）。

## 9. TO-FILL T1–T4 逐项核对

`.text.md` 中各 ×1，全部在位，内容与 KIT 一致：

- **T1**（`.text.md:43–45`）：SPOTY 短名单 12 月 7 日周一公布、得主 12 月 13 日周日公布，付印前补填。P1 框「THE WINNER — TO BE FILLED IN」在位。
- **T2**（`.text.md:561–563`）：Strictly 半决赛名单 12 月 6 日周日晚（音乐剧周结果后）出，付印前补填；半决赛 12 月 12 日周六。P5 框「SEMI-FINAL LIST — TO BE FILLED IN」在位。
- **T3**（`.text.md:51–53`）：丛林决赛 listings 为 12 月 7 日周一晚 9 点 ITV1，但 ITV 未确认日期；日期＋得主付印前补填。P1 框「THE JUNGLE — TO BE FILLED IN」在位。
- **T4**（`.text.md:453–455`）：Matchweek 15 于 12 月 12–14 日进行，截稿后出结果，付印前补填赛果（赛程已印）。P4 框「MATCHWEEK 15 — TO BE FILLED IN」在位。

## 已知 core-en 继承项（在位，不阻定稿）

1. **P1 spill +10.40px**：独立重跑复现，同一 box／同一行／同一数值（`P1 box=(1439.5,1874.0,422.5,416.0) bottom=2290.0 / BELOW +10.40px … 'Palace. (p. 5)'`）。卡片目检：「Palace. (p. 5)」位于米色 IN BRIEF 框下方白纸上、绿色横线之上，可读，无重叠、无裁切。
2. **Q126 双正确答案已消除**：不再是继承项。新题干下 B 为唯一正确答案（见 §1）。round1/round2 所列的该项至此结清。

## 工作记录

- scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-zh-tw-round3/`（`gates/` 重跑输出：gates-zh-tw.json、freeze-diff-round3.json/log、occlusion-round3.json/log、boxtitle/spill/sweep/scan-orphans-round3.log、build-zh-tw.log（sync 轮日志副本）；`qc/` 空——本轮卡片为当前渲染的 production cards/，直接目检，未另行裁图）。
- 本轮只校对，未改源码、未重渲染生产产物（freeze repro 沿用 sync 轮结论）、未取渲染锁、未 commit、未 push、未跑 `node lint.mjs --write`、未手改 `index.json`、未碰其他周、未碰 `tools/p8.py`（仅只读核查其工作树状态）、未碰 stash。
- 备注（非问题，供协调员参考）：本版 KIT 的「Status」节仍写“a full round2 proofread … is required”，该句已过期（round2 已完成并定稿，本轮 round3 亦已完成）；KIT「Deliverables」节的产物 SHA 为 fix1 时代，当前 SHA 见 KIT 内 Sync 节与本报告。是否更新 KIT 由协调员定夺，不属校对结论。
