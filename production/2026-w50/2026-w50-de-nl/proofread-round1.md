# 校对记录 — 第一轮 (Round 1) · 2026-W50 de-nl

- 版：`2026-w50-de-nl`（德语目标语 × 荷兰语读者），刊期 2026-12-07–2026-12-13，VOL.7
- 校对员：独立第一轮（重派；前任 scratch 为空，本轮从头完整重做）
- 校对时间：2026-12-01 00:25–约 01:05 EST（05:25–06:05 UTC）
- 校对基准：`production/2026-w50/2026-w50-de-nl/` 出货文件（SVG 8 份、print/web PDF、cards 8 张、`2026-w50-de-nl.text.md` 1185 行、ABSTRACT.txt、WEEKLY-KIT.md）+ `SOP.md`
- 只读核验：未改任何版文件，未重渲染，未跑 insert.py，未 commit/push，未跑 lint --write，未手改 index.json，未取渲染锁

## 结论：未定稿

本轮全量校对共发现 **4 项问题**（见 §2）：其中 1 项为已知的核心级缺陷（§1，P2 三处星期错误，核心已修好、本版待同步），1 项为本轮新发现的核心级事实问题（P6 联邦参议院日期 + Q91），2 项为轻微问题（P5 Wrapped 统计口径、P7 荷兰语注释措辞）。
按 SOP §8.4，一整轮全量校对零问题才算定稿——本轮有问题，故**未定稿**。修复须在核心层改源码后整期重渲染，再从头做一轮全量校对；本版不得交付。

无版级（fan-out 自身引入的）实质缺陷：荷兰语讲解层干净（见 §4），150 题逐题重推全部与答案一致（见 §3），全部机械门禁只读重跑全绿（见 §5），8 张卡面逐张目检无溢出、无遮挡（见 §6）。两项实质问题均为核心层继承问题，须核心修复 + 重新 fan-out 同步到本版。

## §1 已知核心问题（核验结果，不计入本版问题清单）

**K-1 — P2 三处 "Mittwoch, dem 10. Dezember" 错误，2026-12-10 是星期四。已核验：三处确在本版存在。**

核验方法：`date -d`（Europe/Berlin）确认 2026-12-10 为星期四；全文检索 + print/web PDF 第 2 页提取 + P2 卡面目视三重确认。

三处位置（均在 P2，均已在渲染成品上看到）：

| # | 位置 | 原文 |
|---|---|---|
| 1 | P2 正文第 2 段末句（text.md:187） | "Wer kündigen will, muss bis Mittwoch, dem 10. Dezember, kündigen." |
| 2 | P2 右栏 "DAS DEUTSCHLANDTICKET" 框（text.md:205） | "Kündigen bis Mittwoch, 10. Dezember!" |
| 3 | P2 "RECHNEN WIR MAL" 栏 Achtung 句（text.md:245） | "Achtung: Die Kündigung des Deutschlandtickets muss bis Mittwoch, dem 10. Dezember, bei der Bahn sein." |

对照：同一版 P3（text.md:315）写 "Am Donnerstag, dem 10. Dezember, startet „Der Kater mit Hut""——星期正确；P5 周计划 "Do 10.12." 亦正确。错误只在 P2 三处。

**核心侧状态（本轮核实的新情况）：核心修复已经落地。** `core-de` 的 text.md（2026-w50-de-zh-cn.text.md，12-01 05:21 UTC）与 print/web PDF（12-01 05:25 UTC）第 2 页三处均已为 "Donnerstag, dem 10. Dezember"；`content12.py` 修改于 12-01 05:13 UTC。freeze 差分重跑的唯一新增分歧正是这三条字符串（见 §5），与核心修复完全吻合。本版（de-nl，PDF 渲染于 12-01 02:28 UTC，早于核心修复）仍为旧版，**待核心修复同步 fan-out + 重渲染**。

修复指向：核心修复已完成；本版只需同步核心新版重做 fan-out、重渲染，之后按 SOP §8.4 从头再做一轮全量校对。

## §2 问题清单（本版问题，共 4 项）

### F-1（核心级 · 事实）P6 联邦参议院日期错误，并导致 Q91 无正确答案

- **位置**：P6 正文 "Offene Frage" 段（text.md:721）；练习 Q91（text.md:917，P6 B 节第 91 题）；答案附录 91. B。
- **原文**："Der Bundesrat muss sich noch mit dem Begleitgesetz befassen — ein Termin stand nicht fest."
  Q91："Was gilt für den Bundesrat? A. Der Termin steht fest. · B. Ein Termin steht noch nicht fest. · C. Er hat schon zugestimmt." 答案：B。
- **证据**：Merkur（经 baden24 2026-11-28 07:59 报道，截稿前两天已公开）："Zunächst steht allerdings noch die Behandlung des Haushaltsbegleitgesetzes im Bundesrat an. Diese ist für den 18. Dezember vorgesehen。"第二来源 rieder-enterprises 同引 Merkur："eine Bundesratsbehandlung am 18. Dezember 2026"。即截稿时（11 月 30 日）联邦参议院审议日期已有公开排期（12 月 18 日），"ein Termin stand nicht fest" 与公开报道不符；Q91 的三个选项随之无一正确（A"已定"过强、B"未定"为错、C"已同意"为错）。
- **定性**：事实错误（核心层继承；本版 KIT §8 TO-FILL 第 7 项称该日期"在已查来源中未找到"，但该日期在截稿前已有公开报道）。
- **修复指向**：核心层改 P6 正文，例："Der Bundesrat befasst sich voraussichtlich am 18. Dezember mit dem Begleitgesetz。"（用"voraussichtlich"，因报道用词是"vorgesehen"即已排期、未最终确定）；同步改 Q91 选项与答案（例：A. Voraussichtlich am 18. Dezember. / B. …，答案随之改）。核心改后重新 fan-out 到全部 de 版并重渲染；本版只同步，不自行改版。
- **备注**：KIT §8 TO-FILL 第 7 项（Bundesrat 日期/结果待 VOL.8）应随之更新：日期已知为 12 月 18 日（排期），结果仍待 VOL.8。

### F-2（轻微 · 事实口径）P5 Wrapped 统计口径 "bis etwa Mitte November" 与公开报道不符

- **位置**：P5 正文（text.md:575）"Gezählt wird vom 1. Januar bis etwa Mitte November。"；P5 右栏 "WRAPPED & DSCHUNGELCAMP" 框重复同一句；Q66、Q80 均以此为据（答案 B / Richtig）。
- **证据**：多家 Wrapped 追踪来源（wheniswrapped.com 历史表、jamwise.org）列明各年 listening-data cutoff 为 "around October 31 (reported)"（2020–2021 年有报道；2022–2024 年"past October 31, exact date not published"）；Spotify 未正式公布过截止日，但没有任何公开报道支持"11 月中旬"。句中 "etwa" 已作缓和，但半个月的偏差仍属口径不准。
- **定性**：轻微事实口径问题（核心层继承）。
- **修复指向**：核心层改为 "bis etwa Ende Oktober"（与已报道口径一致），或去掉具体月份、只写 "bis in den Herbst"。Q66（"Für Wrapped wird gezählt bis... B. Mitte November"）与 Q80（"Gezählt wird bis Mitte November." Richtig）选项/答案随之同步改。核心改后重新 fan-out。

### F-3（轻微 · 荷兰语讲解层措辞）P7 工具箱 "die Kerze = een licht van was"

- **位置**：P7 "DER WERKZEUGKASTEN"（text.md:917）："die Kerze = een licht van was"。
- **证据**：荷兰语中蜡烛的标准词是 "een kaars"；"een licht" 作蜡烛解是古旧/诗性用法，A2 读者最易理解的注释应为 "een kaars"。该句读者能猜懂，不构成错误，但作为面向初学者的词表注释不够准确。
- **定性**：轻微措辞（版级讲解层，fan-out 自身问题；不影响理解）。
- **修复指向**：本版改为 "die Kerze = een kaars (van was)"。可在下次 fan-out 同步时一并改（不值得为此单独重渲染；若核心修复已触发重渲染，则顺带改）。

### F-4（记录 · 非问题）继承的模板偏差 T-1、T-2，未变、未恶化

- T-1：P8 完形/对话段 14.625pt、选项行 13.875pt，低于 §1.1 的 15.4pt 让步值；T-2：P1 头条无首字下沉。两项与 core-de 第 3 轮记录一致，P8 卡目视清晰可读、无拥挤、无溢出。按 core round 3 结论，两项为全模板共有的 §1.1 文本落差，交协调员统一处理，**不作为本次阻断项**，仅记录。

## §3 150 题逐题重推（全部核对，无错）

方法：通读 text.md 全文（1185 行），逐题按题面 + 原文 + 图表重算；答案附录逐条比对；题号连续性用脚本核对。

- 题号：题干 1–150 连续无缺重（Q150 为 H SCHREIBEN 开放写作题，题干无 "150." 编号行，答案附录记 "150. offene Aufgabe"；其余 1–149 均有编号题干行）；答案附录 1–150 齐全（脚本核对集合 == 1..150，无缺失；"12/13" 重复匹配为附录括号内 "(12. Dezember)"/"(13. Dezember)" 的计数伪影，非重复题）。
- 答案复核：1–150 全部重推正确。抽查要点：
  - 计算类：Q16 63+3,80=66,80；Q17 3,80×12=45,60；Q18 13.12−2 天=11.12；Q19 20.12−13.12=7 天；Q86–88 63→66,80 为 +3,80、58→63 为 +5、49→58 为 +9；Q100 3.500 kWh × (2,05−0,1) ct = 68,25 € 净额 ×1,19 ≈ 81 €，与正文"约 81 欧元"一致；P6 "2,3 Cent" 含税减负 = 1,95×1,19=2,32 ct ✓。
  - 配对类：Q25–28（Abo/ kündigen/ zustimmen/ Suchanfrage）与 Q52–55（Vorrunde/ Hauptrunde/ Massenstart/ Titelverteidiger）、Q141–144（Adventskranz/ Lichterfest/ Schamasch/ Deutschlandticket）选项字母与答案一致。
  - 语法类：Q56–59 比较级（mehr/ später/ früher/ mehr，数值 24>23、17.30>15.30、周五早于周日、10>8）；Q93 wurde、Q94 ob、Q95 sucht、Q96 beginnt；Q109 soll、Q110 würde、Q111 ob-从句；Q113–120、Q145–149 人称变位（zündet/endet/backt/schaut/beginnt/spielt/wird/denkt nach；zünde/machst/warte/backe/gehe）全部正确。
  - 阅读类：Q7–10、Q21–24、Q29–33、Q39–42、Q47–51、Q65–69、Q80–82、Q83–92、Q121–132 均与正文一致；Q39 B（36 + Schamasch）与正文 "Insgesamt brennen 36 Kerzen plus Schamasch"（1+2+…+8=36）一致。
  - MUSTER 范文（P8，标称 100 词）：逐词数过，恰为 100 词 ✓。
- "Sätze der Woche"（P7，8 句）：逐句与正文原文比对，逐字一致，页码标注全部正确（P1/P3/P3/P2/P5/P4/P6/P6）。
- P7 Fehlerklinik 4 组：动词第二位、sinken/senken、der Advent（阳性）、die Steuer 单复数，全部正确。
- 目录（P1 "IN DIESER AUSGABE"）页码与栏目名、级别与各页实际栏目一致；P1 "DIE WOCHE IN ZAHLEN" 三数与正文一致。

## §4 全部日期与事实逐项核查（公开来源）

除 §1、§2 F-1/F-2 外，其余全部核实通过。星期配对用脚本全量校验：全文 "星期，日期" 全称配对除 §1 三处外零不符；缩写日程（Mo 07.12. … So 13.12.、Fr 11.12.、Sa 12.12.、So 13.12.、So 06.12.、Di 08.12.、Di/Mi 08./09.12.）零不符。事实逐项核查结果：

| 事实 | 核查结果 |
|---|---|
| 2026-12-10 是星期四；P3 "Donnerstag, dem 10. Dezember"、P5 "Do 10.12." 正确 | ✓（`date -d`，Europe/Berlin） |
| 第三将临期 13.12（周日）、Chanukka 4.12（周五）–12.12（周六）、第八支烛 11.12（周五）、一节含两个安息日 | ✓ Hebcal 5787：始于 12 月 4 日周五日落、终于 12 月 12 日周六夜幕；第八烛 12 月 11 日周五 |
| 第一/二/四将临期 11 月 29 日、12 月 6 日、12 月 20 日（均为周日） | ✓ 日历 |
| 联邦预算 2027：555,94 Mrd. €、316:260、无弃权、11 月 27 日周五、90 分钟终辩、较 2026 年 +31,40 Mrd. €（524,54→555,94）、草案 560,92 Mrd. € | ✓ bundestag.de（点名投票记录）及多家报道；560,92 为早期草案数（finchannel） |
| Stromsteuer：20,50→1 €/MWh、居民 2,05→0,1 ct/kWh、含税约 2,3 ct、限至 2027-12-31、减收 4,98 Mrd. €、欧洲最低标准 0,1 ct；糖饮税 2028-01-01 起；烈酒税 +20%；养老金联邦补贴削减 | ✓ NWB（bundestag.de 11 月 27 日消息）、baden24/Merkur |
| Deutschlandticket：63→66,80 €（2027-01-01 起）、首次价格指数、10 月 15 日前办卡者须 11 月 30 日前同意、否则 12 月 31 日终止、退订截止 12 月 10 日 | ✓ bahn.de、bundesregierung.de、wissen.deutschlandticket.de（"bis spätestens 10.12.2026 kündigen"） |
| 圣诞假期：5 州 12 月 21 日（汉堡、梅前州、萨尔州、萨安州、石荷州）、10 州 12 月 23 日、巴伐利亚 12 月 24 日 | ✓ KMK 假期表（多家转引，5+10+1=16） |
| 德甲第 13 轮全部 9 场对阵、日期、开球时间（汉堡–沙尔克 11.12 20:30；周六 15:30 四场 + 18:30 门兴–法兰克福；周日美因茨–弗赖堡 15:30、霍芬海姆–拜仁 17:30、不来梅–勒沃库森 19:30） | ✓ Ziggo/DFB 数据中心等多家赛程 |
| 德甲第 11 轮后积分榜：多特 24、拜仁 23、弗赖堡 23、莱比锡 22、勒沃库森 22 | ✓ DFB Datencenter、bundesliga.com（11 轮后） |
| 欧冠第 6 轮：12 月 8 日周二拜仁–斯拉维亚、曼联–莱比锡（21:00）；12 月 9 日周三多特–国米、斯图加特–里尔；5 轮后积分多特 10、拜仁 8、斯图加特 7、莱比锡 6 | ✓ UEFA 赛程 + wetten.eu 积分榜（数据截至 12 月 1 日） |
| 女手欧锦赛：F 组瑞典/塞尔维亚/斯洛伐克、布拉迪斯拉发；德国–瑞典 12 月 4 日周五、–塞尔维亚 12 月 6 日周日、–斯洛伐克 12 月 8 日周二，均 18:00；前二进卡托维兹主轮；半决赛 12 月 18 日、决赛 12 月 20 日；队长 Antje Döll | ✓ kicker/handball-world/dpa（塞尔维亚场 18:00 与 15:30 的来源冲突已由核心核验轮裁定为 18:00：handball-world 详细赛程表列 18:00，且"全部预赛均 18 点开球"；ran/joyn 的 15:30 为电视播出时间口径） |
| DFB 杯 16 强 12 月 1–2 日；四分之一决赛 2027 年 2 月 | ✓ dfb.de、Wikipedia（四分之一决赛 2–3 日及 9–10 日） |
| 冬季两项 Le Grand-Bornand 12 月 10–13 日；周日 13 日首场集体出发（女 12:15、男 14:45）；周六 12 日追逐赛；Hochfilzen 12 月 4–6 日 | ✓ IBU 赛程（nordicmag/snow-online） |
| 飞镖世锦赛：12 月 11 日周五开赛、伦敦 Alexandra Palace Great Hall（首次）、卫冕冠军 Luke Littler、首次至少九名德国选手（破纪录）、每场超 5.000 观众（此前约 3.250） | ✓ PDC Europe、kicker、Wikipedia（九名德国选手名单一致） |
| Spotify Wrapped：2021–2025 五届均在周三（12 月 1 日、11 月 30 日、11 月 29 日、12 月 4 日、12 月 3 日，介于 11 月 29 日–12 月 4 日）；2026 年 12 月 2 日周三为共识预测、Spotify 未官宣 | ✓ Wikipedia/Spotify Wrapped 词条、Official Charts、spotifystats（唯 F-2 的统计截止口径存疑） |
| Dschungelcamp：第 20 季、2027 年 1 月、首次 18 集（史上最长）、RTL 未确认任何候选人；Bild 点名 Michelle、Serkan Yavuz、Thomas Helmer（"unter anderem"，另有 Isabell Horn 等） | ✓ prisma/jux.news/GMX（Bild 11 月 21–22 日点名；Serkan 11 月 22 日否认过传闻，正文"未证实传闻"定性准确） |
| "Der Kater mit Hut"：德国 12 月 10 日上映、动画片、华纳 | ✓ Kinopolis/Mathäser/Zoo Palast（Bundesstart 10.12.2026） |
| Ferienwohnungen.de 圣诞市场排名：纽伦堡 1.345、亚琛 1.257、埃尔福特 1.236（每 1.000 居民）、2025 年 11–12 月 Google 搜索、只反映搜索兴趣非客流 | ✓ sonnenklar.tv/busplaner 转引该研究原文与方法说明；正文 Achtung 句与来源自身的限定一致 |
| 60% 圣诞购物者用 KI 工具；常搜 PlayStation 5、iPhone 18 Pro、Nintendo Switch 2；礼品搜索兴趣自 9 月起大涨 | ✓ Google Shopping Report 2026（blog.google 11 月 24 日）。备注：etailment 指出 60% 的 Ipsos 调查执行于 2025 年 10 月–2026 年 1 月（即描述 2025 圣诞季），但 Google 官方博客以当前季口径呈现；本版沿用 Google 官方口径，不列为问题 |
| Lucia：瑞典及汉堡/柏林/法兰克福瑞典社群 13 日烛光合唱、Lussekatter/Pepparkakor/Glögg；Christkindlesmarkt 每年由 Christkind 在 Frauenkirche 阳台念 Prolog 开幕 | ✓ 常识 + 核心 KIT 已核（未发现反证） |
| P6 图表：Deutschlandticket 49 €（2023-05）、58 €（2025-01）、63 €（2026-01）、66,80 €（2027-01） | ✓ 与 P2 及官方价格一致 |
| VOL.8 预告：第四将临期 12 月 20 日周日、手球决赛 12 月 20 日周日、圣诞假期 12 月 21 日周一 | ✓ 日历 + 上述来源 |

## §5 机械门禁（只读重跑，全部通过）

| 门禁 | 本轮重跑结果 | 日志 |
|---|---|---|
| freeze diff（core-de SVG vs 本版 SVG） | rc=0；新增 CJK 4 字符（均为 U+3000 表意空格）；新增拉丁字符串 300 条（讲解层翻译，预期内）。**与 builder round 8 的 297 条相比 +3 条，恰为核心 Mittwoch→Donnerstag 修复的三条字符串**（本版仍含 3 条 "Mittwoch…"，核心已改为 "Donnerstag…"）——反向印证 §1 的核验 | `scratch-de-nl-proof1/freeze-proof1-nl.log/.json` |
| p8 compare（core vs 本版 P8，150 题） | **CLEAN**；core 150 noted / edition 150 noted；missing=[] extra_count=0 uncertain=[] keydiff=[]；rc=0 | `scratch-de-nl-proof1/p8-proof1-nl.log/.json` |
| occlusion_audit | 自检 OK（6 类 planted 全触发，干净对照静默）；**0 flags**；rc=0 | `scratch-de-nl-proof1/occlusion-proof1-nl.log/.json` |
| sweep_text_overflow（右缘 >1890 或 y>2690 或 left<0） | **de-nl 0 flags**（同批 pt/ru/ja 亦 0；TOTAL 0）；rc=0 | `scratch-de-nl-proof1/sweep-proof1.log`（脚本副本 `sweep-proof1.py`） |
| print/web 文字层一致 | pdftotext 各 **46,725 字节，逐字节相同**；均为 8 页、1462.5×2025 pt | 本轮实测（见 §7 SHA） |
| P8 最小字号 | SVG 最小 13.0 单位 = **9.75pt**；print 与 web PDF 第 8 页实测最小均为 **9.75pt**（PyMuPDF，338 spans）——恰在 §1.1 下限 ≥9.75pt | 本轮实测 |
| SVG 哈希 | 8 份与 KIT §5 所列 16 位前缀逐一相符（p1 7514fd5e…、p2 2761646a…、p3 8a7a23c5…、p4 685050ae…、p5 82e26c6d…、p6 84a062bb…、p7 265418ca…、p8 d90340b0…） | 本轮实测 |

## §6 8 张卡面目检（逐张看过，无溢出、无遮挡、无压页脚）

- P1：刊头、VOL.7、日期带、头条、图片 + 图注 + 出处、Blitzquiz、页脚 "Pagina 1 van 8" 完整；无首字下沉（T-2，见 §2 F-4）。
- P2：三处 "Mittwoch, 10. Dezember" 均在渲染图上可见（§1）；其余版面干净；第三栏中部留白较大（继承版式，非缺陷）。
- P3："Donnerstag, dem 10. Dezember" 正确；Chanukkia 图 + 图注 + 出处完整。
- P4：赛程表、图片 + 图注、练习区完整；无溢出。
- P5：周计划表、Adventskalender 图 + 图注完整。
- P6：图表四档条形完整、数字框完整；"ein Termin stand nicht fest" 句可见（F-1）。
- P7：三栏课程、工具箱、读者来信、Sätze der Woche、Fehlerklinik、VOL.8 预告完整；Lesesaal 图 + 图注完整。
- P8：A–H 全部练习 + MUSTER 范文 + 答案附录（1–150）完整；1905 足球图 + 图注完整；页脚 "Pagina 8 van 8" 干净。

## §7 交付物 SHA 与尺寸（本轮实测，与 KIT §5 一致）

- Print PDF `Die-Lucerna-VOL7-de-nl.pdf`：14,187,168 字节，SHA-256 `34e9a3dd2e02aae0a628ba81eb35634d69de5b10132fcacc7e56fe451caf2f05`，8 页。
- Web PDF `Die-Lucerna-VOL7-de-nl-web.pdf`：1,673,003 字节（<7 MB），SHA-256 `a9417627ee6d3ebe1847c3a67719ea53aa8d5c8a3f5ce590bd507c1a9699c3a8`，8 页。
- ABSTRACT.txt：一行、386 字符、无 ASCII 双引号、荷兰语，含刊名、Duits、A2–B2、150 oefeningen 与本期真实主题 ✓。
- 图片出处：6 张印刷图（christmarkt、chanukkia、kopfball、christkind、lesesaal、fussball1905）逐张核对 `assets/CREDITS.md`，印刷图注与 CREDITS 所列逐字一致，均为 PD/CC0 ✓；未用三张（fussball、nikolaus、weihnachtsmarkt1930）未印刷 ✓。
- 家具：刊头 "Die Lucerna"、"DUITS WEEKBLAD VOL.7"、页脚 "TEKSTEN IN HET DUITS UITLEG IN HET NEDERLANDS"、页码 "Pagina N van 8"（荷兰语）全部正确；VOL.7 与 `tables.py vol 2026-w50` 台账一致 ✓。
- 正文中无内部标签（SOP/校对/core-de/cover/lint 等词只出现在 text.md 导出文件头一行，不在印刷内容中）。

## §8 下一步（给协调员）

1. 核心层修 F-1（P6 联邦参议院句 + Q91）与 F-2（P5 Wrapped 统计口径），与已落地的 K-1（Donnerstag）修复合并为一次核心重渲染。
2. 核心重渲染后，de-nl 重新 fan-out（含 F-3 荷兰语注释顺带改），重渲染、重跑全部机械门禁。
3. 按 SOP §8.4，修复后**从头再做一轮全量校对**（不得只抽查改动页），零问题方可定稿。
4. KIT §8 TO-FILL 第 7 项更新：Bundesrat 日期已知为 12 月 18 日（排期，Merkur 11 月 28 日报道），结果仍待 VOL.8。

---
工作日志与门禁输出：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-nl-proof1/`（freeze/p8/occlusion/sweep 日志 + JSON、题号与星期校验日志、本文件对应的 WORKLOG.md）。
