# 校对报告 · 第 2 轮 — 2026-w50-it-de

- 版：2026-w50-it-de（目标语意大利语，读者母语德语）
- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对员：独立校对，第 2 轮（怀疑视角，不采信旧结论；round1 结论仅作待复核线索）
- 校对日期：2026-12-05（UTC）
- 核心对照：core-it（build 13）
- **结论：未定稿（NOT FINAL）—— fix1 五处全部真实落地、机械门禁全绿，但内容校对发现 2 组共 6 项遗留问题（均为 round1 已报、fix1  scope 外未修：Nota 词汇 5 词不在课文正文 + Q18 歧义）。门禁全绿不等于定稿。**

## 产物指纹（本轮实测，与任务书给定值逐字节核对一致）

| 产物 | 大小 | SHA-256（全） | 核对 |
|---|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-it-de.pdf` | 12,073,914 B | `d0fc012c638dc3957edacdb590adb811b4a73587d5f6530206a84ae17de1454d` | ✓ 与任务书一致 |
| 网页 PDF `La-Lucerna-VOL7-it-de-web.pdf` | 1,074,523 B | `0ac19154c1936667e08a58cda544e8120d50a1aefec10a4a98c8d3c87b20ace7` | ✓ 与任务书一致 |
| 文本 `2026-w50-it-de.text.md` | 44,990 B / 1323 行 | `9102fec28d1cd196c19bccf2506b81a8c077832f94deaece0bb2058ce0a5f92f` | ✓ 与任务书一致 |

两份 PDF 均为 8 页，1462.5×2025 pt。`pdftotext -layout` 逐页输出逐字节一致（各 100,673 B）；PyMuPDF 逐页文本亦逐页相等（各 93,981 B）。

## 问题清单（2 组，6 项）

### R2-1. Nota/Hinweis 词汇 5 词不在课文正文里（SOP §8.1；round1 问题 6 的复核 + 扩大）

SOP §8.1：“讲解层逐项对照正文（注释的词必须真实出现在正文里）”。本轮用脚本逐页核查（先剔除词汇表行本身，避免循环论证；词形按单复数变体匹配；脚本见 scratch `nota_check2.py`），结果：

| 页 | 词汇表行 | 不在课文正文的词 | 该词在本页仅出现于 |
|---|---|---|---|
| P2 | il ponte · le ferie · il patrono · la casetta · **il presepe** · l'albero di Natale | **il presepe** | 练习 D（25–28 配对）+ 答案 27 |
| P4 | la capolista · **il pareggio** · **la rimonta** · **il girone** · i rigori | **il pareggio**、**la rimonta**、**il girone** | 练习 B（52–55 配对）+ 答案 52–55；“il girone”全页仅词汇表行本身 1 次 |
| P6 | l'emendamento · lo scaglione · il relatore · **la copertura** · il deficit | **la copertura** | 练习 D 词库 + Q95 题干（复数 le coperture）/ Q99 + 答案 99 |

- 其余词汇表词全部在正文：P1（sorteggio / testa di serie / girone）、P3（Prima / direttore musicale / regia / cast / diretta）、P5（finalisti 复数、brano、inedito、commissione、pronostici 复数）均在课文正文出现。P5 不在 round1 名单内，本轮确认无问题。
- round1 只列了 P4（3 词）与 P6（1 词）；本轮新增 P2 “il presepe”——round1 漏检。
- 先例：核心 round-3 R3-1（“l'inedito”）的修法是把词补进正文，说明本社按“词须在当页课文正文出现”执行，不以“词在同页练习里出现”充数。
- 建议修法（fix2，核心层）：把 5 词各补进当页课文正文一句（P2  mercatini 段提 il presepe；P4 赛果段用 il pareggio / la rimonta，欧冠段或 P1 交叉处用 il girone；P6 manovra 段用 la copertura，如 “Ogni misura deve avere la sua copertura” 一句的变体）。不改题、不改答案键。
- 备注：若协调员裁定“词在同页练习出现即算数”，则 R2-1 中 P4 “il girone”一项可豁免（该词见于 P1、P7 正文），但其余 4 词（il presepe / il pareggio / la rimonta / la copertura）在任何一页的课文正文里都不出现，仍成立——须协调员明示裁定，不能默认豁免。

### R2-2. Q18 开放填空有歧义（round1 问题 7 的复核，未修）

- 题面（P2 练习 B）：“Noi ___ al mercatino di Bolzano.” 键 “andiamo”。
- 题干无动词提示（B 组 16–20 均无括号不定式提示，与 P3 练习 C 给不定式的做法不同），“Noi siamo al mercatino di Bolzano”（我们在博尔扎诺市场）同样合语法、合语义。Q16/Q17/Q19/Q20 基本确定，只有 Q18 有两个自然答案。
- 建议修法：题干加不定式提示 “Noi ___ (andare) al mercatino di Bolzano.”（与 P3 练习 C 体例一致），或改写题面使动词唯一。

## fix1 五处复核（源码 / SVG / print / web / .text.md 五层，全部落地）

| 项 | 源码 | SVG | print PDF | web PDF | .text.md |
|---|---|---|---|---|---|
| ① P6 6ª | `content56.py:183` = “Nel ranking stagionale l'Italia è **6ª** con 9,214 punti.”；全版 `7ª` 零命中 | p6 印 6ª | 印 6ª（`grep 6ª con 9,214` = 1；`7ª con 9,214` = 0） | 同 print | “6ª con 9,214 punti”在；“7ª”零命中 |
| ② Q45/Q134 意大利语键 | `content34.py:105` “Santa Lucia è domenica 13 dicembre.”；`content8.py:62` “Il sorteggio è a Belfast.” | p8 两键均为意大利语 | 两键意大利语各 1 处 | 同 print | 45. / 134. 均为意大利语 |
| ③ Q80 意大利语题干 | `content56.py:104` “I finalisti di Sanremo Giovani sono sei. Vero o falso?”；德语题干零命中 | p5 题干意大利语 | 题干意大利语 1 处 | 同 print | 题干意大利语 |
| ④ P1 IN BREVE 三条意大利语 | `content12.py:133–135` 三条全意大利语 | p1 三条意大利语 | 三条意大利语；德语整句 “La Prima ist am Montag, 7. Dezember, ore 18” 零命中 | 同 print | 三条意大利语 |
| ⑤ P8 SEITE ×8 | `content8.py:131` = `— SEITE {pg} —` | p8 SEITE 1–8 各 1 次 | SEITE 1–8 齐全；“PAGINA”零命中 | 同 print | “— SEITE 1 —”在 |

- 注：print/web 文本层里 “La Prima ist am Montag” 仍有 1 处命中，经定位是答案 29 的德语注释 “29. B — La Prima ist am Montag, 7. Dezember”（答案讲解层德语，合法），不是 IN BREVE 残留。
- 注：`content56.py:65/103` 的德语串 “Es gibt sechs Sanremo-Giovani-Finalisten” 是 Q65/Q80 的答案注释（讲解层），不是题干，与全版其余 148 题体例一致，非问题。

## 门禁逐项结果（本轮独立重跑，非复用 fix1 日志；日志见 scratch-it-de-round2/）

| 门禁 | 结果 |
|---|---|
| freeze.py baseline（版内自复现） | **8/8 byte-identical**，rc 0（p1 `2929688f…`、p2 `4fdb6366…`、p3 `9813b425…`、p4 `f0715e2a…`、p5 `c4053ae4…`、p6 `dd534e73…`、p7 `26d40b8e…`、p8 `277b2617…`；与 fix1 07:00 值一致） |
| freeze.py diff（核心 vs 版内 SVG） | 新增 CJK 44（全 U+3000 全角空格）；新增 Latin 380；与 fix1 值一致（380，较 fan-out 轮 381 少 1：fix1 去 9 串加 8 串 SEITE） |
| p8.py extract（版内 P8 SVG） | **150/150 记入**，rc 0 |
| p8.py compare（核心 vs 版内 P8） | **CLEAN**，missing=[]，extra=[]，keydiff=**[150]**（仅 Q150 开放题合法适配） |
| occlusion_audit.py（版内 svg） | 自检 OK（6 类植入全触发，干净对照静默）；**0 flags**（版内 0，core 0，NEW vs core 0） |
| boxtitle_check.py（版内） | **0 DEFECT**，24 标题，207 正文行，0 OBSERVE，0 marginal |
| spill_sweep.py（版内） | **0 SPILL**，29 框，61 候选，全 OBSERVE |
| print/web 文字层逐页一致 | `pdftotext -layout` 输出逐字节一致（各 100,673 B）；PyMuPDF 各 93,981 B，8 页逐页相等 |
| P8 最小字号 | 印刷与网页均为 **9.75 pt**（等于 SOP §1.1 下限） |
| .text.md 答案附录 | **150 条，150 distinct**，missing=[]，extra=[]；14 项修复字符串核查全 true |
| 门禁副作用核查 | 门禁前后 8 个 SVG sha256 全 OK（`svg-round2-before.sha` 校验通过）；未运行 `dump_reg.py`（round1 已证实其重写 SVG 的副作用）；未改任何生产文件 |

- fix1 日志值交叉核对：本轮独立重跑的全部数值与 `scratch-it-de-fix1/gates-fix1.json`（07:01 UTC）逐项一致。

## 150 题核对（本轮全文重读 + 逐题复核摘要）

- 编号连续性：P1–P7 练习 1–112、P8 练习 113–150，无缺号、无重号；P8 答案区 1–150 全；目录（P1 IN QUESTO NUMERO）页码与级别与实际各版一致（P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2→B2、P8 tutti）。
- 配对题坐标：P2（25=c、26=a、27=d、28=b）、P4（52=d、53=a、54=c、55=b）、P8（141=b、142=d、143=c、144=a）——题面定义与答案键逐项一致。
- 算术：Q85 35−33=2 ✓；Q86 33+32=65 ✓；积分表 P4 与 P6 条形图一致（Lazio 35、Roma 33、Inter 32、Como 29、Milan 27、Frosinone 23、Juventus 21；P6 条形长度与数值成比例）。
- 语法键抽查：Q93 cambi、Q94 voti、Q95 trovi、Q96 decida（congiuntivo presente）；Q101 giocherà、Q102 vedremo、Q103 vincerà、Q104 B；Q105 porti、Q106 vinca、Q107 sia、Q108 B；Q109 cambierebbero、Q110 leggeremmo、Q111 avessi、Q112 B；Q56 più、Q57 meno、Q58 più bella、Q59 meglio；Q60 ha vinto、Q61 ha segnato、Q62 sono arrivati、Q63 abbiamo guardato、Q64 ha pareggiato；Q76 vedremo、Q77 ci sarà、Q78 canteranno、Q79 durerà；Q40 ha aperto、Q41 è andata、Q42 portava、Q43 si è chiusa。MC 字母键与题干选项一致。
- Q150 范文实数 **91 词**（80–100 要求内），与 P8 注 “91 Wörter” 一致。
- P7 FRASI 8 句全部逐字见于本期课文，页码引用正确（P1、P2、P2、P3、P4、P5、P6、P6）。P7 ERRORI TIPICI 4 项故意错误均已标出（La→Il sorteggio；Non serve→Non servono le ferie；Lunedì 1º→Martedì；Sabato 13→Domenica）。
- 目标语拼写/重音/性数/变位/标点：全文逐版精读，未发现新增错误（除 R2-1、R2-2）。抽查：ventiquattresimo / ventitré / 13ª / 12ª / 15ª / 44ª / 28º / 24º / 6.558 / 30,7% / 146,3 / 9,214 / l'8 e il 9 dicembre 均正确。

## 日期星期表（本轮重验，`TZ='Europe/Rome' date -d`，2026-12-05）

2026-12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-01 周二、12-02 周三、12-03 周四、12-04 周五、11-27 周五、11-29 周日、11-30 周一、11-23 周一、12-16 周三、12-18 周五、12-30 周三、12-31 周四、2027-01-07 周四、2027-01-10 周日、1976-12-07 周二、2027-02-16 周二、2027-02-20 周六、2027-11-22 周一、2027-11-28 周日、2026-10-15 周四、2026-10-28 周三。

文中全部星期表述核对无误（抽签 12 月 6 日周日；Scala 12 月 7 日周一；Immacolata 12 月 8 日周二；Sarà Sanremo 12 月 11 日周五；德比/Santa Lucia 12 月 13 日周日；第 15 轮 12 月 14 日周一；市场 12 月 1 日周二；Torino FF 闭幕 12 月 2 日周三；Under-30 预映 12 月 4 日周五；BookCity 闭幕 11 月 29 日周日；第 13 轮周一比赛 11 月 30 日周一；Monza–Fiorentina 11 月 23 日周一；欧冠第 5 轮 11 月 24–25 日周二至周三；manovra 委员会截止 12 月 16 日周三；圣诞返校 2027 年 1 月 7 日周四；Gubbio 灯亮至 2027 年 1 月 10 日周日）。

## 事实外部核实（本轮新查 + round1 结论抽查复核）

- **P7 下期预告 “16 dicembre: «Avengers: Doomsday» e «Dune – Parte Tre»”（本轮新查）：正确。** 意大利上映确为 12 月 16 日周三（Disney Italia / Warner Bros. 意大利排期；美国为 12 月 18 日）。多家意大利来源一致（cinematografo.it、cinecittanews.it、boxofficebiz.it、moviereleaseradar.com 意大利 12 月 16 日两片同映）。
- UEFA 赛季排名 6ª（round1 已裁定）：成品 PDF 现印 6ª，正确；框标题 «L'Italia insegue il quinto posto»（从第 6 追第 5 名土耳其 9.500）自洽。
- Gubbio 点灯 18.20：版内三处一致，正确（round1 已核实 Comune di Gubbio 官方节目单）。
- 其余事实抽查复核 round1 结论无误：意甲第 13 轮 8 场比分与积分、Monza–Fiorentina 3–0（Varela 45' 点球、51'；Robinson 59'）、欧冠第 5 轮比分与积分（Como 第 3 名 12 分、Inter 第 12 名 9 分、Roma 第 25 名 5 分、Napoli 第 28 名 4 分）、Euro 2028 抽签（12 月 6 日周日 18:00 Belfast；54 队、12 组；意大利头号种子避开所列 11 队）、Scala Prima（12 月 7 日周一 18:00、《Otello》、Chung/Michieletto/Jagde/Buratto/Salsi；1976 年首个电视转播 Prima 同样《Otello》）、Santa Lucia（Siracusa pontificale 10.30、processione 15.00、银像 1599 年）、Sarà Sanremo（6 位决赛选手及曲目、胜者由音乐委员会选定、无 televoto、Sanremo 2027 为 2 月 16–20 日）、TotoFestival（Emma Marrone 30.7%、Alfa 22.8%、Jalisse 22.5%）、manovra（6,558 条修正案、约 700 条 segnalati、DPB 10 月 15 日、CdM 10 月 28 日、约 260 亿欧元、157 条、Irpef 33% 至 55,000 欧元、forfettario 100,000 欧元、卫生基金 1,463 亿欧元）、BookCity（第 15 届、537 场、下届 2027 年 11 月 22–28 日）、Bolzano 市场（112 个 casette、11 月 27 日起）、《I Swear》意大利上映 12 月 9 日周三。
- 未独立再核实（记为未核实，非问题）：DPB 10 月 15 日送达日期的原始文件；14 个停课实体（12 大区 + Trento/Bolzano）的官方口径（14+7=21 的实体数自洽）；教宗 12 月 8 日 16:00 在 Piazza di Spagna；欧联杯 12 月 10 日周四参赛队（报纸只写 “Coppe europee”，泛指）；Mina 1960 / Verdi / Manzoni / Vermeer 图片说明。

## round1 问题 8 状态：已关闭（核心侧）

- 核心 `content12.py` 仍为 18.20（第 171/190/213 行），核心已发货 `svg/p2-vita.svg` 现亦为 18.20（3 处；sha `dddac2c6…`，即 round1 freeze 复现值），17.30 零命中。核心源码与已发货产物现已一致，round1 的 7/8 基线失配根因消除。本版 freeze baseline 8/8（上节）亦佐证。

## 红线扫描

全文检索 Ucraina、Russia、Putin、guerra、Geopolitica、Trump、Israele、Palestina、Gaza、Kyiv/Kiev、“Stati Uniti”：新版 `.text.md` **0 命中**。无国际政治内容（manovra 为意大利国内政治，允许；Scala/Sanremo/体育为文化/体育）。

## TO-FILL 登记（与 round1 一致，7 处，5 项，未变）

版内 `.text.md` 共 7 处标记，5 项（与核心一致）：

1. P1 欧元 2028 分组——抽签后分组、赛程、意大利首战，印前填入。
2. P3 Torino Film Festival 获奖者——三项竞赛获奖者，印前填入。
3. P4 意甲第 13 轮周一两场——Lecce–Atalanta 18.30、Cagliari–Milan 20.45，印前填入结果。
4. P4 Coppa Italia 16 强——Inter–Genoa（12 月 1 日）、Como–Cremonese（12 月 2 日）、Juventus–Sassuolo（12 月 3 日），印前填入结果。
5. P5 Sarà Sanremo 胜者 + 23 Big——周五胜者与 23 位 Big，印前填入。

## ABSTRACT.txt

德语单行，无 ASCII 双引号 ✓：“La Lucerna italienische Wochenzeitung VOL.7: die Auslosung der Euro 2028, Otello an der Scala, das lange Wochenende zu Mariä Empfängnis, Serie A, Sanremo Giovani und das Haushaltsgesetz — 8 Seiten, Niveau A2–B2, 150 Übungen mit Lösungen. Italienisch lernen mit Nachrichten.”

## 8 卡目检记录（`cards/*.png`，fix1 后 2026-12-05 07:00 渲染，逐张看过）

| 卡 | 所见 | 结论 |
|---|---|---|
| p1-prima | 刊头、横幅、头条、双栏导读、ADESSO TU 1–6、LA SETTIMANA 日程框、IN QUESTO NUMERO、LA PAROLA、球场照片 + 说明、LA DOMENICA DEL 13、IN BREVE 三条全意大利语（fix1 ④落地可见）、QUIZ LAMPO 7–10；页脚 “Seite 1 von 8” | 无溢出/重叠/压字 |
| p2-vita | Gubbio 18.20 三处 ✓；Zajicek 画 + 说明；练习 A–D（含 Q18 “Noi ___ al mercatino di Bolzano.”——R2-2）；页脚 “Seite 2 von 8” | 无溢出/重叠/压字。“E a scuola? Lunedì 7 dicembre le”接下栏续句，属正常分栏，非截断 |
| p3-cultura | Verdi 肖像 + 说明；Santa Lucia、Torino FF（TO-FILL 可见）、BookCity；练习 A–D（29–46） | 无溢出/重叠/压字 |
| p4-sport | Nazionale 老照片 + 说明；积分表（Lazio 35、Roma 33、Inter 32、Como 29、Milan 27、Frosinone 23、Juventus 21）；第 15 轮赛程表；练习 A–D（47–64）；Nota 框 “la capolista · il pareggio · la rimonta · il girone · i rigori” | 无溢出/重叠/压字。Nota 词见 R2-1 |
| p5-giovani | Mina 1960 照片 + 说明；TO-FILL 可见；练习 A–D（65–82），Q80 题干意大利语目检确认（fix1 ③落地可见） | 无溢出/重叠/压字。页中留白较大，属版式，非缺陷 |
| p6-approfondimento | UEFA 框 “Nel ranking stagionale l'Italia è **6ª** con 9,214 punti.”（fix1 ①落地可见）；条形图与积分一致、长度成比例；“La 6ª giornata di Champions è l'8 e il 9 dicembre”✓；“PROPOSTA ≠ LEGGE”注 ✓；练习 83–100 | 无溢出/重叠/压字 |
| p7-lingua | 语法三栏（futuro / congiuntivo / periodo ipotetico）、ERRORI TIPICI 4 项（均已标出）、LA PAROLA、LETTERE DEI LETTORI（编辑示例）、FRASI DELLA SETTIMANA 8 句附页码、Manzoni 肖像 + 说明、LA PROSSIMA SETTIMANA 框（含 12 月 16 日两片，已核实正确） | 无溢出/重叠/压字 |
| p8-valutazione | 150 题练习 A–H、答案区全 150 条、分隔符 “— SEITE N —”×8（fix1 ⑤落地可见）；Q45、Q134 意大利语键目检确认（fix1 ②落地可见）；Q150 注 “150. (offene Aufgabe, Mustertext unten) – Mustertext in Kasten H (91 Wörter)”与页脚无重叠、未压页脚线；Vermeer 图 + 说明 | 无溢出/重叠/压字。P8 KIT 所记 FLOW OVERFLOW 警示（Q150 注）目检未兑现：注记与页脚间有空隙，属 KIT 已裁定良性 |

## 已知非问题（复核确认，不计问题）

- `adjudicate_it_A.py` FAIL `['content8.py']`：系 fix1 ⑤ 有意改动的预期后果（`content8.py:131` SEITE vs PAGINA 反向还原），不计问题。
- `run.py` P8-keys FLOW OVERFLOW 警告：KIT 已裁定良性；P8 卡片目检确认 Q150 注记完整、与页脚间隔清晰。
- Q150 键差异（“(offene Aufgabe, Mustertext unten)” vs 核心 “✓”/“(tema aperto, testo modello sotto)”）为合法开放题适配，不算问题（p8 compare keydiff=[150] 唯一项）。
- P1/P7 LA PAROLA 第二句德语、P7 FRASI / ERRORI TIPICI 德语注释：属讲解层，非问题。
- Q40/Q42 时态练习（passato prossimo / imperfetto 作语法练习）：可接受，非问题。
- “Prima Diffusa circa 40 luoghi” vs 某来源 “oltre 30 istituzioni”：不同计量单位，仅观察。
- P5 页中留白较大：版式，非缺陷。

## 工作文件

- 本报告：版内 `proofread-round2.md`（唯一写入的生产文件）。
- 门禁与核查日志：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-de-round2/`（`gates-round2.json` / `gates-round2.log` / `freeze-diff-de.json` / `p8-extract-de.json` / `p8-compare-de.json` / `occlusion-de.json` / `boxtitle-de/` / `spill-de/` / `freeze-baseline/` / `run-gates-round2.py` / `nota_check.py` / `nota_check2.py` / `print.txt` / `web.txt` / `svg-backup-round2/` / `svg-round2-before.sha`）。

## 工作纪律

- 未改任何生产文件（除本报告）；未渲染、未跑 lint、未做 git 操作、未碰其他版/其他周、未取锁。
- 未运行 `dump_reg.py`（round1 已证实其重写 SVG 的副作用）；门禁前后 SVG sha256 校验全过。

## 结论

**未定稿。** fix1 五处（P1 IN BREVE、P5 Q80、P8 SEITE ×8、Q45/Q134 键、P6 6ª）已在源码/SVG/print/web/.text.md 五层全部真实落地；机械门禁本轮独立重跑全绿（freeze baseline 8/8、p8 CLEAN keydiff=[150]、occlusion 0、boxtitle 0、spill 0、print/web 文字层逐页一致、P8 9.75pt）；150 题核对 0 错配；日期星期全对；外部事实除已修的 UEFA 一项外全部核实无误（本轮新验：下期预告 12 月 16 日两片意大利上映正确）；8 卡目检无几何缺陷；round1 问题 8（核心源码与产物不一致）已由核心侧修好。
遗留 2 组 6 项轻问题，均须 fix2（核心层修法见 R2-1、R2-2）：Nota/Hinweis 词汇 5 词不在课文正文（P2 il presepe、P4 il pareggio / la rimonta / il girone、P6 la copertura）+ Q18 歧义。修后重渲染，须再做一轮全量校对（round3）至零问题才算定稿。
