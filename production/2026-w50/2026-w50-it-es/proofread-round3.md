# W50 it-es 校对报告 — Round 3（2026-12-05）

- 版次：`2026-w50-it-es`（意大利语正文 + 西班牙语讲解），刊期 2026-12-07–2026-12-13，VOL.7
- 校对员：独立全量校对（SOP §8），本轮为 round3
- 结论：**定稿（FINALIZED）——本轮 0 问题**
- 文件名说明：任务 brief 写的是 `proofread-round2.md`，但该文件盘上已存在（上一轮 round2 的报告）；按实际轮次，本报告为 `proofread-round3.md`。

## 1. 三产物 SHA 核对（与任务 brief 逐项一致）

| 产物 | 大小 | SHA-256（前 16 位） | 核对 |
|---|---|---|---|
| print `La-Lucerna-VOL7-it-es.pdf` | 12,073,285 B | `93cfcb3b5e73b20d…` | ✓ 与 brief 一致 |
| web `La-Lucerna-VOL7-it-es-web.pdf` | 1,073,907 B | `10f4acb203461ca2…` | ✓ 与 brief 一致 |
| text `2026-w50-it-es.text.md` | 45,291 B | `792d59d689c9f40e…` | ✓ 与 brief 一致 |

（web PDF 的 SHA 不可复现，未用 SHA 比对 web PDF；以文字层与对象比对为准，见 §2。）

## 2. 门禁（本轮独立重跑，全绿）

| 门禁 | 结果 |
|---|---|
| freeze baseline | 8/8 SVG 与核心逐字节一致（core-it build 16；各页哈希与 fix910 快照一致） |
| p8 extract / compare | 150/150 题抽出；CLEAN，missing=[]，extra=0，keydiff=[150]（Q150 开放写作题，仅信息性） |
| occlusion（几何遮挡） | 0 flags（与核心一致） |
| boxtitle | 0 DEFECT（24 标题 / 207 正文行） |
| spill | 0 SPILL（29 框 / 64 候选 / 64 OBSERVE） |
| print/web 文字层 | 逐页逐字节相同（pdftotext 各 46,023 B） |
| P8 最小字号 | print 与 web 均为 9.75pt（SOP §1.1 下限） |
| adjudicate（核心对照） | **PASS** |
| text.md 答案 | distinct 150，missing=[] |
| CJK 字符 | 86 个，全为 U+3000 |
| 红线词 | Ucraina / Russia / Putin / guerra / SOP / KIT 均为 ×0 |
| 模型文（Q150） | 独立重数 91 词，符合 80–100 |

门禁日志：`hidden_files/w50/scratch-it-es-en-fr-round/es/`（`gates-es-run.log` 等）。

## 3. fix1 改动点跨层复核（Q45 / Q134）

fix1 把 Q45、Q134 答案键由西班牙语改回意大利语原文。本轮逐层复核：

| 改动点 | 源码 | .text.md | P8 卡面答案附录 |
|---|---|---|---|
| Q45 | `content34.py:105` — `Santa Lucia è domenica 13 dicembre.` | 答案 45 为意大利语句 ✓ | P8 附录 45. `Santa Lucia è domenica 13 dicembre.` ✓ |
| Q134 | `content8.py:62` — `Il sorteggio è a Belfast.` | 答案 134 为意大利语句 ✓ | P8 附录 134. `Il sorteggio è a Belfast.` ✓ |

合法西班牙语 note 保留（非缺陷）：`content34.py:70` Q32 note `Santa Lucía es el domingo 13 de diciembre`；`content12.py:59` Q5 note `El sorteo es en Belfast`。两者均为答案附录中的讲解 note，正文键仍为意大利语。

附注：round2 报告曾把 Q45/Q134 的键差异定性为“keydiff informational”，该定性是误判；fix1 已纠正，本轮确认纠正无误。

## 4. 150 题全数核对（.text.md 全文 1–1323 行通读）

- 题号 1–150 全部在位，无缺号、无重号；答案附录 distinct 150。
- 键逐题重推，全部一致。抽查重推示例：Q25–28 c/a/d/b；Q52–55 d/a/c/b；Q141–144 b/d/c/a；Q85 35−33=2；Q86 33+32=65；Q79 `durerà` 5 天；Q15=14（见 §5）；Q19 `accendiamo`；Q17 `apre`；Q104 B `vedrò`；Q108 B `vinca`；Q112 B `resterei`；Q125 B；Q132 A。
- Q150 模型文独立重数 91 词（80–100 范围内）；P8 卡面模型文框完整，附录 note 完整，页脚留白正常（P8-keys FLOW OVERFLOW 警告属良性，前几轮已判定；本轮卡面目检再次确认无溢出）。

## 5. 事实核实

### Q15 = 14（Molise 争议已裁定，本轮再验）
- Molise DGR n. 124 del 28-04-2026（一手来源，deliberation PDF）将 `7 DICEMBRE 2026 – LUNEDI' DISPOSIZIONE REGIONALE` 列为地区性停课。
- edunews24.it 列出停课 14 个（12 大区含 Molise + Trento + Bolzano），开放 7 个（Lombardia、Lazio、Emilia-Romagna、Toscana、Marche、Sardegna、Basilicata）——与正文开放名单逐字一致。
- 全版 `Molise` ×0（开放名单中无 Molise）；Q15 语境 `13` 零残留；答案键 14。
- 结论：Q15=14 正确；早先 F3 的“13”判定是误读（MIM 汇总表遗漏了 Molise）。

### 日期/星期（独立 sweep，Europe/Rome）
2026-12-06 周日、07 周一、08 周二、09 周三、10 周四、11 周五、12 周六、13 周日；2026-11-29 周日、11-30 周一、12-01 周二、12-02 周三、12-03 周四、12-04 周五；2026-12-16 周三、12-18 周五、12-30 周三、12-31 周四；2027-01-07 周四、01-08 周五、01-10 周日；2026-10-15 周四、10-28 周三、12-23 周三；1976-12-07 周二；2027-11-22 周一、11-28 周日。——与正文全部星期表述一致。

### 其他事实点
- UEFA 排名：`6ª con 9,214` ×1，`7ª` ×0。
- Gubbio 亮灯：`18.20` ×3，`17.30` ×0。
- TO-FILL 占位：7 处（.text.md 行 43/45、309、401、407、431、535）——预期占位，非缺陷（见 §7）。

## 6. 卡面目检（8/8 逐张看过）

| 页 | 卡面 | 目检 |
|---|---|---|
| P1 | p1-prima.png | 干净 |
| P2 | p2-vita.png | 干净 |
| P3 | p3-cultura.png | 干净 |
| P4 | p4-sport.png | 干净（B 组引导语 `Relaciona las palabras` 短，无重叠） |
| P5 | p5-giovani.png | 干净 |
| P6 | p6-approfondimento.png | 干净 |
| P7 | p7-lingua.png | 干净 |
| P8 | p8-valutazione.png | 干净；答案附录完整，Q150 模型文框完整 |

无溢出、无遮挡、无错字。KIT 与 SYNC-LOG 与当前产物一致（KIT 含当前 print 12,073,285 B；SYNC-LOG 记当前 text SHA `792d59d6…`）。

## 7. TO-FILL 登记（预期占位，非缺陷）

| 行 | 内容 |
|---|---|
| 43 / 45 | Euro 2028 抽签分组（12 月 6 日 18:00 Belfast 抽签后填） |
| 309 | Torino Film Festival 三竞赛获奖者 |
| 401 | 13ª giornata 周一两场赛果（Lecce–Atalanta、Cagliari–Milan） |
| 407 | Coppa Italia R16 三场赛果 |
| 431 | 13ª giornata 积分榜注脚（Milan 周一比赛） |
| 535 | Sarà Sanremo 获胜者 + 23 Big |

以上 7 处为待填数，另行填轮处理，不属本轮校对问题。

## 8. 问题清单

**无。本轮 0 问题，定稿。**
