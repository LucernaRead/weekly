# W50 it-en 校对报告 — Round 4（2026-12-05）

- 版次：`2026-w50-it-en`（意大利语正文 + 英语讲解），刊期 2026-12-07–2026-12-13，VOL.7
- 校对员：独立全量校对（SOP §8），本轮为 round4
- 结论：**定稿（FINALIZED）——本轮 0 内容问题；另有 1 项已核实属实的 divergence（西西里复课附加句）记录在案，见 §3，不阻定稿**
- 文件名说明：任务 brief 写的是 `proofread-round2.md`，但该文件盘上已存在（round2 的报告；另有 round1、round3）；按实际轮次，本报告为 `proofread-round4.md`。

## 1. 三产物 SHA 核对（与任务 brief 逐项一致）

| 产物 | 大小 | SHA-256（前 16 位） | 核对 |
|---|---|---|---|
| print `La-Lucerna-VOL7-it-en.pdf` | 12,072,460 B | `f1edbdd3228169d5…` | ✓ 与 brief 一致 |
| web `La-Lucerna-VOL7-it-en-web.pdf` | 1,073,078 B | `412108eb692eb814…` | ✓ 与 brief 一致 |
| text `2026-w50-it-en.text.md` | 44,508 B | `7187401ffbcee893…` | ✓ 与 brief 一致 |

（web PDF 的 SHA 不可复现，未用 SHA 比对 web PDF；以文字层与对象比对为准，见 §2。）

## 2. 门禁（本轮独立重跑；除 adjudicate 外全绿）

| 门禁 | 结果 |
|---|---|
| freeze baseline | 8/8 SVG 与核心逐字节一致（core-it build 16；各页哈希与 fix910 快照一致） |
| p8 extract / compare | 150/150 题抽出；CLEAN，missing=[]，extra=0，keydiff=[150]（Q150 开放写作题，仅信息性） |
| occlusion（几何遮挡） | 0 flags（与核心一致） |
| boxtitle | 0 DEFECT（24 标题 / 208 正文行） |
| spill | 0 SPILL（29 框 / 64 候选 / 64 OBSERVE） |
| print/web 文字层 | 逐页逐字节相同（pdftotext 各 45,154 B） |
| P8 最小字号 | print 与 web 均为 9.75pt（SOP §1.1 下限） |
| adjudicate（核心对照） | **FAIL `['content12.py']`** ——唯一差异为西西里复课附加句，见 §3 |
| text.md 答案 | distinct 150，missing=[] |
| CJK 字符 | 86 个，全为 U+3000 |
| 红线词 | Ucraina / Russia / Putin / guerra / SOP / KIT 均为 ×0 |
| 模型文（Q150） | 独立重数 91 词，符合 80–100 |

门禁日志：`hidden_files/w50/scratch-it-es-en-fr-round/en/`（`gates-en-run.log` 等）。

## 3. 开放项定性：西西里复课附加句（adjudicate FAIL 的唯一原因）

### 3.1 该句是什么
P2 正文段落（`content12.py:172`）末句：

> `Le vacanze di Natale cominciano il 23 dicembre nella maggior parte delle regioni; si rientra giovedì 7 gennaio 2027, tranne in Sicilia dove si rientra venerdì 8 gennaio.`

核心（core-it）同一位置只有前半句（`si rientra giovedì 7 gennaio 2027`），无附加句。adjudicate 的唯一差异即此附加句。

### 3.2 ① 该句事实是否正确——正确，已独立核实
- **西西里 2027 年 1 月 8 日（周五）复课，1 月 7 日（周四）不复课。** 多个独立公开来源一致：
  - orizzonteinsegnanti.it：引 Sicilia D.A. n. 1396 del 1/4/2026 及 rettifica n. 3119 del 3/8/2026，确认复课为 1 月 8 日；并指出 MIM 汇总表有误、遗漏了西西里的这一改动。
  - informazionescuola.it、maturando.it、filmora.wondershare.it（USR Sicilia 校历，2026 年 8 月更新）、alphabetcity.it 均确认 1 月 8 日复课。
- 星期核实（Europe/Rome，`date -d`）：2027-01-07 为周四，2027-01-08 为周五——与句中 `giovedì 7` / `venerdì 8` 一致。
- 反之，核心句 `si rientra giovedì 7 gennaio 2027` 的绝对表述对西西里不成立（与 it-ja / it-ru round2 观察到的 P2 返校句问题属同一事实）。

### 3.3 ② 是否构成缺陷——不构成
- 该句事实正确、语法正确、排版干净（P2 卡面目检：该句印刷清晰可读，无溢出、无遮挡）。
- 它比核心句**更准确**：核心句把“1 月 7 日复课”说成全国统一事实，对西西里是错的；附加句纠正了这一绝对表述。
- adjudicate FAIL 在此是**冻结一致性差异**（freeze-consistency divergence），不是内容发现：adjudicate 比对的是“本版与核心是否逐字一致”，它不知道核心句本身有误。
- 先例：it-en round3 是在 p8 keydiff [15,150] 的情况下定稿的，当时核心仍持有错误的 Q15 值——机械门禁的差异不等于内容缺陷。

### 3.4 ③ 建议后续——不要删句；经核心 fix 同步进 core-it
- **不建议删句恢复核心原文。** 删掉一句已核实属实的句子，只为让一道机械门禁变绿，是倒置：门禁服务于正确性，不是正确性服务于门禁。
- **建议（b）：在下一次核心 fix 窗口，把西西里附加句同步进 core-it**（`content12.py:172`），此后 adjudicate 即变绿。同步前，本 divergence 记录为协调员接受（coordinator-accepted），随本报告留档。
- 注：本轮只报告、定性、给建议，未自行删改任何源码。

## 4. fix2 改动点跨层复核（Q15 还原为 14）

| 改动点 | 源码 | .text.md | P2 卡面 |
|---|---|---|---|
| 段落 | `content12.py:172` — `sospese in 14 tra regioni e province autonome; restano aperte Emilia-Romagna, Lazio, Lombardia, Marche, Sardegna, Toscana e Basilicata.` | Q15 语境一致 ✓ | 印刷清晰 ✓ |
| 答案键 | `content12.py:233` — 键 13→14，note 13→14 | 答案 15 为 14 ✓ | P8 附录 15. `14` ✓ |
| 残留 | 全版 `Molise` ×0；Q15 语境 `13` 零残留 | ✓ | — |

Q45/Q134 意大利语键完好（`content34.py:105`、`content8.py:62`，与 it-es fix1 同源）。

## 5. 150 题全数核对（.text.md 全文 1–1323 行通读）

- 题号 1–150 全部在位；答案附录 distinct 150。
- 键逐题重推，全部一致。抽查重推示例：Q25–28 c/a/d/b；Q52–55 d/a/c/b；Q141–144 b/d/c/a；Q85 35−33=2；Q86 33+32=65；Q79 `durerà` 5 天；Q15=14；Q19 `accendiamo`；Q17 `apre`；Q104 B `vedrò`；Q108 B `vinca`；Q112 B `resterei`；Q125 B；Q132 A。
- Q150 模型文独立重数 91 词（80–100 范围内）；P8 卡面模型文框完整，附录 note 完整。

## 6. 事实核实

### Q15 = 14（再验）
- Molise DGR n. 124 del 28-04-2026（一手来源）将 `7 DICEMBRE 2026 – LUNEDI' DISPOSIZIONE REGIONALE` 列为地区性停课。
- edunews24.it：停课 14 个（12 大区含 Molise + Trento + Bolzano），开放 7 个（Lombardia、Lazio、Emilia-Romagna、Toscana、Marche、Sardegna、Basilicata）——与正文开放名单逐字一致。
- 结论：Q15=14 正确；早先 F3 的“13”判定是误读（MIM 汇总表遗漏了 Molise）。

### 日期/星期（独立 sweep，Europe/Rome）
2026-12-06 周日、07 周一、08 周二、09 周三、10 周四、11 周五、12 周六、13 周日；2026-11-29 周日、11-30 周一、12-01 周二、12-02 周三、12-03 周四、12-04 周五；2026-12-16 周三、12-18 周五、12-30 周三、12-31 周四；2027-01-07 周四、01-08 周五、01-10 周日；2026-10-15 周四、10-28 周三、12-23 周三；1976-12-07 周二；2027-11-22 周一、11-28 周日。——与正文全部星期表述一致。

### 其他事实点
- UEFA 排名：`6ª con 9,214` ×1，`7ª` ×0。
- Gubbio 亮灯：`18.20` ×3，`17.30` ×0。
- TO-FILL 占位：7 处（.text.md 行 43/45、309、401、407、431、535）——预期占位，非缺陷（见 §8）。

## 7. 卡面目检（8/8 逐张看过）

| 页 | 卡面 | 目检 |
|---|---|---|
| P1 | p1-prima.png | 干净 |
| P2 | p2-vita.png | 干净；西西里附加句印刷清晰，`14 tra regioni` 与开放名单可读 |
| P3 | p3-cultura.png | 干净 |
| P4 | p4-sport.png | 干净 |
| P5 | p5-giovani.png | 干净 |
| P6 | p6-approfondimento.png | 干净 |
| P7 | p7-lingua.png | 干净 |
| P8 | p8-valutazione.png | 干净；答案附录完整，Q150 模型文框完整 |

无溢出、无遮挡、无错字。KIT 与 SYNC-LOG 与当前产物一致（KIT 含当前 print 12,072,460 B；SYNC-LOG 记当前 text SHA `7187401f…`）。

## 8. TO-FILL 登记（预期占位，非缺陷）

| 行 | 内容 |
|---|---|
| 43 / 45 | Euro 2028 抽签分组（12 月 6 日 18:00 Belfast 抽签后填） |
| 309 | Torino Film Festival 三竞赛获奖者 |
| 401 | 13ª giornata 周一两场赛果（Lecce–Atalanta、Cagliari–Milan） |
| 407 | Coppa Italia R16 三场赛果 |
| 431 | 13ª giornata 积分榜注脚（Milan 周一比赛） |
| 535 | Sarà Sanremo 获胜者 + 23 Big |

以上 7 处为待填数，另行填轮处理，不属本轮校对问题。

## 9. 问题清单

**无内容问题。** 唯一记录项为 §3 的西西里 divergence（已核实属实，adjudicate FAIL 为冻结一致性差异，不阻定稿；建议下次核心 fix 窗口同步进 core-it）。

**定稿。**
