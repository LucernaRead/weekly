# 校对报告 · 第 1 轮 — 2026-w50 it-es（意大利语目标 · 西班牙语读者）

- 版：`2026-w50-it-es`，刊期 2026-12-07–2026-12-13，VOL.7
- 校对：独立校对员，第 1 轮，2026-12-05（怀疑视角；不采信旧结论，全部重跑、重读、重新外部核实）
- 核心对照：`core-it` build 13（round 6，未定稿）
- 渲染：2026-12-02 07:24，盘上此前无校对报告
- Scratch：`scratch-it-es-round1/`（门禁日志与 JSON 在内；TMPDIR 已指到该目录，未用 /tmp）

## §1 结论：定稿（本版零问题）

**本版问题数：0。** 全文精读（`.text.md` 1,323 行逐行）、150 题逐题重推、8 卡逐张目检、全部事实外部新鲜核实——版内无拼写、语法、性数、变位、标点、事实、日期星期、红线问题；两处点名核查（P6 UEFA 7ª、P2 Gubbio 18.20）均与协调员裁定一致。

结论成立的三个附带说明（均非本版缺陷）：

1. **freeze baseline 7/8 不是本版问题，是核心层问题。** 核心 build 13 自身不一致：源码 `content12.py` 第 171/190/213 行仍写 18.20，而核心已出货的 SVG/PDF/text.md 写 17.30（build 13 的 fix-7 改动未落进盘上源码，或被还原）。本版是 build-11 核心的忠实 fan-out，且本版三处 Gubbio 均正确印 18.20。核心层待同步修；本版只报告，不改源码、不渲染。
2. **7 处 TO-FILL 是按设计待填项**，非校对缺陷，见 §8 登记（含本轮已核实的填数，供填轮使用）。
3. **2 项协调员层标记**（§2.2–2.3）：核心源码/产物不一致（同上）；UEFA 排名方法论歧义（见 §2.3）。均不计为本版问题。

## §2 问题清单

### §2.1 本版缺陷：无（0 项）

### §2.2 协调员层标记 1 — 核心 build 13 Gubbio 源码与产物不一致（核心待修）

- 证据：核心源码 `core-it/content12.py` 第 171/190/213 行三处均为 **18.20**；核心已出货产物（SVG/PDF/text.md）三处均为 **17.30**。freeze.py baseline 自复现 P2 哈希 `dddac2c63777779f`（= build-11 P2），与出货核心 P2 `2b704ea8…` 不符；其余 7 页逐字节一致。
- 本版状态：`.text.md` 第 193 行（P2 正文）、第 221 行（LO SAPEVI?）、第 229 行（Gubbio 通栏盒）三处均为 **18.20**；全文 grep `17.30` 为 0 处。符合协调员裁定。
- 外部核实（新鲜）：Comune di Gubbio 官方公告页（2026-11-27）：仪式 16.45 开始，两次梵蒂冈连线，高潮点灯 18.20；17.30 为其他来源所载的仪式开始时间，非点灯时刻。18.20 正确。

### §2.3 协调员层标记 2 — UEFA 赛季排名「7ª」的方法论歧义（不改裁定，仅提示）

- 本版状态：`.text.md` 第 711 行「Nel ranking stagionale l'Italia è 7ª con 9,214 punti.」；全文 grep `6ª con` 为 0 处。符合协调员裁定（赛后表：英格兰 10,708、西班牙 9,281、意大利 9,214，第 7）。
- 歧义（新鲜核实）：存在两张真实的表，方法不同——
  - (a) UEFA 官方赛季系数（Wikipedia 截至 2026-11-26；Football Italia；baplab 等）：英格兰 10.500、葡萄牙 9.900、比利时 9.600、德国 9.571、土耳其 9.500、意大利 9.214、西班牙 9.125 → 意大利**第 6**；
  - (b) 赛前预计奖励分/保底分的实时追踪器（frenchfootballweekly，2026-12-03；gooloo 等）：英格兰 10.708、葡萄牙 9.900、比利时 9.725、德国 9.571、土耳其 9.500、西班牙 9.281、意大利 9.214 → 意大利**第 7**。
- 协调员数字与 (b) 表一致。本版按裁定不记问题；但正文「ranking stagionale」未注明方法论——读者去查 UEFA 官方表会看到第 6。建议协调员层决定是否在正文或注里加一句方法说明（本版不擅自改）。

## §3 门禁逐项结果（全部独立重跑）

| 门禁 | 结果 | 证据/日志（scratch-it-es-round1/） |
|---|---|---|
| freeze.py baseline（核心自复现） | **7/8，未过——核心侧原因** | P2 DIFF：出货核心 `p2-vita.svg` `2b704ea8…` vs 自复现 `dddac2c63777779f`（= build-11 P2）；其余 7 页逐字节一致；核心完整性重哈希确认出货核心 SVG 未被本次运行改动。原因见 §2.2。`freeze-baseline.log/.json` |
| p8.py extract | **150/150** | `p8-extract-es.log/.json` |
| p8.py compare vs 核心 | **CLEAN** | missing=[]、extra=0；keydiff=[45, 134, 150] 仅为说明性：Q45 答案键为西班牙语句子，Q134 键为西班牙语配意大利语标签 «luogo»，Q150 键为开放写作注 `(tema abierto, texto modelo abajo)`。`p8-compare-es.log/.json` |
| freeze.py diff 核心 vs 本版 | 通过（仅预期差异） | 新增 CJK 44 个，全部为 U+3000 全角空格；新增拉丁字符串 315 个（讲解层，fan-out 预期；`--strict-latin` 不适用于核心-vs-版对比）。diff 明确捕获 Gubbio 分歧：核心删「17.30…」三串、本版加「18.20…」三串。`freeze-diff-es.log/.json` |
| occlusion_audit.py | **0 flags** | 自检 OK，6 类 planted 缺陷全触发、干净对照全静默；核心 0 flags；本版 vs 核心新增 0。`occlusion-es.log/.json` |
| boxtitle_check.py | **0 DEFECT** | 24 个标题、207 行正文、0 OBSERVE、0 marginal。两处已修标题（P1 `LA SETTIMANA IN CIFRE`、P2 `LA FRASE PER RICORDARE`，裸核心意大利语、无西班牙语副标）目检确认。`boxtitle-es.log`、`boxtitle-es/` |
| spill_sweep.py | **0 SPILL** | 29 个盒子、62 个候选、62 OBSERVE（均为结构性/预期候选，如家具相邻标签）。`spill-es.log`、`spill-es/` |
| print/web 文字层逐页一致 | **通过** | 两 PDF `pdftotext -layout` 各 103,657 B，`cmp` 逐字节一致。scratch `print.txt`、`web.txt` |
| P8 最小字号 | **9.75 pt**（= SOP §1.1 下限） | print 与 web 均为 9.75 pt 起（PyMuPDF；P8 字号序列 9.75、10.5、11.62…） |
| `.text.md` 答案附录 | **150 distinct，1–150 齐全** | grep/awk 计数 150，missing=[]；p8.py 独立确认 150/150 |
| 红线扫描（`.text.md`） | **通过** | Ucraina 0、Russia 0、Putin 0、guerra 0、SOP 0、KIT 0、VOL.6 0、VOL.9 0；非拉丁字符仅 U+3000（86 处） |

## §4 三产物 SHA-256（前 8 位）与大小

| 产物 | SHA-256 前 8 | 大小 | 页数/行数 |
|---|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-it-es.pdf` | `623fde56…`（全：`623fde5625347946e61136e70ec089255eedc4cdf555e157d378f81f74ce32ba`） | 12,073,086 B | 8 页 |
| 网页 PDF `La-Lucerna-VOL7-it-es-web.pdf` | `9f2bc9ed…`（全：`9f2bc9ed6de1acc8fde2f6af5b5eb59ecccb745d26f233626de35be335d40264`） | 1,073,705 B | 8 页 |
| 文本 `2026-w50-it-es.text.md` | `49c5c012…`（全：`49c5c0120d031b1a7ce23968c27f4fb5a33033efa4476698161340971c0bae9d`） | 44,935 B | 1,323 行 |

三者与版内 KIT 所载一致。参考：盘上核心 build 13 印刷 PDF `40b3c785…`（12,066,160 B）、网页 `a268a620…`、文本 `e178e712…`；版内 KIT 引用的是 build-11 核心指纹（印刷 `5b7787f4…`、网页 `bde9d824…`、文本 `199bf83e…`）——本版是 build-11 核心的忠实 fan-out，核心其后已走到 build 13。

## §5 150 题核对

- 题号 1–150 连续无缺漏（P1 1–10、P2 11–28、P3 29–46、P4 47–64、P5 65–82、P6 83–100、P7 101–112、P8 113–150）。
- 等级：A2 47、B1 70、B2 33（= 150）。SVG 徽章白字计数 A2 44、B1 67、B2 30，共 141 枚；差额 9 枚因三组配对题共用一枚徽章（Q25–28 A2、Q52–55 B1、Q141–144 B2，各 4 题 1 徽），44+3=47、67+3=70、30+3=33，吻合。
- 配对题 Q25–28、Q52–55、Q141–144 逐项核对无误；算术 35−33=2（Q85）、33+32=65（Q86）无误。
- 150 题逐题重推：题干与答案键逐项比对，无错键、无歧义键（Q45/Q134/Q150 的键形式见 §3 keydiff 说明，内容正确）。
- Q150 开放写作范文：实数 **91 词**，落在 80–100 词要求内；P8 卡目检确认范文完整、与页脚间隔清晰（KIT 所载 P8-keys FLOW OVERFLOW 警告属良性，见 §10）。
- 答案附录：150 个 distinct 编号，1–150 齐全（§3）。

## §6 日期星期表（TZ='Europe/Rome' `date -d` 核对，全部与纸面一致）

| 日期 | 星期（核实） | 纸面用法 |
|---|---|---|
| 2026-12-06 | 星期日 | 抽签日、Torino 电影节闭幕后 |
| 2026-12-07 | 星期一 | Scala Prima、Sant'Ambrogio、停课/上课、Gubbio 点灯 |
| 2026-12-08 | 星期二 | Immacolata、教宗 Piazza di Spagna 16.00 |
| 2026-12-01 | 星期二 | 米兰 Duomo/罗马 Navona 市集开市、Coppa Inter–Genoa |
| 2026-12-04 | 星期五 | Under-30 预演、manovra 首轮投票 |
| 2026-12-09 | 星期三 | manovra 复工、《I Swear》上映 |
| 2026-12-10 | 星期四 | 欧战夜、manovra 修正案截止 |
| 2026-12-11 | 星期五 | Sarà Sanremo 21.30、Udinese–Frosinone 20.45 |
| 2026-12-12 | 星期六 | Serie A MD15 周六场 |
| 2026-12-13 | 星期日 | Lazio–Roma 德比 12.30、Santa Lucia、Napoli–Milan 20.45 |
| 2026-12-14 | 星期一 | Juventus–Monza 20.45 |
| 2026-11-23 | 星期一 | Monza–Fiorentina 3–0 |
| 2026-11-29 | 星期日 | BookCity 闭幕 |
| 2026-11-30 | 星期一 | Serie A MD13 周一场 |
| 2026-10-15 | 星期四 | DPB 送布鲁塞尔日 |
| 2026-10-28 | 星期三 | 内阁批准 manovra 法案日 |
| 2026-12-03 | 星期四 | Coppa Juventus–Sassuolo |
| 2026-12-16 | 星期三 | manovra 委员会收尾 |
| 2026-12-18 | 星期五 | manovra 进 Aula |
| 2026-12-30 | 星期三 | （manovra 最终通过预期窗口 30–31 日） |
| 2026-12-31 | 星期四 | （同上） |
| 2027-01-07 | 星期四 | 返校日 |
| 2026-12-02 | 星期三 | Torino 电影节颁奖/闭幕 |
| 1976-12-07 | 星期二 | 1976 年首次电视转播 Prima（Otello，Kleiber/Zeffirelli） |

## §7 8 卡目检记录（`cards/`，每张 1950×2700，逐张看过）

| 页 | 卡 | 结果 |
|---|---|---|
| P1 | p1-prima.png | 干净。刊头、横幅、头条、三栏、`LA SETTIMANA IN CIFRE` 盒、日历、`IN QUESTO NUMERO`、`LA PAROLA`、球场图+图注、`LA DOMENICA DEL 13`、`IN BREVE`、QUIZ LAMPO 均无溢出/重叠/压字；页脚「Página 1 de 8」清晰。 |
| P2 | p2-vita.png | 干净。Gubbio 通栏盒右对齐「Lunedì 7 dicembre, ore 18.20」完整；`LA FRASE PER RICORDARE` 标题在米色盒内；习题 A–D 无溢出；Zajicek 图+图注清晰。 |
| P3 | p3-cultura.png | 干净。Verdi 肖像+图注、`IL PROGRAMMA`、`E TU?` 盒、习题 A–D 无溢出；Q46 在第 4 栏顶、与 D 组标题分离但无重叠（版式使然）。 |
| P4 | p4-sport.png | 干净。`LA CLASSIFICA` 盒 7 行+注释、MD15 赛程表、习题 A–D 无溢出；1938 国家队老照片图注清晰。 |
| P5 | p5-giovani.png | 干净。Mina 照片+图注、`IL PIANO DELLA SETTIMANA`、`I GIOVANI IN NUMERI`、`E TU?` 盒、习题 A–D 无溢出；Q82 在第 4 栏顶，无重叠。 |
| P6 | p6-approfondimento.png | 干净。积分柱状图柱长与数值成比例（Lazio 35 最长、Juventus 21 最短）；UEFA 盒内「Nel ranking stagionale l'Italia è 7ª con 9,214 punti.」完整；「PROPOSTA ≠ LEGGE」行完整；习题 A–D 无溢出。 |
| P7 | p7-lingua.png | 干净。三语栏、`ERRORI TIPICI`、`LA PAROLA`、`LETTERE DEI LETTORI`（含「ninguna carta real llegó」说明）、Manzoni 图+图注、`FRASI DELLA SETTIMANA` 8 句、`LA PROSSIMA SETTIMANA` 通栏无溢出/重叠。 |
| P8 | p8-valutazione.png | 干净。习题 A–H、Q150 范文（91 词）、Vermeer 图+图注、答案附录 1–150 全部可读；Q150 答案注「150. (tema abierto, texto modelo abajo) — Texto modelo en el recuadro H (91 palabras)」完整，与页脚间隔清晰（§10 的 FLOW OVERFLOW 警告目检为良性）。 |

目检结论：8/8 无溢出、无重叠、无压字、无压框线。

## §8 TO-FILL 登记（7 处，5 项；只登记，不填数——以下「已核实填数」供填轮使用）

| # | 位置 | 内容 | 已核实填数（2026-12-05 新鲜核实） |
|---|---|---|---|
| 1 | P1 第 43、45 行 | Euro 2028 抽签分组 | 抽签 12 月 6 日 18.00 Belfast 举行，本轮校对时尚未进行——填轮在抽签后填 |
| 2 | P4 第 401、431 行 | Serie A MD13 周一 11 月 30 日两场 | **Lecce–Atalanta 1–2、 Cagliari–Milan 0–1**（Milan 满表 30 分）；纸面「Milan 27 分」为 8 场快照表述，填轮须同步更新积分榜/图表注释 |
| 3 | P4 第 407 行 | Coppa Italia 16 强 12 月 1–3 日三场 | **Inter–Genoa 1–0**（Pavard 33'）、**Como–Cremonese 0–2**（Jack 70'、Berti 88'）、**Juventus–Sassuolo 2–1**（Douglas Luiz 11'、Cabal 乌龙 21'、Kolo Muani 点球 43'） |
| 4 | P3 第 309 行 | Torino Film Festival 获奖者 | 第 44 届，12 月 2 日闭幕/颁奖；最佳影片 **«L'Espèce Explosive» di Sarah Arnold**；纪录片 **«Dream of Another Summer»**；短片并列 **«Qué tú hace, Sara?» / «Monochrome»** |
| 5 | P5 第 535 行 | Sarà Sanremo 冠军 + 23 Big | 决赛 12 月 11 日 21.30 Rai 1，届时揭晓——填轮在决赛后填 |

## §9 事实外部新鲜核实摘要（2026-12-04/05 检索，全部通过）

- **Euro 2028 第一档**：12 队名单与纸面「evita」11 队逐字吻合（西班牙、英格兰、法国、比利时、葡萄牙、荷兰、丹麦、德国、挪威、意大利、克罗地亚、希腊）；12 组、6 组 4 队 + 6 组 5 队、12 个小组第一 + 8 个成绩最好第二名出线、预选赛 2027 年 3–11 月、决赛圈 2028 年 6 月 9 日–7 月 9 日均确认。
- **Scala Prima**：12 月 7 日周一 18.00、Verdi «Otello»、Myung-Whun Chung 首任音乐总监、Damiano Michieletto 首次执导 Prima、Jagde/Buratto/Salsi、Rai 1 17.45 起直播、1976 年首次电视转播 Prima 也是 Otello（Kleiber/Zeffirelli）、Prima Diffusa 11 月 30 日起、Under-30 预演 12 月 4 日周五均确认。
- **圣诞市集**：Bolzano 11 月 27 日起、112 个 casette、piazza Walther；Trento 11 月 20 日；Verona 11 月 20 日；Aosta 11 月 21 日（20 日 18.00 揭幕）；米兰 12 月 1 日均确认。
- **Manovra**：6,558 项修正案、约 700 项 «segnalati»、约 260 亿欧元、157 条、内阁 10 月 28 日批准、Irpef 33% 档扩至 55,000 欧元（第 9 条、仅 2027 年）、forfettario 85,000→100,000 欧元、卫生基金 146.3 亿欧元（「3,4 亿 in più」= 24 亿新增 + 10 亿已拨）、DPB：2027 年增长 +0.8%、赤字占 PIL 3.4%、DPB 10 月 15 日送布鲁塞尔均确认。
- **Serie A MD13**：8 场已赛结果全部确认（Venezia–Bologna 0–0、Frosinone–Parma 3–0、Torino–Lazio 1–2、Inter–Genoa 4–0、Udinese–Fiorentina 1–0、Sassuolo–Napoli 0–0、Roma–Monza 4–0、Como–Juventus 3–0）；积分榜 Lazio 35、Roma 33、Inter 32、Como 29、Juventus 第 7 名 21 分确认。
- **UCL MD5**：Como–AEK Atene 1–0、Manchester City–Napoli 2–2、Inter–Stoccarda 2–0、PSG–Roma 2–2；积分 Como 第 3 名 12 分、Inter 第 12 名 9 分、Roma 第 25 名 5 分、Napoli 第 28 名 4 分确认。
- **欧战 12 月 10 日**：周四 12 月 10 日 UEL MD6：Juventus 客场 Hapoel Beer Sheva 18.45、Milan–Sunderland 21.00；Atalanta Conference League 对 Riga FC 18.45。纸面「GIO 10 — Coppe europee」正确。
- **MD15 赛程表（P4）**：10 场对阵/开球时间与核心 KIT §4 已核实赛程逐项一致。
- **Santa Lucia（Siracusa）**：12 月 13 日周日，pontificale 10.30（总主教 Francesco Lomanto）、游行 15.00 起、1599 年 Pietro Rizzo 银像，按 2026 年官方节目单（11 月 20 日发布）确认。
- **教宗 Piazza di Spagna**：12 月 8 日周二，教宗 Leo XIV 约 16.00（vatican.va 日程）确认。
- **Monza–Fiorentina 3–0（11 月 23 日周一）**：Varela 45' 点球、51'、Robinson 59'；Monza 10 分、Fiorentina 9 分确认。
- **《I Swear》**：意大利上映 12 月 9 日周三（Kirk Jones、Fandango）确认。
- **Gubbio 树**：750 米以上、Guinness 纪录自 1991 年、灯亮至 2027 年 1 月 10 日、Bebe Vio Grandis 点灯、首次与圣彼得广场联合点灯均确认。
- **Sanremo**：六位决赛选手及曲目与纸面逐字一致（Florinda «Senza 'e te»、Petit «Sei tu»、Santamarea «Tutto questo mare dentro»、Lens «Che scemo»、Nausica e l'Inganno «Ancora»、Primogenito «Ho già le mie battiglie»）；决赛 12 月 11 日周五 21.30、Rai 1、Teatro del Casinò；仅音乐委员会评选、无 televoto；冠军占第 24 个 Campione 名额；23 Big 同晚公布；Stefano De Martino 艺术总监；Sanremo 2027 为 2027 年 2 月 16–20 日均确认。
- **停课 12 月 7 日**：纸面「14 个大区/自治省停课；Emilia-Romagna、Lazio、Lombardia、Marche、Sardegna、Toscana、Basilicata 上课」与 edunews24 的口径一致（14 闭 = 12 大区含 Molise + Trento + Bolzano；Molise 闭课依据大区决议 n.124/2026-04-28，不在部颁汇总表内；Basilicata 全区上课，仅 Matera/Montescaglioso 个别学校停课）。部颁汇总表单独看为 13 闭/8 开（缺 Molise）——纸面采用大区决议口径，有据，不记问题。
- **Torino 电影节**：第 44 届 11 月 24 日–12 月 2 日，12 月 2 日颁奖/闭幕；纸面「ha chiuso mercoledì 2 dicembre」正确。

## §10 次要观察（非缺陷，仅记录）

- P5「Vince chi sceglie la commissione musicale」：措辞略别扭但语法正确（chi =  whoever），不记问题。
- P3 Prima Diffusa「in circa 40 luoghi」vs 来源「oltre 30 istituzioni culturali」：两者可并存（30+ 机构、约 40 放映点），不记问题。
- Q80–82 题干为西班牙语、结尾「Vero o falso?」为意大利语：与组标题 «VERO O FALSO?» 一致，符合本版「习题标题留意大利语、说明译西语」的通例，不记问题。
- 版内 KIT 所载 P8-keys FLOW OVERFLOW 警告（Q150 注、last baseline y=2579.8、footer y=2624、约 44px 间隔）：P8 卡目检确认 Q150 答案注完整、与页脚间隔清晰，属良性。
- ABSTRACT.txt：西班牙语单行、无 ASCII 双引号，内容准确（「8 páginas, niveles A2–B2, 150 ejercicios con respuestas」）。

## §11 语言精读小结

- 意大利语核心正文：逐行读过，拼写/性数/变位/标点无误。抽查要点：「L'Italia è testa di serie」「le prime di ogni girone e le otto migliori seconde」「Domenica 6 dicembre, alle 18, a Belfast」「Cinquantaquattro squadre, dodici gironi」「l'albero più grande del mondo: 750 metri di altezza」「È nel Guinness dei primati dal 1991」等均正确。
- 西班牙语讲解层：逐项对照原文，术语一致（el sorteo / la testa di serie / el girone / el puente / la caseta / el presepe / la capolista / el pareggio / la rimonta / el rigore / la manovra / el déficit / la cobertura / el tramo / el subjuntivo 等），时态与星期表达正确（「Es martes, no lunes」「Es domingo, no sábado」等纠错项全部正确）。
- 习题说明与答案注：西班牙语说明准确；答案注中的意大利语语法标签（passato prossimo / imperfetto / congiuntivo / condizionale 等）与所填形式一致。
