# 校对报告 · 第 5 轮 — 2026-w50-it-de

- 版：2026-w50-it-de（目标语意大利语，读者母语德语）
- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对员：独立校对，第 5 轮（怀疑视角，不采信旧结论；round1–4 结论仅作待复核线索；只认渲染成品与机械门禁实测）
- 校对日期：2026-12-05（UTC）
- 核心对照：core-it build 16（fix9 build 15 + fix10 build 16；核心 round8 零问题定稿）
- **结论：定稿。R4-1 已关闭；本轮全量校对（全文重读、150 题重推、日期重核、外部事实新鲜核实、8 卡目检、全部机械门禁重跑）零问题。**

## §0 产物指纹（本轮实测，与任务书给定值逐字节核对一致）

| 产物 | 大小 | SHA-256（全） | 核对 |
|---|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-it-de.pdf` | 12,074,130 B | `4f8c1d51cc6e88ef4919664e1149baa71f759e2d6738ac2e0abf65802076f004` | ✓ 与任务书一致 |
| 网页 PDF `La-Lucerna-VOL7-it-de-web.pdf` | 1,074,762 B | `5a8f9d7dd9f1dbef2f0527a38b54ad2a1434d904d11d73b8b65b3147c33956a0` | ✓ 与任务书一致 |
| 文本 `2026-w50-it-de.text.md` | 45,351 B / 1323 行 | `ce68c6a06c5cecdb28049cf39bbeb5060b05d1c4a0ea41cf590a120b2038b0b1` | ✓ 与任务书一致 |

两份 PDF 均为 8 页，1462.5×2025 pt。`pdftotext -layout` 输出逐字节一致（各 101,169 B）；plain `pdftotext` 亦逐字节一致（各 46,167 B）；PyMuPDF 逐页文本逐页相等（各 94,352 B）。8 张 SVG 与 round4 所载逐字节一致（p1 `2929688f…`、p2 `e89839ef…`、p3 `9813b425…`、p4 `a52340ca…`、p5 `c4053ae4…`、p6 `9cb1bed5…`、p7 `26d40b8e…`、p8 `277b2617…`）；`sha256sum -c products-before.sha` 三产物 + 8 SVG 全部 OK。Cards 合计 7,105,633 B，与 SYNC-LOG/KIT 一致。门禁后复核：产物指纹未变（本轮未改任何产品文件）。

## §1 R4-1 复核：KIT 顶部核心指纹已改为 build 16 ✓（关闭）

- 本版 KIT L5–12 现为 build 16（round8 零问题）+ 三值，与磁盘实测逐字节一致：
  - print `La-Lucerna-VOL7.pdf` 12,066,379 B，`0b566ad7d79ce468e81597f625bd155950bc10dddaafdf5cd9406666d8e4cfd1`
  - web `La-Lucerna-VOL7-web.pdf` 1,067,157 B，`719354c1ad005ba953ad40637ebacd26b686498f67f8beb1fb918b44d547a41c`
  - text `2026-w50-it.text.md` 44,032 B，`90914e8432e379ddd32433da255cea74787aeeebf5c0c1f700464c9706f6b622`
- 与 core-it KIT §3（L113–136）、FIX10-LOG §4、proofread-round8（L35–37, L138）逐字节一致；core-it round8 结论为零问题定稿。本轮亦直接核对 core-it 磁盘三产物 SHA/大小，与上表一致。
- 全 KIT 通扫 `build 11|round6|5b7787f4|bde9d824|199bf83e|12,066,157|1,066,914|43,671`：仅命中 L243–249，即 FIX-R4-1 一节内以过去时叙述的旧值历史记录（“旧值（round6；…)”），非现时表述；其余各处均为正确历史记录（FIX1/FIX2 轮次、FIX9+FIX10 build 15/16）。无其他残留。
- SYNC-LOG.md：fix9+fix10/build 16 叙述与 KIT 一致（L7、L9、L14、L22）。
- **R4-1 关闭。**

## §2 fix9+fix10 同步复核：五层全部真实落地 ✓

| 层 | 核实 |
|---|---|
| 源码 | 5 句正文与核心同行号逐字节一致：`content12.py:170` presepe；`content34.py:123` pareggi、`:125` rimonta、`:126` girone；`content56.py:125` copertura。Q18 题干 `content12.py:243` = `"Noi ___ (andare) al mercatino di Bolzano."`，键 `content12.py:242` = `"andiamo"` 两边一致；`instr` 差（`Einsetzen` vs 核心 `Completa`）为正常 fan-out 差异 |
| SVG（按页 text 节点拼合） | presepe ×1（p2）、pareggi/rimonta/girone 各 ×1（p4）、copertura ×1（p6）、Q18 新题干 ×1（p2） |
| print/web PDF（PyMuPDF 逐页、空白归一） | 同上 ×1 计数；旧裸题干 `"Noi ___ al mercatino di Bolzano."` 0 命中 |
| `.text.md` | 5 句各 ×1；Q18 新题干 ×1；答案 `18. andiamo — andare: noi andiamo al mercatino`（L1047） |
| 补充说明 | `pdftotext -layout` 粗数 5 句为 0 是栏间抽取断句所致，非产物缺陷（PyMuPDF 逐页已确认在位）。早期输出的 `c\'è` 反斜杠只是 repr 转义，SVG 原字节无字面反斜杠 |

- P8 最小字号：print/web 均为 9.75 pt（= SOP §1.1 下限）。

## §3 150 题重推（`q150_check5.py`，FAILS: []）

- P1–P8 正文、练习、150 条答案附录全部重读；未见新语言/语法/拼写缺陷。
- 题干 1–150 无缺号、无重号；答案 1–150 无缺号、无重号。MC 61 题，键字母均在选项内；数字/日期 MC 交叉核对 0 fail（修了脚本两处 bug：首选项切分正则、Q137–140 排除）。
- 配对重推：P2-D 25=c, 26=a, 27=d, 28=b；P4-B 52=d, 53=a, 54=c, 55=b；P8-F 141=b, 142=d, 143=c, 144=a。
- 算术：Q85 35−33=2；Q86 33+32=65。第 15 轮赛程 10 场、星期标签 VEN 11 / SAB 12 / DOM 13 / LUN 14 一致。
- Q150 范文 91 词（80–100 内），与 P8 注“(91 Wörter)”一致。
- P7 FRASI 8 句：全部逐字见于正文、页码引用正确。Nota/Gloss 词全部见于正文（P1–P6 逐项核对）。

## §4 日期（62 项断言 0 错）

- 日期星期断言 62 项 0 错（脚本排除 P7 ERRORI TIPICI 故意错误块与 Q137–140 引用题干）。“ Sabato 13 dicembre”仅在 L847（P7 故意错误，下方已纠为 Domenica）与 L973（Q139 题干引用，答案 139 = Domenica）；“Lunedì 1º dicembre”仅在 L841 同块。非缺陷。
- `date -d` 抽查（TZ=Europe/Berlin）：2026-12-06 日、12-07 一、12-08 二、12-09 三、12-10 四、12-11 五、12-12 六、12-13 日、12-14 一、12-01 二、12-02 三、12-03 四、12-04 五、11-27 五、11-29 日、11-30 一、11-23 一、12-16 三、12-18 五、12-30 三、12-31 四、2027-01-07 四、2027-01-10 日、1976-12-07 二、2027-02-16 二、2027-02-20 六、2026-10-15 四、2026-10-28 三、2026-11-20 五、2026-11-21 六、2026-11-24 二、2026-11-25 三。

## §5 外部事实（2026-12-05 新鲜核实，不抄 round4 结论）

| 事实 | 核实 |
|---|---|
| UEFA 抽签（UEFA.com，2026-12-03 更新） | 2026 年 12 月 6 日周日 18:00 CET、贝尔法斯特国际会议中心；54 队；12 组（6×4 + 6×5）；Pot 1 = England, Portugal, France, Germany, Spain, Belgium, Netherlands, Norway, Greece, Italy, Denmark, Croatia——与本版回避名单逐一对应（除意大利自身）；12 小组第一 + 8 个成绩最好第二名晋级；决赛圈 2028 年 6 月 9 日–7 月 9 日（开幕 6 月 9 日加的夫、半决赛 7 月 4/5 日、决赛 7 月 9 日温布利）；预选赛 2027 年 3–11 月。✓ 全符 |
| Sarà Sanremo（多意语源） | 2026 年 12 月 11 日周五 21:30、Rai 1、Teatro del Casinò；六位决赛选手及曲目逐字一致——Florinda "Senza 'e te"、Petit "Sei tu"、Santamarea "Tutto questo mare dentro"、Lens "Che scemo"、Nausica e l'Inganno "Ancora"、Primogenito "Ho già le mie battaglie"（3 位出自 Sanremo Giovani、3 位出自 Area Sanremo）；De Martino 主席的评审团选第 24 名 Big；无 televoto；其余 23 名 Big 同晚公布；Sanremo 2027 为 2 月 16–20 日 Ariston。✓ 全符（含“ventiquattresimo Campione”/“gli altri ventitré”） |
| TotoFestival（FantaSanremo，11 月 30 日更新） | 两周约 16,000 张 schedine；Emma Marrone 30.7%、Alfa 22.8%、Jalisse 22.5%（Tananai 22.2%、The Kolors 20.4% 随后）。✓ 全符 |
| 电影 12 月 16 日（多意语影讯源） | *Avengers: Doomsday* 与 *Dune – Parte Tre* 同于 2026 年 12 月 16 日周三在意大利上映。✓ |
| *I Swear*（多意语影讯源） | 意大利上映 2026 年 12 月 9 日（周三），Kirk Jones 导演、Robert Aramayo 主演、Fandango 发行。✓ |
| 意甲第 13 轮（多源） | 8 场已赛结果逐一一致——Venezia–Bologna 0–0、Frosinone–Parma 3–0、Torino–Lazio 1–2、Inter–Genoa 4–0、Udinese–Fiorentina 1–0、Sassuolo–Napoli 0–0、Roma–Monza 4–0、Como–Juventus 3–0；8 场后积分榜 Lazio 35、Roma 33、Inter 32、Como 29、Milan 27（12 场）、Frosinone 23、Juventus 21，与本版“Dopo 8 partite”表一致；周一两场 Lecce–Atalanta 1–2、Cagliari–Milan 0–1 为 TO-FILL，正确留空。✓ |
| Monza–Fiorentina 3–0（第 12 轮，11 月 23 日周一；Lega Serie A + 多源） | Varela 45' 点球 + 51'、Robinson 59'；Monza 升至 10 分、Fiorentina 保持 9 分。✓ 全符 |
| 欧冠第 5 轮（11 月 24–25 日） | Como–AEK 1–0、Man City–Napoli 2–2、Inter–Stuttgart 2–0、PSG–Roma 2–2；积分榜 Como 第 3 名 12 分、Inter 第 12 名 9 分、Roma 第 25 名 5 分、Napoli 第 28 名 4 分。✓ 全符；第 6 轮 12 月 8–9 日如本版所述 |
| Scala Prima（多源） | 2026 年 12 月 7 日周一 18:00、*Otello*、Myung-Whun Chung 首任音乐总监、Damiano Michieletto 首执导 Prima、Jagde（Otello）/ Buratto（Desdemona）/ Salsi（Jago）、Rai 1 自 17:45 + Rai Radio 3、Prima Diffusa 自 11 月 30 日、Under-30 预演 12 月 4 日周五；1976 年首次电视直播 Prima、同样是 *Otello*（Kleiber / Zeffirelli）。✓ 全符 |
| Manovra（governo.it CdM 公报 n.195 + 多源） | CdM 2026 年 10 月 28 日通过；约 260 亿；157 条；6,558 项修正案、约 700 项 segnalati；Irpef 33% 档延至 55,000 欧；卫生基金 1,463 亿（+34 亿）；委员会投票 12 月 3 日周四 / 4 日周五、12 月 9 日周三复会、报告人/政府修正案截止 12 月 10 日周四、委员会 12 月 16 日前收尾、议会厅 12 月 18 日、12 月 31 日前最终通过。✓ 全符。DPB：+0.8% 增长 / 3.4% 赤字已确认；10 月 15 日法定截止日前已送布鲁塞尔，15 日当天寄出未由片段直接钉死（round4 亦留未核实），不作问题 |
| BookCity Milano | 第 15 届、537 场活动、11 月 29 日周日于 Teatro Franco Parenti 闭幕（Samantha Harvey 与 Paolo Giordano）；下届 2027 年 11 月 22–28 日。✓ 全符 |
| Gubbio 树 | 高约 750 米、底约 450 米、8,500 米灯线、1991 年起吉尼斯、Alberaioli 志愿者自 1981 年、2026 年 12 月 7 日周一 18:20 点亮（更新节目单；首次与圣彼得广场同步点亮）、Bebe Vio Grandis 点亮、亮至 2027 年 1 月 10 日。✓ 全符 |
| Santa Lucia, Siracusa | 2026 年 12 月 13 日周日；大教堂宗座弥撒 10:30（Lomanto 总主教）；15:00 自 Ortigia 主教座堂至 Santa Lucia al Sepolcro 大殿游行；1599 年 Pietro Rizzo 银像。✓ 全符（某旅游源泛称 15:30，2026 年节目单源均为 15:00，与本版一致） |
| Torino Film Festival | 第 44 届、11 月 24 日–12 月 2 日；获奖名单已公布（最佳影片 *L'Espèce Explosive*，Sarah Arnold；另纪录片与短片竞赛）。本版获奖者留 TO-FILL 合理（电影节 12 月 2 日闭幕，本版印前/同期）。✓ |
| Bolzano 集市（多源） | 112 间 casette、piazza Walther、11 月 27 日起至 2027 年 1 月 6 日（官网计数 112 间 chalet、120 参展商）。✓ 全符 |

## §6 8 卡目检（`cards/*.png`，1950×2700，逐张看过）

- p1 prima：干净。无溢出/重叠/压字/压页脚；Quiz Lampo 7–10、IN BREVE 三条意语、体育场照片 + 图注在位；页脚“Seite 1 von 8”。
- p2 vita：干净。Q18 题干一行在位；presepe 句在位；Zajicek 图 + 图注；Nota 框含 il presepe；练习 A–D（11–28）完整；“E a scuola? Lunedì 7 dicembre le”续至下栏为正常分栏，非截断。页脚“Seite 2 von 8”。
- p3 cultura：干净。Verdi 肖像 + 图注；Santa Lucia；TFF TO-FILL；BookCity；练习 A–D（29–46）。页脚“Seite 3 von 8”。
- p4 sport：干净。三句新补正文在位（“due pareggi senza gol”“sogna la rimonta sulla Lazio capolista”“l'Italia scopre il girone di Euro 2028”）；积分表 1–7 名与“Dopo 8 partite”注；第 15 轮 10 场赛程表；Nazionale 老照片 + 图注；练习 A–D（47–64）。页脚“Seite 4 von 8”。
- p5 giovani：干净。Mina 1960 照片 + 图注；TO-FILL 在位；练习 A–D（65–82）；Q80 意语题干在位；中部空白为版式。页脚“Seite 5 von 8”。
- p6 approfondimento：干净。copertura 句在位；UEFA 框“Nel ranking stagionale l'Italia è 6ª con 9,214 punti”；条形图比例正确（Lazio 35 最长、Juventus 21 最短）；“PROPOSTA ≠ LEGGE”注；练习 A–D（83–100）。页脚“Seite 6 von 8”。
- p7 lingua：干净。三语法栏、ERRORI TIPICI 4 项含纠正、LA PAROLA、LETTERE DEI LETTORI（编辑部示例）、FRASI DELLA SETTIMANA 8 句页码引用、Manzoni 肖像 + 图注、LA PROSSIMA SETTIMANA 含 12 月 16 日电影。页脚“Seite 7 von 8”。
- p8 valutazione：干净。练习 A–H（113–150）、答案 1–150 含 8 个“— SEITE N —”分隔；Q150 注释与页脚间隙清晰（FLOW OVERFLOW 警告良性，目检确认）；Vermeer 图 + 图注；答案 18 “andiamo”在位。页脚“Seite 8 von 8”。

## §7 机械门禁（本轮独立重跑 `run-gates-round5.py`，全程 rc 0；日志见 `hidden_files/w50/scratch-it-de-round5/gates-round5.log` / `gates-round5.json`）

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline`（本版自繁殖） | 8/8 逐字节一致，rc 0 |
| `freeze.py diff` 核心 build 16 vs 本版 | 新增 CJK 44（全为 U+3000 全角空格）；新增 Latin 380；抽查新增意语串仅 4 条，均为 P8 答案注释内引用意语虚拟式触发语（“è bello che / è probabile che / è possibile che / è importante che”+ Konjunktiv），属设计；其余均为德语解释层 |
| `p8.py extract` | 150/150 |
| `p8.py compare` vs 核心 | CLEAN；missing=[]、extra=[]、keydiff=[150]（Q150 开放题合法改编） |
| `occlusion_audit.py` | 自检 OK（6 类植入阳性全部触发、干净对照静默）；edition 0、core 0、NEW vs core 0 flags |
| `boxtitle_check.py` | 0 DEFECT；24 标题、207 正文行、0 OBSERVE、0 marginal |
| `spill_sweep.py` | 0 SPILL；29 框、63 候选、63 OBSERVE |
| print/web 文本层（PyMuPDF） | 8 页、逐页相等全 True、每份 94,352 B；`pdftotext -layout` 两份各 101,169 B；纯 `pdftotext` 两份各 46,167 B 逐字节一致 |
| P8 最小字号 | print/web 均为 9.75 pt |
| `.text.md` 答案 | 150 个 distinct，missing=[]、extra=[]；20 项 fix-string 检查全 true（Q45/Q134 意语键、Q80 意语题干、IN BREVE 意语行、SEITE 分隔符、无 7ª、有 6ª、Q18 新题干在 text.md/print/web 在位、旧题干缺席、键未动） |
| 门禁未改产物 | 门禁后 SVG sha 与开工前一致（`svg_unchanged_by_gates: true`；`sha256sum -c products-before.sha` 三产物 + 8 SVG 全部 OK） |

## §8 红线 / ABSTRACT / TO-FILL

- **红线 0 命中**：text.md 0 命中；SVG 文本节点 0 命中（grep -c 的 4 个“命中”是 base64 图片数据里的随机子串，与 core-it SVG 完全相同）；print/web 文本层各 0 命中。词边界扫美国新闻（usa/america/stati uniti/new york/washington）0 命中（粗扫 11 行均为 chiusa/processione 等意语词内子串）。
- **ABSTRACT.txt**：德语单行、无 ASCII 双引号（grep 0）。全文：`La Lucerna italienische Wochenzeitung VOL.7: die Auslosung der Euro 2028, Otello …`（单行，见 `q150_check5.log`）。
- **TO-FILL：7 处 / 5 项，与 round1–3 相同，原样保留，均为披露占位，非问题**：
  1. P1 欧洲杯抽签分组；
  2. P3 都灵电影节获奖者；
  3. P4 周一第 13 轮赛果（Lecce–Atalanta 18:30、Cagliari–Milan 20:45）；
  4. P4 意大利杯 16 强赛果（Inter–Genoa 12 月 1 日、Como–Cremonese 12 月 2 日、Juventus–Sassuolo 12 月 3 日）；
  5. P5 Sarà Sanremo 胜者 + 23 名 Big。

## §9 未核实观察项（未独立再核实、非问题）

以下 4 项沿 round4 同样处理，记为未核实、非问题，不构成定稿阻碍：

1. 教皇 12 月 8 日 16:00 Piazza di Spagna。
2. 12 月 7 日停课 14 个大区（14+7=21 自洽）。
3. 部分集市开市日：Trento 11 月 20 日 / Aosta 11 月 21 日 / Verona 11 月 20 日 / Milano Piazza Duomo 12 月 1 日。
4. UEFA 赛季排名意大利第 6 名 9,214 分（round4 已核实）。

另：DPB 送布鲁塞尔的日期——10 月 15 日法定截止日前已送出已确认，但“15 日当天寄出”未由片段直接钉死（round4 亦留未核实），不作问题。

## 已知非问题（复核确认，不计问题）

- `adjudicate_it_A.py` FAIL `['content8.py']`（SEITE vs PAGINA 分隔符）为 fix1 预期变更。
- `run.py` P8-keys FLOW OVERFLOW 警告已由 KIT 清为良性（卡面目检 Q150 注释与页脚间隙清晰）。
- Q150 keydiff [150] 为合法开放题改编。
- “Prima Diffusa circa 40 luoghi”与某来源“oltre 30 istituzioni”是不同计数单位 + 约数。
- P5 中部空白为版式；P2 “E a scuola? Lunedì 7 dicembre le”续至下栏为正常分栏。

## 工作文件

- 本轮工作日志：`hidden_files/w50/scratch-it-de-round5/WORK-LOG.md`
- 门禁证据：`gates-round5.log`、`gates-round5.json`、`q150_check5.log`、`q150-check5.json`、`freeze-diff-de.json`、`p8-extract-de.json`、`p8-compare-de.json`、`occlusion-de.json`、`products-before.sha`、`svg-round5-before.sha`（均在 `hidden_files/w50/scratch-it-de-round5/`）
- 150 题复核脚本：`q150_check5.py`；Nota 复核：`nota_check5.py` / `nota_check5.log`

## 工作纪律

- 本轮只写本报告与工作日志；未改任何产品文件（门禁后 `sha256sum -c products-before.sha` 三产物 + 8 SVG 全部 OK）。
- 未渲染、未取锁、未 git add/commit/push、未跑 lint --write、未运行 dump_reg.py。

## 结论

**定稿。R4-1 已关闭；本轮全量校对零问题。**
