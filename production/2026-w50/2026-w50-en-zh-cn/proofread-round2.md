# 独立校对 Round 2 — 2026-w50-en-zh-cn

- 版：`2026-w50-en-zh-cn`（目标语 English，读者母语 Chinese (Simplified)），VOL.7，2026-12-07–13 刊期
- 校对员：独立校对（round2），2026-12-02（第十五任恢复协调员派出，补空出槽位；只读校对，未改源码、未渲染、未取锁、未 commit/push、未跑 `lint --write`、未手改 `index.json`、未直接 import 本版 `content*.py`）
- 校对范围：本版全部内容（150 题、8 版、全部事实与日期、机械门禁、英语目标语层与简体中文讲解层），重点复核 fix1 的 F1–F4 在源码、SVG、print/web PDF、`.text.md` 五层落地
- 依据：`SOP.md`（本地版 commit 1462daca；git fetch 失败，以本地版为准）；`proofread-round1.md`（F1–F4）；`hidden_files/w50/scratch-en-zh-cn-fix1/FIX1-LOG.md`（§八 P1 已关闭）

## 结论：定稿

**本轮全量校对零新问题。fix1 的 F1–F4 已在源码、SVG、print PDF、web PDF、`.text.md` 五层全部落地，旧串五层均为 0 命中；其余核查（150 题、日期、事实、8 卡、全部机械门禁、讲解层）全部通过。**

按 SOP §8，一整轮全量校对零问题即算定稿。round1 的 6 项继承项（K1–K6）本轮逐项复核，均与 round1/fix1 记录完全一致，无变化、无新增；其处置仍按既有记录（K1 付印前补填；K2–K6 为 core 继承项/已知项，非本版可改，不阻定稿）。另有一处与 K6 同类的观察项（O1，P2 日历分隔符，core 原文），见 §八。

---

## 一、三产物 SHA 核实（与简报给定值逐字节一致，无需报停）

| 产物 | SHA-256（实测） | 简报给定 | 大小 | 页数/行数 |
|---|---|---|---|---|
| Print PDF `The-Lucerna-VOL7-en-zh-cn.pdf` | `3aef67a338e06939724ab35ae603659a7ac0c0ac07ce6215db439deb2292d888` | 一致 | 17,850,929 B | 8 页，1462.5×2025 pt |
| Web PDF `The-Lucerna-VOL7-en-zh-cn.web.pdf` | `9aa34b4902cd766b08b0e8c731cfc47506d9b93c74627d338a28ca9935119460` | 一致 | 1,975,678 B（< 7 MB） | 8 页，1462.5×2025 pt |
| Text `2026-w50-en-zh-cn.text.md` | `ce317fae5794f0b338986ee68ba24eb14ce9186556c6eccf701bfe2bbfd775e7` | 一致 | 52,175 B | 1,333 行 |

另核：core 指纹未动（print `d7ae494e…af4d`、web `70fe3ccc…b924`、core text `e253ba97…f88`，与 KIT 一致）；freeze baseline 复现时 core SVG 跑后复核无改动。

## 二、fix1 F1–F4 五层落地核验（本轮独立重跑，非复用 fix1 结论）

方法：源码 grep + SVG 节点级核查（按基线 y 分组，run 切分按同行合并）+ `.text.md` 全文 grep + 两版 PDF 全文提取（PyMuPDF逐页定位）。

| # | 位置 | 源码 | SVG | print PDF | web PDF | `.text.md` | 卡片目检 |
|---|---|---|---|---|---|---|---|
| F1 | P1 提示行 | `content12.py:48` 新串在位 | P1 y=1040.05 同行两 run：`a shortlist = ` + `名单。`，句号贴行尾 | p1 新串 1 处 | p1 新串 1 处 | `:55` 新串在位 | P1 卡：`提示：to vote = 选择；a shortlist = 名单。` 一行到底，无孤儿 |
| F2 | P6 提示行 | `content56.py:176` 新串在位 | P6 y=880.58 单节点 `直到要付它。` | p6 新串 1 处 | p6 新串 1 处 | `:757` 新串在位 | P6 卡：一行到底，无孤儿 |
| F3 | P7 金句栏眉 | `content7.py:48` 新串在位 | P7 y=1167.54 同行三 run：`金句（原句）` + `——` + `学会它们，你也能这样写。` | p7 新串 1 处 | p7 新串 1 处 | `:825` 新串在位 | P7 卡：一行到底，无孤儿 |
| F4 | P7 Readers' Corner | `content7.py:103` 新串在位 | P7 y=1001.62 `起刊登读者来信。截稿`（句号行中）；y=1035.06 续行行首为 `时`，非标点 | p7 新串 1 处 | p7 新串 1 处 | `:903` 新串在位 | P7 卡：三行均无行首句号 |

- 五层旧串 0 命中：`a shortlist = 最终名单。` / `不得不付它` / `本报原句` / `刊登真正的读者来信` 在源码、SVG、两版 PDF、`.text.md` 中均为 0 处。
- 合法保留未被误改：Q103 练习 gloss `shortlist = 最终名单`（`content7.py:70`，`.text.md:1239`）完好保留 1 处；F4 第二处 `真正的来信将自VOL.8起刊登`（SVG y=1101.94、`.text.md:903`）保留在位；`AN EXAMPLE LETTER` 段 `真正的来信`（SVG y=1277.82）亦在位。
- 孤儿标点全扫（`orphan_scan.py`，8 个 SVG）：**“。”孤儿 0 处**；行首标点共 24 处，与 fix1 的 `orphan-post.json` 逐项相同（集合相等），首字符全部为 “—”（P8 分隔符 `— 第N版 —` 8 处、金句出处 `—— From page N` 9 处、英文破折号续行 7 处），无新增、无其他行首标点（，。；：！？））。

## 三、150 题逐题重推

方法：以 core registry（`hidden_files/w50/scratch-en/registry.json`，150 条）为基准，逐题对照 `.text.md` 题面、文章、图表与 P8 答案附录重推；另全文通读 `.text.md` 1,333 行。

- 编号：答案附录 1–150 连续，无缺号、无重号；按页 10/17/18/18/18/18/12/39，与 registry 一致；按级 A2 59 / B1 67 / B2 24，与 registry 一致。
- 答案键：**150/150 与 registry 一致**（Q150 除外：开放写作题，键由 core 英文译为中文，合法；其余 149/150 逐字一致，0 差异）。
- 题面行数：`EXERCISE:` 116 行 + `MATCH:` 40 行 = 150 题构成（配对题 20 题占 40 行；完形 Q112–119 与对话 Q145–149 为行内空，写作 Q150 为 H 节；116 = 150 − 20 − 8 − 5 − 1，吻合）。
- 选择题键位分布（51 题：选择 45 + 读图表 6）：A 12 / B 14 / C 13 / D 12，均衡，无一字母超 27%。
- 配对映射逐组核对无误：Q24–27（timetable→c、seat→a、frost→b、parcel→d）、Q38–41（chart→b、single→d、stream→a、showstopper→c）、Q56–59（try→b、scrum→d、host→c、bid→a）、Q74–77（defend→c、treble→b、checkout→d、Glitterball→a）、Q141–144（final→c、shortlist→d、timetable→b、try→a），与卡面印出的 a–d 定义逐一对应。
- 金句 8/8 逐字在位（出现次数 2, 2, 2, 2, 2, 2, 3, 2；第 7 句 3 次，含 P8 范文），与 core 记录一致。
- 写作范文 97 词（按 KIT 口径不计破折号；按空格切分 99 词，含 2 个独立破折号 token），与 core 范文逐字相同，在 80–100 词目标内。
- 逐题重推中逐项验算的要点（均通过）：Q34 “opens”、Q37 “is”、Q42–45 过去时、Q47/Q52 85th minute、Q83 与 Q126 的 £443（2166−1723=443；443/1723=25.7%≈26%）、Q94 “rises”/Q95 “rise”/Q99 “rose” 时态、Q100–107 drills 词库 8 词各用一次（vote/charts/starts/shortlist/was/would/whether/streams）、Q108–111 改正错误、Q112–119 完形（主谓一致）、Q120–132、Q133–136、Q137–140 改写、Q145–149 对话（Q146 星期一、Q147 星期五、Q148 stamps 均与 Royal Mail 寄件日一致）。
- 数字验算：£6m/£3.6m=1.667（+67%）；700,000/7=100,000/天；练习账单 143×12=1,716，180−143=37，26%×143≈37.18；81−63=18 个百分点；treble 20=60、3×60=180。均与正文一致。

## 四、日期核实（`date -d`，Europe/London）

抽取 `.text.md` 中全部 “Weekday, Month DD” / “Mon, Dec 7” / “Sat Dec 12” 式日期，去重后 26 个，逐一 `date -d` 核验：**0 处不符**。其中：2026-12-13 星期日、12-07 星期一、12-12 星期六、12-18 星期五、12-21 星期一、12-24 星期四、12-25 星期五、11-24 星期二、11-25 星期三、11-28 星期六、11-29 星期日、11-30 星期一、2027-01-01 星期五、2027-01-03 星期日、2027-01-04 星期一、2027-01-05 星期二、2027-01-06 星期三，均与正文一致。

## 五、事实新鲜核查（2026-12-02 实测，多源；与 round1 同日独立重查）

- **SPOTY**：2026-12-13 星期日 17:45 Salford，BBC One + iPlayer；入围名单 12 月 7 日公布（截至今日尚未公布）；5/9 奖项公众投票；新设 BBC Men's Footballer of the Year，名单 Bellingham、Kane、Mbappé、Rodri、Yamal，投票 11 月 27 日 9am 截止；Kane 获 2026 Ballon d'Or。来源：BBC/sportinglife/oddschecker/tvradar。**与正文一致。**
- **Josh Kerr 3:42.66**：2026 年 7 月 18 日伦敦 Diamond League，3:42.66 破 El Guerrouj 保持 27 年的 3:43.13 英里世界纪录，World Athletics 11 月 9 日正式 ratified。来源：worldathletics.org、Al Jazeera、BBC。**与正文“3:42.66 world-record miler”一致。**（round1 未单列此项，本轮补核。）
- **Ofgem 能源上限**：2026-11-25 宣布，2027-01-01–03-31 上限 +26%，典型账单 £1,723 → £2,166（+£443），£100 补贴约 2,000 万户（英格兰 A–D 档），bands A–D 家庭 median 冬季账单实际上涨 £274（Nesta 分析：比去年冬天 +£274，补 £100 后仍差 £174）。来源：ofgem.gov.uk 官方通稿、Nesta、Resolution Foundation。**与正文一致。**（练习账单 £143→£180/+£37 为标注的练习数字，非官方数字，无误。）
- **Poundland**：2026-11-25（星期三）进入破产管理，AlixPartners（Kennedy、Imison、Wall），约 600 家店，10,000–11,000 个岗位有风险（正文 “more than 10,000” 涵盖），门店继续营业，业主 Gordon Brothers。来源：GlobalData / Retail Gazette / Insight DIY。**与正文一致。**
- **Nations Championship 决赛**：法国 40–34 南非，2026-11-29 星期日 Twickenham，半场 20–3，Attissogbe 第 85 分钟制胜达阵（非受争球，Dupont 策动），观众 64,017，法国升至世界第一。来源：ESPN/RugbyPass/Sporty/devdiscourse。**“85th minute” 与 “uncontested scrum” 多源 corroborated，与正文一致。**
- **WWC 2035**：2026-11-23 FIFA 非常代表大会以鼓掌方式确认，英格兰/北爱尔兰/苏格兰/威尔士联合主办，唯一有效申办，口号 “All Together”，48 队、104 场，FIFA 评分 4.3/5，19 档（初版）至 22 座球场（FA 终版名单）、16 城市。来源：thefa.com / FAW / UK Sport / Bury Times。**正文“19 to 22 stadiums in 16 cities”恰覆盖两版数字，与正文一致。**
- **Bake Off**：Moyin Odeniran，22 岁，Loughton, Essex，King's College London 政治经济专业、获 first，2026-11-24（星期二）决赛击败 Tom Whittaker 与 Mo Mahir 夺冠；三项挑战：citrus celebration cake、九个 crème brûlée doughnuts、British landscapes showstopper。来源：Channel 4 / BBC / Radio Times。**与正文逐项一致。**
- **I'm a Celebrity 决赛**：截至 2026-12-02，listings 仍指向 12 月 7 日星期一 21:00–22:40 ITV1，ITV 仍未正式确认；系列 11 月 16 日星期一开播，首次淘汰 11 月 30 日星期一（Leomie Anderson），Ade Adepitan 次日出局，Leigh Francis 迟到加入，AJ Odudu 回归，Ade Adepitan 首位轮椅使用者。来源：tvradar / cstonline / memorabletv。**正文的 hedged 写法（“listings say… ITV has not confirmed”）与现状完全相符。**（注：个别小报标题写 “confirmed”，正文依据为 TV guide 刊登，非 ITV 官方宣布；hedged 写法仍成立。）
- 其余事实（Strictly 半决赛 12 月 12 日、圣诞冠军单曲、影院票房、飞镖世锦赛、火车时刻表、邮政寄件日、学校假期、课程改革）无相反新鲜证据；均有 core 2026-11-30 的来源记录在 core KIT 中，本轮未发现过期或被推翻的陈述。
- TO-FILL 4 项截至今日均未产生结果（最晚的 Matchweek 15 在 12 月 12–14 日；SPOTY 名单 12 月 7 日、Strictly 名单 12 月 6 日、丛林决赛 12 月 7 日均未到），留空正确；付印前须补填并再校对（core KIT 要求，见 K1）。

## 六、8 版逐版看图（cards P1–P8 全 viewed）

- **P1**：刊头、头条条、TO-FILL T1/T3、SEARCHES、IN THIS ISSUE、WORD OF THE WEEK、IN BRIEF、TRY IT NOW、LIGHTNING QUIZ 均干净；F1 单行在位；页脚 `第1版／共8版`。除已知 K2 外无溢出、重叠、压页脚。
- **P2**：译注、SAY IT、DID YOU KNOW、AND YOU?、THE CALENDAR、练习 A–D 均干净；Q17 空格换行属已知排版模式。无溢出、重叠。
- **P3**：译注、FIVE SENTENCES 提示、COMING SOON、THE CAKE、图片与出处均干净；Q42/Q44 空格换行属已知模式；配对 a–d 与答案键一致。无溢出、重叠。
- **P4**：T4 盒、译注、提示、MATCHWEEK 15 边栏、图片与出处均干净；Q60–63 空格换行属已知模式；配对 a–d 与答案键一致。无溢出、重叠。
- **P5**：T2 盒、译注、提示、THE TREBLE、图片与出处均干净；配对 a–d 与答案键一致。无溢出、重叠。
- **P6**：译注、READ THE CHART、练习账单、THREE WINTER NUMBERS、WHAT IS A PRICE CAP? 均干净；F2 单行在位。无溢出、重叠。
- **P7**：6 个译注、语法栏、金句（8 句 + 出处）、THE DRILLS、ERROR CLINIC、TOOLBOX、READERS' CORNER、AN EXAMPLE LETTER、NEXT WEEK、Johnson 图片与出处均干净；F3、F4 单行/无行首句号在位。无溢出、重叠。
- **P8**：完形 A（含 112–119 选项表）、选择 B、阅读 C、句子 D、改写 E、配对 F（a–d 与答案键一致）、对话 G、写作 H 与范文、答案附录（分隔符 — 第1–8版 —）均干净；末行答案距页脚约 65px，无压页脚（见 K5）。无溢出、重叠。

## 七、机械门禁独立重跑（全部在本轮 scratch 下重跑，非复用 builder/fix1 日志）

输出：`hidden_files/w50/scratch-en-zh-cn-round2/gates/`（`freeze-baseline-r2.log`、`freeze-diff-r2.json`、`p8-extract-r2.json`、`p8-compare-r2.json`、`occlusion-r2.json`、`sweep-r2.log`、`boxtitle-r2.log`、`spill-r2.log`、`spill-core-r2.log`、`gates-r2-run.log`、`orphan-r2.json`、`gates-all-r2.log`）。

| 门禁 | 本轮独立重跑结果 |
|---|---|
| `freeze.py baseline`（core 自复现） | **8/8 SVG 字节一致**，core SVG 跑后复核无改动 |
| `freeze.py diff`（core vs 本版） | 与 fix1 的 `freeze-diff-zh-cn.json` **逐字节一致**：新增 CJK **1,738 字**、新增拉丁串 **182** |
| `p8.py extract` | noted set **101/150**，与 fix1 逐字节一致 |
| `p8.py compare`（vs core） | **EXTRA_ONLY**，missing=[]，extra 27 项（与 round1/fix1 同表，已裁定接受），keydiff=[150]（Q150 键已译中文，合法）；与 fix1 输出逐字节一致 |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全触发，clean 对照静默）；**0 flags**，core 0 flags，NEW vs core 0；与 fix1 输出逐字节一致 |
| 右缘/底缘 sweep（`sweep_one.py`） | **0 flags**（right>1890 或 y>2690） |
| `boxtitle_check.py` | 20 titles、234 body lines，**0 DEFECT，0 OBSERVE，0 marginal** |
| `spill_sweep.py` | 本版 **1 SPILL**（P1 +10.40px，见 K2）；core-en 同工具 **同样 1 SPILL**（同一盒、同一坐标），属继承项 |
| `gates_post.py`（全套） | **OVERALL: ALL PASS**：run_log_clean（HEAD/FLOW/BOXTITLE 0，TOTAL 150）；freeze repro 8/8；print/web 文字 8/8 页 posdiff=0 msdiff=0（P1 800/800、P2 864/864、P3 1006/1006、P4 826/826、P5 923/923、P6 1040/1040、P7 812/812、P8 1700/1700）；pdftotext print=web=48,180 B 完全一致；P8 答案区最小字号 **11.25pt**（中位数 11.25pt，425 spans，达 SOP §1.1 目标）；P8 级别徽章 core=本版={A2:6, B1:12, B2:4}；§1.1 SVG 审计 off-palette={}、无金色、stroked_rects=0、VOL.7=11（core 11）、paper_fills=8、footer_dot=0 |

## 八、英语目标语层与简体中文讲解层审计

- **Freeze-diff 分类**：与 fix1 输出逐字节一致，新增 CJK 1,738 字全部为讲解层（家具、译注、提示、练习说明、答案注释）；新增拉丁串 182 个与 round1 分类相同，无新增英文正文、无新增英文讲解；题干、文章、答案键的英文原文零删改（与 round1 的分类结论一致，F1–F4 之外零差异）。
- **讲解层对照**：译注词条逐一核对，词真实出现在正文里（抽查 22 个译注首词：timetable/seat/frost/parcel/chart/single/stream/showstopper/try/scrum/host/bid/defend/treble/checkout/Glitterball/vote/shortlist/price cap/bill/gap/final，正文出现 3–46 次，无悬空注释）；P7 词条、语法规则中文说明与正文用例一致；Readers' Corner 中文译文与 core 英文逐句对应（VOL.6 承诺、截稿时无来信、VOL.8 起刊登、仅在提供姓名城市时署名）。
- **简繁独立**：讲解层逐字扫描繁体独有字，`.text.md` 与 8 个 SVG **0 命中**（唯一命中为简繁同形的“人”，非繁体独有字），讲解层为简体中文原生。
- **家具**：每版页脚 “The Lucerna　英语周报 VOL.7　正文英语　讲解简体中文” + “第{n}版／共8版”（8 版 SVG 节点实测在位）；译注前缀 “译注｜” 11 处（P2–P6 各 1 处、P7 6 处）、“提示：”6 处；P8 分隔符 “— 第{n}版 —” 8 处在位。
- **ABSTRACT.txt**：简体中文单行，314 B，无 ASCII 双引号，含真实主题（SPOTY、《舞动奇迹》、丛林决赛、飞镖世锦赛、圣诞冠军单曲、冬季能源账单）、刊名、VOL.7、A2–B2、150 道练习、简体中文讲解；与 KIT 记录一致。
- **残留扫描**：TODO/FIXME/“Note: Note”/SOP/insert.py/cover.json/Lorem/XXX/TBD 在 `.text.md` 中均为 0；“VOL.6” 1 处为 Readers' Corner 的合法引用（core 原文亦有）。

## 九、已知 core-en 继承项逐项复核（与 round1/fix1 记录完全一致，无变化）

- **K1 TO-FILL T1–T4（4/4 在位）**：T1（SPOTY 入围名单+获奖者，P1）、T2（Strictly 半决赛名单，P5）、T3（丛林决赛日期+获奖者，P1）、T4（Matchweek 15 赛果，P4），`.text.md` 中 `TO-FILL T1/T2/T3/T4` 各 1 处、`TO BE FILLED IN` 4 处。截至 2026-12-02，4 项结果均尚未产生（见 §五），留空正确；付印前须补填并再校对（core KIT 要求）。
- **K2 P1 spill +10.40px（在位，继承自 core）**：`spill_sweep.py` 在本版与 core-en 各跑出同一处：P1 盒 (1439.5, 1874.0, 422.5, 416.0) 底边 2290.0，末行 `Palace. (p. 5)` 基线 y=2300.4，低于盒底 10.40px。卡片目检确认：该行落在 IN BRIEF 米色盒外的白纸上，文字完整可读，与下方绿线及 LIGHTNING QUIZ 说明（y=2348）无任何重叠或碰撞。本版未改动该盒内容（英文正文与 core 逐字相同），溢出来自 core 版式本身。
- **K3 Q126 双正确答案（在位，继承自 core）**：P8 Q126 题干 “The energy bill rises by... A. 26% · B. £443 · C. £100”，键为 B；但正文同时写明 “the typical household bill rises by 26%” 与 “That is £443 more”，故 A（26%）同样正确。Registry 键 B、注 “the bill rises by £443” 与 core 一致，双正确属实。
- **K4 Q149 软歧义（在位，core KIT O5 已记录的已知非缺陷）**：对话 “See you (149)___! — Goodbye!” 键为 “tomorrow”，“soon” 同样可填（“See you soon!” 为惯用语）。与 W49 同类情况，core 明确列为已知、不改。
- **K5 P8 答案流 2571/2560（观察，非缺陷）**：本版 P8-keys 流末端 2571，超 2560 流限 11px（core 为 2493/2560；取自 fix1 渲染日志，本轮未重渲染）。卡片底缘目检：末行答案基线 y≈2558.8，距页脚基线 2624 约 65px，无压页脚；occlusion 审计 0 flags（无文字进入 y>2580 页脚带）。属流限小超，不构成可见缺陷。
- **K6 刊头分隔符 “·”（观察，非缺陷）**：刊头行 “英语周报 · VOL.7 · SPOTY · STRICTLY · THE JUNGLE” 用 “·” 分隔，系 core 家具原文（“ENGLISH WEEKLY · VOL.7 · …”）逐字继承，W50 其他 ×zh-cn 版亦同式；页脚、页码行已按 §1.1 用全角空格，无 “·”。
- **O1（本轮新增观察，非缺陷，与 K6 同类）**：P2 THE CALENDAR 盒内用 “·” 分隔条目（`Dec 13 — … · Dec 18 — …`）。该行为 core 英文原文逐字继承（freeze diff 证实 P2 零英文改动），非本版讲解层引入；与 K6 同属 core 家具标点习惯，记录备查，不阻定稿。

## 十、问题清单

**无。本轮全量校对零新问题。**（F1–F4 已于 fix1 修复并经本轮五层核验关闭；K1–K6/O1 为既有继承项/观察项，见 §九。）

---

## 附：核查输出位置

- 本报告：`production/2026-w50/2026-w50-en-zh-cn/proofread-round2.md`
- 独立重跑门禁与核查脚本：`hidden_files/w50/scratch-en-zh-cn-round2/`（`gates/` 全套门禁输出、`five_layer.py`、`verify_content.py`、`verify_dates.py`、`gates_post.py`、`orphan_scan.py`、`sweep_one.py`、`build-zh-cn.log`（fix1 渲染日志副本，供 `gates_post.py` 的 run_log_clean 门读））
- 本轮未改动任何源码，未渲染，未取锁，未 commit，未 push，未跑 `node lint.mjs --write`，未手改 `index.json`，未 `git add -A`；未直接 import 本版 `content*.py`（150 题重推以 registry + `.text.md` + P8 SVG 为准；F1–F4 源码核查仅用 grep 读行）。
