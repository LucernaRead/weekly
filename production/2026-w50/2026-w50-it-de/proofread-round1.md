# 校对报告 · 第 1 轮 — 2026-w50-it-de

- 版：2026-w50-it-de（目标语意大利语，读者母语德语）
- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对员：独立校对，第 1 轮（怀疑视角，不采信旧结论）
- 校对日期：2026-12-05（UTC）
- 核心对照：core-it（build 13，round 6 未定稿）
- **结论：未定稿（NOT FINAL）—— 发现 8 个问题，其中 1 个重大事实错误（P6 UEFA 排名，成品 PDF 印错）**

## 产物指纹（校对时状态）

| 产物 | 大小 | SHA-256（前 8 位） | SHA-256（全） |
|---|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-it-de.pdf` | 12,073,970 B | `89ed71d2` | `89ed71d2249da0a73def0dd21ddf166ac26c2980c3a30f4b0d8eeb774172f1a6` |
| 网页 PDF `La-Lucerna-VOL7-it-de-web.pdf` | 1,074,599 B | `da3c42b9` | `da3c42b90a010c568b8276bc4572bd25b8f4e32f47e361e875c9a31f0307f883` |
| 文本 `2026-w50-it-de.text.md` | 45,017 B | `d251d163` | `d251d16366ce1ed803241213ceb2d149396b316f66339b82ad2973b7936acf47` |

印刷 PDF 与网页 PDF 均为 8 页，1462.5×2025 pt；渲染于 2026-12-02 04:54–04:55。SVG 于 2026-12-05 01:18 再生成；`content56.py` 改于 2026-12-05 01:26。

## 问题清单（8 项）

### 1. P6 UEFA 赛季排名句：成品 PDF 印的是 7ª，应为 6ª

- 成品（印刷 PDF + 网页 PDF，P6 “IL RANKING UEFA”框）：“Nel ranking stagionale l'Italia è **7ª** con 9,214 punti.”——错误。
- 最终裁定（协调员 2026-12-05 01:50 UTC，撤销任务书原“7ª 正确”）：**6ª 正确，7ª 错误**。报纸“ranking stagionale”应取 UEFA 官方表。
- 独立核实（2026-12-05 新查，非采信旧结论）：UEFA 官网 “Association club coefficients – 2026/27 season (EPS)”：英格兰 10.500、葡萄牙 9.900、比利时 9.600、德国 9.571、土耳其 9.500、**意大利 9.214 第 6**、西班牙 9.125；football-italia、livescore、euroranking、Kicker（11 月 26 日 23:59 表）一致。五年表西班牙 87.743 与赛季值 9.125 自洽。“第 7”表（英格兰 10.708、西班牙 9.281）是实时追踪器预先计入尚未正式授予的奖励分（goaloo 11 月 27 日文明言欧冠球队已计入保底 6 分及前 24 名最低排名分）；另有不含奖励分的第三种表（意大利 8.357）也排第 7——均非官方表。
- 内证：框标题 «L'Italia insegue il quinto posto»——从第 6 名追第 5 名（土耳其 9.500）才成立。
- **本版内部分裂**：版内 SVG `svg/p6-approfondimento.svg` 印的是 **6ª（正确）**；版内源码 `content56.py:183` 是 7ª（错误）；两份 PDF 都是 7ª（错误）。即：SVG 是唯一正确的产物，PDF 与源码是错的。freeze diff 证实：相对核心，版内 SVG 删了 7ª 句、加了 6ª 句。
- 核心侧同样全错：核心源码、核心 SVG、核心 PDF 均为 7ª。修复属核心层（协调员称 6ª 同步在途），本版只报告、不改源码、不渲染。
- 影响：成品 PDF（读者实际读到的）事实错误，须核心修好后重渲染。

### 2. Q45、Q134 答案键印成德语，意大利语范文句缺失

- 版内 P8 答案区与 `.text.md`：Q45 “Santa Lucia ist am Sonntag, 13. Dezember. — Soggetto + verbo + data”；Q134 “Die Auslosung ist in Belfast. — Soggetto + verbo + luogo”。
- 核心 REG 键（意大利语范文句）：“Santa Lucia è domenica 13 dicembre.” / “Il sorteggio è a Belfast.”。
- 同组题目保持意大利语键（Q44、Q46、Q133、Q135、Q136），故不是设计选择，是 fan-out 映射错误——德语键已进版内 REG 本身（p8.py keydiff=[45, 134, 150] 即此痕迹）。
- Q150 的键差异（“(offene Aufgabe, Mustertext unten)” vs 核心 “✓”/“(tema aperto, testo modello sotto)”）是合法的开放题适配，不算问题。

### 3. Q80 练习题干译成德语

- 核心题干：“I finalisti di Sanremo Giovani sono sei. Vero o falso?”；版内题干（text.md 第 619 行，P5 卡片目检亦见）：“Es gibt sechs Sanremo-Giovani-Finalisten. Vero o falso?”。Q81、Q82 题干保持意大利语。核心文本被改。

### 4. P1 IN BREVE（KURZ GEMELDET）SCALA、SANREMO 两条译成德语，MANOVRA 留意大利语

- 核心（三条全意大利语）：“La Prima è lunedì 7 dicembre, ore 18: «Otello» di Verdi. (Pagina 3)” / “«Sarà Sanremo» è venerdì 11 dicembre: sei finalisti, un posto. (Pagina 5)”；版内：“La Prima ist am Montag, 7. Dezember, ore 18: …” / “«Sarà Sanremo» ist am Freitag, 11. Dezember: …”，而 MANOVRA 仍为 “Dal 9 dicembre i lavori riprendono in commissione. (Pagina 6)”。新闻内容层（非讲解层），同一框内标准不一。

### 5. P8 答案分隔符仍为意大利语

- 版内 P8 SVG 印 “— PAGINA {N} —” ×8；`tools/tables.json` 德语栏 `p8_separator_template` 为 “— SEITE {N} —”。页脚/页码行已本地化（“Seite N von 8”），分隔符漏了。
- （仅观察，非问题：Nota 前缀 “Hinweis —”与 tables.json “HINWEIS　”形式不同，无法确认该字段是否为 Nota 前缀的对应项。）

### 6. Nota 词汇在正文（article body）中无出现（SOP §8.1）

- P4 Nota 注释 “il pareggio”“la rimonta”——P4 正文无此二词，仅见于练习 B 与答案；P6 Nota “la copertura”——仅见于练习 D 词库 / Q95 题干 / 答案 99，P6 正文无。P4 Nota “il girone”同样不在 P4 正文（见 P1、P7）。
- 核心 round 4 曾称“all Nota word lists re-grepped, no further leaks”——该核查似按全刊通读，严格按 article-body 读则失败。同类缺陷核心 round-3 R3-1（“l'inedito”，修法是补进正文）已有先例。

### 7. Q18 开放填空有歧义

- “Noi ___ al mercatino di Bolzano.”键 “andiamo”——题干无动词提示，“siamo”等亦合语法。Q16/Q17/Q19/Q20 基本确定。

### 8. freeze baseline 7/8：核心源码无法复现已发货核心产物

- 核心 `content12.py` 源码第 171/190/213 行写 **18.20**，但已发货核心 `svg/p2-vita.svg` 与核心文本写 **17.30**（各 3 处）。核心 KIT §3 称 build 13 把源码改成 17.30——盘上源码实为 18.20。核心内部不一致（源码 ≠ 已发货产物），其余 7 页逐字节一致。
- 版内 18.20 是正确的（见下节 Gubbio 核查）；本问题记在核心侧，本版只报告。

## 点名核查

### Gubbio 点灯 18.20：版内正确，核心产物错误

- 版内两份 PDF 各 3 处 18.20，版内 SVG p2 正确，版内源码正确。
- 核心已发货 SVG 与文本为 17.30（错误，见问题 8）。
- 独立核实（2026-12-04 新查）：Comune di Gubbio 官方节目单（2026-11-27）：“due i collegamenti in diretta con il Vaticano fino al momento clou previsto per le 18,20”；仪式 16.45 起于 Piazza Quaranta Martiri；Bebe Vio Grandis 点灯；第一次梵蒂冈连线 17.50，第二次（点灯）18.20；灯亮至 2027 年 1 月 10 日。17.30 是一家次级来源误把仪式开始时间当点灯时刻。

### UEFA 排名 6ª：版内 PDF 错误、SVG 正确（裁定已修正，见问题 1）

- 原任务书“7ª 正确”已由协调员 2026-12-05 01:50 UTC 撤销；最终裁定 6ª 正确。本报告按最终裁定。
- 版内 PDF（印 7ª）错误；版内 SVG（印 6ª）正确；版内源码（7ª）错误；核心全错。

## 门禁逐项结果（独立重跑）

| 门禁 | 结果 |
|---|---|
| freeze.py baseline（核心自复现） | **7/8，未过**——仅 p2 DIFF：复现 `dddac2c6…`（= build-11 p2 哈希）vs 已发货核心 p2 `2b704ea8…`。根因见问题 8。 |
| p8.py extract（版内 P8 SVG） | **150/150 记入**，rc 0 |
| p8.py compare（核心 vs 版内 P8） | **CLEAN**，missing=[]，extra=0，keydiff=[45, 134, 150]（45/134 见问题 2；150 合法） |
| occlusion_audit.py（版内 svg） | 自检 OK（6 类植入全触发，干净对照静默）；**0 flags** |
| boxtitle_check.py（版内） | **0 DEFECT**，24 标题，208 正文行，0 OBSERVE，0 marginal |
| spill_sweep.py（版内） | **0 SPILL**，29 框，61 候选，全 OBSERVE |
| print/web 文字层逐页一致 | `pdftotext -layout` 输出**逐字节一致，102,203 B**，p1–p8 逐页一致；各 8 页 |
| P8 最小字号 | 印刷与网页均为 **9.75 pt**（377 spans，0 低于 9.75），等于 SOP §1.1 下限 |
|.text.md 答案附录 | **150 条，150 distinct**，missing=[]，extra=[]，dupes=[]；练习题干亦 150/150；Q150 范文 **91 词**（实数） |
| Registry（重导，非采信旧结论） | 150 条；页分布 {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}；级别 A2 47 / B1 70 / B2 33；范文 91 词。REG 键 vs 版内 P8 键 vs text.md 答案键：**150 题 0 错配**。核心 REG vs 版内 REG：键仅差 45、134、150；注释差 123 处，均为翻译。 |
| freeze.py diff（核心 vs 版内 SVG） | 新增 CJK 44，全为 U+3000 全角空格；新增拉丁字符串 385；逐页增/删数见 scratch `freeze-diff-de.log` / `freeze-diff-de.json`。P1 另有 3 个非空格 CJK 字 “三色蛾”（飞蛾标志，核心 SVG 亦有，非新增）。 |
| SVG vs PDF 逐页一致性 | **仅 p6 一处分歧**：SVG “Nel ranking stagionale l'Italia è 6ª con 9,214 punti.”，PDF 为 7ª（问题 1）。其余 7 页 SVG 字符串全部见于 PDF 文本层。P1 的 3 条“缺失”（SETTIMA EDIZIONE 等）是 pdftotext 对宽字距刊头的字母拆分假象，非真实分歧。 |

## 150 题核对（逐题重推摘要）

- 匹配题坐标核对：P2 a=piccola casa（casetta）、b=pianta di Natale（albero）、c=vacanza lunga（ponte）、d=scena Natività（presepe）→ 25=c、26=a、27=d、28=b ✓；P4 a=gol dal dischetto（rigore）、b=recupero（rimonta）、c=parità（pareggio）、d=prima in classifica（capolista）→ 52=d、53=a、54=c、55=b ✓；P8 a=tempo quattro domeniche（Avvento）、b=momento decide（sorteggio）、c=simbolo Natale（presepe）、d=prima in classifica（capolista）→ 141=b、142=d、143=c、144=a ✓。
- 算术：Q85 35−33=2 ✓；Q86 33+32=65 ✓。
- 语法键抽查：Q93 cambi、Q94 voti、Q95 trovi、Q96 decida；Q101 giocherà、Q102 vedremo、Q103 vincerà、Q104 B；Q105 porti、Q106 vinca、Q107 sia、Q108 B；Q109 cambierebbero、Q110 leggeremmo、Q111 avessi、Q112 B；Q56 più、Q57 meno、Q58 più bella、Q59 meglio；Q60 ha vinto、Q61 ha segnato、Q62 sono arrivati、Q63 abbiamo guardato、Q64 ha pareggiato；Q76 vedremo、Q77 ci sarà、Q78 canteranno、Q79 durerà。MC 字母键与题干一致。
- P7 FRASI 8 句全部逐字见于本期，页码引用正确（P1、P2、P2、P3、P4、P5、P6、P6）。P7 ERRORI TIPICI 故意错误均已标出（Lunedì 1º dicembre → Martedì；Sabato 13 dicembre → Domenica）。
- 150 题答案键与 REG 逐项比对 0 错配（除问题 2 的 Q45/Q134——其德语键在 REG 本身即如此，属 fan-out 映射错误而非印刷层错配）。

## 日期星期表（`TZ='Europe/Rome' date -d` 核对，2026-12-04）

2026-12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-01 周二、12-02 周三、12-03 周四、12-04 周五、11-27 周五、11-28 周六、11-29 周日、11-30 周一、11-23 周一、11-24 周二、11-25 周三、12-16 周三、12-18 周五、12-30 周三、12-31 周四、2027-01-07 周四、2027-01-10 周日、1976-12-07 周二、2027-02-16 周二、2027-02-20 周六、2027-11-22 周一、2027-11-28 周日、2026-10-15 周四、2026-10-28 周三。

文中全部星期表述核对无误（抽签 12 月 6 日周日；Scala 12 月 7 日周一；Immacolata 12 月 8 日周二；Sarà Sanremo 12 月 11 日周五；德比/Santa Lucia 12 月 13 日周日；第 15 轮 12 月 14 日周一；市场 12 月 1 日周二；Torino FF 闭幕 12 月 2 日周三；Under-30 预映 12 月 4 日周五；BookCity 闭幕 11 月 29 日周日；第 13 轮周一比赛 11 月 30 日周一；Monza–Fiorentina 11 月 23 日周一；欧冠第 5 轮 11 月 24–25 日周二至周三；manovra 委员会截止 12 月 16 日周三；圣诞返校 2027 年 1 月 7 日周四；Gubbio 灯亮至 2027 年 1 月 10 日周日）。

## 事实外部核实（2026-12-04 新查，不用旧结论）

- 意甲第 13 轮（11 月 27–29 日）：Venezia–Bologna 0–0、Frosinone–Parma 3–0、Torino–Lazio 1–2、Inter–Genoa 4–0、Udinese–Fiorentina 1–0、Sassuolo–Napoli 0–0、Roma–Monza 4–0、Como–Juventus 3–0，全部吻合。8 场后积分 Lazio 35、Roma 33、Inter 32、Como 29、Milan 27（少赛一场）、Frosinone 23、Juventus 21 ✓（10 场后 Milan 30、Como 第 5——报纸正确地印了 8 场表并附 TO-FILL；11 月 30 日周一 Lecce–Atalanta 1–2、Cagliari–Milan 0–1 现已知，但版内仍为 TO-FILL）。
- Monza–Fiorentina 3–0（11 月 23 日周一）：Varela 45' 点球、51'；Robinson 59'；Monza 10 分、Fiorentina 9 分 ✓。
- 欧冠第 5 轮（11 月 24–25 日）：Como–AEK 1–0、Man City–Napoli 2–2、Inter–Stoccarda 2–0、PSG–Roma 2–2；积分 Como 第 3 名 12 分、Inter 第 12 名 9 分、Roma 第 25 名 5 分、Napoli 第 28 名 4 分 ✓。第 6 轮 12 月 8–9 日 ✓。
- Euro 2028 抽签：2026 年 12 月 6 日周日 18:00 意大利时间，Belfast Convention Centre；意大利头号种子；恰好避开所列 11 队（England、Portugal、France、Germany、Spain、Belgium、Netherlands、Norway、Greece、Denmark、Croatia）；54 队、12 组（6×4 + 6×5）；12 个小组第一 + 8 个成绩最好的小组第二出线；预选赛 2027 年 3–11 月；决赛圈 2028 年 6 月 9 日–7 月 9 日于英格兰/苏格兰/威尔士/爱尔兰 ✓。（某来源误称 Roberto Mancini 为主帅；报纸未提主帅名。）
- Scala Prima：2026 年 12 月 7 日周一 18:00，Verdi《Otello》，Myung-Whun Chung 首任音乐总监、Damiano Michieletto 首个 Prima，Jagde/Buratto/Salsi，Rai 1 17.45 起、Radio 3；1976 年首个电视转播的 Prima，同样《Otello》，Kleiber/Zeffirelli，50 周年 ✓。
- Santa Lucia（Siracusa）：pontificale 10.30（大主教 Francesco Lomanto），processione 15.00 起，银像 Pietro Rizzo 1599 年，2026 年节目单 11 月 20 日由 Deputazione 发布 ✓。（一旧来源引 15.30，系通用描述；2026 年节目单为 15.00。）
- Sarà Sanremo：2026 年 12 月 11 日周五黄金时段 Rai 1，Teatro del Casinò；六位决赛选手及曲目与所印完全一致（Florinda “Senza 'e te”、Petit “Sei tu”、Santamarea “Tutto questo mare dentro”、Lens “Che scemo”、Nausica e l'Inganno “Ancora”、Primogenito “Ho già le mie battaglie”）；胜者由音乐委员会选定，无 televoto；Stefano De Martino 艺术总监；23 位 Big 同晚揭晓；Sanremo 2027 为 2 月 16–20 日 Teatro Ariston ✓。
- TotoFestival：两周约 16,000 张 schedine；Emma Marrone 30.7%、Alfa 22.8%、Jalisse 22.5%（截至 11 月 30 日）✓。
- Manovra：6,558 条修正案、约 700 条 segnalati；委员会投票 12 月 3 日周四 + 4 日周五，12 月 9 日周三复会；relatori/政府修正案截止 12 月 10 日周四；CdM 批准 2026 年 10 月 28 日；约 260 亿欧元；157 条；Irpef 33% 至 55,000 欧元（第 9 条）；forfettario 100,000 欧元，超 85,000 欧元增值税需欧盟授权；卫生基金 1,463 亿欧元（+34 亿）；Aula 12 月 18 日；最终放行预计 12 月 30–31 日 ✓。
- BookCity：第 15 届，11 月 29 日周日闭幕于 Teatro Franco Parenti，Samantha Harvey + Paolo Giordano；537 场活动；下届 2027 年 11 月 22–28 日 ✓。
- Bolzano 市场：112 个 casette，摊位自 2026 年 11 月 27 日周五起 ✓。
- 《I Swear – È più forte di me》：意大利上映 2026 年 12 月 9 日周三 ✓。
- UEFA 官方赛季表：见问题 1（2026-12-05 复核）。

未独立再核实（记为未核实，非问题）：DPB 10 月 15 日送达日期；14 个停课实体（12 大区 + Trento/Bolzano）；教宗 12 月 8 日 16:00 在 Piazza di Spagna；欧联杯 12 月 10 日周四参赛队（报纸只写 “Coppe europee”，泛指）；Mina 1960 / Verdi / Manzoni / Vermeer 图片说明。

## 红线扫描

全文检索 Ucraina、Russia、Putin、guerra、Geopolitica、Trump、Israele、Palestina、Gaza、Kyiv/Kiev、“Stati Uniti”：0 命中。“NATO” 2 命中均为子串误报（“campionato”一词内含 “nato”，两处：正文第 37 行、答案 61 行）。无国际政治内容（manovra 为意大利国内政治，允许；Scala/Sanremo/体育为文化/体育）。

## TO-FILL 登记（只登记，不填数）

版内 `.text.md` 共 7 处标记，5 项（与核心一致，核心文本亦 7 处）：

1. P1 欧元 2028 分组（text.md 第 43、45 行）——抽签后分组、赛程、意大利首战，印前填入。
2. P3 Torino Film Festival 获奖者（第 309 行）——三项竞赛获奖者，印前填入。
3. P4 意甲第 13 轮周一两场（第 401、431 行）——Lecce–Atalanta 18.30、Cagliari–Milan 20.45，印前填入结果。现已知结果（Lecce–Atalanta 1–2、Cagliari–Milan 0–1）仅作报告背景，不填入。
4. P4 Coppa Italia 16 强（第 407 行）——Inter–Genoa（12 月 1 日）、Como–Cremonese（12 月 2 日）、Juventus–Sassuolo（12 月 3 日），印前填入结果。
5. P5 Sarà Sanremo 胜者 + 23 Big（第 535 行）——周五胜者与 23 位 Big，印前填入。

## ABSTRACT.txt

德语单行，无 ASCII 双引号 ✓：“La Lucerna italienische Wochenzeitung VOL.7: die Auslosung der Euro 2028, Otello an der Scala, das lange Wochenende zu Mariä Empfängnis, Serie A, Sanremo Giovani und das Haushaltsgesetz — 8 Seiten, Niveau A2–B2, 150 Übungen mit Lösungen. Italienisch lernen mit Nachrichten.”

## 8 卡目检记录（`cards/*.png`，2026-12-02 渲染，逐张看过）

| 卡 | 所见 | 结论 |
|---|---|---|
| p1-prima | 刊头、横幅、头条、双栏导读、ADESSO TU 1–6、LA SETTIMANA 日程框、IN QUESTO NUMERO、LA PAROLA、球场照片 + 说明、LA DOMENICA DEL 13、IN BREVE（SCALA/SANREMO 德语、MANOVRA 意大利语——问题 4 目检确认）、QUIZ LAMPO 7–10；页脚 “Seite 1 von 8” | 无溢出/重叠/压字。IN BREVE 语言不一见问题 4。 |
| p2-vita | Gubbio 18.20 出现三处（正文、LO SAPEVI、宽框标题 “Lunedì 7 dicembre, ore 18.20”）✓；Zajicek 画 + 说明；练习 A–D（含匹配题 25–28 与定义 a–d）；页脚 “Seite 2 von 8” | 无溢出/重叠/压字。 |
| p3-cultura | Verdi 肖像 + 说明；Santa Lucia、Torino FF（TO-FILL 可见）、BookCity；练习 A–D（29–46） | 无溢出/重叠/压字。 |
| p4-sport | Nazionale 老照片 + 说明；积分表（Lazio 35、Roma 33、Inter 32、Como 29、Milan 27、Frosinone 23、Juventus 21）；第 15 轮赛程表；练习 A–D（47–64）；Nota 框 “la capolista · il pareggio · la rimonta · il girone · i rigori” | 无溢出/重叠/压字。Nota 词见问题 6。 |
| p5-giovani | Mina 1960 照片 + 说明（“Foto: autore sconosciuto — Wikimedia Commons, dominio pubblico”）；TO-FILL 可见；练习 A–D（65–82），Q80 题干德语目检确认（问题 3） | 无溢出/重叠/压字。页中留白较大，属版式，非缺陷。 |
| p6-approfondimento | UEFA 框：“L'Italia insegue il quinto posto / Nel ranking stagionale l'Italia è **7ª** con 9,214 punti.”——卡片印 7ª（错误，问题 1）；条形图与积分一致；“La 6ª giornata di Champions è l'8 e il 9 dicembre”✓；“PROPOSTA ≠ LEGGE”注 ✓；练习 83–100 | 无溢出/重叠/压字。事实错误见问题 1。 |
| p7-lingua | 语法三栏（futuro / congiuntivo / periodo ipotetico）、ERRORI TIPICI 4 项（均已标出）、LA PAROLA、LETTERE DEI LETTORI（编辑示例）、FRASI DELLA SETTIMANA 8 句附页码、Manzoni 肖像 + 说明、LA PROSSIMA SETTIMANA 框 | 无溢出/重叠/压字。 |
| p8-valutazione | 150 题练习 A–H、答案区全 150 条、分隔符 “— PAGINA N —”×8（问题 5）；Q45、Q134 德语答案键目检确认（问题 2）；Q80 德语键目检确认（问题 3）；Q150 注 “150. (offene Aufgabe, Mustertext unten) – Mustertext in Kasten H (91 Wörter)”**与页脚无重叠、未压页脚线**；Vermeer 图 + 说明 | 无溢出/重叠/压字。P8 KIT 所记 FLOW OVERFLOW 警示（Q150 注、last baseline y=2579.8、footer y=2624）目检未兑现：注记与页脚间有空隙。 |

## 故意未列为问题项

- P1/P7 LA PAROLA 第二句译成德语（术语 + 意大利语定义保留，属讲解层注释）。
- P7 FRASI / ERRORI TIPICI 德语注释（讲解层）。
- Q40/Q42 时态练习（passato prossimo / imperfetto 作语法练习，可接受）。
- “Prima Diffusa circa 40 luoghi” vs 某来源 “oltre 30 istituzioni”（不同计量单位，仅观察）。
- Q150 键差异为合法开放题适配（见问题 2 末）。

## 校对过程说明：一次意外的 SVG 再生成与还原（须向协调员披露）

- 校对中执行版内与核心的 `dump_reg.py`（registry 重导）时发现：该脚本经 runpy 执行 content 模块会**顺带重写 SVG**（content 模块执行即写盘）。2026-12-05 01:41–01:43 UTC，版内与核心各 8 个 SVG 被重写。
- 影响字节：仅 2 处——版内 p6（6ª→7ª）、核心 p2（17.30→18.20）；其余 14 个 SVG 逐字节未变（哈希核对一致）。PDF、卡片、`.text.md` 未触动（哈希与会话开始时记录一致）。
- 处理：已将两文件**精确还原为交付时字节**并验哈希——版内 p6 恢复 `dd534e73b22a`（6ª）、核心 p2 恢复 `2b704ea8d3bd`（17.30）；其余 SVG 哈希与会话初记录全部一致。还原前后的两个版本均保存在 scratch（`p6-before-restore.svg`、`core-p2-before-restore.svg`）。
- 门禁证据有效性：freeze baseline（7/8）、p8 extract/compare、occlusion、boxtitle、spill、freeze diff 均在再生成**之前**、对交付态 SVG 跑出，结果有效；SVG-vs-PDF 比对在还原后重跑，确认交付态（p6 唯一分歧：SVG 6ª vs PDF 7ª）。
- 注意：按最终裁定（6ª 正确），还原后的版内 p6 SVG（6ª）恰为正确产物；错误在 PDF 与源码。建议：后续校对**勿再运行 dump_reg.py**（或先行备份 SVG），其写盘副作用不在任务书明示范围内。

## 工作纪律

- 未改任何生产文件（除上述意外再生成，已精确还原并验哈希）；未渲染、未跑 lint、未做 git 操作、未碰其他版/其他周。
- 唯一写入的生产文件：本报告 `proofread-round1.md`。其余工作文件均在 `scratch-it-de-round1/`（freeze/p8/occlusion/boxtitle/spill 日志与 JSON、registry 重导、print/web 文字层逐页导出、还原前后 SVG 副本）。

## 结论

**未定稿。** 8 个问题：1 个重大（P6 UEFA 排名成品 PDF 印错 7ª，应为 6ª；版内 SVG 正确，源码与核心待同步修）；2 个中（Q45/Q134 德语答案键、Q80 德语题干）；1 个中（P1 IN BREVE 语言不一）；1 个轻（P8 分隔符未本地化）；2 个轻、核心继承（Nota 词无正文出现、Q18 歧义）；1 个核心侧（核心源码与已发货产物不一致）。门禁除 freeze baseline 7/8 外全部通过；150 题核对 0 错配；日期星期全对；外部事实除 UEFA 一项外全部核实无误；TO-FILL 7 处 5 项已登记；8 卡目检无几何缺陷。
