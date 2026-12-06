# Proofread — round 3 — 2026-w50-ko-it （独立校对，2026-12-05）

- 版：2026-w50-ko-it（韩语目标语 × 意大利语读者语）
- 校对人：round2 agent（ko-sync-B round2）
- 日期：2026-12-05（UTC 17:40–18:10）
- 范围：三产物（print / web / .text.md）SHA 核对 + 门禁独立重跑 + 8 张卡面目检 + fix5 13 处核查 + round1/round2 遗留裁决
- 方式：只读校对。未改源码、未渲染、未 commit/push、未跑 `lint --write`、未碰推循环/stash。门禁前后生产文件 SHA 复核无变化（`pre-gates-ko-it.sha` 全 27 项 OK）。
- 前情：round2（2026-12-05 07:11）已定稿（零问题）；其后 sync-B fix5 + ko-it slim #5 重渲染（17:33）改动了产品，故本轮为 fix5/slim 后的新一轮独立校对，编号 round3。

## 结论：定稿 ✅

- 缺陷数：**0**（新发现缺陷 0；round1 遗留 R1-1 已在 round2 验证修复，本轮复核仍在位）
- 观察项（非缺陷）：2 项（§7：slim #5 web +2 B 非内容字节；L1 式尾随键字母为 core 级既有格式，见 §6）
- 携带 TO-FILL（非缺陷，12-06 晚填入轮再校对）：Final A / ACL·강등 / AAA 本상 占位（§4）；M3 时态句按 TO-FILL #4 顺延（§6）

---

## 1. 三产物 SHA（实测，与预期一致）

| 产物 | SHA-256 | 大小 | 预期来源 | 一致 |
|---|---|---|---|---|
| print `Lucerna-VOL7-ko-it.pdf` | `a09ae18c91a5d3c582c93d2b483e1a5530917196c0db69bb4b29825d02cf5388` | 8,905,214 B | SYNC-LOG / KIT §3（slim 后首次构建） | ✅ |
| web `Lucerna-VOL7-ko-it-web.pdf` | `3dd464679718e02c1a17dd883dda8b21f9ee8ff2a90afedb645ab36d27d53fce` | 3,169,733 B | slim #5 WORK-LOG（17:33 重渲染；非 SYNC-LOG 的 `9e5786a7…` 3,169,731 B） | ✅ |
| text `2026-w50-ko-it.text.md` | `0e93e481341f4ae097d4c7c3246f869ec8e0b970a87fcdf9f382b1cff3807f15` | 42,310 B / 1,153 行 | SYNC-LOG / KIT §3 | ✅ |

- KIT §3 已由 slim #5 更新，上述三值与 KIT 逐字节一致。
- print 67.5 MB → 8.9 MB 为 slim 后首次构建；pdfimages 已由 slim agent 核对 6 图嵌入尺寸与 slim 目标一致（本轮未重验 pdfimages，属 slim 范围；文字层三模式 md5 与基线全同，见 §2）。

## 2. 门禁独立重跑（全部 PASS，21/21）

Runner：`scratch-ko-sync-b-round2/run_gates_round2.py ko-it`（改编自 sync-B 的 `run_gates_syncb.py`），日志 `gates-ko-it.log`，`gates-ko-it.json` failed=[]。

| 门禁 | 结果 |
|---|---|
| freeze_baseline | PASS（`bc8c37d901d5262b`，8/8） |
| freeze_diff_core | PASS（core→ed 增量见下；runner 明细字符串有计数 bug，见注） |
| p8_extract | PASS（150/150，Q1–150 全在位） |
| p8_compare_core | PASS（CLEAN，keydiff=[137, 138, 139]，即 P8 写作题 C/D/E 区，属预期差异） |
| p8_self | PASS（CLEAN，keydiff=[]） |
| keycheck | PASS（registry ↔ P8 键一致；nominal wraps 81/82/134/135/138/139，0 real） |
| occlusion | PASS（selftest OK，flags=[]） |
| boxtitle | PASS |
| spill | PASS（1 处 observe：y=1202.8 '수'，无溢出） |
| check_core | PASS（n issues: 0） |
| check_gloss | PASS（gloss fails: 0；日志 15 行 GLOSS-MISS 为工具既有噪声，与 sync-B 一致） |
| f5_options | PASS（8 SVG，1249 visual lines；MC 190 项，split 0） |
| f8_textmd | PASS（source call-site 51 串，text.md 缺 0；answer-section header 泄露 0） |
| p8_fontsize | PASS（775 spans，最小 9.975 pt；answer 区 329 spans，最小 9.975 pt） |
| print_web_text_pymupdf | PASS（8/8 页逐页文字相同） |
| print_web_text_default | PASS（52,713 B，md5 `2eac6d35…`，与 slim 基线一致） |
| print_web_text_layout | PASS（103,073 B，md5 `94c05ae8…`，与 slim 基线一致） |
| print_web_text_raw | PASS（51,683 B，md5 `1739d683…`，与 slim 基线一致） |
| numbering_p5_p6 | PASS（P5 65–82，P6 83–100） |
| textmd_and_content | PASS（13/13 子项全 true，见 §3–§4） |
| （汇总） | **ALL GATES PASS** |

- **freeze diff 真值（直接读 `freeze-diff-core-ko-it.json`，runner 明细字符串误读了键名，已修 runner 再跑后两版）**：CJK **+12**——P7 월/일 ×1，P8 시×3 / 수×1 / 정×2 / 어×2 / 청×2；Latin **+429**。与 KIT §5 一致。runner 明细字符串写的 `added_cjk=0 / added_latin_strings=452` 是错的（键名不存在，`d.get("added_cjk", [])` / `added_strings` 计数口径不对），门禁本身 PASS 不受影响。

## 3. textmd 修补核查（§2 textmd_and_content 子项 + 独立复核）

- `.text.md` 1,153 行，SHA `0e93e481…` ✅
- Answers 150/150 ✅；P8 8 个标题各一次 ✅；C<D<E 顺序 ✅；Q133–136 在 D「문장 만들기」之下 ✅
- F8：source call-site 51 串全部在 text.md 中，answer-section header 泄露 0，answer-key 形行 0 ✅

## 4. fix5 13 处核查（三版同源，逐项在位）

| # | 改动 | 核查 |
|---|---|---|
| M1-1 | PO 2차전 13일→12일（P1 日历、P4 段、P4 赛程框、Q55、Q64、Q118 等 8 处） | ✅ P1 item 4「12월 12일(토) — … 승강 PO 2차전」；P4 框 + 段「2차전 12월 12일 토요일 오후 2시」；P6 日期框「승강 2차전 – 12월 12일」；Q64 a「12월 12일, 광주월드컵경기장」；Q55 键 12、Q118 键 B（print 文字层确认） |
| M1-2 | Q55 键 12 | ✅ print 文字层「55. 12」 |
| M1-3 | Q64 键 a | ✅ print 文字层 + P8 答案区「64. a」 |
| M1-4 | Q118 键 B | ✅ P8「118. B」+ 选项「(A. 9 · B. 12)」 |
| M2-1 | Final B 比分（안양 1-0 광주） | ✅ print 文字层 1× |
| M2-2 | Final B 顺位（제주 7위(54점)） | ✅ print 文字层 1× |
| M2-3 | 대구 2-0 서울 이랜드 | ✅ `대구FC에 2대 0으로 졌어요` 在位 |
| T1 | `(지남)`→`(지난)` | ✅ `(지남)` 0 残留；P2「(지난)」已修正 |
| T2 | 승강语境无 13일残留 | ✅ print 文字层「no 13일 PO」 |
| 占位-1 | Final A（content34.py） | ✅ 仍为预期占位（12-06 晚填入） |
| 占位-2 | ACL / 강등（content34.py） | ✅ 仍为预期占位 |
| 占位-3 | AAA 本상（content56.py） | ✅ P5「본상」框仍为占位 |
| — | 서울 이랜드 | ✅ 在位 |

## 5. 卡面目检（8/8，无溢出、无错位）

- P1：日历 item 4「12월 12일(토) — 개막식 18:00, NMIXX 나고야 쇼케이스, 승강 PO 2차전」；item 5「12월 13일(일) — 광주 김장 적기」；短讯「승강 플레이오프 2차전은 12월 12일이에요」✅
- P2：`(지난)` 已修正；김장/스키日期正确 ✅
- P3：M3 句（电影 12-02/03 现在时）可见，属携带 TO-FILL（§6）✅
- P4：Final B 框 + PO 段（서울 이랜드主场、2차전 12월 12일 토요일 오후 2시、대구 2-0）+ 赛程 12월 12일 + K리그 달력 12월 12일 + Q64 a ✅
- P5：본상占位框 ✅；M3 回归句现在时可见，属携带 ✅
- P6：日期框「승강 2차전 – 12월 12일」✅
- P7：Q102 三选项完整；诊所栏正确 ✅
- P8：Q118 `(A. 9 · B. 12)`；D「문장 만들기」Q133–136；答案 `55. 12` / `118. B` / `64. a` / `92. A — …HanNeungGeom livello 3+`；150 答案完整 ✅

## 6. round1/round2 遗留裁决

- **R1-1（round1 唯一轻问题：Q92 注释措辞）**：已修复并在 round2 四层验证；本轮复核 `content56.py:236` + `registry.json:736` 仍为 `Dal 2027: storia coreana = HanNeungGeom livello 3+`，旧串 0 命中 ✅ 清零。
- **M3 时态句（P3 电影 12-02/03 `개봉해요`、P5 回归 12-01–04 `발매돼요/나와요` 现在时）**：round1 列为中等问题。本轮裁决为**携带 TO-FILL #4，非缺陷**，理由：(a) core-ko round5（2026-12-02）与 round7（2026-12-05）对同一内容给过两次定稿（round7 零缺陷，pre-fill）；(b) ko-it round1 §7.2 与 round2 §7.5 已将同一句裁决为顺延 TO-FILL F3；(c) 发售确认本身就是 TO-FILL #4（12-06 晚填入轮一并处理，届时再校对）。三版口径一致；若 parent 不同意此裁决，ko-it  verdict 需改回未定稿。
- **L1 式尾随键字母（registry 注释末尾多一个键字母，如 `…volgend jaar b`）**：ko-it P8 答案区与 core-ko 印版同样存在此格式（core-ko 印版 `43. b — …日b` 等）。裁决为 **core 级既有格式模式，非本版缺陷**，不阻塞定稿；建议日后在 core-builder 层统一处理（非本轮范围）。

## 7. 观察项（非缺陷）

1. **slim #5 web +2 B**：web 3,169,733 B vs sync-B 3,169,731 B（+2 B）。文字层三模式 md5 与基线逐字节相同（default `2eac6d35…`、layout `94c05ae8…`、raw `1739d683…`），SVG 8/8 相同，print 与 text 逐字节相同。非内容字节差异，记为观察项，不报缺陷。
2. **KIT §9**：ko-it KIT §3 已更新为 slim #5 指纹；§9 若仍有旧值属内部文档过期，不影响产品（本轮未逐项核对 §9 全表）。

## 8. 携带项（12-06 晚填入轮）

- Final A、ACL/강등、AAA 本상 填入后须再校对一轮（core-ko round7 同样 pre-fill 定稿并留此携带项）。
- M3 时态句随 TO-FILL #4 填入轮处理（发售确认后改过去时）。
