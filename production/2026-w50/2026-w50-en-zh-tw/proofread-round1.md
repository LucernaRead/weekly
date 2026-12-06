# 校对报告 round1 — 2026-w50-en-zh-tw

- 版：2026-w50-en-zh-tw（目标语英语，读者繁体中文，VOL.7，刊期 2026-12-07–13）
- 校对员：round1 接续校对（独立一轮，2026-12-02）
- 结论：**未定稿（列出全部问题）**

## 结论

**未定稿。共发现 6 处问题，属同一类缺陷（中文排版行首禁則：标点被换行推到行首／独占一行），全部位于繁体中文讲解层。** 其余检查全部通过：150 题答案逐题复核（除已知继承项 Q126 外全部正确）、全部日期星期核实无误、全部可核事实经联网核查属实、8 版逐版目检无溢出／重叠／压页脚、机械门禁全部通过。

## 产物 SHA（已核实，与简报一致）

| 产物 | SHA-256 | 大小 | 页数 |
|---|---|---|---|
| 印刷 PDF `The-Lucerna-VOL7-en-zh-tw.pdf` | `b48b7bc7b268d564340588508e80b5e7ed3ac8ffcfe44d9e607e4a0735d8d4ef` | 17,888,669 B | 8 |
| 网页 PDF `The-Lucerna-VOL7-en-zh-tw.web.pdf` | `f07a64a04fbd0eec7c98a8d078a2d368c41324172555df2c2b0ea0743f6082d9` | 2,038,402 B | 8 |
| 文本 `.text.md` | `034099eb6b01760f339d5c2b6a2df625becd3e8a6dbcc68c7ac9bddf36fe1e92` | 52,433 B | 1,333 行 |

## 问题清单（6 处，同一缺陷类）

缺陷类：中文标点换行孤儿——句号／冒号／破折号应紧贴前文，却被排版推到下一行行首或独占一行（CJK 行首禁則）。卡片目检 + SVG 文本节点坐标双重确认。core-en 无此类节点（扫描 0 处），属 fan-out 讲解层独有。

1. **P1 提示孤儿「。」**——「提示：to vote = 選擇；a shortlist = 最終名單」后，「。」独占第 2 行行首（`p1-front.svg` x=989.0 y=1069.78；卡片 crop 已目检确认）。
2. **P6 提示孤儿「。」**——「A BILL IS A NUMBER」栏：「提示：帳單只是一個數字——直到你不得不付它」后，「。」独占下一行行首（`p6-deep.svg` x=1439.5 y=910.31；卡片 crop 已目检确认）。
3. **P7 金句引言孤儿「。」**——「GOLDEN SENTENCES」栏：「金句（本報原句）——學會它們，你也能這樣寫」后，「。」独占下一行行首（`p7-lang.svg` x=538.5 y=1197.26；卡片已目检确认）。
4. **P7 譯註行首「——」**——「GRAMMAR A2 present」譯註：「譯註｜時刻表、電影和節目用現在簡單式」／下一行以「——即使說的是未來。」开头（`p7-lang.svg` x=106.0 y=1530.08；卡片已目检确认）。
5. **P7 讀者來信行首「：」**——「READERS' CORNER」：「……本版繼續兌現承諾」／下一行以「：請把你的來信、三句話或五句話影評寄給」开头（`p7-lang.svg` x=1439.5 y=1068.5；卡片已目检确认）。
6. **P8 答案 150 行首「——」**——答案区末行：「150. 開放題」／下一行以「——見寫作框；範文在框內（按內容要點評分）」开头（`p8-test.svg` x=1439.5 y=2543.5；卡片已目检确认）。

排除项（经核查不是问题）：P2「AND YOU?」栏「……投給 VOL.8。」及 P7  drills 词表末尾的「。」——坐标证实与前文同行行末，属正常行末标点；P3 提示「五句話——誰……」及 P6 另一提示「上限限制的是價格，不是你的帳單。」的「——」位于行中，无问题。

附注（供协调员参考，非本版问题）：同法扫描 en-zh-cn 姊妹版，相同坐标处存在同样的 5 个孤标点节点（P1、P6、P7 各处），属 fan-out 换行逻辑的系统性问题，不只本版有。

## 已知 core-en 继承项核实（在位，不阻定稿）

1. **TO-FILL T1–T4**：`.text.md` 中各 ×1，全部在位（T1 SPOTY 名单／得主；T2 Strictly 半决赛名单；T3 丛林决赛日期／得主；T4 Matchweek 15 赛果）。
2. **P1 spill +10.40px**：独立重跑 spill_sweep 复现，同一 box／同一行／同一数值（`P1 box=(1439.5,1874.0,422.5,416.0) bottom=2290.0 / BELOW +10.40px … 'Palace. (p. 5)'`）。卡片目检：「Palace. (p. 5)」位于米色 IN BRIEF 框下方白纸上、绿色横线之上，可读，无重叠、无裁切。
3. **Q126 双正确答案**：在位。P8 Q126「The energy bill rises by… A. 26% · B. £443 · C. £100」，key 为 B，但 A（26%）按正文数字同样正确（£1,723→£2,166，+£443 = +25.7% ≈ 26%）。core KIT／历轮校对中未见记载，本轮从正文直接核实。

## 机械门禁（独立重跑，全部通过）

重跑环境：`scratch-en-zh-tw-round1-cont/gates/`；`gates_post.py` 已打补丁跳过 freeze-repro（重跑 `run.py` 即重渲染，任务禁令；build 轮已确立 8/8）。

- `gates_post.py`：**OVERALL ALL PASS**。run_log_clean（HEAD=0 FLOW=0 BOXTITLE=0，total150=True）；p8_extract 96/150；p8_compare EXTRA_ONLY，missing=[]，extra 22 = [1,2,3,4,6,8,11,14,15,19,41,47,65,68,71,73,90,92,95,96,100,101]，keydiff=[150]（与 KIT 一致）；freeze_repro SKIPPED-no-rerender；print_web_text 8/8 页 posdiff=0 msdiff=0（P1 802/802，P2 866/866，P3 1007/1007，P4 828/828，P5 925/925，P6 1043/1043，P7 814/814，P8 1714/1714）；pdftotext 两版完全一致（48,157 B）；**P8 答案区最小字号 11.25pt，中位 11.25pt，spans=399**（SOP §1.1 目标 11.25pt，下限 9.75pt）；p8_chips core=edition={A2:6, B1:12, B2:4}；§1.1 SVG 审计 off-palette={}，gold=False，stroked_rects=0，VOL.7=11（core 11），paper_fills=8，footer_dot=0。
- `freeze.py diff`：rc=0；新增 CJK 1722 字，新增拉丁串 184（讲解层，与 KIT 所述一致）。
- `occlusion_audit.py`：自检通过（6 类植入全部触发，干净对照静默）；**0 flags**，core 0，NEW vs core 0。
- `sweep_one.py`（右缘 >1890 或 y>2690）：**0 flags**。
- `boxtitle_check.py`：20 标题，234 正文行，**0 DEFECT，0 OBSERVE**。
- `spill_sweep.py`：34 boxes，155 candidates，**1 SPILL**（即已知 P1 +10.40px），154 OBSERVE。

## 检查范围与方法

- **全文通读**：`.text.md` 1,333 行全部 8 页逐行读完。
- **答案逐题复核**：1–150 题全部按题干／正文／图表重推。除 Q126（见上）外全部正确。抽查要点：Q19、Q37、Q42（Rodrigo 单曲 11 月 6 日）、Q44（Wicked 11 月 21 日上映）、Q66（Littler 7–1）、Q70、Q81（集合名词单数）、Q112–119 完形、Q141–144 配对、Q145、Q149、Q150 开放写作；配对组 24–27、38–41、56–59、74–77、141–144 全部一致；P7 drills 8 个词库词各用一次；8 句 P7 金句与来源页逐字核对；P1「IN THIS ISSUE」页码正确；P2 日历日期一致。
- **日期核实**：`date -d`（Europe/London）逐一核对文中全部日期星期：12 月 6 日周日、12 月 7 日周一、12 月 11 日周五、12 月 12 日周六、12 月 13 日周日、12 月 14 日周一、12 月 18 日周五、12 月 21 日周一、12 月 23 日周三、12 月 25 日周五、12 月 28 日周一、2027 年 1 月 4 日周一、1 月 5 日周二、1 月 6 日周三、11 月 6 日周五、11 月 21 日周六、11 月 23 日周一、11 月 24 日周二、11 月 25 日周三、11 月 28 日周六、11 月 29 日周日、11 月 30 日周一、2027 年 1 月 3 日周日、11 月 27 日周五、12 月 20 日周日——全部一致。
- **算术**：£1,723→£2,166 = +£443 = 25.7% ≈ 26% ✓；练习账单 £80+£63=£143/月 = £1,716/年，+26% ≈ £37/月 → £180 ✓；700,000/7 = 100,000 座位／天 ✓；阅读差距 81% vs 63% = 18 个百分点 ✓。
- **讲解层逐项对照**：全部繁体中文译注／提示与所注正文逐项核对（P1 vote/shortlist；P2 timetable/seat/frost/parcel；P3 chart/single/stream；P4 try/scrum/host；P5 defend/treble/checkout；P6 price cap/bill/gap；P7 vote/chart 及语法注；答案注 1–150）。简体字扫描（严格字表，含 为说读写听译证赛动运会几经对观视给龙马鸟鱼气风云电团员务处备复杂难尔罗达过还进长广问门关这发头边东乐欢买卖）：**0 命中**。TO-FILL 计数 4。
- **事实新鲜核查（联网，2026-12-02）**：全部与实时来源一致，无事实错误。核查项：金球奖 2026（Harry Kane，10 月 26 日伦敦，25 年来首位英格兰人）；Nations Championship 决赛 11 月 29 日法国 40–34 南非（Twickenham；Attissogbe 第 85 分钟制胜；半场 20–3；法国升世界第一）；Littler 7–1 胜 van Veen 夺 2026 飞镖世锦赛（2025 年决赛 7–3 胜 van Gerwen；2027 届 12 月 11 日–2027 年 1 月 3 日，Great Hall 首办，128 人，£5m 奖金池，冠军 £1m）；Ofgem 价格上限 2027 年 1 月 1 日–3 月 31 日 £1,723→£2,166（+26%，+£443，11 月 25 日公布）；£100 家庭能源补贴（10 月 28 日预算；英格兰 A–D 档；1 月起）；Nesta 中位 A–D 档家庭今冬实际账单涨 £274 ✓；Poundland 11 月 25 日周三进入管理程序（AlixPartners；约 600 店；10,000+ 岗位）；Bake Off 第 17 季 Moyin Odeniran（22 岁，Loughton）11 月 24 日周二夺冠（亚军 Tom Whittaker、Mo Mahir）；Olivia Rodrigo《take me home (4 christmas)》首支圣诞单曲（美 11 月 5 日／英 Official Charts 11 月 6 日）；圣诞冠军：Wham! 2023、2024，Kylie Minogue《XMAS》2025；2026 赛季计票周 12 月 18 日周五–12 月 24 日周四，12 月 25 日周五 BBC Radio 1 揭晓，第 75 届 ✓；英超 Matchweek 15（12 月 12–14 日）全部赛程与开球时间与官方名单逐场一致；John Lewis 2026 广告《Gloria and Pickles》、Sam Fender 翻唱《You Can't Always Get What You Want》✓；Strictly 第 24 季主持 Emma Willis、Josh Widdicombe、Johannes Radebe，音乐剧周 12 月 5 日周六、结果 12 月 6 日周日，半决赛 12 月 12 日周六，决赛 12 月 19 日周六，Blackpool 11 月 21 日 ✓；票房（Screen Daily）：《Wicked: For Good》次周末 £7.7m、累计 £32.1m，《Zootropolis 2》£6m（618 影院，较首部 +67%），全球三日 $497.2m、动画影史最大开画 ✓；Royal Mail 圣诞 2026 末班：二等 12 月 18 日周五，一等／Tracked 24 12 月 21 日周一，特快 12 月 23 日周三 ✓；国家课程改革 11 月 30 日周一公布（Lucy Powell；Year 8 法定阅读检查；2035 年阅读劣势差距减半；达标率 ≥80%，2026 年 75%，非弱势 81% vs 弱势 63%；£650,000 全国阅读运动；阅读乐趣五年来首次上升；Year 6 口语评估）✓；2035 女足世界杯 11 月 23 日周一确认（FIFA 特别大会，唯一申办，一致通过；「All Together」；48 队 104 场；19–22 座球场 16 城；申办评分 4.3/5；1966 年以来英国首办世界杯）✓；Josh Kerr 一英里世界纪录 3:42.66（伦敦，2026 年 7 月 18 日）✓；Amy Hunt 2026 欧锦赛（伯明翰）四金 ✓；Matt Weston 钢架雪车双金（米兰-科尔蒂纳 2026）✓；Rory McIlroy 2026 大师赛夺冠、连庄 ✓；12 月 13 日铁路调图（DfT：每周 700,000+ 座位、2,000+ 班次；Southeastern 1,100 班／周；Northern 约 70 班多为周日、16,000+ 座位；Chiltern 约 60,000 座位、伦敦–西米德兰兹每小时两班）✓；Elton John & CMAT《Step Into Christmas》（Amazon Music Original）✓；James Blunt《Another Year》11 月 27 日 ✓；Jamie Miller 圣诞翻唱 ✓；Hawkstone Farmers Choir 夺 2026《Britain's Got Talent》冠军（5 月 30 日决赛，首支夺冠合唱团）✓；圣诞冠军首度自 2020 年起于圣诞节当日揭晓 ✓。
- **逐版目检**：P1–P8 卡片全部看过。P1：刊头、横幅、页脚干净（除问题 1）；P2 干净；P3 干净（蛋糕图＋图注＋出处齐全）；P4 干净（1923 年足总杯决赛「白马决赛」图＋出处齐全）；P5 干净（Alexandra Palace 图＋出处齐全）；P6 干净（除问题 2）；P7 干净（Samuel Johnson 肖像图＋出处齐全；除问题 3、4、5）；P8 答案区流至 y≈2571，页脚上方无侵入，MODEL 框与国会图书馆主阅览室图＋出处齐全（除问题 6）。无溢出／重叠／压页脚／图片缺出处。

## 工作记录

- scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-zh-tw-round1-cont/`（gates/ 重跑输出、qc-p1-tip.png、qc-p1-inbrief.png、qc-p6-tip.png、build-zh-tw.log 副本）。
- 本轮只校对，未改源码、未渲染、未取渲染锁、未 commit、未 push、未跑 `node lint.mjs --write`、未手改 `index.json`。
