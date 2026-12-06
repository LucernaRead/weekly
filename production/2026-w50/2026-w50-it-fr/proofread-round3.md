# W50 it-fr 校对报告 — Round 3（2026-12-05，第 2 次尝试）

- 版次：`2026-w50-it-fr`（意大利语正文 + 法语讲解），刊期 2026-12-07–2026-12-13，VOL.7
- 校对员：独立全量校对（SOP §8），本轮为 round3
- 结论：**定稿（FINALIZED）——零缺陷；adjudicate FAIL `['bslib4.py']` 为有意的单数字版式偏离，不阻定稿（裁决见 §5）**
- 接手说明：前任 round3 agent 已跑完门禁但被中断，未写出本报告。本轮先读其全部门禁产物（`hidden_files/w50/scratch-it-fr-round3/`：`gates-round3.json/.log`、`freeze-diff-round3.json`、`freeze-baseline-round3.json/.log`、`p8-extract/compare-round3.json`、`occlusion-round3.json`、`spill-round3/`、`boxtitle-round3/`、P4/P8 裁图），并对关键门禁逐项独立重跑复核（见 §2“本轮独立重跑”一列）。前任产物与本轮重跑逐项一致，无出入；报告结论为本轮独立裁决。

## 1. 三产物 SHA 核对（以盘上实测为准）

| 产物 | 大小 | SHA-256 | 核对 |
|---|---|---|---|
| print `La-Lucerna-VOL7-it-fr.pdf` | 12,073,260 B | `4e3c7db7f36ea700805706d422cc7f02b015ba95bd349664ad986d77ed7e3787` | ✓ 与 FIX2-LOG 逐字节一致 |
| web `La-Lucerna-VOL7-it-fr-web.pdf` | 1,073,888 B | `f9ccfc402977b22996ae1ccd254126f39941cfe7aac6d48ec3f46c8a84a6e436` | ✓ 与 FIX2-LOG 逐字节一致 |
| text `2026-w50-it-fr.text.md` | 45,401 B，1323 行 | `560f837f9935fd79f3a365a1d75a8c33d57a85184d2deaba4e97b3da58e156da` | ✓ 与 FIX2-LOG 逐字节一致，与 fix1 相同 |

SVG 哈希与 FIX2-LOG §3 所列逐项一致：p1 `cbecfcb1…`、p2 `8df367fa…`、p3 `c5608147…`、p4 `ab5667b8…`、p5 `406fe974…`、p6 `c56266a5…`、p7 `a027f388…`、p8 `24fe716d…`。cards 合计 7,003,428 B，与 FIX2-LOG 一致。

## 2. 门禁（前任产物 + 本轮独立重跑复核）

| 门禁 | 前任结果 | 本轮独立重跑 | 结论 |
|---|---|---|---|
| freeze baseline | 8/8 SVG 逐字节一致（哈希与 round1 基线一致） | **8/8 重跑一致**（`freeze-baseline-round3b/`，哈希逐项相同；核心 SVG 未被改动） | ✓ |
| freeze diff | rc=0；新增 CJK 44 全 U+3000；新增 Latin 365 | 对前任 JSON 求和复核：CJK 44（8+5+5+6+4+5+7+4）、Latin 365（24+33+30+28+28+27+45+150），全为 U+3000；365 串均为法语讲解层（与 round1 的 367 减 2：Q45/Q134 键已改回意大利语） | ✓ |
| p8 extract | 150/150 | **150/150 重跑一致** | ✓ |
| p8 compare（对核心 P8） | CLEAN，missing=[]，extra=0，keydiff=[150] | **CLEAN 重跑一致**，keydiff=[150]（Q150 开放写作题，仅信息性；45/134 已修出） | ✓ |
| occlusion（几何遮挡） | 自检 OK；本版 0 flags，核心 0 flags，NEW vs core 0 | **0 flags 重跑一致**（本版与核心各 0；自检 6 类 planted 缺陷全部触发，干净对照静默） | ✓ |
| boxtitle | 0 DEFECT（24 标题 / 207 正文行） | **0 DEFECT 重跑一致**（`boxtitle-round3b/`） | ✓ |
| spill | 0 SPILL（29 框 / 62 候选 / 62 OBSERVE） | **0 SPILL 重跑一致**（`spill-round3b/`） | ✓ |
| print/web 文字层 | 逐页逐字节相同（各 46,138 B） | **逐字节相同重跑一致**；逐页字节数亦逐页相同（pdftotext：[4840, 5000, 4695, 4783, 3923, 5068, 4782, 13047]，合计 46,138；前任 fitz 口径逐页数不同属提取方法差异，总量一致） | ✓ |
| P8 最小字号 | print 与 web 均为 9.75pt | **9.75pt 重跑一致**（fitz，两 PDF 相同，SOP §1.1 下限） | ✓ |
| adjudicate（核心对照） | FAIL `['bslib4.py']` | **FAIL `['bslib4.py']` 重跑一致**，仅 `bslib4.py:239` 一处；内容文件全绿 | 见 §5 裁决 |
| text.md 答案 | distinct 150，missing=[] | **distinct 150，missing=[]**（本轮另用 `^(\d+)\.\s` 口径重数亦为 150；Q150 行格式为 `(sujet libre, …)`，须用该口径） | ✓ |
| CJK 字符 | 86 个，全为 U+3000 | **86 个，全 U+3000**（text.md 全文重数） | ✓ |
| 红线词 | Ucraina / Russia / Putin / guerra / SOP / KIT 均为 ×0 | **×0 重数一致** | ✓ |
| 模型文（Q150） | 91 词 | **91 词独立重数一致**（80–100 范围内） | ✓ |

## 3. round2 问题复核（R2-1、R2-2 已清零；R2-3 已修）

| round2 问题 | 本轮复核 |
|---|---|
| R2-1 P4 引导语压 Q58 题干 | **已清零。** 前任裁图 `crop-p4-round3.png` 亲眼确认：`Associe les mots à leur définition` 与 `della giornata. (bella)` 均完整可读，间隙清晰；本轮 SVG 独立实测：instr 止于 x=983.75（x=734.5 + `svglib.text_w` 249.25px @16.5），右邻起于 x=989.0，**间隙 5.25px**（fix2 称 5.2px，度量口径差 0.05px，一致）；occlusion 0 flags。 |
| R2-2 P8 引导语压 H 组模型文首行 | **已清零。** 前任裁图 `crop-p8-round3.png` 亲眼确认：`…définition` 尾部与 `Texte modèle: Venerdì 11 dicembre resto a casa e guardo` 均完整可读，无互压；本轮 SVG 独立实测：instr 止于 x=1434.25（x=1185.0 + 249.25px），右邻起于 x=1439.5，**间隙 5.25px**；occlusion 0 flags。 |
| R2-3 KIT 文档滞后 | **已修。** `WEEKLY-KIT.md` 已记本轮实测值（print 12,073,260 B / `4e3c7db7…`、web 1,073,888 B / `f9ccfc40…`、text 45,401 B / `560f837f…`，与 §1 盘上实测逐项一致）；`SYNC-LOG.md` 已有 fix1 补记与 fix2 一节。 |

**间隙偏薄登记（非缺陷）：** 两处间隙均为 5.25px（旧串余量 12.6px）。occlusion 0 flags + 两张裁图 + 三方数值（fix2、前任、本轮）均通过；后续若核心/讲解层再改此行措辞，须重测宽度（上限 254.5px @19.5；现状 249.25px @16.5）。

## 4. fix2 改动核对（逐项在位，其余版式未受影响）

| 核对项 | 结果 |
|---|---|
| `bslib4.py:239`（`match_set` instr 行） | 字号 19.5→16.5，附 fix2 注释（原因 + 实测宽度 + adjudicate 影响）✓ |
| `ex()` 的 instr 行（`:218`） | 一字未动，仍为 19.5 ✓ |
| 措辞三处 | `content12.py:269`、`content34.py:211`、`content8.py:86` 均为 `Associe les mots à leur définition`，一字未改 ✓ |
| 旧串 `Associe mots et définitions` | 全版源码 + SVG ×0 ✓ |
| 16.5 字号行分布 | p2/p4 各 1 处（即 instr 行），p8 共 9 处（1 处 instr + 8 处既有模型文行）✓ |
| 映射表 `map_it_A.py:534` | fr 区 `'instr="Abbina le parole"'` 值已为新措辞，附 fix2 注释 ✓ |
| 其余源码 | 题干、答案键、Q5/Q32 合法法语注释、核心、其他版均未动（FIX2-LOG §2；本轮 grep 复核）✓ |

## 5. adjudicate FAIL `['bslib4.py']` 裁决：不阻定稿

- **事实：** 本轮独立重跑 adjudicate，FAIL 仅 `['bslib4.py']`，唯一差异为 `bslib4.py:239` 一行数字（16.5 vs 核心 19.5）；内容文件（`content12.py`、`content34.py`、`content8.py` 及全部其他文件）反向还原与核心一致，**全绿**。round2 的 FAIL 三文件已消除。
- **定性：** 有意的、已记录的单数字版式偏离，非内容缺陷。偏离的直接原因是修复真实缺陷 R2-1/R2-2：19.5 下没有任何带冠词的正确法语措辞能塞进 254.5px 预算（fix2 实测，最接近 `Associe les mots : définitions` 259.0px）；16.5 下新串 249.25px，余量 5.25px。偏离有源码内注释、FIX2-LOG 记录、映射表同步，可追溯。
- **唯一全绿路径的代价：** 把措辞改回已映射旧串 `Associe mots et définitions` + `bslib4.py` 改回 19.5 + 映射表改回——等于无声撤销 round1 已定的 R1-3 润色（round2 已确认措辞本身无问题）。为消一个工具层面的 FAIL 而撤销一次已定的校对修正，得不偿失。
- **裁决：该 FAIL 不阻定稿。** 理由：(a) adjudicate 的实质是内容对核心的忠实度，内容文件已全绿；(b) 版式硬门是 occlusion 几何审计，本版 0 flags 且两处重叠已目视清零；(c) 偏离仅一个数字、有注释、有记录，是可评审的例外而非隐蔽漂移。遗留：核心后续若采纳 16.5 或协调员另有决定，可再消除此项；本轮不定为缺陷。
- **附记：** 本版是首个因版式原因偏离核心布局代码的版（其余 11 版 it-* 的 `bslib4.py` 均与核心仅差家具串），此例外已登记在案。

## 6. round1 问题复核（R1-1、R1-2、R1-3 仍有效）

| round1 问题 | 本轮复核 |
|---|---|
| R1-1 Q45 法语键 | **仍有效。** `content34.py:105` 为意大利语 `Santa Lucia è domenica 13 dicembre.`；.text.md 答案 45（行 1103）与 P8 附录 45 均为意大利语句 ✓ |
| R1-2 Q134 法语键 | **仍有效。** `content8.py:62` 为意大利语 `Il sorteggio è a Belfast.`；.text.md 答案 134（行 1291）与 P8 附录 134 均为意大利语句 ✓ |
| R1-3 引导语措辞 | **仍有效。** 新引导语在 3 处落地（§4），旧串 ×0；措辞本身无问题；P2 D 组同串位于最右列、无右侧相邻文字，卡面干净 ✓ |

## 7. 150 题抽查重推（P8 键）

本轮抽查重推（答案取自 .text.md RISPOSTE 区，与题干/正文逐项对过）：Q25–28 c/a/d/b；Q52–55 d/a/c/b；Q141–144 b/d/c/a；Q85 B（35−33=2）；Q86 A（33+32=65）；Q79 `durerà`（Sanremo 2027 2 月 16–20 日，5 天）；Q15=14（round2 已用一手来源核实，本轮未重复联网核查，沿用其结论）；Q19 `accendiamo`；Q17 `apre`；Q104 B `vedrò`；Q108 B `vinca`；Q112 B `resterei`；Q125 B；Q132 A。**全部一致，无新发现。**

## 8. 卡面目检（8/8 逐张看过）

| 页 | 卡面 | 目检 |
|---|---|---|
| P1 | p1-prima.png | 干净 |
| P2 | p2-vita.png | 干净（D 组新引导语在最右列，字号已降，无重叠） |
| P3 | p3-cultura.png | 干净 |
| P4 | p4-sport.png | 干净（**R2-1 已清**：B 组引导语与 Q58 题干均可读，间隙清晰） |
| P5 | p5-giovani.png | 干净 |
| P6 | p6-approfondimento.png | 干净 |
| P7 | p7-lingua.png | 干净 |
| P8 | p8-valutazione.png | 干净（**R2-2 已清**：F 组引导语与 H 组模型文首行均可读；答案附录 150 条完整） |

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

| 编号 | 位置 | 问题 | 状态 |
|---|---|---|---|
| R2-1 | P4，`p4-sport.svg` text@199 | 引导语压 Q58 题干（round2 缺陷） | **已修清零**（§3：裁图目视 + SVG 实测间隙 5.25px + occlusion 0 flags） |
| R2-2 | P8，`p8-valutazione.svg` text@190 | 引导语压 H 组模型文首行（round2 缺陷） | **已修清零**（§3：同上） |
| R2-3 | `WEEKLY-KIT.md`、SYNC-LOG | KIT 记 fix1 前 SHA/大小（round2 文档滞后） | **已修**（§3：KIT 已更新至 fix2 实测值） |
| 附记 | adjudicate | FAIL `['bslib4.py']`，有意的单数字版式偏离（§5） | **裁决：不阻定稿**，登记为例外 |
| 附记 | 间隙偏薄 | 两处间隙各 5.25px（旧串 12.6px） | 登记，非缺陷；再改此行措辞须重测宽度 |

**定稿。本轮零缺陷。** 门禁日志：前任 `hidden_files/w50/scratch-it-fr-round3/`（`gates-round3.json/.log`、`freeze-baseline-round3.json/.log`、`freeze-diff-round3.json`、`p8-extract/compare-round3.json`、`occlusion-round3.json`、`boxtitle-round3/`、`spill-round3/`、`crop-p4/p8-round3.png`）+ 本轮重跑产物（`freeze-baseline-round3b/`、`boxtitle-round3b/`、`spill-round3b/`、`/tmp/r3-p8x.json`、`/tmp/r3-p8c.json`）；结论汇总见该目录 `WORK-LOG.md`。
