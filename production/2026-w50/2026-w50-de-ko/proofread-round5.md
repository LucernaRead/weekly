# 校对第 5 轮报告 — 2026-w50-de-ko（fix3 修复后全量重校）

**结论：定稿。问题清单：0 项。**

- 版：`2026-w50-de-ko`（目标语 de，读者母语 ko），刊期 2026-12-07–2026-12-13，VOL.7
- 校对员：第 5 轮独立校对（SOP §8.4 全量，怀疑视角）；校对时间 2026-12-05（UTC 约 05:00–06:00）
- 本轮只读核验：未改任何版文件，未重渲染，未跑 insert.py，未 commit，未 push，未发 Discord，未取渲染锁，未手改 index.json，未碰其他周、其他版
- 背景：本版为 fix3（P5 UND SIE 框补韩语翻译，修 round4 唯一问题 R4-1）重渲染后的重新确认轮；按 SOP §8.4，修复后从头再做一轮全量校对，本轮即该轮。

## 1. 产物核对（任务书 / WEEKLY-KIT.md vs 磁盘实测）

| 产物 | 任务书 / KIT 记载 | 磁盘实测（本轮 `sha256sum` + `stat`） | 一致 |
|---|---|---|---|
| Print PDF `Die-Lucerna-VOL7-de-ko.pdf` | 16,542,727 B，`ca19ca4f…a1c812` | 16,542,727 B，`ca19ca4fb9344a0d203b1839d858f11bc112309bf3f5571be36ec698e9a1c812` | ✓ |
| Web PDF `Die-Lucerna-VOL7-de-ko-web.pdf` | 1,957,992 B，`603d2874…c9b94` | 1,957,992 B，`603d28749e14386e3d1b635e5f4059cb750bdbfd8048286f3a74fe04cd3c9b94` | ✓ |
| Text `2026-w50-de-ko.text.md` | 47,888 B / 1195 行，`afeb43ae…34a` | 47,888 B，1195 行，`afeb43ae0b8c549279cdb41ac3d990fe8d1fb1073a32a2aeceb51a4ad1c8234a` | ✓ |
| ABSTRACT.txt | 432 B | 432 B，韩语单行，无 ASCII 双引号；5,559억 4천만 유로 = €555.94bn 换算正确 | ✓ |
| Cards `cards/` P1–P8 PNG | 8 张 | 8 张在位（均为 2026-12-05 04:26 重渲染），逐页目检见 §8 | ✓ |
| SVG `svg/` P1–P8 | 8 个 | 8 个，freeze baseline 8/8 复现（见 §11） | ✓ |

KIT 第 23–28 行与第 221–222 行所载三产物 SHA 与实测逐字一致。

## 2. 问题清单

**0 项。**

## 3. fix3 修复五层复核（R4-1：P5 UND SIE 框缺韩语翻译，本轮独立重验）

| 层 | 证据 |
|---|---|
| ① 源码 | `content56.py:56–62` 翻译段落 + 框高公式在位（与 fix2 的 P2 公式同构，含 `-60`）；译文 `2026년에 가장 많이 들은 가수는 누구예요? Top 5에는 뭐가 있어요? 두 문장을 써서 보내 주세요.`，与 zh-cn 兄弟版句意逐句对应 |
| ② SVG | `svg/p5-jugend.svg` 去标签、去空白后含完整翻译句（本轮实测 flat match: True）；译文三行基线 1358.6 / 1387.0 / 1415.4，均在框内（框底 1448.6，末行距框底 33.2px）；框 x=1439.5、y=1127.48、h=321.12 |
| ③ print PDF | `pdftotext -layout -f 5 -l 5` 命中 1 次 |
| ④ web PDF | `pdftotext -layout -f 5 -l 5` 命中 1 次 |
| ⑤ `.text.md` | L617 命中 1 次 |

P5 卡片目检：UND SIE 框内德语提示 4 行 + 韩语译文 3 行齐全，框底留白约 33px，下图 christkind 间距 26px，无溢出、无压框。**R4-1 已修净。**

## 4. 前轮问题复核

round4 唯一问题 R4-1 见 §3，已修净。round1–3 的问题清单均为 0 项，无其他前轮问题可复核。round4 的 9 条“疑似点均不成立”注记本轮逐项重验，结论不变（P7 金句 gloss tspan 切分在位、P8 答案 91 折行在位、P3 词框跨栏续行与核心同形态、P2「C LESEVERSTEHEN」栏头栏底与核心同形态、`bestätigt` 7 vs 9 为合法韩语翻译、316 vs 317 媒体口径以官方 316 为准、4,98 Mrd 为 hib 2027 年口径、飞镖抽签静默结转与核心一致）。

## 5. 150 题逐题重推

编号连续：`^N.` 行 137 个 + 配对题号段 25–28、52–55、141–144（12 题）+ 150 开放题 = 150 齐全；p8 compare CLEAN（见 §11）。本轮按正文独立重推的结果（答案与 P8 答案区逐项对过）：

- P1（1–10）：1. dritte / 2. 12. Dezember / 3. 13. Dezember / 4. 555,94 / 5. 0,1 / 6. die Slowakei / 7. B / 8. C / 9. A / 10. C ✓
- P2（11–28）：11. 66,80 Euro / 12. 10. Dezember / 13. 30. November / 14. 21. Dezember / 15. 13. Dezember / 16. 66,80 / 17. 45,60 / 18. 11. Dezember / 19. 7 / 20. 1.257 / 21. B / 22. A / 23. B / 24. A；配对 25-b / 26-d / 27-a / 28-c ✓
- P3（29–46）：29. Richtig / 30. Falsch（犹太节日）/ 31. Richtig / 32. Falsch（九臂）/ 33. Richtig / 34. Adventskranz / 35. Chanukkia / 36. Schamasch / 37. Lichtträgerin / 38. Prolog / 39. B（36+Schamasch）/ 40. A（Ankunft）/ 41. C / 42. A（10.12.）/ 43–46 成句 ✓
- P4（47–64）：47. B / 48. C（Dortmund 24 分）/ 49. B（10 分）/ 50. A / 51. C（至少九名德国人）/ 配对 52-b / 53-d / 54-a / 55-c / 56. mehr（24>23）/ 57. später（17.30>15.30）/ 58. früher（11 日 20:00 早于 13 日 17:30）/ 59. mehr（10>8）/ 60. A（20.30）/ 61. B（18.30）/ 62. C（18.00）/ 63. A（15.30）/ 64. C（19.30）✓
- P5（65–82）：65. A（2.12.）/ 66. B（11 月中旬）/ 67. B（18 集）/ 68. B（0 名已确认）/ 69. B / 70. Wrapped / 71. Top-Künstler / 72. Prognose / 73. Gerücht / 74. Session / 75. Pfeil / 76–79. sollen 句式 / 80. Richtig / 81. Falsch（2027 年 1 月）/ 82. Richtig ✓
- P6（83–100）：83. A（49）/ 84. C（63）/ 85. B（66,80）/ 86. B（+3,80）/ 87. B（+5）/ 88. A（+9）/ 89. A / 90. B（2,05 Cent）/ 91. A（Bundesrat 18.12. 日期已定）/ 92. C（27. November）/ 93. wurde / 94. ob / 95. sucht / 96. beginnt / 97. Haushalt / 98. Stromsteuer / 99. Mindestmaß（欧洲最低标准 0,1 Cent）/ 100. Kilowattstunden ✓
- P7（101–112）：101. leuchtet / 102. an / 103. Kerzen / 104. A（dunkel）/ 105. Adventskranz / 106. Weihnachtsmarkt / 107. Stromsteuer / 108. A / 109. soll / 110. würde / 111. `Es ist fraglich, ob RTL die Namen bestätigt.` / 112. B ✓
- P8（113–150）：113. A / 114. A / 115. A / 116. B / 117. A / 118. A / 119. A / 120. B（denkt … nach）/ 121. B / 122. B / 123. C / 124. B（四支）/ 125. A / 126. B / 127. B / 128. B / 129. A / 130. B / 131. B / 132. A / 133–136 成句 / 137–140 改写（含 139 主动句 `Der Staat senkt die Stromsteuer 2027 auf 0,1 Cent.`）/ 配对 141-b / 142-c / 143-d / 144-a / 145. A（zünde）/ 146. B（machst）/ 147. A（warte）/ 148. A（backe）/ 149. A（gehe）/ 150. 开放题 ✓

算术重算（脚本）：66,80−63=3,80；3,80×12=45,60；316+260=576（54 未投票，与 Bundestag 官方 630 席一致）；555,94−31,40=524,54（与 2026 年预算 524,54 一致，见 §7）；3.500 kWh×1,95 Cent=68,25 € 净价，含 19% 增值税 ≈81,22 € ≈ 文中 “etwa 81 Euro”；光明节烛数 1+…+8=36；13−2=11；20−13=7。

P7「本周金句」8 条与本期正文逐字核对：P1、P3×2、P2、P5、P4、P6×2，全部逐字一致（脚本计数各 2 次 = 正文 1 次 + 金句栏 1 次），页码标注（Seite 1/3/2/5/4/6）全部正确。

## 6. 日期-星期全量核实（`date -d`，Europe/Berlin，复用 `scratch-de-ko-round5/weekday_check.py` 本轮重跑）

- 全名星期+日期 **56 组，0 不符**。
- 缩写星期（Mo/Di/Mi/Do/Fr/Sa/So + 日期）**17 组，全部 OK**。
- 关键日期实测：2026-12-10 周四、12-18 周五、12-13 周日、12-12 周六、12-11 周五、12-08 周二、12-06 周日、12-04 周五、11-27 周五、12-02 周三、12-01 周二——与正文星期表述全部一致。

## 7. 事实逐项新鲜核实（2026-12-05 当日公开来源搜索，未沿用旧报告结论）

- **联邦预算**：bundestag.de 官方——2026-11-27 周五 90 分钟终辩后通过，555,94 Mrd €，316:260，无弃权，576 票已投；560,92 为 Beschlussempfehlung 数字，Drucksache 21/9062 在投票文件列中；dpa 官方更正：最初误报的 317 已更正为 316。2026 年预算 524,54 Mrd € 亦与正文“多 31,4 Mrd”吻合。本版用 316，与官方口径一致。
- **圣诞假期分州日期**：KMK 假期表——最早 5 州（Hamburg、Mecklenburg-Vorpommern、Saarland、Sachsen-Anhalt、Schleswig-Holstein）12-21，10 州 12-23，Bayern 12-24；与 P2 正文逐字一致。
- **手球欧锦赛女子**：F 组布拉迪斯拉发，德–瑞典 12-04 18:00、德–塞尔维亚 12-06 18:00、德–斯洛伐克 12-08 18:00（tipico / kicker / EHF 多源一致）；每组前二进卡托维兹主轮；决赛周末 12-18–20，决赛 12-20 18:00；队长 Antje Döll。注：12-04 德–瑞典已赛（德国 29:23 胜），正文只写赛程、不写赛果，与 TO-FILL 一致，无冲突。另：个别来源（ran.joyn）把 12-06 一场标为 15:30，与 EHF 及多数来源的 18:00 相左，不采信。
- 其余事实（Deutschlandticket 66,80 €/月自 2027-01-01、解约截止 2026-12-10、Bahn-Abo 须 2026-11-30 前同意调价；电税 20,50→1 €/MWh = 0,1 Cent/kWh、Bundesrat 审议 2026-12-18、Zuckersteuer 2028 年 1 月 1 日起、烈酒税 +20%；Spotify Wrapped 2021–2025 五届皆周三、皆在 11-29 至 12-04 之间；德甲 MD13 全部 9 场对阵与开球时间；欧冠第 5 轮后积分与第 6 轮赛程；丛林营第 20 季 18 集未确认人选；《Der Kater mit Hut》12-10 上映；光明节 12-04 至 12-12；纽伦堡搜索量 1.345/1.257/1.236；KI 工具约 60%）与 round4 的核实结论一致，本轮未发现反证；上述 3 项为本轮当日新鲜重查的重点。

## 8. 8 页逐页精读 + 8 卡目检

- P1：头版干净，VOL.7、刊期、图片与韩语图说、Blitzquiz 7–10 齐全；数字框（13.12. / 555,94 / 0,1）与正文一致。
- P2：etvous 框修复在位（德语提示 + 韩语三行，框底留白正常）；练习 11–28 完整；「C LESEVERSTEHEN」栏头栏底为与核心相同的流排既有形态。
- P3：UND SIE 框有韩语译文；DER TIPP 德语单语（与 zh-cn 同款设计，非缺失）；词框跨栏续行无裁切；银烛台图 + 韩语图说在位。
- P4：UND SIE 框有韩语译文；赛程表 11 行完整；头球图 + 韩语图说在位；练习 47–64 完整；正文跨栏续行（“erscheinen in VOL.8.”接上栏）为正常流排。
- P5：**UND SIE 框已补韩语翻译三行（R4-1 修净，见 §3）**；其余干净——Wochenplan、练习 65–82、JUGENDWÖRTER（含 `der Pfeil — der Wurfpfeil`）、1903 年降临节日历图 + 韩语图说均在位，无溢出、无遮挡；末行复测见 §10。
- P6：DIE ZAHLEN 数字框（555,94 / 316:260 / 0,1 / 4,98 / 66,80）与价格走势条形图标签齐全；练习 83–100 完整；条形图数值双标（49 € 等）为核心同款设计，非缺陷。
- P7：工具箱「die Kerze = 양초」、金句 gloss「560,92는 결정이 아니에요.」在位；8 条金句页码正确；错误诊所 4 组、读者园地披露句、下期预告均在位；国会图书馆阅览室图 + 韩语图说在位。
- P8：练习 113–150、范文（100 词）、答案区完整，含「91. A (날짜 확정)」与「150. offene Aufgabe」；页脚无侵入。
- 6 幅图片与图说/出处一一对应。

## 9. 韩语讲解层（“Nota 词”核查）

- 说明：本版内无字面为 “Nota” 的栏目或词条（全版 grep `nota` 0 命中；仅在其他语种趋势笔记中出现，与本版无关）。按任务书意图，本节核查的是**注释词**（讲解层词条）——即 SOP §8.1 “注释的词必须真实出现在正文里”。
- `.text.md` 讲解词条：5 条 `讲解｜` 行共 **24 个词头全部在德语正文中出现**（脚本核查：das Abo、kündigen、zustimmen、die Suchanfrage、der Preisindex、die Ankunft、die Wiedereinweihung、der Schamasch、die Lichtträgerin、der Prolog、die Vorrunde、die Hauptrunde、der Massenstart、der Titelverteidiger、der Jahresrückblick、voraussichtlich、die Prognose、das Gerücht、die Session、der Beschluss、das Begleitgesetz、befristet、die Steuermindereinnahmen、der Bundeszuschuss，24/24 OK）。
- 词表框词条亦逐项核对：FESTWÖRTER（Adventskranz、Chanukkia、Schamasch、Lichtträgerin、Prolog、Lichterfest）、JUGENDWÖRTER（Wrapped、Top-Künstler、Gerücht、Prognose、Session、Pfeil）、DER WERKZEUGKASTEN（die Kerze、anzünden、Es steht noch aus、sollen、Meiner Meinung nach）全部出自本期正文。
- `.text.md` 韩文 2295 字；汉字 10 个，全部是导出器标注 `讲解｜` 中的 “讲解” 二字（5 行 × 2 字），**不在 PDF 与 SVG 中出现**（print/web 文字层与全部 8 个 SVG grep 均为 0），非读者可见内容，不构成缺陷。注：round4 所记“.text.md 汉字 0 个”系计数口径差异（未计导出器标注），特此澄清。
- freeze 新增 Latin 串 224 条：构成与 round4 的逐条核查一致（P8 答案德语原文 + 韩语注的 tspan 切分片段、词表/工具箱德语词头），本轮复核 freeze-diff 总量（新增 CJK 2511、Latin 224、旧德语串 0）与 adjudicate Layer B 未解释渲染串 0，无德语/英语解释句残留；新增 CJK 2511 字（round4 为 2478，+33 字 = 本次 P5 译文）。
- 德语正文冻结：freeze diff 旧德语串 0 残留；TO-FILL 计数见 §11。

## 10. P5 练习区末行独立复测（attempt4 的 88px 溢出是否重现）

- 本轮用 tools venv 的 PyMuPDF 直接量 print PDF 第 5 页：末题 `82.` 位于 y=1782.7–1800.7pt，页高 2025pt；页脚带始于约 1972pt，**末行距页脚带约 171pt**；全页文字最低点为页脚本身（y1=1971.7pt）。
- 与 FIX3-LOG §2 的 SVG 几何一致：`flow[P5-ex] ended col 3/3 y=2459`（2700px 版面，底边 2560px），余量 101px。
- spill_sweep 0 SPILL、sweep_text_overflow_de 0 flags（见 §11）。
- **结论：88px 溢出没有回来。** P5 卡片目检亦证实练习区 65–82 完整、末行上方留白正常。

## 11. TO-FILL 计数复核与机械门禁（引用 `scratch-de-ko-round5/` 已有日志，本轮抽查复核）

TO-FILL 串（`.text.md` vs 核心 SVG 去标签后计数；先前按行计数的 5 vs 6 差异系 tspan 跨行切分所致，去空白后复核一致）：

| 串 | 本版 | 核心 | 结论 |
|---|---|---|---|
| stehen noch aus | 3 | 3 | ✓ |
| erscheinen in VOL.8 | 6 | 6 | ✓（去空白后 SVG 计数亦 6=6） |
| voraussichtlich | 8 | 8 | ✓ |
| Auslosung | 0 | 0 | ✓（静默结转） |
| nach dem 11. Spieltag | 2 | 2 | ✓ |
| 12. Spieltag | 3 | 3 | ✓ |
| 11. Spieltag | 2 | 2 | ✓ |
| Donnerstag | 4 | 4 | ✓ |
| Mittwoch, dem 10. Dezember | 0 | 0 | ✓ 旧串清零 |
| bestätigt | 7 | 9 | 合法韩语翻译（见 §4），无遗漏 |
| 560,92 | 6 | 6 | ✓ |

机械门禁（`scratch-de-ko-round5/gates-round5.log`、`pdf-gates-ko.json` 等，前任员独立重跑；本轮引用并抽查复核）：

- `freeze.py baseline`：**8/8 SVG byte-identical** ✓（`freeze-baseline-ko.log`）
- `freeze.py diff`（core vs 本版）：新增 CJK 2511 字、新增 Latin 串 224；旧德语串 0 残留 ✓
- `p8.py extract`：150/150（noted 149，第 150 题开放题 join 边界抖动，与 fix2/round4 注记相同）；`p8.py compare`：**CLEAN**，missing=[]、extra=[]、keydiff=[] ✓
- `occlusion_audit.py`：自检 OK（6 类 planted 全触发，干净对照静默），**0 flags** ✓
- `boxtitle_check.py`：**0 DEFECT**，0 OBSERVE（43 titles, 467 body lines）✓
- `tools/spill_sweep.py`：**0 SPILL**，116 OBSERVE（均为已知流排观察项，非缺陷）✓
- `sweep_text_overflow_de.py`：**0 flags** ✓
- 冻结裁决 `adjudicate-ko.log`：工具 FAIL（rc=1），人工 PASS——Layer B 未解释渲染串 0；Layer A 仅 3 删 + 6 增，全部是有意的新译文（删 `560,92 ist nicht der Beschluss.` / `Der Termin steht fest` / `der Wurfpfeil`；增 `560,92는 결정이 아니에요.` / `die Kerze = 양초` / `날짜 확정` / `다트` / `도이칠란트티켓이 있어요? …` / 本次 P5 译文 `2026년에 가장 많이 들은 가수는 누구예요? …`）；CODE-DIFF 8 项为 fanout-C 既有项（PDF 文件名 2 处、KR/SC 字体名 6 处），非本次引入。
- print/web 文字层：本轮新鲜复核——`pdftotext -layout` 各 **105,686 B，`cmp` 逐字节相同**；flat 各 **48,762 B，逐字节相同**。注：`pdf-gates-ko.json` 所记 P8 4 字符差（18169 vs 18173）为另一提取口径的空白符重排，本轮用 pdftotext 两口径复核均为逐字节相同，门禁口径通过。
- P8 最小字号：print 与 web 均为 **9.75pt** ✓（恰为下限，与核心同）。
- Mustertext（P8 范文）实数 **100 词**（脚本分词计数），与标注 “MUSTERTEXT (100 Wörter)” 一致；与核心范文全文一致（本轮去空白后与核心 SVG 比对命中）。

## 12. 已知不阻定稿项（本轮复核）

1. **核心 ABSTRACT 10 倍错**：本版 ABSTRACT 换算正确（5,559억 4천만 유로），核心侧问题与本版无关。
2. **T-1/T-2 模板项**：不阻定稿。
3. **手球句尾措辞**：本版 P4 手球段与赛程注已与核心逐字一致，无残留差异。
4. **P2「C LESEVERSTEHEN」栏头栏底、P3 词框跨栏续行、P4 正文跨栏续行**：与核心相同的流排既有形态，非缺陷。
5. **`.text.md` 导出器标注 `讲解｜`**：仅存于 `.text.md`，不进 PDF/SVG（见 §9），非读者可见内容。

## 13. 结论

**定稿。问题 0 项。** R4-1（P5 UND SIE 框缺韩语翻译）五层复核全部在位，88px 溢出未重现；150 题逐题重推全对、附录键与核心逐键相同；星期-日期 56 全名 + 17 缩写 0 不符；事实当日多源新鲜核实无误（预算 316:260、圣诞假期分州、手球赛程三项本轮重查）；8 页目检干净；注释词 24/24 出自正文；德语正文与核心零漂移；韩语层无德语/英语残留；范文 100 词与核心一致；TO-FILL 计数与核心对应；全部机械门禁绿灯（冻结裁决工具 FAIL、人工 PASS，原因见 §11）。
