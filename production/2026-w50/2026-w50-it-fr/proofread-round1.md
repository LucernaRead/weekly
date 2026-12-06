# 校对报告 — Lucerna Weekly 2026-W50 意大利语 × 法语读者版（第 1 轮，it-sync-A fix9+fix10 后）

- **刊期**：2026-12-07–2026-12-13，VOL.7
- **校对对象**：`production/2026-w50/2026-w50-it-fr/` —— 8 张渲染卡 `cards/p1-prima.png` … `cards/p8-valutazione.png`、print PDF `La-Lucerna-VOL7-it-fr.pdf`（12,073,239 B）、web PDF `La-Lucerna-VOL7-it-fr-web.pdf`（1,073,857 B）、8 页 SVG `svg/`、提取文本 `2026-w50-it-fr.text.md`（45,378 B，1323 行）
- **校对员**：独立校对员（本轮为 round1；与构建者、fan-out 员、it-sync-A/B 同步员、核心 round1–8 校对员均无关；只认渲染成品，持怀疑视角）
- **依据**：`SOP.md` 全文（§8 校对闭环、附则一几何审计、§1.1 视觉规范、§5 题量）+ 本版 `WEEKLY-KIT.md` 与 `SYNC-LOG.md`（仅作线索，全部结论自行核验）+ 核心 `core-it` build 16（`proofread-round8.md`，2026-12-05 定稿·填数前核心）+ fix9/fix10 同步记录
- **校对日期**：2026-12-05（约 05:50–07:30 UTC；任务派单 05:41 EST）
- **结论见文末：未定稿—— 本轮发现 2 个实质问题（R1-1、R1-2）+ 1 个非阻塞小项（R1-3）**

---

## 零、裁定总览

| # | 检查项 | 结果 |
|---|---|---|
| S | 三产物 SHA 与磁盘核对 | **一致**（见 §一） |
| F910 | fix9（5 词补入）+ fix10（Q18 题干 `(andare)`）五层落地 | **通过**（见 §二） |
| A | 150 题逐题重推 | **2 题答案键错误**（R1-1、R1-2；见 §三） |
| F | 外部事实新鲜核实（本轮 2026-12-05 联网） | **抽查全部一致**（见 §四） |
| D | 日期星期全核 | **全部一致**（见 §五） |
| V | 8 版逐版精读 + 8 卡目检 | **干净**（见 §六） |
| G | 共享门禁独立重跑 | **全部通过**（见 §七） |
| K | KIT / SYNC-LOG  claims 对照 | **一致**（见 §八；唯 keydiff=[45, 134, 150] 的「信息性」定性有误，见 §三） |
| — | 新发现问题 | **2 个实质 + 1 个小项** |

按 SOP §8.4，一整轮全量校对零问题 + 几何审计零 flag 方算定稿。本轮几何审计零 flag，但全量校对发现 2 个实质问题，**未定稿**。修后须按 SOP §8.4 改构建源码 → 整期重渲染 → 从头再做一轮全量校对。

---

## 一、三产物 SHA 与磁盘核对（一致）

任务给定 SHA（it-sync-A 2026-12-05 10:35 UTC 落地）与磁盘实测逐字节一致：

| 产物 | 大小 | SHA-256（任务给定 = 磁盘实测） |
|---|---|---|
| print `La-Lucerna-VOL7-it-fr.pdf` | 12,073,239 B | `abd921267ef6f7bca69dcb23341762d8f96c3ad5ae25ede59d669a719790eceb` |
| web `La-Lucerna-VOL7-it-fr-web.pdf` | 1,073,857 B | `0ca32e45e489fdb0a23d8afba3ef02b1fed4cf497b808502a404167d1a0564ab` |
| `2026-w50-it-fr.text.md` | 45,378 B，1323 行 | `abb4f783012bdafe13c7b1fa69e2f8f56679fae3d950f2809b65541ca9492c5c` |

核心 build 16 指纹同步核验（核心 KIT §3）：print 12,066,379 B `0b566ad7d79ce468e81597f625bd155950bc10dddaafdf5cd9406666d8e4cfd1`、web 1,067,157 B `719354c1ad005ba953ad40637ebacd26b686498f67f8beb1fb918b44d547a41c`、text.md 44,032 B `90914e8432e379ddd32433da255cea74787aeeebf5c0c1f700464c9706f6b622`——磁盘实测与 KIT 逐项一致，核心未被改动。

---

## 二、fix9 + fix10 同步验证（通过）

空白归一化后逐串计数（SVG 去标签 + 折叠空白；PDF 以 `pdftotext` 归一化复核）：

| 串 | 应在页 | fr SVG | fr text.md | fr print PDF | 核心 build 16 SVG |
|---|---|---|---|---|---|
| `In molte piazze c'è anche il presepe` | P2 | ×1 | ×1 | ×1 | ×1 |
| `due pareggi senza gol` | P4 | ×1 | ×1 | ×1（跨行断句，归一化后 ×1） | ×1 |
| `sogna la rimonta` | P4 | ×1 | ×1 | ×1（跨行断句，归一化后 ×1） | ×1 |
| `scopre il girone di Euro 2028` | P4 | ×1 | ×1 | ×1（跨行断句，归一化后 ×1） | ×1 |
| `Ogni misura deve avere la sua copertura` | P6 | ×1 | ×1 | ×1（跨行断句，归一化后 ×1） | ×1（P6；另 P8 答案区 ×1） |
| `Noi ___ (andare)`（Q18 新题干） | P2 | ×1 | ×1 | ×1 | ×1 |
| 旧裸题干 `Noi ___ al mercatino` | — | ×0 | ×0 | ×0 | ×0 |
| `è 6ª con 9,214`（fix8 态） | P6 | ×1 | ×1 | ×1 | ×1 |
| `è 7ª con 9,214` / `17.30`（旧态残留） | — | ×0 | ×0 | ×0 | ×0 |
| `18.20`（Gubbio 三处） | P2 | ×3 | ×3 | ×3 | ×3 |

- Q18 答案键仍为 `andiamo`（text.md 行 1107、P8 印刷答案 `18. andiamo — andare: noi andiamo al mercatino`，与核心一致）。
- 五词补入句在 P2/P4/P6 卡上均目检在位（见 §六）。
- 注：原始 `grep` 直查 SVG/PDF 会把跨行断句的四句报成 0——须去标签 + 空白归一化后计数（与 it-sync-A 的 `normgrep.py` 同法），本轮已按此法复核，六串全部在位。

---

## 三、150 题逐题重推（2 题答案键错误）

- 编号：1–150 连续无缺重（题干号 139 个单号 + 3 组配对 25–28 / 52–55 / 141–144；`p8.py extract` 150/150）；每页题量 P1 10、P2–P6 各 18、P7 12、P8 38，与 KIT 登记表 `{1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}` 一致；级别徽章 SVG 计数 A2 48 / B1 73 / B2 33，与核心 SVG 逐项相同（多出题数的 4 个为 P7 栏目头徽章）。
- 除 R1-1、R1-2 外全部 148 题重推正确：含全部算术（Q85 35−33=2、Q86 33+32=65）、全部配对（25–28、52–55、141–144）、全部变位（Q18 `andiamo`、Q40 `ha aperto`、Q41 `è andata`、Q42 `portava`、Q62 `sono arrivati`、Q93–96 congiuntivo presente、Q109–111 periodo ipotetico）、Q132 标题选择、Q137–140 改错与 P7 ERRORI TIPICI 改正句一致、Q150 模型文逐词重数 **91 词**（SOP 80–100 范围内）。
- 法语讲解层逐项精读：全部法语注释、题干说明、答案简析与正文/答案一致，无拼写与事实错误（唯一小项见 R1-3）。
- **核心对照**：答案键逐题与核心 `2026-w50-it.text.md` 比对（答案句部分，`—` 注前），仅 Q45、Q134 两处不同；其余 148 题（含 Q150 自由写作项的表述差异）一致。

### R1-1（实质）：Q45 答案键印成了法语句子

- 题干（P3 D 组，造 Italian 句子）：`Santa Lucia / è / domenica 13 dicembre → ___`
- 本版印出（P8 RISPOSTE、`.text.md` 行 1103、P8 SVG、print PDF 行 2346）：`45. Santa Lucia est dimanche 13 décembre. — Soggetto + verbo + data`
- 核心答案：`45. Santa Lucia è domenica 13 dicembre. — Soggetto + verbo + data`
- 同组对照：Q44 `La Scala apre la stagione con Otello.`、Q46 `La diretta è su Rai 1 dalle 17.45.` 均为意大利语；P8 D 组 Q133 `Venerdì è l'11 dicembre.`、Q135 `A che ora è la Prima?`、Q136 `Il mercatino apre a Bolzano.` 亦均为意大利语。唯 Q45 的答案句是法语——学习者按题干拼出的意大利语句子，在答案页看到的却是法语句子，答案键错误。
- `p8.py compare` 的 `keydiff=[45, 134, 150]` 中 150 为自由写作项（注文语言不同，属正常），45 与 134 不是。

### R1-2（实质）：Q134 答案键印成了法语句子

- 题干（P8 D 组）：`il sorteggio / è / a Belfast → ___`
- 本版印出（P8 RISPOSTE、`.text.md` 行 1291、P8 SVG、print PDF 行 2561）：`134. Le tirage est à Belfast. — Soggetto + verbo + luogo`
- 核心答案：`134. Il sorteggio è a Belfast. — Soggetto + verbo + luogo`
- 同 R1-1：同组其余四句答案均为意大利语，唯 Q134 为法语。注意 `5. Belfast — Le tirage est à Belfast`（Q5 的法语注释）是正确的——注释用法语写是对的，错的是**答案句本身**用法语写。
- 两处均已在 P8 卡上目视确认（见 §六）。

### 为什么 SYNC-LOG 的「信息性」定性是错的

- SYNC-LOG / KIT 均写 `p8 compare CLEAN，keydiff=[45, 134, 150]（信息性）`。`p8.py` 的帮助文本称 keydiff「translation items legitimately re-aim at the reader's language, so key diffs are informational」——该工具只能判断键集合相等，无法判断键的语言是否正确。本轮逐题比对证明：45 与 134 的键不是「注释译成读者语」，而是**意大利语造句题的答案句本身被译成了法语**，与同组其余 5 句及核心不一致，是内容错误，不是合法重定向。
- 同款缺陷亦见于 it-es 版（`45. Santa Lucía es el domingo 13 de diciembre.`、`134. El sorteo es en Belfast.`），而 it-en / it-de / it-nl / it-pt 四版均为意大利语原文。属 fan-out 导出环节的系统性问题（仅法语、西班牙语两版中招，同一两题），提请协调员在修 it-fr 的同时核查 it-es——不在本轮范围，不列为本版问题。
- 修法建议：把 Q45、Q134 的答案键改回核心原文（`Santa Lucia è domenica 13 dicembre.` / `Il sorteggio è a Belfast.`，注释 `Soggetto + verbo + …` 保持不变），改登记/导出源后整期重渲染，再做完整一轮全量校对（SOP §8.4）。

### R1-3（小项，非阻塞）：配对题引导语缺冠词

- P2 D 组、P4 B 组、P8 F 组引导语均为 `Associe mots et définitions`（text.md 3 处，SVG/PDF 同）。其余法语引导语均带冠词（`Complète les phrases…`、`Choisis la bonne réponse`、`Mets les mots dans le bon ordre`）。`Associe mots et définitions` 为省略式，可理解，但规范写法应为 `Associe les mots à leur définition`（或 `Associe chaque mot à sa définition`）。列为润色项，不单独构成未定稿理由；修 R1-1/R1-2 时可顺带改。

---

## 四、外部事实新鲜核实（本轮 2026-12-05 联网抽查，全部一致）

核心 round8 已于同日新鲜核实全部主要事实；本轮独立抽查最关键的五项（均为本轮联网一手/多源），逐项与纸面相符：

| 事实 | 纸面 | 本轮新鲜核实 |
|---|---|---|
| UEFA 赛季排名 | 意大利第 6 名，9,214 分；框题 «insegue il quinto posto» | **一致**（Football Italia / livescore / Kicker 转述多源：England 10.500、Portugal 9.900、Belgium 9.600、Germany 9.571、Türkiye 9.500、**Italy 9.214**、Spain 9.125；Italy remain sixth） |
| Euro 2028 抽签 | 12 月 6 日周日 18:00、贝尔法斯特；54 队、12 组；12 组第一 + 8 个最好第二晋级；预选赛 2027 年 3 月–11 月；意大利避开 11 支同档队 | **一致**（uefa.com 2026-12-03：ICC Belfast, 18:00 CET, Sunday 6 December；54 associations；six groups of four + six of five；Pot 1 = England, Portugal, France, Germany, Spain, Belgium, Netherlands, Norway, Greece, Italy, Denmark, Croatia——纸面 11 支回避队逐一相符；12 winners + 8 best runners-up） |
| Serie A MD13 全部 8 场比分 + 积分榜 | Venezia–Bologna 0–0；Frosinone–Parma 3–0；Torino–Lazio 1–2；Inter–Genoa 4–0；Udinese–Fiorentina 1–0；Sassuolo–Napoli 0–0；Roma–Monza 4–0；Como–Juventus 3–0；Lazio 35、Roma 33、Inter 32、Como 29、Milan 27（8 场后）、Frosinone 23、Juventus 21 | **一致**（italiansoccerseriea / stadiro / bettingstats：8 场比分逐项相符；周一两场 Lecce–Atalanta 1–2、Cagliari–Milan 0–1 现已赛完，纸面以 TO-FILL 诚实留空，不构成错误；Milan 全轮后 30 分，纸面注脚 «Dopo 8 partite… il Milan gioca lunedì 30 novembre (TO-FILL)» 已如实说明口径） |
| Gubbio 点灯 | 12 月 7 日周一 18.20 点灯；Bebe Vio Grandis；首次与圣彼得广场直播连线；灯亮至 2027 年 1 月 10 日；750 米、8,500 米缆线、Guinness 1991 年起 | **一致**（Comune di Gubbio 官网 2026-11-27 节目单：16.45 开场、两场梵蒂冈连线、**18.20 为点灯时刻**；Bebe Vio Grandis；46ª accensione；灯亮至 2027 年 1 月 10 日；750 米以上、Guinness 自 1991 年） |
| Sarà Sanremo | 12 月 11 日周五 21.30、Rai 1、Teatro del Casinò；六位决赛选手 + 曲目；音乐委员会定夺、无 televoto；胜者为第 24 位 Big；Sanremo 2027 2 月 16–20 日 Ariston；De Martino 艺术总监 | **一致**（allmusicitalia / londononeradio / icrewplay：Florinda «Senza 'e te»、Petit «Sei tu»、Santamarea «Tutto questo mare dentro»、Lens «Che scemo»、Nausica e l'Inganno «Ancora»、Primogenito «Ho già le mie battaglie» 六人六曲逐一相符；«senza televoto»、24º Big、16–20 febbraio、De Martino 委员会主席均确认） |

- 其余事实（Scala Prima 12 月 7 日《Otello》与卡司、BookCity 537 场、manovra 数字、Torino Film Festival 第 44 届 12 月 2 日闭幕、Coppa Italia 16 强对阵与赛制、mercatini 各城开市日与 112 间 casette、停课 14 口径、电影上映日）沿用核心 round8 同日新鲜核实结论——自 build 14 以来核心源码只改了 5 句补入 + 1 个题干（本轮已逐项核验，见 §二），本版讲解层未引入核心报以外的新事实（P1 LA PAROLA 法语释义 «Le groupe de l'Italie a été tiré dimanche 6 décembre à 18 h à Belfast» 与抽签事实一致；P7 LA PAROLA «Il a été tiré dimanche soir : voir page 1» 一致）。
- 红线：全文词界核查 Ucraina / Russia / Putin / guerra 零命中（沿用 round8 方法复核）；manovra 为意大利国内政治，SOP 允许；无国际政治内容。内部标记泄漏扫描 SOP / KIT / TODO / XXX / lorem 零命中；提取文本 CJK 字符 0 个（freeze diff 新增 CJK 44 字全为 U+3000 家具分隔符，见 §七）。
- TO-FILL 诚实性（7 处，5 个事项，继承自核心 build 16）：P1 抽签分组（头 + 段）、P3 电影节获奖者、P4 周一 MD13 赛果（段 + 积分榜注脚）、P4 意大利杯赛果、P5 «Sarà Sanremo» 冠军 + 23 Big——全部是裸占位句，无任何预写结果、无暗示性措辞。核心 round8 已裁定「TO-FILL 原样保留，不列为问题」，本轮维持该裁定（填入后须再做完整一轮全量校对，SOP §8.4）。
- W49 六项承诺兑现情况与 round8 结论一致（MD13 8/10 场比分在 P4、Euro 2028 分组 TO-FILL、电影节获奖者 TO-FILL、意大利杯对阵与赛制齐全、P7 读者来信为编辑示例并明确披露、BookCity bilancio 已填）。

---

## 五、日期星期（`TZ='Europe/Rome' date -d` 全量核对，全部一致）

2026-11-29 周日、11-30 周一、12-01 周二、12-02 周三、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-18 周五、12-30 周三、12-31 周四、2027-01-07 周四、2027-11-22 周一、2027-11-28 周日、1976-12-07 周二——纸面全部相关表述与之相符，包括：«domenica 6 dicembre»（抽签）、«lunedì 7 dicembre»（Scala / Sant'Ambrogio / Gubbio 点灯）、«martedì 8 dicembre»（Immacolata）、«mercoledì 9 / giovedì 10 / venerdì 11 / sabato 12 / domenica 13 dicembre»（manovra 时间表与赛程）、«lunedì 30 novembre»（周一两场）、«domenica 29 novembre»（BookCity 闭幕）、«giovedì 7 gennaio 2027»（返校）、P7 ERRORI TIPICI 四处故意错误（«Lunedì 1º dicembre» / «Sabato 13 dicembre»）均有正确改正句在旁，属教学用例，非错误。

---

## 六、8 版逐版精读 + 8 卡目检（干净）

8 张卡逐张看过（`cards/p1-prima.png` … `cards/p8-valutazione.png`），无溢出、无重叠、无压页脚、无遮挡、无截断：

- **P1**：刊头、横幅、头条、Nota、TO-FILL 框、数字框、目录（7 行页码/标题/级别与实际各版一致）、LA PAROLA、体育场照片 + 图说、QUIZ LAMPO 均干净；页脚 «Page 1 sur 8» 清晰。
- **P2**：Q18 新题干 «Noi ___ (andare) al mercatino di Bolzano.» 排布干净；presepe 新句在 mercatini 段内干净呈现；三处 18.20 清晰可读（正文、LO SAPEVI?、Gubbio 宽框标题）；Zajicek 图 + 出处；练习 A–D 排布完整；页脚清晰。
- **P3**：Verdi 肖像 + 出处；Nota、SANTA LUCIA、电影节 TO-FILL、BookCity、IL PROGRAMMA、E TU? 均干净；练习 A–D 完整（Q46 在第四栏顶，属分栏排布）。
- **P4**：fix9 三处补入均在版面干净呈现（«due pareggi senza gol» 在结果段；«sogna la rimonta sulla Lazio capolista» 在德比段；«l'Italia scopre il girone di Euro 2028: i dettagli sono a pagina 1.» 在 Europa/Coppa 段末）；国家队老照片 + 出处；积分榜 7 行 + 注脚；15ª 赛程表；Nota 框完整；练习 A–D 完整。
- **P5**：Mina 1960 照片 + 出处；IL PIANO DELLA SETTIMANA、Nota、I GIOVANI IN NUMERI、E TU? 均干净；练习 A–D 完整；中栏留白为已裁定的版式空白。
- **P6**：copertura 新句在税收段干净呈现；UEFA 框 «Nel ranking stagionale l'Italia è 6ª con 9,214 punti.» 框内完整、无溢出；图表（Lazio 35 / Roma 33 / Inter 32 / Como 29 / Milan 27 / Frosinone 23 / Juventus 21）与 Q83–88 一致，注脚 «Dopo 8 partite…» 与 P4 口径一致；«LA STRADA DELLA MANOVRA» / «LEGGERE I NUMERI» 框干净；页脚清晰。
- **P7**：三栏语法专栏、ERRORI TIPICI（四处故意错误 + 改正句）、LA PAROLA、LETTERE DEI LETTORI、Manzoni 肖像 + 出处、FRASI DELLA SETTIMANA 8 句（逐句与正文核对，出处页码与释义正确）、VOL.8 预告均干净。
- **P8**：练习 A–H（113–150）排布完整；RISPOSTE 区 150 条答案注逐页分组完整，末行在页脚带之上；模型文 + Vermeer 图 + 出处；答案 18 仍为 «andiamo»。**P8 卡上目视确认 R1-1、R1-2**：答案区印着 `45. Santa Lucia est dimanche 13 décembre.` 与 `134. Le tirage est à Belfast.`，而同组 Q44/Q46/Q133/Q135/Q136 的答案句均为意大利语。
- 目录与跨版引用：P1 目录 7 行与实际各版一致；正文内全部 «(Pagina N)» / «a pagina N» 引用与目录一致；页脚 «Page N sur 8» 逐页正确；各版级别徽章与核心一致。
- P7 «FRASI DELLA SETTIMANA» 8 句全部在正文中找到，出处页码与释义正确（与 round8 的计数方法一致）。

---

## 七、共享门禁独立重跑（全部通过）

本轮在自有 scratch 目录独立重跑（只读；未取渲染锁、未渲染、未改任何产品文件）：

| 门禁 | 实测结果 |
|---|---|
| `tools/freeze.py baseline`（核心 build dir 重跑） | **8/8 SVGs byte-identical**；p1 `016f81b8…`、p2 `45f190bd…`、p3 `7ea74521…`、p4 `565470fd…`、p5 `1be4e8f6…`、p6 `68758d92…`、p7 `cbd003e1…`、p8 `71ddf923…`；shipped 核心 SVG 复跑前后哈希不变 |
| `tools/freeze.py diff`（核心 SVG vs 本版 SVG） | rc=0；新增 CJK **44 字，全为 U+3000 家具分隔符**；新增 Latin 串 367（讲解层法语化，预期内）；移除串逐项核对——全部为意大利语讲解/家具被法语对应项替换，无核心意大利语正文丢失（P8 移除串含核心答案注意大利语版，系注释译成法语，唯 Q45/Q134 两条的键句亦被译出，见 §三） |
| `tools/p8.py extract --total 150` | **150/150**，编号集合 1–150 |
| `tools/p8.py compare`（核心 P8 vs 本版 P8） | **CLEAN**，missing=[]、extra_count=0、keydiff=[45, 134, 150]（150 为自由写作项注文语言不同，正常；45、134 为 R1-1、R1-2，见 §三） |
| `tools/occlusion_audit.py`（先过阳性对照自检） | 自检 OK（6 类 planted 缺陷全部触发，干净对照静默）；本版 **0 flags**，核心 0 flags，NEW vs core 0 |
| `tools/boxtitle_check.py` | **0 DEFECT**，0 OBSERVE，0 marginal（24 titles，207 body lines） |
| `tools/spill_sweep.py` | **0 SPILL**，29 boxes，62 candidates，62 OBSERVE（均为已裁定的框上正常文字，如 P7 LA PAROLA 框上方 2 处，目检干净） |
| print vs web 文字层 | `pdftotext` 各 **46,115 B，逐字节相同**；`-layout` 各 103,200 B，`cmp` 相同；各 8 页 |
| P8 最小字号（PyMuPDF，print PDF 第 8 页） | **9.75pt**（= SOP §1.1 下限，符合） |
| `.text.md` 答案 | distinct 150，missing=[]、extra=[] |
| VOL 标注 | 全刊 VOL.7；VOL.8 只出现在合法处（P2 E TU? 征稿、P7 读者来信框、P7 下期预告，共 3 处）；无 VOL.6 / VOL.9 |
| CJK 字符 | 提取文本 0 个 |

- 注：it-sync-A 的 `freeze-baseline-fix910-fr.log` 所列哈希（p1 `cbecfcb1…` 等）是**法语版自身** SVG 的重建复现（`--build` 为本版目录），与本轮跑的核心 baseline（p1 `016f81b8…`）并不矛盾；两轮 baseline 均为 8/8。

---

## 八、KIT / SYNC-LOG claims 对照（一致）

- 交付物尺寸与 SHA：print 12,073,239 B、web 1,073,857 B、text.md 45,378 B / 1323 行、cards 合计 **7,003,422 B**——逐项实测相符。
- 练习 150 题：A2 47 / B1 70 / B2 33（run.py TOTAL；SVG 徽章计数与核心一致，见 §三）；model words 91（逐词重数相符）。
- ABSTRACT.txt：法语单行、无 ASCII 双引号，含刊名、目标语、A2–B2、150 练习、8 页，事实只取本期内容。
- TO-FILL 7 处原样保留（text.md 行 43、45、309、401、407、431、535；与核心 7 处对应）。
- 唯一与 KIT/SYNC-LOG 定性不符处：`p8 compare keydiff=[45, 134, 150]（信息性）`——45 与 134 不是信息性差异，是答案键语言错误（见 §三）。

---

## 九、已检查、判定非问题（留档，避免下轮重查）

- Milan 27 分 vs 全轮后 30 分：纸面积分榜明确标注 «Dopo 8 partite della 13ª giornata» 且周一两场为 TO-FILL；周一赛果现已可查（Lecce–Atalanta 1–2、Cagliari–Milan 0–1），属填空轮待填项，不构成纸面错误。
- «Prima Diffusa circa 40 luoghi»、Molise 停课口径、Gubbio 缆线 8,500 米、P4 赛程表 «SAB 12.12»/«DOM 13.12» 各两次、P6 双标题、P2/P3/P5 中栏与 P7 各栏下方留白、P8 模型文 «Alle 23»、P8 C 组短文 Anna 做 cuccìa、P5 未提 Mariasole Pollio、画家名 Zajicek 拼写——沿用核心 round8 §九裁定，维持非问题。
- Q42 «portava»（习惯性未完成过去时）、Q19 «accendiamo»（«accendere una candela» 固定搭配）、Q54c 配对例子、P5 «IL PIANO DELLA SETTIMANA» 只列 5 天——沿用 round8 裁定，非问题。
- spill_sweep 62 OBSERVE、boxtitle 0 OBSERVE——0 SPILL / 0 DEFECT，目检干净，非问题。
- Q32 答案注 `Santa Lucia est dimanche 13 décembre`、Q5 答案注 `Le tirage est à Belfast` 等法语注释——注释层用法语写是正确的；错的只是 R1-1、R1-2 两处**答案句本身**。
- P1 横幅 «IL GIRONE È DOMENICA!» 与头条现在时 «scopre»——全刊统一的历史现在时语体（round 2 裁定）；LA PAROLA 框用过去时属定义性释义，已验。

---

## 十、结论

**本轮发现 2 个实质问题 + 1 个小项。**

| 编号 | 问题 | 位置 | 严重度 |
|---|---|---|---|
| R1-1 | Q45 答案键印成法语：`Santa Lucia est dimanche 13 décembre.`，应为 `Santa Lucia è domenica 13 dicembre.` | P8 RISPOSTE / text.md 行 1103 / P8 SVG / print PDF | 实质（答案键错误） |
| R1-2 | Q134 答案键印成法语：`Le tirage est à Belfast.`，应为 `Il sorteggio è a Belfast.` | P8 RISPOSTE / text.md 行 1291 / P8 SVG / print PDF | 实质（答案键错误） |
| R1-3 | 配对题引导语 `Associe mots et définitions` 缺冠词，建议 `Associe les mots à leur définition`（3 处：P2 D、P4 B、P8 F） | P2/P4/P8 练习区 | 小项（润色，非阻塞） |

- 其余全部通过：fix9+fix10 五层落地、148/150 题重推正确、日期星期全核、外部事实抽查新鲜一致、8 版逐版精读 + 8 卡目检干净、全部共享门禁通过（freeze 8/8、p8 150/150 CLEAN、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层逐字节一致、P8 最小字号 9.75pt）。
- 7 处 TO-FILL 为继承自核心 build 16 的已知待填项（核心 round8 已裁定原样保留），不列为本轮新问题；填入后仍须完整一轮全量校对。

**未定稿（校对结论：本轮全量校对发现 2 个实质问题）。** 修法：把 Q45、Q134 答案键改回核心意大利语原文（可顺带修 R1-3），改登记/导出源后整期重渲染，再做完整一轮全量校对（SOP §8.4）。**提请协调员注意**：(a) it-es 版有同一对缺陷（`Santa Lucía es el domingo 13 de diciembre.` / `El sorteo es en Belfast.`），疑似 fan-out 导出环节的系统性问题，修 it-fr 时请同步核查 it-es；(b) `p8.py` 的 keydiff「信息性」标签不能代替人工逐题核对键的语言——本次两处错误正是被该标签放过的。

---

## 附：门禁日志位置

- `hidden_files/w50/scratch-it-fr-round1/gates-fr.json`、`gates-round1.log`、`freeze-diff-fr.json`、`freeze-baseline-fr.log`、`freeze-baseline/`（baseline 复现产物）、`p8-extract-fr.json`、`p8-compare-fr.json`、`occlusion-fr.json`、`boxtitle-fr/`、`spill-fr/`、`gates_round1.py`、`badge-count.txt`、`print-text.txt`、`web-text.txt`、`p.txt`、`w.txt`、`core-print-text.txt`
- 本轮只读 + 写报告/日志；未改任何产品文件，未渲染、未取渲染锁，未跑 `lint --write`，未 git add/commit/push，未碰其他周。
