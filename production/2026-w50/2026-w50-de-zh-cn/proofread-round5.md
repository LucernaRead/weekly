# 校对报告 Round 5 — 2026-w50-de-zh-cn（德语目标 · 简体中文读者）

- 版：`2026-w50-de-zh-cn`，VOL.7，刊期 2026-12-07–2026-12-13
- 校对轮次：Round 5（2026-12-05 UTC，独立全量；fix3 修复后的一整轮重校）
- SOP：本地版 `SOP.md`（323 行，已通读；校对标准 §8）
- 既往报告：`proofread-round1.md`（2026-12-01）、`proofread-round3.md`（2026-12-02）、`proofread-round4.md`（2026-12-04）；`FIX3-LOG.md`（2026-12-05 04:43 UTC）、`FIX1-LOG.md`（2026-12-05 11:48 UTC，独立复核）
- 校对方式：只读；三产物 SHA 核对 + `.text.md` 全文通读 + 150 题逐题重推 + 日期星期 `date -d` 核对 + 事实外部新鲜核实 + freeze/p8/occlusion/boxtitle/spill/文字层/字号门禁独立重跑 + 8 张卡面逐张目检 + 全版中词断行扫描
- 工作日志与中间文件：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-zh-cn-round5/`（`gates/` 门禁输出、`gates_round5.py`、`frag_scan2.py` + `frag_scan2.log`）
- 纪律：未动 weekly-git 的 git 状态（无 add/commit/push/reset/stash/rebase，未跑 lint --write，未改 index.json）；未改版源码，未重渲染，未取渲染锁。

## 结论：定稿

**问题 0 项。**按 SOP §8.4，一整轮全量校对零问题，本版定稿。

---

## 0. 产物 SHA 核对（与任务给定值逐项一致）

| 产物 | 大小 | SHA-256 | 核对 |
|---|---|---|---|
| print `Die-Lucerna-VOL7-de-zh-cn.pdf` | 15,658,941 B | `998866036ccea99cd765e8c32aa39dbbb98cc8771876aa2b2e4eaa1ade511d59` | ✅ 一致 |
| web `Die-Lucerna-VOL7-de-zh-cn-web.pdf` | 2,002,611 B | `04ab91da9382afb67e00a9aa0c7fe21e00ea9fd58a67102fe7b58c258a2ff7ba` | ✅ 一致 |
| `2026-w50-de-zh-cn.text.md` | 46,087 B / 1195 行 | `c26b9697013d1bdfd86bdaeda40d6ef6f039915e73cdf25cd67e424b71e7ea17` | ✅ 一致 |
| `ABSTRACT.txt` | 334 B | `b87ca80ca87a2d7814fad067554fca8edff24bae8092de1e12b667294aec398f` | ✅ 与 KIT 一致 |

注：`.text.md` 行数实测 1195（round4 写 1196，系计数口径差）；SHA 与任务值逐字节一致，内容未动。

磁盘：`/home/hatch` 100G/150G（67%），写盘正常，无 EDQUOT。

---

## 1. 问题清单

**无。0 项。**

---

## 2. 重点复核：round4 唯一问题（P2 `kündigen` 断词）——已修净，五层在位

| 层 | 证据 |
|---|---|
| ① 源码 | `content12.py:174` gloss 原文未动（`kündigen：结束合同`）；`svglib.py:365–366,395–396` 拉丁定义已扩到带重音字母（`_LATIN = "A-Za-zÀ-ÖØ-öø-ÿĀ-ſ"`） |
| ② SVG | `svg/p2-leben.svg`：`kündigen` 整词出现 6 次；注释框第 1 行末 `das Abo：按月订的月票 ·`、第 2 行行首 `kündigen：结束合同 ·`；全版 SVG 无 `· kü`（0 命中）、无独立 `ndigen` 元素（全部 `ndigen` 命中均为 `kündigen`/`Kündigen` 词内） |
| ③ print PDF | `pdftotext -layout` P2 第 151 行 `kündigen：结束合同 ·`；全页 `· kü` 0 命中、` ndigen` 0 命中 |
| ④ web PDF | 与 print 逐页逐字节相同（见 §6），同上 |
| ⑤ `.text.md` | 第 197 行 gloss 整串在位（含 `kündigen：结束合同`）；SHA 与 fix2 相同 |

**全版中词断行扫描（本轮自写 `frag_scan2.py`）**：口径 = 行末拉丁碎片 + 次行首续接，两段各自不成词、拼合后成词典词（词表取本版 `.text.md` + core-de `.text.md` + 两版 16 张 SVG 全词）；**本版 8 页 + core-de 8 页均为 0 对**。freeze diff 机器佐证：`latin_added_total` 230（round4 为 231，−1 恰为 `· kü`/`ndigen` 碎片对合为整词）；unexpected 拉丁串含整词 `kündigen`，无碎片。

---

## 3. 前轮问题逐项复核（自己重验，不抄结论）

| 前轮问题 | 重验结果 |
|---|---|
| round1 问题 1：P2 三处 `Mittwoch, dem 10. Dezember` | ✅ 已修净。print 文字层 P2 三处均为 `Donnerstag`（正文 `muss bis Donnerstag, dem 10. Dezember, kündigen` / 右栏框 `Kündigen bis Donnerstag, 10. Dezember!` / Achtung 段 `bis Donnerstag, dem 10. Dezember, bei der Bahn sein`）；卡面 P2 三处肉眼可见；全期 `Mittwoch` 残留仅合法处（P1 `Dienstag und Mittwoch, 8./9. Dezember`；P5/P8 `Mittwoch, dem 2. Dezember` Wrapped 预测，见 §5）；`date -d`：2026-12-10 确为星期四 |
| round1 问题 2：P7 工具箱 `die Kerze = 蜡做的光` | ✅ 已修净。`.text.md` P7 与卡面 P7 工具箱均为 `die Kerze = 蜡烛`；freeze diff 移除串含核心旧串 `die Kerze = ein Licht aus Wachs`（已被替换） |
| round3 唯一问题：P2 UND SIE 写作提示无中文翻译 | ✅ 已修净，五层全在位：源码 `content12.py:204–210` 翻译段落；SVG 翻译行在框内；print/web P2 文字层各命中 1 次；`.text.md` 命中 1 次（`你有德国月票吗？取消还是继续？想买什么礼物？用德语写两句话发给我们。`）；卡面 P2 框内德语提示 + 中文翻译齐全 |
| core fix1–fix4 | ✅ 逐项重验在位：fix1 见上；fix2 E1 预算句 + P7 新引句 `Wer 560,92 zitiert, zitiert einen alten Stand.`（P6 卡面与正文在位）；E2 德国杯 `Das Achtelfinale wird am 1. und 2. Dezember gespielt`（P4 在位）；E3 联邦参议院 `Freitag, dem 18. Dezember` + Q91 键 A（P6 在位）；E4 `der Pfeil — der Wurfpfeil`（P5 JUGENDWÖRTER 卡面在位）；fix3 手球 `spielt am Freitag, dem 4. Dezember`，`spielte` 全期仅 Q118 选项 C 一处；fix4 boxtitle 门禁 0 DEFECT（见 §6） |
| p8 compare 状态（fix1 时为 CLEAN） | ✅ 本轮仍为 **CLEAN**（missing=[]，extra=[]，keydiff=[]；见 §6）。注：fix3/round4 时为 EXTRA_ONLY（extra=[150]），现 core-de P8 亦印有 `150. offene Aufgabe (frei bewerten)`，extra 随之消失；属更干净的结果，非问题 |

---

## 4. 150 题逐题重推：150/150 答案键核实无误

方法：不抄答案附录，逐题按正文/图表/语法规则独立重推，再与 P8 答案附录及 `.text.md` 答案区逐项比对。

- 题干编号 1–150 齐全（行首编号 137 个 + 连线组 25–28 / 52–55 / 141–144 + Q150 开放作文）；答案附录 1–150 键齐全，150 个 distinct，无重复、无缺号；MUSTER 范文实测恰好 **100 词**（逐词数过）。
- **150/150 一致，0 出入**。重推要点（全量核对，抽样列出）：
  - P1：Q1 dritte / Q2 12. Dezember / Q3 13. Dezember / Q4 555,94 / Q5 0,1 / Q6 die Slowakei / Q7–10 B/C/A/C。
  - P2：Q11–20 全按正文重算（63+3,80=66,80；3,80×12=45,60；13.12−2 天=11.12；20.12−13.12=7 天；Aachen 1.257）；Q25–28 连线 b/d/a/c，与卡面 P2 选项顺序逐项核对一致（a. Ja sagen… / b. die monatliche Fahrkarte… / c. eine Frage… / d. einen Vertrag beenden）。
  - P3：Q29–46（含 36+Schamasch、Advent=Ankunft、Kerzenkranz、10.12）全部一致。
  - P4：Q47–64（Dortmund 24 分居首、CL Dortmund 10 分、比较级 mehr/später/früher/mehr、赛程表时刻 20.30/18.30/18.00/15.30/19.30）全部一致；Q52–55 连线 b/d/a/c，与卡面 P4 选项顺序逐项核对一致。
  - P5：Q65–82（Wrapped 2.12、截至 11 月中旬、18 集、0 候选人、至少九名德国人、sollen 改写、Q81 Falsch 因丛林营 2027 年 1 月）全部一致；Q75 `Pfeil (飞镖)` 三方一致。
  - P6：Q83–100（票价史 49/58/63/66,80；差额 +3,80/+5/+9；555,94 亿；现行 2,05 欧分；Bundesrat 日期已定；Q93 wurde / Q94 ob / Q95 sucht / Q96 beginnt；Q97–100 Haushalt/Stromsteuer/Mindestmaß/Kilowattstunden）全部一致。
  - P7：Q101–112（leuchtet / an / Kerzen / dunkel / Adventskranz / Weihnachtsmarkt / Stromsteuer / Deutschland+Ticket / soll / würde / ob 从句 / B）全部一致。
  - P8：Q113–150（zündet…an / endet / backt / schaut / beginnt / spielt / wird / denkt…nach；Q121–132；排序题 133–136；改写题 137–140，含 Q139 主动态 `Der Staat senkt die Stromsteuer 2027 auf 0,1 Cent`，与 P7 纠错诊所 sinken/senken 教学一致；Q141–144 连线 b/c/d/a，与卡面 P8 选项顺序逐项核对一致；对话题 145–149 zünde/machst/warte/backe/gehe；Q150 开放题）全部一致。
- P7 `SÄTZE DER WOCHE` 8 句引文逐句与正文原文机器比对，**8/8 逐字一致**（含页码与级别标注，含新引句 `Wer 560,92 zitiert, zitiert einen alten Stand.`，Seite 6 · B2）。

## 5. 日期、数字、事实核对

- **星期–日期**：全文提取 `星期，dem 日. 月` 配对 14 个唯一组合（Mittwoch 2.12、Freitag 4.12、Sonntag 6.12、Dienstag 8.12、Mittwoch 9.12、Donnerstag 10.12、Freitag 11.12、Samstag 12.12、Sonntag 13.12、Freitag 18.12、Sonntag 20.12、Montag 21.12、Freitag 27.11、Montag 30.11），`date -d`（TZ Europe/Berlin）逐一核对，**0 不符**；周计划缩写 Mo–So 07.12–13.12 七项全对；`Dienstag und Mittwoch, 8./9. Dezember` 与 8.12 星期二、9.12 星期三一致；降临节主日 11-29/12-06/12-13/12-20 均为周日；23.12 星期三、24.12 星期四、2027-01-01 星期五与正文表述一致。
- **算术**：66,80−63=3,80；3,80×12=45,60；58→63=+5；49→58=+9；316+260=576（无弃权票）；20,50 €/MWh=2,05 ct/kWh、1 €/MWh=0,1 ct/kWh；含增值税减负 (2,05−0,1)×1,19≈2,3 ct；3.500 kWh 例算 3.500×0,0195×1,19≈81 €；555,94−31,40=524,54（2026 年预算）；Chanukka 1+2+…+8=36 支+Schamasch；16 个联邦州 = 5（12 月 21 日放假）+10（12 月 23 日）+Bayern（12 月 24 日）；13.12+7 天=20.12；13.12→24.12 为 11 天。全部正确。
- **事实外部新鲜核实（2026-12-05 当日检索，多源）**：
  - **预算**：联邦议院 2026-11-27 90 分钟终辩后通过，555.94 Mrd €，316:260，零弃权，+31.40 Mrd €；560.92 为预算委员会 Beschlussempfehlung（Drucksache 21/9062）旧数，非决议——与本报定性一致。注：317 票为表决当场误报、联邦议院已正式更正为 316（bundestag.de 官方记录；dpa 更正通告），本报 316 正确。
  - **电力税 / 联邦参议院**：2.05→0.1 ct/kWh（欧盟最低），仅 2027 年、至 12-31，含增值税减负约 2.3 ct；联邦参议院下次全会 2026-12-18，法案无需其同意、仅可异议；配套法含糖税（2028-01-01 起）与烈酒税 +20%（1.303→1.564 €/hl）——与 P6 一致。
  - **德甲**：第 11 轮后积分榜恰为多特 24 / 拜仁 23 / 弗赖堡 23 / 莱比锡 22 / 勒沃库森 22（bundesliga.com 多快照一致）；第 13 轮赛程 12-11–13 与 P4 赛程表全部一致。注：拜仁第 12 轮后已 26 分，本报表明确标为“第 11 轮后”，无冲突。
  - **欧冠**：第 5 轮后多特 10 / 拜仁 8 / 斯图加特 7 / 莱比锡 6；第 6 轮拜仁–斯拉维亚、曼联–莱比锡 12-08，多特–国米、斯图加特–里尔 12-09，均为 21:00 CET（沿用 round3/round4 已核实，历史数据未变）。
  - **女子手球欧锦赛**：德国–瑞典 12-04 周五 18:00 布拉迪斯拉发 F 组，德国 29:23 胜（Antje Döll 队长、进 6 球）；德国–塞尔维亚 12-06 周日、–斯洛伐克 12-08 周二，均为 18:00；半决赛 12-18、决赛 12-20 卡托维兹；主轮在卡托维兹。注：德–瑞赛果已出，本报写作时未出且正文只写“结果见 VOL.8”，无冲突。
  - **飞镖世锦赛**：2026-12-11–2027-01-03，Alexandra Palace，首次启用 Great Hall，每场 5,000+ 观众（原约 3,200），Littler 卫冕，九名德国选手（创纪录）；开幕夜 12-11 20:00 CET，与 P4 赛程表一致。
  - **光明节 2026**：12-04 周五日落至 12-12 周六夜幕；第八支蜡烛 12-11 周五；跨两个安息日；36 支 + Schamasch（Hebcal 等多源一致）。
  - **Spotify Wrapped 2026（本轮新增实证）**：已于 **2026-12-02 星期三**正式发布（多源一致），统计窗口 2026-01-01 至 11-15（“约 11 月中旬”）；本报写作时表述为明确预测（“ausdrücklich eine Prognose”），预测已应验，无事实问题；Q65/Q66/Q128 答案（2.12 / 截至 11 月中旬）与实测一致。
  - **其余沿用 round3/round4 已核实项**（历史事实，核实结论未变）：丛林营第 20 季 2027-01、18 集，RTL 未确认任何人选，Bild 点名三人本报以 `sollen` 正确表述为未确认传闻；`Der Kater mit Hut` 德国院线 2026-12-10；德国月票 63→66.80 € 自 2027-01-01，取消截止 2026-12-10，10 月 15 日前订户须于 11 月 30 日前明示同意（bahn.de / deutschlandticket.de，本轮重验一致）；德国杯八分之一决赛 2026-12-01–02；冬季两项 Le Grand-Bornand 12-10–13、Hochfilzen 12-04–06；学校假期 5/10/1 州分布（KMK 校历）；Antje Döll 为德国女足手球队长；“约 60% 用 KI 工具找礼物”（Google Shopping Report 2026）；纽伦堡圣诞市场搜索量 1,345/1,257/1,236（Ferienwohnungen.de）。均无误。
- **TO-FILL 计数**（`.text.md`，与 round4 一致）：`stehen noch aus` 3；`erscheinen in VOL.8` 6；`voraussichtlich` 8；`Auslosung` 0；`nach dem 11. Spieltag` 2；`ein Termin stand nicht fest` 0。
- **摘要**：ABSTRACT.txt 单行简体中文，334 B，无 ASCII 双引号，5559.4 亿欧元换算正确，提及 150 道练习与 A2–B2 分级。

## 6. 德语正文 vs core-de 零漂移；简体中文讲解层

- **freeze diff（core-de SVG vs 本版 SVG）**：新增 CJK **2174** 字（与 round4 完全一致）、新增 Latin 串 230（round4 为 231，−1 恰为碎片修复）；移除串 275 条逐项核查，全部是核心德语注释/练习指令/家具被中文讲解层替换（P1 词表德语释义、P2–P8 练习德语指令、P7 金句德语译文、P8 答案德语简析等），**无一条德语正文（文章、标题、题干）被移除或改动**；P7 移除串含 `die Kerze = ein Licht aus Wachs`（核心旧释义，已替换为 `die Kerze = 蜡烛`）。
- **简繁各自原生**：全文繁体字扫描 **0 命中**（讓/說/國/學/會/來/時/實/對/開/關/長/門/問/題/報/電/視/發/頭/蘭/萬/與/興/擔/據/歡/觀/價/認/話/語/讀/誰/邊/還/進/遠/適/選/體/麵/點）；讲解层各自独立撰写，无互译。
- **讲解层抽查**：P1–P8 全部讲解条（`讲解｜`/`译注｜`、UND SIE? 译文、金句译文、工具箱、答案注）逐条对照德语原文，词义准确、级别适配，无漏译、无错译。
- **P6 数字框与图表**：`DIE ZAHLEN` 五项（555,94 / 316:260 / 0,1 / 4,98 / 66,80）与正文逐字相同；票价柱状图 49/58/63/66,80 与正文一致，柱长与数值成比例。
- **图片说明**：6 幅图说全部进 `.text.md` 且为简体中文，credit 行保留原文；图说内容与图片相符（P1 纽伦堡圣诞市场石版画、P3 银烛台、P4 头球、P5 1903 年降临节日历、P7 国会图书馆阅览室、P8 1905 年足球），授权信息与 KIT 一致（公版/CC0）。

## 7. 门禁独立重跑结果（全部只读重跑，输出见 scratch `gates/`）

| 门禁 | 结果 |
|---|---|
| SHA 核对（print/web/text/ABSTRACT） | ✅ 与任务给定值逐项一致（见 §0） |
| `freeze.py baseline`（本版自复现） | ✅ **8/8 SVG 字节一致** |
| `freeze.py baseline`（core-de 自复现） | ✅ **8/8 SVG 字节一致** |
| `freeze.py diff`（core vs 本版） | ✅ 新增 CJK 2174、新增 Latin 230；移除串全为讲解层替换（见 §6） |
| `p8.py extract`（本版 P8） | ✅ **150/150 keys**，noted 150 |
| `p8.py compare`（核心 vs 本版） | ✅ **CLEAN**，missing=[]，extra=[]，keydiff=[]（fix1 时亦为 CLEAN；fix3/round4 时 EXTRA_ONLY extra=[150]，现核心侧已补该注） |
| `occlusion_audit.py`（本版 svg/） | ✅ 自检 PASS；**0 flags** |
| `boxtitle_check.py` | ✅ **0 DEFECT，0 OBSERVE**（35 titles，302 body lines） |
| `spill_sweep.py` | ✅ **0 SPILL，85 OBSERVE**（与既往轮次相同的 85 项，已裁定非溢出） |
| print/web 文字层（pdftotext -layout） | ✅ 各 **103,245 B**，字符多重集差 **0**；逐页逐字节相同（p1 11,943 / p2 11,591 / p3 11,515 / p4 11,022 / p5 10,364 / p6 11,297 / p7 11,156 / p8 24,357 B） |
| P8 最小字号（PyMuPDF） | ✅ print 与 web 均为 **9.75pt**（恰为下限，与核心同；全版最小字号亦为 9.75pt），各 8 页 |

注：`tools/gates.py` 为 W47-nl 专用脚本（路径硬编码 W47），不适用于本版；本轮以自写驱动 `gates_round5.py` 调同一批 canonical 工具逐项重跑，覆盖全部门禁内容。未重跑 `run.py` 渲染（任务红线）。

## 8. P1–P8 逐版目检（cards/ PNG，1950×2700）

- P1：干净。头版、问题栏、本期内容、词汇条、图说、BLITZQUIZ Q7–10 均在位，无溢出、无遮挡；页脚 `第1版／共8版`。
- P2：版式干净；**注释框修复处确认——第 1 行 `译注｜das Abo：按月订的月票 ·`、第 2 行 `kündigen：结束合同 ·`，整词完整，框内 6 行齐全、框底留白正常**；Donnerstag ×3 在位；UND SIE 框中文翻译在位、框底留白与下框间距正常；练习 11–28 在位。
- P3：干净；`Am Donnerstag, dem 10. Dezember` 在位；烛台图与图说在位；练习 29–46 在位。
- P4：干净；赛程表 11 行与正文一致；头球图与图说在位；练习 47–64 在位。
- P5：干净；周计划 Mo–So 七项全对；`der Pfeil — der Wurfpfeil` 在位；降临节日历图在位；练习 65–82 在位。
- P6：干净；数字框、票价柱状图（柱长与数值成比例）均正确；Q91 选项 A `Der Termin steht fest` 在位；练习 83–100 在位。
- P7：干净；金句 8 条、纠错诊所 4 组、读者来信披露句（中文）、阅览室图均在位；`die Kerze = 蜡烛` 在位；练习 101–112 在位。
- P8：密集但完整；练习 113–150、MUSTER 范文、答案区 1–150 均在页内，无溢出；1905 年足球图在位；最小字号 9.75pt。

## 9. 已核查、不构成问题的事项（备查）

- P5 “Alle fünf Ausgaben seit 2021 erschienen an einem Mittwoch zwischen dem 29. November und dem 4. Dezember”：指历年发行星期规律，2021–2025 年 Wrapped 均在星期三发布；2026 年预测 12 月 2 日星期三已应验（本轮实测：Wrapped 2026 确于 12 月 2 日发布），不是指定日期配对错误。
- P2/P5 “Oft gesucht: PlayStation 5, iPhone 18 Pro, Nintendo Switch 2”：表述为搜索热度（非在售声明），未声称 iPhone 18 Pro 已上市；不作问题计。
- 核心 ABSTRACT.txt 的 `555.94 亿欧元` 少 10 倍：核心文件旧写法，本版已正确写为 5559.4 亿欧元；核心文件未动，留待核心方处理。
- 预算赞成票 316 vs 317：317 为表决当场误报、联邦议院已正式更正为 316，本报 316 与官方记录及多源主流一致，不构成问题。
- p8 compare 由 EXTRA_ONLY 变 CLEAN：核心侧补上了第 150 题开放作文印刷注，extra 消失；missing/keydiff 始终为 []，不构成问题。
- P2 注释框 `der / Preisindex` 跨行：整词换行，合法；与 round4 的词中断行不同。
- 德–瑞手球 12-04 赛果（德国 29:23 胜）与拜仁第 12 轮后积分（26 分）均为本报截稿后新出结果；本报相关表述分别为“结果见 VOL.8”与“第 11 轮后”，无冲突。

---

*报告文件：`proofread-round5.md`（本版目录内）。中间文件：`scratch-de-zh-cn-round5/`（gates_round5.py、gates/ 全部门禁输出、frag_scan2.py、frag_scan2.log）。*
