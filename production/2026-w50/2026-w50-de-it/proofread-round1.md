# 校对报告 · 第一轮（round1）— 2026-W50 de-it

- 版：2026-w50-de-it（目标语德语 × 读者母语意大利语），VOL.7，刊期 2026-12-07–2026-12-13
- 校对员：round1（重派；前任做到 2026-12-01 02:58 后被中断，无报告；本轮独立完成完整一轮）
- 校对时间：2026-12-01（多伦多）
- 依据：SOP.md（仓根正本）、WEEKLY-KIT.md、ABSTRACT.txt、SVG/PDF 实物、门禁工具只读重跑
- 只读核验：未改任何版文件、未重渲染、未跑 insert.py、未 commit、未 push、未碰其他周、
  未发 Discord、未跑 lint --write、未手改 index.json、未取渲染锁

## 结论：未定稿

**版级问题 0 项。**150 题逐题重推全部正确，全部日期与事实逐项核查无误，8 张卡面目检
无溢出、无遮挡，全部标准门禁只读重跑全绿。

**未定稿的唯一原因：已知核心问题（见下节）在本版 P2 真实存在 3 处。**按任务要求，
该缺陷不计入本版问题清单，但它印在本版成品上，本版须待核心修复同步（重做 fan-out、
重渲染）后，再做一轮全量校对，方可定稿。

## 已知核心问题（不计入本版问题清单，待核心修复后同步）

**K1 — P2 三处星期错误：2026-12-10 写成星期三，实为星期四。**

| # | 位置 | 原文 | 证据 |
|---|---|---|---|
| K1-1 | P2 正文「Zwei Fristen…」段（content12.py:169） | „Wer kündigen will, muss bis **Mittwoch, dem 10. Dezember**, kündigen." | `date -d 2026-12-10`（Europe/Berlin）= Thursday |
| K1-2 | P2 右栏「DAS DEUTSCHLANDTICKET」框（content12.py:181） | „Kündigen bis **Mittwoch, 10. Dezember**!" | 同上 |
| K1-3 | P2 「I dati della settimana」框（content12.py:241） | „…muss bis **Mittwoch, dem 10. Dezember**, bei der Bahn sein." | 同上 |

核验说明：三处确在本版存在（SVG 与文本导出均含）；日期本身 10. Dezember 正确
（bahn.de：退订截止 10.12.2026；deutschlandticket.de 同），错的只是星期。
同期核查：core-de/content12.py 三处现已均为「Donnerstag, [dem] 10. Dezember」
（核心修复已进核心源码），本版 fan-out 取的是修复前核心，须同步。
修复指向：从已修复核心重做 fan-out → 重渲染 → 复跑全部门禁 → 再做一轮全量校对。
P3「Am Donnerstag, dem 10. Dezember, startet ‚Der Kater mit Hut'" 正确，不受影响；
Q12 答案只写「10. Dezember」（无星期），不受影响。

## 版级问题清单

无。本轮发现 0 项版级问题。

## 1. 150 题逐题重推（全部正确）

- 编号连续 1–150，无缺重（p8.py extract：150/150；compare vs 核心：CLEAN，
  missing=[]、extra=[]、keydiff=[]）。
- 按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38，合计 150。
- 级别：A2 68 / B1 69 / B2 13（重数核实，与 KIT 一致；分组题 25–28 为 A2、
  52–55 为 B1、113–120 为 A2、141–144 为 B1、150 为 B1）。
- 逐题复核要点（全部重算/重推通过）：
  - 算术：63+3,80=66,80；3,80×12=45,60；13.12.−2 天=11.12.；20.12.−13.12.=7 天；
    49→58=+9；58→63=+5；63→66,80=+3,80；3500 kWh×1,95 ct×1,19≈81 €/年。
  - 比较级：Q56 mehr（24>23，联赛）、Q57 später（17:30>15:30）、Q58 früher
    （飞镖周五 20:00 早于周日 17:30 顶赛）、Q59 mehr（10>8，欧冠）。
  - 语法：Q93 wurde（被动）、Q94 ob、Q95 sucht、Q96 beginnt、Q101–112 词场/复合词/
    sollen/虚拟式、Q113–120 动词变位、Q133–140 句序与主动句改写、Q145–149 对话人称
    （zünde/machst/warte/backe/gehe）全部正确。
  - Q100：词框给单数 Kilowattstunde，答案为复数 Kilowattstunden，答案页明确注
    “(Plurale)”——属词框原形+屈折常规做法，不列为问题（见 §6 备注）。
  - P8 范文 «Meine Woche im Advent» 逐词数出 100 词，与标注一致。
  - P7「本周金句」8 句逐字对 P1–P6 原文核对，全部逐字一致，页码标注正确。
  - 意大利语讲解层：全部 gloss、题干、题型名、P8 简析逐条读过，无德语残留简析，
    意大利语拼写/语法无误；verify_de.py 44 条未译注均为日期/数字/时刻/算式/
    专名/动词变位/复合词拆分/德语引文，属已裁定惯例。

## 2. 全部日期与星期核查（`date`，Europe/Berlin；公开来源逐项核查）

星期–日期配对全部正确（K1 三处除外）：

| 日期 | 星期（文中） | 核实 |
|---|---|---|
| 2026-11-27 | Freitag | ✓（预算表决日，bundestag.de） |
| 2026-11-29 / 30 | Sonntag / Montag | ✓（第一主日 / 同意截止日） |
| 2026-12-02 | Mittwoch | ✓（Wrapped 预测日；2021–2025 五届皆周三，Wikipedia） |
| 2026-12-04 | Freitag | ✓（Chanukka 首夜；hebcal.com） |
| 2026-12-06 | Sonntag | ✓（手球德国–塞尔维亚；EHF 赛程） |
| 2026-12-07–13 | Mo–So | ✓（Wochenplan 全周） |
| 2026-12-08 / 09 | Dienstag / Mittwoch | ✓（手球、欧冠；“Dienstag und Mittwoch, 8./9. Dezember”为合写，无误） |
| 2026-12-11 | Freitag | ✓（德甲、飞镖开幕、第八支 Chanukka 烛） |
| 2026-12-12 | Samstag | ✓（Chanukka 结束；hebcal.com） |
| 2026-12-13 | Sonntag | ✓（第三主日、Luciafest、冬季两项首场大众出发） |
| 2026-12-20 / 21 | Sonntag / Montag | ✓（第四主日、手球决赛日/圣诞假期首日；下期预告） |
| 2026-12-23 / 24 | Mittwoch / Donnerstag | ✓（十州 23 日、巴伐利亚 24 日假期；KMK 假期表） |

## 3. 事实逐项核查（公开来源）

全部核实无误，来源如下：

- **预算**：2026-11-27（周五）90 分钟终辩后通过，555,94 Mrd. €，316:260，
  无弃权，两名 CDU 议员投反对票，比 2026 年多 31,40 Mrd. €，草案数 560,92 Mrd. €
  属旧稿——bundestag.de、dpa-AFX（后者并确认 317 票为已更正的误报，316 为准）。
- **电力税**：20,50→1 €/MWh，家庭 2,05→0,1 ct/kWh，仅限 2027 年，
  4,98 Mrd. € 减收，3500 kWh 家庭含增值税约省 81 €——portora.de、NWB（4,98 Mrd. €）、
  Haushaltsbegleitgesetz 2027（BT-Drs. 21/9408）。
- **Begleitgesetz 其余项**：Zuckergetränkesteuer（2028 年起）、Spirituosensteuer +20%
  （13,03→15,64 €/L）、削减 Renten-Bundeszuschuss——netz-trends.de、NWB。
- **Deutschlandticket**：49（2023-05）→58（2025-01）→63（2026-01）→66,80（2027-01），
  首次按价格指数定价；10.12.2026 前退订、10 月 15 日前订户须 11 月 30 日前同意续订
  否则 12 月 31 日终止——deutschlandticket.de、bahn.de、Wikipedia。
- **德甲第 13 轮**：全部 9 场对阵与开球时间逐场核对（Ziggo/DFB 赛程）；MD11 后积分榜
  Dortmund 24、Bayern 23、Freiburg 23、Leipzig 22、Leverkusen 22——DFB Datencenter。
- **欧冠第 6 轮**：Bayern–Slavia、Man. United–Leipzig（12-08 21:00）、
  Dortmund–Inter、Stuttgart–Lille（12-09 21:00）；MD5 后积分 Dortmund 10、Bayern 8、
  Stuttgart 7、Leipzig 6——wetten.eu（数据截至 01.12.2026）。
- **女子手球欧锦赛**：F 组布拉迪斯拉发，德国–瑞典 12-04、德国–塞尔维亚 12-06、
  斯洛伐克–德国 12-08，皆 18:00；前二进卡托维兹主轮；队长 Antje Döll；决赛 12-20——
  handball-world.news、kicker、ran.joyn.de（注：ran 一处将塞尔维亚场写作 15:30，
  与 EHF 赛程/handball-world 的 18:00 冲突，本版从 EHF 赛程，正确）。
- **冬季两项 Le Grand-Bornand**：12-10–13，追逐赛周六 12-12，大众出发周日 12-13
  （女子 12:15）——snow-online.de、IBU 赛程；Hochfilzen 12-04–06。
- **飞镖世锦赛**：2026-12-11 开幕，Alexandra Palace 大厅（Great Hall），
  每场次 5000+ 观众，卫冕冠军 Luke Littler，九名德国选手创纪录——kicker、PDC Europe。
- **DFB-Pokal**：16 强 12-01–02 八场，四分之一决赛 2027 年 2 月——dfb.de。
- **Spotify Wrapped**：2021–2025 皆周三（12-01、11-30、11-29、12-04、12-03），
  2026 年 12-02 周三仅为预测、未确认；统计期 1 月 1 日至 11 月中旬——Wikipedia、
  spotifystats.com、Spotify 方法说明。
- **Dschungelcamp 2027**：第 20 季、18 集史上最长、2027 年 1 月、RTL 至今零确认；
  Bild 点名 Michelle、Serkan Yavuz、Thomas Helmer（11 月 29 日 Bild 亦报 Helmer 夫妇），
  文中已明确标注“未证实传闻”——prisma.de、GMX（11 月 30 日）。
- **Chanukka 2026**：12-04 日落开始、12-12 周六夜幕结束，第八支烛 12-11（周五），
  两安息日、36 支烛+Schamasch——hebcal.com、chabad.org、muenchen.de。
- **圣诞假期**：21 日五州（汉堡、梅前、萨尔、萨安、石荷）、23 日十州、24 日巴伐利亚——
  KMK 假期表（ergo-reiseversicherung.de、netz-trends.de）。
- **圣诞市场搜索**：纽伦堡 1.345、亚琛 1.257、埃尔福特 1.236（每千居民），
  Ferienwohnungen.de，2025 年 11–12 月 Google 搜索——busplaner.de、sonnenklar.tv。
- **「约 60% 用 KI 工具找礼物」**：Google Shopping Report 2026（Ipsos，n=4.095，
  2025 年 10 月–2026 年 1 月）——etailment.de。见 §6 备注。
- **电影**：「Der Kater mit Hut」德国 2026-12-10 上映，动画片，华纳——berlin.de、
  Kinopolis、Zoo Palast。
- **iPhone 18 Pro**：2026-09-09 发布、09-18 开售——MacRumors。
- **图片出处**：P1 纽伦堡 19 世纪石版画、P3 Borrani 都灵银质 Chanukkia（约 1830，CC0）、
  P4 DVIDS 美军足球赛（2010）、P5 Kepler《Im Lande des Christkinds》（1903）、
  P7 Highsmith 国会图书馆阅览室、P8 瑞士–法国（1905），署名与 KIT §5 一致。

## 4. 卡面目检（8/8）

逐页查看渲染图（scratch-de-it-proof1/page-1–8.png）：无溢出、无遮挡、无压页脚、
无图片与文字重叠。P2 F1 修复处（RECHNEN 分隔线）目检确认：线已在
「Besucherzahlen.」末行之下，干净。P1 头版、P4 赛程表、P6 价格走势图、P8 答案附录
均完整清晰。页脚、页码（Pagina 1–8 di 8）、刊别 VOL.7 齐全。

## 5. 标准门禁（只读重跑，本轮独立执行，run_gates_proof1.py）

| 门禁 | 结果 |
|---|---|
| freeze.py diff（核心 vs 本版） | rc=0；新增拉丁串 332 条（意大利语讲解+答案注释，预期内）；新增 CJK 字符 6 个，全为 U+3000 全角空格分隔符（P1 3、P8 3） |
| p8.py extract | 150/150（parse: joined） |
| p8.py compare | **CLEAN**（missing=[]、extra=[]、keydiff=[]） |
| occlusion_audit.py | 自检 OK（6 类 planted 全触发，clean controls 静默）；本版 **0 flags** |
| print/web 文字层 | pdftotext 各 46,544 字节，逐页 8/8 完全一致 |
| P8 答案最小字号 | **9.75 pt**（≥ SOP §1.1 下限 9.75 pt，与核心同值） |
| sweep_text_overflow | **0 flags**（右缘 >1890 或 y>2690） |
| TO-FILL 字面 | py 0 / svg 0 / textmd 0 |

## 6. 文件与哈希（2026-12-01 02:38 修复重渲后实测值，与 KIT 一致）

- print PDF `Die-Lucerna-VOL7-de-it.pdf`：14,188,593 字节，
  SHA-256 `5fd4c7b0e190eda56736b6dc196acc4d21baea4160b8c6c613826b35eb7741bd`
- web PDF `Die-Lucerna-VOL7-de-it-web.pdf`：1,674,427 字节，
  SHA-256 `fae2ed44eccf8b7bc3945eecc31bfd48c213546324c065b222bdbe9e05dced5d`
- 文本导出 `2026-w50-de-it.text.md`：45,332 字节
- ABSTRACT.txt：意大利语单行摘要，无 ASCII 双引号，内容与本期主题一致
  （三光节、预算、电力税、德甲第 13 轮、手球欧锦赛、Wrapped、票价上涨；A2–B2、150 题）。
- 8 张 SVG 哈希与 KIT §9 一致（重跑 gates-it-proof1.json 复核无变化）。
- 期号：`production/volumes.json` 中 2026-W50 = 7 ✓。

## 7. 备注（非问题，仅记录）

1. 「约 60% 用 KI 工具」一句的来源调查针对 2025 年圣诞季（Google/Ipsos，
   2025-10–2026-01）；文中现在时表述属概括性写法，数字本身与来源一致，不列为问题。
2. 联邦参议院（Bundesrat）日期：文中写“Termin stand nicht fest”；截稿时（11 月 30 日）
   确无已定日期（其后消息称预计 12 月 18 日审议，仍为预计非定稿），表述成立。
3. P7 导语意语「corrispondono al livello della loro rubrica」措辞略生硬，但意思清楚，
   不影响理解，不列为问题。
4. W49 承诺兑现核查：第三主日 12-13 ✓（P1/P2/P3）、预算表决结果 ✓（P1/P6，
   W49 草案数已纠正为 Entwurf）、手球欧锦赛继续 ✓（P4/P5）。
5. TO-FILL 9 项（KIT §6）仍为 KIT 级占位，源码/SVG/文本导出中无字面残留，
   按填数流程在 VOL.8 前处理，不属本轮问题。

## 修复指向（供协调员）

唯一待办：同步核心修复（K1 三处 Mittwoch→Donnerstag）→ 重做 fan-out → 重渲染 →
复跑 §5 全部门禁 → 再做一轮全量校对（本报告的其余结论届时复核）。除 K1 外，
本轮未发现任何须改动的内容。
