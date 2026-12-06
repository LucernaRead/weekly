# 校对报告 Round 4 — 2026-w50-de-zh-cn（德语目标 · 简体中文读者）

- 版：`2026-w50-de-zh-cn`，VOL.7，刊期 2026-12-07–2026-12-13
- 校对轮次：Round 4（2026-12-04 UTC，独立全量）
- SOP：本地版（`SOP.md` 与 `AGENTS.md` 已通读）
- 既往报告：`proofread-round1.md`（2026-12-01）、`proofread-round3.md`（2026-12-02）；无 round2 报告
- 校对方式：只读；三产物 SHA 核对 + `.text.md` 全文通读 + 150 题逐题重推 + 日期星期 `date -d` 核对 + 事实外部新鲜核实 + freeze/p8/occlusion/boxtitle/spill/文字层/字号门禁独立重跑 + 8 张卡面逐张目检 + 全版中词断行扫描
- 工作日志与中间文件：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-zh-cn-round4/`（`gates/` 门禁输出、`print-p*.txt` / `web-p*.txt` 文字层、`p2-gloss-crop.png` 缺陷放大图、`gates_round4.py`）
- 纪律：未动 weekly-git 的 git 状态（无 add/commit/push/reset/stash/rebase，未跑 lint --write，未改 index.json）；未改版源码，未重渲染。

## 结论：未定稿

**问题 1 项（轻微，排版）**：P2 讲解注释框内德语词 `kündigen` 被无连字符断行拆成 `kü / ndigen`。其余全部通过。按 SOP §8.4，零问题方可定稿，故本轮结论为未定稿。

---

## 0. 产物 SHA 核对（与任务给定值逐项一致）

| 产物 | 大小 | SHA-256 | 核对 |
|---|---|---|---|
| print `Die-Lucerna-VOL7-de-zh-cn.pdf` | 15,658,945 B | `715ab5d020fa228aee51ff5d970c0e9c89d7398e4ebc656bf73b0f122b69d7b7` | ✅ 一致 |
| web `Die-Lucerna-VOL7-de-zh-cn-web.pdf` | 2,002,602 B | `e9ff3203b9bc6c03c271d776882b53b956659b8bddefe8567bf47c8ef50d9de2` | ✅ 一致 |
| `2026-w50-de-zh-cn.text.md` | 46,087 B / 1196 行 | `c26b9697013d1bdfd86bdaeda40d6ef6f039915e73cdf25cd67e424b71e7ea17` | ✅ 一致 |
| `ABSTRACT.txt` | 334 B | `b87ca80ca87a2d7814fad067554fca8edff24bae8092de1e12b667294aec398f` | ✅ 与 KIT 一致 |

磁盘：`/home/hatch` 92G/150G（62%），写盘正常，无 EDQUOT。

---

## 1. 问题清单

### 问题 1（轻微 · 排版）—— P2 讲解注释框 `kündigen` 无连字符断词

- **位置**：P2 中栏底部 `译注｜` 注释框，第 1–2 行。
- **现状**：`das Abo：按月订的月票 · kü`（行末）/ `ndigen：结束合同 ·`（次行行首）。德语词 `kündigen` 被拆成 `kü` + `ndigen`，行末无连字符，读者看到的是两个碎片，词头本身在视觉上被毁坏；对 A2 学习者尤其不友好（注释框的作用正是认词）。
- **证据（四层）**：
  1. **卡面**：`cards/p2-leben.png` 目检可见；放大图存 scratch（`p2-gloss-crop.png`），`kü` 居行末、`ndigen：` 居次行行首。
  2. **SVG**：`svg/p2-leben.svg` 中 `· kü`（x=842.1，y=1325.46）与 `ndigen`（x=556.5，y=1355.18）为两个独立文本元素；注释框底 1484.18 之后无溢出。
  3. **print/web 文字层**：`print-p2.txt` 第 141–142 行（web 同）为 `译注｜das Abo：按月订的月票 · kü` / `ndigen：结束合同 ·`。
  4. **freeze diff 机器证据**：`latin_added_unexpected_total` 中仅有的两个碎片串正是 `· kü`（1 次）与 `ndigen`（1 次）。
- **范围核查**：按栏分组逐行扫描全部 8 张本版 SVG + 8 张 core-de SVG（行末拉丁碎片 + 次行首续接拼成词典词），**全版仅此 1 处**；core-de 为 0 处。注释框内另一处换行 `der / Preisindex` 是整词换行（合法），不计入。
- **严重程度**：轻微。无事实错误、无答案影响、无溢出遮挡；但属于德语排字硬错误（断词必须加连字符，如 `kün-digen`），且三轮前人均未发现，值得修净。
- **修复建议**：只动 P2 注释框的换行，不动正文。任选其一：(a) 缩短该行中文使 `kündigen：` 整词落到第 2 行行首；(b) 在 `wrap` 的 kinsoku  shedding 逻辑里禁止拆分拉丁词元（治本，同类隐患不再出现）。改后重渲染 P2 所在版并重校（按 SOP §8.4，修复后须再做一轮全量校对）。

---

## 2. 前轮问题逐项复核（自己重验，不抄结论）

| 前轮问题 | 重验结果 |
|---|---|
| round1 问题 1：P2 三处 `Mittwoch, dem 10. Dezember` | ✅ 已修净。print 文字层 P2 第 42/105/170 行均为 `Donnerstag`（`Kündigen bis Donnerstag, 10. Dezember!` / `muss bis Donnerstag, dem 10. Dezember, kündigen` / `Achtung: … bis Donnerstag, dem 10. Dezember, …`）；卡面 P2 三处肉眼可见；`Mittwoch` 全期残留仅合法处（P1 `Dienstag und Mittwoch, 8./9. Dezember`；P5/P8 `Mittwoch, dem 2. Dezember` Wrapped 预测）。`date -d`：2026-12-10 确为星期四 |
| round1 问题 2：P7 工具箱 `die Kerze = 蜡做的光` | ✅ 已修净。print P7 第 64 行与 `.text.md:927` 均为 `die Kerze = 蜡烛`；卡面 P7 工具箱在位；freeze diff 显示核心旧串 `die Kerze = ein Licht aus Wachs` 已被替换 |
| round3 唯一问题：P2 UND SIE 写作提示无中文翻译 | ✅ 已修净，五层全在位：源码 `content12.py:204–210` 翻译段落 + 框高公式（`-60` 修正）；SVG 翻译行基线 y=1198.54，框（y=936.89，h=322.65，底 1259.54）内留白 61px，下框 DIE ADVENTSZEIT 自 y=1285.54 起、间距 26px；print/web P2 文字层各命中 1 次；`.text.md` 命中 1 次；卡面 P2 框内德语提示 + 中文翻译齐全（`你有德国月票吗？取消还是继续？想买什么礼物？用德语写两句话发给我们。`），框底留白与练习区均正常 |
| core fix1–fix4（round3 表） | ✅ 逐项重验在位：fix1 见上；fix2 E1 预算句 + P7 新引句 `Wer 560,92 zitiert, zitiert einen alten Stand.`（P6 卡面与正文在位）；E2 德国杯 `Das Achtelfinale wird am 1. und 2. Dezember gespielt`（P4 在位）；E3 联邦参议院 `Freitag, dem 18. Dezember` + Q91 键 A（P6 在位）；E4 `der Pfeil — der Wurfpfeil`（P5 JUGENDWÖRTER 卡面在位）；fix3 手球 `spielt am Freitag, dem 4. Dezember`，`spielte` 全期仅 Q118 选项 C 一处（`.text.md:1075`）；fix4 boxtitle 门禁 0 DEFECT（见 §6） |

---

## 3. 150 题逐题重推：150/150 答案键核实无误

方法：不抄答案附录，逐题按正文/图表/语法规则独立重推，再与 P8 答案附录及 `.text.md` 答案区逐项比对。

- 题干编号 1–150 齐全（25–28、52–55、141–144 为连线组，150 为开放作文）；答案附录 1–150 键齐全，无重复、无缺号；MUSTER 范文实测恰好 **100 词**。
- **150/150 一致，0 出入**。重推要点（抽样）：
  - P1：Q1 dritte / Q2 12. Dezember / Q3 13. Dezember / Q4 555,94 / Q5 0,1 / Q6 die Slowakei / Q7–10 B/C/A/C。
  - P2：Q11–20 全按正文重算（63+3,80=66,80；3,80×12=45,60；13.12−2 天=11.12；20.12−13.12=7 天；Aachen 1.257）；Q25–28 连线 b/d/a/c 与正文一致。
  - P3：Q29–46（含 36+Schamasch、Advent=Ankunft、Kerzenkranz、10.12）全部一致。
  - P4：Q47–64（Dortmund 24 分居首、CL Dortmund 10 分、比较级 mehr/später/früher/mehr、赛程表时刻 20.30/18.30/18.00/15.30/19.30）全部一致。
  - P5：Q65–82（Wrapped 2.12、截至 11 月中旬、18 集、0 候选人、至少九名德国人、sollen 改写、Q81 Falsch 因丛林营 2027 年 1 月）全部一致；Q75 `Pfeil (飞镖)` 三方一致。
  - P6：Q83–100（票价史 49/58/63/66,80；差额 +3,80/+5/+9；555,94 亿；现行 2,05 欧分；Bundesrat 日期已定；Q93 wurde / Q94 ob / Q95 sucht / Q96 beginnt；Q97–100 Haushalt/Stromsteuer/Mindestmaß/Kilowattstunden）全部一致。
  - P7：Q101–112（leuchtet / an / Kerzen / dunkel / Adventskranz / Weihnachtsmarkt / Stromsteuer / Deutschland+Ticket / soll / würde / ob 从句 / B）全部一致。
  - P8：Q113–150（zündet…an / endet / backt / schaut / beginnt / spielt / wird / denkt…nach；Q121–132；排序题 133–136；改写题 137–140，含 Q139 主动态 `Der Staat senkt die Stromsteuer 2027 auf 0,1 Cent`，与 P7 纠错诊所 sinken/senken 教学一致；Q141–144 连线 b/c/d/a；对话题 145–149 zünde/machst/warte/backe/gehe；Q150 开放题）全部一致。
- P7 `SÄTZE DER WOCHE` 8 句引文逐句与正文原文比对，全部逐字一致（含页码与级别标注，含新引句 `Wer 560,92 zitiert, zitiert einen alten Stand.`，Seite 6 · B2）。

## 4. 日期、数字、事实核对

- **星期–日期**：全文提取 `星期，dem 日. 月` 配对 56 项（14× Sonntag 13.12、5× Samstag 12.12、6× Freitag 11.12、3× Donnerstag 10.12、3× Mittwoch 2.12 等），`date -d`（TZ Europe/Berlin）逐一核对，**0 不符**；周计划缩写 Mo–So 07.12–13.12 七项全对；`Dienstag und Mittwoch, 8./9. Dezember` 与 8.12 星期二、9.12 星期三一致；降临节主日 11-29/12-06/12-13/12-20 均为周日。
- **算术**：66,80−63=3,80；3,80×12=45,60；58→63=+5；49→58=+9；316+260=576（无弃权票）；20,50 €/MWh=2,05 ct/kWh、1 €/MWh=0,1 ct/kWh；含增值税减负 (2,05−0,1)×1,19≈2,3 ct；3.500 kWh 例算 3.500×0,0195×1,19≈81 €；555,94−31,40=524,54（2026 年预算）；Chanukka 1+2+…+8=36 支+Schamasch；16 个联邦州 = 5（12 月 21 日放假）+10（12 月 23 日）+Bayern（12 月 24 日）；13.12+7 天=20.12；13.12→24.12 为 11 天。全部正确。
- **事实外部新鲜核实（2026-12-04 当日检索，多源）**：
  - **预算**：联邦议院 2026-11-27 通过，555.94 Mrd €，316:260，零弃权，+31.40 Mrd €；560.92 为预算委员会 11-13 版本（非决议），与本报定性一致。注：个别二线来源写 317 票赞成，本报采用的 316 为联邦议院官方记录数（多源主流一致），不构成问题。
  - **电力税 / 联邦参议院**：2.05→0.1 ct/kWh（欧盟最低），仅 2027 年、至 12-31；联邦参议院下次全会 2026-12-18；配套法含糖税与烈酒税 +20%——与 P6 一致。
  - **德甲**：第 11 轮后积分榜恰为多特 24 / 拜仁 23 / 弗赖堡 23 / 莱比锡 22 / 勒沃库森 22（多源一致）；第 13 轮赛程 12-11–13 与 P4 赛程表全部一致。
  - **欧冠**：第 5 轮后多特 10 / 拜仁 8 / 斯图加特 7 / 莱比锡 6；第 6 轮拜仁–斯拉维亚、曼联–莱比锡 12-08，多特–国米、斯图加特–里尔 12-09，均为 21:00 CET。
  - **女子手球欧锦赛**：德国–瑞典 12-04 周五 18:00、–塞尔维亚 12-06 周日、–斯洛伐克 12-08 周二，布拉迪斯拉发 F 组；半决赛 12-18、决赛 12-20 卡托维兹；主轮在卡托维兹。注：德–瑞 12-04 当晚赛果（德国 29:23 胜）已出，本报写作时未出且正文只写“结果见 VOL.8”，无冲突。
  - **飞镖世锦赛**：2026-12-11–2027-01-03，Alexandra Palace，首次启用 Great Hall，每场 5,000+ 观众（原约 3,200），Littler 卫冕，九名德国选手（创纪录）；开幕夜 19:00 GMT = 20:00 MEZ，与 P4 赛程表一致。
  - **光明节 2026**：12-04 周五日落至 12-12 周六夜幕；第八支蜡烛 12-11 周五；跨两个安息日（Hebcal 等多源一致）。
  - **其余沿用 round3 已核实项**：Spotify Wrapped 2021–2025 五次均在 11-29 至 12-04 之间的星期三发布，2026 年 12-02 星期三在本报中明确表述为预测；丛林营第 20 季 2027-01、18 集，RTL 未确认任何人选，Bild 点名三人本报以 `sollen` 正确表述为未确认传闻；`Der Kater mit Hut` 德国院线 2026-12-10；德国月票 63→66.80 € 自 2027-01-01，取消截止 2026-12-10；德国杯八分之一决赛 2026-12-01–02；冬季两项 Le Grand-Bornand 12-10–13、Hochfilzen 12-04–06；学校假期 5/10/1 州分布（KMK 校历）；Antje Döll 为德国女足手球队长；“约 60% 用 KI 工具找礼物”（Google Shopping Report 2026）；纽伦堡圣诞市场搜索量 1,345/1,257/1,236（Ferienwohnungen.de）。均无误。
- **TO-FILL 计数**（`.text.md`，与核心逐项相同）：`stehen noch aus` 3；`erscheinen in VOL.8` 6；`voraussichtlich` 8；`Auslosung` 0；`nach dem 11. Spieltag` 2；`ein Termin stand nicht fest` 0。
- **摘要**：ABSTRACT.txt 单行简体中文，334 B，无 ASCII 双引号，5559.4 亿欧元换算正确，提及 150 道练习与 A2–B2 分级。

## 5. 德语正文 vs core-de 零漂移；简体中文讲解层

- **freeze diff（core-de SVG vs 本版 SVG）**：新增 CJK **2174** 字（= round3 的 2140 + etvous 翻译句 34 字，精确吻合）、新增 Latin 串 231；移除串逐页核查，全部是核心德语注释/练习指令/家具被中文讲解层替换（P1 词表德语释义、P2–P8 练习德语指令、P7 金句德语译文、P8 答案德语简析等），**无一条德语正文（文章、标题、题干）被移除或改动**；P7 移除串含 `die Kerze = ein Licht aus Wachs`（核心旧释义，已替换为 `die Kerze = 蜡烛`）。
- **简繁各自原生**：全文繁体字扫描 **0 命中**（讓/說/國/學/會/來/時/實/對/開/關/長/門/問/題/報/電/視/發/頭/蘭/萬/與/興/擔/據/歡/觀/價/認/話/語/讀/誰/邊/還/進/遠/適/選/體/麵/點）；与 zh-tw 版逐行比对 172 行不同，讲解层各自独立撰写；两版共有的 12 行中文行全是德语练习题干（含 `[排序]` 标记）与共享栏目名（生活/文化/青年、`你呢？`），**无一条讲解句互译**。
- **讲解层抽查**：P1–P8 全部讲解条（`讲解｜`/`译注｜`、UND SIE? 译文、金句译文、工具箱、答案注）逐条对照德语原文，词义准确、级别适配，无漏译、无错译；仅 §1 一处断词排版问题。
- **P6 数字框与图表**：`DIE ZAHLEN` 五项（555,94 / 316:260 / 0,1 / 4,98 / 66,80）与正文逐字相同；票价柱状图 49/58/63/66,80 与正文一致，柱长与数值成比例。
- **图片说明**：6 幅图说全部进 `.text.md` 且为简体中文，credit 行保留原文；图说内容与图片相符（P1 纽伦堡圣诞市场石版画、P3 银烛台、P4 头球、P5 1903 年降临节日历、P7 国会图书馆阅览室、P8 1905 年足球），授权信息与 KIT 一致（公版/CC0）。

## 6. 门禁独立重跑结果（全部只读重跑，输出见 scratch `gates/`）

| 门禁 | 结果 |
|---|---|
| SHA 核对（print/web/text/ABSTRACT） | ✅ 与任务给定值逐项一致（见 §0） |
| `freeze.py baseline`（本版自复现） | ✅ **8/8 SVG 字节一致** |
| `freeze.py baseline`（core-de 自复现） | ✅ **8/8 SVG 字节一致** |
| `freeze.py diff`（core vs 本版） | ✅ 新增 CJK 2174、新增 Latin 231；移除串全为讲解层替换（见 §5） |
| `p8.py extract`（本版 P8） | ✅ **150/150 keys**，noted 150 |
| `p8.py compare`（核心 vs 本版） | ✅ **EXTRA_ONLY**，missing=[]，extra=[150]，keydiff=[]——第 150 题开放作文的印刷注为本版多印，属工具裁定的可接受情形（fix2 核验员重跑亦为同一结果；上一任跑为 CLEAN，missing/keydiff 两次均为 []） |
| `occlusion_audit.py`（本版 svg/） | ✅ 自检 PASS（6 类 planted 全触发，干净对照静默）；**0 flags** |
| `boxtitle_check.py` | ✅ **0 DEFECT，0 OBSERVE**（35 titles，302 body lines） |
| `spill_sweep.py` | ✅ **0 SPILL，85 OBSERVE**（与既往轮次相同的 85 项，已裁定非溢出） |
| print/web 文字层（pdftotext -layout，多重集比对） | ✅ 各 **103,243 B**，字符差 **0**，逐页亦逐字节相同（默认模式各 46,861 B） |
| P8 最小字号（PyMuPDF） | ✅ print 与 web 均为 **9.75pt**（恰为下限，与核心同；全版最小字号亦为 9.75pt），各 8 页 |

注：`tools/gates.py` 为 W47-nl 专用脚本（路径硬编码 W47），不适用于本版；本轮以自写驱动 `gates_round4.py` 调同一批 canonical 工具逐项重跑，覆盖全部门禁内容。未重跑 `run.py` 渲染（任务红线）。

## 7. P1–P8 逐版目检（cards/ PNG，1950×2700）

- P1：干净。头版、问题栏、本期内容、词汇条、图说、BLITZQUIZ Q7–10 均在位，无溢出、无遮挡；页脚 `第1版／共8版`。
- P2：版式干净；Donnerstag ×3 在位；UND SIE 框中文翻译在位、框底留白与下框间距正常；练习 11–28 在位。**唯一缺陷：讲解注释框 `kündigen` 断词（见 §1）**。
- P3：干净；`Am Donnerstag, dem 10. Dezember` 在位；烛台图与图说在位；练习 29–46 在位。
- P4：干净；赛程表 11 行与正文一致；头球图与图说在位；练习 47–64 在位。
- P5：干净；周计划 Mo–So 七项全对；`der Pfeil — der Wurfpfeil` 在位；降临节日历图在位；练习 65–82 在位。
- P6：干净；数字框、票价柱状图（柱长与数值成比例）均正确；Q91 选项 A `Der Termin steht fest` 在位；练习 83–100 在位。
- P7：干净；金句 8 条、纠错诊所 4 组、读者来信披露句（中文）、阅览室图均在位；`die Kerze = 蜡烛` 在位；练习 101–112 在位。
- P8：密集但完整；练习 113–150、MUSTER 范文、答案区 1–150 均在页内，无溢出；1905 年足球图在位；最小字号 9.75pt。

## 8. 已核查、不构成问题的事项（备查）

- P5 “Alle fünf Ausgaben seit 2021 erschienen an einem Mittwoch zwischen dem 29. November und dem 4. Dezember”：指历年发行星期规律，2021–2025 年 Wrapped 均在星期三发布，2026 年预测 12 月 2 日星期三亦吻合；不是指定日期配对错误。
- P2/P5 “Oft gesucht: PlayStation 5, iPhone 18 Pro, Nintendo Switch 2”：表述为搜索热度（非在售声明），未声称 iPhone 18 Pro 已上市；不作问题计。
- 核心 ABSTRACT.txt 的 `555.94 亿欧元` 少 10 倍：核心文件旧写法，本版已正确写为 5559.4 亿欧元；核心文件未动，留待核心方处理。
- 预算赞成票 316 vs 317：一家二线来源写 317，本报 316 与联邦议院官方记录及多源主流一致，不构成问题。
- p8 compare EXTRA_ONLY（extra=[150]）：第 150 题开放作文的印刷注为本版多印，工具裁定为可接受（非 SHORT），不构成问题。
- P2 注释框 `der / Preisindex` 跨行：整词换行，合法；与 §1 的词中断行不同。

## 9. 修复建议（供修复方 / 下一轮）

1. 仅修 §1 一项：P2 `译注｜` 注释框换行，使 `kündigen` 整词落在一行（缩短该行中文，或在 `wrap` 的 kinsoku shedding 逻辑里禁止拆分拉丁词元）；重渲染后重校 P2 注释框与练习区。
2. 修复后须再派一轮独立全量校对，零问题方可定稿；本轮其他结论（150 题、门禁、版式、事实）届时只需复核受影响的 P2。

---

*报告文件：`proofread-round4.md`（本版目录内）。中间文件：`scratch-de-zh-cn-round4/`（gates_round4.py、gates/ 全部门禁输出、print-p1..8.txt、web-p1..8.txt、print-all.txt、web-all.txt、p2-gloss-crop.png）。*
