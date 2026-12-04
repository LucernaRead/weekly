# 独立校对报告 · 第 2 轮 — 2026-W50 Deutsch × Português (2026-w50-de-pt)

- 刊期：2026-12-07–2026-12-13 · VOL.7 · 8 版 · 150 题
- 校对员：独立校对员（第 2 轮），2026-12-02（UTC 02:05–03:30）
- 核验对象：`production/2026-w50/2026-w50-de-pt/` 渲染成品（de-sync-B 同步后产物；三产物 SHA 与任务给定值逐字节一致，见 §4；SVG 8 份哈希与 KIT §5 逐一相符；核对的是当前已渲染成品，非旧版）
- 依据：SOP 全文（`SOP.md`，本地版 commit 1462daca）；核心第 7 轮报告 `production/2026-w50/core-de/proofread-round7.md`、各语版 round1/round2 报告仅作对照线索，不作证据——本轮全部结论均为独立实测
- Scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-pt-round2b/`（freeze/p8/occlusion/edge/text-layer 日志与 JSON 均存于此）
- 上一任 round2 员无报告落盘；上一轮 round1（重派）报告已读，本轮从头完整重做，不抄其结论（其 O-2 有一处误引，见问题 G-3）
- 本轮未改任何版文件、未重渲染、未跑 insert.py、未 commit、未 push、未发 Discord、未跑 lint --write、未手改 index.json、未取渲染锁、未直接 import content*.py

## 结论：未定稿

**版级问题 3 项（均为 P7 葡萄牙语讲解层），另已知分歧 1 项（P4 手球句，见 §2 末）待协调员裁决。**

本轮从头全量重校：全文逐版精读 + 150 题答案逐题重推 + 全部日期星期逐项核验 + 关键事实逐项新鲜复核（含 Wrapped 口径独立外核）+ 8 张卡面逐版目检 + 机械门禁独立重跑 + freeze-diff 全量分类 + 讲解层残留扫描。除下述 3 项外，零问题。但 3 项均为真实印在成品上的讲解层缺陷，按 SOP §8.4，修复（译 gloss/诊所点评、改工具箱措辞）+ 整期重渲染后须从头再做一轮全量校对，方可定稿。

---

## §1 问题清单（3 项，阻塞定稿）

### G-1 — P7「Sätze der Woche」8 条 gloss 全是德语原文，未译成葡语

- **位置**：P7 下半部「SÄTZE DER WOCHE」，`content7.py:114-123`（`phrases` 列表第二元），已印在 `svg/p7-sprache.svg` 与 `cards/p7-sprache.png` 上（灰色 19pt sans，每句引文下方一行）。
- **原文（8 条全数）**：
  1. „Der Sonntag, an dem die dritte Kerze brennt."
  2. „Advent, Chanukka und Lucia feiern Licht."
  3. „Advent heißt: Jemand kommt."
  4. „Das Ticket wird teurer: 66,80 Euro statt 63 Euro."
  5. „Wrapped ist persönlich — und trotzdem teilen es alle."
  6. „Nur die besten zwei Teams kommen weiter."
  7. „560,92 ist nicht der Beschluss."
  8. „Politik und Märkte — der Dezember kann beides."
- **证据**：
  - 与 core-de `content7.py:114-123` 第二元逐字相同——fan-out 未动这 8 条；freeze-diff 中 P7 的 removed/added 串里完全没有它们（残留对 diff 不可见，见 §4）。
  - 同版内不一致：本节标题已是葡语「À letra, dos artigos deste número — com a página indicada」；同一页的工具箱、Nota、题干说明、答案简析全部是葡语；唯独这 8 条释义是德语。葡语 A2 读者读不懂德语释义，gloss 的释义功能失效。
  - 同周先例：W50 de-fr/en/es/it/ko/zh-cn/zh-tw 七版均已译成读者语（fr：« Le dimanche où brûle la troisième bougie. »等；en/es/it/ko/zh-cn/zh-tw 同）；W49 de-pt 同位置也是葡语（« São Nicolau vem na noite de 5 para 6 de dezembro. »等）。未译的只有 B 组四版 de-pt/nl/ru/ja（四版 `content7.py` 第二元与核心逐字相同）。
  - de-fr round2 已定稿，其报告明言标准：P7 工具箱/诊所点评逐条扫描、「无德语讲解残留」是零问题结论的一部分；且 fr 版 gloss「法语 gloss 全为法语」被逐条核过。本版同一标准下有 8 处残留。
  - 源码槽位本身即读者语槽：循环变量名为 `zh`（`for i, (q, zh, tag) in enumerate(phrases)`），渲染为灰色 sans 讲解层样式——与 Nota 释义同一定位，不是核心正文。
- **定性**：讲解层未翻译（版级，B 组 fan-out 系统性遗漏；核心 P7 引句本身逐字正确，不在此项内）。
- **修复指向**：8 条 gloss 译成葡语（可参照 W49 de-pt 与 W50 de-fr/en/es/it 的译法口径），重渲染后复核。

### G-2 — P7「FEHLERKLINIK」4 条诊所点评全是德语原文，未译成葡语

- **位置**：P7 下部「FEHLERKLINIK」，`content7.py` clinic 列表第三元，已印在 SVG 与 P7 卡上（灰色 19pt sans，每组 RICHTIG 句下方）。
- **原文（4 条全数）**：
  1. „Das Verb steht an zweiter Stelle — auch wenn das Subjekt nicht am Satzanfang steht."
  2. „sinken (intransitiv) — senken (transitiv): Der Preis sinkt. Der Staat senkt den Preis."
  3. „Der Advent ist maskulin, nicht neutrum. Aber: das Adventswochenende."
  4. „die Steuer (Singular) — die Steuern (Plural): Einzahl und Mehrzahl nicht mischen."
- **证据**：与 G-1 同型同源——与 core-de 逐字相同，freeze-diff 中无踪迹；de-fr/en/es/it/ko/zh-cn/zh-tw 七版均已译成读者语（如 fr：« Le verbe est en deuxième position — même quand le sujet n'est pas en début de phrase. »）；de-fr round2 报告明确把「诊所点评」列入讲解层逐条扫描范围并要求零德语残留；本版诊所小标题已是葡语「Quatro erros frequentes — corrija primeiro, depois compare」，点评却是德语，前后不一致。诊所的 FALSCH/RICHTIG 例句本身是德语教学内容（核心层，不动）；点评是讲解层，应译。
- **定性**：讲解层未翻译（版级，与 G-1 同一 B 组遗漏，单列一项因修复位置与内容各自独立）。
- **修复指向**：4 条点评译成葡语（参照 de-fr/en/es/it 的译法），重渲染后复核。

### G-3 — P7 工具箱「die Kerze = uma luz de cera」不是葡语惯用译法

- **位置**：P7 右侧「DER WERKZEUGKASTEN」框第二行，`content7.py` tb 列表，已印在 SVG 与 P7 卡上。
- **原文**：`die Kerze = uma luz de cera`
- **证据**：
  - 葡语里「蜡烛」是 **uma vela**（如本版 P1 词表「Kerze anmachen = acender a vela」、工具箱下一行「anzünden = acender uma vela」）；「uma luz de cera」（一盏蜡做的灯）不是惯用说法，是核心德语 gloss „ein Licht aus Wachs" 的字面直译，不是葡语对应词。
  - 同版内前后不一致：同一框内「anzünden = acender uma vela」用 vela，唯独此处用 luz de cera；读者学不到葡语对应词。
  - 同类项已有两次裁定先例：de-fr 版完全相同的 gloss（« une lumière en cire »）在 fr round1 被列为 F3，sync-A 已修为 « la bougie »；de-it 版同一缺陷（« una luce di cera »）在 it round2 是**唯一阻塞项**，结论未定稿。本版是第三个同型残留。
  - **纠正 round1 的 O-2**：round1（重派）§5 O-2 称本版该条为「uma vela de cera」并判「不构成错误」——误引。本轮在 `content7.py`、`.text.md`、SVG 文本层、P7 卡四重实测均为 **„uma luz de cera"**，与 it/fr 的缺陷原文同构。
- **定性**：讲解层翻译错误（版级；轻微但按 fr/it 两版先例阻塞定稿）。
- **修复指向**：改为 `die Kerze = uma vela (de cera)`，重渲染后复核。

---

## §2 已裁决的已知项（不计入问题清单，但须逐项写明裁决）

### de-sync-B 全部修复已逐项落地（fix1–fix4，实测在位）

- **fix1**：P2 三处 „Donnerstag, dem 10. Dezember" 均在位——正文（text.md L187）、「DAS DEUTSCHLANDTICKET」框「Kündigen bis Donnerstag, 10. Dezember!」（L205）、RECHNEN 框 Achtung 句（L245）；SVG、双 PDF 文本层、P2 卡四重确认；`date -d 2026-12-10`（Europe/Berlin）= Donnerstag ✓；P3 „Kino der Woche" 的 Donnerstag 写法与之自洽；全文 „Mittwoch" 8 处均为正确星期三（9.12.、2.12. 各处，见 §3）。
- **fix2 E1**：P6 正文 „Die Zahl 560,92 Milliarden Euro ist nicht der Regierungsentwurf — sie stand in der Beschlussempfehlung des Haushaltsausschusses (Drucksache 21/9062). Beschlossen wurden 555,94 Milliarden Euro." ✓；P7 引句 „Wer 560,92 zitiert, zitiert einen alten Stand." + gloss „560,92 ist nicht der Beschluss." ✓。**E2**：P4 „Das Achtelfinale wird am 1. und 2. Dezember gespielt" ✓。**E3**：P6 „Der Bundesrat befasst sich am Freitag, dem 18. Dezember, mit dem Begleitgesetz — seine Zustimmung ist nicht nötig, er kann nur Einspruch einlegen." ✓；Q91 键 A（„Der Termin steht fest."）✓（18.12.2026 = Freitag，`date -d` 实测）。**E4**：P5 词表与 Q75 答案注均为 „der Pfeil — o dardo" ✓（round1 的 O-1 所述旧译 „lançamento de dardos" 已随 E4 消除，不再适用）。
- **fix3**：手球句 „spielt" 时态 ✓。**fix4**：P5 boxtitle 字号 ✓。P1 桥接 „Kerze anmachen = " 词头已加 ✓。

### F-2 Wrapped 口径（de-nl round1）——本轮裁决：指控不成立，正文正确

- **指控原文**（de-nl round1 F-2）：P5 „Gezählt wird vom 1. Januar bis etwa Mitte November." 与公开报道不符，称各年 cutoff 为 „around October 31"，主张改为 „bis etwa Ende Oktober" 或 „bis in den Herbst"；连带 Q66（键 B „Mitte November"）、Q80（Richtig）。
- **本轮独立外核（2026-12-02 新鲜检索）**：指控所据为旧口径。Spotify 官方 2025 年方法说明（2025-12-05，Newsroom 方法帖）原文：„Wrapped captures your listening from January 1 until mid November."；美联社 2025-12-03：„Spotify collects listening data from Jan. 1 through around mid-November."；TechRadar：Spotify 已确认数据收集 „starts on January 1 and goes up until November"；Official Charts：10 月 31 日 „is not necessarily the cutoff"；多家 2026 年指南一致称 October 31 为旧谣言（„It is not October 31"）。持 10 月 31 日说的仅剩 Capital FM（约 295 天前）等 2025 年 12 月官方披露之前的旧文。
- **结论**：„bis etwa Mitte November" 正确，Q66 键 B 与 Q80 Richtig 成立，**不构成问题**。nl 版 F-2 的证据链（wheniswrapped/jamwise 历史表）早于 Spotify 2025 年 12 月的官方披露，已过时；核心第 7 轮与 de-fr round1 的「中旬正确」结论得到证实。
- **新鲜度补充**：截至 2026-12-01 的报道，Spotify 仍未公布 2026 版日期；12 月 2 日（星期三）为按五年规律的预测，11 月 30 日 Spotify 仅发 teaser（„You listened. Now own it. 2026 Wrapped drops soon."）。本版全期把 12 月 2 日标注为预测（„ausdrücklich eine Prognose, keine Bestätigung"、事实框、周计划「Prognose: 2. Dezember」、P8 完形与 MUSTER 均带 „voraussichtlich")，写法诚实；即使 Wrapped 于今日（12 月 2 日）上线，正文「截至发稿未公布 + 预测 12 月 2 日」仍为真，无需更正。

### de ABSTRACT「555.94 亿欧元」10 倍错——不在本版，本版不阻定稿

- **实测**：core-de `ABSTRACT.txt` 仍为「2027 年联邦预算 555.94 亿欧元」（555.94 亿 = 55.594 billion，确为 10 倍错，应为 5559.4 亿）；但**本版** `ABSTRACT.txt` 为葡语「orçamento federal de 2027 de 555,94 mil milhões de euros」——„mil milhões" 即 billion，555.94 billion，**正确**。本版正文 L1151 与 P1/P6 各处亦均为 „555,94 Milliarden Euro"，正确。
- **裁决**：该错属核心填数轮事项（核心第 7 轮 §6 已裁决由填数轮统一修为 5559.4 亿），与本版无关；本版摘要无此错，**不列为问题、不阻本版定稿**。

### 继承模板偏差 T-1 / T-2——实测未变、未恶化，不阻定稿

- **T-1**：P8 完形/对话段 14.625pt、选项行 13.875pt，低于 §1.1 的 15.4pt 让步值。本轮 PyMuPDF 重测双 PDF：P8 字号含 14.62pt 与 13.88pt，题干 15.38pt，答案最小 9.75pt——与核心第 7 轮实测一致，未变；P8 卡目视清晰可读、无拥挤、无溢出。
- **T-2**：P1 头条首段无首字下沉（卡面目视：„Am Sonntag, dem 13. Dezember, ist der dritte Advent." 首字与正文同大），与核心第 7 轮一致，未变。
- 两项均为核心第 7 轮 §6 已登记的模板偏差，交协调员统一处理；本次定稿与否不由它们决定。

### P4 手球句分歧（KIT §7 已披露）——待协调员裁决，本轮不自行定性为版级问题

- **现状**：本版 P4 正文为 „… gegen Serbien (18 Uhr) — die Ergebnisse stehen noch aus."，而核心为 „… — die Ergebnisse erscheinen in VOL.8."。freeze-diff 实测：全版唯一一处德语正文改动（removed „die Ergebnisse erscheinen in VOL.8." ↔ added „die Ergebnisse stehen noch aus. Die"，其余 removed/added 均为葡语讲解层/家具或断行重排碎片，见 §4）。
- **评估**：句义本身真实、诚实（结果确实待定），且 VOL.8 指向在同一篇文章内另有两处保留（„Die Ergebnisse des 12. Spieltags … stehen noch aus — sie erscheinen in VOL.8." 与赛程表脚注）；读者不损失信息。但形式上是 fan-out 改动已冻结的德语正文，须由协调员/核心编辑裁决是否接受或同步回核心句式，本轮不代裁。**无论该项裁决如何，§1 的 3 项仍阻塞定稿。**

---

## §3 本轮全量校对核实通过清单（逐项实测，非复述 KIT/核心轮次）

### 编号与答案（150 题逐题重推）
- 编号连续 1–150，无缺号、无重号；正文 P8 体 113–149 齐全，150 为开放写作题（题干无数字编号，答案附录有 „150. offene Aufgabe"）；答案附录 1–150 齐全；`p8.py compare` CLEAN（见 §4）。
- 150 条答案键逐条对题面/原文/图表验算，全部正确。要点：Q16 63+3,80=66,80 ✓；Q17 3,80×12=45,60 ✓；Q18 13.12.−2 天=11.12. ✓；Q19 7 天 ✓；Q20 Aachen 1.257 ✓；Q25–Q28 配对（b/d/a/c）✓；Q39 36+Schamasch ✓；Q42 10.12. ✓；Q47–Q51（B/C/B/A/C）✓；Q52–Q55 配对（b/d/a/c）✓；Q56–Q59 比较级（mehr 24>23、später 17:30>15:30、früher Darts 早于 Topspiel、mehr 10>8）✓；Q60–Q64 赛程时刻 ✓；Q65–Q69（A/B/B/B/B）✓；Q70–Q75 词表 ✓；Q76–Q79 sollen 句 ✓；Q80–Q82（Richtig/Falsch/Richtig）✓；Q83–Q88 图表读数（49→58 差 9、58→63 差 5、63→66,80 差 3,80）✓；Q89–Q92（A/B/B/C）✓；Q93–Q96 变位（wurde/ob/sucht/beginnt）✓；Q97–Q100（Haushalt/Stromsteuer/Mindestmaß/Kilowattstunden）✓；Q101–Q112 ✓；Q113–Q120 完形人称（zündet an/endet/backt/schaut/beginnt/spielt/wird/denkt nach）✓；Q121–Q128 ✓；Q129–Q132 ✓；Q133–Q140 造句/改写 ✓；Q141–Q144 配对（b/c/d/a）✓；Q145–Q149 对话人称（zünde/machst/warte/backe/gehe）✓；Q150 开放题 ✓。
- MUSTER 重数：空白切分 **100 词**，与 „Texto modelo (100 palavras)" 标注一致 ✓。
- P7 引句 8/8 逐字出自本期正文（text.md 内各出现 2 次：正文 1 次 + P7 1 次）；页码标注（Seite 1/3/3/2/5/4/6/6）与级别标注全部正确 ✓（引句本身无问题；有问题的是其下 gloss，见 G-1）。
- 错误诊所 4 条的 FALSCH/RICHTIG 句对全部正确 ✓（有问题的是其下点评语言，见 G-2）。

### 日期与星期（`date -d`，Europe/Berlin 实测；全部「星期 + 日期」配对逐项核对）
- **全部正确**：Mo 07.12. / Di 08.12. / Mi 09.12. / Do 10.12. / Fr 11.12. / Sa 12.12. / So 13.12.2026；Fr 27.11.（预算表决）✓；So 29.11. 第一主日 ✓；So 06.12. 第二主日 ✓；So 20.12. 第四主日 ✓；Fr 04.12. Chanukka 开始 ✓；Sa 12.12. 结束 ✓；Fr 11.12. 第八支蜡烛 ✓；Mi 02.12. Wrapped 预测日 ✓；Mo 30.11. 同意截止 ✓；Mo 21.12. 假期开始（首批五州）✓；So 13.12. 第三主日 + Luciafest ✓；Fr 18.12. 联邦参议院 ✓；Do 24.12. 平安夜 ✓；Fr 2027-01-01 票价生效日 ✓；周计划 Mo–So 七行缩写全部正确 ✓；P8 对话 „Am Mittwoch, dem 2. Dezember" ✓；„Am Freitag, dem 27. November" ✓。
- P2 „13.12. 到平安夜还有 11 天" ✓；5+10+1=16 州 ✓；„13. Dezember + 7 Tage = 20. Dezember" ✓。

### 事实（本轮独立新鲜复核；核心第 7 轮已验过的逐项复核，不只引用）
- **预算**：Fr 27.11.2026、90 分钟终辩、555,94 Mrd. €、316:260、无弃权 ✓；+31,40 Mrd.（vs 2026）✓；560,92 为 Haushaltsausschuss Beschlussempfehlung（Drucksache 21/9062），正文已明确定性 ✓。
- **电力税**：20,50 € → 1 €/MWh、住户 2,05 → 0,1 ct/kWh、含增值税约 2,3 ct 减负、仅至 31.12.2027、Steuermindereinnahmen 4,98 Mrd. €、糖税/烈酒 +20%/养老补贴削减——与正文一致；3.500 kWh ≈ 81 €/年验算（3.500 × 2,32 ct = 81,20）✓。Q99 „europäische Mindestmaß 0,1 Cent"：1 €/MWh = 0,1 ct/kWh 确为 EU 最低税率 ✓。
- **Deutschlandticket**：66,80 € 自 1.1.2027、63 → 66,80（+3,80/月、+45,60/年）、图表 49/58/63/66,80 四档 ✓；30.11. 同意截止与 31.12. 解约（仅 15.10. 前购票者适用）✓。
- **德甲**：MD11 后积分榜 Dortmund 24、Bayern 23、Freiburg 23、Leipzig 22、Leverkusen 22 ✓；MD13 九场赛程与时刻逐场相符 ✓。
- **欧冠**：MD5 后 Dortmund 10、Bayern 8、Stuttgart 7、Leipzig 6 ✓；MD6 对阵（Di 8.12. Bayern–Slavia、Man. United–Leipzig；Mi 9.12. Dortmund–Inter、Stuttgart–Lille）✓。
- **手球**：EM 3.–20.12.、五国合办、德国 F 组布拉迪斯拉发、对瑞典 Fr 4.12. 18:00、对塞尔维亚 So 6.12. 18:00、对斯洛伐克 Di 8.12. 18:00、前二进卡托维兹主轮、半决赛 18.12.、决赛 20.12.、队长 Antje Döll——与正文逐项相符 ✓。
- **飞镖**：11.12.2026–3.1.2027、Alexandra Palace、首次改用 Great Hall、「über 5.000 Fans pro Session」、卫冕冠军 Littler、首次至少九名德国选手、揭幕 11.12. 20:00（MEZ）——与正文逐项相符 ✓（抽签 30.11. 已确认恰为九名，正文 „mindestens neun" 仍成立）。
- **光明节**：5787 年始于 Fr 4.12. 日落、止于 Sa 12.12. 夜幕、第八支蜡烛 Fr 11.12.、一年两安息日、36 支蜡烛 + Schamasch ✓。
- **圣诞假期**：5 州 21.12.、10 州 23.12.、Bayern 24.12. ✓；Q14 加 `zuerst` 后键唯一 ✓。
- **电影**：„Der Kater mit Hut" 德国公映 Do 10.12.2026、动画片 ✓。
- **丛林营**：20. Staffel、2027 年 1 月、首次 18 集、RTL 未确认任何一名选手、Bild 三名（Michelle、Serkan Yavuz、Thomas Helmer）仅作 „soll" 谣言 ✓；Q67 干扰项 C „20" 为季号，教学上成立。
- **Spotify Wrapped**：全期标注为预测 ✓；「五个版本自 2021 起均为 11.29–12.04 之间的星期三」正确（2021: 1.12.、2022: 30.11.、2023: 29.11.、2024: 4.12.、2025: 3.12.，皆星期三）✓；「Gezählt wird vom 1. Januar bis etwa Mitte November」经本轮外核正确（见 §2 F-2 裁决）✓。
- **圣诞市场排名**：Nürnberg 1.345、Aachen 1.257、Erfurt 1.236（每千居民搜索量），正文与事实框两次标注 „Suchinteresse aus 2025, keine Besucherzahlen" ✓。
- **礼物搜索**：PlayStation 5、Nintendo Switch 2（2025 年 6 月上市）✓；iPhone 18 Pro 于 2026 年 9 月 18 日上市（Apple 9 月 9 日发布），12 月为在售新品 ✓。
- **冬季两项**：Le Grand-Bornand 10.–13.12.、首个 Massenstart So 13.12. 12:15（女子）、Sa 12.12. Verfolgung ✓；Hochfilzen 4.–6.12. ✓。
- **TO-FILL 9 项均诚实占位、无预写**：MD12 结果、杯赛 16 强结果、手球结果、Wrapped（全期标注预测）、飞镖抽签（正文未提）、Hochfilzen 结果、联邦参议院结果（日期已定 18.12.，结果待 VOL.8）、真实读者来信、MD12 后积分榜（表格明确标注 „nach dem 11. Spieltag"）✓；字面「TO-FILL」在 .text.md 与双 PDF 文本中均为 0 处 ✓。
- **不碰国际政治**：全期为德国国内政治（预算、电力税——红线允许的目标国国内政治）、文化、体育、青年生活；无战争、地缘、外交内容 ✓。
- **VOL.8 预告**：So 20.12. 第四主日 ✓、手球决赛 So 20.12. ✓、假期 Mo 21.12. ✓。

### 讲解层（葡语）对照——除 §1 三项外全部通过
- 全部 Nota/词表/题干说明/答案简析均为葡语原生撰写；注释的德语词均真实出现在正文里（抽查 30 余词：Adventskranz、Haushalt、Stromsteuer、Abo、kündigen、zustimmen、Suchanfrage、Preisindex、Ankunft、Wiedereinweihung、Schamasch、Lichtträgerin、Prolog、Vorrunde、Hauptrunde、Massenstart、Titelverteidiger、Jahresrückblick、voraussichtlich、Prognose、Gerücht、Session、Beschluss、Begleitgesetz、befristet、Steuermindereinnahmen、Bundeszuschuss、Kerze、anzünden、sollen——全文均有出现）。
- 葡语拼写/语法逐项读过：无错。„SEMANAL ALEMÃO VOL.7"、„SEMANÁRIO ALEMÃO"、„EXPLICAÇÕES EM PORTUGUÊS"、„Ver página 3"、„Ver páginas 3 e 7"、„Respostas na página 8"、„Completa/Calcula/Escolhe/Decide/Associa/Ordena/Reescreve" 各题干指令、„À letra, dos artigos deste número"、„Quatro erros frequentes"、„Todas as respostas com notas (pp. 1–8)"、„Texto modelo (100 palavras)" 均正确。P1 横幅 „TERCEIRO DOMINGO DO ADVENTO E TRÊS FESTAS DE LUZ" 为习惯葡语（无 de-fr round1 F2 类直译问题）。
- 德语正文与核心逐行比对（freeze-diff 全量分类，见 §4）：除 §2 末 P4 手球句一处外，德语正文零差异；其余差异全部是讲解层葡语翻译、家具葡语化、答案简析葡语化——fan-out 应有之变。
- ABSTRACT.txt：单行葡语、无 ASCII 双引号，含刊名、目标语、A2–B2、150 道、真实主题（第三主日/光明节/圣露西节、555,94 mil milhões、电力税、66,80 欧元、手球、Wrapped、丛林营），事实与正文一致 ✓。

### 目录与跨版引用
- P1 目录（S.2–S.8 标题与级别）与各版实际内容一致；„Ver página 3"（P1→P3）✓；„Ver páginas 3 e 7"（本周词）✓；各版 „Respostas na página 8" ✓；P1 „（Seite 6)"、P4 赛程表自指、P7 „mehr dazu auf Seite 7" 自指正确 ✓；页脚 „Página N de 8" 8 版齐全；VOL.7 各处一致（刊头、版眉、页脚、目录）✓。

### 图片与出处
- 6 张图逐张核对：P1 christmarkt.jpg（PD，19 世纪版画）✓、P3 chanukkia.jpg（Pietro Borrani, Turin um 1830，CC0，Met 馆藏）✓、P4 kopfball.jpg（DVIDS，2010，PD；图注未谎称是德甲画面）✓、P5 christkind.jpg（Kepler 1903，PD）✓、P7 lesesaal.jpg（Highsmith，PD）✓、P8 fussball1905.jpg（1905 瑞士–法国，PD）✓；每图均有德语图说 + 小字出处 ✓。

### 版式（8 版逐版看图，cards/ 全页）
- 无溢出、无重叠、无压页脚、无细线穿字；P1 图注与出处行干净；P2 Q14 换行整齐、RECHNEN 框 3 行清晰；P4 赛程表 11 行清晰；P6 图表四档 49/58/63/66,80 与柱长成比例；P8 答案区 150 条全部可读、无截断 ✓。
- P7 卡面：版式本身干净，但 G-1/G-2/G-3 三项内容缺陷在卡上直接可见（德语 gloss、德语诊所点评、「uma luz de cera」）。
- P1「FRAGEN DER WOCHE」每问下方的绿色粗横条——目视与几何审计均未发现遮挡文字，判定为装饰条，非问题（与核心第 1/2/3/5/6/7 轮同结论）。

---

## §4 机械门禁实测结果（本轮独立重跑，非复述 KIT）

| 门禁 | 命令（tools/venv/bin/python） | 实测结果 |
|---|---|---|
| 产物哈希 | `sha256sum` 三件 | **与任务给定值逐字节一致**：print 14,194,207 B `185a0489723d890593d3da259f6cf919e19f395d1233f25480156ae325ca2184`、web 1,680,024 B `9eff7ca106dbcda705d96942a8285b993aadf5c48b4015927a7d5843ea57f50b`、text 45,772 B `9fc2e1d6b2d007b7e7f03de674d0622b83c453f7e2fa871a3d77039938fd0859`（1,185 行）；SVG 8 份哈希与 KIT §5 逐一相符 |
| freeze baseline | `freeze.py baseline --build …/2026-w50-de-pt --core-svg …/svg` | **rc=0，8/8 SVG 字节一致**；构建副本未改动出厂 SVG |
| freeze diff | `freeze.py diff --core-svg …/core-de/svg --edition-svg …/svg` | **rc=0**：新增 CJK 4 字，全部为 U+3000 表意空格（P1 1 + P8 3）；新增 Latin 串 288（与 KIT §6 一致；round1 记 291 为同步前旧版数值）。全量分类见下 |
| p8 compare | `p8.py compare --core-dir …/core-de --edition-dir …/2026-w50-de-pt --target de --total 150` | **CLEAN**：core 150 noted / edition 150 noted，missing=[]、extra_count=0、uncertain=[]、keydiff=[] |
| occlusion audit | `occlusion_audit.py …/2026-w50-de-pt/svg`（含自检） | **0 flags**；自检 OK（6 类 planted 标记 BOXTITLE/COVER/EDGE/FOOTER/LINEX/TEXTX 全部触发，干净对照静默） |
| print/web 文字层 | `pdftotext`（默认模式） | 均为 **46,777 字节、逐字节一致**（`cmp` 干净）；两 PDF 均为 8 页、1462.5 × 2025 pt |
| P8 最小字号 | PyMuPDF 逐 span 实测 | print 与 web 版 P7 以前最小 11.62pt；P8 最小均为 **9.75pt**（恰为 §1.1 下限 9.75pt，不低于下限）；P8 含 14.62pt（完形/对话段）与 13.88pt（选项行），即 T-1 |
| 150 题 | p8 compare + 全文精读 + 编号脚本 | 150/150，编号连续，无缺重；150 条答案键逐条验算（见 §3） |

### freeze-diff 全量分类（本轮逐串核对，`freeze-diff.json`）
- **新增 Latin 串 288 条**：全部为葡语讲解层/家具（Nota 释义、题干指令、答案简析、版眉页脚、横幅），或德语词头 + 葡语释义的词表条目（如 „der Pfeil — o dardo"）；无新增德语正文。
- **删除 Latin 串**：全部为家具（„DEUTSCHE WOCHENZEITUNG VOL.7"、„ERKLÄRUNGEN AUF DEUTSCH"、„Seite N von 8"、„TEXT AUF DEUTSCH"）、德语题干说明、德语 Nota 释义、德语答案简析——均有葡语对应译文；另有 P7 工具箱德语 gloss 与 P7 德语小标题（均已译成葡语）；其余为断行重排碎片。
- **唯一德语正文改动**：P4 手球句（removed „die Ergebnisse erscheinen in VOL.8." ↔ added „die Ergebnisse stehen noch aus. Die"；另 „Die besten zwei Teams jeder Gruppe" ↔ „besten zwei Teams jeder Gruppe" 为同句断行重排，非内容改动）。见 §2 末。
- **残留扫描**：P7 的 8 条 gloss 与 4 条诊所点评在 removed/added 两边均无踪迹——因与核心逐字相同，diff 看不见；本轮以源码对照 + SVG 文本层 + 卡面三重确认其德语残留状态（即 G-1、G-2）。其余讲解层逐串扫描，无德语残留。

补充记录：
- 本轮未渲染 PDF、未取渲染锁、未修源码、未 commit、未 push、未发 Discord、未跑 lint --write、未手改 index.json；未直接 import content*.py；临时目录一律用 workspace 下 scratch，未用 /tmp。

---

## §5 观察项（非问题，不计入，不阻塞；供协调员知悉）

- O-1：P4 赛程表（DER SPIELPLAN，12 月 6–13 日窗口）未列瑞典一场（Fr 4.12. 18:00，德国–瑞典），而同表列了塞尔维亚（So 6.12.）与斯洛伐克（Di 8.12.）。该场次在正文（„Deutschland spielt am Freitag, dem 4. Dezember, gegen Schweden"）与表脚注（„Handball-EM (Schweden, Serbien)"）中均有披露，读者不损失信息；与 de-ja round1 M1 同类，属次要不一致。是否补列由协调员/核心编辑定。
- O-2：Q99 所考 „Mindestmaß" 一词仅见于词表与答案附录，正文未引入（与 de-ja round1 M2 同类）。习题本身可由词表排除法解出（4 词 4 空一一对应），事实本身正确（0,1 ct 确为 EU 最低税率），不构成缺陷；是否在正文补一句由核心编辑定。
- O-3：round1（重派）§5 O-1 已过时——其所述 P5 „der Pfeil — lançamento de dardos" 为 E4 修复前状态；现版已为 „der Pfeil — o dardo"（见 §2 fix2 E4）。round1 §5 O-2 误引已由 G-3 纠正。

---

## §6 下一步（给协调员）

1. 本轮结论：**未定稿**——阻塞项为 §1 的 3 项 P7 讲解层问题（G-1 gloss 8 条、G-2 诊所点评 4 条、G-3 工具箱 „uma luz de cera"），均为版级、可修。
2. 修复指向：本版 `content7.py`——`phrases` 8 条第二元译成葡语；clinic 4 条点评译成葡语；tb 列表 „die Kerze = uma luz de cera" 改为 „die Kerze = uma vela (de cera)"。另请协调员裁决 §2 末 P4 手球句分歧（接受现句或同步回核心句式）与 §5 O-1/O-2 两项次要观察。
3. 按 SOP §8.4，修复重渲染后须**从头再做一轮全量校对**，一整轮零问题方可定稿。本校对员不执行修复与重渲染。
4. 注意：G-1/G-2 为 B 组四版（de-pt/nl/ru/ja）共有的 fan-out 遗漏——de-nl/ru/ja 的同位置同样未译，协调员宜同步检查该三版是否同修；de-fr/en/es/it/ko/zh-cn/zh-tw 七版已译，无此问题。
