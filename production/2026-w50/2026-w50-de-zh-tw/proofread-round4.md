# 2026-w50 de-zh-tw 第四轮校对报告（round 4）

- **版次**：2026-w50-de-zh-tw（德语目标语 × 繁體中文读者，刊期 2026-12-07–2026-12-13，VOL.7）
- **校对员**：round 4 独立全量校对
- **校对时间**：2026-12-04（EST 20:20 派单；UTC 约 01:30–03:00 12-05）
- **校对对象**：本版 print / web 双 PDF（渲染于 2026-12-02 22:09–22:10 UTC，etvous fix2 后重渲染）+ `.text.md` 全文 1195 行 + cards/ 8 张卡面 + SVG 源码（只读核查）
- **依据**：SOP §8；proofread-round1.md 与 proofread-round3.md（仅作已知项参考，本轮结论全部出自本轮重跑与新鲜核实）；FIX2-LOG.md；SYNC-LOG.md
- **工作日志**：`hidden_files/w50/scratch-de-zh-tw-round4/`（门禁输出后缀 round4：run_gates_round4.py、gates-round4.json、freeze-baseline-round4.log、freeze-diff-round4.log、p8-extract-round4.json、p8-compare-round4.json、occlusion-round4.json、boxtitle-round4.log、spill-round4.log、sweep-round4.log；文字层 print.txt / web.txt / print-layout.txt / web-layout.txt / print-pN.txt / web-pN.txt；worklog-round4.md）
- **纪律**：本轮未碰 weekly-git 的进行中 rebase（index.json 冲突）：无 git add/commit/push/reset/stash/rebase，无 lint --write，未改 index.json，未改版源码，未重渲染。只写本报告与 scratch 日志。

## 结论：定稿

**零问题。** etvous 修复五层全部在位、无旧串残留；round1 的 5 项核心缺陷（K1、E1–E4）及连带后果（Q91、Q75 注）已全部不在本版成品中；150 题逐题重推全对（题干 × 正文 × 答案附录 × P8 SVG × print 文字层五方一致）；全部日期星期核对无误；繁體中文讲解层无简体字渗漏、无德语残留；事实新鲜核实全部通过；全部机械门禁绿灯；8 张卡面逐张目检无溢出、无遮挡、无压页脚。**本版定稿。**

---

## 一、三产物 SHA（实测，首尾两次核验一致）

| 产物 | 字节 | SHA-256（实测） |
|---|---|---|
| print `Die-Lucerna-VOL7-de-zh-tw.pdf` | 16,118,161 | `fbe5fbf4046bbbf993d96401d4116cd46b6cefbb341296c6c93675181760f95e` |
| web `Die-Lucerna-VOL7-de-zh-tw-web.pdf` | 2,137,924 | `bfb294a4795d501491789ce9eba6f60d7215e73ee8e0b743764863592ad89248` |
| `.text.md` | 46,088（1195 行） | `316662c6580d7b8cd4747b81a5718ec66cbf438a9968d1a23e078291d854d3c0` |
| ABSTRACT.txt | 343 | `3fbc4e0b937fa3edc22bb2f9194b02bc11ee177f62ec293d1fae82786ee3ee1f` |

ABSTRACT 内容核实：单行、无 ASCII 引号；"5559.4 億歐元"正确；"150 道以本週話題為素材的練習"与本版一致。

文字层一致性：print/web 默认提取各 46,861 B、逐字节相同；layout 提取各 103,239 B、逐字节相同；8 页，1462.5×2025 pt；P8 最小字号 9.75 pt（双 PDF 均为 PyMuPDF 实测）。

---

## 二、前轮问题逐项复核（全部重验，不抄结论）

### K1 — P2 三处 "Mittwoch, dem 10. Dezember"（round1 阻塞）
- **现状：已修净。** "Donnerstag, dem 10. Dezember" 在 SVG 3 处、print/web 文字层 2 处（空白归一化后；第 3 处因提取换行断行，直接 grep 佐证 4 处 Donnerstag 在位）、`.text.md` 3 处。卡面 P2 目检三处均在位：正文"muss bis Donnerstag, dem 10. Dezember, kündigen"、右栏盒子"Kündigen bis Donnerstag, 10. Dezember!"、页底"Achtung: … muss bis Donnerstag, dem 10. Dezember, bei der Bahn sein"。
- 旧串 "Mittwoch, dem 10. Dezember" 在 SVG / print / web / `.text.md` 四层均为 **0**。
- 星期核实：`TZ=Europe/Berlin date -d 2026-12-10` = Thursday；版内 P3 "Am Donnerstag, dem 10. Dezember, startet „Der Kater mit Hut"" 与 P5 周计划 "Do 10.12." 一致，无自相矛盾。

### E1 — P6 560,92 句说反（round1 阻塞）
- **现状：已修净。** 现文："Wichtig: Die Zahl 560,92 Milliarden Euro ist nicht der Regierungsentwurf — sie stand in der Beschlussempfehlung des Haushaltsausschusses (Drucksache 21/9062). Beschlossen wurden 555,94 Milliarden Euro. Wer 560,92 zitiert, zitiert einen alten Stand." P7 金句同句，讲解"560,92 不是決議。"；工具箱"die Kerze = 蠟燭"在位。
- 旧串 "aus dem Entwurf ist falsch"、"Wer den Entwurf zitiert"、"草案還不是決議" 四层均为 **0**。

### E2 — P4 DFB-Pokal 句时态（round1 阻塞）
- **现状：已修净。** 现文："Das Achtelfinale wird am 1. und 2. Dezember gespielt — alle acht Ergebnisse erscheinen in VOL.8." 旧串 "wurde am 1. und 2. Dezember gespielt" 四层均为 **0**。

### E3 — P6 联邦参议院句 + Q91（round1 阻塞）
- **现状：已修净。** 现文："Der Bundesrat befasst sich am Freitag, dem 18. Dezember, mit dem Begleitgesetz — seine Zustimmung ist nicht nötig, er kann nur Einspruch einlegen." Q91 答案键为 **A**（"Der Termin steht fest"）。旧串 "muss sich noch mit dem Begleitgesetz befassen"、"ein Termin stand nicht fest"、"91. B" 四层均为 **0**。

### E4 — P5 飞镖词 + Q75 注（round1 阻塞）
- **现状：已修净。** JUGENDWÖRTER："der Pfeil — der Wurfpfeil"；Q75 答案注 "Pfeil (飛鏢）"。旧串 "Darts-Wurf"、"Pfeil (擲鏢）" 四层均为 **0**。

### fix3 — P4 手球句时态（round3 后修复）
- **现状：已修净。** 现文："Deutschland spielt am Freitag, dem 4. Dezember, gegen Schweden und am Sonntag, dem 6. Dezember, gegen Serbien (18 Uhr) — die Ergebnisse erscheinen in VOL.8." 旧串 "spielte am Freitag, dem 4. Dezember" 四层均为 **0**。

### etvous 修复 — P2 "UND SIE?" 盒子（本轮重渲染原因，点名复核）
- **现状：五层全部在位。**
  1. 源码 `content12.py:204–211`：德语提问 + 繁中译句 `你有德國月票嗎？取消還是繼續？想買什麼禮物？用德語寫兩句話發給我們。` + 盒高公式。
  2. SVG `p2-leben.svg`：译句 1 处。
  3. print P2：译句 1 处。
  4. web P2：译句 1 处。
  5. `.text.md`：译句 1 处（第 219 行）。
- **几何核实**：盒子 `x=1439.5, y=936.89, h=322.65` → 盒底 1259.54；译句基线 `y=1198.54`，盒内余量 61px；下一盒 DIE ADVENTSZEIT `y=1285.54`，间隙 26px。卡面 P2 目检：译句完整在盒内，无溢出、无挤压。
- FIX2-LOG.md §1 原文："源码改动（`content12.py:204–210`，仅此一处；与 de-zh-cn 逐字同构，仅翻译句为繁體）"——该"同构"句的判定见 §十观察项 5。

---

## 三、门禁逐项结果（全部独立重跑，后缀 round4）

| 门禁 | 结果 |
|---|---|
| freeze baseline（SVG 8/8 字节一致） | **8/8 通过** |
| freeze diff（core-de vs 本版） | 新增 CJK **2176**（round3 为 2142；+34 = etvous 译句字符数），新增 Latin 字符串 **231**（与 round3 相同） |
| p8 提取（150 键） | **150/150 在位**。"149/150 noted"为提取工具的解析 artifact：Q150 键 `150. offene Aufgabe (自由評分)` 在 SVG、print P8 文字层、`.text.md` 中均在位；core P8 同样提取 149 |
| p8 对照（SVG 键 vs 附录） | **CLEAN，missing=[]，extra=0，keydiff=[]** |
| 附录 vs P8 提取（本轮新增对照） | **0 不一致**。8 个每节首条（1、11、29、47、65、83、101、113）因正则未跨行，直接 grep 逐个证实在附录中 |
| occlusion audit | 自测通过（6 类植入全部触发），**0 flags** |
| boxtitle | 35 标题、302 正文行，**0 DEFECT，0 OBSERVE** |
| spill sweep | **0 SPILL**，85 OBSERVE（均为已知版式观察，非溢出） |
| sweep_text_overflow | **0 flags** |
| print/web 文字层一致 | 默认提取 46,861 B 各、逐字节相同；layout 提取 103,239 B 各、逐字节相同 |
| P8 最小字号 | 9.75 pt（双 PDF） |

---

## 四、150 题逐题重推（题干 × 正文 × 答案键三方对照，全对）

方法：通读 `.text.md` 全文 1195 行，逐题按题干、正文事实、答案附录三方重推；算术题手算；配对题逐对核对；P7 金句逐字对正文；附录键与 P8 SVG 键程序对照（§三）。结果：**150/150 全对**，分组如下：

- **P1 快问快答 1–10**：日期（13.12/12.12/13.12）、555,94、0,1、斯洛伐克，全部与正文一致。
- **P2 11–28**：A 补全 11–15（66,80 / 10. Dezember / 30. November / 21. Dezember / 13. Türchen）；B 计算 16–20：63+3,80=66,80、3,80×12=45,60、13.12−2 天=11.12、20.12−13.12=7 天、Aachen 1.257；C 阅读 21–24；D 配对 25–28（Abo/月票、kündigen/结束合约、zustimmen/说同意、Suchanfrage/搜索提问）全对。
- **P3 29–46**：A 判断 29–33（Chanukka 非基督教节日、九臂非四臂、Lucia 每年 12-13）；B 词框 34–38；C 阅读 39–42（36+Schamasch=9 支、Advent=到来、Lucia 戴烛冠、Kater 12-10）；D 排序 43–46 全对。
- **P4 47–64**：A 阅读 47–51（Topspiel 周日 17:30、榜首 Dortmund、CL Dortmund 10 分、对阵斯洛伐克、九名德国人）；B 配对 52–55（Vorrunde/第一轮、Hauptrunde/第二轮、Massenstart/同时出发、Titelverteidiger/上届冠军）；C 比较级 56–59（mehr / später / früher / mehr，时序 15:30<17:30、12-11<12-13 均核实）；D 时刻 60–64（20:30 / 18:00 / 15:30 / 19:30）全对。
- **P5 65–82**：A 阅读 65–69（Wrapped 预测 12-02、统计至 11 月中、丛林营 18 集、RTL 零确认、九名德国人）；B 词框 70–75（Spotify / Jahresrückblick / Gerücht / Prognose / Session / Pfeil 飛鏢）；C sollen 改写 76–79；D 判断 80–82（统计至 11 月中、丛林营一月非十二月、飞镖喧闹）全对。
- **P6 83–100**：A 读图 83–88（49→58 差 9、63→66,80 差 3,80、58→63 差 5）；B 阅读 89–92（555,94 / 0,1 / 12-18 日期已定 / 27. November）；C 语法 93–96（wurde / ob / sucht / beginnt）；D 词框 97–100（Haushalt / Stromsteuer / Mindestmaß / Kilowattstunden）全对。
- **P7 101–112**：A 光词场 101–104（leuchtet / an / Kerzen / dunkel）；B 复合词 105–108（Adventskranz / Weihnachtsmarkt / Stromsteuer / Deutschland+Ticket）；C 传闻 109–112（soll / würde / 不确定 / Gerücht）。**Q116 单独复核**：Lena 第三人称单数，`sehen`→`sieht`，故 `schaut`（B）为唯一正确选项。
- **P8 113–150**：A 填空文 113–120（zündet…an / endet / backt / schaut / beginnt / spielt / wird / denkt，动词人称与时态逐项核对）；B 常识 121–123；C 阅读 124–128；D 排序 133–136；E 改写 137–140；F 配对 141–144（Adventskranz/四烛花环、Lichterfest/多烛节日、Schamasch/第九支烛、Deutschlandticket/全德月票）；G 对话 145–149（zünde / machst / wartet / backe / gehe）；H 写作 150 开放题。附录与 P8 键 0 不一致。
- **P7 八金句**：每句在正文出现 1 次、P7 出现 1 次，逐字相同；页码标注全对（Seite 1 / 3 / 3 / 2 / 5 / 4 / 6 / 6）。含 E1 新句"Wer 560,92 zitiert, zitiert einen alten Stand."（正文 P6 + 金句各 1 次）。
- **Mustertext（P8，100 词）**：全部日期星期正确（13.12 周日、12.12 周六、12-08 周二、12-11 周五、12-13 周日、12-02 周三、11-27 周五）。

---

## 五、日期星期全核（`TZ=Europe/Berlin date -d`）

2026-12-07 一、08 二、09 三、10 四、11 五、12 六、13 日；12-01 二、02 三、03 四、04 五、05 六、06 日；11-27 五、11-29 日、11-30 一、12-18 五、12-20 日、12-21 一、12-24 四、11-13 五、11-15 日。**全部与版内标注一致，无错配。**

---

## 六、事实外部新鲜核实（2026-12-04 web 检索，全部通过）

- **德甲第 13 轮**（bundesliga.com）：周五 12-11 20:30 汉堡–沙尔克；周六 12-12 15:30 帕德博恩–埃尔弗斯贝格、科隆–莱比锡、斯图加特–柏林联合、多特–奥格斯堡，18:30 门兴–法兰克福；周日 12-13 15:30 美因茨–弗赖堡、17:30 霍芬海姆–拜仁、19:30 不莱梅–勒沃库森。第 11 轮后积分：多特 24、拜仁 23。版内赛程表与正文全部一致。
- **欧冠第 6 轮**：周二 12-08 拜仁–布拉格斯拉维亚、曼联–莱比锡；周三 12-09 多特–国米、斯图加特–里尔，21:00 CET。版内一致。
- **女子手球欧锦赛**：德国 F 组布拉迪斯拉发——瑞典周五 12-04 18:00、塞尔维亚周日 12-06 18:00、斯洛伐克周二 12-08 18:00；小组前二进卡托维兹主轮；半决赛周五 12-18、决赛周日 12-20 18:00；主教练 Markus Gaugisch。版内一致。
- **冬季两项 Le Grand-Bornand 12-10–13**：周四 10 日女子短距离、周五 11 日男子短距离、周六 12 日追逐赛（女子 12:15）、周日 13 日集体出发（女子 12:15、男子 14:45）。版内"am Sonntag, dem 13. Dezember, die ersten Massenstarts"一致。
- **飞镖世锦赛**：2026-12-11 至 2027-01-03，Alexandra Palace，首次用 Great Hall，单场 5,000+ 观众，Littler 卫冕，九名德国人创纪录；抽签 11-30；版内诚实标注抽签结果未出；晚场 20:00 CET。版内一致。
- **联邦预算**（bundestag.de）：2026-11-27 周五，90 分钟终辩，555.94 Mrd，316 赞成 / 260 反对 / 0 弃权；较 2026 年 +31.4 Mrd；政府草案 555.43 Mrd。版内 316:260、555,94、31,40 全部一致。
- **联邦参议院**（bundesrat.de 官方日程）：第 1071 次全会周五 2026-12-18 09:30；2027 预算法配套法为 BR-Drucksache 688/26；属 Einspruchsgesetz（参议院仅可提异议，无需同意）。版内"Freitag, dem 18. Dezember"、"seine Zustimmung ist nicht nötig, er kann nur Einspruch einlegen"一致。
- **《Der Kater mit Hut》**：德语区上映周四 2026-12-10（berlin.de、kinopolis）。版内一致。
- **丛林营**：第 20 季 2027 年 1 月，首次 18 集，主持 Zietlow/Köppen；截至 12-03/04 RTL 官方未确认任何候选人（prisma.de、fernsehserien.de 2026-12-03）；Bild 点名 Michelle、Serkan Yavuz、Thomas Helmer 等；Serkan 11-22 已否认传闻。版内"RTL hat bis jetzt keinen einzigen Kandidaten bestätigt"、"Das sind unbestätigte Gerüchte"、"soll"标记均成立。
- **Spotify Wrapped 2026**：已于周三 2026-12-02 发布（NME、Consequence、Digital Trends 等多源）；统计期 2026-01-01 至 11-15。版内"voraussichtlich am 2. Dezember"预测已证实；"vom 1. Januar bis etwa Mitte November"一致。
- **Deutschlandticket**（bahn.de）：2027-01-01 起 66.80 €/月；2026-10-15 前订阅者须于 11-30 前同意涨价，否则 12-31 终止；按月可退，须于当月 10 日前 → 12-10 截止。版内一致。

round1 已核实、本轮未重查（2026-12-01 结论沿用）：纽伦堡圣诞市场搜索数（Ferienwohnungen.de：纽伦堡 1,345 / 亚琛 1,257 / 埃尔福特 1,236 每千居民，2025 年 11–12 月，搜索量非游客数）；光明节 2026（12-04 日落至 12-12 夜，第八烛 12-11，36 支 + Schamasch，两个安息日）；各州圣诞假期（5 州 12-21、10 州 12-23、巴伐利亚 12-24，KMK）；"约 60% 用 AI 工具"（Google Shopping Report 2026）；手球队长 Antje Döll、2025 世锦赛银牌；欧冠第 5 轮积分（多特 10、拜仁 8、斯图加特 7、莱比锡 6）；欧盟电力税下限 0.1 ct/kWh（支撑 Q99 Mindestmaß）。

---

## 七、德语正文零漂移（freeze diff，core-de 对照）

- 原始 SVG 文本节点 diff 逐项审阅：所有删除串均为讲解层德语（词汇注释、练习说明、家具、答案注、图片说明、金句注释、Fehlerklinik 注释）。正文德语零改动。
- `.text.md` 层德语内容 diff（CJK + 括号标记剥离后）：core-only 行全部为讲解层；edition-only 行为同一德语内容去注释；唯一新增的纯德语行是版头。练习题干逐字相同。
- 结论：**德语正文与 core-de 零漂移**；新增内容全部为繁中讲解层 + etvous 译句（+34 CJK 字符）。

---

## 八、繁體中文讲解层核对

- **简体字扫描**：`.text.md`、全部 8 个 SVG、print 文字层，扫描字表（为说读对个这学过还让时实广长门开关会国华马乐电话语体头发从来两见观点应当无爱亲达运连远选发后里么干）——**0 命中**。
- **内部标签**：print 文字层 TO-FILL 0、TODO 0、SOP 0、proofread 0、PLACEHOLDER 0、占位 0；VOL.6 ×1（读者来信栏正当引用上期承诺）；voraussichtlich 8、stehen noch aus 3、erscheinen in VOL.8 5、Auslosung 0、nach dem 11. Spieltag 2——均与 KIT/core 计数一致。
- **zh-tw vs zh-cn 对照**（opencc，本地安装于 scratch）：两版各 1195 行；186 行含 CJK 对齐行中，147 行经简→繁转码后相同（其中 15 行原文相同），**39 行不同**。不同行均为台湾用词（合約/合同、搜尋/搜索、市集/集市、頁/版、測驗/测试 等），转码器无法从 zh-cn 生成。26 行长行（≥12 CJK）转码后相同，多为短注释、模板标签、日期。**结论：本版整体为独立繁体写作，非转码产物。** etvous 单句的同构情形见 §十观察项 5。

---

## 九、8 版逐版目检（cards/*.png，逐张看过）

- **P1**：版头、头条、三灯节正文、DIE WOCHE IN ZAHLEN、JETZT ÜBEN 1–6、FRAGEN DER WOCHE、IN DIESER AUSGABE、DAS WORT DER WOCHE、KURZ & GUT、图片+图注+出处、BLITZQUIZ 7–10、页脚齐全；无溢出、无遮挡。Q9 选项含 560,92 干扰项（与 P6 呼应）。
- **P2**：正文三栏、右栏三盒（DAS DEUTSCHLANDTICKET / WUSSTEN SIE DAS? / UND SIE? 含 etvous 译句）、DIE ADVENTSZEIT 盒、RECHNEN WIR MAL、ÜBUNGEN 11–24 齐全；etvous 盒无溢出；页脚完整。见 §十观察项 1。
- **P3**：三灯节正文、DREI LICHTERFESTE、FESTWÖRTER、UND SIE?、DER TIPP、烛台图+图注+出处、练习 29–46 齐全；无溢出。见 §十观察项 2。
- **P4**：体育正文、DER SPIELPLAN 全表（12 行）、注脚、练习 47–64 齐全；E2/E3 句在位；无溢出。见 §十观察项 3。
- **P5**：Wrapped/丛林营正文、WRAPPED & DSCHUNGELCAMP、JUGENDWÖRTER（含 der Wurfpfeil）、UND SIE?、周计划表、降临节日历图、练习 65–82 齐全；无溢出。
- **P6**：预算正文、DIE ZAHLEN（555,94 / 316:260 / 0,1 / 4,98 / 66,80）、DIE DEBATTE IN EINEM SATZ、DER HAUSHALT IN DER WOCHE、条形图（49/58/63/66,80）、练习 83–100 齐全；E1/E3 句在位；无溢出。
- **P7**：三小课、DER WERKZEUGKASTEN、LESERBRIEFE（含 VOL.6 未收到真信的编辑部说明）、NOCH EIN WORT、八金句（逐字核对，见 §四）、FEHLERKLINIK 四组、VOL.8 预告、图书馆图齐全；无溢出。
- **P8**：练习 113–150、G 对话、H 写作、MUSTER 范文、全部答案（第 1–8 页，150 键，9.75 pt）齐全；Q150 "offene Aufgabe 自由評分"在位；1905 足球图+图注齐全；无溢出、无压页脚。

---

## 十、观察项（非阻塞，不构成问题）

1. **P2 栏底标题孤儿（家族共性）**："C LESEVERSTEHEN"标题在第 2 栏底，内容 Q21–24 在第 3 栏；"D DIE WÖRTER"标题在第 3 栏底（y=2402.76），内容 25–28 在第 4 栏顶。round3 已记；11 个 de 版（含 round3 已定稿 de-pt）均同，单版无法修。P4 "C KOMPARATIV"标题在第 2 栏底、内容 Q56–59 在第 3 栏，同类。
2. **P3 词框跨栏断行**：B 节词框"Adventskranz · Chanukkia · Schamasch ·"在第 1 栏底（y=2536.10），"Lichtträgerin · Prolog"接在第 2 栏顶（y=1834.24）。五词齐全、无截断、无重叠；为排版流转 artifact，非缺陷。
3. **P4 赛程表缺瑞典 12-04 一场**：表内最早为 12-06 塞尔维亚场，瑞典 12-04 场仅在正文出现；表下注脚已说明"Handball-EM（Schweden, Serbien）结果待 VOL.8"。属编辑取舍、源自 core，非本版错误。
4. **P1 无首字下沉**：SOP §1.1 要求头条首字下沉；自 round1/round3 沿用，属 core KIT §8 协调员项，单版不改。
5. **etvous 译句与 zh-cn 逐字同构（仅字形不同）——判为观察，非阻塞问题，理由如下**：zh-tw 第 219 行"你有德國月票嗎？取消還是繼續？想買什麼禮物？用德語寫兩句話發給我們。"与 zh-cn 第 219 行"你有德国月票吗？取消还是继续？想买什么礼物？用德语写两句话发给我们。"逐字对应，仅繁简字形不同；FIX2-LOG §1 公开注明"与 de-zh-cn 逐字同构"。判定理由：(a) 该句为德语提问的直接翻译，句中无任何台湾与大陆用法分歧的词——任何独立繁体翻译都会写出同一句；(b) 本版整体已证独立写作（§八：39 行台湾用词差异，转码器无法生成）；(c) 镜像做法由修复员公开记录，非暗中转码。按"简繁独立、不得互译"的规则，阻塞须以"整版由转换产生"为据；本句不构成该据。透明记录于此，供协调员复核。

---

## 十一、结论重申

**定稿，零问题。** 前轮 5 项核心缺陷 + etvous 修复已全部落地并五层核实；150 题全对；日期、事实、德语零漂移、繁中层、门禁、卡面全部通过。5 项观察均为家族共性或编辑取舍，无一阻塞。本版可按流程交付。
