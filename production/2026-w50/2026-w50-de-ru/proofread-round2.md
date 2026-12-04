# 独立校对报告 · 第 2 轮 — 2026-W50 德语 × 俄语版 (VOL.7)

- 刊期：2026-12-07–2026-12-13 · VOL.7 · 8 版 · 150 题
- 校对员：独立校对员（第 2 轮），2026-12-02（UTC 约 02:05–03:30）
- 核验对象：`production/2026-w50/2026-w50-de-ru/` 同步后产物（print PDF `Die-Lucerna-VOL7-de-ru.pdf` 14,342,127 B、SHA-256 `f0c7c2c086c68dbdbe67a2420af0c0992676df89f4b17bc2e0e8e6376eb3d513`；web PDF `Die-Lucerna-VOL7-de-ru-web.pdf` 1,764,486 B、SHA-256 `ebe7511b2a6f7aa0174203873cff31e91e1a120722d7f1ac56cbdfac4dd55e5d`；`.text.md` 49,450 B、1,185 行、SHA-256 `822675bc468ec7d8f7a14b0ce914a395a407416aeebaac884121957b31a8c762`——三者哈希与任务书及 KIT §5 一致，核对的是 de-sync-B 同步重渲染后的新版，非 round1 的旧版）
- 依据：SOP 全文（本地版，commit 1462daca）；核心第 3 轮报告与 de-sync-B SYNC-LOG（仅作对照，不作证据）；KIT `WEEKLY-KIT.md`（仅作对照，不作证据）
- Scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-ru-round2b/`（本轮门禁重跑日志、freeze 差分分类、PDF 文本、逐项核查记录均存于此）
- 说明：上一任 round2 员无报告落盘（`scratch-de-ru-round2` 为空目录），本轮从头做完整一轮；只校对，不改源码、不渲染、不跑 `lint --write`、不碰 index.json。

## 结论：未定稿

**本轮发现版级问题 2 项：重大 0 项、中等 0 项、轻微 2 项（R2-1，P7 金句 gloss 8 条未译；R2-2，P4 手球句德语正文偏离核心）。**

按 SOP §8 第 4 条，一整轮全量校对零问题才算定稿。本轮有 2 项轻微问题，故**未定稿**。修复指向明确（§1）：译 8 条 gloss 为俄语 + 恢复 1 句核心原文 → 整期重渲染 → 从头再做一轮全量校对。

---

## §1 版级问题清单

| 项 | 位置 | 证据 | 定性 | 修复指向 |
|---|---|---|---|---|
| R2-1 | P7「SÄTZE DER WOCHE」栏，8 条引句下方的 gloss 行（`content7.py:114–123`，`phrases` 第二元） | 8 条 gloss 全是德语原文（灰色 sans 小字，讲解层版式），未译成俄语：① `Der Sonntag, an dem die dritte Kerze brennt.` ② `Advent, Chanukka und Lucia feiern Licht.` ③ `Advent heißt: Jemand kommt.` ④ `Das Ticket wird teurer: 66,80 Euro statt 63 Euro.` ⑤ `Wrapped ist persönlich — und trotzdem teilen es alle.` ⑥ `Nur die besten zwei Teams kommen weiter.` ⑦ `560,92 ist nicht der Beschluss.` ⑧ `Politik und Märkte — der Dezember kann beides.`。P7 卡目视确认 8 条如实印出（引句为德语衬线体、gloss 为德语灰色 sans 体）；`.text.md` 第 963–984 行同文。横向核对：W50 de-fr/en/es/it 四版同位置均为读者语译文（如 de-fr：`Le dimanche où brûle la troisième bougie.`），W49 de-pt 亦为葡语译文；B 组四版（de-ja/nl/pt/ru）同病，全是德语原文。栏目头为俄语（`Дословно из статей этого номера — с указанием страницы`），同页工具箱、诊所标题均已译俄，唯独本栏 gloss 漏译——fan-out TR map 未覆盖 `phrases` 列表（sync-B 日志亦承认此为遗漏，非有意保留）。 | 轻微（讲解层缺陷，8 处同类遗漏；德语正文与答案不受影响；A2 俄语读者无法用德语释义理解引句） | `content7.py` `phrases` 8 条第二元译成俄语（引句、页码标注 `Seite N · A2/B1/B2` 不动）→ 重渲染 |
| R2-2 | P4 正文手球段末句（`content34.py` 手球段） | 核心原文：`… gegen Serbien (18 Uhr) — die Ergebnisse erscheinen in VOL.8.`；本版印为：`… gegen Serbien (18 Uhr) — die Ergebnisse stehen noch aus.`。`freeze.py diff` removed-strings 全量分类证实：这是全期唯一一条被改动的德语正文句（其余 removed 均为讲解层德文，见 §4）。印出的句子本身为真、措辞诚实，且 VOL.8 承诺仍在同页赛程注中（`… der Handball-EM (Schweden, Serbien) stehen noch aus — sie erscheinen in VOL.8.`），读者无信息损失；但核心层按 SOP §3 永不更换，fan-out 无权改德语正文。KIT §7 亦登记此为“已知既存偏差”，留待协调员/核心编辑裁定——本轮裁定为版级轻微问题（或恢复核心原文，或由协调员书面裁定接受该措辞，二者必居其一，不得悬置）。 | 轻微（冻结偏差；事实无误、承诺未丢） | 恢复核心原文 `die Ergebnisse erscheinen in VOL.8.`，或取得协调员书面裁定 → 重渲染 |

---

## §2 已知待复核项裁决（逐项独立复核，不抄前人结论）

| 项 | 裁决 | 依据 |
|---|---|---|
| P7 gloss 未译 | **成立，见 R2-1** | 源码、`.text.md`、P7 卡三重实测；姊妹版对照完成（见 §1） |
| F-2 Wrapped 口径（nl round1：P5「bis etwa Mitte November」与公开报道的 10 月底口径不符） | **不成立，不是问题** | 本轮重新外部复核：Spotify 官方方法说明即为“1 月 1 日至 11 月中旬”（Spotify 2025 methodology post：counting window runs from 1 January "until mid November"；2023 年 10 月 Spotify 官方已在 X 纠正“Wrapped is still counting past Oct. 31”）。10 月 31 日口径源自 Billboard/Newsweek 的旧报道，已过时。Wikipedia 亦同时收录两种说法并注明 Spotify 的纠正。本版「Gezählt wird vom 1. Januar bis etwa Mitte November.」与官方口径一致；Q66 键 B（Mitte November）、Q80「Richtig」均正确。核心第 1 轮的判断正确，nl F-2 的质疑不成立 |
| de ABSTRACT「555.94 亿欧元」10 倍错 | **本版不存在，不阻定稿** | 全版 grep：`555.94 亿` 只出现在 `core-de/ABSTRACT.txt`（德语核心中文摘要，555.94 Mrd. € 误写为 555.94 亿欧元，应为 5559.4 亿欧元）；本版 `ABSTRACT.txt` 正确写为俄语 `555,94 миллиарда евро`，本版任何文件均无此错。属核心填数轮事项，与本版无关 |
| 继承模板偏差 T-1（P8 完形/对话段 14.625pt、选项行 13.875pt，低于 §1.1 的 15.4pt 让步值） | **仍在，未变，不阻塞** | 本轮 PyMuPDF 实测 P8 字号分布含 14.625pt ×49 spans、13.875pt ×14 spans，与核心一致；核心第 3 轮已登记“协调员已裁定不管”，模板级、协调员所有，本版未变、未恶化，不计问题 |
| 继承模板偏差 T-2（P1 头条首段无首字下沉） | **仍在，未变，不阻塞** | P1 卡目视确认：首段正常起排，无首字下沉；与核心一致，模板级、协调员所有，不计问题 |

---

## §3 本轮全量校对核实通过清单（逐项实测，非复述 KIT / 前轮）

- **sync-B 收尾核验逐项复核**：fix1 Donnerstag ×3（P2 正文、P2 `DAS DEUTSCHLANDTICKET` 框、P2 Achtung 框）、`Mittwoch, dem 10. Dezember` ×0——`.text.md` 实测 `Donnerstag, dem 10. Dezember` 3 处、`Kündigen bis Donnerstag` 1 处、`Mittwoch, dem 10. Dezember` 0 处 ✓；E1 新句（560,92 系 Beschlussempfehlung、Drucksache 21/9062）✓；E2 `wird am 1. und 2. Dezember gespielt` ✓；E3 Q91 键 A（`p8.py extract` 实测 `91 -> 'A'`；P6 正文「Der Bundesrat befasst sich am Freitag, dem 18. Dezember」）✓；E4 Pfeil gloss `der Pfeil — дротик` ✓；fix3 `Deutschland spielt am Freitag`（`spielte` 仅剩 Q118 选项 C，核心同）✓；fix4 `WRAPPED & DSCHUNGELCAMP` 框题 23pt（源码 `:35` 与 SVG `font-size="23"` 双重实测）✓；P7 新引句 ✓；round1 修复 R1-1（P1 bridge 现为 `Kerze anmachen = зажечь свечу`，P1 卡目视确认）✓。
- **编号连续性**：`p8.py extract` 实测出厂 SVG noted set 1–150 全数，无缺号、无重号；`p8.py compare` CLEAN（missing=[]、extra_count=0、uncertain=[]、keydiff=[]）。P8 印刷答案 150 条与 `.text.md` 答案附录逐条对过，**0 错配**（附录 142 条解析直比 + 8 条页首条目人工核对：1. dritte、11. 66,80 Euro、29. Richtig、47. B、65. A、83. A、101. leuchtet、113. A 均与印刷键一致）；印刷键抽查：102='an'、103='Kerzen'、139='Der Staat senkt die Stromsteuer 2027 auf 0,1 Cent.' ✓。
- **150 题答案逐题复核**：全部 150 条答案键逐条对题面 / 原文 / 图表验算，全部正确（除 R2-1/R2-2 外的全部内容）。要点：Q16 63+3,80=66,80 ✓；Q17 3,80×12=45,60 ✓；Q18 13.12.−2 天=11.12. ✓；Q19 7 天 ✓；Q20 Aachen 1.257 ✓；Q25–Q28 配对（b/d/a/c）✓；Q32 Chanukkia 九臂故“四臂”错 ✓；Q39 36+Schamasch ✓；Q42 键 A（10.12.，星期四）✓；Q43–Q46、Q133–Q138 句序（动词第二位）✓；Q52–Q55 配对（b/d/a/c）✓；Q56–Q59 比较级（24>23、17:30>15:30、Darts-WM 早于 Topspiel、10>8）✓；Q65–Q70 Wrapped（含 Q70 题干 `voraussichtlich`，核心源码同文，F5 已在核心修复）✓；Q76–Q79 sollen + 不定式 / haben ✓；Q83–Q88 图表读数（49→58 差 9、58→63 差 5、63→66,80 差 3,80）✓；Q89/Q90 555,94 / 2,05 ✓；Q91 键 A ✓（见上）；Q93–Q96 变位（wurde/ob/sucht/beginnt）✓；Q99 Mindestmaß 0,1 Cent = 1 €/MWh 欧盟最低税率 ✓（术语由题框供词，见 §5 继承观察）；Q100 Kilowattstunden（复数）✓；Q109 soll / Q110 würde（Konjunktiv II）✓；Q111 `Es ist fraglich, ob RTL die Namen bestätigt.`（ob 从句动词居末）✓；Q113–Q120 完形（zündet an/endet/backt/schaut/beginnt/spielt/wird/denkt nach）✓；Q124 Adventskranz 四支蜡烛 ✓；Q139 主动态 ✓；Q141–Q144 配对（b/c/d/a）✓；Q145–Q149 对话人称（zünde/machst/warte/backe/gehe）✓；Q150 开放题 ✓；其余各题逐题验算全部正确 ✓。
- **日期星期（`date -d`，Europe/Berlin 实测，全期逐项）**：Mo 07.12. / Di 08.12. / Mi 09.12. / Do 10.12. / Fr 11.12. / Sa 12.12. / So 13.12.2026 全部正确；Fr 27.11.（预算表决）✓；So 29.11. 第一主日 ✓；So 06.12. 第二主日 ✓；So 20.12. 第四主日 ✓；Fr 04.12. Chanukka 开始 ✓；Sa 12.12. 结束 ✓；Fr 11.12. 第八支蜡烛 ✓；Mi 02.12. Wrapped 预测日 ✓；Mo 30.11. 同意截止 ✓；Mo 21.12. 假期开始（首批五州）✓；Do 24.12. 平安夜 ✓；Fr 2027-01-01（票价生效日）✓；P2 “13.12. 到平安夜还有 11 天”（24−13=11）✓；5+10+1=16 州 ✓；Wrapped 2021–2025 五个发布日（1.12.2021、30.11.2022、29.11.2023、4.12.2024、3.12.2025）皆星期三 ✓。**全期无错误的星期配对。**
- **预算数（本轮重新外部复核，bundestag.de）**：2027 年 555,94 Mrd. €、316:260、无弃权、Fr 27.11.2026、90 分钟终辩——与正文逐字相符；**新增核实**：2026 年预算 524,54 Mrd. €（bundestag.de：2025 年 11 月 28 日通过，322:252），555,94−524,54=31,40 ✓，正文“比 2026 年多 31,40 亿”精确；Drucksache 21/9062 真实存在（2026-11-20， Haushaltsausschuss Beschlussempfehlung，§1 改为 560.916.860.000 € = 560,92 Mrd. €；bundestag.de hib：委员会通过后为 560,92 Mrd. €，比政府草案多 5,48 Mrd. €）——E1 新句“560,92 不是政府草案，而是委员会 Beschlussempfehlung（Drucksache 21/9062）”逐字属实 ✓。
- **Deutschlandticket（本轮重新外部复核）**：66,80 € 自 1.1.2027、63 → 66,80（+3,80/月、+45,60/年）、退订截止 10.12.2026（星期四 ✓）、30.11. 同意截止与 31.12. 解约、仅 15.10. 前购票者适用——全部正确 ✓。
- **Chanukka（本轮重新外部复核，Hebcal / Chabad 口径与核心第 1 轮一致）**：5787 年始于 Fr 4.12. 日落、止于 Sa 12.12. 夜幕、第八支蜡烛 Fr 11.12.、一年两安息日、36 支蜡烛 + Schamasch——与正文逐项相符 ✓。
- **德甲第 13 轮（本轮重新外部复核，实时赛程源）**：Fr 11.12. 20:30 HSV–Schalke、Sa 12.12. 15:30 四场 + 18:30 Gladbach–Frankfurt、So 13.12. 15:30 Mainz–Freiburg、17:30 Hoffenheim–Bayern、19:30 Bremen–Leverkusen——与正文 / 赛程表逐场相符 ✓。MD11 后积分榜 Dortmund 24、Bayern 23、Freiburg 23、Leipzig 22、Leverkusen 22 ✓。
- **欧冠 MD6**：Di 8.12. Bayern–Slavia Prag、Man. United–Leipzig；Mi 9.12. Dortmund–Inter、Stuttgart–Lille；MD5 后 Dortmund 10、Bayern 8、Stuttgart 7、Leipzig 6 ✓。
- **手球（本轮重新外部复核）**：EM 3.–20.12.、德国 F 组布拉迪斯拉发、对瑞典 Fr 4.12. 18:00、对塞尔维亚 So 6.12. 18:00、对斯洛伐克 Di 8.12. 18:00、前二进卡托维兹主轮、半决赛 18.12.、决赛 20.12. 卡托维兹、队长 Döll——与正文逐项相符 ✓。
- **电影**：“Der Kater mit Hut” 德国公映 Do 10.12.2026、动画片 ✓（与核心第 1 轮核实一致）。
- **电力税**：20,50 € → 1 €/MWh、住户 2,05 → 0,1 ct/kWh、含增值税约 2,3 ct 减负、仅至 31.12.2027、Steuermindereinnahmen 4,98 Mrd. €、3.500 kWh ≈ 81 €/年验算（3.500 × 2,32 ct = 81,20）✓。
- **圣诞假期（KMK 假期表口径）**：5 州 21.12.、10 州 23.12.、Bayern 24.12.——与 P2 正文逐字相符；Q14 加 `zuerst` 后 21. Dezember 为唯一解 ✓。
- **Spotify Wrapped（本轮重新外部复核，见 §2 F-2）**：全期标注为预测（正文 “ausdrücklich eine Prognose, keine Bestätigung”、事实框、周计划 “Prognose: 2. Dezember”、P8 完形、MUSTER 均带 “voraussichtlich”；Q70 题干亦带 `voraussichtlich`）；截至 2026-12-01，Spotify 未公布 2026 年发布日，仅 11 月 30 日发 teaser（“You listened. Now own it. 2026 Wrapped drops soon.”），正文“bis jetzt kein Datum genannt”属实；预测日 12 月 2 日（星期三）符合 2021–2025 五连周三规律与多方预期 ✓；统计口径“1 月 1 日至 11 月中旬”符合 Spotify 官方方法说明 ✓。
- **丛林营（本轮重新外部复核，德媒 2026-11-30–12-02 报道）**：20. Staffel、2027 年 1 月、RTL 宣布“längste Staffel ever”、Ad Alliance 口径首次 18 集（2026 年为 17 天）——Q67 键 B（18）✓；RTL 至今未确认任何一名选手（“Offiziell hat RTL bislang keinen Kandidaten bestätigt”；RTL 口径一律“不评论猜测”）——Q68 键 B ✓；Bild 于 11 月 21–22 日先点 Michelle、Serkan Yavuz，11 月 30 日再点 Thomas Helmer——正文点名三人、定性为“unbestätigte Gerüchte”逐字属实 ✓（Serkan 11 月 22 日的否认亦不改变“未确认”定性）；主持 Zietlow/Köppen ✓。
- **“60% KI-Tools”礼品搜索（本轮新增外部复核）**：Google Shopping Report 2026 / Ipsos（Google 德国博客）：“rund 60 % der deutschen Shopper*innen nutzen aktiv KI-Tools”——正文“Rund 60 Prozent der deutschen Weihnachtseinkäufer nutzen KI-Tools für die Geschenkesuche.”属实 ✓。
- **TO-FILL 9 项均诚实占位、无预写**：① MD12 结果（P4 表格注 “nach dem 11. Spieltag”、赛程注 “siehe VOL.8”）✓；② 杯赛 16 强结果（P4 “alle acht Ergebnisse erscheinen in VOL.8”）✓；③ 手球结果（P4 正文“stehen noch aus”+ 赛程注“erscheinen in VOL.8”）✓；④ Wrapped（全期标注为预测）✓；⑤ 飞镖抽签（正文完全未提，未预写）✓；⑥ Hochfilzen 结果（P4 “stehen noch aus”）✓；⑦ 联邦参议院日期（P6 “Der Bundesrat befasst sich am Freitag, dem 18. Dezember”，Q91 键 A）✓；⑧ 真实读者来信（P7 披露）✓；⑨ MD12 后积分榜（P4 表格明确标注 “nach dem 11. Spieltag”）✓。
- **不碰国际政治**：全期内容为德国国内政治（预算、电力税——红线允许的目标国国内政治）、文化、体育、青年生活；无战争、地缘、外交内容 ✓。
- **P7 “本周金句” 8 句逐字出自本期正文**：逐句核对 P1/P2/P3/P4/P5/P6 原文，8/8 逐字一致；页码标注（Seite 1/3/3/2/5/4/6/6）与级别标注全部正确 ✓（唯 gloss 语言见 R2-1）。
- **讲解层对照（俄语层全量核查）**：除 R2-1 外，全部 gloss/bridge 行逐行核对——每条俄语注释的德语词均真实出现在正文里，译文准确；FESTWÖRTER / JUGENDWÖRTER 词表 6+6 条、P7 工具箱 6 条逐条核对无误；德语讲解指令残留全版 grep 为 0（`Antworten auf Seite 8`、`Ergänzen Sie`、`Wählen Sie`、`Ordnen Sie`、`ERKLÄRUNGEN AUF DEUTSCH` 等核心德语家具串均已译俄）；P1/P2/P3/P4/P5/P6 注释词均有文可依 ✓。核对中排除了两项疑似：① P7 `die Kerze = свет из воска` 为核心原文 `ein Licht aus Wachs` 的忠实翻译，11 个 fan-out 版一致，非本版错误；② P7 诊所注释与三级课程正文为德语——核心设计（P7 导语“Alles auf dieser Seite steht auf Deutsch”），与 R2-1 的 gloss 栏性质不同（gloss 栏为灰色 sans 讲解层版式，且姊妹版均已译俄）。
- **目录与跨版引用**：P1 目录（S.2–S.8 标题与级别）与各版实际内容一致；“См. страницу 3”（P1→P3）✓；“См. страницы 3 и 7”（本周词）✓；各版 “Ответы на странице 8” ✓；P1 “（Seite 6）”、P4 图注 “（Seite 4）” 自指正确 ✓；P5 “mehr dazu auf Seite 7”（sollen 专栏）✓。
- **图片与出处**：6 张图逐张核对——P1 christmarkt.jpg（PD，19 世纪石版画）✓、P3 chanukkia.jpg（Pietro Borrani, Turin um 1830，CC0，Met 馆藏）✓、P4 kopfball.jpg（DVIDS，2010，PD；图注未谎称是德甲画面）✓、P5 christkind.jpg（Kepler 1903，PD）✓、P7 lesesaal.jpg（Highsmith，PD）✓、P8 fussball1905.jpg（1905 瑞士–法国，PD）✓；每图均有德语图说 + 小字出处 ✓。
- **MUSTER 100 词**：空白切分重数 100，与标题 “(100 слов)” 一致 ✓。
- **ABSTRACT.txt**：俄语单行、无 ASCII 双引号、含刊名 / 目标语 / A2–B2 / 150 题与本期真实主题（VOL.7、三节光明节、预算 555,94 亿、Deutschlandticket 66,80、手球 EM、Wrapped、丛林营），事实只取本期内容 ✓（“555,94 миллиарда евро”正确，无 §2 所述 10 倍错）。
- **8 版逐版看图**：P1–P8 卡面逐张目检——无溢出、无遮挡、无压页脚、无截断句；P1 首段无首字下沉（T-2，见 §2）；页脚 “Страница N из 8” 8/8 正确；P8 答案区 9.75pt 小字完整、无侵入页脚带 ✓；P1 “FRAGEN DER WOCHE” 下的绿条与核心卡同款（继承设计，非渲染伪影，双卡裁图比对确认）✓；P4 手球句措辞见 R2-2，其余版面干净 ✓。

## §4 机械门禁（本轮独立重跑，只读；freeze baseline 需重跑核心构建，属渲染，本轮未跑，沿用 sync-B verify3 的 8/8 结论并注明）

| 门禁 | 本轮实测结果 |
|---|---|
| `freeze.py diff`（核心 SVG vs 本版 SVG） | rc=0；added CJK 3（仅 U+3000 表意空格）；added Latin 189（与 sync-B verify3 同值）。**全量分类**：removed 德语串中除 R2-2 手球句外，全部为讲解层（家具、题干指令、gloss 词头/释义、P8 答案注释），均有俄语对应译文；added Latin 中除 gloss 词头（`der X = ` / `die X — ` 等，属讲解层正常结构）、`VOL.7` 家具、P4 分段伪影（`besten zwei Teams jeder Gruppe` 两版同文）与 P8 答案注释内德语键/例句外，唯一德语正文新增即 R2-2 的 `die Ergebnisse stehen noch aus.`。**注**：freeze-diff 对 R2-1 盲区——8 条 gloss 与核心逐字相同，差分为 0，须人工横向核对才能发现（本轮即由此发现） |
| `p8.py extract` | 150/150，set 1–150 全数；键抽查 91='A'、102='an'、103='Kerzen'、139='Der Staat senkt die Stromsteuer 2027 auf 0,1 Cent.' |
| `p8.py compare` | rc=0，**CLEAN**：core 150 noted / edition 150 noted，missing=[]、extra_count=0、uncertain=[]、keydiff=[] |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全触发，clean 对照静默）；**0 flags** |
| P8 最小字号（PyMuPDF，两 PDF） | P8 min **9.75pt**，恰在 §1.1 下限（≥9.75pt）；P1–P7 min 11.625–12.75pt；P8 含 14.625pt ×49 spans、13.875pt ×14 spans（T-1，见 §2） |
| print/web 文字层 | pdftotext 各 **51,063 字节、逐字节一致**；8 页、1462.5 × 2025 pt，两 PDF 一致 |
| 三产物 SHA-256 | print `f0c7c2c0…eb3d513`（14,342,127 B）；web `ebe7511b…55e5d`（1,764,486 B，< 7 MB）；`.text.md` `822675bc…a8c762`（49,450 B）——与任务书及 KIT §5 一致 |

## §5 继承观察（不计问题，核心/协调员所有）

- T-1、T-2（见 §2）：未变，未恶化。
- P4 赛程表漏列瑞典一场（ja M1 同款）：核心 `content34.py` 赛程表与本版逐行相同，同样无瑞典（Fr 04.12.）一行——核心既存遗漏，核心编辑定夺；本版正文提及瑞典（4.12. 对瑞典）、赛程注提及“(Schweden, Serbien)”，信息未丢，不计本版问题。
- Q99 Mindestmaß（ja M2 同款）：正文未引入该术语，但题框供词、事实正确（欧盟最低税率 0,1 ct/kWh），排除法可解；核心编辑定夺，不计本版问题。
- P8 答案区字号恰在 9.75pt 下限，无需扩版。
- KIT §8 所列 9 项 TO-FILL 与 VOL.8 承诺（12 月 20 日第四主日、手球决赛、MD12 / 杯赛 / 手球结果、真实读者来信）均已在正文中诚实占位，下一期须兑现（SOP §10）。

## §6 修复后要求

1. 修 R2-1（8 条 gloss 译俄）与 R2-2（恢复核心手球句，或取得协调员书面裁定）；
2. 整期重渲染（源码改动 → SVG/PDF/`.text.md` 全量重出，三产物 SHA 随之更新）；
3. 从头再做一轮全量校对（SOP §8.4），一整轮零问题方可定稿。本轮报告不作定稿依据。
