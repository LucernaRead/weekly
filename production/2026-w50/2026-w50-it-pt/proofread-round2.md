# 第二轮独立校对报告 — 2026-w50-it-pt

- 版：意大利语目标 × 葡萄牙语读者（it-pt），刊期 2026-12-07–2026-12-13，VOL.7
- 校对轮次：Round 2（fix1 之后的全量重校，SOP §8）
- 校对日期：2026-12-02
- 结论：**未定稿** — 3 项问题（1 重大事实错误 + 2 轻微葡语层问题）

## 结论

本版未定稿。3 项问题见下（R2-1、R2-2、R2-3），均附位置、严重度与修法。builder 修后须再走一轮全量校对。

## 产物 SHA（已核对，与任务给定一致）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print `La-Lucerna-VOL7-it-pt.pdf` | 12,075,802 B，8 页 | `9bf4904b0322e5df62b7e645254ebb799e40dd0ca54eeb0686335496cdc80cd6` |
| web `La-Lucerna-VOL7-it-pt-web.pdf` | 1,076,399 B，8 页 | `4236548fde61df7f78b7f93168fbe4597d6cafca8b2e85623eaf1c254b8bdbfe` |
| text `2026-w50-it-pt.text.md` | 44,824 B，1323 行 | `32445e57ed064d711c077ed806e0f395b8d6f1eadb8eab76cfbe6bde4b990c24` |

core 指纹未变：print `5b7787f4…`（12,066,157 B）、web `bde9d824…`（1,066,914 B）、text `199bf83e…`（43,671 B）。SVG SHA 与 FIX1-LOG 的 fix1b 值一致（p1 `95660120…`、p2 `b4e6f6f2…`、p3 `1aed01c7…`、p4 `5f3cdac3…`、p5 `2577402c…`、p6 `d8e5bcde…`、p7 `c0c7389e…`、p8 `1d0b8674…`）。

## Round 1 三项修复验证 — 全部落地，无残留

- **R1-1（P1 MANOVRA 条）**：P1 IN BREVE / EM RESUMO 的 MANOVRA 条现为 `A partir de 9 de dezembro, os trabalhos recomeçam na comissão. (Página 6)`。print/web/.text.md 三层 `Dal 9 dicembre` = 0。卡面 P1 目检确认。
- **R1-2（P5 E TU? 句）**：P5 E TU? 框现为 `E tu? De que jovem cantor gostas mais? Escreve duas frases em italiano.`。print/web/.text.md 三层 `Quale giovane cantante` = 0。卡面 P5 目检确认。（但该句本身过度翻译，见 R2-1。）
- **R1-3（`(Pagina N)` ×3 + `ore 18`）**：全版 `(Pagina` = 0；`(Página` = 11（P1 IN BREVE 3 处 + P7 FRASI 8 处），与预期一致。P1 SCALA 条现为 `A Prima é na segunda-feira, 7 de dezembro, às 18h`（`ore 18` 已修）。卡面 P1 目检确认。

## 第二轮发现的问题

### R2-1 — P5 E TU? 问句被过度翻译（轻微）

- 位置：P5 右栏 E TU? 框。
- 现文：`E tu? De que jovem cantor gostas mais? Escreve duas frases em italiano.`
- 证据：本版 P2/P3/P4 的 E TU? 框均保留意大利语问句、只译指令（`E tu? Che cosa fai durante il ponte dell'Immacolata? Escreve duas frases…`）。10 个 it-* 兄弟版的 P5 框均为全意大利语。freeze-diff 的 removed strings 证实 P2/P3/P4 只丢了 `Scrivi…` 指令，P5 却丢了整句。map 条目 `map_it.py:263` 翻译了整句。round1 曾照此措辞开方、fix1b 照单执行——本轮按成品现状重新判定，不以“遵照 round1 建议”为准。
- 修法：恢复意大利语问句，保留葡语指令：`E tu? Quale giovane cantante ti piace di più? Escreve duas frases em italiano.`

### R2-2 — P1 IN BREVE SANREMO 条有未译意大利语残片（轻微）

- 位置：P1 IN BREVE / EM RESUMO 框，SANREMO 条。
- 现文：`«Sarà Sanremo» é na sexta-feira, 11 de dezembro: sei finalisti, un posto. (Página 5)`
- 证据：`sei finalisti, un posto` 是葡语句子里的意大利语，与 R1-3 的 `ore 18` 同属同一框内的同一缺陷类。map 条目 `map_it.py:214` 本身保留了该残片。11 个 it-* 版全家一致（family-wide map 行为）；round1 未点名，FIX1-LOG 明确记录因 round1 未列而未动。但这仍是本版葡语层的真实残留；修复只改本版 TR["pt"] map 条目，不动兄弟版。
- 修法：`«Sarà Sanremo» é na sexta-feira, 11 de dezembro: seis finalistas, um lugar. (Página 5)`

### R2-3 — P6 IL RANKING UEFA：名次错误，7ª 应为 6ª（重大 — 事实错误）

- 位置：P6 框 `IL RANKING UEFA`：`Nel ranking stagionale l'Italia è 7ª con 9,214 punti.`
- 证据（2026-12-02 新鲜检索）：意大利 2026-27 赛季系数 9.214 分正确，但赛季排名是英格兰 10.500、葡萄牙 9.900、比利时 9.600、德国 9.571、土耳其 9.500、意大利 9.214、西班牙 9.125——意大利第 6。Football Italia 标题：`Italy remain sixth in the UEFA coefficient rankings`。本框标题 `L'Italia insegue il quinto posto`（追赶第 5）与第 6 一致、与第 7 矛盾。五年排名意大利第 2（93.446），任何读法都得不出第 7。
- 来源：core 文本（core-it text.md 第 1023 行），11 个 it-* 版全家一致。round1 事实清单（§4）未覆盖此断言。修复须改 core（影响全部 11 版）并重渲染。
- 修法：`7ª` → `6ª`（9,214 分正确，不动）。

## 验证记录

### 答案与日期（全量重推）

- 150 题答案全部独立重推，与 P8 RISPOSTE 附录逐题一致；附录 distinct 150 题，missing=[]。题型分布 {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}。
- Q150 模型文 = 91 词（范围 80–100）。
- 全部日期/星期用 `date -d`（Europe/Rome）逐日核对，全部正确，包括 12 月 6 日周日、12 月 7 日周一 … 12 月 13 日周日、2027 年 1 月 7 日周四、2027 年 2 月 16–20 日周二–周六、2027 年 11 月 22–28 日周一–周日、1976 年 12 月 7 日周二。

### 事实新鲜核实（2026-12-02 当日来源）

全部确认（除 R2-3 外）：Euro 2028 抽签（12 月 6 日周日 18:00 CET、贝尔法斯特、意大利头号种子、11 支回避的一档队与所列完全一致、54 队、12 组、12 个小组第一 + 8 个成绩最好第二、预选赛 2027 年 3–11 月、决赛圈 2028 年 6 月 9 日–7 月 9 日，UEFA 官网）；意甲第 13 轮全部 8 场结果 + 积分榜（拉齐奥 35、罗马 33、国米 32、科莫 29、米兰 27、弗罗西诺内 23、尤文 21；表注“Dopo 8 partite”，为周一比赛前、米兰到 30 分之前）；第 12 轮 Monza–Fiorentina 3–0（Varela 45' 点球、51'；Robinson 59'；Monza 10 分、Fiorentina 9 分）；第 15 轮全部 10 场/时间与报纸完全一致；欧冠第 5 轮（Como–AEK 1–0、Man City–Napoli 2–2、Inter–Stuttgart 2–0、PSG–Roma 2–2；Como 第 3 名 12 分、Inter 第 12 名 9 分、Roma 第 25 名 5 分、Napoli 第 28 名 4 分；第 6 轮 12 月 8–9 日）；Scala Prima（12 月 7 日 18:00、《Otello》、Chung 音乐总监首秀、Michieletto 首个 Prima、Jagde/Buratto/Salsi、Rai 1 自 17:45、Prima Diffusa 自 11 月 30 日、Under-30 预演 12 月 4 日、1976 年首次电视转播同为《Otello》Kleiber/Zeffirelli）；Santa Lucia 锡拉库萨（12 月 13 日、pontificale 10:30、processione 15:00、1599 年 Pietro Rizzo 银像、cuccìa/arancine、北部 12–13 日夜送礼）；Sarà Sanremo（12 月 11 日周五 21:30 Rai 1、Teatro del Casinò、6 决赛选手 + 6 首歌名全部准确、仅 Commissione Musicale、无 televoto、同夜公布 23 Big、胜者为第 24 位 Campione、Sanremo 2027 为 2 月 16–20 日 Ariston、De Martino 艺术总监）；TotoFestival（Emma Marrone 30.7%、Alfa 22.8%、Jalisse 22.5%、两周约 16,000 张 schedine）；Manovra DPB（2027 年增长 +0.8% / 赤字 −3.4%、6,558 项 emendamenti、约 700 项 segnalati、12 月 3–4 日投票、12 月 9 日复会、12 月 10 日截止、12 月 16 日前收尾、12 月 18 日 Aula、10 月 28 日 CdM、约 260 亿、Irpef 33% 至 55,000 欧元（art. 9）、forfettario 100,000 欧元（VAT 85,000 欧元待欧盟批准）、卫生基金 1,463 亿欧元（+34 亿））；BookCity 第 15 届（11 月 23–29 日、11 月 29 日 Teatro Franco Parenti 闭幕 Harvey + Giordano）；537 为 BookCity 自行策展的子集 vs 1400+ 总活动数——一致；Gubbio 树（750 米、基底约 450 米、1991 年起吉尼斯、1981 年起 Alberaioli、12 月 7 日 18:20 亮灯、Bebe Vio Grandis、首次与圣彼得广场联合亮灯、灯至 2027 年 1 月 10 日）；Bolzano 集市（112 casette、11 月 27 日起、Piazza Walther，11 月 26 日开幕）；Trento 11 月 20 日、Aosta 11 月 21 日、Verona 11 月 20 日、Milano Duomo 12 月 1 日；电影 12 月 16 日《Avengers: Doomsday》+《Dune – Parte Tre》（均为意大利上映）；《I Swear》12 月 9 日；Coppa Italia 16 强 Inter–Genoa 12 月 1 日（新鲜确认；Como–Cremonese 12 月 2 日、Juventus–Sassuolo 12 月 3 日为 round1 核实）；教宗 Piazza di Spagna 12 月 8 日 16:00（梵蒂冈官网新鲜确认）。

### 机械门禁（全部独立重跑，全部通过）

- `freeze.py baseline`（core 自复现）：8/8 SVG 字节一致；core SVG 重哈希未变。
- `freeze.py diff`（core vs 本版）：rc=0；新增 CJK 36（全为 U+3000 家具分隔符）；新增拉丁串 296。
- `p8.py extract`：150/150 noted。`p8.py compare` vs core：CLEAN，missing=[]、extra=[]、keydiff=[150]（Q150 Scrittura note 转向，与 it-ja 先例相同，信息性，非缺陷）。
- `occlusion_audit.py`：自测 OK（6 类 planted 全部触发、干净对照静默）；0 旗；core 0；NEW vs core 0。
- `boxtitle_check.py`：0 DEFECT，24 标题，208 正文行。
- `spill_sweep.py`：0 SPILL，29 框，62 候选，62 OBSERVE（与 round1/fix1b 相同基线）。
- `adjudicate_it_B.py pt`：PASS。
- print/web 文字层：pdftotext 各 45,580 B、逐字节一致；PyMuPDF 逐页排序文本 8 页全部一致。P8 最小字号两版均为 9.75pt（恰为 SOP §1.1 下限，与 core 相同）。
- 徽章节点（SVG）：A2 49 / B1 73 / B2 33，与 round1 及 core 一致。
- ABSTRACT.txt：葡语单行，无 ASCII 双引号，含刊名/目标语/A2–B2/150 题/8 页。
- 红线扫描（print 文本）：Ucraina/Russia/Putin/guerra 0；SOP/KIT/VOL.6/VOL.9 0。
- freeze-diff 新增串审计：296 条新增拉丁串逐条读过，仅 R2-1、R2-2 两处异常；其余意大利语词为带葡语注释的引文、作品名（`«Otello» di Verdi`）或答案键，均合法。

### 卡面目检（8/8，`cards/p1–p8.png`，1950×2700）

- P1：干净；IN BREVE 三项 R1 修复均在版面可见；`sei finalisti, un posto` 可见（R2-2）。页脚 `Página 1 de 8`。
- P2：干净；正文跨栏续接（常规报纸流）；E TU? 框为意大利语问句 + 葡语指令（frozen 模式）。页脚 `Página 2 de 8`。
- P3：干净；Verdi 肖像 + 图注无误；`TO-FILL`（Torino Film Festival 得奖者）可见。页脚 `Página 3 de 8`。
- P4：干净；第 15 轮赛程表整齐；分类框数值与正文一致；E TU? 框为意大利语问句 + 葡语指令。页脚 `Página 4 de 8`。
- P5：干净；E TU? 框全葡语（R2-1）在版面可见；Mina 照片 + 图注无误。页脚 `Página 5 de 8`。
- P6：干净；柱状图清晰、数值与正文一致；IL RANKING UEFA 框 `l'Italia è 7ª con 9,214 punti` 在版面可见（R2-3），其标题 `L'Italia insegue il quinto posto` 与第 6 一致、与第 7 矛盾。页脚 `Página 6 de 8`。
- P7：干净；ERRORI TIPICI 框 4 条 + 葡语注释；FRASI DELLA SETTIMANA 8 条 +（Página N）引用；LA PROSSIMA SETTIMANA 条带干净；Manzoni 照片 + 图注无误。页脚 `Página 7 de 8`。
- P8：干净；150 条答案注释全部在版、版面内无溢出；Q150 模型文在 H 框内；Vermeer 配图 + 图注无误。页脚 `Página 8 de 8`。
- 无溢出、无遮挡、无压页脚。8 张卡面图片与文字内容相符。
- **词框/列表跨栏断裂（单列检查）**：P3-D（44–46）、P4-C（56–59）、P5-D（80–82）三处练习节跨栏——均为整题移入下一栏（P3 的 Q46 独占第 4 栏顶、P4 的 Q58–59 移入第 3 栏、P5 的 Q82 独占第 4 栏顶），无任何单题、单框在栏中断裂；版式与 core 一致。无缺陷。

## 已核查、非缺陷（不重列为问题）

- P8 的 38 条意大利语动词范式注解：round1 §7 已裁定为非缺陷（范式/时态名本身即学习对象）；其余 111 条注释为葡语；150 条答案键与 core 一致。本轮不重列。
- Q150 keydiff [150]：信息性，与 it-ja 先例相同。
- 意大利语框标题（`LO SAPEVI?`、`LA FRASE PER RICORDARE`、`IL PROGRAMMA` 等）：frozen core，兄弟版一致。
- P2/P3/P4 E TU? 意大利语问句：frozen core，全家模式；仅 P5 异常（R2-1）。
- P7 ERRORI TIPICI 两条（`Lunedì 1º dicembre`、`Sabato 13 dicembre`）：有意错误、就地纠正。
- P8 阅读故事（Luca 12 月 7 日因 Sant'Ambrogio 不上学、去看 Prima Diffusa）与 P2 一致：米兰 patron 日停课为市政决定，Lombardia 大区层面开学。
- Q80 Vero/Falso 陈述为葡语（`Há seis finalistas do Sanremo Giovani`）：11 版全家一致的 map 设计（`map_it.py:139`），Q81/Q82 陈述在 11 版均保留意大利语；非本版异常。
- 学校 12 月 7 日停课数 14：两家 11 月 30 日来源（tecnicadellascuola、alphabetcity）证实 Molise 依地方决议（n. 124，2026 年 4 月 28 日）停课；教育部汇总表列 13（未含 Molise 决议）。本版 14 停课 / 7 开学与地方决议来源一致，不列为缺陷。算术 14+7=21（19 大区 + 2 自治省）内部一致。
- TO-FILL 7 处（Euro 抽签分组、周一意甲赛果、Coppa Italia 16 强赛果、Torino Film Festival 得奖者、Sanremo 胜者 + 23 Big）为 KIT/core 一致的预期占位，非问题。周一赛果现已知（Lecce 1–2 Atalanta、Cagliari 0–1 Milan），但填入属另轮工作（round1 §9）。

## 未决歧义（不列为缺陷，供 builder 参考）

- Prima Diffusa “circa 40 luoghi” vs 来源 “oltre 30 istituzioni culturali” / 10,000 免费名额——单位不同（luoghi vs istituzioni），大致一致；round1 已核实。
- Gubbio 线缆 8,500 m（Regione Umbria / seasia）vs 一源约 7.5 km——8,500 m 有支持；不列为问题。
- 本轮未重复新鲜检索、沿用 round1 同日核实：DPB 送布鲁塞尔 10 月 15 日、BookCity 下届 2027 年 11 月 22–28 日、Coppa Italia 12 月 2–3 日赛程、欧联/欧协联 12 月 10 日轮次、Piazza Navona 12 月 1 日开幕。

## 本轮工作方式

只读核对：未 commit、未 push、未跑 `lint --write`、未渲染、未取锁、未改版文件、未直接 import `content*.py`。Python 一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`。临时文件只在 workspace 下 scratch（见工作日志）。磁盘 2026-12-02 复核：105G 已用 / 150G，45G 可用。
