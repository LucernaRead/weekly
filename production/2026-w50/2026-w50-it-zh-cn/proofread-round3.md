# 校对报告 · 第 3 轮 — 2026-w50 it-zh-cn

- 版：it-zh-cn（目标语意大利语，读者母语简体中文），VOL.7，刊期 2026-12-07–2026-12-13
- 渲染：fix2 重渲染 2026-12-05 07:26–07:28 UTC；核心：core-it build 14（本版 fan-out 基准；核心其后由 fix9 升至 build 15，本版尚未同步，见 R3-1）
- 校对：独立第 3 轮，怀疑视角，不采信旧结论；round1/2 结论仅作待复核线索
- 校对日期：2026-12-05（UTC；America/Toronto 2026-12-04 夜–2026-12-05 凌晨）
- **结论：未定稿（NOT FINAL）—— fix2（round2 P-07，附录 137/138/140 补中文）五层全部真实落地；本轮全量重读、逐题复核、8 卡目检、机械门禁独立重跑均未发现新问题；但 R3-1（Nota 词汇 5 词不在本版课文正文）仍未决——核心侧 fix9 已修好（build 15，5 句逐句核实），本版尚未同步（it-family sync 另派），按 it-de round3 口径 R3-1 未决即本版不能定稿。门禁全绿不等于定稿。**

## 三产物 SHA 核对（与任务书给定值逐字节一致，全部通过）

| 产物 | 大小 | SHA-256 | 核对 |
|---|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-it-zh-cn.pdf` | 13,335,492 B | `5727be9e9ee6284c30d20754e256d1f776e123747dbdb9f63f498c4f667f26b5` | ✓ 一致 |
| 网页 PDF `La-Lucerna-VOL7-it-zh-cn-web.pdf` | 1,377,586 B | `fab51e9e8a0f2d05b1ba0dcf3843c4b5141a9deef090cb394a1dc6b36947a13c` | ✓ 一致 |
| 正文 `2026-w50-it-zh-cn.text.md` | 44,073 B，1329 行 | `2c29b6d7428521501a250813eb85611946e4558e3e906889c4469cff8b8c1c91` | ✓ 一致 |

8 张卡片 SHA 与 FIX2-LOG 逐一核对一致（P1 `33cc45e0`、P2 `d8fe8e47`、P3 `77cd6873`、P4 `b54859b0`、P5 `68f6f7e8`、P6 `ee4c2cbd`、P7 `3431ed99`、P8 `a24663e0`）。

## R3-1. Nota 词汇 5 词不在本版课文正文——仍未决（唯一未决项，阻塞定稿）

### 方法（与 it-de round3 完全相同的口径）

按任务书要求，用 it-de round3 的方法复核：脚本 `nota_check3.py`（it-de `nota_check3.py` 原样改写，仅把德语 `Hinweis`  stripping 换成中文版 `讲解｜`/`译注｜`行剥离；另补 `finalista → finalisti` 阳性 -a 名词复数变体，见脚注）。规则：逐页取 `# Page N` 到 `ESERCIZI`（P1 为 `ADESSO TU`）之间的**课文正文**，先剔除译注行本身（否则检查是循环的——词必然在自己的译注行里），单复数变体匹配；只出现在练习层/答案层的不计入。

### 在本版：5 词仍全部不在课文正文（与核心 build 14 状态完全相同，未变）

| 页 | 译注行 | 仍不在课文正文的词 | 该词在本版仅出现于 |
|---|---|---|---|
| P2 | il ponte · le ferie · il patrono · la casetta · **il presepe** · l'albero di Natale | **il presepe** | 译注行 + 练习 D（25–28 配对）+ 答案 27 + P8 练习 F（141–144）/答案 143 |
| P4 | la capolista · **il pareggio** · **la rimonta** · **il girone** · i rigori | **il pareggio**、**la rimonta**、**il girone** | 译注行 + 练习 B（52–55 配对）+ 答案 52–55；"il girone" 本页除译注行外 0 出现 |
| P6 | l'emendamento · lo scaglione · il relatore · **la copertura** · il deficit | **la copertura** | 译注行 + 练习 D 词库 + Q95 题干（复数 le coperture）/ Q99 + 答案 99 |

- 其余译注词全部在正文（P1 sorteggio / testa di serie / girone、P3 全部、P5 全部、P6 其余词与 round2 结论一致）。
- 脚注：脚本对 P5 "finalista" 的变体逻辑与 it-de 同样报 MISSING 属**脚本已知局限，非新发现**——该词为阳性 -a 名词（il finalista → i finalisti），脚本变体只生成 finaliste；正文本有 "I sei finalisti cantano un brano inedito"（P5 首段），故 finalista 不在 R3-1 名单内（本轮已手工核实；it-de round3 同样处理）。
- "il pareggio" 与正文 "in caso di parità" 是两个不同的词（parità ≠ pareggio），不计入；Q64 动词 "ha pareggiato" 属练习层，亦不计入。
- round2 的 zh-cn 口径（"在本页出现"即算在位，含练习层）只检出 1 词（il girone，P-05）；本轮按任务书改用 it-de round3 的**课文正文**口径，检出与 it-de 完全相同的 5 词——同一核心的同一缺陷，口径统一后结论一致。

### P-05「il girone」专项核实（任务书点名项）

- **仍缺失**：P4 课文正文无 "girone"；P4 全页 "girone" 仅出现 1 次，即译注行本身（`text.md:413`；P4 SVG `p4-sport.svg` 中 "girone" 亦仅 1 次，`il girone · i rigori.`，即译注行；P4 卡片目检肉眼确认译注框在位）。
- 该词在 P1（头条标题/正文/译注/LA PAROLA）与 P7（LA PAROLA）均有出现，但按逐页规则不满足 P4 的要求（与 it-de round3 及核心 FIX9-LOG 的定性一致）。

### 在核心侧：fix9 已修好（build 15，本轮独立核实）

核心 fix9（FIX9-LOG.md 2026-12-05）补入正文的 5 句，本轮在核心 build 15 的 `2026-w50-it.text.md` 中逐句核实全部在位；核心三产物 SHA 与 FIX9-LOG 逐字节一致（print `fe6d5bca…` 12,066,367 B、web `a64d2834…` 1,067,129 B、text `e2950970…` 44,023 B）：

| 词 | 核心 build 15 补入正文的句子 | 核实 |
|---|---|---|
| il presepe（P2） | "In molte piazze c'è anche il presepe, con le statuine e le luci." | 核心 text.md:206 ✓ |
| il pareggio（P4） | "…Sassuolo–Napoli 0–0 — due pareggi senza gol."（复数 pareggi） | 核心 text.md:582 ✓ |
| la rimonta（P4） | "La Roma, seconda a due punti, sogna la rimonta sulla Lazio capolista." | 核心 text.md:599 ✓ |
| il girone（P4） | "Domenica 6 dicembre, a Belfast, l'Italia scopre il girone di Euro 2028: i dettagli sono a pagina 1." | 核心 text.md:621–622 ✓ |
| la copertura（P6） | "Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti." | 核心 text.md:980 ✓ |

- 核心 build 15 门禁据 FIX9-LOG 全绿；核心仍须独立 round 8 校对（FIX9-LOG §11）。
- **本版下一步（非本轮可做）：it-family sync（FIX9-LOG §8 明示另派）——把 build 15 核心同步到本版、重渲染，本版再做一轮全量校对（round4）至零问题才算定稿。** 在同步完成前，本版的 R3-1 保持未决。

## R3-2. fix2（round2 P-07）五层落地复核：全部落地 ✓

fix2 唯一改动：`content8.py` E 组三条答案简析各补一句中文（137/138/140），核心意大利语一字未动。五层逐层核实：

| 层 | 137「阳性，不是阴性。」 | 138「阴性复数。」 | 140「«se»后面用未完成虚拟式。」 |
|---|---|---|---|
| 源码 | `content8.py:69` ✓ | `content8.py:71` ✓ | `content8.py:75` ✓ |
| SVG | `svg/p8-valutazione.svg` 拼接文本串中在位（折两行）✓ | 在位（单行）✓ | 在位（折两行）✓ |
| print PDF | pdftotext + PyMuPDF 在位 ✓ | 在位 ✓ | 在位 ✓ |
| web PDF | 在位 ✓ | 在位 ✓ | 在位 ✓ |
| .text.md | `:1303` ✓ | `:1305` ✓ | `:1309` ✓ |

- 139 未动（已有中文 `2026年12月13日是周日，不是周六。`），体例现统一。
- P8 卡片放大核对（`p8-appendix-137-140-crop.png`）：137 折两行「…阳性，不是 / 阴性。」、138 单行、140 折两行「…«se»后 / 面用未完成虚拟式。」——三处中文清晰可读，折行处无溢出、无压字、无压框线、无孤儿标点。
- 改动范围纪律：仅 p8 SVG 与 FIX1 不同（`522b1977…`），其余 7 页 SVG 与 FIX1 逐字节相同；P1–P7 卡片 SHA 与 round2 一致。

## 150 题核对（本轮全文重读 + 逐题复核）

- 编号连续性：P1–P7 练习 1–112、P8 练习 113–150，无缺号、无重号；答案附录 150 distinct，missing=[]，extra=[]（脚本统计）。
- 选择题字母键：50 道三选项题逐题核对选项文本与答案键一致（脚本 + 目检；Q7 因脚本解析碰撞——积分榜 "7. Juventus — 21 punti" 行覆盖题干——改由目检：题干 "Il sorteggio è... A. lunedì · B. domenica · C. sabato"，键 B domenica ✓）；P8 A 组 113–120 与 G 组 145–149 两选项题逐题核对（113 A、114 B、115 A、116 A、117 A、118 B、119 A、120 B、145 A、146 A、147 B、148 A、149 A）全部正确。
- 配对题坐标：P2（25=c、26=a、27=d、28=b）、P4（52=d、53=a、54=c、55=b）、P8（141=b、142=d、143=c、144=a）——题面定义与答案键逐项一致。
- 算术：Q85 35−33=2 ✓；Q86 33+32=65 ✓；积分表 P4 与 P6 条形图一致（Lazio 35、Roma 33、Inter 32、Como 29、Milan 27、Frosinone 23、Juventus 21；P6 条形长度与数值成比例）；15ª 赛程表 10 场齐全（11–14 日，VEN/SAB/DOM/LUN 各日场次与日期星期一致）。
- 语法键抽查：Q93 cambi、Q94 voti、Q95 trovi、Q96 decida（congiuntivo presente）；Q101 giocherà、Q102 vedremo、Q103 vincerà、Q104 B；Q105 porti、Q106 vinca、Q107 sia、Q108 B；Q109 cambierebbero、Q110 leggeremmo、Q111 avessi、Q112 B；Q56 più、Q57 meno、Q58 più bella、Q59 meglio；Q60 ha vinto、Q61 ha segnato、Q62 sono arrivati、Q63 abbiamo guardato、Q64 ha pareggiato；Q76 vedremo、Q77 ci sarà、Q78 canteranno、Q79 durerà；Q40 ha aperto、Q41 è andata、Q42 portava、Q43 si è chiusa；Q16 sono / Q17 apre（单数主语配 apre，正文复数 aprono 指 le casette，主语不同，答案无误）/ Q18 andiamo / Q19 accendiamo / Q20 dura。MC 字母键与题干选项一致。
- Q150 范文实数 **91 词**（80–100 要求内，本轮脚本重数），与 P8 注一致。
- P7 FRASI 8 句全部逐字见于本期课文，页码引用正确（P1、P2、P2、P3、P4、P5、P6、P6）。P7 ERRORI TIPICI 4 项故意错误均已标出并纠正（La→Il sorteggio；Non serve→Non servono le ferie；Lunedì 1º→Martedì；Sabato 13→Domenica）。
- 目标语拼写/重音/性数/变位/标点：全文逐版精读，未发现新增错误（除 R3-1）。抽查：ventiquattresimo / ventitré / 13ª / 12ª / 15ª / 44ª / 28º / 24º / 6.558 / 30,7% / 146,3 / 9,214 均正确。
- round2 已关闭项复核无回归：P-01 freeze 8/8 ✓；P-02 P6 排名句印 **6ª**（三产物 + 卡片均在位；"7ª" 全文 0 命中）✓；P-03 答案 100 中文在位、无繁体 `階` ✓；P-04 答案 117/118/119 中文在位 ✓；P-06 孤儿句号已修（P2 三行末行 "者来信栏。"、P5 单行句，卡片目检确认）✓。

## 日期星期表（本轮重验，`TZ='Europe/Rome' date -d`，2026-12-05）

2026-12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-01 周二、12-02 周三、12-03 周四、12-04 周五、12-05 周六、11-27 周五、11-29 周日、11-30 周一、11-23 周一、11-20 周五、11-21 周六、12-16 周三、12-18 周五、12-30 周三、12-31 周四、2027-01-07 周四、2027-01-10 周日、1976-12-07 周二、2027-02-16 周二、2027-02-20 周六、2027-11-22 周一、2027-11-28 周日、2026-10-15 周四、2026-10-28 周三。

文中全部星期表述核对无误（抽签 12 月 6 日周日；Scala 12 月 7 日周一；Immacolata 12 月 8 日周二；Sarà Sanremo 12 月 11 日周五；德比/Santa Lucia 12 月 13 日周日；第 15 轮 12 月 14 日周一；市场 12 月 1 日周二；Torino FF 闭幕 12 月 2 日周三；Under-30 预映 12 月 4 日周五；BookCity 闭幕 11 月 29 日周日；第 13 轮周一比赛 11 月 30 日周一；Monza–Fiorentina 11 月 23 日周一；manovra 委员会截止 12 月 16 日周三；圣诞返校 2027 年 1 月 7 日周四；Gubbio 灯亮至 2027 年 1 月 10 日周日；圣诞市场 Trento 11 月 20 日周五、Aosta 11 月 21 日周六、Verona 11 月 20 日周五、Bolzano 11 月 27 日周五）。

## 门禁逐项结果（本轮独立重跑，非复用 fix2 日志；日志见 scratch-it-zh-cn-round3/）

| 门禁 | 结果 |
|---|---|
| freeze.py baseline（版内自复现） | **8/8 byte-identical**，rc 0（p1 `cc853642…`、p2 `80dd9ea5…`、p3 `a67920f7…`、p4 `ba0ca2f8…`、p5 `eec4a90a…`、p6 `d4de4510…`、p7 `21553d22…`、p8 `522b1977…`（fix2 新值）；核心 SVG 前后重哈希未动） |
| freeze.py diff（核心 vs 版内 SVG） | **rc=0**。新增 CJK 2476 字（与 FIX2-LOG 一致，round2 为 2450，+26 恰为 fix2 三句中文）、新增拉丁串 260（round2 为 246，+14）。增量**全部集中在 P2/P4/P6**——恰好是核心 fix9 改动的 3 页：p2 −26→−28、p4 +47/−23→+56/−38、p6 +38/−24→+42/−31；p1/p3/p5/p7 与 round2 的 diff 值逐页相同；p8 +721→+728 为 fix2 自身 P8 中文新增的拆分串。原因：核心 build 15 在这 3 页加了 5 句正文 + 随之重排（reflow），版内仍是旧核心文本，旧行与新核心行不再逐行对应，diff 计数随之上升。版内自身 freeze baseline 8/8 证明版内无漂移；增量是核心侧移动的回声，不是版内新内容（与 it-de round3 的 381→394 同一模式） |
| p8.py extract（版内 P8 SVG） | **150/150 记入**，rc 0 |
| p8.py compare（核心 vs 版内 P8） | **CLEAN**，missing=[]，extra=[]，keydiff=**[150]**（仅 Q150 开放题合法适配） |
| occlusion_audit.py（版内 svg） | 自检 OK（6 类植入全触发，干净对照静默）；**0 flags**（版内 0，core 0，NEW vs core 0） |
| boxtitle_check.py（版内） | **0 DEFECT**，24 标题，228 正文行，0 OBSERVE，0 marginal |
| spill_sweep.py（版内） | **0 SPILL**，29 框，86 候选，全 OBSERVE |
| print/web 文字层逐页一致 | `pdftotext -layout` 逐字节一致（各 99,790 B）；plain `pdftotext` 各 44,759 B 逐字节相同；PyMuPDF 各 91,073 B，8 页逐页相等 |
| P8 最小字号 | 印刷与网页均为 **9.75 pt**（等于 SOP §1.1 下限）；各 840 spans，低于 9.75pt 的 span 各 0 个 |
| .text.md 答案附录 | **150 条，150 distinct**，missing=[]，extra=[]；fix2 三处中文 + round2 关闭项（6ª / 100 / 117–119 / 无繁体階）核查全 true（见门禁日志；"6ª in print/web PDF" 两项初版脚本误报 false，见下节核查说明） |
| 门禁副作用核查 | 门禁前后 8 个 SVG sha256 全 OK（`svg-round3-before.sha` 校验通过，after==before）；未运行 `dump_reg.py`（round1 已证实其重写 SVG 的副作用）；未改任何生产文件 |

### 核查说明：两处脚本误报，已以 pdftotext 为准纠正（非产物问题）

1. 门禁脚本的 PyMuPDF 检查 "6ª in print/web PDF" 初报 false——**脚本 bug**：脚本在去空白后的文本里搜带空格的短语 `"6ª con 9,214 punti"`，必然搜不到。pdftotext 为准：两 PDF 的 raw 与 -layout 提取中 "Nel ranking stagionale l'Italia è 6ª con 9,214 punti." 各在位（"6ª" 每文件 3 处），"7ª" 每文件 0 处。P6 卡片目检亦见 "6ª" 清晰在位。
2. `verify_answers.py` 的 MC 循环漏了 Q7——脚本解析碰撞：积分榜 "7. Juventus — 21 punti" 行覆盖了题干字典的 Q7 条目；Q7 已由目检核对（题干 "Il sorteggio è... A. lunedì · B. domenica · C. sabato"，键 B domenica ✓，P1 卡片亦可见）。

## 8 卡目检记录（`cards/*.png`，fix2 后 2026-12-05 07:28 渲染，逐张看过）

| 卡 | 所见 | 结论 |
|---|---|---|
| p1-prima | 刊头、横幅、头条、双栏导读、ADESSO TU 1–6、LA SETTIMANA 日程框、IN QUESTO NUMERO、LA PAROLA、球场照片 + 说明、LA DOMENICA DEL 13、IN BREVE 三条、QUIZ LAMPO 7–10；页脚 "第1版／共8版" | 无溢出/重叠/压字。IL GIRONE (TO-FILL) 框在位（见 TO-FILL 登记） |
| p2-vita | Gubbio 18.20 三处；Zajicek 画 + 说明；译注框 "il ponte · le ferie · il patrono · la casetta · il presepe · l'albero di Natale" 完整；练习 A–D 齐全；页脚 "第2版／共8版" | 无溢出/重叠/压字；"E a scuola? Lunedì 7 dicembre le" 接下栏续句，属正常分栏（O-3，核心沿袭）；E TU? 框中文三行末行 "者来信栏。"句号已依附 |
| p3-cultura | Verdi 肖像 + 说明；Santa Lucia、Torino FF（TO-FILL 可见）、BookCity；练习 A–D（29–46） | 无溢出/重叠/压字 |
| p4-sport | Nazionale 老照片 + 说明；积分表（Lazio 35、Roma 33、Inter 32、Como 29、Milan 27、Frosinone 23、Juventus 21）；第 15 轮赛程表（10 场）；练习 A–D（47–64）；译注框 "la capolista · il pareggio · la rimonta · il girone · i rigori" | 无溢出/重叠/压字。译注词见 R3-1 |
| p5-giovani | Mina 1960 照片 + 说明；TO-FILL 可见；练习 A–D（65–82），Q80 题干意大利语目检确认 | 无溢出/重叠/压字。页中留白较大，属版式，非缺陷 |
| p6-approfondimento | UEFA 框 "Nel ranking stagionale l'Italia è **6ª** con 9,214 punti."；条形图与积分一致、长度成比例；"La 6ª giornata di Champions è l'8 e il 9 dicembre；giovedì 10 dicembre tocca a Europa League e Conference League"；"PROPOSTA ≠ LEGGE" 注；练习 83–100 | 无溢出/重叠/压字；中栏译注框下留白较大，属版式（O-8） |
| p7-lingua | 语法三栏（futuro / congiuntivo / periodo ipotetico）、ERRORI TIPICI 4 项（均已标出）、LA PAROLA、LETTERE DEI LETTORI（编辑示例）、FRASI DELLA SETTIMANA 8 句附页码、Manzoni 肖像 + 说明、LA PROSSIMA SETTIMANA 框（含 12 月 16 日两片） | 无溢出/重叠/压字 |
| p8-valutazione | 150 题练习 A–H、答案区全 150 条；附录 137/138/140 中文放大核对通过（见 R3-2）；Q150 注 "范文（91 词）"；Vermeer 图 + 说明 | 无溢出/重叠/压字 |

## TO-FILL 登记（与 round1/2 一致，7 处，5 项，未变；只登记，不填数）

版内 `.text.md` 共 7 处标记，5 项（行号与 round2 相同）：

1. P1 欧元 2028 分组——抽签后分组、赛程、意大利首战（`text.md:43、45`）。抽签为 12 月 6 日 18:00，**尚未开奖**。
2. P4 意甲第 13 轮周一两场——Lecce–Atalanta 18.30、Cagliari–Milan 20.45（`text.md:405、435`）。比赛已于 11 月 30 日踢完，结果现已可查（round2 已登记现已知 1–2、0–1，本轮只登记、不填数）。
3. P4 Coppa Italia 16 强——Inter–Genoa（12 月 1 日）、Como–Cremonese（12 月 2 日）、Juventus–Sassuolo（12 月 3 日）（`text.md:411`）。三场均已踢完，结果现已可查，本轮只登记、不填数。
4. P3 Torino Film Festival 获奖者——三项竞赛获奖者（`text.md:311`）。电影节已于 12 月 2 日闭幕，获奖者现已可查，本轮只登记、不填数。
5. P5 Sarà Sanremo 胜者 + 23 Big——周五胜者与 23 位 Big（`text.md:435、539`）。12 月 11 日揭晓，**尚未揭晓**。

按 round2 与 it-de round3 的先例，TO-FILL 待填登记为已知待办、不计为本轮新问题；填数后须重跑全部门禁再做一轮校对。

## 事实外核摘要（本轮未新增外核；复核 round1/2 结论无误）

- **UEFA 赛季排名**：round2 新鲜外核支持 6ª（Football Italia 2026-11-26，MD5 后：意大利第 6，9.214 分）；本轮三产物 + 卡片均印 6ª，✓ 正确。
- **下期预告电影**：round2 新鲜外核确认 Avengers: Doomsday 与 Dune – Parte Tre 均 2026 年 12 月 16 日在意大利上映，✓。
- 其余事实（意甲第 13 轮比分与积分榜、第 15 轮赛程、欧冠第 5 轮、斯卡拉《奥泰罗》、Sarà Sanremo、TotoFestival、博尔查诺市场、预算法案数字、锡拉库萨圣露西娅、BookCity、古比奥）round1 已逐项外核通过；本轮重读全文未发现与之矛盾的新表述，不再重复外核。

## 已知非问题（复核确认，不计问题）

- P1 日程 "GIO 10 — Coppe europee: Juventus, Milan e Atalanta in campo" 与本期自洽（P4 欧冠球队为 Como/Napoli/Inter/Roma，Juve/Milan/Atalanta 踢周四欧联/欧协联），无矛盾。
- P2 第 1 栏末行 "E a scuola? Lunedì 7 dicembre le" 断在冠词后、续于第 2 栏（KIT 已披露为核心沿袭的悬行）；卡片目检确认存在，非本版新缺陷。
- P3 "la Prima Diffusa … in circa 40 luoghi di Milano"，一信源作 "oltre 30 istituzioni culturali"——数字口径软差异，未记为问题。
- P6 中栏译注框下大片留白、P5 页中留白较大，属版式留白，非缺陷。
- P8 阅读 C 段 Anna 在罗马准备 cuccìa（西西里菜）——属构造练习文本，非事实主张。
- P7 ERRORI TIPICI 三处故意错星期教学例（Lunedì 1º dicembre、Sabato 13 dicembre）为教学用例，正文已正确纠正（12 月 1 日为星期二，12 月 13 日为星期日），不计问题。P7 B2 栏 "Se avrei tempo" 为教学用例错句，正文已纠正，不计问题。
- LETTERE DEI LETTORI 明确标注"编辑部示例：截稿时未收到真实来信"，无伪造读者来信。
- 未发现内部结构语义外泄（无周次/语言代码、仓库链接、SOP/proofread 等内部流程词）；8 页页眉/页脚、级别标（A2/A2→B1/B1/B2）、页码（第 1–8 版／共 8 版）齐全一致。
- 红线扫描：Ucraina / Russia / Putin / guerra / Zelensky / NATO / "Stati Uniti" / Cina 各 0 命中；无国际政治内容（manovra 为意大利国内政治，允许）。
- ABSTRACT.txt：单行中文（259 B），无 ASCII 引号，与 round2 全文一致。

## 工作文件

- 本报告：版内 `proofread-round3.md`（唯一写入的生产文件）。
- 门禁与核查日志：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-zh-cn-round3/`（`gates-round3.json` / `gates-round3.log` / `freeze-diff-zh-cn.json` / `p8-extract-zh-cn.json` / `p8-compare-zh-cn.json` / `occlusion-zh-cn.json` / `boxtitle-zh-cn/` / `spill-zh-cn/` / `freeze-baseline/` / `run-gates-round3.py` / `nota_check3.py` / `nota_check3.log` / `verify_answers.py` / `verify_answers.log` / `q-table.txt` / `print.txt` / `web.txt` / `print-raw.txt` / `web-raw.txt` / `svg-round3-before.sha` / `p8-appendix-137-140-crop.png`）。

## 工作纪律

- 未改任何生产文件（除本报告）；未渲染、未跑 lint、未跑 lint --write、未做 git 操作、未碰其他版/其他周、未取锁、未碰 rebase 状态。
- 未运行 `dump_reg.py`（round1 已证实其重写 SVG 的副作用）；门禁前后 SVG sha256 校验全过。
- freeze baseline 复用 round1 scratch 下的既有 build-copy 做重跑（只读，mtime 仍为 2026-12-05 01:31，未改动）；基线 8/8 通过，核心 SVG 前后重哈希未动。

## 结论

**未定稿。** fix2（round2 P-07，附录 137/138/140 补中文）已在源码/SVG/print/web/.text.md 五层全部真实落地；本轮全量重读 + 逐题复核 + 8 卡目检 + 机械门禁独立重跑**未发现任何新问题**（门禁全绿：freeze baseline 8/8、p8 CLEAN keydiff=[150]、occlusion 0、boxtitle 0、spill 0、print/web 文字层逐页一致、P8 9.75pt；150 题 0 错配；日期星期全对；红线 0 命中）。
唯一未决项是 R3-1（Nota 词汇 5 词不在**本版**课文正文：P2 il presepe；P4 il pareggio、la rimonta、il girone；P6 la copertura），与核心 build 14 状态完全相同、无变化；其中 P-05「il girone」经专项核实仍仅见于 P4 译注行本身。核心侧 fix9 已修好（build 15，5 句逐句核实在核心 text.md，SHA 与 FIX9-LOG 一致），但本版尚未同步。下一步：it-family sync（协调员另派）把 build 15 同步到本版并重渲染，之后再做一轮全量校对（round4）至零问题才算定稿。
