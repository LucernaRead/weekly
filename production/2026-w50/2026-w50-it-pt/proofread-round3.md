# 第三轮独立校对报告 — 2026-w50-it-pt

- 版：意大利语目标 × 葡萄牙语读者（it-pt），刊期 2026-12-07–2026-12-13，VOL.7
- 校对轮次：Round 3（fix9+fix10 同步后的全量重校，SOP §8）
- 校对日期：2026-12-05
- 结论：**定稿** — 一整轮全量校对零问题，几何审计零 flag

## 结论

本版定稿。无问题清单——本轮未发现任何问题（含 round2 的 3 项已全部验证修复、fix9+fix10 六处同步已逐层验证、150 题逐题重推一致、外部事实新鲜核实一致、8 卡逐张目检干净、共享门禁全部独立重跑通过）。

## 产物 SHA（已核对，与任务给定一致）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print `La-Lucerna-VOL7-it-pt.pdf` | 12,076,084 B，8 页 | `f50848efba82863f40768e7b44f72b7f30f5fa20c3a250f940efff482b955e04` |
| web `La-Lucerna-VOL7-it-pt-web.pdf` | 1,076,681 B，8 页 | `b07703a1bc670d22dc7b7f09c3be62dbffb386d35794a8ef5423566f9d66384c` |
| text `2026-w50-it-pt.text.md` | 45,195 B，1323 行 | `951e1820fdedb16bf8542d655ce52cfea53cbbd88a70a3970141925286bfd375` |

- SVG 8 张 SHA 与 KIT 的 fix9+fix10 值逐字节一致（p1 `7596ce1c…`、p2 `cd673f88…`、p3 `1aed01c7…`、p4 `59c005aa…`、p5 `8e2daecc…`、p6 `4d79f6c8…`、p7 `c0c7389e…`、p8 `1d0b8674…`）。
- 核心指纹未变（build 16）：print `0b566ad7…`（12,066,379 B）、web `719354c1…`（1,067,157 B）、text `90914e84…`（44,032 B，1658 行）。

## Round 2 三项修复验证 — 全部落地，无残留

- **R2-1（P5 E TU? 问句恢复意大利语）**：P5 E TU? 框现为 `E tu? Quale giovane cantante ti piace di più? Escreve duas frases em italiano.`（意大利语问句 + 葡语指令，与 P2/P3/P4 模式一致）。print/web/.text.md 三层 `De que jovem cantor` = 0。卡面 P5 目检确认。
- **R2-2（P1 IN BREVE SANREMO 条）**：现为 `«Sarà Sanremo» é na sexta-feira, 11 de dezembro: seis finalistas, um lugar. (Página 5)`。葡语层 `sei finalisti, un posto` = 0；唯一残留一处在 P5 `I GIOVANI IN NUMERI` 框（`Sanremo Giovani: sei finalisti, un posto tra i Big di Sanremo 2027.`），属意大利语核心正文（FIX2-LOG 已明言保留），非缺陷。卡面 P1 目检确认。
- **R2-3（P6 UEFA 排名 7ª → 6ª）**：现为 `Nel ranking stagionale l'Italia è 6ª con 9,214 punti.`；全版 `7ª` = 0。卡面 P6 目检确认。本轮新鲜核实（见 §事实）：UEFA 官网赛季 EPS 表意大利 9,214 分第 6，`6ª` 正确。

## fix9+fix10 同步验证 — 六处全部落地（三层逐项核对）

| 位置 | 改动 | SVG | .text.md | print 文字层 |
|---|---|---|---|---|
| P2 正文 | 加 `In molte piazze c'è anche il presepe, con le statuine e le luci.` | ×1 | ×1 | ×1 |
| Q18 题干 | `Noi ___ al mercatino di Bolzano.` → `Noi ___ (andare) al mercatino di Bolzano.`（键 `andiamo` 不变） | ×1 | ×1 | ×1 |
| P4 赛果 | `Sassuolo–Napoli 0–0 — due pareggi senza gol.` | ×1 | ×1 | ×1 |
| P4 赛果 | 加 `La Roma, seconda a due punti, sogna la rimonta sulla Lazio capolista.` | ×1 | ×1 | ×1 |
| P4 赛果 | 加 `Domenica 6 dicembre, a Belfast, l'Italia scopre il girone di Euro 2028: i dettagli sono a pagina 1.` | ×1 | ×1 | ×1 |
| P6 正文 | 加 `Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti.` | ×1 | ×1 | ×1 |

- 旧裸题干 `Noi ___ al mercatino di Bolzano.` ×0；`6ª` 排名句在位；`18.20` ×3、`17.30` ×0。
- print 文字层核对用按栏重建的阅读序（`pdftotext` 原始提取会跨栏交错，六句中四句在该提取下误报 0；按栏重建后六句各 ×1——属提取 artifact，非内容缺失）。
- 五词与核心 build 16 逐字一致（freeze diff：核心修正串 added/removed `17.30`/`7ª`/`18.20`/`6ª` 均为 0）；讲解层未动。

## 验证记录

### 答案与日期（全量重推）

- 150 题答案全部独立重推，与 P8 RISPOSTE 附录逐题一致；附录 distinct 150 题，missing=[]。题型分布 {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，与核心一致。
- Q150 模型文实数 91 词（范围 80–100）。
- 附录 150 行与 print P8 文字层比对：145 行逐字命中；余 5 行（15/64/85/109/110）为提取空格 artifact——按栏重建后 15、64 命中；85 的减号 `−`（U+2212）与 109/110 的箭头 `→`（U+2192）在 print 层均在位，仅提取时空格合并（`35 −33 = 2`、`congiuntivo→condizionale`），内容一致。
- 徽章节点（SVG 文本节点，ET 计数）：A2 49 / B1 73 / B2 33，与核心及 round2 一致。
- 全部日期/星期用 `date -d`（Europe/Rome）逐日核对，全部正确，包括 12 月 6 日周日、12 月 7 日周一 … 12 月 13 日周日、2027 年 1 月 7 日周四、2027 年 2 月 16–20 日周二–周六、2027 年 11 月 22–28 日周一–周日、1976 年 12 月 7 日周二。

### 事实新鲜核实（2026-12-05 当日来源）

全部确认，无例外：

- **UEFA 赛季系数**：意大利第 6、9.214 分（英格兰 10.500、葡萄牙 9.900、比利时 9.600、德国 9.571、土耳其 9.500、西班牙 9.125；五年表意大利 93.446 第 2）——Football Italia / livescore 等多源一致；框标题 `L'Italia insegue il quinto posto` 与第 6 自洽。
- **Gubbio 点灯 18.20（重点复核）**：正确。Comune di Gubbio 官网 11 月 27 日节目单：16:45 集合、17:15 表演、17:50 第一次梵蒂冈连线、**18:20 点灯时刻**；17:30 是圣彼得广场仪式的开始时间（梵蒂冈官网），不是点灯时刻。fix7 改 17.30 的方向确为错误；core-it round6 裁定（18.20 正确）得本次新鲜核实支持。750 米、基底约 450 米、1991 年起吉尼斯、1981 年起 Alberaioli、Bebe Vio Grandis、首次与圣彼得广场联合亮灯、灯至 2027 年 1 月 10 日，均一致。
- **Euro 2028 抽签**：12 月 6 日周日 18:00 CET、贝尔法斯特 ICC、54 队、12 组（6 组 4 队 + 6 组 5 队）、意大利一档种子、回避的 11 队（法国、比利时、荷兰、德国、西班牙、英格兰、葡萄牙、丹麦、挪威、克罗地亚、希腊）与报纸逐字一致、12 组第一 + 8 个成绩最好第二晋级、预选赛 2027 年 3–11 月、决赛圈 2028 年 6 月 9 日–7 月 9 日英/苏/威/爱——UEFA 官网。
- **意甲第 13 轮**：全部 8 场 + 周一 2 场 + 积分榜与报纸逐字一致（Venezia–Bologna 0–0、Frosinone–Parma 3–0、Torino–Lazio 1–2、Inter–Genoa 4–0、Udinese–Fiorentina 1–0、Sassuolo–Napoli 0–0、Roma–Monza 4–0、Como–Juventus 3–0；Lecce–Atalanta 1–2、Cagliari–Milan 0–1；Lazio 35、Roma 33、Inter 32、Milan 30、Como 29、Frosinone 23、Juventus 21）。报纸积分榜为“8 场后”快照（Milan 27，赛前），注脚已说明。第 12 轮 Monza–Fiorentina 3–0（Varela 45' 点球、51'；Robinson 59'；Monza 10 分、Fiorentina 9 分）与 round2 核实一致。
- **欧冠第 5 轮**：Como–AEK 1–0、Man City–Napoli 2–2、Inter–Stuttgart 2–0、PSG–Roma 2–2；Como 第 3 名 12 分、Inter 第 12 名 9 分、Roma 第 25 名 5 分、Napoli 第 28 名 4 分；第 6 轮 12 月 8–9 日——多源一致。
- **Scala Prima**：12 月 7 日 18:00、《Otello》、Chung 音乐总监首秀、Michieletto 首个 Prima、Jagde/Buratto/Salsi、Rai 1 自 17:45、Prima Diffusa 自 11 月 30 日、Under-30 预演 12 月 4 日、1976 年首次电视转播同为《Otello》Kleiber/Zeffirelli——La Scala 官网/多源一致。
- **Santa Lucia**：12 月 13 日周日、锡拉库萨 pontificale 10:30、processione 15:00、1599 年 Pietro Rizzo 银像、cuccìa（不吃面包意面）、巴勒莫 arancine、北部 12–13 日夜送礼——多源一致。
- **Sarà Sanremo**：12 月 11 日周五 21:30 Rai 1、Teatro del Casinò、6 决赛选手 + 6 首歌名全部准确、仅 Commissione Musicale（无 televoto）、胜者为第 24 位 Campione、同夜公布 23 Big、Sanremo 2027 为 2 月 16–20 日 Ariston、De Martino 艺术总监——多源一致。
- **Manovra**：DPB 10 月 15 日送布鲁塞尔、2027 年增长 +0,8% / 赤字 −3,4%、6,558 项 emendamenti、约 700 项 segnalati（11 月 26 日）、12 月 3–4 日投票、12 月 9 日复会、12 月 10 日截止、12 月 16 日前收尾、12 月 18 日 Aula、12 月 31 日前终批否则 esercizio provvisorio、约 260 亿、157 条、10 月 28 日 CdM、Irpef 33% 至 55,000 欧元（art. 9）、forfettario 100,000 欧元（待欧盟批准）、卫生基金 1,463 亿欧元（+34 亿）——多源一致。
- 其余沿用 round1/round2 12 月 2 日核实且无相反信号：BookCity 第 15 届（11 月 23–29 日、537 场、Harvey + Giordano）、Bolzano 112 casette（11 月 27 日起）、Trento/Aosta/Verona/Milano Duomo/Piazza Navona 集市日期、教宗 Piazza di Spagna 12 月 8 日 16:00、学校 12 月 7 日 14 停课/7 开学、电影 12 月 16 日《Avengers: Doomsday》+《Dune – Parte Tre》与 12 月 9 日《I Swear》、TotoFestival 百分比（Emma Marrone 30.7%、Alfa 22.8%、Jalisse 22.5%）、Verdi/Manzoni/Vermeer 图注。

### 机械门禁（全部独立重跑，全部通过）

- `freeze.py baseline`（本版自复现）：**8/8 SVG byte-identical**。
- `freeze.py diff`（core build 16 vs 本版）：rc=0；新增 CJK 36 字（全为 U+3000 家具分隔符）；新增 Latin 串 297 条；核心修正串 added/removed `17.30`/`7ª`/`18.20`/`6ª` 均为 0。
- 新增 Latin 串审计：295 条 added_strings（freeze-diff-pt.json）逐条过筛——意大利语残留 0。32 条初筛命中均为误报：葡语同形词（`mais` 含 `mai`、`depois` 含 `poi`、`final`/`Natal` 含 `al`）、被引用的意大利语词（Nota 词注、`«Otello» di Verdi`、答案键、语法术语 `passato prossimo`/`futuro semplice`/`congiuntivo`），均属设计内合法内容。
- `p8.py extract`：**150/150** noted。`p8.py compare` vs 核心：**CLEAN**，missing=[]、extra=[]、keydiff=[150]（Q150 Scrittura 注解改向，信息性，与 it-ja 先例相同，非缺陷）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全触发，干净对照静默）；**0 flags**。
- `boxtitle_check.py`：**0 DEFECT**，24 titles，209 body lines。
- `spill_sweep.py`：**0 SPILL**，29 boxes，63 candidates，63 OBSERVE。
- `sweep_it_B.py`（溢出扫查）：**0 flags**。
- `adjudicate_it_B.py pt`：**PASS**。
- print/web 文字层：pdftotext 各 **45,970 B、逐字节相同**；PyMuPDF 逐页排序文本 8 页全部一致。P8 最小字号两版均为 **9.75pt**（恰为 SOP §1.1 下限，与核心同）。
- ABSTRACT.txt：葡语单行，无 ASCII 双引号，含刊名/目标语/A2–B2/150 题/8 页。
- 红线扫描（print 文本）：Ucraina/Russia/Putin/guerra/SOP/KIT/VOL.6/VOL.9 均为 0。
- TO-FILL 7 处，与 KIT 一致，属披露占位，非问题。

### 卡面目检（8/8，`cards/p1–p8.png`，1950×2700）

- P1：干净；IN BREVE 三条全葡语；`IL GIRONE (TO-FILL)` 为披露占位；页脚 `Página 1 de 8`。
- P2：干净；presepe 句、Q18 `(andare)`、`18.20` 三处在位；Zajicek 图 + 图注无误；页脚 `Página 2 de 8`。
- P3：干净；Verdi 肖像 + 图注无误；Torino Film Festival TO-FILL 可见；Q46 整题移入第 4 栏顶；页脚 `Página 3 de 8`。
- P4：干净；三处 fix9 补入在位；积分榜 + 15 轮赛程表完整；Q58–59 整题移栏；页脚 `Página 4 de 8`。
- P5：干净；E TU? 框为意大利语问句 + 葡语指令（R2-1 修复在卡面确认）；Mina 图 + 图注无误；Q82 整题移栏；页脚 `Página 5 de 8`。
- P6：干净；copertura 句在位；UEFA 框 `è 6ª con 9,214 punti` 在位；柱状图数值与比例一致；页脚 `Página 6 de 8`。
- P7：干净；三级语言点、ERRORI TIPICI、LA PAROLA、读者来信（披露示例）、FRASI 8 条、下期预告均正常；Manzoni 图 + 图注无误；页脚 `Página 7 de 8`。
- P8：干净；113–150 题 + 全部答案附录 1–150 + Q150 模型文 + Vermeer 图完整，无溢出；页脚 `Página 8 de 8`。
- 无溢出、无遮挡、无压页脚。8 张卡面与文字内容相符。
- **词框/列表跨栏断裂（单列检查）**：P3 的 Q46、P4 的 Q58–59、P5 的 Q82 均为整题移入下一栏，无任何单题、单框在栏中断裂；版式与 core 一致。无缺陷。

## 已核查、非缺陷（不重列为问题）

- P8 的 38 条意大利语动词范式注解：round1 §7 已裁定为非缺陷（范式/时态名本身即学习对象）；其余 111 条注释为葡语；150 条答案键与核心一致。本轮不重列。
- Q150 keydiff [150]：信息性，与 it-ja 先例相同。
- 意大利语框标题（`LO SAPEVI?`、`LA FRASE PER RICORDARE`、`IL PROGRAMMA` 等）：frozen core，兄弟版一致。
- P2/P3/P4/P5 E TU? 意大利语问句 + 葡语指令：frozen core，全家模式；P5 的 R2-1 已修回此模式。
- P5 `I GIOVANI IN NUMERI` 框 `sei finalisti, un posto`：意大利语核心正文，FIX2-LOG 明言保留。
- P7 ERRORI TIPICI 两条（`Lunedì 1º dicembre`、`Sabato 13 dicembre`）：有意错误、就地纠正。
- P8 阅读故事（Luca 12 月 7 日因 Sant'Ambrogio 不上学、去看 Prima Diffusa）与 P2 一致：米兰 patron 日停课为市政决定，Lombardia 大区层面开学。
- Q80 Vero/Falso 陈述为葡语（`Há seis finalistas do Sanremo Giovani`）：11 版全家一致的 map 设计，Q81/Q82 陈述在 11 版均保留意大利语；非本版异常。
- 学校 12 月 7 日停课数 14：round2 已核实（Molise 地方决议 n. 124，2026 年 4 月 28 日；教育部汇总表列 13，未含该决议）。本版 14 停课 / 7 开学与地方决议来源一致；算术 14+7=21（19 大区 + 2 自治省）内部一致。
- TO-FILL 7 处（Euro 抽签分组、周一意甲赛果、Coppa Italia 16 强赛果、Torino Film Festival 得奖者、Sanremo 胜者 + 23 Big）为 KIT/core 一致的预期占位，非问题。
- Prima Diffusa “circa 40 luoghi” vs 来源 “oltre 30 istituzioni culturali”：单位不同（luoghi vs istituzioni），大致一致；round2 已核实，不列为问题。
- Gubbio 线缆 8,500 m（一源约 7.5 km）：8,500 m 有翁布里亚旅游官网支持；不列为问题。
- P7 A2 未来时专栏例句 `«Domenica abbiamo saputo il girone; venerdì vedremo la finale di Sanremo Giovani»`：句法正确；前半句 passato prossimo 指 12 月 6 日（阅读周之前已发生的抽签），后半句 futuro 指 12 月 11 日，是本周时间线的对照例句，非错误。不列为问题。

## 供下轮填数参考（非本版问题，TO-FILL 现已知）

- 周一意甲（11 月 30 日）：Lecce 1–2 Atalanta、Cagliari 0–1 Milan（Milan 至 30 分，积分榜第 4）。
- Coppa Italia 16 强：Inter–Genoa 1–0（12 月 1 日）、Como–Cremonese 0–2（12 月 2 日）、Juventus–Sassuolo 2–1（12 月 3 日）。
- Torino Film Festival 第 44 届：最佳影片《L'Espèce explosive》（Too Many Beasts），Sarah Arnold；评审团特别奖《Girl in the Night》，Luka Marčetić；纪录片《Dream of Another Summer》，Irene Bartolomé；短片并列《Qué tú hace, Sara?》与《Monochrome》。
- Euro 2028 抽签结果与 Sarà Sanremo 胜者 + 23 Big 待 12 月 6 日、12 月 11 日晚揭晓后填入。

## 本轮工作方式

只读核对：未 commit、未 push、未跑 `lint --write`、未渲染、未取锁、未改版文件、未直接 import `content*.py`。Python 一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`。门禁脚本为 sync-fix9fix10 版改路径后存本轮 scratch（`adjudicate_it_B.py` / `map_it.py` / `apply_fanout_it.py` / `sweep_it_B.py` 为只读复制）。临时文件只在 workspace 下 scratch（见工作日志）。
