定稿

# 校对报告 — Lucerna Weekly 2026-W50 it-ko（第 2 轮，独立全量校对）

- **版**：it-ko（目标语意大利语，读者母语韩语），刊期 2026-12-07–2026-12-13，VOL.7
- **校对对象**：`production/2026-w50/2026-w50-it-ko/` —— 8 张渲染卡 `cards/p1-prima.png` … `cards/p8-valutazione.png`、print PDF `La-Lucerna-VOL7-it-ko.pdf`、web PDF `La-Lucerna-VOL7-it-ko-web.pdf`、8 页 SVG `svg/`、提取文本 `2026-w50-it-ko.text.md`（fix1 重渲染 2026-12-05 04:07–04:09 UTC）
- **核心对照**：`production/2026-w50/core-it/`（build 14；本版 KIT 所引核心指纹已更新为 build 14，见 §8 O6）
- **校对员**：独立校对员（与构建者、fix1 修复员、round1 校对员及核心各轮校对员均无关；只认渲染成品，持怀疑视角；不采信任何旧结论，round1/FIX1-LOG 仅作待复核的线索）
- **依据**：`SOP.md` 全文（§8 校对闭环、§1.1 视觉规范、§5 题量）+ round1 报告（D1–D6、O1–O6）+ FIX1-LOG.md（D1–D5 修复详情）+ 本版 KIT `WEEKLY-KIT.md`（仅作线索，全部结论自行核验）
- **校对日期**：2026-12-05
- **纪律**：未改任何生产文件，未渲染，未跑 lint，未做 git 操作（未碰 rebase 状态），未运行 dump_reg.py，未直接 import 任何 content*.py；只写本文件与 goals scratch 门禁日志

## 结论：定稿（0 项问题）

按 SOP §8，本轮完整独立全量校对零问题；round1 的 D1–D6 已全部在成品中落地（§1），门禁 10 项全部通过（§2），150 题逐题重推一致（§3），日期星期、Nota 词、8 卡目检、TO-FILL 均无问题（§4–§7）。

## 一、三产物 SHA-256 与大小核对（与 FIX1-LOG 逐字节一致）

| 产物 | 大小 | SHA-256 | 核对 |
|---|---|---|---|
| print PDF `La-Lucerna-VOL7-it-ko.pdf` | 13,289,030 B，8 页 | `5d6cdc496362c9e104f382fbc84a1a3dfb6e5190cd273ec9239f1102a50824b6` | ✓ 与 FIX1-LOG 一致 |
| web PDF `La-Lucerna-VOL7-it-ko-web.pdf` | 1,272,492 B，8 页 | `8b55c97642fa742f44f037a87b41e88f0ce47d62ca60a278baa8228a8588358d` | ✓ 与 FIX1-LOG 一致 |
| 文本 `2026-w50-it-ko.text.md` | 46,466 B，1329 行 | `6409f6ec44d67e76cdc78ec92bb33dac08f57088491be4d1c4d0719f316659af` | ✓ 与 FIX1-LOG 一致 |

## 二、D1–D6 逐项复核（成品四处一致：SVG + .text.md + print/web 文字层 + 卡片目检）

### D1（P6 6ª）— 已落地 ✓
- P6 框：«Nel ranking stagionale l'Italia è **6ª** con 9,214 punti.»——`svg/p6-approfondimento.svg`、`.text.md`、print/web P6 文字层、卡片目检四处一致；全版 `7ª` 为 0 处。
- 独立复核（不采信 round1 结论）：2026-12-05 新鲜搜索复核 UEFA 官网 EPS 官方表快照（uefa.com「Association club coefficients – 2026/27 season (EPS)」）：英格兰 10.500、葡萄牙 9.900、比利时 9.600、德国 9.571、土耳其 9.500、**意大利 9.214 第 6**、西班牙 9.125 第 7；多家转载（football-italia.net、livescore、euroranking.net）同表同序。6ª 正确；框标题 «L'Italia insegue il quinto posto» 与第 6 名自洽。
- 其余两处 `6ª` 均另有所指且正确：P4 «La 6ª giornata è l'8 e il 9 dicembre»、P6 «La 6ª giornata di Champions è l'8 e il 9 dicembre»（欧冠 MD6 确为 12-08–09）。

### D2（나흐 → 나흘，3 处）— 已落地 ✓
- SVG 全版 `나흐` 0 处、`나흘` 3 处：P2 해설 «…하루 휴가를 내서 **나흘을** 쉬는 것»、P7 FRASI «토요일부터 화요일까지 **나흘** 휴가»«하루 휴가를 내서 **나흘을** 쉬어요»；.text.md 同数；print/web 文字层 P2 1 处、P7 2 处；卡片目检在位。

### D3（젖은 → 젊은，2 处）— 已落地 ✓
- SVG 全版 `젖은` 0 处、`젊은` 2 处：P5 版头 «GIOVANI　**젊은이**»、E TU 框 «어떤 **젊은** 가수가 가장 좋아요?»；.text.md 同数；print P5 文字层 2 处；卡片目检在位。

### D4（P1 masthead 误译）— 已落地 ✓
- P1 副标现为 «OGNI SETTIMANA IN ITALIANO　**매주　이탈리아어로**»（.text.md 第 9 行；SVG 跨文本节点，plain grep 曾漏检，已用去标签提取确认；print P1 文字层在位；卡片目检在位）。旧译 «이탈리아인이 읽는» 全版 0 处。

### D5（P8 答案 117–119 韩语讲解）— 已落地 ✓
- 附录 117 «A — **두오모 성탄 시장은 12월 1일에 열어요.**»、118 «B — **사라 산레모 결승은 12월 11일이에요.**»、119 «A — **예산안 수정안은 약 6,558건이에요.**»——.text.md 第 1263/1265/1267 行、P8 SVG、print P8 文字层、卡片目检四处一致；其余 147 条格式一致，无纯意大利语条目残留。

### D6（freeze baseline）— 已回 8/8 ✓
- 独立重跑 `freeze.py baseline`：**8/8 SVG 逐字节相同**（p1–p8 全部 OK，日志 `scratch-it-ko-round2/g1.log`；核心 SVG 渲染前后未变，integrity 行确认）。核心侧 fix8 build 14 已渲染落地且其后核心源码未动，无残留原因。

## 三、门禁逐项结果（全部独立重跑，Python 一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`；输出在 `goals/.../hidden_files/w50/scratch-it-ko-round2/`）

| # | 门禁 | 结果 | 证据 / 说明 |
|---|---|---|---|
| G1 | freeze.py baseline 8/8 | **通过 8/8** | `g1.log`：`baseline: 8/8 SVGs byte-identical`，p1–p8 全 OK |
| G1b | freeze.py diff 核心 vs 本版 | 通过 | `freeze-diff-ko.json`：新增 CJK 2981 字（与 FIX1-LOG 一致，+32 恰为 D5 三条韩语讲解）；新增 Latin 串 240，unexpected 清单逐条核过——全部是讲解层引用的意大利词（答案键动词形、语法标签 `(passato prossimo)`/`(imperfetto)`/`(futuro semplice)`、`(Pagina N)`、VOL.7/VOL.8、`RISPOSTE`、`LA PROSSIMA SETTIMANA` 等），无新增意大利语目标语正文句 |
| G2 | p8.py extract 150/150 | **通过** | `p8-extract-ko.json`，150/150 noted |
| G3 | p8.py compare vs 核心 CLEAN | **通过** | `p8-compare-ko.json`，missing=[]，extra=0，keydiff=[150] 仅 Q150 答案指向模范答案（信息性，与 round1 同） |
| G4 | occlusion_audit.py 0 flags | **通过** | `occlusion-ko.json`；本版 0、核心 0、NEW vs 核心 0；自测 6 类 planted 缺陷均触发、干净对照静默 |
| G5 | boxtitle_check.py 0 DEFECT | **通过** | `boxtitle-ko/`，32 标题，310 正文行，0 OBSERVE，0 marginal |
| G6 | spill_sweep.py 0 SPILL | **通过** | `spill-ko/`，29 框，131 候选，131 OBSERVE，0 SPILL |
| G7 | print/web 文字层逐页一致 | **通过** | pdftotext 逐页比对，8 页逐字节相同：p1 4970、p2 5119、p3 4909、p4 4630、p5 4113、p6 4967、p7 4966、p8 13610 B；合计 47,284 B（与 FIX1-LOG 一致）；两 PDF 均为 8 页。`txt-print/`、`txt-web/` |
| G8 | P8 最小字号 ≥ 9.75pt | **通过** | PyMuPDF 实测 print 与 web 均为 **9.75pt**（恰为 §1.1 下限，与核心相同） |
| G9 | .text.md 答案附录 150 distinct | **通过** | 附录（`RISPOSTE　정답` 起）编号行 150 条，distinct 150，missing=[]，extra=[]；全文 `^\d+\. ` 共 300 行（题干+附录） |

（未跑 adjudicate：按任务书，裁决池过期、与内容无关，不列为门禁。）

## 四、150 题逐题重推核对

- 150 题全部按题干/正文/图表重新推导，与 P8 RISPOSTE 附录逐项比对，**全部一致**；无编号空缺、重复；页分布与 FIX1-LOG 宣称一致（{1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，合计 150；按题号段独立验过：P1 1–10、P2 11–28、P3 29–46、P4 47–64、P5 65–82、P6 83–100、P7 101–112、P8 113–150）。
- 算术重验：Q85 35−33=2 ✓；Q86 33+32=65 ✓。
- 语法键重验：Q40 ha aperto、Q41 è andata、Q42 portava（imperfetto，习惯性）、Q43 si è chiusa；Q56 più / Q57 meno / Q58 più bella / Q59 meglio；Q76 vedremo / Q77 ci sarà / Q78 canteranno / Q79 durerà；Q93–96 cambi / voti / trovi / decida；Q101–103 giocherà / vedremo / vincerà；Q104 B vedrò；Q105–107 porti / vinca / sia；Q108 B vinca；Q109–111 cambierebbero / leggeremmo / avessi；Q112 B resterei；Q137 il sorteggio、Q138 le ferie、Q139 Domenica、Q140 avessi——均与题干一致。
- 配对题：Q25–28（il ponte=c、la casetta=a、il presepe=d、l'albero=b）、Q52–55（capolista=d、rigore=a、pareggio=c、rimonta=b）、Q141–144（sorteggio=b、capolista=d、presepe=c、Avvento=a）选项与答案集一致。
- 填空词形：Q70 finalisti（复数）、Q75 canzoni（复数）与题干提示一致；Q19 accendiamo（第二支降临节蜡烛）✓。
- Q150 模范答案逐词数 = **91 词**（独立重数，与宣称一致；80–100 词要求内）。
- D1 的排名错误不波及任何题键（Q83–88 考 P6 积分柱状图，与排名无关）；round1 的该结论复核无误。

## 五、日期星期核对表（TZ='Europe/Rome'，`date -d` 独立实测）

| 日期 | 星期 | 版内表述 | 核对 |
|---|---|---|---|
| 2026-11-22 | 星期日 | BookCity 闭幕周日（11-22–28 下届） | ✓ |
| 2026-11-23 | 星期一 | 12ª giornata 周一收官（Monza–Fiorentina） | ✓ |
| 2026-11-27 | 星期五 | Bolzano 开市 | ✓ |
| 2026-11-29 | 星期日 | BookCity 闭幕；13ª giornata 周末 | ✓ |
| 2026-11-30 | 星期一 | 周一补赛 Lecce–Atalanta、Cagliari–Milan；Prima Diffusa 起 | ✓ |
| 2026-12-01 | 星期二 | 12月1日周二（Duomo 开市、Coppa Inter–Genoa） | ✓ |
| 2026-12-02 | 星期三 | Torino FF 闭幕周三；Como–Cremonese | ✓ |
| 2026-12-03 | 星期四 | manovra 委员会投票周四；Juventus–Sassuolo | ✓ |
| 2026-12-04 | 星期五 | Scala Under-30 预演周五 | ✓ |
| 2026-12-05 | 星期六 | ponte 首日（5–8 日） | ✓ |
| 2026-12-06 | 星期日 | Euro 2028 抽签周日 18:00 | ✓ |
| 2026-12-07 | 星期一 | 刊期首日周一；Scala Prima；Sant'Ambrogio；Gubbio 点灯 | ✓ |
| 2026-12-08 | 星期二 | Immacolata 周二；教宗西班牙广场 16:00 | ✓ |
| 2026-12-09 | 星期三 | manovra 复会周三；«I Swear» 上映周三 | ✓ |
| 2026-12-10 | 星期四 | 修正案截止周四；欧联/欧协联比赛日 | ✓ |
| 2026-12-11 | 星期五 | «Sarà Sanremo» 周五 21:30；15ª giornata 开赛 | ✓ |
| 2026-12-12 | 星期六 | Serie A 周六场；manovra 投票周六 | ✓ |
| 2026-12-13 | 星期日 | 德比周日 12:30；Santa Lucia 周日 | ✓ |
| 2026-12-14 | 星期一 | 15ª giornata 周一场 | ✓ |
| 2026-12-16 | 星期三 | 委员会收官 12月16日周三；«Avengers»«Dune» 上映 | ✓ |
| 2026-12-18 | 星期五 | Aula 12月18日周五 | ✓ |
| 2026-12-23 | 星期三 | 圣诞假期多地 12月23日起 | ✓ |
| 2026-12-30 | 星期三 | 最终批准预期 12月30–31日 | ✓ |
| 2027-01-07 | 星期四 | 返校 2027年1月7日周四 | ✓ |
| 2027-02-16 | 星期二 | Sanremo 2027 首夜周二 | ✓ |
| 2027-02-20 | 星期六 | Sanremo 2027 决赛周六 | ✓ |
| 2027-11-22 | 星期一 | 下届 BookCity 首日周一 | ✓ |
| 2027-11-28 | 星期日 | 下届 BookCity 闭幕周日 | ✓ |
| 1976-12-07 | 星期二 | 1976 年首次电视直播 Prima（Otello） | ✓（星期核对） |

版内所有星期表述均与上表一致，无星期错误。

## 六、Nota 词核对（SOP §8.1：注释的词必须真实出现在正文里）

逐页 `해설｜` 词表核对（词干含复数形变体均计在位）：

| 页 | 词表 | 核对 |
|---|---|---|
| P1 | il sorteggio · la testa di serie · il girone | 全部在正文 ✓ |
| P2 | il ponte · le ferie · il patrono · la casetta · il presepe · l'albero di Natale | 全部在本页（正文或练习）✓ |
| P3 | la Prima · il direttore musicale · la regia · il cast · la diretta | 全部在正文 ✓ |
| P4 | la capolista · il pareggio · la rimonta · il girone · i rigori | 全部在本页（正文或练习）✓ |
| P5 | il finalista · il brano · l'inedito · la commissione · il pronostico | 全部在正文 ✓ |
| P6 | l'emendamento · lo scaglione · il relatore · la copertura · il deficit | 全部在正文 ✓ |

P7 «FRASI DELLA SETTIMANA» 8 条引文与本期正文逐字一致（每条在全文出现 ≥2 次：正文 + 引文；逐条验过：«L'Italia è testa di serie»、«il ponte va dal 5 all'8 dicembre»、«Facciamo il ponte!»、«la serata più importante dell'anno»、«La Lazio vince 2–1 a Torino»、«non c'è il televoto»、«il calendario è stretto»、«approvato dal governo non vuol dire già legge»）。P1 «LA PAROLA DELLA SETTIMANA»（il girone）与 P7 «LA PAROLA»（il girone）一致。

## 七、8 卡目检记录（逐张看过，1950×2700）

| 卡 | 目检结果 |
|---|---|
| p1-prima | 无溢出/重叠/压字/压框线。masthead 副标 «매주 이탈리아어로» 在位（D4 修好）；版头、标题栏、三栏、照片+图注、底部 quiz（Q7–10）均完整；TO-FILL 框在位。 |
| p2-vita | 无溢出/重叠/压字/压框线。해설 «나흘을» 在位（D2 修好）；Gubbio 三处 «18.20» 均在位；照片+图注、LO SAPEVI / E TU / GUBBIO 宽框、练习 A–D 均完整。 |
| p3-cultura | 无溢出/重叠/压字/压框线。Verdi 照片+图注、IL PROGRAMMA / E TU 框、练习 A–D 均完整；TO-FILL（TFF 获奖名单）在位。 |
| p4-sport | 无溢出/重叠/压字/压框线。LA CLASSIFICA 框（7 行+注脚）与 15ª giornata 赛程表完整，练习 A–D 均完整；TO-FILL 3 处在位。 |
| p5-giovani | 无几何缺陷；版头 «GIOVANI　젊은이»、E TU «어떤 젊은 가수가…» 在位（D3 修好）；Mina 照片+图注、IL PIANO / I GIOVANI IN NUMERI / E TU 框、练习 A–D 均完整；中部留白较大（见 §8 O5，未动）。 |
| p6-approfondimento | 无溢出/重叠/压字/压框线。积分柱状图（Lazio 35 … Juventus 21）与 IL RANKING UEFA 框完整；«l'Italia è 6ª con 9,214 punti» 在位，与框标题 «L'Italia insegue il quinto posto» 自洽（D1 修好）。 |
| p7-lingua | 无溢出/重叠/压字/压框线。语法三栏、ERRORI TIPICI、LA PAROLA、LETTERE、FRASI DELLA SETTIMANA（«나흘 휴가»«나흘을 쉬어요» 在位）、下周预告框均完整。 |
| p8-valutazione | 无溢出/重叠/压字/压框线。练习 A–H 与 RISPOSTE 附录（三栏）均完整，最小字号区可读；附录 117/118/119 韩语讲解在位（D5 修好）；模范答案（91 词）与 Vermeer 照片+图注完整。 |

几何审计工具结果与目检一致：occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL。

## 八、TO-FILL 登记（原样保留，7 处印刷标记，与 round1 一致）

| # | 位置 | 内容 |
|---|---|---|
| T1 | P1 IL GIRONE 框（标题 + 正文，2 处） | Euro 2028 抽签分组 |
| T2 | P4 正文段 + classifica 注脚（2 处） | Serie A 13ª giornata 周一两场 |
| T3 | P4 正文段（1 处） | Coppa Italia 16 强三场赛果 |
| T4 | P3 TORINO FILM FESTIVAL 段（1 处） | 第 44 届获奖名单 |
| T5 | P5 正文段（1 处） | «Sarà Sanremo» 优胜者 + 23 位 Big |

.text.md 内 `TO-FILL` 出现 7 次；print 文字层 P1 2 处、P3 1 处、P4 3 处、P5 1 处，共 7 处。无一处被填数。P7 读者来信为已披露的编辑示例，非 TO-FILL。

### 观察项（不计为问题，沿用 round1 O1–O5，未动）

- O1：P7 «FRASI DELLA SETTIMANA　이번 주의 명문장（이번 호 기사에서 그대로 인용）»——韩语中使用全角 CJK 括号 （），与其他韩语行文的半角括号风格不一致。
- O2：P3 «la Prima Diffusa … porta l'opera in circa 40 luoghi di Milano»——来源称 «oltre 30 istituzioni»；«circa» 为软化表述，未证伪，不计问题。
- O3：P1 目录 «Pag. 5 Sarà Sanremo: i sei finalisti» 与 P5 实际标题 «Sarà Sanremo: sei voci, un posto» 措辞不同（目录为意译），其余 6 条目录标题与版内标题一致。
- O4：P6 正文与 Q90 «circa 6.558 emendamenti»——外部来源为 6,559 件，有 «circa» 兜底且选项 B/C 远离，不计问题。
- O5：P5 中部留白较大（正文短、练习区靠下），属版式密度问题，无溢出/重叠。
- O6：已更新——本版 KIT 已把核心指纹更新为 build 14（print `b9bfeab4…` 12,066,158 B；核验：KIT 内 build 14 两处、指纹与大小在位；仅余的「build 11」字样是第 13 行注明旧指纹已过期的说明文本本身）。

## 九、事实核实摘要（本轮独立核实 + round1 新鲜核实复用说明）

- **UEFA 赛季排名（D1，本轮独立新鲜核实）**：见 §二 D1。uefa.com EPS 官方表快照 + 多家同表转载，意大利第 6（9.214）确认。
- **其余事实**：本轮重渲染只改动 D1–D5 的 6 处文本（D1 重渲染、D2–D5 共 8 处韩语字串），其余内容与 round1 核实过的版本逐字相同；round1 于 2026-12-04 新鲜核实的事实（Euro 2028 抽签、Serie A 13ª/12ª giornata 与积分榜、欧冠 MD5、Scala《Otello》、Gubbio 18.20、Sanremo、manovra、BookCity、Santa Lucia、圣诞市场、学校停课、15ª giornata、Torino FF、Coppa Italia、电影上映日）均未改动，本轮逐项对照正文复核无变化，不再重复引源。本轮另独立验过：Q150 91 词、全部日期星期（§五）、Nota 词（§六）、FRASI 引文逐字性（§六）。
- **本版体育宇宙说明**：P4/P6 的 Serie A 与欧冠赛果属本报自洽的赛季设定（P1 日历 «GIO 10 — Coppe europee: Juventus, Milan e Atalanta in campo» 与 P6 «giovedì 10 dicembre tocca a Europa League e Conference League» 内外一致），不按现实 2026–27 欧战参赛队逐队比对；round1 亦按此口径处理。
- **红线扫描**：全版无国际政治（manovra 为意大利国内政治，允许；Euro 2028 / Scala / Sanremo / 体育 / 文化均非政治）。无凭空填数。
- **未独立核实 / 未核查**：同 round1（教宗 12-08 16:00 传统时刻；DPB 送交日期；Gubbio 树 750 m / 线缆长度 / 吉尼斯年份等未另查项；Verdi 生卒、Manzoni / Hayez、Vermeer 画作等常识项）。

## 十、意大利语正文核查

意大利语核心正文逐页精读：拼写、重音、性数配合、变位、标点均干净，未发现意大利语缺陷。内部交叉一致：P1 数字（54 / 12 / 35 / 3–0）与 P4 / P6 一致；P4 classifica 与 P6 柱状图一致（同为「8 场后」口径）；P7 «FRASI DELLA SETTIMANA» 引文与本期正文逐字一致（§六）；P8 C 部分 Luca / Anna 短文与 P1–P5 事实一致；P1 目录 7 条的页码与级别正确；P1 «LA SETTIMANA» 日历与各版事实一致（Scala 12-07、Immacolata 12-08、manovra 12-09、Sanremo 12-11、德比 12-13）。

---

*校对员注：本轮为 fix1 重渲染后的完整独立全量校对，round1 的 6 项问题已全部在成品中复核落地；除上述观察项 O1–O5（round1 原样保留、未动）外无任何新发现。*
