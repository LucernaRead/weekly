# W50 de-en 第一轮校对报告（Round 1）

- 版次：2026-w50，刊期 2026-12-07–2026-12-13，VOL 7
- 版别：de-en（德语目标语 / 英语读者）
- 校对员：Round 1（重派，独立完整一轮；前任做到 02:57 无报告，仅门禁脚本留存）
- 校对时间：2026-12-01（UTC 约 03:00–05:30）
- 核验范围：正文全文、150 题逐题重推、全部「星期 + 日期」配对、全部关键事实（公开来源）、8 张卡面目检、全部标准门禁只读重跑

## 结论：未定稿

**阻塞项共 4 项**：已知核心问题 K1（P2 星期错误 ×3，本版仍未同步）＋ 版级问题 E1、E2、E3。
修法：K1 待核心修复后 fan-out 同步；E1、E2、E3 均为核心文本（core-de 同文），需先在 core-de 修、再同步到本版；修后重渲染，须重新完整校对一轮（SOP §8：定稿须整轮零问题）。

## 文件指纹（校对时版本，未改动）

- 正文 `2026-w50-de-en.text.md`：44,903 B，SHA-256 `a0454373c7b625b78c97a81510c4d9fa9d754a604fc6cef6d1429e2534f5604b`
- 印刷版 PDF：14,188,271 B，SHA-256 `6239899a984b07ad6da80b9b40c8c554e0f805331519e5f3e6519b8e8e796b3b`
- 网页版 PDF：1,674,098 B，SHA-256 `be6c16d1dbd88fb080234630267ea0aa4ee01d21622d0c8e0a7eff56b5b5c5b1`
- print/web pdftotext 均为 46,035 B，内容完全一致。

## 已知核心问题（不计入版级问题，待核心修复后同步）

### K1 — P2「Mittwoch, dem 10. Dezember」×3，2026-12-10 是星期四

- 位置（本版 P2，3 处）：
  1. 侧栏「DAS DEUTSCHLANDTICKET」：「Kündigen bis Mittwoch, 10. Dezember!」
  2. 正文：「Wer kündigen will, muss bis Mittwoch, dem 10. Dezember, kündigen.」
  3. 「RECHNEN WIR MAL」注：「Achtung: Die Kündigung des Deutschlandtickets muss bis Mittwoch, dem 10. Dezember, bei der Bahn sein.」
- 证据：`date -d`（Europe/Berlin）2026-12-10 为 Donnerstag；同期 P3（「Der Kater mit Hut」10.12.）与 P5 周计划（Do 10.12.）均正确写 Donnerstag。本版 SVG 仍含 3 处 "Mittwoch"。
- 进展（校对中观察到）：核心修复已于 2026-12-01 05:14:30–05:14:55 UTC 落地，core-de 8 页 SVG 全部重写；core-de P2 现为 "Donnerstag" ×3、"Mittwoch" 0 处。本版尚未同步，需 fan-out 后重渲染。
- 定性：核心级日期错误（已知，不计入本版问题清单）；阻塞定稿。

## 版级问题清单

### E1 — P6：560,92 亿的来源标签错误（事实性措辞错误）

- 位置：P6 正文「Wichtig: Die Zahl 560,92 Milliarden Euro aus dem Entwurf ist falsch — sie war der Entwurf, nicht der Beschluss. Wer den Entwurf zitiert, zitiert einen alten Stand.」
- 证据：560,92 Mrd € 是**联邦议院预算委员会的决议建议**（Beschlussempfehlung，Drucksache 21/9062；预算清理会议 2026-11-12/13 夜），不是「政府草案」；政府草案（Regierungsentwurf）为 555,43 Mrd €。最终通过数 555,94 = 560,92 − 4,98（ stromsteuer 减收）无误，但把委员会建议数说成「der Entwurf」教错了来源。P7「Sätze der Woche」引句「Wer den Entwurf zitiert, zitiert einen alten Stand.」引自 P6 原文，须随同修改。
- 定性：事实性措辞错误（轻微但在正文纠错段内——一段纠正错误数字的文字本身含有错误的来源标签）。
- 修复指向：核心文本（core-de P6/P7 同文）。core-de P6 改为如「…aus der Beschlussempfehlung des Haushaltsausschusses ist falsch — sie war der Ausschussbeschluss, nicht der Beschluss」；P7 引句同步。修后同步本版、重渲染、重校。

### E2 — P4：DFB-Pokal 句时态与自相矛盾（核心文本）

- 位置：P4 正文「DFB-Pokal: Das Achtelfinale wurde am 1. und 2. Dezember gespielt — alle acht Ergebnisse erscheinen in VOL.8.」
- 证据：本期截稿时为 11 月 30 日，12 月 1–2 日的比赛尚未进行；「wurde … gespielt」（已赛）与「alle acht Ergebnisse erscheinen in VOL.8」（结果尚未可刊）自相矛盾。同页其余 TO-FILL 均用现在时披露未决状态（「Die Ergebnisse des 12. Spieltags … stehen noch aus」「Hochfilzen-Ergebnisse … stehen noch aus」）。core-de P4 含同句（"Achtelfinale wurde"），属核心文本。
- 定性：时态/逻辑不一致（轻微）。
- 修复指向：core-de P4 改为「Das Achtelfinale wird am 1. und 2. Dezember gespielt」；修后同步本版。

### E3 — P6：Bundesrat 句表述不精确（未核实）

- 位置：P6「Offene Frage」段：「Der Bundesrat muss sich noch mit dem Haushaltsbegleitgesetz befassen — ein Termin stand nicht fest.」
- 证据：据 NWB（2026-11-30），Bundesrat 对该 Begleitgesetz 的**同意并非必需**（Einspruchsgesetz：可提异议，无需同意）；「muss sich noch befassen」夸大了其必要性。另「ein Termin stand nicht fest」在核查来源中未找到佐证（KIT §6 已列为未核实项）。
- 定性：表述不精确 / 未核实（轻微）。
- 修复指向：核心文本（core-de P6 同文）。建议核实 Bundesrat 是否已有审议日期；措辞改为如「Der Bundesrat kann noch Einspruch einlegen; eine Zustimmung ist nicht erforderlich」或删除「muss」。修后同步本版。

## 打磨建议（非阻塞，不影响定稿判定；可随修同步或留待下期）

### S1 — 页脚与刊头单复数不一致

全 8 页页脚为「TEXTS IN GERMAN EXPLANATIONS IN ENGLISH」，P1 刊头副标为「TEXT IN GERMAN EXPLANATIONS IN ENGLISH」。建议统一为「TEXT IN GERMAN」（core-de 页脚为「TEXT AUF DEUTSCH」，属 fan-out 翻译层）。

### S2 — P7 工具箱英译不贴切

「Es steht noch aus. = The result is still missing.」——「ausstehen」意为「尚待公布/未定」，更贴切译法为「The result is still pending / still to come」；「missing」易误解为「丢失」。建议改为「The result is still pending.」

### S3 — P2/P5「60% KI-Tools」宜注明来源年份

「Rund 60 Prozent der deutschen Weihnachtseinkäufer nutzen KI-Tools für die Geschenkesuche.」该数为 Google Shopping Report 2026 / Ipsos 调查（2025-10 至 2026-01，圣诞季 2025 数据），Google 博客现作 2026 季呈现。建议加来源，如「laut Google/Ipsos-Umfrage」，避免读者误以为是 2026 季实测。

## 核查通过摘要

### 150 题逐题重推：全部一致，无出入

- P1 Q1–10、P2 Q11–28、P3 Q29–46、P4 Q47–64、P5 Q65–82、P6 Q83–100、P7 Q101–112、P8 Q113–150 逐题由正文重推，答案与 P8 答案页一致。
- 抽查算式：63+3,80=66,80；3,80×12=45,60；13.12−2d=11.12；20.12−13.12=7d；49→58 +9、58→63 +5、63→66,80 +3,80；555,94−524,54=31,40；1,95 ct×3.500 kWh×1,19 ≈ 81 €/年。
- P8 模范短文 «Meine Woche im Advent» 手数恰为 100 词。
- P7「Sätze der Woche」8 句与 P1–P6 原文逐字核对一致；P7 Fehlerklinik 4 组纠错（senken/sinken、der Advent、Verbzweit、die Steuer ist）均正确。

### 全部「星期 + 日期」配对：除 K1 外全部正确

（`date -d`，Europe/Berlin）Sonntag 13.12、Freitag 27.11、Dienstag 8.12、Freitag 11.12、Samstag 12.12、Freitag 4.12、Montag 30.11、Montag 21.12、Sonntag 6.12、Mittwoch 2.12、Donnerstag 10.12（P3 电影、P5 周计划）、Sonntag 20.12、Adventssonntage 29.11/6.12/13.12/20.12、P5 周计划 Mo 07.12–So 13.12、P4 欧冠 Di 8.12/Mi 9.12、P2「elf Tage」（13.12→24.12）均正确。

### 关键事实核查（公开来源，2026-12-01）：全部确认

- 预算：Bundestag 2026-11-27 通过，555,94 Mrd €，316:260，无弃权，90 分钟终辩；较 2026 年（524,54）+31,40 Mrd；两名 CDU 议员投反对票（dpa）。
- Stromsteuer：20,50→1 €/MWh（仅 2027 年，欧盟最低标准）；家庭 2,05→0,1 ct/kWh；含增值税减负约 2,3 ct；3.500 kWh 约省 81 €/年；减收 4,98 Mrd €；Zuckergetränkesteuer 自 2028 年；Bundeszuschuss zur Rente 削减；Spirituosensteuer +20%（1.303→1.564 €/hl，2027-01-01 起，Bundestag 2026-11-27 通过）。
- 德甲第 13 轮（12-11–13）：HSV–Schalke 周五 20:30；周六 Paderborn–Elversberg、Köln–Leipzig、Stuttgart–Union、Dortmund–Augsburg 15:30、Gladbach–Frankfurt 18:30；周日 Mainz–Freiburg 15:30、Hoffenheim–Bayern 17:30、Bremen–Leverkusen 19:30。第 11 轮后积分榜 Dortmund 24、Bayern 23、Freiburg 23、Leipzig 22、Leverkusen 22 准确。
- 欧冠第 6 轮：周二 8.12 Bayern–Slavia、Man Utd–Leipzig 21:00；周三 9.12 Dortmund–Inter、Stuttgart–Lille。第 5 轮后 Dortmund 10、Bayern 8、Stuttgart 7、Leipzig 6 准确。
- 女手欧锦赛 F 组（Bratislava）：德国–瑞典 周五 4.12 18:00、德国–塞尔维亚 周日 6.12 18:00、斯洛伐克–德国 周二 8.12 18:00；前二进 Katowice 主轮；半决赛 周五 18.12、决赛 周日 20.12 18:00；队长 Antje Döll。注：ran.joyn.de 一处写塞尔维亚场为 15:30，但 handball-world、dyn、DHB 赛程表均为 18:00，采信多数权威来源。
- 飞镖世锦赛 2027：周五 11.12.2026 开幕，Alexandra Palace Great Hall 首次启用，单场 >5.000 观众，卫冕冠军 Luke Littler，至少九名德国选手（纪录）。
- 冬季两项 Le Grand-Bornand 12-10–13：首个 Massenstart 周日 13.12（女子 12:15、男子 14:45）；Hochfilzen 12-4–6。
- 「Der Kater mit Hut」：德国上映 周四 10.12.2026，动画，107 分钟。
- Dschungelcamp 2027：第 20 季，2027 年 1 月，18 集（史上最长），RTL 至今未确认任何候选人；Bild 点名 Michelle、Serkan Yavuz、Thomas Helmer 等均为未证实传闻，正文已正确标注。
- Spotify Wrapped：2021-12-01（三）、2022-11-30（三）、2023-11-29（三）、2024-12-04（三）、2025-12-03（三）皆为周三、落在 11-29–12-04 之间；2026 年预测周三 12-02，未确认；统计口径「1 月 1 日至约 11 月中旬」与来源一致。
- Chanukka 5787：日落周五 12-04 开始、周六 12-12 夜结束；第 8 支烛周五 12-11；两个安息日（12-05、12-12）；1+…+8=36 支烛 + Schamasch。
- 圣诞学校假期 2026/27：12-21 起 5 州（Hamburg、Mecklenburg-Vorpommern、Saarland、Sachsen-Anhalt、Schleswig-Holstein）、12-23 起 10 州、Bayern 12-24，合计 16 州准确。
- Deutschlandticket：63→66,80 €/月（2027-01-01 起）；每月 10 日前可取消；2026-10-15 前签约者须于 2026-11-30 前同意调价，否则 2026-12-31 终止（bahn.de）。
- Ferienwohnungen.de 排名：Nürnberg 1.345、Aachen 1.257、Erfurt 1.236 次搜索/千居民；数据为 2025 年 11–12 月；正文已正确说明是搜索兴趣、非游客数。
- DFB-Pokal：16 强 2026-12-01–02（8 场）；8 强 2027-02-02–03 及 02-09–10。

### 8 张卡面目检：无溢出、无遮挡、无截断

p1-front、p2-leben、p3-kultur、p4-sport、p5-jugend、p6-vertiefung、p7-sprache、p8-uebungen 逐张查看：文字无溢出边框、无重叠、无截断；图片与图注完整；页脚齐全。P4 正文跨栏断句（"…stehen noch aus — sie / erscheinen in VOL.8."）为正常栏间续接。P2 卡面可见 K1 的 3 处 "Mittwoch"（见上）。

### TO-FILL（非问题，留待补填轮）

KIT §6 的 9 项 TO-FILL 均已在正文以「Ergebnis steht bei Redaktionsschluss noch aus」/「stehen noch aus」如实披露：德甲第 12 轮、DFB-Pokal 16 强、手球德国–瑞典/塞尔维亚、Spotify Wrapped 12-02 状态、飞镖抽签与德国首轮对阵、Hochfilzen 成绩、Bundesrat 日期/结果、真实读者来信、第 12 轮后积分榜。

## 门禁结果（只读重跑，2026-12-01）

| 门禁 | 结果 |
|---|---|
| freeze diff（core→edition） | rc=0；TOTAL 新增 CJK 6（全为 U+3000）、新增 Latin 字符串 324；分计 p1 +25/−18、p2 +33/−38、p3 +44/−46、p4 +23/−27、p5 +39/−45、p6 +28/−31、p7 +46/−48、p8 +92/−86。新增均为英文注释（预期）；德语核心正文无改动。注：core-de 于 05:14 UTC 重写后复测，数字与重跑前一致，稳定。 |
| p8 提取 | 150/150 |
| p8 对比 | **CLEAN**（missing=[]、extra=[]、keydiff=[]） |
| occlusion | 自检 OK，**0 flags** |
| print/web 文字层 | 完全一致，46,035 B |
| P8 最小字号 | **9.75pt**（≥9.75pt） |
| sweep_text_overflow | **0 flags** |

门禁脚本：`scratch-de-en-proof1/run_gates_de.py`（全 de fan-out 版重跑，约 40 秒）；复测日志 `gates-rerun-proof1.log`；最终 freeze 日志 `freeze-diff-final-proof1.log`。
