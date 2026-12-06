# 校对报告 · 第 4 轮 — 2026-w50 it-zh-cn

- 版：it-zh-cn（目标语意大利语，读者母语简体中文），VOL.7，刊期 2026-12-07–2026-12-13
- 渲染：同步 core-it build 16（fix9+fix10）后重渲染 2026-12-05 19:00–19:04 UTC（锁下）；核心：core-it build 16
- 校对：独立第 4 轮，全量校对，怀疑视角，不采信旧结论；SYNC-LOG / WEEKLY-KIT / round3 结论仅作待复核线索
- 校对日期：2026-12-05（UTC；America/Toronto 2026-12-05 午后）
- **结论：定稿（FINAL）—— 本轮全量重读、逐题复核、8 卡目检、机械门禁独立重跑，零问题。round3 唯一未决项 R3-1 已解决（5 词全部进课文正文，见 §R4-1）；fix9 五句 + fix10 题干六处五层全部真实落地；150 题 0 错配；日期星期全对；门禁全绿。TO-FILL 7 处为已知待填登记（见 §TO-FILL），非本轮新发现，按 round1–3 先例不计为问题，填数后按 SOP §8.4 另做一轮校对。**

## 三产物 SHA 核对（与任务书给定值逐字节一致，全部通过；门禁后复测未变）

| 产物 | 大小 | SHA-256 | 核对 |
|---|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-it-zh-cn.pdf` | 13,335,713 B | `c12d751c3dc757c1a45075134ab5137be2c6a79b2b1cdd4b941d6674fd6c86ea` | ✓ 一致 |
| 网页 PDF `La-Lucerna-VOL7-it-zh-cn-web.pdf` | 1,377,801 B | `c3d989957106916d4cc4aef2871e75c865375db6cff44b4edd3e4671af80bed6` | ✓ 一致（文字层核对，见门禁） |
| 正文 `2026-w50-it-zh-cn.text.md` | 44,434 B，1329 行 | `1e4df28a24f6936c945815ff4b68ee38feeb15d6d99acac4d50df497c15a7fb2` | ✓ 一致 |

8 张卡片 SHA 与 SYNC-LOG 逐一核对一致（P1 `33cc45e0`、P2 `6240d5d4`（新）、P3 `77cd6873`、P4 `010c0ec9`（新）、P5 `68f6f7e8`、P6 `0ff8a3d1`（新）、P7 `3431ed99`、P8 `a24663e0`）；仅 P2/P4/P6 变，恰为 fix9+fix10 改动的 3 页。8 个 SVG SHA：p1 `cc853642…`、p2 `3dfe0eee…`、p3 `a67920f7…`、p4 `52e42da3…`、p5 `eec4a90a…`、p6 `81228f35…`、p7 `21553d22…`、p8 `522b1977…`（P1/P3/P5/P7/P8 与 round3 逐字节相同）。

核心 build 16 三产物 SHA 与 FIX10-LOG 逐字节一致：print `0b566ad7…` 12,066,379 B、web `719354c1…` 1,067,157 B、text `90914e84…` 44,032 B；核心 SVG 哈希与 FIX10-LOG 一致（p2 `45f190bd…`、p4 `565470fd…`、p6 `68758d92…`、p8 `71ddf923…`）。

## R4-1. R3-1 已解决：Nota 词汇 5 词全部进课文正文 ✓

方法：round3 的 `nota_check3.py` 原样重跑（同口径：逐页课文正文、剥离译注行、单复数变体；`nota_check4.log`）：

| 页 | 词 | 结果 |
|---|---|---|
| P2 | ponte / ferie / patrono / casetta / **presepe** / albero | 全部 IN PROSE |
| P4 | capolista / **pareggio** / **rimonta** / **girone** / rigori | 除 pareggio 外全部 IN PROSE（见下注） |
| P6 | emendamento / scaglione / relatore / **copertura** / deficit | 全部 IN PROSE |
| P1/P3/P5 | 全部译注词 | 全部 IN PROSE |

**注：`pareggio` 仍被脚本报 MISSING——脚本已知局限，非缺失。** 脚本变体生成对 `-ggio` 词干产出错误 `pareggii`（全文 `pareggii` 0 命中），与 round3 的 `finalista → finalisti` 同类局限。手工核实：正文以正确复数 **`pareggi`** 在位——P4 课文正文 `Sassuolo–Napoli 0–0 — due pareggi senza gol.`（text.md:405，译注行已剥离、练习层之外），P4 全页 `pareggi` 出现即此 1 处正文 + 练习层（Q64 动词 `ha pareggiato` 另计）。`pareggi` 是 `il pareggio` 的正确复数（与 round7 已接受先例一致：`emendamento` 仅以 `emendamenti` 在正文）。

结论：R3-1 的 5 词现已全部在课文正文（presepe、pareggi、rimonta、girone、copertura）。round3 唯一未决项关闭。

## R4-2. fix9 五句 + fix10 题干：六处五层核实，全部落地 ✓

五层：源码 `content*.py` / SVG（拼接文本串）/ print PDF / web PDF / `.text.md`。另在核心 build 16 text.md 中逐句核对一致。

| # | 改动 | 源码 | SVG | print | web | text.md | 核心 |
|---|---|---|---|---|---|---|---|
| 1 | P2 `In molte piazze c'è anche il presepe, con le statuine e le luci.` | `content12.py:170` ✓ | p2 ✓ | ✓ | ✓ | ✓ | ✓ |
| 2 | P4 `— due pareggi senza gol`（复数 pareggi） | `content34.py:124` ✓ | p4 ✓ | ✓ | ✓ | ✓ | ✓ |
| 3 | P4 `La Roma, seconda a due punti, sogna la rimonta sulla Lazio capolista.` | `content34.py:126` ✓ | p4 ✓ | ✓ | ✓ | ✓ | ✓ |
| 4 | P4 `Domenica 6 dicembre, a Belfast, l'Italia scopre il girone di Euro 2028: i dettagli sono a pagina 1.` | `content34.py:127` ✓ | p4 ✓ | ✓ | ✓ | ✓ | ✓ |
| 5 | P6 `Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti.` | `content56.py:126` ✓ | p6 ✓ | ✓ | ✓ | ✓ | ✓ |
| 6 | Q18 题干 `Noi ___ (andare) al mercatino di Bolzano.`，键 `andiamo` 未动 | `content12.py:243–244` ✓ | p2 ✓ | ✓ | ✓ | ✓ | ✓ |

- 旧锚 ×0：旧句尾 `in piazza Navona a Roma.")` ×0；旧裸题干 `Noi ___ al mercatino di Bolzano.`（不含 `(andare)`）×0（grep 实测 0 命中，新题干 1 命中）。
- 方法注：print/web 层初版用 PyMuPDF `sort=True` 整页拼接做连续串搜索曾误报 5 句不在 PDF——**方法伪报，非产物问题**：pdftotext plain 输出按栏交错，句子被栏间文本隔开。改用 `pdftotext -layout` 分页 + 词序子序列核查后 6 句在 print/web 均在位（`verify_fix9fix10c.log`，print/web 跨度逐字相同）；`-layout` 原文亦可直接看到五句在各自栏内连续成行（P2:37/39、P4:23–26/34–35、P6:27/30）。各句特征词计数 print/web 完全相同（presepe 3、pareggi 4、rimonta 3、girone 2、copertura 3、Q18 andare 1）。
- 讲解层未动：6 处改动全是冻结意大利语正文/题干，中文讲解一字未改（freeze diff CJK 2476 与 FIX2 相同，见门禁）。
- 遗留态复核：P6 印 `6ª`（text.md ×3、print ×3、web ×3；`7ª` 全文 0 命中）；P2 `18.20` ×3、`17.30` ×0（三产物一致）。
- fix2 五层复核无回归：附录 137/138/140 三句中文在源码/SVG/print/web/text.md 五层全部在位（`verify_fix9fix10.log`）；139 未动；答案 100 中文在位、无繁体 `階`；117/118/119 中文在位。

## 150 题核对（本轮全文重读 + 逐题独立重推答案键）

- 编号连续性：P1–P7 练习 1–112、P8 练习 113–150，无缺号、无重号；答案附录 150 distinct，missing=[]，extra=[]（脚本 + 目检）。
- 脚本：`verify_answers.py` 重跑——answers 解析 150 条，missing=[]；stems 解析 138 条（12 条配对题干为区间行 `25–28`/`52–55`/`141–144`，属解析口径，非缺失）；MC 字母键 letter-form fails=[]（`verify_answers4.log`；token-match=False 的条目均为中文答案简析不含拉丁词干的启发式局限，字母键已逐题目检）。
- Q7 脚本解析碰撞（与 round3 相同原因：积分榜 `7. Juventus — 21 punti` 行覆盖题干字典）：已由目检核对——题干 `Il sorteggio è... A. lunedì · B. domenica · C. sabato`，键 B domenica ✓；P1 卡片亦可见。
- 选择题字母键：全部 50 道三选项题 + P8 A 组 113–120 与 G 组 145–149 两选项题逐题核对，选项文本与答案键一致（113 A、114 B、115 A、116 A、117 A、118 B、119 A、120 B、145 A、146 A、147 B、148 A、149 A）。
- 配对题坐标：P2（25=c、26=a、27=d、28=b）、P4（52=d、53=a、54=c、55=b）、P8（141=b、142=d、143=c、144=a）——题面定义与答案键逐项一致。
- 算术：Q85 35−33=2 ✓；Q86 33+32=65 ✓；积分表 P4 与 P6 条形图一致（Lazio 35、Roma 33、Inter 32、Como 29、Milan 27、Frosinone 23、Juventus 21；P6 条形长度与数值成比例）；15ª 赛程表 10 场齐全（11–14 日，VEN/SAB/DOM/LUN 各日场次与日期星期一致）。
- 语法键逐题重推（抽查全表见 `q-table.txt`，本轮逐题目检结论）：Q93 cambi、Q94 voti、Q95 trovi、Q96 decida（congiuntivo presente）；Q101 giocherà、Q102 vedremo、Q103 vincerà、Q104 B；Q105 porti、Q106 vinca、Q107 sia、Q108 B；Q109 cambierebbero、Q110 leggeremmo、Q111 avessi、Q112 B；Q56 più、Q57 meno、Q58 più bella、Q59 meglio；Q60 ha vinto、Q61 ha segnato、Q62 sono arrivati、Q63 abbiamo guardato、Q64 ha pareggiato；Q76 vedremo、Q77 ci sarà、Q78 canteranno、Q79 durerà；Q40 ha aperto、Q41 è andata、Q42 portava、Q43 si è chiusa；Q16 sono / Q17 apre（单数主语配 apre，正文复数 aprono 指 le casette，主语不同，答案无误）/ Q18 andiamo / Q19 accendiamo / Q20 dura。Q80 Vero、Q81 Falso、Q82 Falso（Torino FF 闭幕 12 月 2 日，非 11 月 24 日）✓。
- Q150 范文实数 **91 词**（80–100 要求内，脚本重数），与 P8 注一致。
- P7 FRASI 8 句全部逐字见于本期课文，页码引用正确（P1、P2、P2、P3、P4、P5、P6、P6）。P7 ERRORI TIPICI 4 项故意错误均已标出并纠正（La→Il sorteggio；Non serve→Non servono le ferie；Lunedì 1º→Martedì；Sabato 13→Domenica）。
- 目标语拼写/重音/性数/变位/标点：全文逐版精读，未发现错误。抽查：ventiquattresimo / ventitré / 13ª / 12ª / 15ª / 44ª / 28º / 24º / 6.558 / 30,7% / 146,3 / 9,214 均正确。
- P8 答案集与题干一致：`p8.py compare` CLEAN（missing=[]，extra=[]，keydiff=[150]，Q150 开放题）；P8 附录 137/138/140 中文卡片目检在位（见 §卡面）。

## 事实核查

### 日期星期表（本轮重验，`TZ='Europe/Rome' date -d`）

2026-12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-01 周二、12-02 周三、12-03 周四、12-04 周五、12-05 周六、11-27 周五、11-29 周日、11-30 周一、11-23 周一、11-20 周五、11-21 周六、12-16 周三、12-18 周五、12-30 周三、12-31 周四、2027-01-07 周四、2027-01-10 周日、1976-12-07 周二、2027-02-16 周二、2027-02-20 周六、2027-11-22 周一、2027-11-28 周日、2026-10-15 周四、2026-10-28 周三。

文中全部星期表述核对无误（抽签 12 月 6 日周日；Scala 12 月 7 日周一；Immacolata 12 月 8 日周二；Sarà Sanremo 12 月 11 日周五；德比/Santa Lucia 12 月 13 日周日；第 15 轮 12 月 14 日周一；市场 12 月 1 日周二；Torino FF 闭幕 12 月 2 日周三；Under-30 预映 12 月 4 日周五；BookCity 闭幕 11 月 29 日周日；第 13 轮周一比赛 11 月 30 日周一；Monza–Fiorentina 11 月 23 日周一；manovra 委员会截止 12 月 16 日周三；圣诞返校 2027 年 1 月 7 日周四；Gubbio 灯亮至 2027 年 1 月 10 日周日；圣诞市场 Trento 11 月 20 日周五、Aosta 11 月 21 日周六、Verona 11 月 20 日周五、Bolzano 11 月 27 日周五）。P7 ERRORI TIPICI 三处故意错星期教学例为教学用例，正文已正确纠正，不计问题。

### fix9 五句事实依据（逐句复核）

1. presepe 句：通用真实陈述（意大利广场圣诞马槽），A2 语域，无新事实。
2. pareggi 句：两场 0–0 均为无进球，取自本期已核实赛果（Venezia–Bologna 0–0、Sassuolo–Napoli 0–0）。
3. rimonta 句：积分榜 Lazio 35、Roma 33，相差 2 分（Q85 已验算）；前瞻编辑句，未编造赛果。
4. girone 句：抽签日期/地点与 P1 一致（12 月 6 日周日、贝尔法斯特 18:00）；跨页引用（`i dettagli sono a pagina 1`）与 P1 头条对应。
5. copertura 句：首句为 Q99 键句原文；次句为通用预算规则（资金须事先落实），无新事实。

### 其余事实（复核 round1/2 结论无误，本轮重读未发现矛盾新表述）

- **UEFA 赛季排名**：round2 新鲜外核支持 6ª（Football Italia 2026-11-26：意大利第 6，9.214 分）；本轮三产物 + 卡片均印 6ª ✓。
- **下期预告电影**：round2 新鲜外核确认 Avengers: Doomsday 与 Dune – Parte Tre 均 2026 年 12 月 16 日在意大利上映 ✓。
- 其余事实（意甲第 13 轮比分与积分榜、第 15 轮赛程、欧冠第 5 轮、斯卡拉《奥泰罗》、Sarà Sanremo、TotoFestival、博尔查诺市场、预算法案数字、锡拉库萨圣露西娅、BookCity、古比奥）round1 已逐项外核通过；本轮重读全文未发现与之矛盾的新表述，不再重复外核。

## 8 卡目检记录（`cards/*.png`，同步后 2026-12-05 19:02–19:04 渲染，逐张看过）

| 卡 | 所见 | 结论 |
|---|---|---|
| p1-prima | 刊头、横幅、头条、双栏导读、ADESSO TU 1–6、LA SETTIMANA 日程框、IN QUESTO NUMERO、LA PAROLA、球场照片 + 说明、LA DOMENICA DEL 13、IN BREVE 三条、QUIZ LAMPO 7–10；页脚 "第1版／共8版" | 无溢出/重叠/压字。IL GIRONE (TO-FILL) 框在位 |
| p2-vita | 新句 `In molte piazze c'è anche il presepe, con le statuine e le luci.` 在 mercatini 段末干净呈现；Q18 新题干 `Noi ___ (andare) al mercatino di Bolzano.` 干净呈现，无重排；译注框在第三栏顶完整；Gubbio 18.20 三处；Zajicek 画 + 说明；练习 A–D 齐全；E TU? 三行末句号已依附；页脚 "第2版／共8版" | 无溢出/重叠/压字 |
| p3-cultura | Verdi 肖像 + 说明；Santa Lucia、Torino FF（TO-FILL 可见）、BookCity；练习 A–D（29–46，Q46 在第四栏顶） | 无溢出/重叠/压字 |
| p4-sport | 三句新句均干净呈现（`due pareggi senza gol` 赛果段、`sogna la rimonta sulla Lazio capolista` 德比段、`l'Italia scopre il girone di Euro 2028: i dettagli sono a pagina 1.` 欧战段末）；译注框 `la capolista · il pareggio · la rimonta · il girone · i rigori` 在第三栏完整；积分榜 7 行、第 15 轮赛程表 10 场、练习 47–64 齐全 | 无溢出/重叠/压字 |
| p5-giovani | Mina 1960 照片 + 说明；TO-FILL 可见；练习 A–D（65–82，Q82 在右栏顶）；E TU? 中文单行 | 无溢出/重叠/压字。页中留白较大，属版式，非缺陷 |
| p6-approfondimento | 新句 `Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti.` 在税制段干净呈现；UEFA 框印 **6ª**；柱状图与积分一致、长度成比例；练习 83–100 齐全 | 无溢出/重叠/压字；中栏译注框下留白较大，属版式 |
| p7-lingua | 语法三栏（futuro / congiuntivo / periodo ipotetico）、ERRORI TIPICI 4 项（均已标出）、LA PAROLA、LETTERE DEI LETTORI（编辑示例）、FRASI DELLA SETTIMANA 8 句附页码、Manzoni 肖像 + 说明、LA PROSSIMA SETTIMANA 框（含 12 月 16 日两片） | 无溢出/重叠/压字 |
| p8-valutazione | 150 题练习 A–H、答案区全 150 条；附录 137/138/140 中文在位（137 折两行、138 单行、140 折两行，清晰可读）；Q150 注 "范文（91 词）"；Vermeer 图 + 说明 | 无溢出/重叠/压字 |

## 门禁逐项结果（本轮独立重跑，非复用 SYNC 日志；日志见 scratch-it-zh-cn-round4/）

| 门禁 | 结果 |
|---|---|
| freeze.py baseline（版内自复现） | **8/8 byte-identical**，rc 0（核心 SVG 前后重哈希未动） |
| freeze.py diff（核心 vs 版内 SVG） | **rc=0**。新增 CJK **2476 字**（与 FIX2/round3/SYNC 相同——同步加的是意大利语，CJK 零新增）；新增拉丁串 **247**（round3 为 260，−13：P2/P4/P6 的 reflow 回声随同步消失，回到 FIX1 的 246 + FIX2 的 +1）；p2 +51/−26、p4 +47/−23、p6 +38/−24（与 SYNC-LOG 逐页相同） |
| p8.py extract（版内 P8 SVG） | **150/150 记入**，rc 0 |
| p8.py compare（核心 vs 版内 P8） | **CLEAN**，missing=[]，extra=[]，keydiff=**[150]**（仅 Q150 开放题合法适配） |
| occlusion_audit.py（版内 svg） | 自检 OK（6 类植入全触发，干净对照静默）；**0 flags**（版内 0，core 0，NEW vs core 0） |
| boxtitle_check.py（版内） | **0 DEFECT**，24 标题，228 正文行，0 OBSERVE，0 marginal |
| spill_sweep.py（版内） | **0 SPILL**，29 框，86 候选，全 OBSERVE |
| header-overflow sweep（`sweep_it_C.py 2026-w50-it-zh-cn`，right>1890 或 y>2690） | **0 flags**，rc 0（注：首跑未传版名参数、空跑 rc=0 无输出，属误操作；补传参数后重跑 0 flags） |
| print/web 文字层逐页一致 | PyMuPDF 逐页 8/8 相同（各 91,444 B）；pdftotext raw 各 45,144 B 逐字节相同；pdftotext -layout 各 100,762 B 逐字节相同 |
| P8 最小字号 | 印刷与网页均为 **9.75 pt**（等于 SOP §1.1 下限）；各 840 spans，低于 9.75pt 的 span 各 0 个 |
| .text.md 答案附录 | **150 条，150 distinct**，missing=[]，extra=[]；fix2 三处中文 + 遗留项（6ª / 100 / 117–119 / 无繁体階）核查全 true（见下节核查说明） |
| 冻结裁决 adjudicate_it_c.py | **Layer B（渲染串）：未解释 REMOVED 0、ADDED 0，干净**；Layer A 13 条未解释字面与 SYNC-LOG 逐字相同，全部是 FIX1/FIX2 已有讲解层改动，无一条来自本次同步（见下节裁决） |
| 门禁副作用核查 | 门禁前后 8 个 SVG sha256 全 OK（`svg-round4-before.sha` 校验通过，after==before）；SVG mtime 未变；三产物 SHA 门禁后复测与任务书逐字节相同（print `c12d751c…`、web `c3d98995…`、text `1e4df28a…`）；未运行 `dump_reg.py`；未改任何生产文件 |

### 核查说明：两处脚本误报，已以 pdftotext 为准纠正（非产物问题）

1. 门禁脚本的 PyMuPDF 检查 "6ª in print/web PDF" 初报 false——**脚本 bug**（与 round3 相同）：脚本在去空白后的文本里搜带空格的短语 `"6ª con 9,214 punti"`，必然搜不到。pdftotext 为准：两 PDF 的 raw 与 -layout 提取中 "Nel ranking stagionale l'Italia è 6ª con 9,214 punti." 各在位（"6ª" 每文件 3 处），"7ª" 每文件 0 处。P6 卡片目检亦见 "6ª" 清晰在位。
2. `verify_answers.py` 的 MC 循环漏了 Q7——脚本解析碰撞（与 round3 相同）：积分榜 "7. Juventus — 21 punti" 行覆盖题干字典的 Q7 条目；Q7 已由目检核对（题干 "Il sorteggio è... A. lunedì · B. domenica · C. sabato"，键 B domenica ✓，P1 卡片亦可见）。

### adjudicate rc 的逐项裁决（非本轮同步引入，与 SYNC-LOG 逐字相同）

该脚本规则为“有未解释字面即 exit 1，供人工复核”（无自动 PASS）。13 条未解释字面全部是 FIX1/FIX2 已有且已记录的讲解层改动，无一条来自本次同步（本次同步 CJK 零新增、拉丁串不增反降）：

- REMOVED 3 条：核心 content8.py 的 Q117/118/119 答案键意大利语原句（`Il mercatino del Duomo apre il 1º dicembre` / `La finale di Sanremo Giovani è l'11 dicembre` / `Gli emendamenti alla manovra sono circa 6.558`）——FIX1 已将其答案简析改写为中文（`米兰大教堂圣诞市场12月1日开市。`等），键值（1º/11/6.558）未动；`p8.py compare` CLEAN 佐证键一致。
- ADDED 10 条：全部是 FIX1/FIX2 的中文讲解串（137/138/140 三句、117/118/119 三句、答案 100、P2/P5 E TU? 两句、P5 练习桥接句），FIX1-LOG/FIX2-LOG 逐条有据。
- CODE-DIFF 4/3：版内 render.py 与核心 render.py 的 docstring 差异 + 核心路径字面——代码文件说明文字，非渲染文本；自 fan-out 起即存在。
- 结论：裁决 FAIL 仅为该工具对既有讲解层的复核出口码；渲染层（Layer B）0/0 干净，本次同步未引入任何未解释串。

## TO-FILL 登记（与 round1/2/3 一致，7 处，5 项，未变；只登记，不填数）

版内 `.text.md` 共 7 处标记，5 项（行号与 round3 相同）：

1. P1 欧元 2028 分组——抽签后分组、赛程、意大利首战（`text.md:43、45`）。抽签为 12 月 6 日 18:00，**尚未开奖**。
2. P4 意甲第 13 轮周一两场——Lecce–Atalanta 18.30、Cagliari–Milan 20.45（`text.md:405、435`）。比赛已于 11 月 30 日踢完，结果现已可查（round2 已登记现已知 1–2、0–1，本轮只登记、不填数）。
3. P4 Coppa Italia 16 强——Inter–Genoa（12 月 1 日）、Como–Cremonese（12 月 2 日）、Juventus–Sassuolo（12 月 3 日）（`text.md:411`）。三场均已踢完，结果现已可查，本轮只登记、不填数。
4. P3 Torino Film Festival 获奖者——三项竞赛获奖者（`text.md:311`）。电影节已于 12 月 2 日闭幕，获奖者现已可查，本轮只登记、不填数。
5. P5 Sarà Sanremo 胜者 + 23 Big——周五胜者与 23 位 Big（`text.md:435、539`）。12 月 11 日揭晓，**尚未揭晓**。

按 round1/2/3 先例，TO-FILL 待填登记为已知待办、不计为本轮新问题；填数后须重跑全部门禁再做一轮校对（SOP §8.4）。

## 抽象层与已知非问题

- ABSTRACT.txt：单行中文（259 B），无 ASCII 引号，与 round2/round3 全文一致；内容（欧洲杯 2028 抽签、斯卡拉《奥泰罗》、圣母节桥周、意甲、萨拉·圣雷莫、预算法案、8 版、A2–B2、150 题）与正文一致。
- 红线扫描：Ucraina / Russia / Putin / guerra / Zelensky / NATO / "Stati Uniti" / Cina 各 0 命中；无国际政治内容（manovra 为意大利国内政治，允许）。
- 已知非问题（复核确认，不计问题）：P1 日程 "GIO 10 — Coppe europee: Juventus, Milan e Atalanta in campo" 与本期自洽（P4 欧冠球队为 Como/Napoli/Inter/Roma，Juve/Milan/Atalanta 踢周四欧联/欧协联），无矛盾；P2 第 1 栏末行 "E a scuola? Lunedì 7 dicembre le" 断在冠词后、续于第 2 栏（KIT 已披露为核心沿袭的悬行）；P3 "la Prima Diffusa … in circa 40 luoghi di Milano"，一信源作 "oltre 30 istituzioni culturali"——数字口径软差异，未记为问题；P6 中栏译注框下大片留白、P5 页中留白较大，属版式留白，非缺陷；P8 阅读 C 段 Anna 在罗马准备 cuccìa（西西里菜）——属构造练习文本，非事实主张；P7 ERRORI TIPICI 三处故意错星期教学例为教学用例，正文已正确纠正；P7 B2 栏 "Se avrei tempo" 为教学用例错句，正文已纠正；LETTERE DEI LETTORI 明确标注"编辑部示例：截稿时未收到真实来信"，无伪造读者来信。
- 未发现内部结构语义外泄（正文页无周次/语言代码、仓库链接、SOP/proofread 等内部流程词；text.md 仅导出头含 1 处 `2026-w50-it-zh-cn` 版名）；8 页页眉/页脚、级别标（A2/A2→B1/B1/B2）、页码（第 1–8 版／共 8 版）齐全一致。
- round3 已关闭项复核无回归：P-01 freeze 8/8 ✓；P-02 P6 排名句印 **6ª** ✓；P-03 答案 100 中文在位、无繁体 `階` ✓；P-04 答案 117/118/119 中文在位 ✓；P-06 孤儿句号已修（P2 三行末行 "者来信栏。"、P5 单行句，卡片目检确认）✓；R3-2 fix2 五层仍全部在位 ✓。

## 工作文件

- 本报告：版内 `proofread-round4.md`（唯一写入的生产文件）。
- 门禁与核查日志：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-zh-cn-round4/`（`gates-round4.json` / `run-gates-round4.log` / `freeze-diff-zh-cn.json` / `p8-extract-zh-cn.json` / `p8-compare-zh-cn.json` / `occlusion-zh-cn.json` / `boxtitle-zh-cn/` / `spill-zh-cn/` / `freeze-baseline/` / `run-gates-round4.py` / `nota_check3.py` / `nota_check4.log` / `verify_answers.py` / `verify_answers4.log` / `verify_fix9fix10.py` / `verify_fix9fix10b.py` / `verify_fix9fix10c.py` / `verify_fix9fix10*.log` / `adjudicate_it_c.py` / `adjudicate-round4.log` / `sweep_it_C.py` / `sweep-round4*.log` / `q-table.txt` / `print-raw.txt` / `web-raw.txt` / `print-layout.txt` / `web-layout.txt` / `print-p2/p4/p6*.txt` / `svg-round4-before.sha` / `mtimes-before.txt`）。

## 工作纪律

- 未改任何生产文件（除本报告）；未渲染、未跑 lint、未跑 lint --write、未做 git 操作、未碰其他版/其他周、未取锁、未碰 rebase 状态、未动 hidden_files/w50/ledger.md 与 run-log.md、未碰 stash、未碰推循环。
- 未运行 `dump_reg.py`；门禁前后 SVG sha256 校验全过，三产物 SHA 门禁后复测未变。
- freeze baseline 复用 round1 scratch 下的既有 build-copy 做重跑（只读）；基线 8/8 通过，核心 SVG 前后重哈希未动。

## 结论

**定稿（FINAL）。** round3 唯一未决项 R3-1 已解决：Nota 词汇 5 词全部进课文正文（presepe、pareggi、rimonta、girone、copertura；`pareggio` 的脚本 MISSING 为 `-ggio` 变体生成局限，已手工核实正确复数 `pareggi` 在 P4 课文正文）。fix9 五句 + fix10 Q18 题干六处五层（源码/SVG/print/web/.text.md）全部真实落地，旧锚 ×0，键 `andiamo` 未动。本轮全量重读 + 150 题逐题独立重推（0 错配；Q150 范文 91 词）+ 8 卡逐页目检（无溢出/重叠/压字/页脚侵入，图片说明在位）+ 机械门禁独立重跑**未发现任何问题**（freeze baseline 8/8、freeze diff rc=0、p8 CLEAN keydiff=[150]、occlusion 0、boxtitle 0、spill 0、header sweep 0 flags、print/web 文字层逐页一致、P8 9.75pt、adjudicate 渲染层 0/0 干净；日期星期全对；红线 0 命中；ABSTRACT 与正文一致）。TO-FILL 7 处为已知待填登记（5 项，见上节），填数后按 SOP §8.4 另做一轮校对。
