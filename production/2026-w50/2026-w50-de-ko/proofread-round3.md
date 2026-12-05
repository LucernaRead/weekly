# 校对第 3 轮报告 — 2026-w50-de-ko（core-de fix4 stand 全量重校）

**结论：定稿（填数前）。问题清单：0 项。**

- 版：`2026-w50-de-ko`（目标语 de，读者母语 ko），刊期 2026-12-07–2026-12-13，VOL.7
- 校对员：第 3 轮独立校对（SOP §8.4 全量，怀疑视角）；校对时间 2026-12-02（UTC 约 13:4x–15:0x）
- 工作日志与中间文件：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-ko-round3/`
- 本轮只读核验：未改任何版文件，未重渲染，未跑 insert.py，未 commit，未 push，未发 Discord，未取渲染锁，未手改 index.json，未直接 import 本版 content*.py
- 背景：本版为 core-de fix2/fix3 同步后的重新确认轮；de 家族同步已核查通过（11/11，`scratch-de-fix2-sync-check/DE-FIX2-SYNC-CHECK.md`）；当前 core-de 为 fix4 stand。round2（2026-12-02）已定稿 0 问题；本轮从头独立重做全部核查，不沿用旧结论。

## 1. 产物核对（WEEKLY-KIT.md §交付物 vs 磁盘实测）

| 产物 | KIT 记载 | 磁盘实测 | 一致 |
|---|---|---|---|
| Print PDF `Die-Lucerna-VOL7-de-ko.pdf` | 16,539,695 B，`1ac61998…834ad` | 16,539,695 B，`1ac61998eab381f71dce3717bad8773f53040e53f4bae9853ea29ecd244834ad` | ✓ |
| Web PDF `Die-Lucerna-VOL7-de-ko-web.pdf` | 1,954,446 B，`0a0d405c…7d9e` | 1,954,446 B，`0a0d405c7daf58952ef9d65c63fc20c976df7fdefff2135b347d1641141c7d9e` | ✓ |
| Text `2026-w50-de-ko.text.md` | 47,597 B，1191 行，`7f02da83…0f22c` | 47,597 B，1191 行，`7f02da834648c2d7ddc6160307d4c3f280ce3295b63b40681dc69e589da0f22c` | ✓ |
| ABSTRACT.txt | 432 B，`7c3c7568…df6` | 432 B，`7c3c7568f40d88357f6cef070138b6b50a68a1dfbfbf6685c3df5942e1906df6` | ✓ |
| Cards `cards/` P1–P8 PNG | 8 张 | 8 张在位，逐页目检见 §7 | ✓ |
| SVG `svg/` P1–P8 | 8 个 | 8 个，SHA 与 SYNC-LOG 逐个一致（见 §11） | ✓ |

核心指纹亦复核无误：核心 print `Die-Lucerna-VOL7-de.pdf` 14,186,574 B，`ca9f8cdc29655ba35d3dc1571e1812244e99d736dd19c15c4e4af4f2f2467248`；web `Die-Lucerna-VOL7-de-web.pdf` 1,672,388 B，`896e6717ac40999c29769bf0a08b3c4a354f78d1bc4a14f86daea54f604c243c`；text `370a0feb64f4c245dc499cf951d6c7c48eef5fa6c646809b90a3db3df72fd568`。核心未动（fix4 stand）。

## 2. 问题清单

**无。0 项。**

以下初查疑似点经核实均不成立，记为核查记录而非问题：

1. **P7 金句 gloss「560,92는 결정이 아니에요.」在去标签 SVG 文本中计数 0**：实为 tspan 切分——P7 SVG 内以 `560,92는` / `결정이` / `아니에요` 三个 text 元素分行呈现；print 文字层 flat 模式计 1×，在位。非缺失。
2. **P8 答案「91. A (날짜 확정)」在 print/web 文字层中整串计数 0**：实为折行切分——SVG 原始序列为 `) · 91. A (`（y=2099.38）→ `날`（同行末）→ `짜` + ` ` + `확정`（y=2115.24 下一行）；pdftotext 在折行处断开，整串 grep 为 0，但渲染与文字层均在位。非缺失。
3. **P3 B 词框「Adventskranz · Chanukkia · Schamasch ·」在第 1 栏底断开、「Lichtträgerin · Prolog」落在第 2 栏顶**：无框线分隔的流排词表跨栏续行，非带框练习块孤行（与 de-ja R3-1 的带框 B 块切断不同类）；无裁切、无重叠，occlusion 0 flags。非缺陷。
4. **P2「C LESEVERSTEHEN」栏头落在第 2 栏底部、题目 21–24 在第 3 栏顶部**：与核心相同的分栏流排既有形态（round1/round2 亦有此注记），栏头完整可见、无裁切、无重叠。非缺陷。
5. **TO-FILL 计数「bestätigt」本版 7 vs 核心 9**：两处差值均为讲解层注的中→韩翻译（核心 L583「das Gerücht: eine Nachricht, die niemand bestätigt hat」→本版 L587「das Gerücht: 아무도 확인하지 않은 소식」；核心 L1173「73. Gerücht (unbestätigte Nachricht)」→本版 L1179「73. Gerücht (확인되지 않은 소식)」），德语正文 7 处两版逐行对应。属讲解用读者母语的设计，非遗漏。
6. **冻结裁决工具 FAIL（`adjudicate_de_c.py` rc=1）**：人工 PASS——Layer B 未解释渲染串 0；Layer A 仅 3 删 + 4 增，全部是本次同步有意的新译文（删 `560,92 ist nicht der Beschluss.` / `Der Termin steht fest` / `der Wurfpfeil`；增 `560,92는 결정이 아니에요.` / `die Kerze = 양초` / `날짜 확정` / `다트`）；CODE-DIFF 8 项为 fanout-C 既有项（PDF 文件名 2 处、KR/SC 字体名 6 处），非本次引入。与 SYNC-LOG 一致，属已知的同步新译文未入 TR 表情形。
7. **预算赞成票 316 vs 317 的媒体口径差异**：nrb.bg 注明媒体报道在 316/317 间摇摆；Bundestag 官方通稿（vergabeblog/bexus 转引 bundestag.de）为 316 赞成、260 反对、0 弃权、54 未投票；本版用 316，与官方口径一致。非问题。
8. **电税减收 4,98 Mrd vs 个别来源 5,06 Mrd**：4,98 Mrd 为 bundestag.de hib 口径的 2027 年 kassenwirksame Steuermindereinnahmen（正文措辞「die Finanzierung … ist nur für 2027 geregelt」与之对应）；5,06 Mrd 为全年全效应口径（含延后年份）。正文 4,98 正确（round2 已裁定，本轮复核确认）。
9. **飞镖世锦赛抽签已于 11 月 30 日举行，正文未提**：TO-FILL 5 已披露的静默结转（正文完全未提 `Auslosung`，0 处，VOL.8 见）；核心同策，本版不得擅自偏离核心；正文现有飞镖表述（12 月 11 日开赛、至少九名德国人、Great Hall、5,000+ 观众、卫冕 Littler）全部仍为真。非问题。

## 3. 同步项五层核实（源码 / SVG / print / web / .text.md）

行号以实测为准（任务书所列行号有 ±1 偏移，字符串逐字一致）：

| 项 | 源码 | SVG | print | web | .text.md |
|---|---|---|---|---|---|
| fix1 Donnerstag ×3 | content12.py:169/:181/:241 ✓ | 3× ✓ | 3× ✓ | 3× ✓ | 3× ✓ |
| fix1 电影行（第 4 处） | content34.py:22「Am Donnerstag, dem 10. Dezember, startet „Der Kater mit Hut“」✓ | ✓ | ✓ | ✓ | ✓ |
| fix1 旧串 | `Mittwoch, dem 10. Dezember` 五层均为 0 ✓（仅剩的 Mittwoch 是 P1 欧冠「Dienstag und Mittwoch, 8./9. Dezember」，无关） | | | | |
| E1 Beschlussempfehlung / Drucksache 21/9062 | content56.py:157 ✓ | 1×/1× ✓ | 1×/1× ✓ | 1×/1× ✓ | 1×/1× ✓ |
| E1 金句新引句 | content7.py:123「Wer 560,92 zitiert, zitiert einen alten Stand.」+ gloss「560,92는 결정이 아니에요.」✓（任务书 :121 为旧行号，实测 :123） | 2× ✓ | 1×（flat）✓ | 1× ✓ | 2× ✓ |
| E2 wird | content34.py:152「Das Achtelfinale wird am 1. und 2. Dezember gespielt」✓（任务书 :151，实测 :152）；旧 `wurde … gespielt` 0 ✓ | 1× ✓ | 1× ✓ | 1× ✓ | 1× ✓ |
| E3 18. Dezember | content56.py:160「Der Bundesrat befasst sich am Freitag, dem 18. Dezember, mit dem Begleitgesetz」✓ | 1× ✓ | 1× ✓ | 1× ✓ | 2×（正文 + Q91 注行）✓ |
| E3 Q91 键 A | content56.py:253–254，键 `A`，题干「Der Termin steht fest」✓；答案 `91. A (날짜 확정)` ✓ | ✓ | ✓ | ✓ | ✓ |
| E4 der Wurfpfeil | content56.py:45 词框「der Pfeil — der Wurfpfeil」+ :123 练习注 `Pfeil` / `다트` ✓；旧 `Darts-Wurf` 五层均为 0 ✓ | 1× ✓ | 1× ✓ | 1× ✓ | 1× ✓ |
| E4 词框形态 | ko 版词框保留德语原文 der Wurfpfeil（已裁定为已同步，与 zh-cn/zh-tw 同策）；练习注用读者语 `다트` ✓ | | | | |
| fix3 spielt | content34.py:151「Deutschland spielt am Freitag, dem 4. Dezember, gegen Schweden … — die Ergebnisse erscheinen in VOL.8」✓（任务书 :150，实测 :151）；`spielte` 全版仅剩 Q118 选项 C（与核心一致，有意不动）✓ | 1× ✓ | 1× ✓ | 1× ✓ | 1× ✓ |
| fix4 框题 | P5 SVG「WRAPPED & DSCHUNGELCAMP」font-size 23（核心同为 23），卡片单行 ✓ | | | | |
| Kerze（与 zh-cn round1 问题 2 同类） | content7.py:73「die Kerze = 양초」✓；旧「밀랍으로 만든 빛」0 ✓ | 1× ✓ | 1× ✓ | 1× ✓ | 1× ✓ |
| 旧串总清 | `stand nicht fest` / `aus dem Entwurf ist falsch` / `muss sich noch … befassen` / `Wer den Entwurf zitiert` / `spielte am Freitag` / `다트 던지기` / `날짜 미정` / `초안은 결정이 아니에요` 五层均为 0 ✓ | | | | |
| `560,92` 计数 | SVG 6×、.text.md 6×（与核心 verify.py 预期 6 一致）✓ | | | | |

## 4. 150 题逐题重推

编号连续：`^N.` 行 137 个 + 配对题号段 25–28、52–55、141–144（12 题）+ 150 开放题 = 150 齐全；附录键经脚本解析 150/150，与核心附录逐键相同、0 差异（142 个解析 + 8 个行首人工核对：1. dritte、11. 66,80 Euro、29. Richtig、47. B、65. A、83. A、101. leuchtet、113. A）；P8 SVG 键经 `p8.py compare` CLEAN（见 §11）。以下为本轮按正文独立重推的结果：

- P1（1–10）：1. dritte / 2. 12. Dezember / 3. 13. Dezember / 4. 555,94 / 5. 0,1 / 6. die Slowakei / 7. B / 8. C / 9. A / 10. C ✓
- P2（11–28）：11. 66,80 Euro / 12. 10. Dezember / 13. 30. November / 14. 21. Dezember / 15. 13. Dezember / 16. 66,80 / 17. 45,60 / 18. 11. Dezember / 19. 7 / 20. 1.257 / 21. B / 22. A / 23. B / 24. A；配对 25-b / 26-d / 27-a / 28-c ✓
- P3（29–46）：29. Richtig / 30. Falsch（犹太节日）/ 31. Richtig / 32. Falsch（九臂）/ 33. Richtig / 34. Adventskranz / 35. Chanukkia / 36. Schamasch / 37. Lichtträgerin / 38. Prolog / 39. B（36+Schamasch）/ 40. A（Ankunft）/ 41. C / 42. A（10.12.）/ 43–46 成句 ✓
- P4（47–64）：47. B / 48. C（Dortmund 24 分）/ 49. B（10 分）/ 50. A / 51. C（至少九名德国人）/ 配对 52-b / 53-d / 54-a / 55-c / 56. mehr（24>23）/ 57. später（17.30>15.30）/ 58. früher（11 日早于 13 日）/ 59. mehr（10>8）/ 60. A（20.30）/ 61. B（18.30）/ 62. C（18.00）/ 63. A（15.30）/ 64. C（19.30）✓
- P5（65–82）：65. A（2.12.）/ 66. B（11 月中旬）/ 67. B（18 集）/ 68. B（0 名已确认）/ 69. B / 70. Wrapped / 71. Top-Künstler / 72. Prognose / 73. Gerücht / 74. Session / 75. Pfeil / 76–79. sollen 句式 / 80. Richtig / 81. Falsch（2027 年 1 月）/ 82. Richtig ✓
- P6（83–100）：83. A（49）/ 84. C（63）/ 85. B（66,80）/ 86. B（+3,80）/ 87. B（+5）/ 88. A（+9）/ 89. A / 90. B（2,05 Cent）/ 91. A（날짜 확정）/ 92. C（27. November）/ 93. wurde / 94. ob / 95. sucht / 96. beginnt / 97. Haushalt / 98. Stromsteuer / 99. Mindestmaß（欧洲最低标准 0,1 Cent）/ 100. Kilowattstunden ✓
- P7（101–112）：101. leuchtet / 102. an / 103. Kerzen / 104. A（dunkel）/ 105. Adventskranz / 106. Weihnachtsmarkt / 107. Stromsteuer / 108. A / 109. soll / 110. würde / 111. `Es ist fraglich, ob RTL die Namen bestätigt.` / 112. B ✓
- P8（113–150）：113. A / 114. A / 115. A / 116. B / 117. A / 118. A / 119. A / 120. B（denkt … nach）/ 121. B / 122. B / 123. C / 124. B（四支）/ 125. A / 126. B / 127. B / 128. B / 129. A / 130. B / 131. B / 132. A / 133–136 成句 / 137–140 改写（含 139 主动句 `Der Staat senkt die Stromsteuer 2027 auf 0,1 Cent.`）/ 配对 141-b / 142-c / 143-d / 144-a / 145. A（zünde）/ 146. B（machst）/ 147. A（warte）/ 148. A（backe）/ 149. A（gehe）/ 150. 开放题 ✓

算术重算：66,80−63=3,80；3,80×12=45,60；316+260=576（54 未投票，与 Bundestag 官方 630 席一致）；555,94−31,40=524,54；3.500 kWh×1,95 Cent=68,25 € 净价，含 19% 增值税 ≈81,22 € ≈ 文中 “etwa 81 Euro”；1,95×1,19≈2,32 Cent ≈ 文中 “rund 2,3 Cent”；光明节烛数 1+…+8=36；13−2=11；20−13=7。

P7「本周金句」8 条与本期正文逐字核对：P1、P3×2、P2、P5、P4、P6×2，全部逐字一致（含 E1 新引句），页码标注（Seite 1/3/2/5/4/6）全部正确。

## 5. 日期-星期全量核实（`date -d`，Europe/Berlin，脚本 `scratch-de-ko-round3/weekday_check.py`）

- 全名星期+日期 **56 组，0 不符**。
- 缩写星期（Mo/Di/Mi/Do/Fr/Sa/So + 日期）**17 组，全部 OK**。
- 关键日期实测：2026-12-10 周四、12-18 周五、12-13 周日、12-12 周六、12-11 周五、12-08 周二、12-06 周日、12-04 周五、11-27 周五、12-02 周三、12-01 周二——与正文星期表述全部一致。
- Mustertext（L1157）内含 7 组星期-日期，全部与上述实测一致。

## 6. 事实逐项新鲜核实（2026-12-02 当日公开来源搜索，多源，未沿用旧报告结论）

- **联邦预算**：bundestag.de 官方通稿（经 vergabeblog/bexus 转引）——2026-11-27 周五 90 分钟终辩后通过，555,94 Mrd €，316:260，无弃权，54 未投票，比 2026 年多 31,4 Mrd（524,54→555,94）；560,92 为 Haushaltsausschuss Bereinigungssitzung（11 月 13 日）数字；Drucksache 21/9062 为 Beschlussempfehlung 文号（正文定性「不是 Regierungsentwurf、是旧数字」属实）。
- **联邦参议院/电税**：Bundesrat 下次全会 2026-12-18（周五）， Haushaltsbegleitgesetz（Drucksache 688/26）在列，ZfK 口径「spätestens am 18. Dezember」；电税 20,50→1 €/MWh（= 0,1 Cent/kWh，EU 最低标准），仅限 2027 年至 12-31，含税减负约 2,3 Cent；Zuckersteuer（2028 年 1 月 1 日起）、烈酒税 +20%、削减 Bundeszuschuss zur Rente 均已证实；「Zustimmung 不需要、仅可 Einspruch」与 round2 的 hib 核实一致。
- **Deutschlandticket**：66,80 €/月自 2027-01-01（原 63 €）；解约截止 2026-12-10；Bahn-Abo 须在 2026-11-30 前同意调价（15. Oktober 前签约者）；首次适用 Preisindex（Verkehrsministerkonferenz 2026 年春决议）。
- **手球欧锦赛女子**：F 组布拉迪斯拉发，德–瑞典 12-04 18:00、德–塞尔维亚 12-06 18:00、德–斯洛伐克 12-08 18:00；每组前二进卡托维兹主轮；决赛周末 12-18–20，决赛 12-20 18:00；队长 Antje Döll（dhb.de）。
- **飞镖世锦赛**：2026-12-11 至 2027-01-03，Alexandra Palace 首次用 Great Hall，每场 5,000+ 观众，卫冕 Luke Littler，九名德国人（创纪录），抽签 11-30（PDC Europe 已公布对阵；正文静默结转见 §2 疑似点 9）。
- **丛林营**：第 20 季 2027 年 1 月，18 集史上最长，RTL 未确认任何人选；Bild 点名 Michelle、Serkan Yavuz、Thomas Helmer（另有 Isabell Horn）；Serkan 于 11-22 否认——正文一律作未证实传闻处理，表述准确。
- **德甲**：MD11 后积分榜 Dortmund 24、Bayern 23、Freiburg 23、Leipzig 22、Leverkusen 22（DFB Datencenter 逐项一致）；MD13 全部 9 场对阵与开球时间逐场一致（HSV–Schalke 12-11 20:30；周六 15:30 四场、18:30 一场；周日 Mainz–Freiburg 15:30、Hoffenheim–Bayern 17:30、Bremen–Leverkusen 19:30；bundesliga.com UTC 换算 CET 一致）。
- **欧冠**：第 5 轮后 Dortmund 10、Bayern 8、Stuttgart 7、Leipzig 6（UEFA 表，11 月 25 日赛后）；第 6 轮 12-08 Bayern–Slavia、Man. United–Leipzig（21:00），12-09 Dortmund–Inter、Stuttgart–Lille。
- **Spotify Wrapped**：2021-12-01、2022-11-30、2023-11-29、2024-12-04、2025-12-03，全部是周三、全部在 11-29 至 12-04 之间；2026 尚未公布，多方预测为周三 12-02。正文「五届全在周三 11 月 29 日至 12 月 4 日之间、预测 12 月 2 日」逐字准确。
- **《Der Kater mit Hut》**：德国上映 2026-12-10（周四），动画片，Warner Bros.。
- **圣诞假期**：12-21 开学 5 州（Hamburg、Mecklenburg-Vorpommern、Saarland、Sachsen-Anhalt、Schleswig-Holstein），10 州 12-23，Bayern 12-24（KMK 校历）。
- **冬季两项**：Hochfilzen 12-04–06；Le Grand-Bornand 12-10–13，追逐赛周六 12-12（女子 12:15、男子 14:45），Massenstart 周日 12-13（女子 12:15、男子 14:45）——正文赛程「So 13.12. 12.15 Massenstart Frauen」与 Wochenplan「Sa 12.12. Verfolgung」均准确。
- **DFB-Pokal**：16 强赛 12-01–02 共 8 场；四分之一决赛 2027 年 2 月 2/3 日与 9/10 日。
- **光明节 2026**：12-04（日落）至 12-12，第一支烛 12-04 晚、第八支 12-11；Advent 主日 11-29、12-06、12-13、12-20；Lucia 12-13；「zwei Schabbatot」（12-05 与 12-12 两个周六）属实（Hebcal / chanuka.com）。
- **纽伦堡圣诞市场搜索量**：Ferienwohnungen.de（Google 搜索，2025 年 11–12 月）：Nürnberg 1.345、Aachen 1.257、Erfurt 1.236 每 1.000 居民，排名与数字逐项一致；正文 Achtung 段已注明仅为搜索兴趣、非访客数，与来源方法口径一致。
- **“Rund 60 Prozent … nutzen KI-Tools”**：Google Shopping Report 2026（Ipsos，n=4,095）“rund 60 %”；正文措辞与官方口径一致（注：该 60% 的调查期为 2025 购物季，属来源既有口径，非本版错误）。
- **iPhone 18 Pro**：2026 年 9 月 18 日已上市，可作 12 月礼物搜索热词。

## 7. 8 页逐页精读 + 8 卡目检

- P1–P8 均干净：无溢出、无遮挡、无裁切、无错图；6 幅图片与图说/出处一一对应（P1 纽伦堡圣诞市场、P3 银烛台、P4 头球、P5 1903 年降临节日历、P7 国会图书馆阅览室、P8 1905 年足球）。
- P5 框题「WRAPPED & DSCHUNGELCAMP」单行（23pt，fix4）；P6 图表 bars 标签（49/58/63/66,80 €）与数字框齐全；P7 工具箱「die Kerze = 양초」、金句 gloss「560,92는 결정이 아니에요.」在位；P8 答案区完整，含「91. A (날짜 확정)」与「150. offene Aufgabe」。
- 仅有的版式形态：P2「C LESEVERSTEHEN」栏头栏底、P3 词框跨栏续行——均为与核心相同的流排既有形态（见 §2 疑似点 3、4），非缺陷。

## 8. 韩语讲解层

- `.text.md` 汉字 0 个、韩文 2224 字；渲染 SVG（去掉非渲染 `<title>三色蛾</title>` 品牌标志后）汉字 0、韩文 2400；英文词（the/and/December/星期英文名等）0。
- freeze 新增 Latin 串中句状串逐条看过（清单 `scratch-de-ko-round3/added-latin-review.txt`）：仅 6 条，全部是 P7 工具箱德语例句 + 韩语释义（`Es steht noch aus. =`、`Meiner Meinung nach ... =`）或 P8 答案德语句被韩语注切分的片段，属设计如此，无德语/英语解释句残留。
- 德语正文冻结：纯德语长行（无韩文/无汉字）**全部逐字出现在核心**，德语正文、数字、事实、题干一字未动（脚本核查，`scripted-checks.log`）。
- ABSTRACT.txt：432 B，韩语单行，无 ASCII 双引号，正确写 5,559억 4천만 유로（€555.94bn 的正确换算）。

## 9. `.text.md` 与 print/web 逐项对照

- pdftotext 各 8 页，各 **48,476 B，逐字节相同** ✓（SOP 附则四口径通过）。
- PyMuPDF 位置排序比对：P1–P7 逐页相同；P8 差 4 字符，实为同一折行处空白符重排，去空白后逐字相同（非空白字符一致）——与 SYNC-LOG 注记一致。
- P8 最小字号：print 与 web 均为 **9.75pt** ✓（恰为下限，与核心同）。
- 附录 150 条键的首 token 全部在 print 文字层（flat 模式）中 ✓。
- Mustertext（P8 范文）实数 **100 词**（脚本分词计数），与标注 “MUSTERTEXT (100 Wörter)” 一致；与核心范文全文一致。

## 10. TO-FILL 9 项源码级计数复核（`.text.md` vs 核心）

| 串 | 本版 | 核心 | 结论 |
|---|---|---|---|
| stehen noch aus | 3 | 3 | ✓ 逐行对应 |
| erscheinen in VOL.8 | 6 | 6 | ✓ |
| voraussichtlich | 8 | 8 | ✓ |
| Auslosung | 0 | 0 | ✓（静默结转，见 §2 疑似点 9） |
| nach dem 11. Spieltag | 2 | 2 | ✓ |
| 12. Spieltag | 3 | 3 | ✓ |
| 11. Spieltag | 2 | 2 | ✓ |
| Donnerstag | 4 | 4 | ✓（fix1 三处 + 电影行） |
| Mittwoch | 8 | 8 | ✓（均为合法内容，如欧冠赛程） |
| bestätigt | 7 | 9 | 见 §2 疑似点 5（合法韩语翻译，无遗漏） |

## 11. 全部标准门禁独立重跑（日志在 `scratch-de-ko-round3/`）

- `freeze.py baseline`：**8/8 SVG byte-identical** ✓（`freeze-baseline-ko.log`）；8 个 SVG SHA 与 SYNC-LOG 逐个一致 ✓
- `freeze.py diff`（core vs 本版）：新增 CJK 2430、Latin 223；旧德语串 0 残留 ✓（与 SYNC-LOG 一致）
- `p8.py extract`：150/150；`p8.py compare`：**CLEAN**，missing=[]、extra=[]、keydiff=[] ✓
- `occlusion_audit.py`：自检 OK（6 类 planted 全触发，干净对照静默），**0 flags** ✓
- `boxtitle_check.py`：**0 DEFECT**，0 OBSERVE（43 titles, 427 body lines）✓
- `tools/spill_sweep.py`：**0 SPILL**，106 OBSERVE ✓
- `sweep_text_overflow_de.py`：**0 flags** ✓
- 冻结裁决 `adjudicate_de_c.py`：工具 FAIL（rc=1），人工 PASS（见 §2 疑似点 6）。注：门禁 runner 是 round2 的 `run_gates_C.py` / `run_pdf_gates_C.py` 复制并改路径后的版本（仅跑 ko），另复制 `adjudicate_de_c.py`、`sweep_text_overflow_de.py`、`furniture.py`、`tables_ko.py` 到本轮 scratch。
- print/web 文字层：pdftotext 各 48,476 B 逐字节相同；P8 最小字号 9.75pt（print/web 均为）✓（`pdf-gates-round3.log`）

## 12. 已知不阻定稿项（任务书列明，本轮复核）

1. **核心 ABSTRACT 10 倍错**（填数轮修）：本版 ABSTRACT 换算正确（5,559억 4천만 유로），核心侧问题与本版无关。
2. **T-1/T-2 模板项**：不阻定稿。
3. **手球句尾措辞**：本版 L429 已与核心逐字一致（“… — die Ergebnisse erscheinen in VOL.8”）；L515 脚注 “… stehen noch aus — sie erscheinen in VOL.8” 与核心 L511 逐字一致；TO-FILL 计数「stehen noch aus」3 vs 3、「erscheinen in VOL.8」6 vs 6 全部对应。**本版已无残留差异，填数轮无需再修**。

## 13. 结论

**定稿（填数前）。问题 0 项。** 同步项五层全部在位、旧串 0 残留；150 题逐题重推全对、附录键与核心逐键相同；星期-日期 56 全名 + 17 缩写 0 不符；事实逐项当日多源新鲜核实无误；8 页目检干净；韩语层无德语/英语残留；范文 100 词与核心一致；TO-FILL 计数与核心对应；全部机械门禁独立重跑绿灯（冻结裁决工具 FAIL、人工 PASS，原因见 §2）。
