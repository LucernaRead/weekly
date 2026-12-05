# 校对报告 — Lucerna Weekly 2026-W50 it-ko（第 1 轮，独立校对）

- **版**：it-ko（目标语意大利语，读者母语韩语），刊期 2026-12-07–2026-12-13，VOL.7
- **校对对象**：`production/2026-w50/2026-w50-it-ko/` —— 8 张渲染卡 `cards/p1-prima.png` … `cards/p8-valutazione.png`、print PDF `La-Lucerna-VOL7-it-ko.pdf`、web PDF `La-Lucerna-VOL7-it-ko-web.pdf`、8 页 SVG `svg/`、提取文本 `2026-w50-it-ko.text.md`（渲染 2026-12-01 17:06）
- **核心对照**：`production/2026-w50/core-it/`（build 13，round6 未定稿；本版 KIT 所引核心指纹为 build 11，见 §7 备注）
- **校对员**：独立校对员（与构建者、协调员及核心各轮校对员均无关；只认渲染成品，持怀疑视角；不采信任何旧结论）
- **依据**：`SOP.md` 全文（§8 校对闭环、§1.1 视觉规范、§5 题量）+ 本版 KIT `WEEKLY-KIT.md`（仅作线索，全部结论自行核验）+ 协调员 brief
- **校对日期**：2026-12-04（主轮）– 2026-12-05（UEFA 裁定修正后复核）
- **纪律**：未改任何生产文件，未渲染，未跑 lint，未做 git 操作，未碰其他版/其他周；只写本文件

## 结论：未定稿（6 项问题，其中 1 项重大事实错误 + 2 组韩语错字 + 1 处误译 + 1 处讲解缺失 + 1 项门禁未过）

按 SOP §8，一轮全量校对发现任何问题即未定稿，须修后重渲染、再做完整一轮全量校对。

## 裁定修正记录（必读）

协调员 2026-12-05 01:50 UTC 通知：任务书原裁定「7ª 正确」**撤销**，最终裁定 **6ª 正确、7ª 错误**。决定性证据为 UEFA 官网 `uefa.com`「Association club coefficients – 2026/27 season (EPS)」官方表：英格兰 10.500、葡萄牙 9.900、比利时 9.600、德国 9.571、土耳其 9.500、**意大利 9.214 第 6**、西班牙 9.125；同页五年表西班牙 87.743 与 9.125 自洽。「第 7」表（英格兰 10.708、西班牙 9.281）是实时追踪器预先计入了尚未正式授予的奖励分；另有不含奖励分的第三种表（意大利 8.357）也排第 7。报纸「ranking stagionale」应取 UEFA 官方表。内证：框标题 «L'Italia insegue il quinto posto» 只有第 6 名才成立。

本轮核查独立证实了该修正（见 D1）：我用算术验过两表——「第 7」表英格兰/西班牙/比利时三国的赛季分（10.708×9、9.281×8、9.725×5）均不是 0.5 分的整数倍，在无分数奖励分的赛季系数体系里不可能成立；而官方表（10.500×9=94.5、9.125×8=73.0、9.600×5=48.0）全部自洽；uefa.com 搜索快照亦直接印出官方表（英格兰 94.500 / 10.500、葡萄牙 49.500 / 9.900、比利时 48.000 / 9.600、德国 67.000 / 9.571、土耳其 47.500 / 9.500；五年表英格兰 109.019、意大利 93.446、西班牙 87.743）。核心 round6（build 13）的 U1 裁定与此一致（意大利第 6）。

Gubbio 18.20 的核查不变（18.20 正确，见 §6）。

---

## 一、问题清单（逐项带证据）

### D1（重大 · 事实错误）— P6 «IL RANKING UEFA» 框印的是 7ª，应为 6ª；且源码与成品不一致

- **纸面现状**（成品三处一致）：P6 框内 «Nel ranking stagionale l'Italia è **7ª** con 9,214 punti.»——`svg/p6-approfondimento.svg`（全版唯一 1 处 `7ª`）、`.text.md` 第 717 行、print/web 两 PDF 文字层、卡片 `cards/p6-approfondimento.png` 目检均同。
- **正确应为 6ª**：UEFA 官网 EPS 官方表（上引）意大利 9.214 排第 6，西班牙 9.125 第 7；框标题 «L'Italia insegue il quinto posto» 也只有第 6 名才成立（第 7 名先追第 6）。
- **源码与成品不一致本身即是问题**：本版源码 `content56.py:184` 现为 «Nel ranking stagionale l'Italia è **6ª** con 9,214 punti.»（正确），但 12-01 渲染的成品仍印 7ª——即源码在渲染后已被修正，成品是过期渲染。修法是**重渲染，不改源码**。
- **波及面**：`ranking` 一词全版只出现在 P6 框内（.text.md 第 713、717 行），无任何练习题的题干或答案键依赖该名次（Q83–88 考的是 P6 积分柱状图，与排名无关）；故只需重渲染，无需改答案键。
- **严重度**：重大。P6 是 B2 深读版的核心事实框，名次错误直接误导读者。

### D2（韩语错字，系统性，3 处）— 나흐 → 나흘

- P2 해설（fare il ponte 一节）：«…하루 휴가를 내서 **나흐을** 쉬는 것»——`svg/p2-vita.svg` 内 1 处，卡片目检可见。
- P7 FRASI DELLA SETTIMANA：«토요일부터 화요일까지 **나흐** 휴가»；«하루 휴가를 내서 **나흐을** 쉬어요»——`svg/p7-lingua.svg` 内 2 处，卡片目检可见。
- 正确形为 **나흘**（四天）。나흐 不是韩语词。3 处同源，须一并改。

### D3（韩语错字，2 处）— 젖은 → 젊은

- P5 版头：«GIOVANI　**젖은이**»——应为 **젊은이**（年轻人）；젖은 意为「湿的」。`svg/p5-giovani.svg` 内 1 处，卡片目检可见（版头大字）。
- P5 E TU 框：«어떤 **젖은** 가수가 가장 좋아요?»——应为 «어떤 **젊은** 가수가…»。`svg/p5-giovani.svg` 内 1 处，卡片目检可见。
- 2 处同源，须一并改。

### D4（误译）— P1 masthead 副标韩语译文

- 纸面：«OGNI SETTIMANA IN ITALIANO　매주　**이탈리아인이 읽는 이탈리아어**»（`svg/p1-prima.svg`，跨文本节点，plain grep 曾漏检；卡片目检确认）。
- 问题：「in italiano」（用意大利语）被译成「意大利人读的意大利语」，改变了原意。正确韩语如 «매주 이탈리아어로»。
- 来源：本版 `content12.py:15`。

### D5（讲解层缺失）— P8 答案 117、118、119 只有意大利语，无韩语讲解

- 纸面（`svg/p8-valutazione.svg` + 卡片目检 + .text.md）：
  - «117. A — Il mercatino del Duomo apre il 1º dicembre»
  - «118. B — La finale di Sanremo Giovani è l'11 dicembre»
  - «119. A — Gli emendamenti alla manovra sono circa 6.558»
- 其余 147 条答案均有韩语讲解（如 116 «코모-유벤투스는 3-0으로 끝나요»、120 «성모 무염시태는 12월 8일이에요»），唯此 3 条是纯意大利语，与邻条明显不一致。读者须全母语讲解（SOP §3），此为讲解层缺口。

### D6（门禁未过 · 核心侧状态，非本版内容缺陷）— freeze.py baseline 7/8

- 重跑结果：8 页中仅 P2 与 shipped 核心 SVG 不一致，差异恰为 6 个字符、3 处：成品核心 SVG 印 `17.30`，按当前核心源码重渲染得 `18.20`（正文段、LO SAPEVI 框、GUBBIO 宽框标题三处）。
- 原因已查实：核心 `content12.py` 第 171、190、213 行现已是 18.20，而 shipped 核心 SVG 与核心 `.text.md`（第 207、257、267 行）仍为 17.30——即核心源码在 shipped 渲染之后被修正过，核心成品是过期渲染，核心处于未定稿的修复中途。
- 对本版的影响：**无**。本版三处均印 18.20（正确，见 §6），与已修正的核心源码一致；freeze 差异的来源是核心侧过期成品，不是本版内容。本项记为门禁结果如实报告，不计为本版内容问题，但按任务书门禁口径 baseline 未达 8/8。

### 观察项（不计为问题，修不修由修复员定）

- O1：P7 «FRASI DELLA SETTIMANA　이번 주의 명문장（이번 호 기사에서 그대로 인용）»——韩语中使用全角 CJK 括号 （），与其他韩语行文的半角括号风格不一致。
- O2：P3 «la Prima Diffusa … porta l'opera in circa 40 luoghi di Milano»——来源称 «oltre 30 istituzioni»（luxury.it / Il Giorno）；«circa» 为软化表述，未证伪，不计问题。
- O3：P1 目录 «Pag. 5 Sarà Sanremo: i sei finalisti» 与 P5 实际标题 «Sarà Sanremo: sei voci, un posto» 措辞不同（目录为意译），其余 6 条目录标题与版内标题一致。
- O4：P6 正文与 Q90 «circa 6.558 emendamenti»——外部来源为 6,559 件（doppiominimo），有 «circa» 兜底且选项 B/C 远离，不计问题。
- O5：P5 中部留白较大（正文短、练习区靠下），属版式密度问题，无溢出/重叠。
- O6：本版 KIT 称核心「已定稿，build 11」——与事实不符：盘上核心为 build 13 且 round6 未定稿；KIT 所引核心指纹（print `5b7787f4…2602` 12,066,157 B）是 build 11 的，盘上 build 13 print PDF 为 12,066,160 B、sha256 `40b3c785…`。KIT 文档过期，不影响本版内容。

---

## 二、门禁逐项结果

| # | 门禁 | 结果 | 证据 / 说明 |
|---|---|---|---|
| G1 | freeze.py baseline 8/8 | **7/8，未过** | 仅 P2 差 6 字符（3× 17.30→18.20）；原因见 D6，核心侧过期成品。日志：`scratch-it-ko-round1/freeze-baseline/` |
| G2 | p8.py extract 150/150 | **通过** | `p8-extract-ko.json`，150/150 noted |
| G3 | p8.py compare vs 核心 CLEAN | **通过** | `p8-compare-ko.json`，missing=[]，extra=0，keydiff=[150] 仅 Q150 答案指向模范答案（信息性） |
| G4 | occlusion_audit.py 0 flags | **通过** | `occlusion-ko.json`；本版 0、核心 0、NEW vs 核心 0；自测 6 类 planted 缺陷均触发、干净对照静默 |
| G5 | boxtitle_check.py 0 DEFECT | **通过** | `boxtitle-ko/`，32 标题，310 正文行，0 OBSERVE，0 marginal |
| G6 | spill_sweep.py 0 SPILL | **通过** | `spill-ko/`，29 框，131 候选，131 OBSERVE，0 SPILL |
| G7 | print/web 文字层逐页一致 | **通过** | pdftotext 逐页比对，8 页逐字节相同：p1 4992、p2 5119、p3 4909、p4 4630、p5 4113、p6 4967、p7 4966、p8 13599 B；合计 47,295 B（与 KIT 一致）；两 PDF 均为 8 页。`txt-print/`、`txt-web/` |
| G8 | P8 最小字号 ≥ 9.75pt | **通过** | PyMuPDF 实测 print 与 web 均为 **9.75pt**（恰为 §1.1 下限，与核心相同） |
| G9 | .text.md 答案附录 150 distinct | **通过** | 附录（`RISPOSTE　정답` 起）编号行 150 条，distinct 150，missing=[]，extra=[]；全文 `^\d+\. ` 共 300 行（题干+附录），distinct 1–150 |
| G10 | freeze.py diff 核心 vs 本版 | 通过（有说明） | 新增 CJK 2949 字符（与 KIT 完全一致）；新增拉丁字符串 240（KIT 称 237，+3 恰为三处 18.20 片段——因 shipped 核心 SVG 仍为 17.30 而被计为「新增」）。Unexpected-Latin 清单全部是韩语讲解中引用的意大利词、VOL.7 版式用语与语法标签，无新增意大利语目标语正文句。`freeze-diff-ko.json` |

Python 一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`；scratch 在 `production/2026-w50/2026-w50-it-ko/scratch-it-ko-round1/`（TMPDIR 指向其下，未用 /tmp）。

## 三、三产物 SHA-256 与大小（自测，与 KIT 宣称逐项一致）

| 产物 | 大小 | SHA-256（前 8 位） | SHA-256 全值 |
|---|---|---|---|
| print PDF `La-Lucerna-VOL7-it-ko.pdf` | 13,288,879 B，8 页 | `62ee2c9c` | `62ee2c9c52106425f834f86eb9a8154e3ed42505e1794ff8d2c13ff6881db468` |
| web PDF `La-Lucerna-VOL7-it-ko-web.pdf` | 1,272,043 B，8 页 | `d09ff5e8` | `d09ff5e855886ae664aa0af0c207caea9fc5ac71011a19f1e593ae967507d4ab` |
| 文本 `2026-w50-it-ko.text.md` | 46,478 B，1329 行 | `c6eb47fc` | `c6eb47fc486b0f13b1aac2146a9760f44117db77d0a2d1d5da713ec0d0a6d3fc` |

核心对照指纹（KIT 所引 build 11，未另行重验）：print `5b7787f4…2602` 12,066,157 B；web `bde9d824…3d3c8` 1,066,914 B；文本 `199bf83e…4de7` 43,671 B。盘上核心 build 13 实测：print 12,066,160 B sha256 `40b3c785…`；web 1,066,909 B sha256 `a268a620…`；文本 43,671 B sha256 `e178e712…`（见 O6）。

## 四、150 题逐题重推核对

- 150 题全部按题干/正文/图表重新推导，与 P8 RISPOSTE 附录逐项比对，**全部一致**；无编号空缺、重复；页分布与 KIT 宣称一致（{1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，合计 150）。
- 抽查算术：Q85 35−33=2 ✓；Q86 33+32=65 ✓。
- 语法键抽查：Q40 ha aperto、Q41 è andata、Q42 portava（imperfetto，习惯性）、Q43 si è chiusa；Q56 più / Q57 meno / Q58 più bella / Q59 meglio；Q93–96 cambi / voti / trovi / decida；Q101–103 giocherà / vedremo / vincerà；Q105–107 porti / vinca / sia；Q109–111 cambierebbero / leggeremmo / avessi；Q137 il sorteggio、Q138 le ferie、Q139 Domenica、Q140 avessi——均与题干一致。
- 配对题：Q25–28、Q52–55、Q141–144 选项与答案集一致。
- Q150 模范答案逐词数 = **91 词**，与宣称一致。
- 唯一例外：D1 的排名错误不波及任何题键（见 D1 波及面）。

## 五、日期星期核对表（TZ='Europe/Rome'，`date -d` 实测）

| 日期 | 星期 | 版内表述 | 核对 |
|---|---|---|---|
| 2026-11-22 | 星期日 | BookCity 闭幕周日（11-22–28 下届） | ✓ |
| 2026-11-23 | 星期一 | 12ª giornata 周一收官（Monza–Fiorentina） | ✓ |
| 2026-11-27 | 星期五 | 赛季表赛后（UEFA）、Bolzano 开市 | ✓ |
| 2026-11-29 | 星期日 | BookCity 闭幕；13ª giornata 周末 | ✓ |
| 2026-11-30 | 星期一 | 周一补赛 Lecce–Atalanta、Cagliari–Milan | ✓ |
| 2026-12-01 | 星期二 | 12月1日周二（Duomo 开市、Coppa Inter–Genoa） | ✓ |
| 2026-12-02 | 星期三 | Torino FF 闭幕周三 | ✓ |
| 2026-12-03 | 星期四 | manovra 委员会投票周四 | ✓ |
| 2026-12-04 | 星期五 | Scala Under-30 预演周五 | ✓ |
| 2026-12-06 | 星期日 | Euro 2028 抽签周日 18:00 | ✓ |
| 2026-12-07 | 星期一 | 刊期首日周一；Scala Prima；Sant'Ambrogio；Gubbio 点灯 | ✓ |
| 2026-12-08 | 星期二 | Immacolata 周二；教宗西班牙广场 16:00 | ✓ |
| 2026-12-09 | 星期三 | manovra 复会周三；«I Swear» 上映周三 | ✓ |
| 2026-12-10 | 星期四 | 修正案截止周四 | ✓ |
| 2026-12-11 | 星期五 | «Sarà Sanremo» 周五 21:30 | ✓ |
| 2026-12-12 | 星期六 | Serie A 周六场 | ✓ |
| 2026-12-13 | 星期日 | 德比周日 12:30；Santa Lucia 周日 | ✓ |
| 2026-12-14 | 星期一 | 15ª giornata 周一场 | ✓ |
| 2026-12-16 | 星期三 | 委员会收官 12月16日周三；«Avengers»«Dune» 上映 | ✓ |
| 2026-12-18 | 星期五 | Aula 12月18日周五 | ✓ |
| 2026-12-23 | 星期三 | 圣诞假期多地 12月23日起 | ✓ |
| 2026-12-30 | 星期三 | 最终批准预期 12月30–31日 | ✓ |
| 2027-01-07 | 星期四 | 返校 2027年1月7日周四 | ✓ |
| 2027-02-16 | 星期二 | Sanremo 2027 首夜周二 | ✓ |
| 2027-02-20 | 星期六 | Sanremo 2027 决赛周六 | ✓ |
| 1976-12-07 | 星期二 | 1976 年首次电视直播 Prima（Otello） | ✓（星期核对；年份事实见 §6） |

版内所有星期表述均与上表一致，无星期错误。

## 六、8 卡目检记录（逐张看过，1950×2700）

| 卡 | 目检结果 |
|---|---|
| p1-prima | 无溢出/重叠/压字/压框线。版头、标题栏、左中右三栏、照片+图注、底部 quiz（Q7–10）均完整。问题内容：D4 masthead 韩语误译肉眼可见（«매주 이탈리아인이 읽는 이탈리아어»）。 |
| p2-vita | 无溢出/重叠/压字/压框线。GUBBIO 宽框标题 «Lunedì 7 dicembre, ore 18.20» 正确；LO SAPEVI 框 «7 dicembre, ore 18.20» 正确。问题内容：D2 해설 «나흐을» 肉眼可见。 |
| p3-cultura | 无溢出/重叠/压字/压框线。Verdi 照片+图注、IL PROGRAMMA / E TU 框、练习 A–D 均完整。 |
| p4-sport | 无溢出/重叠/压字/压框线。LA CLASSIFICA 框（7 行+注脚）与 15ª giornata 赛程表完整，练习 A–D 均完整。 |
| p5-giovani | 无几何缺陷（无溢出/重叠/压字/压框线）；中部留白较大（见 O5）。问题内容：D3 版头 «GIOVANI　젖은이» 与 E TU 框 «젖은 가수» 肉眼可见。 |
| p6-approfondimento | 无溢出/重叠/压字/压框线。积分柱状图与 IL RANKING UEFA 框完整。问题内容：D1 «l'Italia è 7ª con 9,214 punti» 肉眼可见；框标题 «L'Italia insegue il quinto posto» 与之自相矛盾（第 7 名不追第 5 名）。 |
| p7-lingua | 无溢出/重叠/压字/压框线。语法三栏、ERRORI TIPICI、LA PAROLA、LETTERE、FRASI DELLA SETTIMANA、下周预告框均完整。问题内容：D2 «나흐 휴가»«나흐을 쉬어요» 肉眼可见；O1 全角括号可见。 |
| p8-valutazione | 无溢出/重叠/压字/压框线。练习 A–H 与 RISPOSTE 附录（三栏）均完整，最小字号区可读。问题内容：D5 答案 117/118/119 纯意大利语、与邻条韩语讲解形成肉眼可见反差。 |

几何审计工具结果与目检一致：occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL。

## 七、TO-FILL 登记（只登记，不填数；共 5 项 / 7 处印刷标记）

| # | 位置 | 内容 | 填数时点（外部事实，本轮已核实，供填数轮参考，不属本轮结论） |
|---|---|---|---|
| T1 | P1 IL GIRONE 框 + 正文段 | Euro 2028 抽签分组 | 抽签 2026-12-06 周日 18:00 贝尔法斯特（已核实：54 队、12 组、意大利第一档） |
| T2 | P4 正文段 + classifica 注脚 | Serie A 13ª giornata 周一两场 | Lecce–Atalanta 18:30、Cagliari–Milan 20:45（11-30 周一；已核实赛果 Lecce–Atalanta 1-2、Cagliari–Milan 0-1） |
| T3 | P4 正文段 | Coppa Italia 16 强三场赛果 | Inter–Genoa 12-01、Como–Cremonese 12-02、Juventus–Sassuolo 12-03（已核实赛果 1-0、0-2、2-1；单场定胜负，平局直接点球） |
| T4 | P3 TORINO FILM FESTIVAL 段 | 第 44 届获奖名单 | 11-24–12-02，获奖 12-02 公布（最佳影片 «L'Espèce Explosive»，Sarah Arnold） |
| T5 | P5 正文段 | «Sarà Sanremo» 优胜者 + 23 位 Big | 2026-12-11 周五晚 Rai 1（已核实六位决赛选手及曲目、24 位 Campione 构成） |

.text.md 内 `TO-FILL` 出现 7 次，与 KIT §7 一致。P7 读者来信为已披露的编辑示例，非 TO-FILL。

## 八、事实核实摘要（2026-12-04 新鲜核实，不用旧结论；来源见括号）

- **Euro 2028 抽签**：2026-12-06 周日 18:00 CET，贝尔法斯特国际会议中心；54 队、12 组（6 组 4 队、6 组 5 队）；意大利第一档；第一档 12 队与纸面完全一致（英格兰、葡萄牙、法国、德国、西班牙、比利时、荷兰、挪威、希腊、意大利、丹麦、克罗地亚）；12 组头名 + 8 个成绩最好第二名出线；预选赛 2027-03–11；决赛圈 2028-06-09–07-09（卡迪夫揭幕、温布利决赛）。（uefa.com、figc.it、football-italia.net）
- **UEFA 赛季排名**：见 D1 与裁定修正记录。官方表意大利第 6（9.214），西班牙第 7（9.125）。（uefa.com EPS 官方表；另见核心 round6 U1）
- **Serie A 13ª giornata**：8 场已赛赛果与纸面一致（Venezia–Bologna 0-0、Frosinone–Parma 3-0、Torino–Lazio 1-2、Inter–Genoa 4-0、Udinese–Fiorentina 1-0、Sassuolo–Napoli 0-0、Roma–Monza 4-0、Como–Juventus 3-0；周一 Lecce–Atalanta 1-2、Cagliari–Milan 0-1）；积分榜 Lazio 35、Roma 33、Inter 32、Milan 30、Como 29、Frosinone 23、Juventus 21。纸面 P4/P6 的 Milan 27 分、Como 第 4 均明确标注 «Dopo 8 partite della 13ª giornata» 且 Milan 周一比赛标 TO-FILL，内部自洽，**不是**问题。（legaseriea.it、acmonza.com）
- **Serie A 12ª giornata**：Monza–Fiorentina 3-0（11-23 周一；Varela 45' 点球 + 51'、Robinson 59'；Monza 10 分、Fiorentina 9 分）✓。
- **欧冠 MD5**：Como–AEK 1-0、Man City–Napoli 2-2、Inter–Stuttgart 2-0、PSG–Roma 2-2；排名 Como 第 3（12 分）、Inter 第 12（9 分）、Roma 第 25（5 分）、Napoli 第 28（4 分）✓。MD6 为 12-08–09。
- **Scala《Otello》**：2026-12-07 周一 18:00，2026/27 乐季开幕；Chung 音乐总监首演、Michieletto 首个 Prima；卡司 Jagde / Buratto / Salsi；Rai 1 17:45 起直播、Rai Radio 3；Prima Diffusa 11-30 起；Under-30 预演 12-04 周五；1976-12-07 首次电视直播 Prima 也是《Otello》（Kleiber / Zeffirelli）✓。（teatroallascala.org、luxury.it）注：CUB 工会 12-04 与 12-07 罢工号召见于 12-03 报道，在本版 12-01 渲染之后，未提及**不是**问题。
- **Gubbio 点灯 18.20（点名核查，正确）**：Comune di Gubbio 官方节目单 2026-11-27：16.45 起 Piazza Quaranta Martiri 仪式，17.50 第一次梵蒂冈连线，**18.20 第二次连线时点灯**；Bebe Vio Grandis 点灯，首次与圣彼得广场同步点灯；灯亮至 2027-01-10。17.30 是仪式开始时间，非点灯时刻。本版三处均印 18.20 ✓；核心 shipped 成品的 17.30 是过期渲染（见 D6）。
- **Sanremo**：«Sarà Sanremo» 2026-12-11 周五 21:30 Rai 1，Teatro del Casinò；六位决赛选手及曲目逐一核实（Florinda «Senza 'e te»、Petit «Sei tu»、Santamarea «Tutto questo mare dentro»、Lens «Che scemo»、Nausica e l'Inganno «Ancora»、Primogenito «Ho già le mie battaglie»）；无 televoto，由艺术总监 Stefano De Martino 主持的 Commissione Musicale 决定；当晚公布 23 位 Big；优胜者为第 24 位 Campione。TotoFestival 两周约 16,000 张 schedine；Emma Marrone 30.7%、Alfa 22.8%、Jalisse 22.5%（FantaSanremo 11-30 出口民调）。Sanremo 2027 为 2027-02-16–20，Teatro Ariston ✓（Wikipedia / eurovisionworld / eurovoix / sisal.it / Rai Pubblicità）。
- **Manovra**：DPB 2027 增长 +0.8%、赤字 3.4% GDP；部长会议 10-28 通过，约 €26bn、157 条；修正案 6,559 件已提、约 700 件 segnalati；委员会投票 12-03–04、12-09 复会、报告人/政府修正案截止 12-10、投票 12-12–13、委员会 12-16 前收官、Aula 12-18、最终批准预期 12-30–31；Irpef 33% 档上限 €50,000→€55,000、forfettario 至 €100,000、卫生基金 €146.3bn（+€3.4bn）✓。（参议院/众议院 dossier、confcommercio.it、doppiominimo.com、informazionefiscale.it）
- **BookCity**：第 15 届，11-29 周日闭幕于 Teatro Franco Parenti（Samantha Harvey、Paolo Giordano）；537 场 curati；下届 2027-11-22–28 ✓。
- **Santa Lucia（Siracusa）**：2026-12-13 周日；10:30 大教堂 pontificale、15:00 银像（Pietro Rizzo，1599）巡游；cuccìa、不食面包/意面；arancine 在巴勒莫/西西里；北方 12–13 夜送礼 ✓。
- **圣诞市场**：Bolzano 11-27 起、112 casette、Piazza Walther（11-26 17:00 开幕）；Trento 11-20、Aosta 11-21、Verona 11-20；米兰 Duomo 12-01；罗马 Navona 12-01 ✓。
- **学校停课**：12-07 周一 14 个实体停课（Abruzzo、Calabria、Campania、Friuli-Venezia Giulia、Liguria、Molise、Piemonte、Puglia、Sicilia、Umbria、Valle d'Aosta、Veneto、Trento 省 + Bolzano 12-05–08）= 14 ✓；开课 7 个（Emilia-Romagna、Lazio、Lombardia、Marche、Sardegna、Toscana、Basilicata）✓；圣诞假期多地 12-23 起、2027-01-07 周四返校 ✓。（tecnicadellascuola.it、gomamma.it）
- **Serie A 15ª giornata**：10 场时间与纸面逐一一致（Udinese–Frosinone 周五 20:45；Cagliari–Venezia 周六 15:00；Lecce–Sassuolo 18:00；Como–Bologna 20:45；Lazio–Roma 周日 12:30；Inter–Torino 15:00；Parma–Fiorentina 18:00；Napoli–Milan 20:45；Atalanta–Genoa 周一 18:30；Juventus–Monza 20:45）。14ª giornata 12-04–07 亦一致。
- **Torino Film Festival**：第 44 届，11-24–12-02；获奖 12-02 公布（见 T4）。
- **Coppa Italia 16 强**：赛程与纸面一致（见 T3）；赛果为 TO-FILL。
- **电影**：«I Swear – È più forte di me» 2026-12-09 周三意大利上映 ✓；«Avengers: Doomsday» 与 «Dune – Parte Tre» 均 2026-12-16 周三意大利上映 ✓（P7 预告正确）。
- **红线扫描**：全版无国际政治（manovra 为意大利国内政治，允许；Euro 2028 / Scala / Sanremo / 体育 / 文化均非政治）。无凭空填数。
- **未独立核实 / 未核查**：教宗 12-08 16:00 西班牙广场（长期传统，按所述采信）；DPB「10 月 15 日送交布鲁塞尔」（DPFP 10-02 审议；10-15 为欧盟 DBP 截止日，未见矛盾）；Gubbio 树 750 m / 底座 450 m / 8,500 m 线缆 / 1991 年起吉尼斯 / Alberaioli 自 1981 年（750 m、1991 年吉尼斯、1981 年起源见于搜索结果佐证；线缆长度未另查）；Verdi 1813–1901、Manzoni / Hayez、Vermeer 画作（常识，未重查）。

## 九、意大利语正文核查

意大利语核心正文逐页精读：拼写、性数配合、变位、标点均干净，未发现意大利语缺陷。文中核实例：«il sorteggio» 阳性、«le ferie» 阴性复数、«Martedì 1º dicembre»（12-01 为周二）、«Domenica 13 dicembre» Santa Lucia；练习与答案键中的 passato prossimo / imperfetto / futuro / congiuntivo / periodo ipotetico 形式全部正确。内部交叉一致：P1 数字（54 / 12 / 35 / 3–0）与 P4 / P6 一致；P4 classifica 与 P6 柱状图一致（同为「8 场后」口径）；P7 «FRASI DELLA SETTIMANA» 引文与本期正文逐字一致（抽查 P1 / P2 / P4 / P5 / P6）；P8 C 部分 Luca / Anna 短文与 P1–P5 事实一致；P1 目录 7 条的页码与级别正确。

## 十、修复指引（供修复员，不属结论）

1. D1：**只重渲染，不改源码**（`content56.py:184` 已是正确的 6ª）。
2. D2–D4：改韩语源码三处（나흐→나흘 ×3；젖은→젊은 ×2；masthead 译文），D5：补 117–119 三条韩语讲解。
3. D6 属核心侧：核心源码已是 18.20，核心 shipped 成品过期——核心须重渲染后另行定稿；本版不等待核心，先按本版修后重渲染。
4. 修后重渲染，须再做完整一轮全量校对（SOP §8）；TO-FILL 仍按原计划在填数轮填入。

---

*校对员注：本轮初稿曾按任务书原裁定将 P6 判为正确；2026-12-05 01:50 UTC 协调员裁定修正（6ª 正确）到达后，已按修正重写 D1 及相关结论，其余内容不变。核心 round6 的 U1 与修正后裁定一致。*
