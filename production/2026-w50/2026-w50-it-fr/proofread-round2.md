# W50 it-fr 校对报告 — Round 2（2026-12-05）

- 版次：`2026-w50-it-fr`（意大利语正文 + 法语讲解），刊期 2026-12-07–2026-12-13，VOL.7
- 校对员：独立全量校对（SOP §8），本轮为 round2
- 结论：**不定稿（NOT FINALIZED）——2 项真实缺陷（R2-1、R2-2），均为 R1-3 修复引入的文字重叠；另有 adjudicate FAIL 同源记录与 KIT 文档滞后**
- 文件名说明：任务 brief 写的是 `proofread-round1.md`，但该文件盘上已存在（round1 的报告）；按实际轮次，本报告为 `proofread-round2.md`。

## 1. 三产物 SHA 核对（以盘上实测为准）

| 产物 | 大小 | SHA-256（前 16 位） | 核对 |
|---|---|---|---|
| print `La-Lucerna-VOL7-it-fr.pdf` | 12,073,250 B | `d1c56f0ad2187c71…` | ✓ 与任务 brief 一致 |
| web `La-Lucerna-VOL7-it-fr-web.pdf` | 1,073,882 B | `6b501b3bc3b7d551…` | ✓ 与任务 brief 一致 |
| text `2026-w50-it-fr.text.md` | 45,401 B | `560f837f9935fd79…` | ✓ 与任务 brief 一致 |

（web PDF 的 SHA 不可复现，未用 SHA 比对 web PDF；以文字层与对象比对为准，见 §2。）
**注意：** `WEEKLY-KIT.md` 仍记录 fix1 前的旧值（print 12,073,239 B / `abd92126…`、web 1,073,857 B / `0ca32e45…`、text 45,378 B / `abb4f783…`），fix1 渲染后未更新；SYNC-LOG 亦未记录 fix1 渲染 SHA。属文档滞后（见 R2-3），非产品缺陷。

## 2. 门禁（本轮独立重跑；occlusion 2 flags，adjudicate FAIL）

| 门禁 | 结果 |
|---|---|
| freeze baseline | 8/8 SVG 与核心逐字节一致（core-it build 16；各页哈希与 fix910 快照一致） |
| p8 extract / compare | 150/150 题抽出；CLEAN，missing=[]，extra=0，keydiff=[150]（Q150 开放写作题，仅信息性） |
| occlusion（几何遮挡） | **2 flags TEXTX，均为 NEW（核心为 0）** ——见 §4 |
| boxtitle | 0 DEFECT（24 标题 / 207 正文行） |
| spill | 0 SPILL（29 框 / 62 候选 / 62 OBSERVE） |
| print/web 文字层 | 逐页逐字节相同（pdftotext 各 46,138 B） |
| P8 最小字号 | print 与 web 均为 9.75pt（SOP §1.1 下限） |
| adjudicate（核心对照） | **FAIL `['content12.py', 'content34.py', 'content8.py']`** ——唯一原因是 3 处新 R1-3 引导语，见 §5 |
| text.md 答案 | distinct 150，missing=[] |
| CJK 字符 | 86 个，全为 U+3000 |
| 红线词 | Ucraina / Russia / Putin / guerra / SOP / KIT 均为 ×0 |
| 模型文（Q150） | 独立重数 91 词，符合 80–100 |

门禁日志：`hidden_files/w50/scratch-it-es-en-fr-round/fr/`（`gates-fr-run.log` 等）。occlusion 自测通过（6 类 planted 缺陷全部触发，干净对照静默）。

## 3. round1 问题复核（R1-1、R1-2 已修；R1-3 已实施但引入新缺陷）

| round1 问题 | 本轮复核 |
|---|---|
| R1-1 Q45 法语键 | **已修。** `content34.py:105` 为意大利语 `Santa Lucia è domenica 13 dicembre.`；.text.md 答案 45 与 P8 附录 45 均为意大利语句 ✓ |
| R1-2 Q134 法语键 | **已修。** `content8.py:62` 为意大利语 `Il sorteggio è a Belfast.`；.text.md 答案 134 与 P8 附录 134 均为意大利语句 ✓ |
| R1-3 引导语措辞（次要打磨） | **已实施，但引入真实缺陷。** 新引导语 `Associe les mots à leur définition` 已在 3 处落地（`content12.py:269`、P2 D 组；`content34.py:211`、P4 B 组；`content8.py:86`、P8 F 组），旧 `Associe mots et définitions` ×0；但该引导语过长，在 P4 与 P8 两处与右侧相邻文字互压（§4）。合法法语 note 保留（`content34.py:70` Q32、`content12.py:59` Q5）。 |

## 4. 缺陷：两处文字重叠 TEXTX（本轮独立复现 + 亲眼确认）

occlusion 门禁 2 flags，本轮独立重跑复现，与 fix1 WORK-LOG 的测量逐字一致；并通过 fix1 的两张 crop 与全卡 P4/P8 **亲眼确认重叠真实存在、两处文字在重叠区均不可读**。

### R2-1 — P4 练习 B 组引导语压住 Q58 题干
- 位置：`p4-sport.svg`，`text@199`，框 [734.5, 1696.0, 1029.2, 1710.5]
- 详情：`Associe les mots à leur définition` 与右侧 C 组 Q58 题干 `della giornata. (bella)` 重叠 **40.2×8.0px**；引导语尾部 `définition` 与 `della giornata. (bella)` 互相覆盖，两处均无法读清。
- 证据：fix1 crop `crop-p4-sport-instr.png` + 全卡 `p4-sport.png` 均可见。
- 修法（仅建议，不实施）：（a）该引导语字号由 19.5 降至 16.5；或（b）引导语单独成行。改后须重渲染 + 重跑 occlusion + 另派一轮独立全量校对。

### R2-2 — P8 练习 F 组引导语压住 H 组模型文首行
- 位置：`p8-valutazione.svg`，`text@190`，框 [1439.5, 619.6, 1855.5, 635.3]
- 详情：H 组模型文首行 `Texte modèle: Venerdì 11 dicembre resto a casa e guardo` 与 F 组引导语 `Associe les mots à leur définition` 重叠 **40.2×11.5px**；`définition` 尾部与 `Texte modèle:` 互相覆盖，两处均无法读清。
- 证据：fix1 crop `crop-p8-valutazione-instr.png` + 全卡 `p8-valutazione.png` 均可见。
- 修法（仅建议，不实施）：同 R2-1 的（a）或（b）。改后须重渲染 + 重跑 occlusion + 另派一轮独立全量校对。

### 为什么只有这两处
- P2 的同一引导语位于最右列、无右侧相邻文字，卡面干净（`p2-vita.png` 已目检）。缺陷是位置性的：仅在引导语右侧存在相邻文字的版式位置发生。
- 其余页面无重叠（occlusion 其余页 0 flags；卡面目检见 §7）。

## 5. adjudicate FAIL 定性（与 R2-1/R2-2 同源）

- FAIL `['content12.py', 'content34.py', 'content8.py']` 的唯一原因是 3 处新 R1-3 引导语：反向还原后，本版保留 `Associe les mots à leur définition`，而核心为 `Abbina le parole`——新法语句不在 fan-out 反向映射表里；Q45/Q134 反向还原干净。
- 定性：**映射表产物（map artifact），是 R1-3 改动的后果，不是独立的内容缺陷。** 待 R2-1/R2-2 修复时一并处理：若引导语改回已映射的字符串则自动变绿；若保留新措辞，须把新字符串补进反向映射表，否则 adjudicate 仍会 FAIL。

## 6. 150 题全数核对（.text.md 全文 1–1323 行通读）

- 题号 1–150 全部在位；答案附录 distinct 150。
- 键逐题重推，全部一致。抽查重推示例：Q25–28 c/a/d/b；Q52–55 d/a/c/b；Q141–144 b/d/c/a；Q85 35−33=2；Q86 33+32=65；Q79 `durerà` 5 天；Q15=14（见 §7）；Q19 `accendiamo`；Q17 `apre`；Q104 B `vedrò`；Q108 B `vinca`；Q112 B `resterei`；Q125 B；Q132 A。
- Q150 模型文独立重数 91 词（80–100 范围内）；.text.md 中 Q150 note 完整。

## 7. 事实核实

### Q15 = 14（再验）
- Molise DGR n. 124 del 28-04-2026（一手来源）将 `7 DICEMBRE 2026 – LUNEDI' DISPOSIZIONE REGIONALE` 列为地区性停课。
- edunews24.it：停课 14 个（12 大区含 Molise + Trento + Bolzano），开放 7 个（Lombardia、Lazio、Emilia-Romagna、Toscana、Marche、Sardegna、Basilicata）——与正文开放名单逐字一致。
- 结论：Q15=14 正确。

### 日期/星期（独立 sweep，Europe/Rome）
2026-12-06 周日、07 周一、08 周二、09 周三、10 周四、11 周五、12 周六、13 周日；2026-11-29 周日、11-30 周一、12-01 周二、12-02 周三、12-03 周四、12-04 周五；2026-12-16 周三、12-18 周五、12-30 周三、12-31 周四；2027-01-07 周四、01-08 周五、01-10 周日；2026-10-15 周四、10-28 周三、12-23 周三；1976-12-07 周二；2027-11-22 周一、11-28 周日。——与正文全部星期表述一致。

### 其他事实点
- UEFA 排名：`6ª con 9,214` ×1，`7ª` ×0。
- Gubbio 亮灯：`18.20` ×3，`17.30` ×0。
- TO-FILL 占位：7 处（.text.md 行 43/45、309、401、407、431、535）——预期占位，非缺陷（见 §8）。

## 8. 卡面目检（8/8 逐张看过）

| 页 | 卡面 | 目检 |
|---|---|---|
| P1 | p1-prima.png | 干净 |
| P2 | p2-vita.png | 干净（D 组新引导语在最右列，无重叠） |
| P3 | p3-cultura.png | 干净 |
| P4 | p4-sport.png | **缺陷 R2-1：B 组引导语与 Q58 题干互压** |
| P5 | p5-giovani.png | 干净 |
| P6 | p6-approfondimento.png | 干净 |
| P7 | p7-lingua.png | 干净 |
| P8 | p8-valutazione.png | **缺陷 R2-2：F 组引导语与 H 组模型文首行互压**；其余部分干净，答案附录完整 |

## 9. TO-FILL 登记（预期占位，非缺陷）

| 行 | 内容 |
|---|---|
| 43 / 45 | Euro 2028 抽签分组（12 月 6 日 18:00 Belfast 抽签后填） |
| 309 | Torino Film Festival 三竞赛获奖者 |
| 401 | 13ª giornata 周一两场赛果（Lecce–Atalanta、Cagliari–Milan） |
| 407 | Coppa Italia R16 三场赛果 |
| 431 | 13ª giornata 积分榜注脚（Milan 周一比赛） |
| 535 | Sarà Sanremo 获胜者 + 23 Big |

以上 7 处为待填数，另行填轮处理，不属本轮校对问题。

## 10. 问题清单

| 编号 | 位置 | 问题 | 修法（建议） |
|---|---|---|---|
| **R2-1（缺陷，阻定稿）** | P4，`p4-sport.svg` text@199；源码 `content34.py:211`（B 组引导语） | 引导语 `Associe les mots à leur définition` 与 Q58 题干 `della giornata. (bella)` 重叠 40.2×8.0px，两处均不可读 | 引导语字号 19.5→16.5，或引导语单独成行；重渲染 + 重跑 occlusion + 另派一轮独立全量校对 |
| **R2-2（缺陷，阻定稿）** | P8，`p8-valutazione.svg` text@190；源码 `content8.py:86`（F 组引导语） | 模型文首行 `Texte modèle: …` 与引导语 `Associe les mots à leur définition` 重叠 40.2×11.5px，两处均不可读 | 同上 |
| R2-3（文档滞后，不阻产品定稿但须补） | `WEEKLY-KIT.md`、SYNC-LOG | KIT 仍记 fix1 前 SHA/大小（print 12,073,239 B / `abd92126…` 等），与盘上现产物（12,073,250 B / `d1c56f0a…`）不符 | fix2 渲染后由 fix 方更新 KIT 与 SYNC-LOG 至当轮实测值 |
| 附记 | adjudicate | FAIL `['content12.py','content34.py','content8.py']`，唯一原因为 3 处新引导语不在反向映射表里（§5） | 随 R2-1/R2-2 修复一并处理（改回已映射字符串，或把新字符串补进映射表） |

**不定稿。待 R2-1、R2-2 修复并重渲染后，另派一轮独立全量校对。**
