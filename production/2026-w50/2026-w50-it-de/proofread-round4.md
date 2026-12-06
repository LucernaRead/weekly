# 校对报告 · 第 4 轮 — 2026-w50-it-de

- 版：2026-w50-it-de（目标语意大利语，读者母语德语）
- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对员：独立校对，第 4 轮（怀疑视角，不采信旧结论；round1–3 结论仅作待复核线索；只认渲染成品）
- 校对日期：2026-12-05（UTC）
- 核心对照：core-it build 16（fix9 build 15 + fix10 build 16；核心 round8 零问题定稿）
- **结论：未定稿（NOT FINAL）—— 唯一问题 R4-1：版内 `WEEKLY-KIT.md` 顶部的核心指纹仍是 build 11 旧值，与已发货的 build 16 核心不符（见下）。渲染成品本身（print/web/text.md、8 卡、150 题、全部事实与日期）本轮全量重读、逐题复核、8 卡目检、机械门禁独立重跑均零问题；fix9+fix10 同步五层全部真实落地；R2-1 已关闭。门禁全绿不等于定稿。**

## 产物指纹（本轮实测，与任务书给定值逐字节核对一致）

| 产物 | 大小 | SHA-256（全） | 核对 |
|---|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-it-de.pdf` | 12,074,130 B | `4f8c1d51cc6e88ef4919664e1149baa71f759e2d6738ac2e0abf65802076f004` | ✓ 与任务书一致 |
| 网页 PDF `La-Lucerna-VOL7-it-de-web.pdf` | 1,074,762 B | `5a8f9d7dd9f1dbef2f0527a38b54ad2a1434d904d11d73b8b65b3147c33956a0` | ✓ 与任务书一致 |
| 文本 `2026-w50-it-de.text.md` | 45,351 B / 1323 行 | `ce68c6a06c5cecdb28049cf39bbeb5060b05d1c4a0ea41cf590a120b2038b0b1` | ✓ 与任务书一致 |

两份 PDF 均为 8 页，1462.5×2025 pt。`pdftotext -layout` 输出逐字节一致（各 101,169 B）；plain `pdftotext` 亦逐字节一致（各 46,167 B，较 round3 的 45,796 B 多 371 B，即五句补入正文）；PyMuPDF 逐页文本亦逐页相等（各 94,352 B，较 round3 的 93,984 B 多 368 B）。Cards 合计 7,105,633 B，与 SYNC-LOG/KIT 一致。

## R4-1（唯一问题）：`WEEKLY-KIT.md` 顶部核心指纹仍是 build 11，与已发货的 build 16 核心不符

版内 KIT 第 5–12 行（fan-out 轮原文，未随同步更新）：

> 核心：`production/2026-w50/core-it/`（已定稿，round6 零问题；build 11）。
> 核心指纹（本轮核验时实测，未动）：print `La-Lucerna-VOL7.pdf` 12,066,157 B，sha256 `5b7787f4…`；web `La-Lucerna-VOL7-web.pdf` 1,066,914 B，sha256 `bde9d824…`；text `2026-w50-it.text.md` 43,671 B，sha256 `199bf83e…`。

本轮实测已发货核心（build 16，`core-it/` 磁盘三产物 SHA 与 core-it KIT §3、FIX10-LOG、proofread-round8 所载逐字节一致）：

| 核心产物 | build 11（本版 KIT 所载） | build 16（磁盘实测） |
|---|---|---|
| print `La-Lucerna-VOL7.pdf` | 12,066,157 B，`5b7787f438b63a360620c19b4f354ba0f02ea4a99579f50d03360425991d2602` | 12,066,379 B，`0b566ad7d79ce468e81597f625bd155950bc10dddaafdf5cd9406666d8e4cfd1` |
| web `La-Lucerna-VOL7-web.pdf` | 1,066,914 B，`bde9d824a97efba5ae2c7a4a26c14dcbade41f8e0f011cbc92ddc99f9fa3d3c8` | 1,067,157 B，`719354c1ad005ba953ad40637ebacd26b686498f67f8beb1fb918b44d547a41c` |
| text `2026-w50-it.text.md` | 43,671 B，`199bf83e219c3453e2a7cd2d9122b080c5d7137217e748053bb21e3d3e494de7` | 44,032 B，`90914e8432e379ddd32433da255cea74787aeeebf5c0c1f700464c9706f6b622` |

核心现为 round8 零问题定稿（build 16），不是 round6/build 11。本版 KIT 的 FIX9+FIX10 一节虽写明“核心 2026-12-05 10:09 UTC round8 零问题定稿”，却未给出 build 16 的任何 SHA——**全版 KIT 无一处记录当前核心指纹**，顶部的旧值是唯一的核心指纹记录，且以现在时呈现（“核心指纹（本轮核验时实测，未动）”），按字面读即为错误。先例：核心 round7 的 K1 正是“KIT §3 与已发货 build 不符”一类问题，修 KIT 后方关闭。

- 影响范围：仅 KIT 文本，不涉及任何渲染产物（本版三产物指纹与 KIT“交付物”一节一致，无误；SYNC-LOG 所载核心定稿结论与三产物 SHA 均正确）。
- 修复：把 KIT 第 5–12 行改成 build 16（round8 定稿）及上表三值；或在 FIX9+FIX10 一节补登 build 16 三值并在顶部注明 build 11 值为 fan-out 时历史值。修 KIT 不改源码、不需重渲染。
- 按 SOP §8：发现问题即须修后重做一轮全量校对至零问题方算定稿——修完 KIT 后仍须再一轮校对（round5）确认。

## R4-2. fix9+fix10 同步验证：五层全部真实落地 ✓（R2-1 关闭）

核心 build 16 指纹见上表（与 core-it KIT §3、FIX10-LOG、proofread-round8 逐字节一致；任务书“核心 build 16 指纹见 KIT”所指应为 core-it KIT，本版 KIT 未载，见 R4-1）。

| 层 | 核实 |
|---|---|
| 源码 | 5 句与核心逐行逐字节相同（同行号）：`content12.py:170` presepe 句、`content34.py:123` pareggi 句、`content34.py:125` rimonta 句、`content34.py:126` girone 句、`content56.py:125` copertura 句；Q18 题干 `content12.py:243` = `"Noi ___ (andare) al mercatino di Bolzano."`，与核心同文（仅 instr 为德语 `Einsetzen`，属 fan-out 正常差异）；键 `content12.py:242` 仍为 `"andiamo"`，与核心一致 |
| SVG | 5 句在对应 SVG 各 ×1（空白归一化后计数；p2/p4/p6 三张变化，p1/p3/p5/p7/p8 与 round3 值逐字节一致：p1 `2929688f…`、p3 `9813b425…`、p5 `c4053ae4…`、p7 `26d40b8e…`、p8 `277b2617…`；p2 `e89839ef…`、p4 `a52340ca…`、p6 `9cb1bed5…` 为新值） |
| print PDF | 5 句各 ×1（空白归一化后）；旧裸题干 `"Noi ___ al mercatino di Bolzano."` 0 处；答案 18 仍为 andiamo |
| web PDF | 5 句各 ×1；与 print 文字层逐页一致（上节），旧裸题干亦 0 处 |
| .text.md | 5 句各 ×1；Q18 题干为 `"18. Noi ___ (andare) al mercatino di Bolzano."`；答案 `"18. andiamo — andare: noi andiamo al mercatino"`；旧题干 0 命中 |

- R2-1 关闭：五词现于本版正文——P2 `il presepe`（"In molte piazze c'è anche il presepe, con le statuine e le luci."）、P4 `il pareggio`（复数 "due pareggi senza gol"，复数变体按 round7 已接受口径计入）、P4 `la rimonta`（"sogna la rimonta sulla Lazio capolista"）、P4 `il girone`（"l'Italia scopre il girone di Euro 2028"）、P6 `la copertura`（"Ogni misura deve avere la sua copertura"）。Nota 逐词复核（`nota_check4.py`，与 round3 同法）：P1/P2/P3/P5/P6 全部在正文；P4 `pareggio` 一项脚本报 MISSING 是**脚本变体逻辑的已知局限，非问题**——脚本把 `pareggio` 变体算成 `pareggii`，正文实际为正确复数 `pareggi`（同 round3 的 finalista 脚注：P5 `finalista` 脚本报 MISSING，正文有 "i sei finalisti"，非问题）。
- 改动范围纪律：仅 p2/p4/p6 三张 SVG 变化（见上表），其余 5 张与 round3 逐字节一致；freeze baseline 8/8 佐证版内无漂移。

## 门禁逐项结果（本轮独立重跑，非复用 SYNC-LOG；日志见 scratch-it-de-round4/）

| 门禁 | 结果 |
|---|---|
| freeze.py baseline（版内自复现） | **8/8 byte-identical**，rc 0 |
| freeze.py diff（核心 build 16 vs 本版） | 新增 CJK **44**（全 U+3000 全角空格）；新增 Latin **380**（回到 fix2 值——round3 的 394 是核心 build 15 重排的回声，核心与本版现已同步，增量消失；逐页新增串抽查均为德语讲解层） |
| p8.py extract（版内 P8 SVG） | **150/150 记入**，rc 0 |
| p8.py compare（核心 vs 版内 P8） | **CLEAN**，missing=[]，extra=[]，keydiff=**[150]**（仅 Q150 开放题合法适配） |
| occlusion_audit.py（版内 svg） | 自检 OK（6 类植入全触发，干净对照静默）；**0 flags**（版内 0，core 0，NEW vs core 0） |
| boxtitle_check.py（版内） | **0 DEFECT**，24 标题，207 正文行，0 OBSERVE，0 marginal |
| spill_sweep.py（版内） | **0 SPILL**，29 框，63 候选，全 OBSERVE |
| print/web 文字层逐页一致 | `pdftotext -layout` 逐字节一致（各 101,169 B）；plain `pdftotext` 各 46,167 B 逐字节同；PyMuPDF 各 94,352 B，8 页逐页相等 |
| P8 最小字号 | 印刷与网页均为 **9.75 pt**（等于 SOP §1.1 下限） |
| .text.md 答案附录 | **150 条，150 distinct**，missing=[]，extra=[]；20 项修复字符串核查全 true（fix1 14 项 + Q18 3 项 + print/web 3 项，见门禁日志） |
| 门禁副作用核查 | 门禁前后 8 个 SVG sha256 全 OK（`svg-round4-before.sha` 校验通过，after==before）；未运行 `dump_reg.py`（round1 已证实其重写 SVG 的副作用）；未改任何生产文件（除本报告） |

## 150 题核对（本轮全文重读 + 脚本逐题复核 `q150_check4.py`，零失败）

- 编号连续性：题干 1–150 无缺号、无重号；答案 1–150 全；目录（P1 IN QUESTO NUMERO）页码与级别与实际各版一致。
- MC 题：61 道含选项题干，答案字母全部落在选项内，0 错配。
- 配对题坐标：P2（25=c、26=a、27=d、28=b）、P4（52=d、53=a、54=c、55=b）、P8（141=b、142=d、143=c、144=a）——题面定义与答案键逐项一致（脚本重算）。
- 算术：Q85 35−33=2 ✓；Q86 33+32=65 ✓；积分表 P4 与 P6 条形图一致（Lazio 35、Roma 33、Inter 32、Como 29、Milan 27、Frosinone 23、Juventus 21；P6 条形长度与数值成比例）；15ª 赛程表 10 场齐全（11–14 日，各日场次与日期星期一致）。
- 语法键：Q93 cambi、Q94 voti、Q95 trovi、Q96 decida（congiuntivo presente）；Q101 giocherà、Q102 vedremo、Q103 vincerà、Q104 B；Q105 porti、Q106 vinca、Q107 sia、Q108 B；Q109 cambierebbero、Q110 leggeremmo、Q111 avessi、Q112 B；Q56 più、Q57 meno、Q58 più bella、Q59 meglio；Q60 ha vinto、Q61 ha segnato、Q62 sono arrivati、Q63 abbiamo guardato、Q64 ha pareggiato；Q76 vedremo、Q77 ci sarà、Q78 canteranno、Q79 durerà；Q40 ha aperto、Q41 è andata、Q42 portava、Q43 si è chiusa；Q16 sono、Q17 apre、Q18 andiamo、Q19 accendiamo、Q20 dura。MC 字母键与题干选项一致。
- Q18 复核：题干现带 "(andare)"，键 andiamo 唯一；同组 Q16/Q17/Q19/Q20 均与正文一致。
- Q150 范文实数 **91 词**（80–100 要求内，脚本重数），与 P8 注 "91 Wörter" 一致。
- P7 FRASI 8 句全部逐字见于本期课文，页码引用正确（P1、P2、P2、P3、P4、P5、P6、P6）。P7 ERRORI TIPICI 4 项故意错误均已标出并纠正（La→Il sorteggio；Non serve→Non servono le ferie；Lunedì 1º→Martedì；Sabato 13→Domenica）。
- 目标语拼写/重音/性数/变位/标点：全文逐版精读，未发现新增错误（除 R4-1 的 KIT 文本问题）。抽查：ventiquattresimo / ventitré / 13ª / 12ª / 15ª / 44ª / 28º / 24º / 6.558 / 30,7% / 146,3 / 9,214 / l'8 e il 9 dicembre 均正确。
- P5 练习 B 词库单复数提示："Achtung: Einige Wörter stehen im Plural."——Q70 需 finalisti、Q75 需 canzoni，与词库单数形对应正确，非错误。

## 日期星期表（本轮重验，`TZ='Europe/Rome' date -d`，2026-12-05；脚本 62 条断言全过）

2026-12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-01 周二、12-02 周三、12-03 周四、12-04 周五、11-27 周五、11-29 周日、11-30 周一、11-23 周一、12-16 周三、12-18 周五、12-30 周三、12-31 周四、2027-01-07 周四、2027-01-10 周日、1976-12-07 周二、2027-02-16 周二、2027-02-20 周六、2026-10-15 周四、2026-10-28 周三、2026-11-20 周五、2026-11-21 周六、2026-11-24 周二、2026-11-25 周三。

文中全部星期表述核对无误（抽签 12 月 6 日周日；Scala 12 月 7 日周一；Immacolata 12 月 8 日周二；Sarà Sanremo 12 月 11 日周五；德比/Santa Lucia 12 月 13 日周日；第 15 轮 12 月 14 日周一；市场 12 月 1 日周二；Torino FF 闭幕 12 月 2 日周三；Under-30 预映 12 月 4 日周五；BookCity 闭幕 11 月 29 日周日；第 13 轮周一比赛 11 月 30 日周一；Monza–Fiorentina 11 月 23 日周一；欧冠第 5 轮 11 月 24–25 日周二至周三；manovra 委员会截止 12 月 16 日周三；圣诞返校 2027 年 1 月 7 日周四；Gubbio 灯亮至 2027 年 1 月 10 日周日；圣诞市场 Trento 11 月 20 日周五、Aosta 11 月 21 日周六、Verona 11 月 20 日周五、Bolzano 11 月 27 日周五）。脚本初版报出的 4 条“星期不符”经逐条核查均为误报：1 条是年份启发式把邻近的 "Sanremo 2027" 误作该日期的年份（"venerdì 11 dicembre" 实为 2026 年周五，正确）；3 条位于 P7 ERRORI TIPICI 故意错误句及其 Q137–140 引用（"Lunedì 1º dicembre"、"Sabato 13 dicembre" 是待纠正的错误原文，下方已纠正为 Martedì/Domenica）。

## 事实外部核实（本轮新鲜核实两项；其余沿用 round1–3 已核结论复核无误）

- **Euro 2028 抽签（本轮新查 UEFA 官方）：正确。** UEFA.com（2026-12-03 更新）："The UEFA EURO 2028 qualifying draw will take place … in Belfast from 18:00 CET … on Sunday 6 December"；54 队、12 组、6 组 4 队 + 6 组 5 队；Pot 1 为 England, Portugal, France, Germany, Spain, Belgium, Netherlands, Norway, Greece, Italy, Denmark, Croatia——与本版“意大利避开 Francia, Belgio, Olanda, Germania, Spagna, Inghilterra, Portogallo, Danimarca, Norvegia, Croazia e Grecia”逐一相符（除意大利自身外即 Pot 1 全单）；决赛 2028 年 6 月 9 日–7 月 9 日、英格兰/苏格兰/威尔士/爱尔兰合办；预选赛 2027 年 3 月至 11 月；12 组头名 + 8 个成绩最好第二名晋级。全部与 P1 正文一致。
- **下期预告两片 12 月 16 日意大利上映（本轮新查）：正确。** 多家意大利院线日历一致：*Avengers: Doomsday* 与 *Dune – Parte Tre* 同于 2026 年 12 月 16 日周三在意大利上映（JustWatch 指南、UCI Cinemas、MYmovies/Cinefacts 等）。P7 "Natale al cinema (16 dicembre: «Avengers: Doomsday» e «Dune – Parte Tre»)" 正确。
- 其余事实复核 round1/2 结论无误：意甲第 13 轮 8 场比分与积分、Monza–Fiorentina 3–0、欧冠第 5 轮比分与积分、Scala Prima（12 月 7 日周一 18:00、《Otello》、Chung/Michieletto/Jagde/Buratto/Salsi；1976 年首个电视转播 Prima 同样《Otello》）、Santa Lucia（Siracusa pontificale 10.30、processione 15.00、银像 1599 年）、Sarà Sanremo（6 位决赛选手及曲目、胜者由音乐委员会选定、无 televoto、Sanremo 2027 为 2 月 16–20 日）、TotoFestival（Emma Marrone 30.7%、Alfa 22.8%、Jalisse 22.5%）、manovra（6,558 条修正案、约 700 条 segnalati、DPB 10 月 15 日、CdM 10 月 28 日、约 260 亿欧元、157 条、Irpef 33% 至 55,000 欧元、forfettario 100,000 欧元、卫生基金 1,463 亿欧元）、BookCity（第 15 届、537 场、下届 2027 年 11 月 22–28 日）、Bolzano 市场（112 个 casette、11 月 27 日起）、《I Swear》意大利上映 12 月 9 日周三、UEFA 赛季排名 6ª（成品 PDF 现印 6ª，正确）、圣诞市场开市日期（Trento 11 月 20 日、Aosta 11 月 21 日、Verona 11 月 20 日、Bolzano 11 月 27 日、Milano Piazza Duomo 12 月 1 日）、欧战 12 月 10 日周四（Europa League 第 6 轮、Conference League 第 5 轮；Juventus/Milan/Atalanta 三场均在 12 月 10 日）。
- 未独立再核实（记为未核实，非问题）：DPB 10 月 15 日送达日期的原始文件；14 个停课实体（12 大区 + Trento/Bolzano）的官方口径（14+7=21 的实体数自洽）；教宗 12 月 8 日 16:00 在 Piazza di Spagna；Mina 1960 / Verdi / Manzoni / Vermeer 图片说明。

## 红线扫描

全文检索 Ucraina、Russia、Putin、guerra、Geopolitica、Trump、Israele、Palestina、Gaza、Kyiv/Kiev、"Stati Uniti"：新版 `.text.md` **0 命中**。无国际政治内容（manovra 为意大利国内政治，允许；Scala/Sanremo/体育为文化/体育）。

## TO-FILL 登记（与 round1–3 一致，7 处，5 项，未变）

版内 `.text.md` 共 7 处标记，5 项：

1. P1 欧元 2028 分组——抽签后分组、赛程、意大利首战，印前填入。
2. P3 Torino Film Festival 获奖者——三项竞赛获奖者，印前填入。
3. P4 意甲第 13 轮周一两场——Lecce–Atalanta 18.30、Cagliari–Milan 20.45，印前填入结果。
4. P4 Coppa Italia 16 强——Inter–Genoa（12 月 1 日）、Como–Cremonese（12 月 2 日）、Juventus–Sassuolo（12 月 3 日），印前填入结果。
5. P5 Sarà Sanremo 胜者 + 23 Big——周五胜者与 23 位 Big，印前填入。

## ABSTRACT.txt

德语单行，无 ASCII 双引号 ✓（与 round3 同文，未变）："La Lucerna italienische Wochenzeitung VOL.7: die Auslosung der Euro 2028, Otello an der Scala, das lange Wochenende zu Mariä Empfängnis, Serie A, Sanremo Giovani und das Haushaltsgesetz — 8 Seiten, Niveau A2–B2, 150 Übungen mit Lösungen. Italienisch lernen mit Nachrichten."

## 8 卡目检记录（`cards/*.png`，fix9+fix10 同步后 2026-12-05 10:32 渲染，逐张看过）

| 卡 | 所见 | 结论 |
|---|---|---|
| p1-prima | 刊头、横幅、头条、双栏导读、ADESSO TU 1–6、LA SETTIMANA 日程框、IN QUESTO NUMERO、LA PAROLA、球场照片 + 说明、LA DOMENICA DEL 13、IN BREVE 三条全意大利语、QUIZ LAMPO 7–10；页脚 "Seite 1 von 8" | 无溢出/重叠/压字 |
| p2-vita | **Q18 现为 "Noi ___ (andare) al mercatino di Bolzano."**（一行排满、无折行）；新句 "In molte piazze c'è anche il presepe, con le statuine e le luci." 在位；Zajicek 画 + 说明；Nota 框含 il presepe 完整；练习 A–D 齐全；页脚 "Seite 2 von 8" | 无溢出/重叠/压字；两处同步修复在卡片上可见。"E a scuola? Lunedì 7 dicembre le" 接下栏续句，属正常分栏，非截断 |
| p3-cultura | Verdi 肖像 + 说明；Santa Lucia、Torino FF（TO-FILL 可见）、BookCity；练习 A–D（29–46）；练习 C 体例（Q40 "(aprire)"、Q41 "(andare)"、Q42 "(portare)"、Q43 "(chiudersi)"），与 Q18 新体例一致 | 无溢出/重叠/压字 |
| p4-sport | Nazionale 老照片 + 说明；三句新补正文在位——"due pareggi senza gol"、"sogna la rimonta sulla Lazio capolista"、"l'Italia scopre il girone di Euro 2028"；积分表（Lazio 35、Roma 33、Inter 32、Como 29、Milan 27、Frosinone 23、Juventus 21）；第 15 轮赛程表（10 场）；练习 A–D（47–64）；Nota 框含 il pareggio / la rimonta / il girone | 无溢出/重叠/压字 |
| p5-giovani | Mina 1960 照片 + 说明；TO-FILL 可见；练习 A–D（65–82），Q80 题干意大利语目检确认 | 无溢出/重叠/压字。页中留白较大，属版式，非缺陷 |
| p6-approfondimento | 新句 "Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti." 在位；UEFA 框 "Nel ranking stagionale l'Italia è **6ª** con 9,214 punti."；条形图与积分一致、长度成比例；"La 6ª giornata di Champions è l'8 e il 9 dicembre；giovedì 10 dicembre tocca a Europa League e Conference League"；"PROPOSTA ≠ LEGGE" 注；练习 83–100 | 无溢出/重叠/压字 |
| p7-lingua | 语法三栏（futuro / congiuntivo / periodo ipotetico）、ERRORI TIPICI 4 项（均已标出并纠正）、LA PAROLA、LETTERE DEI LETTORI（编辑示例）、FRASI DELLA SETTIMANA 8 句附页码、Manzoni 肖像 + 说明、LA PROSSIMA SETTIMANA 框（含 12 月 16 日两片，已核实正确） | 无溢出/重叠/压字 |
| p8-valutazione | 150 题练习 A–H、答案区全 150 条、分隔符 "— SEITE N —"×8；Q45、Q134 意大利语键目检确认；答案 18 "andiamo – andare: noi andiamo al mercatino" 在位、键未变；Q150 注 "(offene Aufgabe, Mustertext unten) – Mustertext in Kasten H (91 Wörter)" 与页脚间有空隙、未压页脚线；Vermeer 图 + 说明 | 无溢出/重叠/压字。P8 KIT 所记 FLOW OVERFLOW 警示（Q150 注）目检未兑现：注记与页脚间有空隙，属 KIT 已裁定良性 |

## 已知非问题（复核确认，不计问题）

- `adjudicate_it_A.py` FAIL `['content8.py']`：系 fix1 ⑤ 有意改动的预期后果（`content8.py:131` SEITE vs PAGINA 反向还原），不计问题。
- `run.py` P8-keys FLOW OVERFLOW 警告：KIT 已裁定良性；P8 卡片目检确认 Q150 注记完整、与页脚间隔清晰。
- Q150 键差异（"(offene Aufgabe, Mustertext unten)" vs 核心 "✓"/"(tema aperto, testo modello sotto)"）为合法开放题适配，不算问题（p8 compare keydiff=[150] 唯一项）。
- P1/P7 LA PAROLA 第二句德语、P7 FRASI / ERRORI TIPICI 德语注释：属讲解层，非问题。
- Q40/Q42 时态练习（passato prossimo / imperfetto 作语法练习）：可接受，非问题。
- "Prima Diffusa circa 40 luoghi" vs 某来源 "oltre 30 istituzioni"：不同计量单位，仅观察。
- P5 页中留白较大：版式，非缺陷。
- nota_check4 对 P5 "finalista" 的 MISSING 标记：脚本变体逻辑局限（正文有 "i sei finalisti"），非问题；同理 P4 "pareggio" 的 MISSING 标记（脚本变体 `pareggii` 错误，正文为正确复数 `pareggi`），非问题。
- KIT“门禁结果（FIX2 后最终轮）”一节：带日期与产物指纹的历史记录，内容准确，已由 FIX9+FIX10 一节接续当前门禁，不计问题（与 R4-1 的无日期现时指纹表述不同）。

## 工作文件

- 本报告：版内 `proofread-round4.md`（唯一写入的生产文件）。
- 门禁与核查日志：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-de-round4/`（`gates-round4.json` / `gates-round4.log` / `freeze-diff-de.json` / `p8-extract-de.json` / `p8-compare-de.json` / `occlusion-de.json` / `boxtitle-de/` / `spill-de/` / `freeze-baseline/` / `run-gates-round4.py` / `nota_check4.py` / `nota_check4.log` / `q150_check4.py` / `q150_check4.log` / `q150-check4.json` / `print-layout.txt` / `web-layout.txt` / `print-plain.txt` / `web-plain.txt` / `svg-round4-before.sha`）。

## 工作纪律

- 未改任何生产文件（除本报告）；未渲染、未跑 lint、未做 git 操作、未碰其他版/其他周、未取锁。
- 未运行 `dump_reg.py`（round1 已证实其重写 SVG 的副作用）；门禁前后 SVG sha256 校验全过。

## 结论

**未定稿。** fix9+fix10 同步五层全部真实落地，R2-1 已关闭（五词现于本版正文）；本轮全量重读 + 150 题逐题复核 + 8 卡目检 + 机械门禁独立重跑**在渲染成品上未发现任何问题**（门禁全绿：freeze baseline 8/8、freeze diff Latin 380/CJK 44 全 U+3000、p8 CLEAN keydiff=[150]、occlusion 0、boxtitle 0、spill 0、print/web 文字层逐页一致、P8 9.75pt；150 题 0 错配；62 条日期星期断言全过；本轮新验两项外部事实——Euro 2028 抽签、12 月 16 日两片上映——全部正确）。
唯一问题是 **R4-1：版内 `WEEKLY-KIT.md` 顶部核心指纹仍是 build 11 旧值**（print `5b7787f4…`/12,066,157 B、web `bde9d824…`、text `199bf83e…`；"已定稿，round6 零问题；build 11"），与已发货的 build 16 核心（print `0b566ad7…`/12,066,379 B、web `719354c1…`、text `90914e84…`；round8 零问题定稿）不符，且全版 KIT 无一处记录 build 16 核心指纹。修 KIT（仅文本，不改源码、不需重渲染）后，须再做一轮全量校对（round5）至零问题才算定稿。
