# 校对第 4 轮报告 — 2026-w50-de-ko（etvous 修复后全量重校）

**结论：未定稿。问题清单：1 项。**

- 版：`2026-w50-de-ko`（目标语 de，读者母语 ko），刊期 2026-12-07–2026-12-13，VOL.7
- 校对员：第 4 轮独立校对（SOP §8.4 全量，怀疑视角）；校对时间 2026-12-05（UTC 约 01:3x–02:3x）
- 工作日志与中间文件：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-ko-round4/`
- 本轮只读核验：未改任何版文件，未重渲染，未跑 insert.py，未 commit，未 push，未发 Discord，未取渲染锁，未手改 index.json，未直接 import 本版 content*.py，未碰 weekly-git 的 rebase
- 背景：本版为 P2 etvous 翻译补齐（fix2）重渲染后的重新确认轮；round1–3 均称 0 问题定稿，但 round3 漏报了 P2 etvous 遗漏（FIX2-LOG 已证实），故本轮对“读者语翻译缺失”这一缺陷类做了全版系统性排查（逐源文件 CJK 字面量与 zh-cn/zh-tw 兄弟版对照），查出同类遗漏 1 处（§2 问题 R4-1）。

## 1. 产物核对（任务书 / WEEKLY-KIT.md vs 磁盘实测）

| 产物 | 任务书 / KIT 记载 | 磁盘实测 | 一致 |
|---|---|---|---|
| Print PDF `Die-Lucerna-VOL7-de-ko.pdf` | 16,541,488 B，`12b58c35…591a18` | 16,541,488 B，`12b58c35b79a0931c760b8a8a5b65423a2a22d369e98ba6e15e928405a591a18` | ✓ |
| Web PDF `Die-Lucerna-VOL7-de-ko-web.pdf` | 1,956,649 B，`2f23dc35…bf8a` | 1,956,649 B，`2f23dc35b145f7bc00a93aeaa10f5ab1c85698942cbb166faecee14883a6bf8a` | ✓ |
| Text `2026-w50-de-ko.text.md` | 47,762 B，`95d2584d…43dc8` | 47,762 B，1193 行，`95d2584da56e5f9b4d6f9261bf0e9b440aa47f68ffd45ca8d8609a1ea1d43dc8` | ✓ |
| ABSTRACT.txt | 432 B，`7c3c7568…df6` | 432 B，`7c3c7568f40d88357f6cef070138b6b50a68a1dfbfbf6685c3df5942e1906df6` | ✓ |
| Cards `cards/` P1–P8 PNG | 8 张 | 8 张在位，逐页目检见 §8 | ✓ |
| SVG `svg/` P1–P8 | 8 个 | 8 个，freeze baseline 8/8 复现（见 §11） | ✓ |

核心指纹亦复核无误：核心 print `Die-Lucerna-VOL7-de.pdf` 14,186,574 B，`ca9f8cdc29655ba35d3dc1571e1812244e99d736dd19c15c4e4af4f2f2467248`；web `Die-Lucerna-VOL7-de-web.pdf` 1,672,388 B，`896e6717ac40999c29769bf0a08b3c4a354f78d1bc4a14f86daea54f604c243c`；text `370a0feb64f4c245dc499cf951d6c7c48eef5fa6c646809b90a3db3df72fd568`。核心未动（fix4 stand）。

## 2. 问题清单

### R4-1（阻定稿）：P5 UND SIE 写作提示框缺韩语翻译

- **位置**：P5 右栏 `UND SIE?　당신은요?` 框（`content56.py:56–62`）。
- **现象**：框内只有德语原文三行（`Und Sie? Wer ist Ihr Top-Künstler 2026? Was steht auf Ihrer Top-5-Liste? Schreiben Sie zwei Sätze auf Deutsch!`），无韩语翻译段落。P5 卡片目检直观可见：框题有韩语、框内提示全是德语，框底直接收束；与 P2（fix2 已补）、P3、P4 的同款 UND SIE 框（德语提示 + 韩语译文）不一致。
- **证据（五层）**：
  1. 源码：`content56.py:56–62` 只有 `etvous` 德语段 + `eh = 140 + 30.53 * len(wrap(etvous, ...))`（无翻译段落、无翻译行高），与 fix2 后的 `content12.py:204–210`（P2）结构不同。
  2. SVG：`svg/p5-jugend.svg` 去标签后不含任何该提示的韩语译文；`Top-Künstler` 仅见德语提示行。
  3. print 文字层：`pdftotext -layout` 第 1448–1450 行仅有德语提示（`Und Sie? Wer ist Ihr Top-Künstler / Top-5-Liste? Schreiben Sie zwei Sätze`），其后无韩语译文。
  4. web 文字层：与 print 逐字节一致，同样无译文。
  5. `.text.md`：L615 仅有德语提示行，无对应韩语行（对照 P2 L219、P3、P4 各有一行韩语译文）。
- **对照（兄弟版同款在位）**：zh-cn 与 zh-tw 的 `content56.py:56–63` 均有读者语翻译段落（zh-cn：`你2026年最常听的歌手是谁？你的前五名里有什么？写两句话发给我们。`；zh-tw 同款繁体），且两版 web PDF 文字层中该译文各命中 1 次。ko 版是三版中唯一缺失的。
- **成因（KIT 自有记录）**：attempt4 为修 P5 末题溢出 88px，在 ko `content56.py` 删除了该译文段（KIT “制作经过”第 (2) 条）；fix2 只补回了 P2 的同款删除，P5 的一直未恢复。round1–3 与 fix2 核验均未查出。
- **系统性排查结论**：逐源文件 CJK 字面量计数对照——`content12.py` 24=24=24（ko=zh-cn=zh-tw，P2 已补齐）、`content34.py` 27 vs 26/26（ko 反多 1 条，系字面切分差异，非缺失）、`content56.py` **20 vs 22/22**（ko 少 2 条，恰为 P5 译文在公式与 p.para 处的两次出现）、`content7.py` 27=27、`content8.py` 7=7。全版仅此一处缺失。
- **修法建议**：按 fix2 同款修法，在 `content56.py:56–62` 补韩语翻译段落（译文取兄弟版句意直译，如 `2026년에 가장 많이 들은 가수는 누구예요? Top 5에는 뭐가 있어요? 두 문장을 써서 보내 주세요.`，以修复员定稿为准）+ 框高公式按两段计；随后 `run.py` 重建 SVG、重渲染 print/web、重导出 `.text.md`，重跑全部机械门禁，并按 SOP §8.4 从头再做一轮全量校对。
- **修法约束（必看）**：attempt4 删除该译文的直接原因是 ko P5 末题溢出 88px——只加译文不调布局可能把溢出带回来。修复时须核对 P5 练习区末行位置（fix2 在 P2 用了 `-60` 修正多预留的同类手法），几何门禁（occlusion / spill / boxtitle）重跑全绿才算修完。

## 3. etvous 修复五层复核（点名项，本轮独立重验）

| 层 | 证据 |
|---|---|
| ① 源码 | `content12.py:204–210` 翻译段落 + 框高公式在位（本轮亲读源码行） |
| ② SVG | `svg/p2-leben.svg` 去标签后含完整翻译句 1 次；翻译行在 etvous 框内 |
| ③ print PDF | `pdftotext -layout -f 2 -l 2` 命中 1 次 |
| ④ web PDF | `pdftotext -layout -f 2 -l 2` 命中 1 次 |
| ⑤ `.text.md` | L219 命中 1 次 |

P2 卡片目检：UND SIE 框内德语提示 + 韩语三行齐全，框底留白正常，与 DIE ADVENTSZEIT 框间距正常。**P2 修复已修净。**

## 4. 前轮问题复核

round1–3 的问题清单均为 0 项，无前轮问题可复核；但三轮均称“定稿”，却都漏掉了 R4-1（attempt4 删除的 P5 译文在 round1 时即已缺失）。另复核 round3 的 9 条“疑似点均不成立”注记：本轮逐项重验，结论不变——P7 金句 gloss tspan 切分在位、P8 答案 91 折行在位、P3 词框跨栏续行（无框线流排）、P2「C LESEVERSTEHEN」栏头栏底（与核心同形态）、`bestätigt` 7 vs 9（两处为韩语翻译，德语正文对应）、冻结裁决工具 FAIL 人工 PASS（见 §11）、316 vs 317 媒体口径（官方 316，见 §7）、4,98 Mrd 口径（hib 2027 年口径，见 §7）、飞镖抽签静默结转（正文 `Auslosung` 0 处，与核心一致）。

## 5. 150 题逐题重推

编号连续：`^N.` 行 137 个 + 配对题号段 25–28、52–55、141–144（12 题）+ 150 开放题 = 150 齐全；附录键经脚本解析 150 条，p8 compare CLEAN（见 §11）。本轮按正文独立重推的结果：

- P1（1–10）：1. dritte / 2. 12. Dezember / 3. 13. Dezember / 4. 555,94 / 5. 0,1 / 6. die Slowakei / 7. B / 8. C / 9. A / 10. C ✓
- P2（11–28）：11. 66,80 Euro / 12. 10. Dezember / 13. 30. November / 14. 21. Dezember / 15. 13. Dezember / 16. 66,80 / 17. 45,60 / 18. 11. Dezember / 19. 7 / 20. 1.257 / 21. B / 22. A / 23. B / 24. A；配对 25-b / 26-d / 27-a / 28-c ✓
- P3（29–46）：29. Richtig / 30. Falsch（犹太节日）/ 31. Richtig / 32. Falsch（九臂）/ 33. Richtig / 34. Adventskranz / 35. Chanukkia / 36. Schamasch / 37. Lichtträgerin / 38. Prolog / 39. B（36+Schamasch）/ 40. A（Ankunft）/ 41. C / 42. A（10.12.）/ 43–46 成句 ✓
- P4（47–64）：47. B / 48. C（Dortmund 24 分）/ 49. B（10 分）/ 50. A / 51. C（至少九名德国人）/ 配对 52-b / 53-d / 54-a / 55-c / 56. mehr（24>23）/ 57. später（17.30>15.30）/ 58. früher（11 日早于 13 日）/ 59. mehr（10>8）/ 60. A（20.30）/ 61. B（18.30）/ 62. C（18.00）/ 63. A（15.30）/ 64. C（19.30）✓
- P5（65–82）：65. A（2.12.）/ 66. B（11 月中旬）/ 67. B（18 集）/ 68. B（0 名已确认）/ 69. B / 70. Wrapped / 71. Top-Künstler / 72. Prognose / 73. Gerücht / 74. Session / 75. Pfeil / 76–79. sollen 句式 / 80. Richtig / 81. Falsch（2027 年 1 月）/ 82. Richtig ✓
- P6（83–100）：83. A（49）/ 84. C（63）/ 85. B（66,80）/ 86. B（+3,80）/ 87. B（+5）/ 88. A（+9）/ 89. A / 90. B（2,05 Cent）/ 91. A（날짜 확정）/ 92. C（27. November）/ 93. wurde / 94. ob / 95. sucht / 96. beginnt / 97. Haushalt / 98. Stromsteuer / 99. Mindestmaß（欧洲最低标准 0,1 Cent）/ 100. Kilowattstunden ✓
- P7（101–112）：101. leuchtet / 102. an / 103. Kerzen / 104. A（dunkel）/ 105. Adventskranz / 106. Weihnachtsmarkt / 107. Stromsteuer / 108. A / 109. soll / 110. würde / 111. `Es ist fraglich, ob RTL die Namen bestätigt.` / 112. B ✓
- P8（113–150）：113. A / 114. A / 115. A / 116. B / 117. A / 118. A / 119. A / 120. B（denkt … nach）/ 121. B / 122. B / 123. C / 124. B（四支）/ 125. A / 126. B / 127. B / 128. B / 129. A / 130. B / 131. B / 132. A / 133–136 成句 / 137–140 改写（含 139 主动句 `Der Staat senkt die Stromsteuer 2027 auf 0,1 Cent.`）/ 配对 141-b / 142-c / 143-d / 144-a / 145. A（zünde）/ 146. B（machst）/ 147. A（warte）/ 148. A（backe）/ 149. A（gehe）/ 150. 开放题 ✓

算术重算：66,80−63=3,80；3,80×12=45,60；316+260=576（54 未投票，与 Bundestag 官方 630 席一致）；555,94−31,40=524,54；3.500 kWh×1,95 Cent=68,25 € 净价，含 19% 增值税 ≈81,22 € ≈ 文中 “etwa 81 Euro”；光明节烛数 1+…+8=36；13−2=11；20−13=7。

P7「本周金句」8 条与本期正文逐字核对：P1、P3×2、P2、P5、P4、P6×2，全部逐字一致，页码标注（Seite 1/3/2/5/4/6）全部正确。

## 6. 日期-星期全量核实（`date -d`，Europe/Berlin，脚本 `scratch-de-ko-round4/weekday_check.py`）

- 全名星期+日期 **56 组，0 不符**。
- 缩写星期（Mo/Di/Mi/Do/Fr/Sa/So + 日期）**17 组，全部 OK**。
- 关键日期实测：2026-12-10 周四、12-18 周五、12-13 周日、12-12 周六、12-11 周五、12-08 周二、12-06 周日、12-04 周五、11-27 周五、12-02 周三、12-01 周二——与正文星期表述全部一致。

## 7. 事实逐项新鲜核实（2026-12-05 当日公开来源搜索，未沿用旧报告结论）

- **联邦预算**：bundestag.de 官方——2026-11-27 周五 90 分钟终辩后通过，555,94 Mrd €，316:260，无弃权，54 未投票，比 2026 年多 31,4 Mrd；560,92 为 Beschlussempfehlung 数字，Drucksache 21/9062 在投票文件列中；dpa 官方更正：最初误报的 317 已更正为 316。本版用 316，与官方口径一致。
- **Deutschlandticket**：66,80 €/月自 2027-01-01（原 63 €）；解约截止 2026-12-10；Bahn-Abo（15. Oktober 前签约者）须在 2026-11-30 前同意调价；首次适用 Preisindex（Verkehrsministerkonferenz 2026 年春决议）。
- **联邦参议院/电税**：zoll.de（03.12.2026）——Bundesrat 最终审议定于 2026-12-18；电税 20,50→1 €/MWh（= 0,1 Cent/kWh，EU 最低标准），仅限 2027 年至 12-31；含税减负约 2,3 Cent；Haushaltsbegleitgesetz 不需 Zustimmung、仅可 Einspruch/召集 Vermittlungsausschuss；Zuckersteuer（2028 年 1 月 1 日起）、烈酒税 +20% 均已证实。
- **手球欧锦赛女子**：F 组布拉迪斯拉发，德–瑞典 12-04 18:00、德–塞尔维亚 12-06 18:00、德–斯洛伐克 12-08 18:00；每组前二进卡托维兹主轮；决赛周末 12-18–20，决赛 12-20 18:00；队长 Antje Döll。注：12-04 德–瑞典已赛（德国 29:23 胜），正文只写赛程、不写赛果，VOL.8 见，与 TO-FILL 一致。
- **德甲**：MD13 全部 9 场对阵与开球时间逐场一致（HSV–Schalke 12-11 20:30；周六 15:30 四场、18:30 一场；周日 Mainz–Freiburg 15:30、Hoffenheim–Bayern 17:30、Bremen–Leverkusen 19:30；bundesliga.com UTC 换算 CET 一致）。
- **Spotify Wrapped**：2021-12-01、2022-11-30、2023-11-29、2024-12-04、2025-12-03，全部是周三、全部在 11-29 至 12-04 之间；2026 尚未公布，预测为周三 12-02。正文表述逐字准确。
- 其余事实（欧冠第 5 轮后积分与第 6 轮赛程、丛林营第 20 季 18 集未确认人选、《Der Kater mit Hut》12-10 上映、圣诞假期分州日期、冬季两项 Le Grand-Bornand 赛程、DFB-Pokal 16 强 12-01–02、光明节 12-04 至 12-12、纽伦堡搜索量 1.345/1.257/1.236、KI 工具约 60%）与 round3 的核实结论一致，本轮未发现反证；上述 6 项为本轮当日新鲜重查的重点。

## 8. 8 页逐页精读 + 8 卡目检

- P1：头版干净，VOL.7、刊期、图片与韩语图说、Blitzquiz 7–10 齐全。
- P2：etvous 框修复在位（德语提示 + 韩语三行，框底留白正常）；练习 11–28 完整；「C LESEVERSTEHEN」栏头栏底为与核心相同的流排既有形态。
- P3：UND SIE 框有韩语译文；DER TIPP 德语单语（与 zh-cn 同款设计，非缺失）；词框跨栏续行无裁切；银烛台图 + 韩语图说在位。
- P4：UND SIE 框有韩语译文；赛程表 11 行完整；头球图 + 韩语图说在位；练习 47–64 完整。
- P5：**UND SIE 框缺韩语翻译（R4-1）**；其余干净——Wochenplan、练习 65–82、JUGENDWÖRTER（含 `der Pfeil — der Wurfpfeil`）、1903 年降临节日历图 + 韩语图说均在位，无溢出、无遮挡。
- P6：DIE ZAHLEN 数字框（555,94 / 316:260 / 0,1 / 4,98 / 66,80）与价格走势条形图标签齐全；练习 83–100 完整。
- P7：工具箱「die Kerze = 양초」、金句 gloss「560,92는 결정이 아니에요.」在位；8 条金句页码正确；错误诊所 4 组、读者园地披露句、下期预告均在位；国会图书馆阅览室图 + 韩语图说在位。
- P8：练习 113–150、范文（100 词）、答案区完整，含「91. A (날짜 확정)」与「150. offene Aufgabe」；页脚无侵入。
- 6 幅图片与图说/出处一一对应。

## 9. 韩语讲解层

- `.text.md` 韩文 2272 字、汉字 0 个；渲染 SVG（去掉非渲染 `<title>三色蛾</title>` 品牌标志后）汉字 3 个（仅品牌标志）、韩文 2448 字；英文词（the/and/December 等）0。
- freeze 新增 Latin 串 223 条逐条看过（清单 `scratch-de-ko-round4/added-latin-round4.txt`）：全部是 P8 答案德语原文 + 韩语注的 tspan 切分片段、或词表/工具箱的德语词头（如 `kündigen: `、`· der Preisindex: `、`Meiner Meinung nach ... = `），无德语/英语解释句残留。
- 德语正文冻结：纯德语长行（无韩文/无汉字，>25 字符）**253 条全部逐字出现在核心**，德语正文、数字、事实、题干一字未动（脚本核查，`scripted-checks.log`）。
- ABSTRACT.txt：432 B，韩语单行，无 ASCII 双引号，正确写 5,559억 4천만 유로（€555.94bn 的正确换算）。

## 10. `.text.md` 与 print/web 逐项对照

- pdftotext `-layout` 各 8 页，各 **105,405 B，逐字节相同** ✓（fix2 后口径；round3 的 48,476 B 为 fix2 前）。
- pdftotext flat 各 **48,640 B，逐字节相同** ✓。
- PyMuPDF 位置排序比对：P1–P7 逐页相同；P8 差 4 字符，去空白后逐字相同（非空白字符 7579 = 7579），实为同一折行处空白符重排，按 SOP 附则四口径通过。
- P8 最小字号：print 与 web 均为 **9.75pt** ✓（恰为下限，与核心同）。
- Mustertext（P8 范文）实数 **100 词**（脚本分词计数），与标注 “MUSTERTEXT (100 Wörter)” 一致；与核心范文全文一致。

## 11. TO-FILL 9 项源码级计数复核（`.text.md` vs 核心）

| 串 | 本版 | 核心 | 结论 |
|---|---|---|---|
| stehen noch aus | 3 | 3 | ✓ 逐行对应 |
| erscheinen in VOL.8 | 6 | 6 | ✓ |
| voraussichtlich | 8 | 8 | ✓ |
| Auslosung | 0 | 0 | ✓（静默结转） |
| nach dem 11. Spieltag | 2 | 2 | ✓ |
| 12. Spieltag | 3 | 3 | ✓ |
| 11. Spieltag | 2 | 2 | ✓ |
| Donnerstag | 4 | 4 | ✓（fix1 三处 + 电影行） |
| Mittwoch, dem 10. Dezember | 0 | 0 | ✓ 旧串清零 |
| bestätigt | 7 | 9 | 合法韩语翻译（见 §4），无遗漏 |
| 560,92 | 6 | 6 | ✓（grep -o  occurrences；SVG 亦 6 处） |

## 12. 全部标准门禁独立重跑（日志在 `scratch-de-ko-round4/`）

- `freeze.py baseline`：**8/8 SVG byte-identical** ✓（`freeze-baseline-ko.log`）
- `freeze.py diff`（core vs 本版）：新增 CJK 2478 字（round3 为 2430，+48 字 = fix2 新增的 etvous 韩语译文）、新增 Latin 串 223；旧德语串 0 残留 ✓
- `p8.py extract`：150/150（noted 149，第 150 题开放题 join 边界抖动，与 FIX2-LOG 注记相同）；`p8.py compare`：**CLEAN**，missing=[]、extra=[]、keydiff=[] ✓
- `occlusion_audit.py`：自检 OK（6 类 planted 全触发，干净对照静默），**0 flags** ✓
- `boxtitle_check.py`：**0 DEFECT**，0 OBSERVE（43 titles, 448 body lines；round3 为 427，+21 行 = etvous 译文行）✓
- `tools/spill_sweep.py`：**0 SPILL**，113 OBSERVE ✓
- `sweep_text_overflow_de.py`：**0 flags** ✓
- 冻结裁决 `adjudicate_de_c.py`：工具 FAIL（rc=1），人工 PASS——Layer B 未解释渲染串 0；Layer A 仅 3 删 + 5 增，全部是同步/修复有意的新译文（删 `560,92 ist nicht der Beschluss.` / `Der Termin steht fest` / `der Wurfpfeil`；增 `560,92는 결정이 아니에요.` / `die Kerze = 양초` / `날짜 확정` / `다트` / etvous 韩语译文 `도이칠란트티켓이 있어요? …`）；CODE-DIFF 8 项为 fanout-C 既有项（PDF 文件名 2 处、KR/SC 字体名 6 处），非本次引入。
- print/web 文字层：`-layout` 各 105,405 B 逐字节相同；P8 最小字号 9.75pt（print/web 均为）✓（`pdf-gates-round4.log`）

## 13. 已知不阻定稿项（本轮复核）

1. **核心 ABSTRACT 10 倍错**：本版 ABSTRACT 换算正确（5,559억 4천만 유로），核心侧问题与本版无关。
2. **T-1/T-2 模板项**：不阻定稿。
3. **手球句尾措辞**：本版 L429/L515 已与核心逐字一致，无残留差异。
4. **P2「C LESEVERSTEHEN」栏头栏底、P3 词框跨栏续行**：与核心相同的流排既有形态，非缺陷。

## 14. 结论

**未定稿。问题 1 项（R4-1：P5 UND SIE 框缺韩语翻译）。** 除该项外：etvous 修复五层全部在位；150 题逐题重推全对、附录键与核心逐键相同；星期-日期 56 全名 + 17 缩写 0 不符；事实当日多源新鲜核实无误；8 页目检除 R4-1 外干净；德语正文与核心零漂移（253 条长行全对）；韩语层无德语/英语残留；范文 100 词与核心一致；TO-FILL 计数与核心对应；全部机械门禁独立重跑绿灯（冻结裁决工具 FAIL、人工 PASS，原因见 §12）。

修复 R4-1 后须按 SOP §8.4 从头再做一轮全量校对（round5），零问题方可定稿。另请注意：本轮查出的同类遗漏（attempt4 删除、fix2 未补、三轮校对未查）提示：其余 de 家族 fanout 版若有同款 attempt4 删除，应一并排查 P5 UND SIE 框。
