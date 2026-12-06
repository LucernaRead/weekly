# 校对报告 · 第 3 轮 — 2026-w50-it-nl

- 版：2026-w50-it-nl（目标语意大利语，读者母语荷兰语）
- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对员：独立校对，第 3 轮（怀疑视角，不采信旧结论；round1–2 结论仅作待复核线索；只认渲染成品与机械门禁实测）
- 校对日期：2026-12-05（UTC）
- 核心对照：core-it build 16（fix9 build 15 + fix10 build 16；核心 round8 零问题定稿）
- **结论：定稿。R2-1 已关闭；本轮全量校对（全文重读、150 题重推、日期重核、外部事实新鲜核实、8 卡目检、全部机械门禁重跑）零问题。**

## §0 产物指纹（本轮实测）

| 产物 | 大小 | SHA-256（全） |
|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-it-nl.pdf` | 12,071,143 B | `bf4349caf87eb198aa2c4b7300e53ad7833b49ae18efcd8489f39caab8feb986` |
| 网页 PDF `La-Lucerna-VOL7-it-nl-web.pdf` | 1,071,768 B | `1dc3a79e2b249ab430a39acd6be066f2faed09a786ae208ee2f6245bb496bd93` |
| 文本 `2026-w50-it-nl.text.md` | 44,979 B / 1323 行 | `02bc55a92a26dcf20432bb93886f1d0d58059c23f2f091d91cfde0003360cbb6` |

两份 PDF 均为 8 页，1462.5×2025 pt。`pdftotext` 输出各 45,770 B、逐字节一致；PyMuPDF 逐页文本逐页相等（8/8）。8 张 SVG 与 fix1b 所载一致，仅 p5 为 fix1b 新版（`e1523e8d…`）；其余 7 张与 fix9+fix10 轮逐字节相同。Cards 合计 6,985,927 B，与 KIT 一致。门禁后复核：产物指纹未变（本轮未改任何产品文件）。

**前情说明（范围如实记录）：** 上一任 round3 校对员 10:52 UTC 开工，只留下 Step 0 指纹与 10:54–10:55 的机械门禁重跑记录（`scratch-it-nl-round3/`），未留全文重读、150 题重推、事实核实、卡面目检的证据，也未写报告。本报告是收尾员**从头再做的一整轮全量校对**（见 §9 范围说明），不是对上一任未完成工作的追认。

## §1 R2-1 复核：P5 E TU 指令句已译成荷兰语 ✓（关闭）

round2 唯一问题：P5 `E TU? EN JIJ?` 框指令句 `Scrivi due frasi in italiano.` 仍是意大利语。fix1b 改动（FIX1-LOG §FIX1b）五层核实：

| 层 | 核实 |
|---|---|
| 源码 | `content56.py:48` 新句 ×1、旧句 ×0；核心 `core-it/content56.py:48` 仍为意大利原文（冻结核心，未动）；其余 3 条 etvous 荷兰语句（`content12.py:200`、`content34.py:47/153`）未动 |
| 共享 map | `scratch-it-fanout-B/map_it.py` nl 段新增第 4 条（:472），与源码改动一致；pt 段（:263）、ru 段（:679）及其他语言段未动 |
| SVG（按页 text 节点拼合） | 新句 ×1（p5）、旧句 ×0 |
| print/web PDF 文字层 | 新句 ×1（`pdftotext -layout` 提取）；全版 `Schrijf twee zinnen in het Italiaans` ×4（P2/P3/P4/P5 四处 etvous 框全译）、`Scrivi due frasi in italiano` ×0 |
| `.text.md` | 新句 ×1（L567）、旧句 ×0；`Schrijf twee zinnen in het Italiaans` 全版 ×4 |

注：PyMuPDF 逐页 `sort=True` 粗数新句为 0，是栏间抽取断句所致（同 it-de round5 所记现象），非产物缺陷——`pdftotext -layout` 已确认在位，P5 卡面目检亦见框内三行完整。

**R2-1 关闭。**

## §2 fix9+fix10 同步复核：六项三层 ✓

| 改动 | 源码（本版/核心） | SVG | .text.md | print 文字层 |
|---|---|---|---|---|
| P2 presepe 句 | ×1 / ×1 | ×1 | ×1 | ×1 |
| P4 `— due pareggi senza gol.` | ×1 / ×1 | ×1 | ×1 | 碎片在位（见注） |
| P4 `…sogna la rimonta sulla Lazio capolista.` | ×1 / ×1 | ×1 | ×1 | 碎片在位（见注） |
| P4 `…l'Italia scopre il girone di Euro 2028…` | ×1 / ×1 | ×1 | ×1 | 碎片在位（见注） |
| P6 `Ogni misura deve avere la sua copertura…` | ×1 / ×2（核心另有一处引用） | ×1 | ×1 | 碎片在位（见注） |
| Q18 题干 `Noi ___ (andare) al mercatino di Bolzano.`（键 `andiamo` 不变） | ×1 / ×1 | ×1 | ×1 | ×1 |

注：`pdftotext -layout` 把 P4/P6 长句拆到不同栏间（栏间插有他栏文字），故整句粗数为 0；碎片逐一在位（`due pareggi` + `senza gol.`、`sogna la` + `rimonta sulla Lazio capolista.`、`l'Italia scopre il` + `girone di Euro 2028`、`Ogni` + `misura deve avere la sua copertura`），SVG 文本节点拼合 ×1、卡面目检亦见整句在位。旧裸题干 `Noi ___ al mercatino di Bolzano.` 全版 ×0。`6ª` ×3、`7ª` ×0、`18.20` ×3、`17.30` ×0（可见文本；SVG 原始文件内有一处 `17.30` 命中在图片 base64 数据中，非可见文字，round2 已排除）。

- P8 最小字号：print/web 均为 9.75 pt（= SOP §1.1 下限，与核心同）。

## §3 150 题重推（本轮全文重读 + 逐题重推，0 错）

- P1–P8 正文、练习、150 条答案附录全部重读；未见新语言/语法/拼写缺陷。
- 题干 1–150 全部在位（25–28、52–55、141–144 为配对题区间写法）；答案 1–150 distinct 150，missing=[]、extra=[]。MC 键字母均在选项内。
- 配对重推：P2-D 25=c, 26=a, 27=d, 28=b；P4-B 52=d, 53=a, 54=c, 55=b；P8-F 141=b, 142=d, 143=c, 144=a。
- 算术：Q85 35−33=2；Q86 33+32=65。第 15 轮赛程 10 场、星期标签 VEN 11 / SAB 12 / DOM 13 / LUN 14 一致。
- Q150 范文 91 词（80–100 内，本轮重数），与 P8 注“(91 woorden)”一致。
- P7 FRASI 8 句：全部逐字见于正文、页码引用正确（P1/P2/P3/P4/P5/P6 各有出处）。Nota/Gloss 词全部见于正文（P1–P6 逐项核对：sorteggio、girone、ponte、presepe、Prima、regia、capolista、rimonta、finalista、brano、emendamento、scaglione、copertura、deficit 等均在正文内）。
- 重点抽查键：Q18 `andiamo`、Q19 `accendiamo`、Q40 `ha aperto`、Q41 `è andata`、Q42 `portava`、Q43 `si è chiusa`、Q56 `più` / Q57 `meno` / Q58 `più bella` / Q59 `meglio`、Q62 `sono arrivati`、Q76 `vedremo` / Q77 `ci sarà` / Q78 `canteranno` / Q79 `durerà`、Q93–96 congiuntivo（cambi/voti/trovi/decida）、Q101–112（giocherà/vedremo/vincerà/vedrò/porti/vinca/sia/cambierebbero/leggeremmo/avessi/resterei）、Q133–136 Riordina 句、Q137–140 改错（`Il sorteggio`/`le ferie`/`Domenica`/`avessi`）、Q145–149 对话（regalo/arte/costa/carta/112）——全部与题面、原文、图表一致。

## §4 日期（`date -d`，TZ=Europe/Rome，0 错）

2026-12-06 日、12-07 一、12-08 二、12-09 三、12-10 四、12-11 五、12-12 六、12-13 日、12-14 一、12-01 二、12-02 三、12-03 四、12-04 五、11-27 五、11-29 日、11-30 一、11-23 一、12-16 三、12-18 五、2027-01-07 四、2027-01-10 日、2027-02-16 二、2027-02-20 六、1976-12-07 二、2027-11-22 一、2027-11-28 日——版内全部星期表述与之相符。“Sabato 13 dicembre”仅在 P7 ERRORI TIPICI 故意错误句内（下方已纠为 Domenica）与 Q139 题干引用内（答案 139 = Domenica）；“Lunedì 1º dicembre”仅在同块故意错误句内。非缺陷。

## §5 外部事实（本轮新鲜核实 + round2 同日核实复核）

**本轮新鲜核实（2026-12-05，browser.search，不抄 round2 结论）：**

| 事实 | 核实 |
|---|---|
| UEFA 抽签（UEFA.com，2026-12-03 更新） | 2026 年 12 月 6 日周日 18:00 CET、贝尔法斯特国际会议中心；54 队；12 组（6×4 + 6×5）；Pot 1 = England, Portugal, France, Germany, Spain, Belgium, Netherlands, Norway, Greece, Italy, Denmark, Croatia——与本版回避名单逐一对应（除意大利自身）；12 小组第一 + 8 个成绩最好第二名晋级；预选赛 2027 年 3–11 月。✓ 全符 |
| Sarà Sanremo（多意语源） | 2026 年 12 月 11 日周五 prima serata、Rai 1、Teatro del Casinò；六位决赛选手及曲目逐字一致——Florinda "Senza 'e te"、Petit "Sei tu"、Santamarea "Tutto questo mare dentro"、Lens "Che scemo"、Nausica e l'Inganno "Ancora"、Primogenito "Ho già le mie battaglie"（3 位出自 Sanremo Giovani、3 位出自 Area Sanremo）；De Martino 主席的评审团选第 24 名 Big；无 televoto；其余 23 名 Big 同晚公布；Sanremo 2027 为 2 月 16–20 日 Ariston。✓ 全符 |
| 意甲第 13 轮（多源） | 8 场已赛结果逐一一致——Venezia–Bologna 0–0、Frosinone–Parma 3–0、Torino–Lazio 1–2、Inter–Genoa 4–0、Udinese–Fiorentina 1–0、Sassuolo–Napoli 0–0、Roma–Monza 4–0、Como–Juventus 3–0；8 场后积分榜 Lazio 35、Roma 33、Inter 32、Como 29、Milan 27（12 场）、Frosinone 23、Juventus 21，与本版“Dopo 8 partite”表一致；周一两场 Lecce–Atalanta 1–2、Cagliari–Milan 0–1 为 TO-FILL，正确留空（赛果与留空一致）。✓ |
| Scala Prima（多源） | 2026 年 12 月 7 日周一 18:00、*Otello*、Myung-Whun Chung 首任音乐总监、Damiano Michieletto 首执导 Prima、Jagde（Otello）/ Buratto（Desdemona）/ Salsi（Jago）、Rai 1 自 17:45 + Rai Radio 3、Prima Diffusa 自 11 月 30 日、Under-30 预演 12 月 4 日周五；1976 年首次电视直播 Prima、同样是 *Otello*（Kleiber / Zeffirelli）。✓ 全符 |
| Gubbio 树（Comune di Gubbio 官方节目单 2026-11-27 + 多源） | 2026 年 12 月 7 日周一 18:20 第二次梵蒂冈连线即两树点灯时刻（16:45 开场、17:15 演出、17:50 第一次连线）；Bebe Vio Grandis 点亮；首次与圣彼得广场同步点亮；高 750 米以上、8,500 米灯线、1991 年起吉尼斯、Alberaioli 志愿者、亮至 2027 年 1 月 10 日。17:30 是梵蒂冈仪式开始时间，不是按按钮时刻。✓ 全符 |
| 欧冠第 5 轮（UEFA.com + 多源，11 月 24–25 日） | Como–AEK 1–0、Man City–Napoli 2–2、Inter–Stuttgart 2–0、PSG–Roma 2–2；积分榜 Como 第 3 名 12 分、Inter 第 12 名 9 分、Roma 第 25 名 5 分、Napoli 第 28 名 4 分。✓ 全符；第 6 轮 12 月 8–9 日如本版所述 |
| Santa Lucia, Siracusa（2026 年官方节目单 + 多源） | 2026 年 12 月 13 日周日；大教堂宗座弥撒 10:30（Lomanto 总主教）；15:00 自 Ortigia 主教座堂至 Santa Lucia al Sepolcro 大殿游行；13 日吃 cuccìa、不吃面包面食；北方夜送礼。✓ 全符 |
| Manovra（Senato dossier + Treccani + governo.it CdM 公报 n.195） | DPFP 2026 年 10 月；2027 增长 +0,8% / 赤字 3,4%；CdM 2026 年 10 月 28 日通过；约 260 亿；Irpef 33% 档延至 55,000 欧；卫生基金 1,463 亿；forfettario 85,000 → 100,000 欧（待欧盟批准）。✓ 全符 |

**round2 同日核实、本轮复核无矛盾（round2 于 2026-12-05 10:32 UTC 新鲜核实，具名来源；本轮全文重读中逐项比对正文，未发现矛盾，未逐项重跑搜索——见 §9）：** Monza–Fiorentina 3–0（第 12 轮，11 月 23 日周一；Varela 45' 点球 + 51'、Robinson 59'；Monza 10 分、Fiorentina 9 分）；意甲第 15 轮赛程 10 场逐场一致；BookCity（第 15 届、537 场、11 月 29 日周日闭幕、下届 2027 年 11 月 22–28 日）；TotoFestival（两周约 16,000 张 schedine；Emma Marrone 30.7%、Alfa 22.8%、Jalisse 22.5%）；《I Swear》12 月 9 日上映；*Avengers: Doomsday* 与 *Dune – Parte Tre* 同于 12 月 16 日周三在意大利上映；集市开市日（Bolzano 112 间、11 月 27 日起；Trento 11 月 20 日、Aosta 11 月 21 日、Verona 11 月 20 日、Milano Duomo 与 Roma Navona 12 月 1 日）；停课 14 区（14+7=21 自洽；Basilicata 口径见“已知非问题”）；UEFA 赛季排名意大利第 6 名 9,214 分；Torino Film Festival 第 44 届、11 月 24 日–12 月 2 日；Coppa Italia 16 强对阵与日期（Inter–Genoa 12 月 1 日、Como–Cremonese 12 月 2 日、Juventus–Sassuolo 12 月 3 日）；DPB 10 月 15 日送布鲁塞尔；修正案 6,558 件、约 700 件 segnalati（委员会程序细节，未逐项核实）。

## §6 8 卡目检（`cards/*.png`，1950×2700，逐张看过）

- p1 prima：干净。无溢出/重叠/压字/压页脚；头条、热搜榜、目录、快讯、Quiz Lampo 7–10、体育场照片 + 图注在位；`IL GIRONE (TO-FILL)` 为核心原有占位。页脚“Pagina 1 van 8”。
- p2 vita：干净。Q18 题干一行在位；presepe 句在位；Zajicek 图 + 图注；Gubbio `18.20` 三处在位；E TU 荷兰语在位；练习 A–D（11–28）完整；“E a scuola? Lunedì 7 dicembre le”续至下栏为正常分栏，非截断。页脚“Pagina 2 van 8”。
- p3 cultura：干净。Verdi 肖像 + 图注；Santa Lucia；TFF TO-FILL；BookCity；E TU 荷兰语在位；练习 A–D（29–46）完整；Q46 单独居第 4 栏顶（分栏落点，非缺陷）。页脚“Pagina 3 van 8”。
- p4 sport：干净。三句 fix9 补入在位（pareggi / rimonta / girone）；积分表 1–7 名与“Dopo 8 partite”注；第 15 轮 10 场赛程表；Nazionale 老照片 + 图注；E TU 荷兰语在位；练习 A–D（47–64）完整。页脚“Pagina 4 van 8”。
- p5 giovani：干净。E TU 框印 `E tu? Quale giovane cantante ti piace di più? Schrijf twee zinnen in het Italiaans.`，提问句意大利语、指令句荷兰语，3 行收在框内，无溢出/重叠；Sanremo 六进一、Mina 图 + 图注正常；TO-FILL 在位；练习 A–D（65–82）完整；中部空白为版式。页脚“Pagina 5 van 8”。
- p6 approfondimento：干净。copertura 句在位；UEFA 框“Nel ranking stagionale l'Italia è 6ª con 9,214 punti”；条形图比例正确（Lazio 35 最长、Juventus 21 最短）；“PROPOSTA ≠ LEGGE”注；练习 A–D（83–100）完整。页脚“Pagina 6 van 8”。
- p7 lingua：干净。三语法栏、ERRORI TIPICI 4 项含纠正、LA PAROLA、LETTERE DEI LETTORI（编辑部示例）、FRASI DELLA SETTIMANA 8 句页码引用、Manzoni 肖像 + 图注、LA PROSSIMA SETTIMANA 含 12 月 16 日电影。页脚“Pagina 7 van 8”。
- p8 valutazione：干净。练习 A–H（113–150）、答案 1–150 含 8 个“— Pagina N —”分隔；Q150 范文（91 词）在位；Vermeer 图 + 图注；答案 45/134 意大利语原键在位。页脚“Pagina 8 van 8”。

## §7 机械门禁（本轮独立重跑，全部 rc 0；日志见 `hidden_files/w50/scratch-it-nl-round3-closeout/gates-closeout.log` / `pdf-gates-closeout.log` / `gates-nl.json` / `pdf-gates-nl.json`）

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline`（本版自繁殖） | 8/8 逐字节一致，rc 0 |
| `freeze.py diff` 核心 build 16 vs 本版 | 新增 CJK 36（全为 U+3000 全角空格）；新增 Latin 374；核心修正串 added/removed `17.30`/`7ª`/`18.20`/`6ª` 均为 0 |
| `p8.py extract` | 150/150 |
| `p8.py compare` vs 核心 | CLEAN；missing=[]、extra=[]、keydiff=[150]（Q150 开放题合法改编） |
| `occlusion_audit.py` | 自检 OK（6 类植入阳性全部触发、干净对照静默）；edition 0、core 0 flags |
| `boxtitle_check.py` | 0 DEFECT；24 标题、210 正文行、0 OBSERVE、0 marginal |
| `spill_sweep.py` | 0 SPILL；29 框、64 候选、64 OBSERVE |
| `sweep_it_B.py` | 0 flags（right>1890 或 y>2690） |
| `adjudicate_it_B.py` | PASS（反向 map 后与核心逐字节一致） |
| print/web 文本层（PyMuPDF） | 8 页、逐页相等全 True；`pdftotext` 两份各 45,770 B 逐字节一致 |
| P8 最小字号 | print/web 均为 9.75 pt |
| `.text.md` 答案 | 150 个 distinct，missing=[]、extra=[]；题干 1–150 全部在位 |
| 门禁未改产物 | 门禁后三产物 + 8 SVG 与开工前逐字节相同（`sha256sum -c products-before.sha` 全部 OK） |

上一任 round3 校对员 10:54–10:55 的门禁重跑（`scratch-it-nl-round3/gates-nl.json`）与本轮独立重跑结果逐项一致（freeze 8/8、CJK 36 / Latin 374、p8 CLEAN keydiff=[150]、occlusion 0、boxtitle 0 DEFECT 210 行、spill 0 SPILL 64 OBSERVE、sweep 0、adjudicate PASS、文字层 45,770 B、P8 9.75pt），互相印证。

## §8 红线 / ABSTRACT / TO-FILL

- **红线 0 命中**：print 文字层扫 guerra/Ucraina/Russia/Putin/NATO/invasione/missile 各 0 命中。P6 深读为意大利国内预算案（目标国国内政治，SOP §2 红线允许）。
- **ABSTRACT.txt**：荷兰语单行（258 字符）、无 ASCII 双引号，内容与本期主题一致。
- **TO-FILL：7 处 / 5 项，与 round1–2 相同，原样保留，均为披露占位，非问题**：
  1. P1 欧洲杯抽签分组；
  2. P3 都灵电影节获奖者；
  3. P4 周一第 13 轮赛果（Lecce–Atalanta 18:30、Cagliari–Milan 20:45）；
  4. P4 意大利杯 16 强赛果（Inter–Genoa 12 月 1 日、Como–Cremonese 12 月 2 日、Juventus–Sassuolo 12 月 3 日）；
  5. P5 Sarà Sanremo 胜者 + 23 名 Big。
- **KIT 核对**：KIT 顶部核心指纹 build 16 三值与 core-it 磁盘实测逐字节一致（print 12,066,379 B `0b566ad7…`、web 1,067,157 B `719354c1…`、text 44,032 B `90914e84…`）；KIT“交付物”一节三产物 SHA/大小与本轮实测一致（fix1b 修后值）；KIT SVG 8 张哈希与磁盘一致；KIT 修复记录（L263+）载 fix1b R2-1 改动。SYNC-LOG.md 仍留同步轮的“本版仍未定稿…round1 全量校由协调员另派”旧行且无 fix1b 小节——文档滞后，非产品问题（fix1b 已记入 KIT 与 FIX1-LOG）。

## §9 范围说明（本轮是全量校对；上一任只做了部分核查）

- 上一任 round3 校对员（10:52–10:55 UTC）只做了：开工指纹核对 + 全部机械门禁重跑 + print/web 文本提取。未做全文重读、150 题重推、日期核实、事实核实、卡面目检，也未写报告。**本报告不以其门禁记录代替全量校对。**
- 本轮（收尾员）从头做了一整轮全量校对：全文 1323 行逐行重读、150 题逐题重推（含配对与算术）、26 项日期星期 `date -d` 重核、8 卡逐张目检、全部机械门禁独立重跑、R2-1 与 fix9+fix10 逐层核实、KIT/SYNC-LOG 核对、红线与 ABSTRACT 核查。
- 外部事实：§5 前半 8 组为本轮新鲜核实；后半组为 round2 于本日 10:32 UTC 新鲜核实（具名来源）、本轮全文重读复核无矛盾。**未逐项重跑搜索的后半组如实列出，不冒充全部新鲜核实。** 两组均零问题。
- 未独立再核实（非错误，仅列备查）：「约 700 件 segnalati」修正案（委员会程序细节，未逐项核实）；停课 Basilicata 口径（见下）。

## 已知非问题（复核确认，不计问题）

- **38 条动词范式注解原样留意大利语**（P8 答案简析，round1 已裁定，与 it-pt 先例一致；其余 112 条简析均为荷兰语，无漏译）。
- **Q150 keydiff [150]** 为合法开放题改编（键为开放题注，与 build 11 同）。
- **P8 最小字号 9.75pt**：恰为 SOP §1.1 下限，与核心同值，接受。
- **“Prima Diffusa circa 40 luoghi”与某来源“oltre 30 istituzioni”**：不同计数单位 + 约数，非矛盾。
- **P5 中部空白为版式；P2 “E a scuola? Lunedì 7 dicembre le”续至下栏为正常分栏；P3 Q46 单独居第 4 栏顶为分栏落点。**
- **停课 Basilicata 口径**：教育部汇总表 + edunews24 称开课，spaggiari + orizzonteinsegnanti 指南称停课；本版取教育部汇总表口径，有据可依，不构成已证实错误。

## 工作文件

- 本报告：`production/2026-w50/2026-w50-it-nl/proofread-round3.md`
- 本轮门禁证据：`hidden_files/w50/scratch-it-nl-round3-closeout/`（`gates-closeout.log`、`gates-nl.json`、`pdf-gates-closeout.log`、`pdf-gates-nl.json`、`freeze-diff-nl.json`、`p8-extract-nl.json`、`p8-compare-nl.json`、`occlusion-nl.json`、`layer-verify-nl.json`、`products-before.sha`）
- 上一任 round3 门禁证据：`hidden_files/w50/scratch-it-nl-round3/`（`gates-nl.json`、`gates-round3-rerun.log`、`pdf-gates-nl.json`、`freeze-diff-nl.json`、`p8-compare-nl.json`、`occlusion-nl.json`、`print.txt`、`web.txt`）
- fix1b 修复证据：`hidden_files/w50/scratch-it-nl-fix1b/`；修复记录见版内 `FIX1-LOG.md` §FIX1b

## 工作纪律

- 本轮只写本报告与工作日志；未改任何产品文件（门禁后 `sha256sum -c products-before.sha` 三产物 + 8 SVG 全部 OK）。
- 未渲染、未取锁、未 git add/commit/push、未跑 lint --write、未运行 dump_reg.py、未碰其他版/其他周。

## 结论

**定稿。R2-1 已关闭；本轮全量校对零问题。**
