# 校对第 2 轮报告 — 2026-w50-de-ko（同步后全量校对）

**结论：定稿（填数前）。问题清单：0 项。**

- 版：`2026-w50-de-ko`（目标语 de，读者母语 ko），刊期 2026-12-07–2026-12-13，VOL.7
- 校对员：第 2 轮独立校对（同步后全量，SOP §8.4）；校对时间 2026-12-02
- 工作日志与中间文件：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-ko-round2/`
- 本轮只读核验：未改任何版文件，未重渲染，未跑 insert.py，未 commit，未 push，未发 Discord，未取渲染锁，未手改 index.json，未直接 import 本版 content*.py
- 背景：本版已同步到 core-de round7 定稿；round1（2026-12-01 02:53）曾称 0 问题定稿、后因漏查核心 K1（星期四）被撤销——本轮对星期-日期配对逐项核查，结论见 §3.3（全名 56 组 + 缩写 17 组，0 不符；不得两套说法：本轮 0 不符即最终结论）

## 1. 产物核对（WEEKLY-KIT.md §交付物 vs 磁盘实测）

| 产物 | 任务书 / SYNC-LOG | 磁盘实测 | 一致 |
|---|---|---|---|
| Print PDF `Die-Lucerna-VOL7-de-ko.pdf` | 16,539,695 B，`1ac61998…834ad` | 16,539,695 B，`1ac61998eab381f71dce3717bad8773f53040e53f4bae9853ea29ecd244834ad` | ✓ |
| Web PDF `Die-Lucerna-VOL7-de-ko-web.pdf` | 1,954,446 B，`0a0d405c…7d9e` | 1,954,446 B，`0a0d405c7daf58952ef9d65c63fc20c976df7fdefff2135b347d1641141c7d9e` | ✓ |
| Text `2026-w50-de-ko.text.md` | 47,597 B，1191 行，`7f02da83…0f22c` | 47,597 B，1191 行，`7f02da834648c2d7ddc6160307d4c3f280ce3295b63b40681dc69e589da0f22c` | ✓ |
| ABSTRACT.txt | 432 B，`7c3c7568…df6` | 432 B，`7c3c7568f40d88357f6cef070138b6b50a68a1dfbfbf6685c3df5942e1906df6` | ✓ |
| Cards `cards/` P1–P8 PNG | 8 张 | 8 张在位，逐页目检见 §7 | ✓ |

核心指纹亦复核无误：核心 print `Die-Lucerna-VOL7-de.pdf` 14,186,574 B，`ca9f8cdc29655ba35d3dc1571e1812244e99d736dd19c15c4e4af4f2f2467248`；web `Die-Lucerna-VOL7-de-web.pdf` 1,672,388 B，`896e6717ac40999c29769bf0a08b3c4a354f78d1bc4a14f86daea54f604c243c`；text `370a0feb64f4c245dc499cf951d6c7c48eef5fa6c646809b90a3db3df72fd568`。核心未动。

## 2. 问题清单

**无。0 项。**

以下初查疑似点经核实均不成立，记为核查记录而非问题：

1. **P2 “C LESEVERSTEHEN”栏头落在第 2 栏底部、题目 21–24 在第 3 栏顶部**：与核心相同的分栏流排既有形态（round1 亦有此注记），栏头完整可见、无裁切、无重叠，非缺陷。
2. **渲染 SVG 中出现 3 个汉字（三/色/蛾）**：位于 P1 品牌标志 `<title>Lucerna 三色蛾</title>`（非渲染正文），核心 P1 SVG 逐字相同；韩语讲解层渲染文本汉字 0 个，韩文 2400 字。
3. **TO-FILL 计数 “bestätigt” 本版 7 vs 核心 9**：两处差值均为讲解/答案行的中→韩翻译（核心 L583 “das Gerücht: eine Nachricht, die niemand bestätigt hat”→本版 L587 “das Gerücht: 아무도 확인하지 않은 소식”；核心 L1173 “73. Gerücht (unbestätigte Nachricht)”→本版 L1179 “73. Gerücht (확인되지 않은 소식)”），属讲解用读者母语的设计，非遗漏。
4. **冻结裁决工具 FAIL（`adjudicate_de_c.py` rc=1）**：人工 PASS——Layer B 未解释渲染串 0；Layer A 仅 3 删 + 4 增，全部是本次同步有意的新译文（删 `560,92 ist nicht der Beschluss.` / `Der Termin steht fest` / `der Wurfpfeil`；增 `560,92는 결정이 아니에요.` / `die Kerze = 양초` / `날짜 확정` / `다트`）；CODE-DIFF 8 项为 fanout-C 既有项（PDF 文件名 2 处、KR/SC 字体名 6 处），非本次引入。属已知的同步新译文未入 TR 表情形，与 SYNC-LOG 一致。

## 3. 同步项四层核实（vs 核心，`.text.md` + 渲染 SVG 双源）

### 3.1 fix1 星期四（K1，round1 撤销原因——本轮重点）

- `.text.md` 中 “Donnerstag, dem 10. Dezember” ×3（L187 正文、L205 框 “Kündigen bis Donnerstag, 10. Dezember!”、L245 Achtung 段）+ 电影行 L315 “Am Donnerstag, dem 10. Dezember, startet „Der Kater mit Hut“” = 共 4 处，与核心逐字一致。
- 旧串 “Mittwoch, dem 10. Dezember” 0 处。渲染 SVG 文本核查：全部同步句在位，旧串（Mittwoch 10. Dezember / stand nicht fest / Darts-Wurf / 밀랍으로 만든 빛）全部 False。

### 3.2 E1/E2/E3/Q91

- P6 “560,92” ×5、Drucksache 21/9062 在位、“Wer 560,92 zitiert, zitiert einen alten Stand.” 在位。
- E2 DFB-Pokal “Das Achtelfinale wird am 1. und 2. Dezember gespielt” 在位。
- E3 Bundesrat “befasst sich am Freitag, dem 18. Dezember”；Q91 键 A（题干 L827、答案 L1183 “91. A (날짜 확정)”）。

### 3.3 E4 Pfeil gloss

- P5 词框 L609 “der Pfeil — der Wurfpfeil” 与核心 L605 逐字一致（这是新 gloss，非旧串残留）；Q75 答案注 “75. Pfeil (다트)”。

### 3.4 fix3 手球 + fix4 框题

- fix3：L429 “Deutschland spielt am Freitag, dem 4. Dezember, gegen Schweden … — die Ergebnisse erscheinen in VOL.8” 在位；“spielt am Freitag” ×1。
- fix4：P5 SVG 中 “WRAPPED & DSCHUNGELCAMP” font-size 23（核心同为 23），卡片上单行显示。

### 3.5 旧串 0 残留（`.text.md` 计数）

“stand nicht fest” 0、“Darts-Wurf” 0、“다트 던지기” 0、“밀랍으로 만든 빛” 0、“날짜 미정” 0、“초안은 결정이 아니에요” 0；小写 exact “die Ergebnisse stehen noch aus” 0。注意 L425 Bundesliga 句为大写 “Die Ergebnisse des 12. Spieltags … stehen noch aus”，与核心一致，属合法内容；L433 Hochfilzen 句 “stehen noch aus” 亦与核心一致。P7 gloss “560,92는 결정이 아니에요.” ×1；工具箱 “die Kerze = 양초” ×1（旧 “밀랍으로 만든 빛” 已删）。

## 4. 150 题逐题重推

编号连续：`^N.` 行 137 个 + 配对题号段 25–28、52–55、141–144（12 题）+ 150 开放题 = 150 齐全。配对题逐字母核对：25-b / 26-d / 27-a / 28-c；52-b / 53-d / 54-a / 55-c；141-b / 142-c / 143-d / 144-a，全部与正文一致。

- P1（1–10）：1. dritte / 2. 12. Dezember / 3. 13. Dezember / 4. 555,94 / 5. 0,1 / 6. die Slowakei / 7. B / 8. C / 9. A / 10. C ✓
- P2（11–28）：11. 66,80 Euro / 12. 10. Dezember / 13. 30. November / 14. 21. Dezember / 15. 13. Dezember / 16. 66,80 / 17. 45,60 / 18. 11. Dezember / 19. 7 / 20. 1.257 / 21. B / 22. A / 23. B / 24. A；配对 25-b / 26-d / 27-a / 28-c ✓
- P3（29–46）：29. Richtig / 30. Falsch（犹太节日）/ 31. Richtig / 32. Falsch（九臂）/ 33. Richtig / 34. Adventskranz / 35. Chanukkia / 36. Schamasch / 37. Lichtträgerin / 38. Prolog / 39. B（36+Schamasch）/ 40. A（Ankunft）/ 41. C / 42. A（10.12.）/ 43–46 成句 ✓
- P4（47–64）：47. B / 48. C（Dortmund 24 分）/ 49. B（10 分）/ 50. A / 51. C（至少九名德国人）/ 配对 52-b / 53-d / 54-a / 55-c / 56. mehr（24>23）/ 57. später（17.30>15.30）/ 58. früher（11 日早于 13 日）/ 59. mehr（10>8）/ 60. A（20.30）/ 61. B（18.30）/ 62. C（18.00）/ 63. A（15.30）/ 64. C（19.30）✓
- P5（65–82）：65. A（2.12.）/ 66. B（11 月中旬）/ 67. B（18 集）/ 68. B（0 名已确认）/ 69. B / 70. Wrapped / 71. Top-Künstler / 72. Prognose / 73. Gerücht / 74. Session / 75. Pfeil / 76–79. sollen 句式 / 80. Richtig / 81. Falsch（2027 年 1 月）/ 82. Richtig ✓
- P6（83–100）：83. A（49）/ 84. C（63）/ 85. B（66,80）/ 86. B（+3,80）/ 87. B（+5）/ 88. A（+9）/ 89. A / 90. B（2,05 Cent）/ 91. A（날짜 확정）/ 92. C（27. November）/ 93. wurde / 94. ob / 95. sucht / 96. beginnt / 97. Haushalt / 98. Stromsteuer / 99. Mindestmaß（欧洲最低标准 0,1 Cent）/ 100. Kilowattstunden ✓
- P7（101–112）：101. leuchtet / 102. an / 103. Kerzen / 104. A（dunkel）/ 105. Adventskranz / 106. Weihnachtsmarkt / 107. Stromsteuer / 108. A / 109. soll / 110. würde / 111. `Es ist fraglich, ob RTL die Namen bestätigt.` / 112. B ✓
- P8（113–150）：113. A / 114. A / 115. A / 116. B / 117. A / 118. A / 119. A / 120. B（denkt … nach）/ 121. B / 122. B / 123. C / 124. B（四支）/ 125. A / 126. B / 127. B / 128. B / 129. A / 130. B / 131. B / 132. A / 133–136 成句 / 137–140 改写（含 139 主动句 `Der Staat senkt die Stromsteuer 2027 auf 0,1 Cent.`）/ 配对 141-b / 142-c / 143-d / 144-a / 145. A（zünde）/ 146. B（machst）/ 147. A（warte）/ 148. A（backe）/ 149. A（gehe）/ 150. 开放题 ✓

算术重算：66,80−63=3,80；3,80×12=45,60；316+260=576；555,94−31,40=524,54；3.500 kWh×1,95 Cent=68,25 € 净价，含 19% 增值税 ≈81,22 € ≈ 文中 “etwa 81 Euro”；光明节烛数 1+…+8=36；13−2=11；20−13=7。

## 5. 日期-星期全量核实（`date -d`，Europe/Berlin，脚本 `scratch-de-ko-round2/weekday_check.py`）

- 全名星期+日期 **56 组，0 不符**（初版脚本曾因 `%A` 全名 vs 三字母缩写误报 56 mismatch，已修正重跑确认为 0）。
- 缩写星期（Mo/Di/Mi/Do/Fr/Sa/So + 日期）**17 组，全部 OK**。
- 关键日期实测：2026-12-13 周日、12-12 周六、12-11 周五、12-10 周四、12-08 周二、12-06 周日、12-04 周五、11-27 周五、11-30 周一、12-21 周一、12-20 周日、12-23 周三、12-24 周四、11-29 周日、12-09 周三、12-07 周一、12-02 周三、12-31 周四、2027-01-01 周五、12-18 周五、12-01 周二。
- Mustertext（L1157）内含 7 组星期-日期（周日 13 日、周六 12 日、周二 8 日、周五 11 日、周日 13 日、周三 2 日、周五 11 月 27 日），全部与上述实测一致。

## 6. 事实逐项新鲜核实（2026-12-02 当日公开来源搜索，未沿用旧报告结论）

- **联邦预算**：bundestag.de——2026-11-27 周五 90 分钟终辩后通过，555,94 Mrd €，316:260，无弃权，比 2026 年多 31,4 Mrd，2026 年 524,54 Mrd；560,92 为 Haushaltsausschuss Beschlussempfehlung 数字（Drucksache 21/9062 在列）；hib 另确认 Haushaltsbegleitgesetz 含 Zuckersteuer + Stromsteuersenkung。
- **Deutschlandticket**：66,80 €/月自 2027-01-01；解约截止 2026-12-10；Bahn-Abo 须在 2026-11-30 前同意调价；首次适用 Preisindex。
- **手球欧锦赛女子**：F 组布拉迪斯拉发，德–瑞典 12-04 18:00、德–塞尔维亚 12-06 18:00、德–斯洛伐克 12-08 18:00；每组前二进卡托维兹主轮；决赛周末 12-18–20；队长 Antje Döll（kicker/dhb.de）。
- **飞镖世锦赛**：2026-12-11 至 2027-01-03，Alexandra Palace 首次用 Great Hall，每场 5,000+ 观众，卫冕 Luke Littler，至少九名德国人，抽签 11-30。
- **丛林营**：第 20 季 2027 年 1 月，18 集史上最长，RTL 未确认任何人选；Bild 点名 Michelle、Serkan Yavuz、Thomas Helmer（另有 Isabell Horn）；Serkan 于 11-22 否认——正文一律作未证实传闻处理，表述准确。
- **德甲**：MD11 后积分榜 Dortmund 24、Bayern 23、Freiburg 23、Leipzig 22、Leverkusen 22（DFB Datencenter + bundesliga.com 逐项一致）；MD13 完整赛程：周五 HSV–Schalke 12-11 20:30；周六 Paderborn–Elversberg、Stuttgart–Union、Gladbach–Frankfurt 18:30；周日 Mainz–Freiburg 15:30、Hoffenheim–Bayern 17:30、Bremen–Leverkusen 19:30（bundesliga.com UTC 换算 CET 一致）。
- **欧冠**：第 5 轮后 Dortmund 10、Bayern 8、Stuttgart 7、Leipzig 6；第 6 轮 12-08 Bayern–Slavia、Man. United–Leipzig（21:00），12-09 Dortmund–Inter、Stuttgart–Lille。
- **联邦参议院/电税**：Haushaltsbegleitgesetz 2027-11-27 通过；电税 20,50→1 €/MWh（= 0,1 Cent/kWh，含税约 2,3 Cent），仅限 2027 年至 12-31；4,98 Mrd € 为 2027 年 kassenwirksame Steuermindereinnahmen（bundestag.de hib 原文；5,06 Mrd 为全年全效应口径，含延后年份——正文 4,98 正确）；Bundesrat Zustimmung 不需要、仅可 Einspruch/召集 Vermittlungsausschuss；Bundesrat 审议定于 12-18（“vorgesehen”/“spätestens am 18. Dezember”）；Zuckersteuer、烈酒税 +20%、削减 Bundeszuschuss zur Rente 均已证实。
- **Spotify Wrapped**：2021-12-01、2022-11-30、2023-11-29、2024-12-04、2025-12-03，全部是周三、全部在 11-29 至 12-04 之间；2026 尚未公布，预测为周三 12-02。
- **《Der Kater mit Hut》**：德国上映 2026-12-10，动画片。
- **圣诞假期**：12-21 开学 5 州（Hamburg、Mecklenburg-Vorpommern、Saarland、Sachsen-Anhalt、Schleswig-Holstein），10 州 12-23，Bayern 12-24。
- **冬季两项**：Hochfilzen 12-04–06；Le Grand-Bornand 12-10–13，Massenstart 在周日 12-13（女子 12:15、男子 14:45），正文赛程 “So 13.12. 12.15 Massenstart Frauen” 准确。
- **DFB-Pokal**：16 强赛 12-01–02 共 8 场；四分之一决赛 2027 年 2 月。
- **光明节 2026**：12-04（日落）至 12-12，第一支烛 12-04 晚、第八支 12-11；Advent 主日 11-29、12-06、12-13、12-20；Lucia 12-13；“zwei Schabbatot”（12-05 与 12-12 两个周六）属实。
- **纽伦堡圣诞市场搜索量**：Ferienwohnungen.de（Google 搜索，2025 年 11–12 月）：Nürnberg 1.345、Aachen 1.257、Erfurt 1.236 每 1.000 居民，排名与数字逐项一致；正文 Achtung 段已注明仅为搜索兴趣、非访客数，与来源方法口径一致。
- **“Rund 60 Prozent … nutzen KI-Tools”**：Google Shopping Report 2026（Ipsos，n=4,095，2025 年 10 月–2026 年 1 月）“rund 60 %”；Google 官方博客 2026-11-24 同款表述。正文措辞与官方口径一致（注：该 60% 的调查期为 2025 购物季，属来源既有口径，非本版错误）。
- **iPhone 18 Pro**：2026 年 9 月 18 日已上市（Apple 官网/MacRumors），可作 12 月礼物搜索热词。

## 7. 8 页逐页精读 + 8 卡目检

- P1–P8 均干净：无溢出、无遮挡、无裁切、无错图；6 幅图片与图说/出处一一对应。
- P7 工具箱 “die Kerze = 양초”、金句 gloss “560,92는 결정이 아니에요.” 在位；P8 答案区完整，含 “91. A (날짜 확정)” 与 “150. offene Aufgabe”。
- 仅有的版式形态：P2 “C LESEVERSTEHEN” 栏头落在第 2 栏底部、题目 21–24 在第 3 栏顶部——与核心相同的分栏流排既有形态（见 §2 疑似点 1），非缺陷。

## 8. 韩语讲解层

- `.text.md` 汉字 0 个、韩文 2224 字；渲染 SVG（去掉非渲染 `<title>三色蛾</title>` 品牌标志后）汉字 0、韩文 2400；英文词（the/and/December/星期英文名等）0。
- freeze 新增 Latin 串中 31 条句状串逐条看过（清单 `scratch-de-ko-round2/added-latin-review.txt`），全部是 P8 答案德语原文 + 韩语注、或 P7 工具箱德语例句 + 韩语释义，属设计如此，无德语/英语解释句残留。
- ABSTRACT.txt：432 B，韩语单行，正确写 5,559억 4천만 유로。

## 9. `.text.md` 与 print/web 逐项对照

- pdftotext 各 8 页，各 48,476 B，逐字节相同 ✓（PyMuPDF 位置排序比对报 P8 差 4 字符，实为同一折行处空白符重排，去空白后逐字相同；与 SYNC-LOG 注记一致，按 SOP 附则四口径通过）。
- P8 最小字号：9.75pt ✓（print 与 web 均为 9.75pt）。
- pdftotext `-layout` 会把跨栏长句拆行导致个别整句 grep 计数为 0，属版式伪影；改用 SVG 文本（PDF 直接来源）核查后全部同步句在位。`.text.md` 中 P8 答案 1–150 均在 PDF 文本中。

## 10. Mustertext 词数

- P8 范文（L1157）实数 **100 词**（脚本分词计数），与标注 “MUSTERTEXT (100 Wörter)” 一致；与核心范文全文一致（首 200 字符逐字相同，全文词数同为 100）。

## 11. TO-FILL 9 项源码级计数复核（`.text.md` vs 核心）

| 串 | 本版 | 核心 | 结论 |
|---|---|---|---|
| stehen noch aus | 3（L425/L433/L515） | 3（L423/L431/L511） | ✓ 逐行对应 |
| erscheinen in VOL.8 | 6 | 6 | ✓ |
| voraussichtlich | 8 | 8 | ✓ |
| Auslosung | 0 | 0 | ✓ |
| nach dem 11. Spieltag | 2 | 2 | ✓ |
| 12. Spieltag | 3 | 3 | ✓ |
| 11. Spieltag | 2 | 2 | ✓ |
| noch nicht fest / steht noch nicht fest | 1 / 1 | 1 / 1 | ✓ |
| bestätigt | 7 | 9 | 见 §2 疑似点 3（合法韩语翻译，无遗漏） |

## 12. 全部标准门禁独立重跑（日志在 `scratch-de-ko-round2/`）

- `freeze.py baseline`：8/8 SVG byte-identical ✓
- `freeze.py diff`（core vs 本版）：新增 CJK 2430、Latin 223；旧德语串 0 残留 ✓（与 SYNC-LOG 一致）
- `p8.py extract`：150/150；`p8.py compare`：CLEAN，missing=[]、extra=[]、keydiff=[] ✓
- `occlusion_audit.py`：自检 OK（6 类 planted 全触发，干净对照静默），0 flags ✓
- `boxtitle_check.py`：0 DEFECT（43 titles, 427 body lines）✓
- `tools/spill_sweep.py`：0 SPILL，106 OBSERVE ✓
- `sweep_text_overflow_de.py`：0 flags ✓
- 冻结裁决 `adjudicate_de_c.py`：工具 FAIL（rc=1），人工 PASS（见 §2 疑似点 4）。注：首次运行因缺 `furniture` 模块报错，已从 `scratch-de-sync-C` 复制 `furniture.py` + `tables_ko.py` 到本轮 scratch 后重跑成功；门禁 runner 是复制并改路径后的 `run_gates_C.py`（仅跑 ko）。

## 13. 已知不阻定稿项（任务书列明，本轮复核）

1. **核心 ABSTRACT 10 倍错**（填数轮修）：本版 ABSTRACT 换算正确（5,559억 4천만 유로），核心侧问题与本版无关。
2. **T-1/T-2 模板项**：不阻定稿。
3. **手球句尾措辞差异**（任务书：本版「die Ergebnisse stehen noch aus」vs 核心「die Ergebnisse erscheinen in VOL.8」，填数轮统一修）：实测本版 L429 已与核心逐字一致（“… — die Ergebnisse erscheinen in VOL.8”）；L515 脚注 “… stehen noch aus — sie erscheinen in VOL.8” 与核心 L511 逐字一致；TO-FILL 计数 “stehen noch aus” 3 vs 3、“erscheinen in VOL.8” 6 vs 6 全部对应。**本版已无残留差异，填数轮无需再修**，列此仅为与任务书口径对齐。

## 14. 结论

**定稿（填数前）。问题 0 项。** 同步项四层全部在位、旧串 0 残留；150 题逐题重推全对；星期-日期 56 全名 + 17 缩写 0 不符；事实逐项当日新鲜核实无误；8 页目检干净；韩语层无德语/英语残留；范文 100 词与核心一致；TO-FILL 计数与核心对应；全部机械门禁独立重跑绿灯（冻结裁决工具 FAIL、人工 PASS，原因见 §2）。
