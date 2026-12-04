# 校对记录 Round 1 — 2026-W50 · Deutsch × Japanese (2026-w50-de-ja)

- **校对员**：独立第一轮（重派；前任 scratch 为空，本轮从头完整做）
- **校对时间**：2026-12-01 05:31–06:20 EST
- **结论：未定稿** — 已知核心缺陷 K1/E1/E2/E3 在本版已发文件中全部存在（待核心同步），另有本版讲解层日译错误 3 处（V1–V3）与次要问题 2 项（M1–M2）。按 SOP §8.4，须修复并重渲染后从头再做一轮全量校对，零问题方可定稿。
- **校对范围**：全文 1185 行（text.md）逐行精读；150 题逐题重推（题干→原文/图表→答案）；全部"星期 + 日期"配对逐项日历核验；核心事实逐项查公开来源；8 张卡面逐张目检；全部标准门禁只读重跑。
- **只读核验**：未改任何版文件、未重渲染、未跑 insert.py、未 commit、未 push、未跑 lint --write、未手改 index.json、未取渲染锁。

## §1 已知核心问题（核验：本版全部存在）

### K1 — P2 "Mittwoch, dem 10. Dezember" 星期错误（三处）
- **本版存在**：text.md 第 187、205、245 行；已发 print PDF（pdftotext 提取）第 339、402、544 行仍为 "Mittwoch, dem 10. Dezember" / "Kündigen bis Mittwoch, 10. Dezember!"。
- **证据**：2026-12-10 是星期四（`date -d 2026-12-10` = Thursday）。本版 P3 第 315 行同一日期已正确写 "Donnerstag, dem 10. Dezember"（电影上映），版内自相矛盾。
- **核心修复核验**：core-de 已发 PDF（`production/2026-w50/core-de/Die-Lucerna-VOL7-de.pdf`）三处均为 "Donnerstag, dem 10."（pdftotext 第 332、395、452 行），核心修复已落地；freeze diff 亦证实核心与本版仅此 3 串德文正文分歧（见 §4）。
- **修复指向**：核心同步（re-fan-out）：本版 P2 三处 "Mittwoch" → "Donnerstag"（content12.py:169、:181、:241 为旧文位置，本轮只读未改）。

### E1 — P6 "560,92 Milliarden Euro aus dem Entwurf ist falsch"
- **本版存在**：text.md 第 715 行；print PDF 第 1742 行。"Wichtig: Die Zahl 560,92 Milliarden Euro aus dem Entwurf ist falsch — sie war der Entwurf, nicht der Beschluss. Wer den Entwurf zitiert, zitiert einen alten Stand."
- **证据**：Bundestag 官方页面（namentliche Abstimmungen, bundestag.de）确认 2027 年预算 555,94 Mrd.、316:260、无弃权；政府草案为 555,43 Mrd.（tagesnews24/bexus 引 Bundestag；另 Bundestag hib：预算委员会 11 月 13 日 Bereinigungssitzung后为约 560,9 Mrd.）。560,92 是预算委员会决议建议数，不是草案数——正文把 560,92 说成"草案数"是错的。
- **连带**：P7 "Sätze der Woche" 引句 "Wer den Entwurf zitiert, zitiert einen alten Stand."（text.md P7，逐字引自 P6）同源错误；Q9、Q89 的 560,92 选项本身只是干扰项，随正文修正即可，无需改题。
- **修复指向**：核心同步：重写 P6 该段（560,92 的正确定性）及 P7 引句的说明。

### E2 — P4 "Das Achtelfinale wurde am 1. und 2. Dezember gespielt"
- **本版存在**：text.md 第 429 行；print PDF 第 968 行。"DFB-Pokal: Das Achtelfinale wurde am 1. und 2. Dezember gespielt — alle acht Ergebnisse erscheinen in VOL.8. Viertelfinale erst im Februar 2027."
- **证据**：截稿 11 月 30 日时八分之一决赛尚未进行（DFB 官方：1./2. Dezember 2026，8 场比赛；四分之一决赛 2027 年 2 月 2./3. 日与 9./10. 日）。"已赛"（过去时）与"结果见 VOL.8"自相矛盾：若已赛，结果应在本期。
- **修复指向**：核心同步：改时态/写法（赛前预告 + 结果待 VOL.8 的披露须一致）。

### E2-同类 — P4 手球句同型时态问题（核心句，本轮新发现，归入核心同步）
- **位置**：text.md 第 427 行左右（P4 手球段）："Deutschland spielte am Freitag, dem 4. Dezember, gegen Schweden und am Sonntag, dem 6. Dezember, gegen Serbien (18 Uhr) — die Ergebnisse stehen noch aus."
- **证据**：与 E2 同构：截稿 11 月 30 日时两场均未进行，却用过去时 "spielte"，又称"结果尚待公布"。赛程本身无误（EHF 赛程：德国–瑞典 12 月 4 日 18:00、德国–塞尔维亚 12 月 6 日 18:00、斯洛伐克–德国 12 月 8 日 18:00，F 组布拉迪斯拉发；前二进卡托维兹主轮；半决赛 12 月 18 日、决赛 12 月 20 日——均已核实），只改时态即可。
- **修复指向**：核心同步时与 E2 一并改。

### E3 — P6 "Der Bundesrat muss sich noch mit dem Begleitgesetz befassen — ein Termin stand nicht fest."
- **本版存在**：text.md 第 721 行；print PDF 第 1781 行。同句进入 Q91（"Was gilt für den Bundesrat? B. Ein Termin steht noch nicht fest."，答案 B 与正文一致，题本身无错，错在正文前提）。
- **证据**：Bundestag/NWB 官方说明："Eine Zustimmung des Bundesrates zu dem Gesetz ist nicht erforderlich. Die Länderkammer hat jedoch die Möglichkeit, den Vermittlungsausschuss anzurufen und ggf. Einspruch einzulegen."——"muss sich noch befassen"不精确（同意非必需）。另：联邦参议院下次全会 2026 年 12 月 18 日已有公开日程，"Termin stand nicht fest"与可查的日程不符。
- **修复指向**：核心同步：按 Bundesrat 实际程序重写该句与 Q91 题干/答案的前提。

## §2 版级问题（本版讲解层引入，须随本次修复改）

### V1 — P3 FESTWÖRTER：die Lichtträgerin 日译错误
- **位置**：P3 右栏 FESTWÖRTER；content34.py:52。
- **原文**："die Lichtträgerin — ろうそくのリースのルチア"（= "烛圈的露西娅"，不是 Lichtträgerin 的译义）。
- **证据**：同页注已正确译为 "die Lichtträgerin = 光をもたらす女性"。两处同一词译法矛盾，FESTWÖRTER 一处错误。
- **修复**：改为 "die Lichtträgerin — 光をもたらす女性"（与同页注统一）。

### V2 — P5 der Pfeil 日译错误（两处同源）
- **位置**：P5 右栏 JUGENDWÖRTER（content56.py:45）与 Q75 词框提示（content56.py:123）；错误亦进入 P8 答案附录 "75. Pfeil (ダーツの投げ)"。
- **原文**："der Pfeil — ダーツの投げ"（= "掷镖（动作）"）。
- **证据**：der Pfeil 是投掷物（镖/箭），不是动作。"ダーツの投げ"译的是"投掷"这一行为，词义错误。
- **修复**：两处均改为 "der Pfeil — ダーツの矢"（P8 答案附录由同一源生成，随源修正）。

### V3 — P7 Werkzeugkasten：die Kerze 日译错误
- **位置**：P7 右栏 DER WERKZEUGKASTEN；content7.py:73。
- **原文**："die Kerze = 蝋の光"（= "蜡之光"）。
- **证据**：die Kerze = 蜡烛（ろうそく）；"蝋の光"不是该词的译义。
- **修复**：改为 "die Kerze = ろうそく"。

### M1 — P4 赛程表漏列瑞典一场（次要不一致）
- **位置**：P4 "DER SPIELPLAN"：列有 "So 06.12. 18.00 Handball-EM: Deutschland – Serbien"，未列 "Fr 04.12. 18.00 Deutschland – Schweden"，而正文两场都提及且同属"结果见 VOL.8"。
- **修复**：补一行瑞典场，或在表头注明本表只列刊期内赛事（以核心编辑定夺）。

### M2 — Q99 考了正文未引入的词 Mindestmaß（次要教学问题）
- **位置**：P6 练习 D 第 99 题："Das europäische ___ liegt bei 0,1 Cent."（词框：Haushalt · Stromsteuer · Mindestmaß · Kilowattstunde），答案 Mindestmaß。
- **证据**：P6 正文只写"von 20,50 Euro auf 1 Euro je Megawattstunde"，从未出现 "Mindestmaß"/"europäisches Mindestmaß"一词；该题只能靠词框排除法做对，未真正考查正文内容。
- **修复**：在 P6 正文补一句"1 Euro ist das europäische Mindestmaß"，或换一道正文内有依据的题（核心编辑定夺）。

## §3 已核验通过（无问题）

### 星期 + 日期（全部逐项核验）
- 用 `date -d` 核对 2026-12-13（日）、12-12（六）、12-11（五）、12-04（五）、11-27（五）、12-08（二）、12-09（三）、11-30（一）、12-21（一）、11-29（日）、12-06（日）、12-20（日）、12-02（三）、12-01（二）、12-07（一）、12-18（五）、12-23（三）、12-24（四）：除 K1 的三处 12 月 10 日外，文中全部"星期 + 日期"配对正确；P5 周计划 Mo 07.12.–So 13.12. 全对。

### 事实（逐项查公开来源，均属实）
- 预算：2026-11-27（周五）90 分钟终辩后 555,94 Mrd.、316:260、无弃权、较 2026 年 +31,40 Mrd.（524,54 → 555,94），Bundestag 官方；草案 555,43 Mrd.（见 E1）。
- Stromsteuer：20,50 → 1 €/MWh（家庭 2,05 → 0,1 ct/kWh）、含增值税约 2,3 ct、仅限 2027 年至 12 月 31 日、减收 4,98 Mrd.、3500 kWh 家庭约省 81 €（3500 × 1,95 ct × 1,19 ≈ 81,22）、糖饮料税 2028 年 1 月 1 日起、烈酒税 +20%、削减法定养老保险联邦补贴——Bundestag hib/NWB 均证实。
- Deutschlandticket：2027 年 1 月 1 日起 66,80 €（2026 年 63 €、2025 年 58 €、2023 年 5 月 49 €）；10 月 15 日前订户须 11 月 30 日前明示同意涨价，否则 12 月 31 日终止；每月 10 日前可取消——bahn.de 官方证实（仅星期有误，见 K1）。
- 圣诞假期（KMK）：12 月 21 日（一）起 5 州（汉堡、梅前、萨尔、萨安、石荷），12 月 23 日（三）起 10 州，巴伐利亚 12 月 24 日（四）——与正文逐字相符。
- 德甲：13 轮赛程（汉堡–沙尔克 12 月 11 日 20:30、霍芬海姆–拜仁 12 月 13 日 17:30、美因茨–弗赖堡 15:30、不来梅–勒沃库森 19:30 等）与 11 轮后积分榜（多特 24、拜仁 23、弗赖堡 23、莱比锡 22、勒沃库森 22）与 bundesliga.com/DFB Datencenter 完全一致。
- 欧冠：德甲仅 4 队（拜仁、多特、莱比锡、斯图加特，UEFA 官方）；5 轮后多特 10、拜仁 8、斯图加特 7、莱比锡 6；第 6 轮对阵与时间（拜仁–斯拉维亚 12 月 8 日、曼联–莱比锡 12 月 8 日、多特–国米 12 月 9 日、斯图加特–里尔 12 月 9 日，均为 21:00）全部证实。
- 手球女足欧锦赛：F 组布拉迪斯拉发，德国–瑞典 12 月 4 日、–塞尔维亚 12 月 6 日、–斯洛伐克 12 月 8 日均为 18:00；前二进卡托维兹主轮；半决赛 12 月 18 日、决赛 12 月 20 日；队长 Antje Döll——EHF/手球媒体证实。（注：ran.de 一处把塞尔维亚一场写为 15:30，EHF 赛程表与 kicker、手球世界三源均为 18:00，以 18:00 为准。）
- 飞镖世锦赛：2026 年 12 月 11 日伦敦 Alexandra Palace 开幕，卫冕冠军 Luke Littler，史上首次 9 名德国选手，首次启用 Great Hall（每场约 5000 名观众）——PDC/kicker/维基证实。（"über 5.000"与 kicker 的"5.000"为约数出入，不计为问题。）
- 冬季两项：Le Grand-Bornand 12 月 10–13 日，女子集体出发 12 月 13 日 12:15（本赛季首次集体出发）；霍赫菲尔岑 12 月 4–6 日——IBU 赛程证实。P5 周计划"周六追逐赛"亦与赛程相符。
- 电影："Der Kater mit Hut"德国 2026 年 12 月 10 日（周四）上映，动画片——多家影院/片方证实。
- Spotify Wrapped：2021–2025 年分别为 12 月 1 日、11 月 30 日、11 月 29 日、12 月 4 日、12 月 3 日，均为星期三、介于 11 月 29 日至 12 月 4 日之间；2026 年预测 12 月 2 日（星期三）未证实，正文已明确标注为预测；"1 月 1 日至约 11 月中旬统计"与 2025 年口径相符。
- Dschungelcamp：第 20 季 2027 年 1 月、首次 18 集/史上最长、RTL 未确认任何候选人；Bild 点名 Michelle、Serkan Yavuz、Isabell Horn，后续亦点名 Thomas Helmer——正文"unter anderem Michelle, Serkan Yavuz und Thomas Helmer"属实，且均标注为未证实传言（"soll"）。
- 光明节 2026：12 月 4 日（周五）傍晚开始、12 月 12 日（周六）夜幕结束，第 8 支蜡烛 12 月 11 日（周五）点燃，"两个安息日"说法多源证实；36 支蜡烛（1+…+8）算术正确。
- 圣诞市场排名：Ferienwohnungen.de（2025 年 11–12 月谷歌搜索）：纽伦堡 1.345、亚琛 1.257、埃尔福特 1.236（每千居民），与正文数字逐字相符，且正文已注明为 2025 年搜索兴趣、非游客数。
- 60% KI 工具：Google Shopping Report 2026 / Google 官方博客："rund 60% der deutschen Shopper*innen nutzen aktiv KI-Tools"；常搜商品 PlayStation 5、iPhone 18 Pro、Nintendo Switch 2 亦与 Google 博客列出的 Black Friday 前三相符。
- 德语语言：全文无拼写/变位/性数配合错误；P7 Fehlerklinik 四条（动词第二位、sinken/senken、der Advent、die Steuer 单复数）全部正确；P7 "Sätze der Woche" 8 句均逐字出自本期正文，页码标注（S.1/S.2/S.3/S.4/S.5/S.6）全部正确。
- 数学：63 + 3,80 = 66,80；3,80 × 12 = 45,60；13.12 − 2 天 = 11.12；20.12 − 13.12 = 7 天；49 → 58（+9）、58 → 63（+5）、63 → 66,80（+3,80）全部正确；Muster 范文实数恰好 100 词（与"100語"标注相符）。

### 150 题逐题重推
- 全部 150 题答案均由题干 + 原文/图表重推核对，与 P8 答案附录一致，无错题、无漏题、无编号缺重（text.md 内 1–150 全部出现；p8 门禁亦证实核心 150 / 本版 150，CLEAN）。
- 配对题（Q25–28、Q52–55、Q141–144）映射关系逐项核对无误；比较级（Q56–59）、sollen 改写（Q76–79）、P8 综合卷（Q113–150）逐项重推无误。
- 目录页码（IN DIESER AUSGABE S.2–S.8 与各版栏目名/级别）与正文一致；P1 词条页码参照（3 ページ、3 ページと 7 ページ）正确。

### 卡面目检（8/8）
- P1–P8 逐张看过：无溢出、无重叠、无压页脚、无图片与出处错位。P1 无首字下沉（SOP §1.1 要求；KIT §8 已列为继承事项，待协调员裁定，非本轮新发现）。P2 可见 K1 三处之一（侧栏 "Kündigen bis Mittwoch, 10. Dezember!"）；P3 FESTWÖRTER 可见 V1；P5 JUGENDWÖRTER 可见 V2；P6 可见 E1、E3 段落；P7 Werkzeugkasten 可见 V3；其余版面干净。

## §4 门禁结果（本轮只读重跑，日志见 scratch-de-ja-proof1/）

| 门禁 | 结果 |
|---|---|
| freeze diff（core-de SVG vs 本版 SVG） | rc=0；新增 CJK 1749 字、新增拉丁串 186 条（KIT round 8 为 183 条，+3 恰为 K1 三处核心已改"Donnerstag"串；除此之外无德文正文分歧，其余移除串均为德语讲解层被日语替换，符合 fan-out 预期） |
| p8 compare | CLEAN：核心 150 条注 / 本版 150 条注，missing=[] extra=0 uncertain=[] keydiff=[] |
| occlusion_audit | 自检 OK（6 类 planted 全触发，clean 对照静默）；0 flags |
| spill_sweep（cream-box 溢出） | 32 boxes、79 candidates、0 SPILL（79 OBSERVE） |
| pdf_edge_scan（print PDF 边缘） | 8 页，0 TOUCH、0 NEAR；各边最小墨距 ≥ 51.8 pt |
| sweep_de（右缘/页脚） | de-ja 0 flags（right>1890 或 y>2690 或 left<0） |
| P8 最小字号 | print 与 web 均为 9.75pt（SOP §1.1 下限，恰达标） |
| print/web 文字层 | pdftotext 各 47,206 字节，逐字节一致；8 页，1462.5 × 2025 pt |
| 文件一致性 | text.md SHA 与 KIT §5 一致（d83f196d…）；ABSTRACT SHA 与 KIT 一致（d3ae5725…）；8 个 SVG SHA 前缀与 KIT §5 逐一相符 |

## §5 SHA（已发文件实测）

- Print PDF `Die-Lucerna-VOL7-de-ja.pdf`：17,539,581 字节，SHA-256 `0c0db6826f4f74e7bb0157d2b0ee4721f489f46afde47feb48f46f8748635524`
- Web PDF `Die-Lucerna-VOL7-de-ja-web.pdf`：1,912,981 字节，SHA-256 `5f664b7f0725ac6a2d749420686c8b0a98d6a68b73c839a6b7adb8e99c6bc0f4`

## §6 继承事项（KIT §8 已列，本轮复核属实，不计入新问题）

- P1 头条首段无首字下沉；P8 题干 15.375pt、填空/对话段 14.625pt、选项行 13.875pt 低于 SOP 字号阶梯（待协调员联合裁定）。
- 9 项 TO-FILL（德甲 12 轮、DFB 杯、欧锦赛、Wrapped、飞镖抽签、霍赫菲尔岑、Bundesrat 日期、读者来信、12 轮后积分榜）正文均以"stehen noch aus — sie erscheinen in VOL.8"披露，未编造结果；VOL.8 预告承诺与之一致。
- P6 德国票价图表注为"PREIS-ENTWICKLUNG NACH ANGABEN DES DEUTSCHLANDTICKETS"；81 € 标注为例算、非官方数。

## §7 修复清单（供下一轮）

1. 核心同步：K1（三处星期）、E1（P6 段 + P7 引句）、E2（P4 DFB 句）、E2-同类（P4 手球句时态）、E3（P6 Bundesrat 句 + Q91 前提）。
2. 本版讲解层：V1（content34.py:52）、V2（content56.py:45、:123）、V3（content7.py:73）；M1（P4 赛程补瑞典场或加表头说明）、M2（P6 正文补"Mindestmaß"一句或换题）。
3. 修复后整期重渲染，**从头再做一轮全量校对**（SOP §8.4）；本轮结论不因门禁全绿而改变——门禁只覆盖机械项，内容错误须靠校对。
