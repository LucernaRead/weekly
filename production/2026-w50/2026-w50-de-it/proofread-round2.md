# 校对报告 · 第二轮（round2）— 2026-W50 de-it

未定稿：1 个问题

- 版：2026-w50-de-it（目标语德语 × 读者母语意大利语），VOL.7，刊期 2026-12-07–2026-12-13
- 校对员：round2（独立完整一轮，针对 de-sync-A 同步后成品）
- 校对时间：2026-12-01（多伦多）
- 依据：SOP.md（仓根正本，commit 1462daca）、WEEKLY-KIT.md、ABSTRACT.txt、SYNC-LOG.md（scratch-de-sync-A）、SVG/PDF/.text.md 实物、门禁工具独立重跑
- 只读核验：未改任何版文件、未重渲染、未跑 insert.py、未 commit、未 push、未碰其他周、未发 Discord、未跑 lint --write、未手改 index.json、未取渲染锁

## 结论

**未定稿：1 个问题。**150 题逐题重推全部正确，全部日期与事实逐项新鲜核实无误，8 张卡逐张目检无溢出、无遮挡，全部标准门禁独立重跑全绿，同步项（fix1–fix4）与核心 fix4 逐字一致、旧串 0 残留。唯一问题是 P7 工具箱一条意大利语 gloss 用了非惯用译法（见问题清单第 1 项），修后须重渲染并再做一轮全量校对方可定稿。

## 核对的三产物 SHA（实测，与任务给定值逐字节一致）

- print PDF `Die-Lucerna-VOL7-de-it.pdf`：14,188,975 B，SHA-256 `03d127a016560e99dfe9558b725ed8e7e91c1dc5d7c4710aa860bcb4b2a8bbad`
- web PDF `Die-Lucerna-VOL7-de-it-web.pdf`：1,674,815 B（< 7 MB），SHA-256 `7ae151418cda4ad224cc19f4276835cb058552a6878f66e2ac496a1a41a928bb`
- `.text.md` `2026-w50-de-it.text.md`：45,448 B，SHA-256 `1f73b99f72098e1e77a8714b738a9f1463f35225567b79ef786ce838c5f2e63f`

## 问题清单

### 1. P7 工具箱 gloss「die Kerze = una luce di cera」不是意大利语惯用译法

- **位置**：P7「DER WERKZEUGKASTEN」框，`content7.py:73`，已印在 `svg/p7-sprache.svg` 与 `cards/p7-sprache.png` 上。
- **原文**：`die Kerze = una luce di cera`
- **证据**：
  - 意大利语里「蜡烛」是 `la candela`，「una luce di cera」（一盏蜡做的灯）不是惯用说法，是德语核心 gloss `ein Licht aus Wachs`（core-de `content7.py:73`）的字面直译，不是意大利语对应词。
  - 同版本内前后不一致：同一框下一行即 `anzünden = accendere una candela`；P1 词表 `Kerze anmachen: accendere una candela`；P7 金句 gloss「La domenica in cui brucia la terza candela」——全版其余各处均用 `candela`，唯独此处用 `luce di cera`，读者学不到意大利语对应词。
  - 同类项已有裁定先例：de-fr 版完全相同的 gloss（`une lumière en cire`）在 fr round1 被列为 F3，sync-A 已修为 `la bougie`（de-fr `content7.py:73` 现为 `die Kerze = la bougie`）；de-it 版同一缺陷在 it round1 未被指出、sync-A 未修，至今残留。
- **应改法**：`content7.py:73` 改为 `die Kerze = la candela`（映射文件 `translations.json` / `supplement_de.json` 如含此串须同步改）；重渲染后复跑全部门禁，再做一轮全量校对。

## 1. 同步核验（对照 core-de fix4 成品，源码 / SVG / PDF 文字层 / .text.md 四层）

全部逐字一致，旧串 0 残留：

| 核验项 | 本版源码 | 核心对照 | SVG / PDF / .text.md |
|---|---|---|---|
| fix1 Donnerstag ×3 | content12.py :169 / :181 / :241 | 逐字一致 | PDF 文字层 `Donnerstag` ×4（含 P3 电影句 `Am Donnerstag, dem 10. Dezember`）；`Mittwoch, dem 10. Dezember` 0 处 |
| E1 560,92 定性句 | content56.py :157（Beschlussempfehlung, Drucksache 21/9062；Beschlossen 555,94） | 逐字一致 | P6 卡面在位；`555,94 Milliarden Euro` 全版 6 处（SVG 与两 PDF 一致；SYNC-LOG 写的 ×7 为计数口径差异，非缺失） |
| E1 P7 金句 7 | content7.py :121，引句逐字一致，gloss `560,92 non è la decisione.` | 引句逐字一致 | P7 卡面在位 |
| E2 DFB-Pokal 将来时 | content34.py :151 `wird am 1. und 2. Dezember gespielt` | 逐字一致 | P4 卡面在位 |
| E3 Bundesrat | content56.py :160（18. Dezember 全会、同意非必需、只能 Einspruch） | 逐字一致 | P6 卡面在位 |
| E3 Q91 键 A | content56.py :253 键 `A`，注 `la data è fissata`；.text.md `91. A (la data è fissata)` | 键与题干逐字一致（注为意语译文，属 fan-out 惯例） | 答案附录在位 |
| E4 Pfeil gloss | content56.py :45 / :123 `der Pfeil — la freccetta` | 德语词逐字一致（`der Wurfpfeil`），注为意语 | P5 词表与 Q75 答案注在位；`Darts-Wurf` 0 处 |
| fix3 手球过去时 | content34.py :150 `Deutschland spielt am Freitag` | 逐字一致 | P4 卡面在位 |
| fix4 P5 框题 | content56.py :35 `WRAPPED & DSCHUNGELCAMP` 23pt | 逐字一致 | P5 卡面框题无溢出（目检） |
| 旧串残留 | `Mittwoch, dem 10.` / `wurde … gespielt` / `spielte am Freitag` / `Darts-Wurf` 源码 + SVG + .text.md 均为 0 处；仅剩的 `Mittwoch` 均为合法句（欧冠 8./9.、Wrapped 周三、content8 各题） | — | — |

## 2. 150 题逐题重推（全部正确）

- 编号连续 1–150，无缺重（p8.py extract：150/150；compare vs 核心：CLEAN，missing=[]、extra=[]、keydiff=[]）。
- 按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38，合计 150。级别：A2 68 / B1 69 / B2 13（重数核实，与 KIT 一致）。
- 逐题复核要点（全部重算/重推通过）：
  - 算术：63+3,80=66,80；3,80×12=45,60；13.12.−2 天=11.12.；20.12.−13.12.=7 天；49→58=+9；58→63=+5；63→66,80=+3,80；3500 kWh×1,95 ct×1,19≈81 €/年；1,95 ct×1,19≈2,3 ct。
  - 比较级：Q56 mehr（24>23）、Q57 später（17:30>15:30）、Q58 früher（飞镖周五 20:00 早于周日 17:30 顶赛）、Q59 mehr（10>8）。
  - 语法：Q93 wurde（被动）、Q94 ob、Q95 sucht、Q96 beginnt、Q101–112 词场/复合词/sollen/虚拟式、Q113–120 动词变位（zündet/endet/backt/schaut/beginnt/spielt/wird/denkt nach）、Q133–140 句序与主动句改写、Q145–149 对话人称（zünde/machst/warte/backe/gehe）全部正确。
  - Q99 `Mindestmaß`：欧洲最低税率 1 €/MWh = 0,1 ct/kWh，`Das europäische Mindestmaß liegt bei 0,1 Cent` 成立。
  - Q100：词框给单数 Kilowattstunde，答案为复数 Kilowattstunden，答案页明确注“(Plurale)”——属词框原形+屈折常规做法，不列为问题。
  - P8 范文 «Meine Woche im Advent» 独立数词：100 词，与标注一致。
  - P7「本周金句」8 句逐字对 P1–P6 原文核对，全部逐字一致，页码标注正确（含同步后新句 7「Wer 560,92 zitiert, zitiert einen alten Stand.」）。
  - 意大利语讲解层：全部 gloss、题干、题型名、P8 简析逐条读过，除问题 1 外无德语残留简析，意大利语拼写/语法无误。

## 3. 全部日期与星期核查（`date`，Europe/Berlin）

星期–日期配对全部正确：

| 日期 | 星期（文中） | 核实 |
|---|---|---|
| 2026-11-27 | Freitag | ✓（预算表决日，bundestag.de） |
| 2026-11-29 / 30 | Sonntag / Montag | ✓（第一主日 / 同意截止日） |
| 2026-12-02 | Mittwoch | ✓（Wrapped 预测日；2021–2025 五届皆周三） |
| 2026-12-04 | Freitag | ✓（Chanukka 首夜；手球德国–瑞典） |
| 2026-12-06 | Sonntag | ✓（手球德国–塞尔维亚） |
| 2026-12-07–13 | Mo–So | ✓（Wochenplan 全周） |
| 2026-12-08 / 09 | Dienstag / Mittwoch | ✓（手球、欧冠；“Dienstag und Mittwoch, 8./9. Dezember”为合写，无误） |
| 2026-12-10 | Donnerstag | ✓（fix1 三处 + P3 电影上映日，均为周四） |
| 2026-12-11 | Freitag | ✓（德甲、飞镖开幕、第八支 Chanukka 烛） |
| 2026-12-12 | Samstag | ✓（Chanukka 结束） |
| 2026-12-13 | Sonntag | ✓（第三主日、Luciafest、冬季两项首场大众出发） |
| 2026-12-18 | Freitag | ✓（Bundesrat 全会；见 §4） |
| 2026-12-20 / 21 | Sonntag / Montag | ✓（第四主日、手球决赛日/圣诞假期首日；下期预告） |
| 2026-12-23 / 24 | Mittwoch / Donnerstag | ✓（十州 23 日、巴伐利亚 24 日假期） |

## 4. 事实逐项新鲜核查（2026-12-01 检索，公开来源）

全部核实无误：

- **预算**：2026-11-27（周五）90 分钟终辩后通过，555,94 Mrd. €，316:260，无弃权，两名 CDU 议员投反对票，比 2026 年多 31,40 Mrd. €；560,92 Mrd. € 为草案阶段旧数；21/9062 为 Haushaltsausschuss Beschlussempfehlung 文号之一——bundestag.de（namentliche Abstimmung）、dpa-AFX（317 票为已更正误报，316 为准）。
- **电力税**：20,50→1 €/MWh，家庭 2,05→0,1 ct/kWh（含增值税约 2,3 ct），仅限 2027 年；2027 年预算内 Steuermindereinnahmen 4,98 Mrd. €（全年效应 5,06 Mrd. €，4,98 为预算口径，文中用法正确）——bundestag.de hib、NWB。
- **Bundesrat（E3 新事实）**：下次全会 2026-12-18（周五）；Bundesrat 于 11-27 收到法案，审议期至 12-18；Begleitgesetz 为 Einspruchsgesetz，同意非必需——bundesrat.de（Plenum 18.12.2026）、ZfK（spätestens 18. Dezember）。Q91 键 A「Der Termin steht fest」成立。
- **Deutschlandticket**：49（2023-05）→58（2025-01）→63（2026-01）→66,80（2027-01）；10.12.2026 前退订、10 月 15 日前订户须 11 月 30 日前同意续订否则 12 月 31 日终止——deutschlandticket.de、bahn.de。
- **德甲第 13 轮**：Hoffenheim–Bayern 周日 12-13 17:30（BFV 赛程）；MD11 后积分榜 Dortmund 24、Bayern 23、Freiburg 23、Leipzig 22、Leverkusen 22——多源赛程/积分表一致。
- **欧冠第 6 轮**：Bayern–Slavia、Man. United–Leipzig（12-08 21:00）、Dortmund–Inter、Stuttgart–Lille（12-09 21:00）；MD5 后积分 Dortmund 10、Bayern 8、Stuttgart 7、Leipzig 6——wetten.eu（数据截至 01.12.2026）。
- **女子手球欧锦赛**：F 组布拉迪斯拉发，德国–瑞典 12-04、德国–塞尔维亚 12-06、斯洛伐克–德国 12-08，皆 18:00；前二进卡托维兹主轮；半决赛 12-18、决赛 12-20；队长 Antje Döll——kicker、DHB、handball-world.news。
- **冬季两项 Le Grand-Bornand**：12-10–13，追逐赛周六 12-12，大众出发周日 12-13（女子 12:15）；Hochfilzen 12-04–06——IBU 赛程（round1 已核，本轮复核一致）。
- **飞镖世锦赛**：2026-12-11 开幕，Alexandra Palace Great Hall（新大厅，每场次 5000+ 观众），卫冕冠军 Luke Littler，九名德国选手创纪录，首晚 20:00——kicker、PDC。
- **DFB-Pokal**：16 强 12-01–02 八场，四分之一决赛 2027 年 2 月——dfb.de（round1 已核）。
- **Spotify Wrapped**：2021–2025 皆周三，2026 年 12-02 周三仅为预测、未确认；统计期 1 月 1 日至 11 月中旬——多家预测源一致，文中已明确标注为预测。
- **Dschungelcamp 2027**：第 20 季、18 集史上最长、2027 年 1 月、RTL 至今零确认；Bild 点名 Michelle、Serkan Yavuz、Thomas Helmer，文中已明确标注“未证实传闻”。
- **Chanukka 2026**：12-04 日落开始、12-12 周六夜幕结束，第八支烛 12-11（周五），两安息日、36 支烛+Schamasch——hebcal 系日历、Wikipedia（25 Kislew–2 Tewet 5787）。
- **圣诞假期**：21 日五州、23 日十州、24 日巴伐利亚——KMK 假期表（round1 已核）。
- **电影**：「Der Kater mit Hut」德国 2026-12-10 上映，动画片，华纳——berlin.de、Kinopolis。
- **图片出处**：P1 纽伦堡 19 世纪石版画、P3 Borrani 都灵银质 Chanukkia（约 1830，CC0）、P4 DVIDS 美军足球赛（2010）、P5 Kepler《Im Lande des Christkinds》（1903）、P7 Highsmith 国会图书馆阅览室、P8 瑞士–法国（1905），署名与 KIT §5 一致。

## 5. 卡面目检（8/8）

逐页查看渲染图 `cards/*.png`：无溢出、无遮挡、无压页脚、无图片与文字重叠；页脚、页码（Pagina 1–8 di 8）、刊别 VOL.7 齐全。

- P1：头版干净；「555,94 Milliarden Euro」框、Blitzquiz Q7–10 完整。
- P2：F1 修复处目检确认：RECHNEN 分隔线已在「Besucherzahlen.」末行之下，干净；三处 Donnerstag 在位。
- P3：干净；电影句「Am Donnerstag, dem 10. Dezember」正确；Chanukkia 图 + 出处完整。
- P4：干净；手球句「Deutschland spielt am Freitag」与 DFB-Pokal 将来时在位；赛程表完整。
- P5：干净；fix4 框题「WRAPPED & DSCHUNGELCAMP」23pt 无溢出；「der Pfeil — la freccetta」在位；Wochenplan 完整。
- P6：干净；E1 560,92 句与 E3 Bundesrat 句在位；价格走势图 49/58/63/66,80 完整。
- P7：版面干净；工具箱「die Kerze = una luce di cera」已印出（即问题 1）；其余金句、诊所、下期预告完整。
- P8：干净；答案附录 1–150 完整（「91. A (la data è fissata)」在位）；范文 100 词；页脚 Pagina 8 di 8。

## 6. 标准门禁（本轮独立重跑，日志在 `scratch-de-it-round2/`）

| 门禁 | 结果 |
|---|---|
| freeze.py baseline | **8/8 SVGs byte-identical**（副本重建，repointed files: none） |
| freeze.py diff（核心 vs 本版） | rc=0；新增拉丁串 334 条（意大利语讲解+答案注释，预期内）；新增 CJK 字符 6 个，全为 U+3000 全角空格分隔符（P1 3、P8 3） |
| p8.py extract | 150/150（parse: joined） |
| p8.py compare | **CLEAN**（missing=[]、extra=[]、keydiff=[]） |
| occlusion_audit.py | 自检 OK（6 类 planted 全触发，clean controls 静默）；本版 **0 flags** |
| boxtitle_check.py | **0 DEFECT, 0 OBSERVE, 0 marginal**（28 titles, 230 body lines） |
| spill_sweep.py | **0 SPILL, 73 OBSERVE**（候选均为 ABOVE/SIDE 等非 spill 类别，与 sync 口径一致） |
| print/web 文字层 | pdftotext 各 46,663 字节，逐页 8/8 完全一致（`-layout` 模式各 106,445 字节亦逐字节一致）；web PDF 8 页、带文字层 |
| P8 答案最小字号 | **9.75 pt**（≥ SOP §1.1 下限 9.75 pt，与核心同值） |
| TO-FILL 字面 | py 0 / svg 0 / textmd 0 |

## 7. 已知裁决（不重议、不列为问题）

1. de 核心 ABSTRACT「555.94 亿欧元」10 倍错——填数轮统一修；本版 ABSTRACT.txt 未动。
2. T-1/T-2 模板项（填数轮）。
3. 手球句尾措辞差异（本版「die Ergebnisse stehen noch aus」vs 核心「die Ergebnisse erscheinen in VOL.8」，同步前已存在，填数轮统一修核心措辞时一并同步）。
4. KIT §6 的 9 项 TO-FILL（MD12 赛果、DFB-Pokal 赛果、手球赛果、Wrapped 确认、飞镖抽签、Hochfilzen 赛果、Bundesrat 日期/结果、真实来信、MD12 后积分表）仍为 KIT 级占位，源码/SVG/文本导出中无字面残留，正文只写赛程/预告 +「Ergebnis steht bei Redaktionsschluss noch aus」披露句，按填数流程在 VOL.8 前处理，不属本轮问题。（注：飞镖抽签已于 11-30 出炉，属填数轮补填范围。）

## 8. 备注（非问题，仅记录）

1. 「约 60% 用 KI 工具」一句的来源调查针对 2025 年圣诞季（Google/Ipsos，2025-10–2026-01）；文中现在时表述属概括性写法，数字本身与来源一致，不列为问题。
2. P7 导语意语「corrispondono al livello della loro rubrica」措辞略生硬，但意思清楚，不影响理解，不列为问题。
3. W49 承诺兑现核查：第三主日 12-13 ✓（P1/P2/P3）、预算表决结果 ✓（P1/P6，W49 草案数已纠正为 Entwurf）、手球欧锦赛继续 ✓（P4/P5）。
4. SYNC-LOG 称 PDF 文字层「555,94 Milliarden Euro」×7，实测 SVG 与两 PDF 均为 ×6——为同步日志计数口径差异，全版数字本身正确且三层一致，不列为问题。

## 修复指向（供协调员）

唯一待办：修问题 1（`content7.py:73`「die Kerze = la candela」）→ 重渲染 → 复跑 §6 全部门禁 → 再做一轮全量校对。除问题 1 外，本轮未发现任何须改动的内容。
