# 校对报告 · 第 3 轮 — 2026-w50-it-de

- 版：2026-w50-it-de（目标语意大利语，读者母语德语）
- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对员：独立校对，第 3 轮（怀疑视角，不采信旧结论；round1/2 结论仅作待复核线索）
- 校对日期：2026-12-05（UTC）
- 核心对照：core-it build 15（本轮校对期间核心由 fix9 从 build 14 升至 build 15；本版 fan-out 仍基于旧核心，见 R3-1）
- **结论：未定稿（NOT FINAL）—— fix2（R2-2，Q18）五层全部真实落地；本轮全量重读、逐题复核、8 卡目检、机械门禁重跑均未发现新问题；但 R2-1（Nota 词汇 5 词不在本版课文正文）仍未决——核心侧 fix9 已修好（build 15，5 句已进核心正文，本轮逐句核实），本版尚未同步（it-family sync 另派），按 round2 口径 R2-1 未决即本版不能定稿。门禁全绿不等于定稿。**

## 产物指纹（本轮实测，与任务书给定值逐字节核对一致）

| 产物 | 大小 | SHA-256（全） | 核对 |
|---|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-it-de.pdf` | 12,073,925 B | `08012f6fd80e2b138414ae463d59ce453cf827af6baf6196ba8c0a17641857cd` | ✓ 与任务书一致 |
| 网页 PDF `La-Lucerna-VOL7-it-de-web.pdf` | 1,074,546 B | `e0334a4f04be74e3ba7c9857d397904572d6ca1375f92338aee531a5999ad1eb` | ✓ 与任务书一致 |
| 文本 `2026-w50-it-de.text.md` | 44,999 B / 1323 行 | `d2cc55cb3e38b8bc96662ab40cfe98a3bd027f87a94a01c3e811e752f45ee824` | ✓ 与任务书一致 |

两份 PDF 均为 8 页，1462.5×2025 pt。`pdftotext -layout` 输出逐字节一致（各 100,673 B）；plain `pdftotext` 亦逐字节一致（各 45,796 B，较 fix1 的 45,787 B 恰多 9 B，即 "(andare)"）；PyMuPDF 逐页文本亦逐页相等（各 93,984 B）。

## R3-2. fix2（R2-2，Q18）五层落地复核：全部落地 ✓

fix2 唯一改动：`content12.py:243` 题干加 "(andare)" 提示，键 "andiamo" 未动。五层逐层核实：

| 层 | 核实 |
|---|---|
| 源码 | `content12.py:243` = `"Noi ___ (andare) al mercatino di Bolzano."`；`:242` 键仍为 `"andiamo", "andare: noi andiamo al mercatino"`；旧题干 `"Noi ___ al mercatino di Bolzano."` 在版内源码 0 命中 |
| SVG | `svg/p2-vita.svg` 含新题干 1 处；`svg/p8-valutazione.svg` 含 "andiamo" 1 处（键未变） |
| print PDF | 新题干 1 处，旧题干 0 处；答案 18 仍为 andiamo |
| web PDF | 新题干 1 处；与 print 文字层逐页一致（上节），旧题干亦 0 处 |
| .text.md | 第 18 题题干为 `"18. Noi ___ (andare) al mercatino di Bolzano."`；答案 `"18. andiamo — andare: noi andiamo al mercatino"`；旧题干 0 命中 |

- 体例：与 P3 练习 C 一致（Q40 "(aprire)"、Q41 "(andare)"、Q42 "(portare)"、Q43 "(chiudersi)"），歧义消除——"siamo" 不再是合法答案（题干已指定 andare）。
- 改动范围纪律：版内仅 `content12.py` 在 fix2 时段被改（mtime 2026-12-05 07:10）；`content34.py` / `content56.py` / `content7.py` / `content8.py` 均未动。仅 p2 SVG 变化（`f2ca56a4…`），其余 7 个 SVG 与 round2 值逐字节一致。
- 注：核心 `content12.py:243` 仍为旧题干（无 "(andare)"，instr="Completa"）——fix2 是版内-only，符合任务书；核心 fix9 亦未动 Q18（其 FIX9-LOG §8 仍把 R2-2 标记为待协调员另派，不知 fix2 已在版内修好——无冲突，本版 Q18 已修）。

## R3-1. R2-1（Nota 词汇 5 词不在本版课文正文）仍未决——归属 core-it fix9 + 待 it-family sync

### 在本版：5 词仍全部不在课文正文（与 round2 完全相同，未变）

本轮用与 round2 完全相同的脚本方法复核（`nota_check3.py`，即 round2 `nota_check2.py` 原样复制：先剔除词汇表行本身、词形按单复数变体匹配、只查 `# Page N` 到 `ESERCIZI` 之间的课文段）：

| 页 | 词汇表行 | 仍不在课文正文的词 | 该词在本版仅出现于 |
|---|---|---|---|
| P2 | il ponte · le ferie · il patrono · la casetta · **il presepe** · l'albero di Natale | **il presepe** | 词汇表行 + 练习 D（25–28 配对）+ 答案 27 + P8 练习 F（141–144）/答案 143 |
| P4 | la capolista · **il pareggio** · **la rimonta** · **il girone** · i rigori | **il pareggio**、**la rimonta**、**il girone** | 词汇表行 + 练习 B（52–55 配对）+ 答案 52–55；"il girone" 本页除词汇表行外 0 出现（见 P1、P7） |
| P6 | l'emendamento · lo scaglione · il relatore · **la copertura** · il deficit | **la copertura** | 词汇表行 + 练习 D 词库 + Q95 题干（复数 le coperture）/ Q99 + 答案 99 |

- 其余词汇表词全部在正文（P1、P3、P5、P6 其余词与 round2 结论一致）。
- 脚注：脚本对 P5 "finalista" 报 MISSING 是**脚本变体逻辑的已知局限，非新发现**——该词为阳性 -a 名词（il finalista → i finalisti），脚本只生成 finaliste（阴性复数），不生成 finalisti；正文本有 "i sei finalisti cantano un brano inedito"（P5 首段），故 finalista 不在 R2-1 名单内（round2 同样以手工核实确认 P5 无问题）。
- "il pareggio" 与正文 "in caso di parità" 是两个不同的词（parità ≠ pareggio），不计入；Q64 动词 "ha pareggiato" 属练习层，亦不计入。

### 在核心侧：fix9 已修好（build 15，本轮逐句独立核实）

核心 fix9（`scratch-core-it-fix9/`，FIX9-LOG.md 2026-12-05）在本轮校对期间完成：核心源码 `content12.py:170` / `content34.py:123,125,126` / `content56.py:125` 各补一句，核心重渲染为 build 15（print `fe6d5bca…` 12,066,367 B、web `a64d2834…` 1,067,129 B、text `e2950970…` 44,023 B——三值与 FIX9-LOG 逐字节核对一致）。本轮在核心 print PDF（空白归一化文本）中逐句核实 5 句全部在位：

| 词 | 核心 build 15 补入正文的句子 | 核实 |
|---|---|---|
| il presepe（P2） | "In molte piazze c'è anche il presepe, con le statuine e le luci." | 核心 PDF ×1 ✓ |
| il pareggio（P4） | "…Sassuolo–Napoli 0–0 — due pareggi senza gol."（复数 pareggi，复数变体按 round7 已接受口径计入） | 核心 PDF ×1 ✓ |
| la rimonta（P4） | "La Roma, seconda a due punti, sogna la rimonta sulla Lazio capolista."（35−33=2，与已核积分一致） | 核心 PDF ×1 ✓ |
| il girone（P4） | "Domenica 6 dicembre, a Belfast, l'Italia scopre il girone di Euro 2028: i dettagli sono a pagina 1." | 核心 PDF ×1 ✓ |
| la copertura（P6） | "Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti."（首句即 round2 建议的修法） | 核心 PDF 在位 ✓ |

- 核心 build 15 门禁据 FIX9-LOG 全绿（freeze 8/8、p8 150/150 CLEAN keydiff=[]、occlusion 0、boxtitle 0、spill 0、P8 9.75pt）；核心仍须独立 round 8 校对（FIX9-LOG §11）。
- **本版下一步（非本轮可做）：it-family sync（FIX9-LOG §8 明示另派）——把 build 15 核心同步到 11 个 it-* 版、重渲染，本版再做一轮全量校对（round4）至零问题才算定稿。** 在同步完成前，本版的 R2-1 保持未决。

## 门禁逐项结果（本轮独立重跑，非复用 fix2 日志；日志见 scratch-it-de-round3/）

| 门禁 | 结果 |
|---|---|
| freeze.py baseline（版内自复现） | **8/8 byte-identical**，rc 0（p1 `2929688f…`、p2 `f2ca56a4…`（fix2 新值）、p3 `9813b425…`、p4 `f0715e2a…`、p5 `c4053ae4…`、p6 `dd534e73…`、p7 `26d40b8e…`、p8 `277b2617…`；除 p2 外与 round2 一致） |
| freeze.py diff（核心 vs 版内 SVG） | 新增 CJK 44（全 U+3000 全角空格）；新增 Latin **394**（见下节增量说明，非版内漂移） |
| p8.py extract（版内 P8 SVG） | **150/150 记入**，rc 0 |
| p8.py compare（核心 vs 版内 P8） | **CLEAN**，missing=[]，extra=[]，keydiff=**[150]**（仅 Q150 开放题合法适配） |
| occlusion_audit.py（版内 svg） | 自检 OK（6 类植入全触发，干净对照静默）；**0 flags**（版内 0，core 0，NEW vs core 0） |
| boxtitle_check.py（版内） | **0 DEFECT**，24 标题，207 正文行，0 OBSERVE，0 marginal |
| spill_sweep.py（版内） | **0 SPILL**，29 框，61 候选，全 OBSERVE |
| print/web 文字层逐页一致 | `pdftotext -layout` 逐字节一致（各 100,673 B）；plain `pdftotext` 各 45,796 B 逐字节同；PyMuPDF 各 93,984 B，8 页逐页相等 |
| P8 最小字号 | 印刷与网页均为 **9.75 pt**（等于 SOP §1.1 下限） |
| .text.md 答案附录 | **150 条，150 distinct**，missing=[]，extra=[]；20 项修复字符串核查全 true（fix1 14 项 + Q18 3 项 + print/web 3 项，见门禁日志） |
| 门禁副作用核查 | 门禁前后 8 个 SVG sha256 全 OK（`svg-round3-before.sha` 校验通过，after==before）；未运行 `dump_reg.py`（round1 已证实其重写 SVG 的副作用）；未改任何生产文件 |

### freeze diff 增量说明（381 → 394，不是版内问题）

- fix2 时 Latin 新增 381（较 round2 的 380 多 1：Q18 新题干串）。本轮 394（+13），removed 亦 330 → 355（+25）。
- 增量**全部集中在 P2/P4/P6**——恰好是核心 fix9 改动的 3 页：added P2 +1、P4 +9、P6 +4；removed P2 +3、P4 +15、P6 +7；P1/P3/P5/P7/P8 与 round2 的 diff 值逐页相同。
- 原因：核心 build 15 在这 3 页加了 5 句正文 + 随之重排（reflow），版内仍是旧核心文本，旧行与新核心行不再逐行对应，diff 计数随之上升。版内自身 freeze baseline 8/8（上表）证明版内无漂移；增量是核心侧移动的回声，不是版内新内容。

## 150 题核对（本轮全文重读 + 逐题复核摘要）

- 编号连续性：P1–P7 练习 1–112、P8 练习 113–150，无缺号、无重号；P8 答案区 1–150 全；目录（P1 IN QUESTO NUMERO）页码与级别与实际各版一致（P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2→B2、P8 tutti）。
- 配对题坐标：P2（25=c、26=a、27=d、28=b）、P4（52=d、53=a、54=c、55=b）、P8（141=b、142=d、143=c、144=a）——题面定义与答案键逐项一致。
- 算术：Q85 35−33=2 ✓；Q86 33+32=65 ✓；积分表 P4 与 P6 条形图一致（Lazio 35、Roma 33、Inter 32、Como 29、Milan 27、Frosinone 23、Juventus 21；P6 条形长度与数值成比例）；15ª 赛程表 10 场齐全（11–14 日，VEN/SAB/DOM/LUN 各日场次与日期星期一致）。
- 语法键抽查：Q93 cambi、Q94 voti、Q95 trovi、Q96 decida（congiuntivo presente）；Q101 giocherà、Q102 vedremo、Q103 vincerà、Q104 B；Q105 porti、Q106 vinca、Q107 sia、Q108 B；Q109 cambierebbero、Q110 leggeremmo、Q111 avessi、Q112 B；Q56 più、Q57 meno、Q58 più bella、Q59 meglio；Q60 ha vinto、Q61 ha segnato、Q62 sono arrivati、Q63 abbiamo guardato、Q64 ha pareggiato；Q76 vedremo、Q77 ci sarà、Q78 canteranno、Q79 durerà；Q40 ha aperto、Q41 è andata、Q42 portava、Q43 si è chiusa。MC 字母键与题干选项一致。
- Q18 复核：题干现带 "(andare)"，键 andiamo 唯一；同组 Q16 sono / Q17 apre / Q19 accendiamo / Q20 dura 均与正文一致（Q19 "la seconda candela dell'Avvento"：2026 年将临期第二主日确为 12 月 6 日）。
- Q150 范文实数 **91 词**（80–100 要求内，本轮脚本重数），与 P8 注 "91 Wörter" 一致。
- P7 FRASI 8 句全部逐字见于本期课文，页码引用正确（P1、P2、P2、P3、P4、P5、P6、P6）。P7 ERRORI TIPICI 4 项故意错误均已标出（La→Il sorteggio；Non serve→Non servono le ferie；Lunedì 1º→Martedì；Sabato 13→Domenica）。
- 目标语拼写/重音/性数/变位/标点：全文逐版精读，未发现新增错误（除 R3-1）。抽查：ventiquattresimo / ventitré / 13ª / 12ª / 15ª / 44ª / 28º / 24º / 6.558 / 30,7% / 146,3 / 9,214 / l'8 e il 9 dicembre 均正确。
- P5 练习 B 词库单复数提示："Achtung: Einige Wörter stehen im Plural."——Q70 需 finalisti、Q75 需 canzoni，与词库单数形对应正确，非错误。

## 日期星期表（本轮重验，`TZ='Europe/Rome' date -d`，2026-12-05）

2026-12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-01 周二、12-02 周三、12-03 周四、12-04 周五、11-27 周五、11-29 周日、11-30 周一、11-23 周一、12-16 周三、12-18 周五、12-30 周三、12-31 周四、2027-01-07 周四、2027-01-10 周日、1976-12-07 周二、2027-02-16 周二、2027-02-20 周六、2027-11-22 周一、2027-11-28 周日、2026-10-15 周四、2026-10-28 周三。

文中全部星期表述核对无误（抽签 12 月 6 日周日；Scala 12 月 7 日周一；Immacolata 12 月 8 日周二；Sarà Sanremo 12 月 11 日周五；德比/Santa Lucia 12 月 13 日周日；第 15 轮 12 月 14 日周一；市场 12 月 1 日周二；Torino FF 闭幕 12 月 2 日周三；Under-30 预映 12 月 4 日周五；BookCity 闭幕 11 月 29 日周日；第 13 轮周一比赛 11 月 30 日周一；Monza–Fiorentina 11 月 23 日周一；欧冠第 5 轮 11 月 24–25 日周二至周三；manovra 委员会截止 12 月 16 日周三；圣诞返校 2027 年 1 月 7 日周四；Gubbio 灯亮至 2027 年 1 月 10 日周日；圣诞市场 Trento 11 月 20 日周五、Aosta 11 月 21 日周六、Verona 11 月 20 日周五、Bolzano 11 月 27 日周五）。

## 事实外部核实（本轮新查两项，关闭 round1 遗留未核实项）

- **圣诞市场开市日期（本轮新查）：正确。** 多家 2026 年市场指南一致：Trento 11 月 20 日、Aosta 11 月 21 日、Verona 11 月 20 日、Bolzano 11 月 27 日、Milano Piazza Duomo 12 月 1 日——与 P2 正文逐字相符。
- **欧战 12 月 10 日周四（本轮新查）：正确。** UEFA 官方：Europa League 第 6 轮 12 月 10 日、Conference League 第 5 轮 12 月 10 日（UEFA.com 赛程页 + UEFA 官方赛历 PDF）。P6 "giovedì 10 dicembre tocca a Europa League e Conference League" 正确；P1 LA SETTIMANA "GIO 10 — Coppe europee: Juventus, Milan e Atalanta in campo" 亦正确——Juventus 欧联客场对 Hapoel Be'er Sheva、Milan 欧联主场对 Sunderland、Atalanta 欧协联客场对 Riga FC，三场均在 12 月 10 日。
- 其余事实抽查复核 round1/2 结论无误：意甲第 13 轮 8 场比分与积分、Monza–Fiorentina 3–0、欧冠第 5 轮比分与积分、Euro 2028 抽签（12 月 6 日周日 18:00 Belfast；54 队、12 组；意大利头号种子避开所列 11 队）、Scala Prima（12 月 7 日周一 18:00、《Otello》、Chung/Michieletto/Jagde/Buratto/Salsi；1976 年首个电视转播 Prima 同样《Otello》）、Santa Lucia（Siracusa pontificale 10.30、processione 15.00、银像 1599 年）、Sarà Sanremo（6 位决赛选手及曲目、胜者由音乐委员会选定、无 televoto、Sanremo 2027 为 2 月 16–20 日）、TotoFestival（Emma Marrone 30.7%、Alfa 22.8%、Jalisse 22.5%）、manovra（6,558 条修正案、约 700 条 segnalati、DPB 10 月 15 日、CdM 10 月 28 日、约 260 亿欧元、157 条、Irpef 33% 至 55,000 欧元、forfettario 100,000 欧元、卫生基金 1,463 亿欧元）、BookCity（第 15 届、537 场、下届 2027 年 11 月 22–28 日）、Bolzano 市场（112 个 casette、11 月 27 日起）、《I Swear》意大利上映 12 月 9 日周三、UEFA 赛季排名 6ª（成品 PDF 现印 6ª，正确）、下期预告 12 月 16 日两片意大利上映正确。
- 未独立再核实（记为未核实，非问题）：DPB 10 月 15 日送达日期的原始文件；14 个停课实体（12 大区 + Trento/Bolzano）的官方口径（14+7=21 的实体数自洽）；教宗 12 月 8 日 16:00 在 Piazza di Spagna；Mina 1960 / Verdi / Manzoni / Vermeer 图片说明。

## round1 问题 8 状态：仍关闭

- 核心源码与已发货产物一致（round2 已关闭）；核心 build 15 重渲染后无新增不一致（本版 freeze baseline 8/8 佐证）。

## 红线扫描

全文检索 Ucraina、Russia、Putin、guerra、Geopolitica、Trump、Israele、Palestina、Gaza、Kyiv/Kiev、"Stati Uniti"：新版 `.text.md` **0 命中**。无国际政治内容（manovra 为意大利国内政治，允许；Scala/Sanremo/体育为文化/体育）。

## TO-FILL 登记（与 round1/2 一致，7 处，5 项，未变）

版内 `.text.md` 共 7 处标记，5 项（与核心 build 14 一致；核心 build 15 因补句行号后移，本版行号未变）：

1. P1 欧元 2028 分组——抽签后分组、赛程、意大利首战，印前填入。
2. P3 Torino Film Festival 获奖者——三项竞赛获奖者，印前填入。
3. P4 意甲第 13 轮周一两场——Lecce–Atalanta 18.30、Cagliari–Milan 20.45，印前填入结果。
4. P4 Coppa Italia 16 强——Inter–Genoa（12 月 1 日）、Como–Cremonese（12 月 2 日）、Juventus–Sassuolo（12 月 3 日），印前填入结果。
5. P5 Sarà Sanremo 胜者 + 23 Big——周五胜者与 23 位 Big，印前填入。

## ABSTRACT.txt

德语单行，无 ASCII 双引号 ✓（与 round2 同文，未变）："La Lucerna italienische Wochenzeitung VOL.7: die Auslosung der Euro 2028, Otello an der Scala, das lange Wochenende zu Mariä Empfängnis, Serie A, Sanremo Giovani und das Haushaltsgesetz — 8 Seiten, Niveau A2–B2, 150 Übungen mit Lösungen. Italienisch lernen mit Nachrichten."

## 8 卡目检记录（`cards/*.png`，fix2 后 2026-12-05 07:18 渲染，逐张看过）

| 卡 | 所见 | 结论 |
|---|---|---|
| p1-prima | 刊头、横幅、头条、双栏导读、ADESSO TU 1–6、LA SETTIMANA 日程框、IN QUESTO NUMERO、LA PAROLA、球场照片 + 说明、LA DOMENICA DEL 13、IN BREVE 三条全意大利语、QUIZ LAMPO 7–10；页脚 "Seite 1 von 8" | 无溢出/重叠/压字 |
| p2-vita | **Q18 现为 "Noi ___ (andare) al mercatino di Bolzano."**（B 组第 3 题，一行排满、无折行、无溢出）；Gubbio 18.20 三处；Zajicek 画 + 说明；Nota 框 "il ponte · le ferie · il patrono · la casetta · il presepe · l'albero di Natale" 完整；练习 A–D 齐全；页脚 "Seite 2 von 8" | 无溢出/重叠/压字；Q18 修复在卡片上可见。"E a scuola? Lunedì 7 dicembre le" 接下栏续句，属正常分栏，非截断 |
| p3-cultura | Verdi 肖像 + 说明；Santa Lucia、Torino FF（TO-FILL 可见）、BookCity；练习 A–D（29–46）；练习 C 体例可见（Q40 "(aprire)"、Q41 "(andare)"、Q42 "(portare)"、Q43 "(chiudersi)"），与 Q18 新体例一致 | 无溢出/重叠/压字 |
| p4-sport | Nazionale 老照片 + 说明；积分表（Lazio 35、Roma 33、Inter 32、Como 29、Milan 27、Frosinone 23、Juventus 21）；第 15 轮赛程表（10 场）；练习 A–D（47–64）；Nota 框 "la capolista · il pareggio · la rimonta · il girone · i rigori" | 无溢出/重叠/压字。Nota 词见 R3-1 |
| p5-giovani | Mina 1960 照片 + 说明；TO-FILL 可见；练习 A–D（65–82），Q80 题干意大利语目检确认 | 无溢出/重叠/压字。页中留白较大，属版式，非缺陷 |
| p6-approfondimento | UEFA 框 "Nel ranking stagionale l'Italia è **6ª** con 9,214 punti."；条形图与积分一致、长度成比例；"La 6ª giornata di Champions è l'8 e il 9 dicembre；giovedì 10 dicembre tocca a Europa League e Conference League"（本轮新验正确）；"PROPOSTA ≠ LEGGE" 注；练习 83–100 | 无溢出/重叠/压字 |
| p7-lingua | 语法三栏（futuro / congiuntivo / periodo ipotetico）、ERRORI TIPICI 4 项（均已标出）、LA PAROLA、LETTERE DEI LETTORI（编辑示例）、FRASI DELLA SETTIMANA 8 句附页码、Manzoni 肖像 + 说明、LA PROSSIMA SETTIMANA 框（含 12 月 16 日两片，已核实正确） | 无溢出/重叠/压字 |
| p8-valutazione | 150 题练习 A–H、答案区全 150 条、分隔符 "— SEITE N —"×8；Q45、Q134 意大利语键目检确认；答案 18 "andiamo – andare: noi andiamo al mercatino" 在位、键未变；Q150 注 "(offene Aufgabe, Mustertext unten) – Mustertext in Kasten H (91 Wörter)" 与页脚间有空隙、未压页脚线；Vermeer 图 + 说明 | 无溢出/重叠/压字。P8 KIT 所记 FLOW OVERFLOW 警示（Q150 注）目检未兑现：注记与页脚间有空隙，属 KIT 已裁定良性 |

## 已知非问题（复核确认，不计问题）

- `adjudicate_it_A.py` FAIL `['content8.py']`：系 fix1 ⑤ 有意改动的预期后果（`content8.py:131` SEITE vs PAGINA 反向还原），不计问题。
- `run.py` P8-keys FLOW OVERFLOW 警告：KIT 已裁定良性；P8 卡片目检确认 Q150 注记完整、与页脚间隔清晰。
- Q150 键差异（"(offene Aufgabe, Mustertext unten)" vs 核心 "✓"/"(tema aperto, testo modello sotto)"）为合法开放题适配，不算问题（p8 compare keydiff=[150] 唯一项）。
- P1/P7 LA PAROLA 第二句德语、P7 FRASI / ERRORI TIPICI 德语注释：属讲解层，非问题。
- Q40/Q42 时态练习（passato prossimo / imperfetto 作语法练习）：可接受，非问题。
- "Prima Diffusa circa 40 luoghi" vs 某来源 "oltre 30 istituzioni"：不同计量单位，仅观察。
- P5 页中留白较大：版式，非缺陷。
- nota_check3 对 P5 "finalista" 的 MISSING 标记：脚本变体逻辑局限（见 R3-1 脚注），正文有 "i sei finalisti"，非问题。

## 工作文件

- 本报告：版内 `proofread-round3.md`（唯一写入的生产文件）。
- 门禁与核查日志：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-de-round3/`（`gates-round3.json` / `gates-round3.log` / `freeze-diff-de.json` / `p8-extract-de.json` / `p8-compare-de.json` / `occlusion-de.json` / `boxtitle-de/` / `spill-de/` / `freeze-baseline/` / `run-gates-round3.py` / `nota_check3.py` / `nota_check3.log` / `print.txt` / `web.txt` / `print-plain.txt` / `web-plain.txt` / `svg-round3-before.sha`）。

## 工作纪律

- 未改任何生产文件（除本报告）；未渲染、未跑 lint、未做 git 操作、未碰其他版/其他周、未取锁。
- 未运行 `dump_reg.py`（round1 已证实其重写 SVG 的副作用）；门禁前后 SVG sha256 校验全过。

## 结论

**未定稿。** fix2（R2-2，Q18 加 "(andare)" 提示）已在源码/SVG/print/web/.text.md 五层全部真实落地，键 andiamo 未动；本轮全量重读 + 逐题复核 + 8 卡目检 + 机械门禁独立重跑**未发现任何新问题**（门禁全绿：freeze baseline 8/8、p8 CLEAN keydiff=[150]、occlusion 0、boxtitle 0、spill 0、print/web 文字层逐页一致、P8 9.75pt；150 题 0 错配；日期星期全对；本轮新验两项外部事实——圣诞市场开市日期、12 月 10 日欧战三场——全部正确）。
唯一未决项是 R2-1（Nota 词汇 5 词不在**本版**课文正文），与 round2 完全相同、无变化；核心侧 fix9 已修好（build 15，5 句逐句核实在核心 print PDF，SHA 与 FIX9-LOG 一致，含复数 "due pareggi senza gol"），但本版尚未同步。下一步：it-family sync（协调员另派）把 build 15 同步到本版并重渲染，之后再做一轮全量校对（round4）至零问题才算定稿。
