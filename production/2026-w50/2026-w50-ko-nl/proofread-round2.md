# Proofread — round 2 — 2026-w50-ko-nl （独立校对，2026-12-05）

- 版：2026-w50-ko-nl（韩语目标语 × 荷兰语读者语）
- 校对人：round2 agent（ko-sync-B round2）
- 日期：2026-12-05（UTC 17:40–19:35）
- 范围：三产物（print / web / .text.md）SHA 核对 + 门禁独立重跑 + 8 张卡面目检 + fix5 13 处核查 + round1 遗留逐项裁决
- 方式：只读校对。未改源码、未渲染、未 commit/push、未跑 `lint --write`、未碰推循环/stash。门禁前后生产文件 SHA 复核无变化（`pre-gates-ko-nl.sha` 全 27 项 OK）。
- 前情：round1（2026-12-05）未定稿（M1/M2/L1/L2/L3/L4/L5 + 观察 O1/O2）；其后 sync-B fix5 修了 M1/M2/L5，本轮为 fix5 后的复核。
- 注：ko-nl 门禁首次运行中途被运行时重启打断（freeze baseline 已建、其余门禁未跑），已删掉半成品 baseline 后完整重跑一次；重跑 exit=0、全部 PASS。生产文件两次核对均无变化。

## 结论：未定稿 ❌

- 缺陷数：**2**（均为轻问题，round1 遗留未修）
  - **L2**：ABSTRACT 与 P5 矛盾（§6）
  - **L4**：同一词 `기준` 两页两种译法（§6）
- round1 的 M1、M2、L3、L5 已清零；L1 裁决为 core 级既有格式、非本版缺陷（§6）。
- 修复后须再校对一轮（只需复核 L2/L4 两处 + 其产物 SHA/门禁复跑）。

---

## 1. 三产物 SHA（实测，与 SYNC-LOG 一致）

| 产物 | SHA-256 | 大小 | 一致 |
|---|---|---|---|
| print `Lucerna-VOL7-ko-nl.pdf` | `641ff949d6fe99cac3be177ec9e9bbd09612da680beb4ec9983bf18742276536` | 67,482,984 B | ✅ |
| web `Lucerna-VOL7-ko-nl-web.pdf` | `f2077b51e74043733782ddb1775d1513c074cfe0d66cbf7b74080fc798236bec` | 3,714,279 B | ✅ |
| text `2026-w50-ko-nl.text.md` | `6bfb9e0c112a692cb8b517ce0fba6674416f7c0a9e4df38e963ab4907c42972e` | 42,226 B / 1,153 行 | ✅ |

## 2. 门禁独立重跑（全部 PASS，21/21）

Runner：`scratch-ko-sync-b-round2/run_gates_round2.py ko-nl`，日志 `gates-ko-nl.log`，`gates-ko-nl.json` failed=[]。

| 门禁 | 结果 |
|---|---|
| freeze_baseline | PASS（`72d389f777ae717c`，8/8） |
| freeze_diff_core | PASS（core→ed 增量见下） |
| p8_extract | PASS（150/150，Q1–150 全在位） |
| p8_compare_core | PASS（CLEAN，keydiff=[137, 138, 139]，即 P8 写作题 C/D/E 区，属预期差异） |
| p8_self | PASS（CLEAN，keydiff=[]） |
| keycheck | PASS（registry ↔ P8 键一致；nominal wraps，0 real） |
| occlusion | PASS（selftest OK，flags=[]） |
| boxtitle | PASS |
| spill | PASS（1 处 observe：y=1202.8 '수'，无溢出） |
| check_core | PASS（n issues: 0） |
| check_gloss | PASS（gloss fails: 0） |
| f5_options | PASS（8 SVG，1210 visual lines） |
| f8_textmd | PASS（source call-site 51 串，text.md 缺 0；answer-section header 泄露 0） |
| p8_fontsize | PASS（770 spans） |
| print_web_text_pymupdf | PASS（8/8 页逐页文字相同） |
| print_web_text_default | PASS（52,596 B，md5 `bb02284f…`） |
| print_web_text_layout | PASS（103,178 B，md5 `cd1a35a0…`） |
| print_web_text_raw | PASS（51,562 B，md5 `051bde68…`） |
| numbering_p5_p6 | PASS（P5 65–82，P6 83–100） |
| textmd_and_content | PASS（13/13 子项全 true，见 §3–§4） |
| （汇总） | **ALL GATES PASS** |

- **freeze diff 真值（直接读 `freeze-diff-core-ko-nl.json`）**：CJK **+10**（P7 월/일 ×1，P8 시×2 / 수×1 / 정×1 / 어×2 / 청×2），Latin **+431**。与 KIT 预期量级一致（CJK +10，Latin ~416；Latin 实测 431，差 15 为 fix5 新增串口径，门禁 PASS）。runner 明细字符串仍沿用旧键名写法，数值以 JSON 为准（ko-it 报告已述该 bug）。

## 3. textmd 修补核查

- `.text.md` 1,153 行，SHA `6bfb9e0c…` ✅
- Answers 150/150 ✅；P8 8 个标题各一次 ✅；C<D<E 顺序 ✅；Q133–136 在 D「문장 만들기」之下 ✅
- F8：source call-site 51 串全部在 text.md 中，answer-section header 泄露 0，answer-key 形行 0 ✅

## 4. fix5 13 处核查（三版同源，逐项在位）

| # | 改动 | 核查 |
|---|---|---|
| M1-1 | PO 2차전 13일→12일（8 处） | ✅ P1 item 4/5 + 短讯；P4 框/段/赛程/달력；P6 日期框「승강 2차전 – 12월 12일」 |
| M1-2 | Q55 键 12 | ✅ print 文字层「55. 12 — De return van de playoff is op 12 december」 |
| M1-3 | Q64 键 a | ✅ print 文字层 + P8 答案区「64. a — 승강 2차전 = 12 december, WK-stadion van Gwangju a」（末尾 a 即 L1 格式，见 §6） |
| M1-4 | Q118 键 B | ✅ P8「118. B — De return van de playoff is op 12 december」+ 选项「(A. 9 · B. 12)」 |
| M2-1 | Final B 比分（안양 1-0 광주） | ✅ print 文字层 1× |
| M2-2 | Final B 顺位（제주 7위(54점)） | ✅ print 文字层 1× |
| M2-3 | 대구 2-0 서울 이랜드 | ✅ `대구FC에 2대 0으로 졌어요` 在位 |
| T1 | `(지남)`→`(지난)` | ✅ `(지남)` 0 残留；P2「(지난)」已修正 |
| T2 | 승강语境无 13일残留 | ✅ print 文字层「no 13일 PO」 |
| 占位-1/2/3 | Final A、ACL/강등、AAA 本상 | ✅ 仍为预期占位（12-06 晚填入） |

## 5. 卡面目检（8/8，无溢出、无错位）

- P1：item 4/5 + 短讯 fix5 spots ✅
- P2：`(지난)` 已修正；김장/스키日期正确；gloss 框「기준 = criterium」（L4 一端，见 §6）✅
- P3：M3 电影句现在时可见，属携带（§6）；文化日历 12-09 청어 / 12-16 电影为将来时 ✅
- P4：Final B 框 + PO 段 + 赛程 12월 12일 + K리그 달력 + Q64 a ✅
- P5：본상占位框 ✅；M3 回归句现在时可见，属携带 ✅；「756개교」框在位（L3 已裁决，见 §6）
- P6：日期框「승강 2차전 – 12월 12일」；gloss 框「기준 = norm」（L4 另一端，见 §6）✅
- P7：无溢出；B1 段「아직 나오지 않은 결과를 예상으로 채우면 안 돼요. (6면)」在位（round1 观察 O2，已定性非阻塞）✅
- P8：Q118 `(A. 9 · B. 12)`；D「문장 만들기」Q133–136；答案 `55. 12` / `118. B` / `64. a`；150 答案完整；L1 尾随字母卡面可见（见 §6）✅

## 6. 缺陷与 round1 遗留逐项裁决

### 未修复的缺陷（2 项，阻塞定稿）

**L2 — ABSTRACT 与 P5 矛盾（轻）**
- `ABSTRACT.txt` 仍写：「…en de resultaten van de AAA zijn bekend…」（AAA 的结果已经公布）。
- 但 P5 正文 + P5「본상」占位框明说：人气奖 11-05 已定，**大奖（대상 등 본상）尚未公布**（「대상 등 본상 수상자는 아직 발표되지 않았어요. 인쇄 시점에 채워요。」）。
- 摘要是读者第一眼看到的版本，与正文直接矛盾。修复建议：把摘要改成与 P5 一致的表述（人气奖已定、本상待公布），或删去「结果已知」的断言。复核点：ABSTRACT.txt + 重渲染后 web/print SHA。

**L4 — 同一词 `기준` 两页两种译法（轻）**
- P2 gloss 框：`기준 = criterium`（卡面已确认）。
- P6 gloss 框：`기준 = norm`（卡面已确认）；P6 Q95 答案注释亦用 criterium（「95. 기준 — Het criterium voor het beste moment is de temperatuur」）。
- 同一词在同一期出现两种荷兰语译法，读者会以为是两个词。修复建议：全期统一为一译（criterium 与 norm 择一；Q95 注释与 P2/P6 gloss 一并改）。复核点：`content12.py:173`、`content56.py:161`、Q95 registry 注释、两页卡面。

### 已清零

| round1 项 | 本轮裁决 |
|---|---|
| **M1**（PO 日期 8 处 + 3 键） | ✅ 已清零（§4、§5、门禁全 true） |
| **M2**（Final B 占位） | ✅ 已清零（比分 + 顺位已填；Final A / ACL·강등仍为预期占位，TO-FILL #1/#2） |
| **L3**（756 所学校，无法验证） | ✅ **已裁决、非缺陷**——core fix5 §4 已裁决：756 为 11-09 时点快照的周级聚合数，与 NEIS 全量数据口径一致，非伪造。P5 卡面「756개교」+ 荷兰语注「cijfers van 756 scholen」与裁决一致，不再追。 |
| **L5**（.text.md 缺 P8 D 标题） | ✅ 已清零——门禁 textmd_and_content「P8 8 headings each once」「Q133-136 under D」全 true；P8 卡面 D「문장 만들기」Q133–136 在位 |
| 观察 O1/O2 | 非阻塞，无动作（round1 已定性） |

### 携带（非缺陷，三版统一口径）

- **M3 时态句**：与 ko-it/ko-ja 同一裁决——**携带 TO-FILL #4**，理由见 ko-ja 报告 §6（core-ko 两次定稿 + ko-it round1/round2 已裁决为顺延）。12-06 晚填入轮处理。
- **L1 尾随键字母**：本轮复核仍在位——`registry.json` Q43 注释末尾「…volgend jaar b」、Q44「…Cheonggyecheon d」、Q45「…9 december c」、Q46「…9 december a」、Q61「…onderste 6 b」、Q141「…wordt uitgereikt a」；P8 卡面答案区同样可见（「43. b — …volgend jaar b」「64. a — …Gwangju a」）。裁决：**core 级既有格式模式，非本版缺陷**——core-ko 印版本身即有同一格式（`43. b — …日b` 等），且 ko-it 定稿版同样存在；不阻塞定稿。建议日后在 core-builder 层统一处理（非本轮范围）。
- **KIT §9 指纹过期（内部文档）**：仍为 12-05 04:52 旧值（print 67,481,794 B / `d69f1196…`；web 3,710,933 B / `12409d15…`；text 41,826 B / `b04b1b32…`），与实测（§1）不符。产品本身正确，仅 KIT 未刷新；修复 L2/L4 重渲染时顺带更新。

## 7. 修复指引（给 fix agent）

1. L2：改 `ABSTRACT.txt`（AAA 表述与 P5 一致）——不涉及源码结构，改后重出 text 层即可；注意 ABSTRACT 有独立 SHA，KIT §9 一并更新。
2. L4：`content12.py:173` 与 `content56.py:161` 的 `기준` 译法统一 + Q95 registry 注释统一；重渲染后复核 P2/P6 卡面 gloss 框。
3. 复核：两处改完重跑本轮同款门禁（`run_gates_round2.py ko-nl`）+ 三产物 SHA 重量 + P2/P6/P8 卡面复看；通过后写 proofread-round3.md 定稿。

## 8. 携带项（12-06 晚填入轮，与 L2/L4 修复无关）

- Final A、ACL/강등、AAA 本상 填入后须再校对一轮。
- M3 时态句随 TO-FILL #4 填入轮处理。
