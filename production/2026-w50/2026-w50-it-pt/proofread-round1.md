# Proofread Round 1 — 2026-w50-it-pt（意大利语 × 葡萄牙语读者）

**结论：未定稿（NOT FINAL）。** 本轮发现 2 项轻微（minor）+ 1 项修饰性（cosmetic）问题，
全部在葡语讲解层。请按 §8 修复源码、重新渲染后，另开第 2 轮全量校对（SOP §8.4）。

- 刊期：2026-12-07–2026-12-13，VOL.7
- 版目录：`production/2026-w50/2026-w50-it-pt/`
- 核心（已定稿，build 11）：`production/2026-w50/core-it/`
- 校对时间：2026-12-02（独立第 1 轮；fix1 已落地并在本轮逐项复核）
- 工作日志：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-pt-round1/ROUND1-WORKLOG.md`

## 产物 SHA（实测，与 FIX1-LOG / KIT 一致）

| 产物 | 大小 | sha256 |
|---|---|---|
| `La-Lucerna-VOL7-it-pt.pdf`（print） | 12,075,735 B，8 页 | `539d3cae8b16efe97e06b9ec6015cc45ae1ddeda52e2bf2f8aee401dc06ed819` |
| `La-Lucerna-VOL7-it-pt-web.pdf`（web） | 1,076,339 B，8 页 | `87842b1dd8274781cbccce345f5cfb480bc459d635af6e3100bc6eaee3dce489` |
| `2026-w50-it-pt.text.md` | 44,811 B，1323 行 | `c3ca80d99aed93b8aad90fcabf5140340f29952b78bb17ce593a354d7327ee67` |

## 1. fix1 两项复核：均通过

**1.1 Q45/Q134 答案键恢复意大利语。** SVG 内两键确为：
`45. Santa Lucia è domenica 13 dicembre. — Soggetto + verbo + data`；
`134. Il sorteggio è a Belfast. — Soggetto + verbo + luogo`。
SVG 内仅存的两处葡语 `Santa Luzia é domingo` / `O sorteio é em Belfast`
分别为 Q32 与 Q5 的注解行，不是键。Print/web 两 PDF 文字层与.text.md（L1103/L1291）
均含意大利语两键；P8 卡片目检确认。

**1.2 P4/P8 配对题指引缩短。** `Associa palavras` 恰 3 处（P2 D、P4 B、P8 F），
长版 `Associa palavras e definições` 在.py 源码、SVG、两 PDF 文字层中均为 0 处。
P4 与 P8 卡片目检：指引与右栏正文均有清晰空隙；occlusion 重跑 0 flags。

## 2. 150 题独立重推：全部正确

逐题对照题面/原文/图表重算，1–150 答案键全部正确。
- 编号连续无缺重；页分布 {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}。
- 图表算术：35−33=2、33+32=65；Q88 图表数据为真实数据（与 P4/P6 表一致）。
- 模型文 Q150 实测 91 词（80–100 要求内）。
- P7 八句金句逐字出自本期正文，页码标注正确。

## 3. 日期星期：全部正确

`date -d`（Europe/Rome）逐一核实 2026-11-20 至 2027-11-28 间全部星期表述：
P1 LA SETTIMANA、MD15 赛程表、P6 时间线（3–4/9/10/12–13/16/18 日）、
「si rientra giovedì 7 gennaio 2027」（确为周四）、BookCity 下届 2027-11-22–28（周一至周日）均正确。
P7 ERRORI TIPICI 内的 «Lunedì 1º dicembre» / «Sabato 13 dicembre» 为故意错例，当场已纠正，不计为错误。

## 4. 事实核实：全部确认（2026-12-02 当日新鲜检索）

- Euro 2028 抽签：12 月 6 日周日 18:00（意大利时间）贝尔法斯特，意大利头号种子；
54 队 12 组、预选赛 2027 年 3–11 月、决赛圈 2028 年 6 月 9 日–7 月 9 日；
需回避的 11 队名单与报纸逐字一致（Francia, Belgio, Olanda, Germania, Spagna, Inghilterra,
Portogallo, Danimarca, Norvegia, Croazia, Grecia）。
- 意甲第 13 轮 8 场结果 + 积分榜（Lazio 35 / Roma 33 / Inter 32 / Como 29 / Milan 27 /
Frosinone 23 / Juventus 21）+ 第 15 轮赛程全部与实时赛果一致；
周一两场（Lecce–Atalanta 18:30、Cagliari–Milan 20:45，CET）时间正确。
- 欧冠第 6 轮 12 月 8–9 日；欧联第 6 轮 12 月 10 日（Juventus、Milan 在列）；
欧协联第 5 轮 12 月 10 日（Riga–Atalanta）——P1「GIO 10 Coppe europee: Juventus, Milan e Atalanta
in campo」与 P6 欧洲赛程段均正确。
- Scala Prima：12 月 7 日周一 18:00《Otello》，Chung 首任音乐总监、Michieletto 首次执导 Prima、
Jagde/Buratto/Salsi，Rai 1 自 17:45 直播，Prima Diffusa 11 月 30 日–12 月 7 日，
Under-30 预演 12 月 4 日，1976 年首次电视直播同为《Otello》（Kleiber/Zeffirelli）。
- Santa Lucia：锡拉库萨 12 月 13 日，pontificale 10:30、processione 15:00，银像 1599 年，
cuccìa / arancine 习俗。
- Sarà Sanremo：12 月 11 日周五 21:30 Rai 1，Teatro del Casinò，6 位决赛选手 + 6 首歌名逐字一致；
仅音乐委员会决定、无 televoto；De Martino 艺术总监；当晚揭晓 23 Big；胜者为第 24 位 Campione；
Sanremo 2027 于 2 月 16–20 日在 Ariston。
- TotoFestival：Emma Marrone 30.7%、Alfa 22.8%、Jalisse 22.5%，两周近 16,000 张 schedine。
- Manovra：DPB 2027 增长 +0.8%、赤字 3.4% GDP；6,558 修正案、约 700 segnalati；
委员会首轮投票 12 月 3–4 日、12 月 9 日复会、报告人/政府修正案截止 12 月 10 日、
委员会收尾 12 月 16 日、进 Aula 12 月 18 日；约 260 亿、157 条、部长会议 10 月 28 日；
Irpef 33% 至 55,000 欧（第 9 条）、forfettario 100,000 欧（待欧盟批准）、
卫生基金 146.3B、较 2026 年 +3.4B。
- BookCity：第 15 届、537 场 BookCity 直办活动、11 月 29 日在 Teatro Franco Parenti 闭幕
（Samantha Harvey + Paolo Giordano）、下届 2027 年 11 月 22–28 日。
- Gubbio 圣诞树：750 米、8,500 米电缆（Regione Umbria 官方数据）、底座约 450 米、
Guinness 自 1991 年、Alberaioli 自 1981 年、12 月 7 日 18:20 点灯、Bebe Vio Grandis、
首次与圣彼得广场同步点灯、亮灯至 2027 年 1 月 10 日。
- Bolzano 圣诞市场：112 casette、11 月 27 日起、piazza Walther。
- 12 月 16 日影院：Avengers: Doomsday 与 Dune – Parte Tre 均在意大利当日上映。
- 红线扫描：Ucraina / Russia / Putin / guerra / SOP / KIT / VOL.6 / VOL.9 均为 0；
CJK 仅 U+3000 家具分隔符。

## 5. 8 张卡片目检：全部通过

P1–P8 逐张看过：无溢出、无重叠、无压页脚、无孤行；图片与图注对应
（stadio / mercatino / Verdi / nazionale 1938 / Mina / Manzoni / Vermeer）；
页脚「Página N de 8」8 页齐全。P4/P8 fix1 裁图点已在 §1 复核。

## 6. 机械门禁（独立重跑）：全部通过

- freeze baseline（核心自复现）：8/8 SVG byte-identical；核心 SVG 跑后复核未动。
- freeze diff 核心 vs 本版：rc=0；新增 Latin 串 292 条，新增 CJK 36 字全为 U+3000。
- p8 extract：150/150 noted；p8 compare vs 核心：CLEAN，missing=[]，extra=[]，
keydiff=[150]（Q150 Scrittura 注解改向，信息性，与 it-ja 先例相同）。
- occlusion_audit：自检 OK（6 类 planted 全触发），0 flags；核心 0，NEW vs core 0。
- boxtitle_check：0 DEFECT，24 titles，208 body lines。
- spill_sweep：0 SPILL，29 boxes，62 candidates，62 OBSERVE。
- Print/Web 文字层：各 8 页逐页相同；pdftotext 各 45,567 B，逐字节相同。
- P8 最小字号：print 与 web 均为 9.75pt（恰为 SOP §1.1 下限，与核心同）。
-.text.md 答案：distinct 150，missing=[]，extra=[]。
- 徽章计数（SVG 节点）：A2 49 / B1 73 / B2 33，与核心逐数相同。
- ABSTRACT.txt：葡语单行 249 B，无 ASCII 双引号，含刊名/目标语/A2–B2/150 题/8 页。

## 7. 葡语讲解层审计：38 条意大利语注解裁定为非缺陷

- freeze-diff 新增串 292 条逐条扫查：全部为葡语讲解层或被注解的意大利语原词；
无新增的意大利语讲解句。删除串同为意大利语讲解层。
- **38 条动词范式注解**：逐题比对核心确认 35 条逐字节相同；
Q109/Q110（`se + congiuntivo`）在 SVG 层与核心逐字相同（text.md 导出断行造成计数差）；
Q59 注解为葡语说明句（含被释意大利语词 `bene`/`meglio`）。合计 38 条，与 KIT/FIX1-LOG 一致。
- **裁定：不构成缺陷。** 理由：(1) 这些注解标注的是意大利语动词范式，
不定式与时态名（`essere`、`passato prossimo`、`congiuntivo`、`Soggetto + verbo`）
本身就是被学对象，译成葡语会失真；(2) 读者在 P7 刚学过这些意大利语术语，
注解可读；(3) 150 条答案的键全部与核心一致（p8 compare CLEAN），
其余 111 条注解已译葡语；(4) it-ja 的截断/清空做法会丢失教学信息，
保留原样是更优的约定。请将此约定记入本版 KIT 备查。
- P8 简析 8 处：8 个「— Página N —」分隔标题齐全，全部已译葡语。
- 其余核查无问题：`casetas` 为葡语正词（市场小屋义）；P7 八句金句葡语译注全部准确；
P7 LETTERE 披露句已译葡语；家具（刊头/页脚/页码行）葡语齐全。

## 8. 问题清单（共 3 项，均在葡语讲解层）

### R1-1 — P1 IN BREVE → MANOVRA 条目漏译
- 位置：P1 底部 IN BREVE / EM RESUMO 盒，MANOVRA 条。
- 证据：该条仍为意大利语 —— `Dal 9 dicembre i lavori riprendono in commissione. (Pagina 6)`；
同框 SCALA 与 SANREMO 两条已译葡语（`A Prima é na segunda-feira, 7 de dezembro, ore 18…`、
`«Sarà Sanremo» é na sexta-feira, 11 de dezembro…`）。SVG（p1-prima.svg）与卡片目检均确认。
- 建议修法：译为葡语，例如 `A partir de 9 de dezembro, os trabalhos recomeçam na comissão. (Página 6)`。

### R1-2 — P5 E TU? 征集句漏译
- 位置：P5 右栏 E TU? 盒。
- 证据：该盒仍为意大利语 —— `E tu? Quale giovane cantante ti piace di più? Scrivi due frasi in italiano.`；
P2/P3/P4 的 E TU? 盒均已译葡语（`Escreve duas frases em italiano…`）。SVG（p5-giovani.svg）
与卡片目检均确认。
- 建议修法：译为葡语，例如 `E tu? De que jovem cantor gostas mais? Escreve duas frases em italiano.`
（与 P2–P4 的 `Escreve…` 句式一致）。

### R1-3 — P1 IN BREVE 盒内两处意大利语残留
- 位置：P1 IN BREVE 盒。
- 证据：(a) 三处 `(Pagina 3)` / `(Pagina 5)` / `(Pagina 6)` 均为意大利语拼写，
本版他处均作 `página`（`Respostas na página 8`、`ver página 1`、`página 7`）；
(b) SCALA 条内 `ore 18` 仍为意大利语 —— `A Prima é na segunda-feira, 7 de dezembro, ore 18`。
- 建议修法：同批修正为 `(Página 3/5/6)` 与 `às 18h`。

## 9. TO-FILL：7 处原样占位，与核心一致（不属问题）

P1 IL GIRONE 栏头 + 段落；P3 Torino Film Festival 获奖者；P4 周一两场赛果 + classifica 盒注；
P4 Coppa Italia 16 强赛果；P5 Sarà Sanremo 优胜者 + 23 Big。共 5 项 7 处印刷标记，
与核心 KIT §7 / 本版 KIT 逐项一致，原样保留。
注：周一两场赛果现已出炉（Lecce 1–2 Atalanta、Cagliari 0–1 Milan），由填数轮次处理，不属本轮问题。

## 10. 下一步

按 §8 修复源码（R1-1、R1-2、R1-3 均在 P1/P5 讲解层），重新渲染三产物，
随后另开第 2 轮全量校对；零问题的一轮方为定稿。
