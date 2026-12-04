# 校对报告 · 第一轮（round 1）—— de-fr（德文目标 · 法文读者）

- 刊期：2026-w50（2026-12-07–2026-12-13），VOL 7
- 校对日期：2026-12-01（重派；前任做到 02:57 中断，本轮为独立完整一轮，非补尾）
- 校对范围：`2026-w50-de-fr/` 全版 8 页、150 题、全部日期与事实、8 张卡面、全部标准门禁
- 工作日志：`hidden_files/w50/scratch-de-fr-proof1/`

## 结论：未定稿

本版存在 3 项版级问题（均为法语层轻微问题，见 §2），另已知核心问题 1 项（§1，3 处星期错误，本版仍为旧版，待核心修复同步）。按 SOP「一整轮全量校对零问题才算定稿」，结论为**未定稿**。其余内容全部核查通过（§4）。

---

## §1 已知核心问题（不计入本版问题清单）

**P2「Mittwoch, dem 10. Dezember」× 3 处——本版已核验存在。**

2026-12-10 是星期四（`date` 核对：Europe/Berlin，2026-12-10 = Donnerstag；同期本版 P3 正确写「Donnerstag, dem 10. Dezember」）。三处均在本版 P2（SVG 文本节点拼接后提取，卡面目检亦可见）：

| # | 位置 | 本版原文（错误） |
|---|---|---|
| 1 | P2 右侧边栏 `DAS DEUTSCHLANDTICKET` | "Kündigen bis Mittwoch, 10. Dezember!" |
| 2 | P2 正文第 2 段 | "Wer kündigen will, muss bis Mittwoch, dem 10. Dezember, kündigen." |
| 3 | P2 下方 `RECHNEN WIR MAL` 右侧 Achtung 框 | "Die Kündigung des Deutschlandtickets muss bis Mittwoch, dem 10. Dezember, bei der Bahn sein." |

日期本身（10. Dezember）正确，只有星期标签错误；Q12 答案「10. Dezember」不受影响。

**并行核心修复状态（本轮核实）：核心已修，本版尚未同步。** core-de 于 2026-12-01 05:13–05:14 被并行修改：`core-de/svg/p2-leben.svg` 现为 3 处 "Donnerstag, dem 10. Dezember"（0 处 Mittwoch），`core-de/content12.py` 同步改动。本版 SVG 未动（mtime 2026-11-30 23:44，8 个 SVG 哈希与 KIT §9 完全一致）。因此 freeze diff 的 P2 计数由前任的 +32/−35 变为本轮的 +35/−38——正是这 3 个已修字符串造成的差异，非本版变动。`verify_de.py fr` 本轮断言失败（`content12.py:169 core value mismatch`）亦由此引起：核心在并行修复中改动，inventory 校验对不上，非本版问题（前任 02:57 前核心未改时该脚本结果为 problems 0）。

修复指向：核心修复已完成；本版待重新 fanout 同步（P2 三处 Mittwoch → Donnerstag），同步后须重跑本轮门禁。

---

## §2 版级问题清单（3 项，均为法语层轻微问题）

### F1 —「der Pfeil」法语注释误译（2 处）

- **位置**：(a) P5 右侧 `JUGENDWÖRTER` 框：`der Pfeil — un lancer de fléchettes`；(b) P8 答案附录「— Page 5 —」：`75. Pfeil (lancer de fléchettes)`（卡面目检两处均可见）。
- **证据**：`der Pfeil` 指飞镖（实物），法语是 **la fléchette**；`un lancer` = der Wurf（投掷动作），与 Pfeil 不是同一词。Q75 题干本身正确（"Bei Darts wirft man einen ___." → Pfeil），错的是注释。
- **定性**：法语层翻译错误（轻微；不影响题干与答案，但会误导 A2 学习者）。
- **修复指向**：本版 `content56.py` 第 45 行与第 123 行（Q75 答案注）→ `la fléchette`。**根因在核心**：core-de `content56.py` 第 45 行原文即为 `"der Pfeil — Darts-Wurf"`——核心把 Pfeil（镖）注释成了 Wurf（投掷），法语层是照字面翻过去的。建议核心同步改为 `der Dart`，以免其他语版继承同一错误。

### F2 — P1 横幅「TROISIÈME AVENT」不合习惯法语

- **位置**：P1 刊头横幅 `HEBDO ALLEMAND VOL.7 TROISIÈME AVENT ET TROIS FÊTES DES LUMIÈRES`。
- **证据**：法语中 Advent 须说 `troisième dimanche de l'Avent`；单独的 "Troisième Avent" 是德语 "dritter Advent" 的直译，法语不这么说。本版 P7 `DER WERKZEUGKASTEN` 框自己用的就是正确形式：`13. Dezember = troisième dimanche de l'Avent`。
- **定性**：法语层措辞问题（轻微；刊头横幅位置醒目）。
- **修复指向**：法语层横幅改为 `TROISIÈME DIMANCHE DE L'AVENT`（注意横幅长度，必要时相应缩短其他词）。

### F3 — P7「die Kerze = une lumière en cire」释义不当

- **位置**：P7 右侧 `DER WERKZEUGKASTEN` 框：`die Kerze = une lumière en cire`。
- **证据**：`die Kerze` 的标准法语对应词是 **la bougie**（教堂蜡烛可用 le cierge）；"une lumière en cire"（一支蜡做的光）是迂回释义，A2 词场框应给直接对应词，易误导学习者。
- **定性**：法语层释义问题（轻微）。
- **修复指向**：法语层改为 `die Kerze = la bougie`。

---

## §3 存疑未定（不计入问题，留待协调员留意）

### S1 — 手球德国–塞尔维亚开球时间：18:00 与 15:30 来源冲突，未定

- **本版写法**：P4 正文 "am Sonntag, dem 6. Dezember, gegen Serbien (18 Uhr)" + 赛程表 "So 06.12. 18.00 Handball-EM: Deutschland – Serbien (Bratislava)"。
- **支持 18:00 的来源**：handball-world.news（专业手球媒体，全赛程表；"Alle Vorrunden-Begegnungen des DHB-Teams werden um 18 Uhr angepfiffen"）、sportradar（9:00 AM PST = 18:00 CET）、sportblog-online.de（称据 EHF-Spielplan + DHB-Kalender，Stand 29.11.2026）。
- **支持 15:30 的来源**：ran.joyn.de、havixbeck-handball.de（引 sportschau.de/ARD）、ZDF 新闻稿（finanznachrichten.de / der-business-tipp.de 转载："am 6. Dezember, 15.30 Uhr, gegen Serbien"）。
- **处理**：sportschau.de 直接抓取被策略拦截，未能取得一手裁决。EHF 小组赛开球时段惯例为 18:00/20:30（15:30 是主轮时段），与本版一致；且 Q62（斯洛伐克 18:00）已确认无误，无任何题目依赖塞尔维亚时间。**本版 18:00 有充分依据，不列为问题**，仅记录冲突供协调员赛前留意。

---

## §4 核查通过清单（本轮独立完成）

### 4.1 150 题逐题重推——全部内部一致

Q1–Q150 逐题对照正文、题干与 P8 答案附录复核：每题答案正确（算术、日期、词汇配对、语法形态、比较级、语序、对话动词人称均无误）。抽查要点：P2 数学 63+3.80=66.80、3.80×12=45.60、13.12−2=11.12、20−13=7；P6 数学 1.95 ct ×1.19 ≈ 2.32 ct 含税、3,500 kWh × 2.32 ct ≈ 81 €/年；P8 范文 "Meine Woche im Advent" 实数恰为 100 词；P7 "Sätze der Woche" 8 句与 P1–P6 原文逐字一致；P7 Fehlerklinik 四组纠正均正确（动词第二位、senken/sinken、der Advent 阳性、die Steuer 单数）；跨页引用均对（P1 "La suite page 3" / "La suite pages 3 et 7"、"(Seite 6/4/2)"、"IN DIESER AUSGABE" 页码/级别与 SOP 结构一致）。

### 4.2 全部「星期 + 日期」配对——除 §1 三处外全部正确

从 8 个 SVG 提取全部星期+日期配对并逐项对日历核对（Europe/Berlin）：P1（13.12 周日、4.12 周五、12.12 周六、11.12 周五、27.11 周五、8.12 周二、"Dienstag und Mittwoch, 8./9. Dezember"）、P2（30.11 周一、13.12 周日、21.12 周一）、P3（13.12 周日、12.12 周六、10.12 周四）、P4（8.12 周二、9.12 周三、4.12 周五、6.12 周日、13.12 周日、11.12 周五；赛程缩写 Fr 11.12 / Sa 12.12 / So 13.12 / Di-Mi 08./09.12 / So 06.12 / Di 08.12 全对）、P5（"Mittwoch, den 2. Dezember" 正确；Wochenplan Mo 07.12–So 13.12 全对）、P6（27.11 周五、13.12 周日、12.12 周六）、P7（"Sonntag, 20. Dezember"——2026-12-20 确为周日；"Montag, dem 21. Dezember" 正确）、P8（13.12 周日、12.12 周六、8.12 周二、11.12 周五、2.12 周三、27.11 周五）。

### 4.3 全部日期与事实逐项核查（公开来源）——全部确认

- **联邦预算**：2026-11-27（周五）90 分钟终辩，555.94 Mrd €，316:260，无弃权，较 2026 年 +31.4 Mrd，草案 560.92，两名 CDU 议员投反对票（bundestag.de；dpa 经 finanzen.at）。
- **电税**：2027-01-01 起全体 2.05 → 0.1 ct/kWh，仅一年，欧盟下限，含税约 2.32 ct，3,500 kWh 家庭年省约 81 €（Stadtwerke Jena 恰为 81 €）；**4.98 Mrd € 税收减少额**由 Bundestag hib（Einzelplan 60）确认；他处 ~5–5.4 Mrd 为含增值税效应的约数。
- **Deutschlandticket**：2027-01-01 起 66.80 €，首次价格指数，2026-09-30 定价，2026-12-10 前可取消；2026-10-15 前签约的 DB 客户须于 2026-11-30（周一）前主动同意，否则订阅 2026-12-31 终止（bahn.de；antenne.nrw）。
- **德甲第 13 轮**：9 场对阵与开球时间与所印完全一致（HSV–Schalke 周五 20:30；周六 15:30 Paderborn–Elversberg、Köln–Leipzig、Stuttgart–Union、Dortmund–Augsburg；周六 18:30 Gladbach–Frankfurt；周日 15:30 Mainz–Freiburg、17:30 Hoffenheim–Bayern、19:30 Bremen–Leverkusen）；第 11 轮后积分榜与所印一致（Dortmund 24、Bayern 23、Freiburg 23、Leipzig 22、Leverkusen 22；bundesliga.com、DFB Datencenter、fussballdaten）；第 12 轮 12 月 4–6 日确认。
- **欧冠第 6 轮**：12 月 8–9 日确认；四场全确认（Bayern–Slavia 周二 12 月 8 日 21:00 MEZ、Man United–Leipzig 周二、Dortmund–Inter 周三 12 月 9 日、Stuttgart–Lille 周三）；第 5 轮后积分：Dortmund 10、Bayern 8、Stuttgart 7、Leipzig 6（wetten.eu 表）。
- **女子手球欧锦赛 2026**：12 月 3–20 日，F 组在布拉迪斯拉发，德国–瑞典周五 12 月 4 日 18:00，斯洛伐克–德国周二 12 月 8 日 18:00，前二进卡托维兹主轮，半决赛 12 月 18 日，决赛 12 月 20 日，队长 Antje Döll（德国–塞尔维亚时间见 §3 存疑）。
- **飞镖世锦赛 2027**：周五 12 月 11 日开赛，Alexandra Palace，**新 Great Hall**（非 West Hall），每场 5,000 观众（原约 3,250），史上首次九名德国选手，卫冕冠军 Littler，决赛 2027-01-03。
- **《Der Kater mit Hut》**：德国上映周四 12 月 10 日确认（Kinopolis、Mathäser、Zoo Palast、berlin.de）。
- **Spotify Wrapped**：2021-12-01 周三、2022-11-30 周三、2023-11-29 周三、2024-12-04 周三、2025-12-03 周三——均为 11 月 29 日–12 月 4 日间的周三；2026 年未公布，12 月 2 日为预测；正文正确地把 12 月 2 日标为 Prognose；统计期「至约 11 月中旬」有据（2025 年数据为 1 月至 11 月中旬）。
- **Dschungelcamp 2027**：第 20 季，18 集（史上最长），2027 年 1 月，RTL 确认未公布任何候选人；Bild 点名 Michelle、Serkan Yavuz、Isabell Horn（11 月 21–22 日），后又加 Thomas Helmer + Yasmina Filali（11 月 30 日）。正文「unter anderem Michelle, Serkan Yavuz und Thomas Helmer」确认无误，且均正确标注为未证实传闻（Serkan 11 月 22 日已否认；正文 "unbestätigte Gerüchte" 覆盖）。
- **冬季两项**：Hochfilzen 12 月 4–6 日，Le Grand-Bornand 12 月 10–13 日，集体出发周日 12 月 13 日（女 12:15、男 14:45），赛季首次集体出发，追逐赛周六 12 月 12 日。
- **圣诞假期 2026/27**：与所印完全一致——5 州 12 月 21 日（Hamburg、Mecklenburg-Vorpommern、Saarland、Sachsen-Anhalt、Schleswig-Holstein），10 州 12 月 23 日，Bayern 12 月 24 日（KMK 校历）。
- **Christkindlesmarkt**："Der Hauptmarkt ist seit dem Mittelalter ein Treffpunkt der Stadt" 不是错误——主语是 Hauptmarkt 广场（14 世纪），不是集市本身；集市本身可追溯至 16 世纪中叶，疑有中世纪晚期集市渊源（Nürnberg 旅游局）。
- **Haushaltsbegleitgesetz**：含糖饮料税 2028-01-01 起（25/30/35 ct/L），烈酒税 +20%（13.03 → 15.64 €/L）2027-01-01 起，养老金补贴削减；联邦参议院同意**不是**必需（NWB）；正文 "Der Bundesrat muss sich noch mit dem Haushaltsbegleitgesetz befassen — ein Termin stand nicht fest" 对 Einspruchsgesetz 的表述准确，无问题。
- **德国杯**：16 强 2026-12-01–02（8 场），四分之一决赛 2027-02-02–03 与 02-09–10；正文过去时 "wurde gespielt" 对 12 月 7 日刊期的报纸正确。
- **Chanukka 2026**：周五 12 月 4 日日落开始，第八支蜡烛周五 12 月 11 日，12 月 12 日周六夜幕结束，25 Kislev–2 Tevet 5787，36 支蜡烛 + shamash，两个安息日（Wikipedia、muenchen.de、Hebcal 系来源）。
- **"Rund 60 Prozent … KI-Tools"**：Google Shopping Report 2026（Ipsos 调查，2025 年 10 月–2026 年 1 月，n=4,095）——「约 60% 的德国消费者在圣诞购物中使用过 KI 工具或 KI 搜索功能」；Google 官方博客（2026-11-24）同样以现在时确认该数，且黑五热门搜索前三恰为 PlayStation 5、iPhone 18 Pro、Nintendo Switch 2，与正文三件礼物一致。数据来自 2025 赛季是报告本身的限定，正文的现在时表述与 Google 官方博客一致，不列为问题。Nürnberg 搜索统计归属 Ferienwohnungen.de 分析（2025 年 11/12 月数据，正文已披露该限定），未独立复核，按归属记录，不列为问题。
- 其他已核无误：P1「vor über 170 Jahren」（19 世纪石版画）大致正确；图片来源与 CREDITS.md 全对（6 张配图 PD/CC0；christmarkt.jpg 为 W50 新增 PD，经 Commons API；Borrani 都灵约 1830 CC0 Met；DVIDS 2010；Kepler 1903——「über 120 Jahre alt」在 123 年时正确；Highsmith LOC；1905 瑞士–法国）；ABSTRACT.txt 为法语单行，无 ASCII 双引号，含 VOL.7、日期、主题、A2–B2、150 道练习。
- 德语正文除 §1 外未发现拼写/语法错误。

### 4.4 8 张卡面目检——无溢出、无遮挡、无裁切

P1–P8（`cards/p1-front.png` … `p8-uebungen.png`，1950×2700）逐张目检：版式完整，无文字溢出、无遮挡、无图片裁切异常、无页脚侵入。P2 卡面可见 §1 三处之一（"Kündigen bis Mittwoch, 10. Dezember!"）；P5 卡面可见 F1（"der Pfeil — un lancer de fléchettes"）；P8 答案附录可见 F1 第二处；P7 卡面可见 F3。P3 Chanukkia 配图为居中裁切的上半部、P6 柱状图 49/58/63/66.80 递增正常、P8 答案附录字号虽小但清晰可读，均不构成问题。

### 4.5 门禁（本轮独立重跑，全部只读）

| 门禁 | 本轮结果 |
|---|---|
| freeze diff（core-de SVG vs 本版 SVG） | 运行正常；新增拉丁字符串 346、CJK 6（均为 U+3000）；P2 计数较前任 +32/−35 变为 +35/−38，系并行核心修复所致（§1） |
| freeze baseline（核心 8/8 字节一致） | 前任 02:56 运行结果：8/8；本轮另以 8 个 SVG 哈希与 KIT §9 逐一核对，全部一致（本版未动） |
| p8 extract | 150/150（joined 解析） |
| p8 compare（core vs 本版） | CLEAN（missing=[]、extra_count=0、keydiff=[]） |
| occlusion_audit | 0 flags（selftest OK，六类 planted 均触发，clean 对照静默） |
| sweep_text_overflow | 0 flags（right>1890 或 y>2690） |
| print/web 文字层 | 8/8 页逐页完全一致；pdftotext 各 47,083 字节，字节相等 |
| P8 最小字号 | 9.75pt（SOP §1.1 下限，低于 11.25pt 目标值，按步骤 4 记录） |
| verify_de.py fr | 本轮因并行核心修复断言中止（`content12.py:169 core value mismatch`），非本版问题；前任核心未改时结果为 problems 0 |
| `TO-FILL` 残留 | SVG 与 text 导出中均为 0 |

### 4.6 文件 SHA（本轮核对，与 KIT §9 一致）

- print PDF `Die-Lucerna-VOL7-de-fr.pdf`（14,192,922 字节）：`2044839b9123fd48fdae0b1152bb36750fb4bee9cafbe9edca3c54081c67192b`
- web PDF `Die-Lucerna-VOL7-de-fr-web.pdf`（1,678,774 字节）：`4374cb812494d58af8e2d660b09754c0c31452bb0b976b296659325f6e536b86`
- text 导出 `2026-w50-de-fr.text.md`（45,913 字节）：`c91a2f600a5b35d0bf8ec5324cb50adf8c317ace74574d6341385e64e472a54c`

## 待办（供协调员）

1. 核心修复同步：本版 P2 三处 Mittwoch → Donnerstag（核心已修，待重新 fanout）；同步后重跑本轮门禁。
2. 修复 F1–F3（法语层；F1 根因在核心 `content56.py:45`，建议一并修正）。
3. S1 塞尔维亚开球时间赛前留意（不阻塞）。
