# 校对第 1 轮报告 — 2026-w50-de-ko

**结论：定稿（填数前）。问题清单：0 项。**

- 版：`2026-w50-de-ko`（目标语 de，读者母语 ko），刊期 2026-12-07–2026-12-13，VOL.7
- 校对员：第 1 轮独立校对；校对时间 2026-12-01 02:41–03:20 UTC
- 工作日志与中间文件：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-ko-proof1/`
- 本轮只读核验：未改任何版文件，未重渲染，未跑 insert.py，未 commit，未 push，未发 Discord，未取渲染锁，未手改 index.json

## 1. 产物核对（WEEKLY-KIT.md §交付物 vs 磁盘实测）

| 产物 | KIT 记载 | 磁盘实测 | 一致 |
|---|---|---|---|
| Print PDF `Die-Lucerna-VOL7-de-ko.pdf` | 16,540,998 B，`fc94bd8e…f659e` | 16,540,998 B，`fc94bd8e7e7f9ecab8e9a15a5bb362ba9dbae2a7a198417a0248b22ea3cf659e` | ✓ |
| Web PDF `Die-Lucerna-VOL7-de-ko-web.pdf` | 1,955,822 B，`2dfa3e76…d82` | 1,955,822 B，`2dfa3e76d3063115393b01ab9770c036b8ab65d7566248150998b9fff7298d82` | ✓ |
| Text `2026-w50-de-ko.text.md` | 47,476 B，1191 行，`42fbe15d…5252` | 47,476 B，1191 行，`42fbe15de583bad49cfc0a9499a0236c8f7f1431c7c2f0ff63f734ad47935252` | ✓ |
| ABSTRACT.txt | 432 B，`7c3c7568…df6` | 432 B，`7c3c7568f40d88357f6cef070138b6b50a68a1dfbfbf6685c3df5942e1906df6` | ✓ |
| Cards `cards/` P1–P8 PNG | 8 张，8,824,016 B | 8 张在位 | ✓ |

核心指纹亦复核无误：核心 print `1771f1b7…870a`（14,186,195 B）、web `0641f6dc…96b`（1,672,003 B）、text `9ee7f79f…1ec`（45,657 B）与 KIT 一致，核心未动。

## 2. 问题清单

**无。0 项。**

以下两处初查疑似点经核实均不成立，记为核查记录而非问题：

1. **P2/P3/P4/P5 练习栏头落在栏底**（如 P2 “C LESEVERSTEHEN” 在第 2 栏底部、题目 21–24 在第 3 栏顶部）：与冻结核心逐页比对，核心 P3（B/C 栏头栏底）、P4（C 栏头栏底）存在完全相同的排版形态，核心已 round3 零问题定稿；栏头完整可见、无裁切、无重叠，题目紧随下一栏——是本报分栏流排的既有形态，非本版缺陷。
2. **渲染 SVG 中出现 3 个汉字（三/色/蛾）**：位于 P1 品牌标志 `<title>Lucerna 三色蛾</title>`（非渲染正文），核心 P1 SVG 逐字相同；韩语讲解层无任何中文残留（渲染文本汉字 0 个，韩文 2410 字）。

## 3. 全量独立重校

### 3.1 德语正文冻结（vs 核心 `2026-w50-de-zh-cn.text.md`）

- 纯德语长行（无韩文/无汉字）：除版头 edition 行外，**全部逐字出现在核心**，德语正文、数字、事实、题干一字未动。
- 140 条带编号练习题干：韩语任务标签（[채우기]/[계산하기]/[가리기]/[순서 맞추기]/[다시 쓰기]）剥离后与核心**逐字相同**。
- 答案附录：150 条键全部解析，剥离读者语注释后与核心**逐键相同，0 差异**。
- P6 数字框 5 行（555,94 / 316 : 260 / 0,1 / 4,98 / 66,80）与图表 bars（49/58/63/66,80 € 各两处标签）与核心 SVG **逐字相同**。
- Q75：题干 `Bei Darts wirft man einen ___.`、键 `Pfeil`、注 `Pfeil (다트 던지기)` 三方一致，渲染 P8 SVG 在位。Q93–96：题干括号原形 (werden)/(suchen)/(beginnen) 与键 wurde/sucht/beginnt 及注 `suchen → sucht`、`beginnen → beginnt` 逐题一致（渲染 SVG 中 `sucht (suchen → …` 分 tspan 呈现，箭头在位）。

### 3.2 150 题逐题重推

逐题按正文重推，**150/150 键正确**，无错键、无歧义键、无漏题：

- P1（1–10）：1. dritte / 2. 12. Dezember / 3. 13. Dezember / 4. 555,94 / 5. 0,1 / 6. die Slowakei / 7. B / 8. C / 9. A / 10. C ✓
- P2（11–28）：11. 66,80 Euro / 12. 10. Dezember / 13. 30. November / 14. 21. Dezember / 15. 13. Dezember / 16. 66,80 / 17. 45,60 / 18. 11. Dezember / 19. 7 / 20. 1.257 / 21. B / 22. A / 23. B / 24. A；配对 25-b（das Abo=月票）/ 26-d（kündigen=结束合同）/ 27-a（zustimmen=同意）/ 28-c（die Suchanfrage=搜索提问）✓
- P3（29–46）：29. Richtig / 30. Falsch（犹太节日）/ 31. Richtig / 32. Falsch（九臂）/ 33. Richtig / 34. Adventskranz / 35. Chanukkia / 36. Schamasch / 37. Lichtträgerin / 38. Prolog / 39. B（36+Schamasch）/ 40. A（Ankunft）/ 41. C / 42. A（10.12.）/ 43–46 成句（动词第二位、被动式）✓
- P4（47–64）：47. B / 48. C（Dortmund 24 分）/ 49. B（10 分）/ 50. A / 51. C（至少九名德国人）/ 配对 52-b / 53-d / 54-a / 55-c / 56. mehr（24>23）/ 57. später（17.30>15.30）/ 58. früher（11 日早于 13 日）/ 59. mehr（10>8）/ 60. A（20.30）/ 61. B（18.30）/ 62. C（18.00）/ 63. A（15.30）/ 64. C（19.30）✓
- P5（65–82）：65. A（2.12.）/ 66. B（11 月中旬）/ 67. B（18 集）/ 68. B（0 名已确认）/ 69. B / 70. Wrapped / 71. Top-Künstler / 72. Prognose / 73. Gerücht / 74. Session / 75. Pfeil / 76–79. sollen 句式 / 80. Richtig / 81. Falsch（2027 年 1 月）/ 82. Richtig ✓
- P6（83–100）：83. A（49）/ 84. C（63）/ 85. B（66,80）/ 86. B（+3,80）/ 87. B（+5）/ 88. A（+9）/ 89. A / 90. B（2,05 Cent）/ 91. B（日期未定）/ 92. C（27. November）/ 93. wurde / 94. ob / 95. sucht / 96. beginnt / 97. Haushalt / 98. Stromsteuer / 99. Mindestmaß（欧洲最低标准 0,1 Cent）/ 100. Kilowattstunden ✓
- P7（101–112）：101. leuchtet / 102. an / 103. Kerzen / 104. A（dunkel）/ 105. Adventskranz / 106. Weihnachtsmarkt / 107. Stromsteuer / 108. A / 109. soll / 110. würde / 111. `Es ist fraglich, ob RTL die Namen bestätigt.` / 112. B ✓
- P8（113–150）：113. A / 114. A / 115. A / 116. B / 117. A / 118. A / 119. A / 120. B（denkt … nach）/ 121. B / 122. B / 123. C / 124. B（四支）/ 125. A / 126. B / 127. B / 128. B / 129. A / 130. B / 131. B / 132. A / 133–136 成句 / 137–140 改写（含 139 主动句 `Der Staat senkt die Stromsteuer 2027 auf 0,1 Cent.`）/ 配对 141-b / 142-c / 143-d / 144-a / 145. A（zünde）/ 146. B（machst）/ 147. A（warte）/ 148. A（backe）/ 149. A（gehe）/ 150. 开放题 ✓

### 3.3 日期（`date -d`，Europe/Berlin，23 个全部核对）

2026-12-13 周日、12-12 周六、12-11 周五、12-08 周二、12-10 周四、12-06 周日、12-04 周五、11-27 周五、11-30 周一、12-21 周一、12-20 周日、12-23 周三、12-24 周四、11-29 周日（第一主日）、12-09 周三、12-07 周一、12-02 周三、10-15 周四、12-31 周四、2027-01-01 周五、12-18 周五（手球半决赛）、12-01 周二——**与正文星期表述全部一致**。

### 3.4 数字与算术（全部重算）

66,80−63=3,80 ✓；3,80×12=45,60 ✓；316+260=576 ✓；555,94−31,40=524,54（2026 年预算）✓；49→58→63→66,80 差值 9/5/3,80 ✓；3.500 kWh×1,95 Cent=68,25 €（净），含 19% 增值税 ≈81,22 € ≈ 文中“约 81 欧元” ✓；光明节烛数 1+…+8=36 ✓；13 日−2 天=11 日、20−13=7 天 ✓；555,94 Mrd € = 5,559.4억 ✓（本版 ABSTRACT 换算正确）。
Mustertext（P8 范文）实数 **100 词**，与标注一致 ✓。

### 3.5 事实外核（公开来源逐项查证，2026-12-01）

- 联邦预算：bundestag.de——2026-11-27（周五）90 分钟终辩后通过，支出 555,94 Mrd €，316:260，无弃权，比 2026 年多 31,4 Mrd；草案 560,92 Mrd（正文“草案数字是错的”属实）。
- 德国月票：deutschlandticket.de / Bundesregierung——2027-01-01 起 66,80 €/月（原 63 €），首次适用价格指数，12 月 10 日前可解约。
- 手球欧锦赛女子：handball-world.news / f-hc.de——F 组布拉迪斯拉发：德–瑞典 12-04 18:00、德–塞尔维亚 12-06 18:00、斯洛伐克–德 12-08 18:00；每组前二进卡托维兹主轮，决赛 12-20。注：个别门户把塞尔维亚一场误标 15:30，实为当日另一场瑞典–斯洛伐克的时间，正文 18:00 正确。
- 飞镖世锦赛：merkur.com / flashscore——2026-12-11 至 2027-01-03，亚历山德拉宫 Great Hall 首用，每场 5,000+ 观众，卫冕 Luke Littler，至少九名德国人，抽签 11-30（正文未提抽签，符合 TO-FILL 5）。
- 丛林营：prisma.de / gmx.ch——第 20 季 2027 年 1 月，18 集史上最长，RTL 未确认任何人选；Bild 点名 Michelle、Serkan Yavuz、Thomas Helmer（另有 Isabell Horn），与正文一致。
- 圣诞假期：KMK 校历（netz-trends.de 等）——汉堡等 5 州 12-21（周一），10 州 12-23，巴伐利亚 12-24，与正文逐州一致。
- 德甲第 13 轮：bundesliga.com——9 场对阵与开球时间（HSV–Schalke 12-11 20:30；周六 15:30 四场、18:30 一场；周日 15:30/17:30/19:30）与 P4 赛程表逐场一致。
- 电税：bundestag.de（hib）/ portora.de——20,50→1 €/MWh，2,05→0,1 Cent/kWh，含税减负约 2,3 Cent，2027 年减收 4,98 Mrd €，仅限 2027 年（至 12-31），3.500 kWh 约省 81 €。
- 《戴帽子的猫》：literaturlounge.eu——德国上映 2026-12-10。

### 3.6 韩语讲解层（逐项对照德语正文）

全部词汇注释、图说（6 幅）、练习指令、P7 工具箱、错误诊所注释、每周例句韩译、读者来信披露句（`편집부 알림: VOL.6에서 약속한 실제 편지…`）均已逐条读过，译义准确，无漏译、无错译、无中文残留。两处说明性意译属讲解层正常处理，非问题：P7 例句 “Warum teilen alle ihre Top-Songs?” 韩译为释义句（“Wrapped는 개인적인 건데, 그래도 모두가 공유해요.”）；“die Kerze = 밀랍으로 만든 빛” 为简化释义。

### 3.7 P1–P8 逐页目检（cards/ PNG）

P1 头版、P2 生活、P3 文化、P4 体育、P5 年轻人、P6 深层、P7 语言、P8 练习与答案逐页看过：无溢出、无遮挡、无裁切、无错图；P6 图表 bars 标签（49/58/63/66,80 €）与数字框齐全；P8 答案区完整，150 条在位；6 幅图片与图说、出处一一对应。

## 4. 门禁只读重跑（本轮独立执行，日志在 scratch-de-ko-proof1/）

| 门禁 | 本轮结果 | KIT 记载 |
|---|---|---|
| `freeze.py diff` 核心 vs 本版 | 新增 CJK **2440** 字，新增 Latin 串 **224**，与 KIT 相同 | 2440 / 224 ✓ |
| `freeze.py baseline` 核心自复现 | **8/8 SVG byte-identical**，核心 SVG 校验前后未变 | 8/8 ✓ |
| `p8.py compare` vs 核心 | **CLEAN**，150/150 noted，missing=[]，extra=0，keydiff=[] | CLEAN ✓ |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全触发，干净对照静默）；**0 flags**，核心 0，NEW vs core 0 | 0 ✓ |
| `adjudicate_de_c.py ko` | **PASS**；Layer A 未解释源字面 0，Layer B 未解释渲染串 0 | PASS ✓ |
| `sweep_de_c.py` 栏头出框扫查 | **0 flags**（right>1890 或 y>2690） | 0 ✓ |
| `audit_notes.py` P8 简析 | 149 条 notes，flagged **6 条**，全部合法（德语词本身作答案 `Deutschland + Ticket`；可分动词词干引用 `zündet … an`、`denkt … nach`、`an-`；`분리동사: anzünden → zünde … an`、`Advent + Kranz`） | 149/6 ✓ |
| Print/Web 文字层逐页比对（pdftotext） | 各 8 页，逐页**逐字节相同**，各 **48,353 B** | 48,353 B ✓ |
| P8 最小字号（PyMuPDF） | print 与 web 均为 **9.75pt**（全刊最小亦 9.75pt） | 9.75pt ✓ |
| TO-FILL 计数（`.text.md` 源码级） | `stehen noch aus` 4 / `erscheinen in VOL.8` 5 / `voraussichtlich` 8 / `Auslosung` 0 / `ein Termin stand nicht fest` 1 / `nach dem 11. Spieltag` 2 / `alle acht Ergebnisse` 1——与核心**逐数相同** | ✓ |

## 5. TO-FILL 9 项（填数前原样保留，非问题）

1. 德甲 MD12 结果（P4，VOL.8 见）2. DFB 杯 16 强结果（P4，VOL.8 见）3. 手球欧锦赛结果（P4，VOL.8 见）4. Spotify Wrapped 只写预测（`voraussichtlich` 8 处）5. 飞镖世锦赛抽签正文未提（`Auslosung` 0 处）6. Hochfilzen 冬季两项结果（`stehen noch aus`，全期 4 处）7. 联邦参议院日期（P6 `ein Termin stand nicht fest`，Q91）8. 真实读者来信（P7 披露句已按韩语译出，在位）9. MD12 后积分榜（P4 标注 `nach dem 11. Spieltag`）。

填数提示（非问题）：第 7 项现有公开信息显示联邦参议院下次全会为 2026-12-18，填数时请按填数当时的参议院议程核实。另：核心 ABSTRACT.txt 写 “555.94 亿欧元”（少 10 倍）是核心文件旧写法，本版 ABSTRACT 已正确写为 5,559억 4천만 유로；核心文件按规则未动，留待核心方处理。

## 6. 结论

**定稿（填数前）。** 第 1 轮全量校对零问题：德语正文与核心逐字冻结，150 题逐题重推全对，日期/数字/人名/地名逐项核实无误，韩语讲解层准确无漏译，P1–P8 目检干净，全部机械门禁只读重跑复现绿灯。待 TO-FILL 9 项填数后进入下一环节。
