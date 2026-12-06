# Proofread — round 2 — 2026-w50-ko-ja （独立校对，2026-12-05）

- 版：2026-w50-ko-ja（韩语目标语 × 日语读者语）
- 校对人：round2 agent（ko-sync-B round2）
- 日期：2026-12-05（UTC 17:40–19:10）
- 范围：三产物（print / web / .text.md）SHA 核对 + 门禁独立重跑 + 8 张卡面目检 + fix5 13 处核查 + round1 遗留逐项裁决
- 方式：只读校对。未改源码、未渲染、未 commit/push、未跑 `lint --write`、未碰推循环/stash。门禁前后生产文件 SHA 复核无变化（`pre-gates-ko-ja.sha` 全 27 项 OK）。
- 前情：round1（2026-12-05）未定稿（M1/M2/M3 + 观察 a–d）；其后 sync-B fix5 修了 M1/M2，本轮为 fix5 后的复核。

## 结论：定稿 ✅（pre-fill）

- 缺陷数：**0**（新发现缺陷 0；round1 的 M1、M2 已清零；M3 裁决为携带 TO-FILL，见 §6）
- 观察项（非缺陷）：2 项（§7：KIT §4 一处漏改 + §9 指纹过期，均为内部文档；ABSTRACT 措辞偏模糊，见 §7）
- 携带 TO-FILL（非缺陷，12-06 晚填入轮再校对）：Final A / ACL·강등 / AAA 本상 占位（§4）；M3 时态句按 TO-FILL #4 顺延（§6）

---

## 1. 三产物 SHA（实测，与 SYNC-LOG 一致）

| 产物 | SHA-256 | 大小 | 一致 |
|---|---|---|---|
| print `Lucerna-VOL7-ko-ja.pdf` | `3158a35e7f1a10d36e43dd0d0aa74fbffd899540b860e64d9759cf84d98a4f1b` | 72,992,117 B | ✅ |
| web `Lucerna-VOL7-ko-ja-web.pdf` | `f186b9e81017f5165172d5f7e91828022301c83fb0d02e99b027fe83655d142c` | 4,129,652 B | ✅ |
| text `2026-w50-ko-ja.text.md` | `f57d32001ccca18c8a032040ac6712dfbb1c1caac5db032d8bfbe9b12cf9fa78` | 42,516 B / 1,153 行 | ✅ |

## 2. 门禁独立重跑（全部 PASS，21/21）

Runner：`scratch-ko-sync-b-round2/run_gates_round2.py ko-ja`，日志 `gates-ko-ja.log`，`gates-ko-ja.json` failed=[]。

| 门禁 | 结果 |
|---|---|
| freeze_baseline | PASS（`841f09ed6b486df8`，8/8） |
| freeze_diff_core | PASS（core→ed 增量见下） |
| p8_extract | PASS（150/150，Q1–150 全在位） |
| p8_compare_core | PASS（CLEAN，keydiff=[137, 138, 139]，即 P8 写作题 C/D/E 区，属预期差异） |
| p8_self | PASS（CLEAN，keydiff=[]） |
| keycheck | PASS（registry ↔ P8 键一致；nominal wraps，0 real） |
| occlusion | PASS（selftest OK，flags=[]） |
| boxtitle | PASS |
| spill | PASS（8 处 observe，最大 y=1231.2 '있어요'，无溢出） |
| check_core | PASS（n issues: 0） |
| check_gloss | PASS（gloss fails: 0） |
| f5_options | PASS（8 SVG，1241 visual lines） |
| f8_textmd | PASS（source call-site 51 串，text.md 缺 0；answer-section header 泄露 0） |
| p8_fontsize | PASS（1,345 spans） |
| print_web_text_pymupdf | PASS（8/8 页逐页文字相同） |
| print_web_text_default | PASS（53,642 B，md5 `154ee07d…`） |
| print_web_text_layout | PASS（97,780 B，md5 `0f22ac9c…`） |
| print_web_text_raw | PASS（52,504 B，md5 `57ac0d5b…`） |
| numbering_p5_p6 | PASS（P5 65–82，P6 83–100） |
| textmd_and_content | PASS（13/13 子项全 true，见 §3–§4） |
| （汇总） | **ALL GATES PASS** |

- **freeze diff 真值（直接读 `freeze-diff-core-ko-ja.json`）**：CJK **+2,893**（P1 99 / P2 226 / P3 190 / P4 141 / P5 230 / P6 137 / P7 295 / P8 1,575——P8 为完整日语答案文本），Latin **+11**。与 KIT 预期量级一致（CJK ~2,893–2,898，Latin ~13；Latin 实测 11，差 2 为 fix5 修正串口径，不影响 PASS）。

## 3. textmd 修补核查

- `.text.md` 1,153 行，SHA `f57d3200…` ✅
- Answers 150/150 ✅；P8 8 个标题各一次 ✅；C<D<E 顺序 ✅；Q133–136 在 D「문장 만들기」之下 ✅
- F8：source call-site 51 串全部在 text.md 中，answer-section header 泄露 0，answer-key 形行 0 ✅

## 4. fix5 13 处核查（三版同源，逐项在位）

| # | 改动 | 核查 |
|---|---|---|
| M1-1 | PO 2차전 13일→12일（8 处） | ✅ P1 item 4/5 + 短讯；P4 框/段/赛程/달력；P6 日期框「昇降 2차전 – 12월 12일」 |
| M1-2 | Q55 键 12 | ✅ print 文字层「55. 12 — 昇降プレーオフ第2戦は12月12日」 |
| M1-3 | Q64 键 a | ✅ print 文字层 + P8 答案区「64. a」 |
| M1-4 | Q118 键 B | ✅ P8「118. B」+ 选项「(A. 9 · B. 12)」 |
| M2-1 | Final B 比分（안양 1-0 광주） | ✅ print 文字层 1× |
| M2-2 | Final B 顺位（제주 7위(54점)） | ✅ print 文字层 1× |
| M2-3 | 대구 2-0 서울 이랜드 | ✅ `대구FC에 2대 0으로 졌어요` 在位 |
| T1 | `(지남)`→`(지난)` | ✅ `(지남)` 0 残留；P2「(지난)」已修正 |
| T2 | 승강语境无 13일残留 | ✅ print 文字层「no 13일 PO」 |
| 占位-1/2/3 | Final A、ACL/강등、AAA 本상 | ✅ 仍为预期占位（12-06 晚填入） |

## 5. 卡面目检（8/8，无溢出、无错位）

- P1：item 4/5 + 短讯 fix5  spots ✅
- P2：`(지난)` 已修正 ✅
- P3：M3 电影句现在时可见，属携带（§6）；文化日历 12-09 청어 / 12-16 电影为将来时 ✅
- P4：Final B 框 + PO 段 + 赛程 12월 12일 + K리그 달력 + Q64 a ✅
- P5：본상占位框 ✅；M3 回归句现在时可见，属携带 ✅
- P6：日期框「승강 2차전 – 12월 12일」✅
- P7：spill-observe `」` 目检无问题，无溢出 ✅
- P8：Q118 `(A. 9 · B. 12)`；D「문장 만들기」Q133–136；答案 `55. 12` / `118. B` / `64. a`；150 答案完整 ✅

## 6. round1 遗留逐项裁决

| round1 项 | 本轮裁决 |
|---|---|
| **M1**（PO 日期 8 处 + Q55/Q64/Q118 键） | ✅ **已清零**——fix5 全在位（§4、§5、门禁 textmd_and_content 全 true） |
| **M2**（Final B 4 占位） | ✅ **已清零**——比分 + 顺位已填入（§4）；Final A / ACL·강등仍为预期占位，属 TO-FILL #1/#2，12-06 晚填入 |
| **M3**（P3 电影 / P5 回归现在时 → 过去时） | **携带 TO-FILL #4，非缺陷**——本轮三版统一裁决，理由：(a) core-ko round5（2026-12-02）与 round7（2026-12-05）对同一内容给过两次定稿（round7 零缺陷，pre-fill）；(b) ko-it round1 §7.2 与 round2 §7.5 已将同一句裁决为顺延 TO-FILL F3；(c) 发售确认本身就是 TO-FILL #4（12-06 晚填入轮一并处理，届时再校对）。grep 全版确认：`개봉했어요/발매됐어요/나왔어요` 0 命中（仍为现在时），12-09 청어与 12-16 电影为将来时，未动。若 parent 不同意此裁决，ko-ja verdict 需改回未定稿。 |
| 观察 (a)–(d) | 非阻塞，无动作（round1 已定性） |
| KIT §9 过期 | 见 §7 观察项 2（内部文档，不影响产品） |
| L1 式尾随键字母（registry 注释末尾多一个键字母） | 与 ko-it/ko-nl 同一裁决：**core 级既有格式模式，非本版缺陷**（core-ko 印版本身即有，如 `43. b — …日b`）；不阻塞定稿，建议日后 core-builder 层统一处理 |

## 7. 观察项（非缺陷）

1. **KIT §4 一处漏改（内部文档）**：§2 P4 + §6 TO-FILL #1/#2 已更新（次回合 12-12、对手首尔衣恋、填入备注）✅；但 §4 trend 段第 108 行仍写「次回合 12-13 周日 14:00」。产品本身正确，仅 KIT 内部段落过期。建议 sync-B 下次更新 KIT 时顺带改掉。
2. **KIT §9 指纹过期（内部文档）**：仍为 12-01 旧值（print 72,990,861 B / `f10cd9d8…`；web 4,125,877 B / `76a5a25e…`；text 42,178 B / `bdab564c…`），与实测（§1）不符。产品本身正确，仅 KIT 未刷新。
3. **ABSTRACT 措辞偏模糊（非缺陷，记录而已）**：日语摘要写「AAA授賞式の結果」——授赏式确已举行且人气奖已定，措辞可解为授赏式的结果，不构成 ko-nl L2 式的 flat contradiction（ko-nl 摘要直写「de resultaten … zijn bekend」而 P5 明说本상未公布）。本轮不报为缺陷；若要收紧，可在 12-06 填入轮把摘要改成与 P5 一致的表述（人气奖已定、本상未公布）。

## 8. 携带项（12-06 晚填入轮）

- Final A、ACL/강등、AAA 本상 填入后须再校对一轮（core-ko round7 同样 pre-fill 定稿并留此携带项）。
- M3 时态句随 TO-FILL #4 填入轮处理（发售确认后改过去时）。
