定稿

# 校对报告 · 第二轮（round 2）—— de-fr（德文目标 · 法文读者）

- 刊期：2026-w50（2026-12-07–2026-12-13），VOL 7
- 校对日期：2026-12-02（UTC）
- 校对范围：`2026-w50-de-fr/` 全版 8 页、150 题、全部日期与事实、8 张卡面、全部标准门禁；另含 de-sync-A 同步内容（core-de fix1–fix4）逐项源码级核验
- 工作日志：`hidden_files/w50/scratch-de-fr-round2/`（门禁日志、星期核对、题键核对、金句核对）

## 结论：定稿

本轮全量校对**零问题**。de-sync-A 同步的全部改动（fix1、fix2 E1–E4、fix3、fix4）与 round1 的两项版级修复（F2、F3）均已逐字落地、旧串 0 残留；150 题逐题重推全对；全部日期星期核验通过；事实逐项新鲜核实；8 张卡逐张目检无溢出、无遮挡、无压页脚；机械门禁全部独立重跑通过。按 SOP §8，一整轮全量校对零问题，结论为**定稿**。

---

## §0 核对的三产物 SHA（与任务书一致，实测）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Die-Lucerna-VOL7-de-fr.pdf` | 14,193,352 B，8 页 | `f1bdc413144a4ae162b19f45b0fdf0c483dccb1a2aae039d803ea1eff672df22` |
| web PDF `Die-Lucerna-VOL7-de-fr-web.pdf` | 1,679,212 B（< 7 MB，带文字层） | `59384af4cb82ff662edd0ed357d6f765da9a4a92226b58c236e984b41bf70245` |
| `.text.md` `2026-w50-de-fr.text.md` | 46,031 B | `ed1104e4c01c92f80f1970660479453454625dddb4bb7bb78a5409524994e88d` |

`ABSTRACT.txt`：法语单行、无 ASCII 双引号，SHA `02a3036e1029696a74280069ea80233c646c76c0899e0aa1d76344cf5b6763fb`（与 KIT §9 一致）。

---

## §1 同步核验（de-sync-A，源码 / SVG / PDF / .text.md 四层）

逐项对照 core-de fix4 成品（`content*.py` 行号为两版共同行号），全部逐字一致：

| 核验项 | 核心原文位置 | de-fr 核验结果 |
|---|---|---|
| fix1 Donnerstag ×3 | content12 :169 / :181 / :241 | ✓ 三处均为 "Donnerstag, dem 10. Dezember" / "Donnerstag, 10. Dezember"；PDF 文字层、.text.md、P2 卡面三处均可见 |
| E1 560,92 定性句 | content56 :157 | ✓ "ist nicht der Regierungsentwurf — sie stand in der Beschlussempfehlung des Haushaltsausschusses (Drucksache 21/9062). Beschlossen wurden 555,94 Milliarden Euro." 逐字一致 |
| E1 P7 引句 + gloss | content7 :121 | ✓ 引句 "Wer 560,92 zitiert, zitiert einen alten Stand." 逐字一致；gloss 法语 "560,92 n'est pas la décision." |
| E2 DFB-Pokal 将来时 | content34 :151 | ✓ "Das Achtelfinale wird am 1. und 2. Dezember gespielt" 逐字一致 |
| E3 Bundesrat | content56 :160 | ✓ "befasst sich am Freitag, dem 18. Dezember … seine Zustimmung ist nicht nötig, er kann nur Einspruch einlegen" 逐字一致 |
| E3 Q91 键 A | content56 :253 | ✓ 键 "A"，注 "la date est fixée"；.text.md 答案附录 "91. A (la date est fixée)" |
| E4 Pfeil gloss | content56 :45 / :123 | ✓ "der Pfeil — la fléchette"（词表框 + Q75 答案注两处） |
| fix3 手球过去时 | content34 :150 | ✓ "Deutschland spielt am Freitag, dem 4. Dezember" |
| fix4 P5 框题 | content56 :35 | ✓ "WRAPPED & DSCHUNGELCAMP" 23pt；P5 卡面框题完整在框内 |
| round1 F2 横幅 | content12 :18 | ✓ "TROISIÈME DIMANCHE DE L'AVENT"（spacing 3，P1 卡面完整无溢出） |
| round1 F3 Kerze | content7 :73 | ✓ "die Kerze = la bougie" |
| 旧串残留 | — | ✓ 0 处（"Mittwoch, dem 10." / "wurde … gespielt" / "spielte am Freitag" / "Darts-Wurf" 全版均为 0；仅剩的 "Mittwoch" 是 content12 :134 欧冠句 "Dienstag und Mittwoch, 8./9. Dezember"，核心同文，合法——8.12 周二、9.12 周三已核） |

注：E3 句在 PDF 列间提取中被栏目标题行隔断，源码级 :160 已逐字核对，freeze baseline 8/8 证明出品 SVG 即当前源码产物（与 SYNC-LOG 口径一致）。

---

## §2 150 题逐题重推——全部正确

Q1–Q150 逐题对照题干、正文、P8 答案附录复核（算术、日期、词汇配对、语法形态、比较级、语序、对话动词人称、改写均无误），要点：

- P1 Q1–Q10：dritte / 12. Dezember / 13. Dezember / 555,94 / 0,1 / die Slowakei / B / C / A / C ✓
- P2 Q11–Q28：66,80 / 10. Dezember / 30. November / 21. Dezember / 13. Dezember / 66,80 / 45,60 / 11. Dezember（13−2）/ 7 / 1.257 / B / A / B（2025）/ A（PlayStation 5）/ 配对 25b·26d·27a·28c ✓
- P3 Q29–Q46：Richtig / Falsch（Chanukka 犹太节）/ Richtig / Falsch（九臂）/ Richtig / Adventskranz / Chanukkia / Schamasch / Lichtträgerin / Prolog / B（36+Schamasch）/ A（Ankunft）/ C（Kerzenkranz）/ A（10.12）/ 三句排序全对 ✓
- P4 Q47–Q64：B（周日 17:30）/ C（Dortmund 24 分）/ B（欧冠 10 分）/ A（Slowakei）/ C（mindestens neun）/ 配对 52b·53d·54a·55c / mehr（24>23）/ später（17:30>15:30）/ früher（飞镖先于顶赛）/ mehr（10>8）/ A（周五 20:30）/ B（周六 18:30）/ C（周二 18:00）/ A（周日 15:30）/ C（周日 19:30）✓
- P5 Q65–Q82：A（2. Dezember）/ B（Mitte November）/ B（18）/ B（keinen einzigen）/ B（mindestens neun）/ Wrapped / Top-Künstler / Prognose / Gerücht / Session / Pfeil（la fléchette）/ sollen 四句 / Richtig / Falsch（2027 年 1 月）/ Richtig ✓
- P6 Q83–Q100：A（49）/ C（63）/ B（66,80）/ B（+3,80）/ B（+5）/ A（+9）/ A（555,94）/ B（2,05）/ A（la date est fixée）/ C（27. November）/ wurde / ob / sucht / beginnt / Haushalt / Stromsteuer / Mindestmaß / Kilowattstunden ✓
- P7 Q101–Q112：leuchtet / an / Kerzen / A（dunkel）/ Adventskranz / Weihnachtsmarkt / Stromsteuer / A（Deutschland + Ticket）/ soll / würde / "Es ist fraglich, ob RTL die Namen bestätigt." / B（Gerücht）✓
- P8 Q113–Q150：A（zündet…an）/ A（endet）/ A（backt）/ B（schaut）/ A（beginnt）/ A（spielt）/ A（wird）/ B（denkt…nach）/ B（13. Dezember）/ B（13. Dezember）/ C（12. Dezember）/ B（vier）/ A（27. November）/ B（2,05）/ B（Slowakei）/ B（2. Dezember）/ A（dritte Kerze）/ B（12. Dezember）/ B（Handball-EM）/ A（"Schöne, volle Woche"）/ 四句排序 / 四句改写（含 "Der Staat senkt die Stromsteuer 2027 auf 0,1 Cent." 主动句）/ 配对 141b·142c·143d·144a / 对话 145 A（zünde）·146 B（machst）·147 A（warte）·148 A（backe）·149 A（gehe）/ 150 开放写作 ✓
- 范文 "Meine Woche im Advent" 实数恰为 **100 词**（脚本计数）。
- 编号完整性：P8 extract 150/150；.text.md 行首编号 1–149 + 附录 "150. offene Aufgabe (à évaluer librement)"；注册表核账：125 次 ex 调用 + 14 次 reg_ex（cloze 8 + 对话 5 + 开放 1）+ 12 次 match_set（3 组 ×4）− 1 条注释内 "Flow.ex()" 误计 = 150，闭合。
- P7 "Sätze der Woche" 8 句逐字摘自本期正文（源码级各出现 2 次：正文 1 次 + P7 1 次），页码标注 Seite 1/3/3/2/5/4/6/6 全对；法语 gloss 全为法语。
- 跨页引用全对：P1 "La suite page 3" / "La suite pages 3 et 7"、"(Seite 6/4/2)"、"IN DIESER AUSGABE" 页码与级别、P5 "mehr dazu auf Seite 7"（sollen 在 P7）、P7 "« das Licht » (page 1)"、P8 "VOL.8 (Seite 7, «Leserbriefe»)"。

---

## §3 全部「星期 + 日期」配对——全部正确

从 8 个 SVG 提取全部星期+日期配对并逐项对日历核对（Europe/Berlin，脚本 `weekday-check-r2.log`）：15 组全称配对 + 全部赛程缩写（Fr/Sa/So/Di/Mi/Mo + 日期）全部正确，包括：13.12 周日、10.12 周四、18.12 周五、30.11 周一、21.12 周一、23.12 周三、24.12 周四、20.12 周日、4.12 周五、6.12 周日、8.12 周二、9.12 周三、11.12 周五、12.12 周六、27.11 周五、2.12 周三；Wochenplan Mo 07.12–So 13.12 全对；Adventssonntage 29.11 / 6.12 / 13.12 / 20.12 全为周日。

唯一脚本"不匹配"为正则误报，非错误：P5 句 "Alle fünf Ausgaben seit 2021 erschienen an einem Mittwoch zwischen dem 29. November und dem 4. Dezember"——句意是五期 Wrapped 各落在 11 月 29 日–12 月 4 日之间的某周三，并非称 11 月 29 日本身是周三；五期日期 2021-12-01、2022-11-30、2023-11-29、2024-12-04、2025-12-03 经 `date -d` 核实确全为周三。

---

## §4 全部事实逐项新鲜核实（2026-12-02 检索）——全部确认

- **联邦预算**：bundestag.de 官方——2026-11-27（周五）90 分钟终辩后通过，555,94 Mrd €，316:260，无弃权，较 2026 年 +31,4 Mrd，政府草案 555,43 Mrd，Drucksache 21/9062 在列。注：个别媒体称 317 票赞成，官方记录为 316，本版用 316 与官方一致。
- **电税**：2027-01-01 起 2,05 → 0,1 ct/kWh（欧盟下限，20,50 → 1 €/MWh），仅限 2027 年，含税约 2,3 ct（1,95 × 1,19 ≈ 2,32），3.500 kWh 家庭年省约 81 €，Mindereinnahmen 4,98 Mrd €，Bundesrat 下次全会 12 月 18 日。
- **Deutschlandticket**：2027-01-01 起 66,80 €（首次价格指数），DB 客户须于 2026-11-30 前主动同意、否则订阅 12 月 31 日终止，退订截止 12 月 10 日。
- **德甲第 13 轮**：9 场对阵与开球时间全部一致（HSV–Schalke 周五 20:30；周六 15:30 Paderborn–Elversberg、Köln–Leipzig、Stuttgart–Union、Dortmund–Augsburg；周六 18:30 Gladbach–Frankfurt；周日 15:30 Mainz–Freiburg、17:30 Hoffenheim–Bayern、19:30 Bremen–Leverkusen）；第 11 轮后积分榜 Dortmund 24、Bayern 23、Freiburg 23、Leipzig 22、Leverkusen 22 与所印一致。
- **欧冠第 6 轮**：12 月 8–9 日；Bayern–Slavia、Man United–Leipzig 周二 21:00，Dortmund–Inter、Stuttgart–Lille 周三 21:00；第 5 轮后积分 Dortmund 10、Bayern 8、Stuttgart 7、Leipzig 6。
- **女子手球欧锦赛**：12 月 3–20 日，F 组布拉迪斯拉发，德国–瑞典 12 月 4 日、德国–塞尔维亚 12 月 6 日、德国–斯洛伐克 12 月 8 日，前二进卡托维兹主轮，半决赛 12 月 18 日，决赛 12 月 20 日，队长 Antje Döll。
- **飞镖世锦赛**：12 月 11 日–2027 年 1 月 3 日，Alexandra Palace **Great Hall（首次）**，每场 5.000+ 观众，九名德国选手已确认（Schindler、Springer、Pietreczko、Clemens、Hopp、Wenig、Klose、Krohne、Weber），卫冕冠军 Littler，揭幕战 12 月 11 日晚。
- **《Der Kater mit Hut》**：德国上映 12 月 10 日（周四）。
- **Spotify Wrapped**：2021–2025 五期确全为 11 月 29 日–12 月 4 日间的周三；2026 年未公布，12 月 2 日为预测；统计期"至约 11 月中旬"有据。
- **Dschungelcamp 2027**：第 20 季，18 集（史上最长），2027 年 1 月，RTL 未确认任何候选人；Bild 点名 Michelle、Serkan Yavuz、Isabell Horn（11 月 21–22 日），后加 Thomas Helmer + Yasmina Filali（11 月 30 日）；正文三人均标注未证实传闻，Serkan 11 月 22 日已否认亦在覆盖内。
- **冬季两项**：Le Grand-Bornand 12 月 10–13 日；集体出发周日 12 月 13 日（女 12:15、男 14:45），追逐赛周六 12 月 12 日。
- **Chanukka 2026**：12 月 4 日（周五）日落开始，第八支蜡烛 12 月 11 日（周五），12 月 12 日（周六）夜幕结束，25 Kislev–2 Tevet 5787，36 支蜡烛 + shamash，两个安息日。
- **圣诞假期**：5 州 12 月 21 日（周一），10 州 12 月 23 日，Bayern 12 月 24 日（KMK 校历，与所印一致）。
- **其余**：Christkindlesmarkt "Hauptmarkt 自中世纪为城市聚会点"（主语为广场，非集市本身）；Haushaltsbegleitgesetz 含糖饮料税 2028-01-01、烈酒税 +20%、养老金补贴削减，Bundesrat 同意非必需（Einspruchsgesetz）；"Rund 60 Prozent KI-Tools"（Google Shopping Report 2026 / Ipsos，n=4,095，正文已披露 2025 年数据限定）；Nürnberg 搜索统计归属 Ferienwohnungen.de（2025 年 11/12 月数据，正文已披露限定）；图片 6 张 PD/CC0，`assets/CREDITS.md` 逐张核许可，图说与出处全对。

---

## §5 8 张卡逐张目检——无溢出、无遮挡、无裁切、无压页脚

P1–P8（`cards/*.png`，1950×2700）逐张目检：

- P1：横幅 "TROISIÈME DIMANCHE DE L'AVENT" 完整无溢出；头条、图片、图注、Blitzquiz 全清。
- P2：三处 Donnerstag 均可见；RECHNEN 算式、Achtung 框、练习 A–D 全清。C/D 两栏目标题落在前一栏底部、内容在下一栏顶部——与核心 P3/P4 同款流水布局（核心 P3 的 B/C/D 栏目标题同样落在前栏底部），属本报既有排版行为，非缺陷（已逐坐标核对核心 SVG）。
- P3：Chanukkia 配图为居中裁切的上半部（round1 已裁定非问题）；Kino "Am Donnerstag, dem 10. Dezember" 可见。
- P4：赛程表 11 行全清；"spielt" 与 "wird … gespielt" 可见；栏顶 "erscheinen in VOL.8." 为第 12 轮赛果句跨栏换行的末行，非重复。
- P5：框题 "WRAPPED & DSCHUNGELCAMP" 完整在框内；"der Pfeil — la fléchette" 可见；Wochenplan 七行全对。
- P6：E1/E3/Q91 A 落地；柱状图 49/58/63/66,80 递增正常。
- P7：8 句金句 + 法语 gloss、"die Kerze = la bougie"、Fehlerklinik 四组、读者园地法语披露、下期预告全清。
- P8：A–H 八组、对话 G（145–149）、范文（100 词）、答案附录 150/150 全清；字号虽小但清晰可读。

---

## §6 讲解层（法语）——全母语，无德语残留

- 全部题干说明、词汇注释、语法讲解、答案简析均为法语原生：P1 桥接 gloss、P2–P6 Note 框、P7 工具箱/诊所点评、P8 答案附录 157 条括号简析逐条扫描，无德语讲解残留（括号内德语仅为答案词本身，如 "Kerzen (Pluriel : drei Kerzen)"，或题干原句引用如 "(Beginnen Sie mit „Am 13. Dezember ...“)"，均属正确）。
- 德语正文拼写、重音、性数配合、变位、标点未发现错误；"der Advent" 阳性、"sinken/senken"、"die Steuer" 单数等易错点在诊所页均正确处理。

---

## §7 门禁（本轮独立重跑，全部只读；日志见 scratch-de-fr-round2）

| 门禁 | 本轮结果 |
|---|---|
| freeze baseline（出品 SVG 由源码重建） | **8/8** 字节一致 |
| freeze diff（core-de SVG vs 本版 SVG） | rc=0；新增拉丁串 342、CJK 6（均为 U+3000 全角空格）；德语正文零差分 |
| p8 extract | **150/150** |
| p8 compare（core vs 本版） | **CLEAN**（missing=[]、extra_count=0、keydiff=[]） |
| occlusion_audit | **0 flags**（自检 OK，六类 planted 全部触发，clean 对照静默） |
| boxtitle_check | **0 DEFECT**（28 框题 / 238 正文行） |
| spill_sweep | **0 SPILL**（82 OBSERVE，均为已裁定非 spill 类别） |
| sweep_text_overflow | **0 flags**（右缘 >1890 或 y>2690） |
| print/web 文字层 | 逐页 8/8 完全一致；pdftotext 各 **47,206 字节**，字节相等 |
| P8 最小字号 | **9.75 pt**（SOP §1.1 下限，与核心同值） |
| TO-FILL 残留 | SVG 与 .text.md 均为 **0** |
| run.py（本轮复跑核数） | TOTAL 150；重建 8 SVG 与 KIT §9 哈希逐字节一致（版文件未改动） |

---

## §8 已知裁决（不重议、不列为问题）

1. de 核心 ABSTRACT「555.94 亿欧元」10 倍错——填数轮统一修；本版 ABSTRACT.txt 未动。
2. T-1/T-2 模板项（P8 字号、P1 无首字下沉）——填数轮处理。
3. 手球句尾措辞差异：本版 content34 :150 为 "die Ergebnisse stehen noch aus"，核心为 "die Ergebnisse erscheinen in VOL.8"——同步前已存在，填数轮统一修核心措辞时一并同步。

## §9 存疑未定（不计入问题，留协调员留意）

### S1 — 手球德国–塞尔维亚开球时间：18:00 与 15:30 来源冲突，未定（round1 遗留，本轮复核无变化）

- **本版写法**：P4 正文 "am Sonntag, dem 6. Dezember, gegen Serbien (18 Uhr)" + 赛程表 "So 06.12. 18.00 Handball-EM: Deutschland – Serbien (Bratislava)"。
- **支持 18:00 的新证据（本轮）**：sportradar（"Sunday, 6 December 2026 9:00 AM PST" = 18:00 CET）、score24（23:00 于 UTC+6 时区 = 18:00 CET）；另有 handball-world、EHF 小组赛 18:00/20:30 时段惯例（round1）。
- **支持 15:30 的来源**：ran.joyn.de、ZDF 新闻稿（round1 已记录）。
- **处理**：EHF 官方赛程页未能直接抓取裁决；Q62（斯洛伐克 18:00）无误，无任何题目依赖塞尔维亚时间。**本版 18:00 有充分依据，不列为问题**，仅记录冲突供协调员赛前留意。
