# Proofread — round 5 — 2026-w50-ko-nl（独立校对，sync-B 后重校定稿门）

**FINAL ✅**

- 版：2026-w50-ko-nl（韩语目标语 × 荷兰语读者语）
- 校对人：round5 agent（独立校对）
- 日期：2026-12-07（UTC 00:17–00:35，sync-B 重渲染后）
- 范围：sync-B 后新三产物（print / web / .text.md）+ ABSTRACT.txt 全量校对：SHA 重测、门禁独立重跑、B1/B2 在产物中核实、fill/fix6 存活核查、150 题键重推、P4/P5 卡面目检、registry / SVG / KIT 核对
- 方式：只读校对。未改任何产品文件、未渲染、未 commit/push、未跑 `lint --write`、未碰推循环/stash/他人锁、未取渲染锁。门禁前后生产文件 SHA 复核无变化（`scratch-ko-nl-confirm/pre-gates.sha` vs `post-gates.sha`，20 项全同）。
- 前情：round4（2026-12-05）FINAL，0 blocking、0 minor——但仅针对瘦身前、填入前产品。随后 fill 轮（Final A/ACL/AAA/Q71/Q90 填入）+ fix6 + sync-B（B1/B2）三次重渲染，本轮为 sync-B 后产品的全量重校定稿门。round4 的 FINAL 不覆盖本产品。
- 门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-nl-confirm/`（`run_gates_round5.py`、`run_gates_round5_part2.py`、`gates-ko-nl.log`、`gates-ko-nl-part2.json`、`print-layout.txt`）。

## 结论：定稿 ✅

- 缺陷数：**0**（blocking 0，minor 0；observation 5 项，见 §7，均为携带项 / 已知误报 / 检查器假象，非产品缺陷）
- B1/B2 在产物中逐字在位（§1）；fill/fix6 全部存活（§2）；L2、L4 仍清零（§3）；门禁 21/21 PASS（§4）；150 题键重推全对（§5）；P4/P5 卡面目检无溢出、无截断（§6）。

---

## 1. 三产物 + ABSTRACT + 核心实测 SHA（与任务书逐项比对，全符）

| 产物 | 实测 SHA-256 | 实测大小 | 任务书/KIT | 比对 |
|---|---|---|---|---|
| print `Lucerna-VOL7-ko-nl.pdf` | `3262335fe67f3de327d7ae2b657206b60d1b745529bb3457f53b9ff533dbda6f` | 8,905,882 B | `3262335f…` / 8,905,882 B | ✅ |
| web `Lucerna-VOL7-ko-nl-web.pdf` | `ce570b895fb7fd19f896400c219ed45bc2584a47dfe8bf168efff7ea89439943` | 3,172,557 B | `ce570b89…` / 3,172,557 B | ✅ |
| text `2026-w50-ko-nl.text.md` | `d08a898a571fa5c9323f3b5d1e4ffcc2b402ad753e391767e72656ba52192e75` | 42,540 B / 1,158 行 | `d08a898a…` / 42,540 B / 1,158 行 | ✅ |
| ABSTRACT.txt | `4e43fda569c2c077986cd328b55fa85971ea353e6b3c531e24a6f4adf791253a` | 532 B | （round4 同值） | ✅ 未变 |
| core-ko print（盘上实测） | `de39456d1019b928296e…` | 68,918,710 B | `de39456d1019b928` | ✅ |

## 2. B1/B2 在产物中核实（SVG 文字层 + 源码 + 卡面，三方一致）

- **B1**：`FC서울은 이미 일곱 번째 우승을 확정했어요.` — SVG 全版 1 处、仅 P4（intro 段）；P7 引文 `「FC서울은 이미 일곱 번째 우승을 확정했어요」` 全版 1 处；源码 `content34.py` 1 处、`content7.py:123` 引文在位。P4 卡面 intro 段逐字可见。
- **B2a :138**：`본선 진출권 확정` 1 处；旧 `본선 직행 확정` 0 处。
- **B2b :139**：`광주 잔류 — 승강 플레이오프 뒤에 정해져요` 1 处；旧 `강등 팀` 0 处。
- 注：fitz sort 模式抽取 P4 多栏文字会交错（round4 已记），B1 句等在 fitz 文本中不连续——本节计数以 SVG 文字层 + pdftotext -layout + 卡面为准，非 fitz。

## 3. Fill / fix6 存活核查

| 项 | 核实 |
|---|---|
| F1 | `장원영은 여섯 번째로 사회를 봤어요` P5 正文在位；Q71 题干在位，registry Q71 key `6`（note: zesde keer）✅ |
| F2 | `12월 18일까지` 精确串：PDF 3 处（P6 正文 / 日期 box / Q90 选项 A）+ `.text.md` 2 处 = 5 处；registry Q90 key `A`（note: uiterlijk 18 december），Answers `90. A` ✅ |
| Final A | 比分 `대전 3-1 울산，강원 1-1 FC서울，전북 2-1 인천` + 顺位 `FC서울 1위(74점)，대전 2위(59점)，울산 3위(57점)，강원 4위(55점·50득점)，전북 5위(55점·49득점)，인천 6위(52점)`——SVG 文档顺序窗口逐字在位 + P4 卡面目检一致；GF 决胜 50 vs 49 ✅ |
| AAA Day 2 | 본상 box：Day-1 대상 5 项（앨범 ATEEZ · 무대 RIIZE · 뮤직 아이콘 ITZY · 배우 김선호 · 여배우 고윤정）；Day-2 대상 7 项（가수 TXT · 노래 CORTIS · 뮤직 프론티어 CORTIS · 퍼포먼스 NMIXX · 배우 박지훈 · 여배우 김유정 · 남배우 변우석——“노래·뮤직 프론티어”为两奖同属 CORTIS）✅ |
| ACL pending 行 | `울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요` 逐字在位，措辞与 fill 轮一致，未重议（B2a 的 `직행`→`진출권` 改动属 sync-B 本身，见 §2）✅ |
| fix6 时态 | `발매됐어요` / `나왔어요` / `개봉했어요` 在位；P5 标题 `인기상과 본상이 정해졌어요` 在位 ✅ |
| fix6b | P5 卡面：본상 box 完整无溢出；`Disney+` 全版 0 处；`EXO`/`HUI` 残留 10/1 处均在 P5 comeback 段及相关练习（正当内容），AAA box 内 0 处 ✅ |
| 占位清理 | `TO-FILL` 全版 0 处；`인쇄 시점에 채워요` 全版 0 处 ✅ |

## 4. L2 / L4 逐项复核（均仍清零 ✅）

- **L2**：ABSTRACT（SHA 与 round4 同值）仍为 fix1 版新表述；P5 一致性：인기상 수상자 11월 5일 정해졌어요；본상 box 已填 Day-1 + Day-2 대상（见 §3），无占位残留。旧表述 `de resultaten van de AAA zijn bekend` 全版 0 处。
- **L4**：`기준 = criterium`——P2（`content12.py`）与 P6（`content56.py:161`）各 1 处，print 文字层两处均在位。

## 5. 门禁独立重跑（全部 PASS，21/21）

Runner：`scratch-ko-nl-confirm/run_gates_round5.py`（round4 runner 改编：pdftotext 基线改为 KIT sync-B 尺寸，text.md 行数 1158，Final A 由占位检查改为填数检查）+ `run_gates_round5_part2.py`（门 16–20 补跑，见注）。日志 `gates-ko-nl.log` + `gates-ko-nl-part2.json`。

| 门禁 | 结果 |
|---|---|
| freeze_baseline | PASS（8/8；core 完整性：shipped core SVG 未被重跑改动） |
| freeze_diff_core | PASS（新增 CJK 恰为 10 个引用韩字 월×1/일×1/시×2/수×1/정×1/어×2/청×2；Latin 431，与 round4 一致） |
| p8_extract | PASS（150/150） |
| p8_compare_core | PASS（CLEAN，keydiff=[137, 138, 139]，即 P8 写作题 C/D/E 区，属预期差异） |
| p8_self | PASS（CLEAN，keydiff=[]） |
| keycheck | PASS（registry 150 条 ↔ 活 P8 提取键 exact 150/150，real mismatches []；Q150 见 §6 注） |
| occlusion | PASS（selftest OK，flags=[]，core 0 flags，NEW vs core 0） |
| boxtitle | PASS（102 titles、1,206 body lines，0 DEFECT、0 OBSERVE、0 marginal） |
| spill | PASS（53 boxes，0 SPILL，422 OBSERVE） |
| check_core | PASS（rc=0；gloss fails 0；phrases verbatim True；orphan 0；B1 句在核查清单内） |
| check_gloss | PASS（rc=0；gloss fails: 11——见 §7 O1，11 项与 round3/round4 集合完全一致） |
| f5_options | PASS（8 SVG，1,216 visual lines；源码选项标 190 = SVG 选项标 190，190/190；split 0） |
| f8_textmd | PASS（source call-site 51 串，text.md 缺 0；header 泄露 0；answer-key 形行 0） |
| p8_fontsize | PASS（770 spans；最小 9.75 pt；答案区 336 spans，最小 9.75 pt，中位 9.75 pt） |
| print_web_text_pymupdf | PASS（8/8 页逐页文字相同） |
| print_web_text_default | PASS（52,895 B，md5 `fe6c11ef…`，print==web） |
| print_web_text_layout | PASS（104,684 B，md5 `583ad85b…`，print==web） |
| print_web_text_raw | PASS（51,875 B，md5 `4290bd74…`，print==web） |
| numbering_p5_p6 | PASS（P5 65–82，P6 83–100） |
| textmd_and_content | PASS（13/13 子项全 true：Answers 150/150、P8 8 标题各一次、C<D<E 顺序、Q133–136 在 D 下、Final B 比分/顺位、PO 12일、无 13일 PO、无 지남、Q55 键 12、Q118 选项 B.12、Final A 已填（SVG 窗口法）、web < 7MB、text.md 1,158 行） |
| （汇总） | **ALL GATES PASS** |

- 注 1：主 runner 在门 15 后崩溃——pdftotext 基线 md5 我改写为 None 但 detail 行仍切片 `exp_md5[:8]`（runner 自身 bug，非产品问题）。门 16–20 以 part2 脚本补跑，全绿；门 1–15 的 PASS 行已在 `gates-ko-nl.log` 内。pdftotext 三模式尺寸与 KIT sync-B 所记逐字节一致，md5 已记录在案。
- 注 2：f5 visual lines 1,216 vs round4 的 1,211（+5）：round4 是填入前产品；fill 轮新增 Final A 比分/顺位、AAA 본상 box、日期 box 等行 + sync-B 恢复 B1 句。逐页：p1 113 / p2 141 / p3 156 / p4 136 / p5 159 / p6 146 / p7 120 / p8 245。门禁实查（选项标 190/190、split 0）全过，行数差仅作记录。
- 注 3：`run.py` 的 1 条 `FLOW OVERFLOW [P4-feature] y=1181 need 98` 为已知 cosmetic（末列 gloss box clamp 在 y=1180，与核心 FIX-B run 2 相同）；occlusion 0 为准，P4 卡面目检 gloss box 完整无截断（§6）。

## 6. 150 题键重推 + 计算敏感键逐题验算

- **keycheck**：registry 150 条 ↔ 活 P8 提取键 exact 150/150（sync-B 门禁记的 6 项名义 mismatch 在本轮归一化口径下为 exact；韩文键文本本身一致）。**p8 compare**：CLEAN（keydiff=[137,138,139] 预期）；**p8 self**：CLEAN。
- **逐题验算**（对原文/图表再算，非抄 registry）：Q20 50 / Q93 50（12월 高于平年概率 50%，P6 正文与概率表一致）；Q21 30（서울 김장 적기 11월 30일）；Q40 1.2（청계천 빛초롱축제 1.2km）；Q41 14（Unfold X 11월 26일–12월 9일 = 5+9）；Q50 A（대관식 관중 27,477명，P4 正文）；Q56 2（손정범 2골，P4 正文）；Q75 10（AAA 약 10만 석，P5 正文）；Q83 B / Q84 A / Q85 C（P6 概率表 12월 50/40/10、1월 40/40/20）；Q137–139（11 december 是星期五——`date -d 2026-12-11` Friday 已验；강릉 김장 12월 12일；서울윈터페스티벌 52일）；Q150 ✓（范文去空格 156 字、含空格 200 字，`content8.py` MODELO 自算一致，P8 印 `156 tekens`）。
- Q150 注册表键为描述性注记 `(open opdracht — modeltekst hieronder)`，活 P8 键为 `✓`，三方一致，属构造（round4 §7 O2 同）。

## 7. 逐页核对（P4/P5 卡面目检；其余页由门禁 + 文字层覆盖）

- **P4**：卡面目检——intro 段含 B1 恢复句；Final A 框（比分+顺位+GF 决胜）完整；ACL/광주 잔류框在位；gloss 框 `진출권 = plaatsing · 잔류 = handhaving · 동시 = tegelijkertijd · 확정 = bevestiging` 完整；PO 段 + 赛程 12월 12일 + K리그 달력完整；Q47–64 在位；照片清晰。无溢出、无截断。
- **P5**：卡面目检——标题 `AAA 2026 — 인기상과 본상이 정해졌어요`；인기상 box（11월 5일）+ 본상 box（Day-1/Day-2 대상）完整无溢出；`756개교` 框在位；Q65–82 在位；fix6 时态句在位。无溢出（fix6b 修复存活）。
- 其余 6 页：print/web 文字层 8/8 相同；`.text.md` 与 PDF 内容一致（F8 门禁 + Answers 150/150）；P8 最小字号 9.75 pt。

## 8. 发现的问题

### Blocking：0 项。Minor：0 项。

### Observation（非缺陷，记录备查）

- **O1 — check_gloss 11 个 GLOSS-MISS（已知误报，与 round3/round4 集合完全一致）**：练习指示行 ×8 + gloss 定义行本身 ×3；无一处涉及 `기준`。门禁 runner 以 rc=0 判 PASS。
- **O2 — Q150 注册表键为描述性注记**：见 §6。开放写作题无单键，属构造。
- **O3 — fitz sort 模式交错抽取假象**：P4 Final A 框内 `강원 1-1 FC서울` / `강원 4위(55점…)` 在 fitz 文本中被邻栏文字隔断（round4 §5 同款假象）；SVG 文档顺序窗口 + P4 卡面逐字证实完整。本轮 runner 的 Final A 检查已改用 SVG 窗口法。
- **O4 — round4 FINAL 不覆盖本产品**：round4 定稿的是瘦身后、填入前产品；fill + fix6 + sync-B 三次重渲染后，本轮 round5 FINAL 为当前产品的定稿结论。
- **O5 — 同步前 scratch 目录被删**：`scratch-ko-sync-dec06` / `scratch-ko-fixB-dec06` / `scratch-ko-fill-dec06` 于 2026-12-07 ~04:59 UTC 被另一 agent 删除（AGENTS.md 当日新增教训）；本轮未受影响——freeze baseline 为全新重建（8/8），B1/B2 与 fill 项均直接对 production 源码 + 产物核实，无缺口。
