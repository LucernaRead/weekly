# Proofread — round 4 — 2026-w50-ko-it（独立校对，2026-12-05）

- 版：2026-w50-ko-it（韩语目标语 × 意大利语读者语）
- 校对人：W50 it-pt round3 + ko-it 校对 agent（本轮）
- 日期：2026-12-05（UTC 17:34–18:3x）
- 范围：三产物（print / web / .text.md）SHA 核对 + sync-B fix5 核查 + 门禁独立重跑 + 8 张卡面目检 + round1/round2 遗留裁决
- 方式：只读校对。未改源码、未渲染、未 commit/push、未跑 `lint --write`、未碰推循环/stash。
- 编号说明：本轮任务书称首轮，但 `proofread-round1.md`（04:39）、`proofread-round2.md`（07:11）已存在，按“同名写下一序号”规则本轮应为 round3；**校对进行中（17:48 UTC）另一并行 agent（ko-sync-B round2）已落盘 `proofread-round3.md`，故本轮写为 round4**，不覆盖他人报告。本轮为与 round3 完全独立的第二轮验证（不同门禁 runner、独立目检、独立 registry 比对），结论与 round3 一致，互相印证。
- 前情：round2（07:11）已定稿（零问题，胖产物 67 MB）；其后 core-ko fix5（13:02–13:07）+ ko-sync-B（14:57–15:02）+ slim #5 重渲染（17:16–17:33）改动了产品，故本轮为 fix5/sync-B/slim 后的新一轮独立校对。

## 结论：定稿 ✅

- 缺陷数：**0**（新发现缺陷 0；round1 遗留 R1-1 已在 round2 验证修复，本轮复核仍在位；sync-B fix5 全部在位）
- 观察项（非缺陷）：3 项（§7：web +2 B 非内容字节；KIT 文档滞后；L1 式尾随键字母为 core 级既有格式）
- 携带 TO-FILL（非缺陷，12-06 晚填入轮再校对）：Final A / ACL·강등 / AAA 本상 占位 + M3 时态句（§4、§6）

---

## 1. 三产物 SHA（实测，与 slim #5 / KIT §3 一致）

| 产物 | SHA-256 | 大小 | 预期来源 | 一致 |
|---|---|---|---|---|
| print `Lucerna-VOL7-ko-it.pdf` | `a09ae18c91a5d3c582c93d2b483e1a5530917196c0db69bb4b29825d02cf5388` | 8,905,214 B | SYNC-LOG / KIT §3（slim 后首次构建） | ✅ |
| web `Lucerna-VOL7-ko-it-web.pdf` | `3dd464679718e02c1a17dd883dda8b21f9ee8ff2a90afedb645ab36d27d53fce` | 3,169,733 B | slim #5 WORK-LOG（17:33 重渲染） | ✅ |
| text `2026-w50-ko-it.text.md` | `0e93e481341f4ae097d4c7c3246f869ec8e0b970a87fcdf9f382b1cff3807f15` | 42,310 B / 1,153 行 | SYNC-LOG / KIT §3 | ✅ |

- print 与 15:45 基线逐字节相同；web 与 15:45 基线差 +2 B（见 §7 观察项 1）；text 与基线逐字节相同。
- assets 249,097 B，瘦身仍在。
- 插仓 commit 实测：按 10:26 既定口径（production-allowed + web + text + md/index.json，index.json 按 5,000 B 估）= **3,695,869 B ≤ 5,000,000 B**，余量约 1.3 MB；slim 日志口径（index.json 按实测约 1,941 B）= 3,692,810 B。两种口径均过门。
- print 67.5 MB → 8.9 MB 为 slim 后首次构建；pdfimages 嵌入尺寸已由 slim agent 核对（本轮未重验，属 slim 范围；文字层三模式 md5 与基线全同，见 §2）。

## 2. 门禁独立重跑（全部 PASS）

Runner：`scratch-it-pt-ko-it-round3-1/run-gates-ko-it-r3.py`（改编自 sync-B 的 `run_gates_syncb.py`，仅改 scratch 路径），日志 `gates-ko-it-r3.log`，结果 `gates-slim.json`（RC=0）。

| 门禁 | 结果 |
|---|---|
| freeze_baseline | PASS（8/8 逐字节相同） |
| freeze_diff_core | PASS（rc=0；CJK +12，Latin +429，与 KIT §5 一致） |
| p8_extract | PASS（150/150） |
| p8_compare_core | PASS（CLEAN，keydiff=[137, 138, 139]，写作题翻译豁免，与 round2 一致） |
| occlusion | PASS（selftest OK，flags=0） |
| boxtitle | PASS（95 标题，1,110 正文行，0 DEFECT） |
| spill | PASS（53 框，390 候选，390 OBSERVE，0 SPILL） |
| check_core | PASS（gloss fails 0，P7 短语 8/8，orphan 0） |
| check_gloss | PASS（rc=0；11 处 GLOSS-MISS 为已知误报集：说明行 ×8、`사회를 보다`、`다음 주`、`방청 신청`，与 round1/round2 一致） |
| print/web 文字层（PyMuPDF 逐页） | PASS（8/8 页相同，83,144 B） |
| print/web 文字层（pdftotext 三模式） | PASS（default `2eac6d35…`、layout `94c05ae8…`、raw `1739d683…`，与 15:45 基线全同） |
| p8_fontsize | PASS（775 spans，最小 9.975 pt，print/web 一致） |
| SVG | PASS（8/8 与 15:45 基线 `svg-before.sha` 相同；cards p1–p3 与 `before-cards/` 逐字节相同） |

## 3. sync-B fix5 核查（全部在位，三版同源）

core-ko fix5（2026-12-05 13:02–13:07，round7 定稿 pre-fill）→ ko-sync-B（14:57–15:02）同步入 ko-it。逐项核查（print 文字层 `-layout` + 卡面）：

| # | 改动 | 核查 |
|---|---|---|
| F5-1 | PO 2차전 13일→12일（P1 日历、P4 段、P4 赛程框、P6 日期框、Q55、Q64、Q118） | ✅ print 文字层 `12월 12일` ×24；P1 item 4、P4 段 + 赛程框、P6 日期框、Q55 键 12、Q64 a、Q118 键 B 全部在位 |
| F5-2 | Final B 比分填入（안양 1-0 광주、제주 3-0 부천、김천 4-1 포항） | ✅ P4 Final B 框三行全部在位（`-layout` 文本 + P4 卡面） |
| F5-3 | Final B 最终顺位（제주 7위(54점)、안양 8위(53점)、포항 9위(45점)、김천 10위(44점)、부천 11위(33점)、광주 12위(29점)） | ✅ P4 Final B 框在位 |
| F5-4 | 对手战绩：서울 이랜드 12월 5일 K리그2 PO 决赛 0-2 负于 대구FC，대구FC 1 年后重返 K리그1 | ✅ P4 段 “대구FC에 2대 0으로 졌어요… 1년 만에 K리그1으로 돌아가요” 在位 |
| F5-5 | `(지남)`→`(지난)` | ✅ print 文字层 `(지난)` ×1、`(지남)` 0；P2 卡面同文 |
| F5-6 | Q55 键 13→12 | ✅ print 文字层 `55. 12` ×1；P8 答案区同文 |
| F5-7 | Q64 选项 a 12월 12일 | ✅ print 文字层 + P8 答案区 `64. a` 在位；P4 卡面 Q64 a “12월 12일, 광주월드컵경기장” |
| F5-8 | Q118 `(A. 9 · B. 12)` | ✅ print 文字层 + P8 答案区 `118. B` 在位 |
| F5-9 | textmd.py 顶栏去重补丁（11 个标题恢复，P8 `D 문장 만들기` 等；546→558 项） | ✅ text.md 1,153 行；`D 문장 만들기` 在 text.md 第 1073 行 + P8 卡面 |

同步性复核（freeze-diff 与 round2 对比）：p4 增/删集相同；CJK 总数 core 1098→1147 / edition 982→1031（各 +49 = Final B 填入逐字相同）；p8 集差恰为 Q55 修复（`55. 13 —`→`55. 12 —`）；p5/p6 集差仅为版式/计数碎片（core 重渲染重排所致 masthead 串与数字 token），Latin 增量不变（44/28），CJK 增量 0。**结论：ko-it 与当前 core-ko（fix5）同步，无内容漂移。**

注：ko-it KIT 头部仍引 fix3 时期 core 指纹（print `f201ae45…` 68,917,765 B），而磁盘上当前 core-ko print 为 fix5 后 `de73bbd2…` 68,918,938 B、web `3c1dde0d…` 3,993,121 B——为 KIT 文档滞后，非产品缺陷（见 §7 观察项 2）。

## 4. round1/round2 遗留裁决（全部清零）

| 项 | 内容 | 本轮复核 |
|---|---|---|
| R1-1 | Q92 注释措辞自指（`livello 3+ storia coreana`） | ✅ 修复在位。新注 `Dal 2027: storia coreana = HanNeungGeom livello 3+` 在 print + web + registry（`registry.json:736`）三处；旧注 0 命中（print/web/registry 全查）；P8 答案区 `92. A — Dal 2027: storia coreana = HanNeungGeom livello 3+` ✅ |
| M3 时态句 | P3 电影 12-02/03 `개봉해요`、P5 回归 12-01–04 `발매돼요/나와요` 现在时 | 携带 TO-FILL #4，非缺陷（见 §6）。round1 §7.2 与 round2 §7.5 已作同一裁决；core-ko round7（2026-12-05）对同一内容 pre-fill 定稿。发售确认后改过去时，随 12-06 晚填入轮一并处理，届时再校对。 |

## 5. 150 题重推

- registry ↔ P8 键比对：**149/150 一致**，唯一差异 Q150（registry 为描述性标签 `(compito libero — testo modello qui sotto)`，P8 印为 `✓`）——已知名义项，与 round1/round2 一致。
- text.md 答案：宽松解析 **150/150，missing []**（门禁脚本正则计 142，缺 [1,11,29,47,65,83,101,113]，为已知正则局限——页组首题带 `— N. ` 前缀）。
- p8_compare CLEAN，keydiff=[137,138,139]（写作题翻译豁免）。
- 抽查重推：Q55 键 12、Q64 键 a、Q118 键 B（§3）；Q92 键 A（§4）；Q150 模范文本 156 字（P8 卡面标注；与 round2 一致）。
- 日期/星期：text.md 逐字节未变，round1/round2 已用 `date -d`（Asia/Seoul；round1 已指出任务书的 `Europe/Seoul` 为无效 IANA 时区）全量核实，沿用；本轮抽查 P1 日历（7–13 日）与 P8 答案区日期键一致，无矛盾。

## 6. TO-FILL 占位（全部为预期占位，非缺陷）

- print 文字层 `TO-FILL` 0、`TODO/FIXME` 0、`VOL.6/W49` 0（ko-it 占位为韩语框内文字，不含 `TO-FILL` 字面串，与 round2 一致）。
- 携带占位 3 处（12-06 晚填入轮）：Final A（P4 “12월 6일 파이널A — 점수와 순위는 인쇄 시점에 채워요”）、ACL/강등（P4 同框）、AAA 本상（P5 “대상 등 본상 수상자는 아직 발표되지 않았어요. 인쇄 시점에 채워요”）——P4/P5 卡面均已目检确认。
- M3 时态句随 TO-FILL #4 顺延（§4）。

## 7. 卡面目检（8/8，无溢出、无错位）

cards/（2026-12-05 17:27，1950×2700）逐张全尺寸目检：

- P1：日历 item 4 “12월 12일(토) — … 승강 PO 2차전”、item 5 “12월 13일(일) — 광주 김장 적기”；短讯 “승강 플레이오프 2차전은 12월 12일이에요”；图书馆照片清晰；页脚 Pagina 1 di 8。
- P2：`(지난)` 已修正；김장 적기 강릉 12월 12일 / 광주 12월 13일；김치照片清晰；页脚无误。
- P3：圣诞灯光照片清晰；12 月文化日历完整；Q43–46 匹配题在位。
- P4：Final B 框（比分 + 顺位）+ PO 段（서울 이랜드、2차전 12월 12일 토요일 오후 2시、대구 2-0）+ 赛程框 12월 12일 + K리그 달력 12월 12일 + Q64 a 全部可见；老队照清晰；Final A 占位框在位。
- P5：AAA 本상占位框在位；Q65–82 完整；页脚无误。
- P6：概率表 50/40/10、40/40/20；日期框 “승강 2차전 – 12월 12일”；Q83–100 完整。
- P7：Q102 三选项完整；诊所栏四项正确；김치大图清晰；读者来信 + 意大利语披露注在位。
- P8：Q113–150 + 答案 1–150 全附录 + Q150 模范文本 + 滑雪照片清晰；`55. 12`、`64. a`、`92. A — …HanNeungGeom livello 3+`、`118. B`、`D 문장 만들기`（Q133–136）全部可见；页脚 Pagina 8 di 8。

## 8. 观察项（非缺陷，不阻塞定稿）

1. **slim #5 web +2 B**：web 3,169,733 B vs sync-B 基线 3,169,731 B。文字层三模式 md5 与基线逐字节相同，SVG 8/8 相同，print 与 text 逐字节相同。非内容字节差异（无 CreationDate/ModDate/ID 元数据，疑为字体子集化字节序），记为观察项。与并行 round3 §7 第 1 项一致。
2. **KIT 文档滞后**（产品无问题，协调员入仓前刷新 KIT 即可，无需重渲染/重校对）：
   - KIT 头部 “源核心指纹”仍引 fix3 时期 core-ko（print `f201ae45…`），当前 core-ko 为 fix5（print `de73bbd2…`，见 §3 注）。
   - KIT §5 门禁节仍引 fix1 时期数值（print 67,481,029 B 等）；§3 指纹已由 slim #5 更新为最新值。
   - KIT 头部状态行仍写 “fix1 已落地……须 round2 从头全量校对（另派）”——round2（07:11）已定稿，其后又经 sync-B + slim #5 + 本轮 round4，该行已过期。
   - 先例：round2 在 KIT §5 滞后状态下给出定稿；SOP 定稿标准为“独立整轮校对零发现 + 几何遮挡零旗标”，KIT 刷新不属于产品门禁。
3. **L1 式尾随键字母**：P8 答案区个别注释末尾多一个键字母（如 `43. b — 서울라이트 광화문 = 11 dic.–10 genn. b`）。已核实 core-ko 印版本身同样存在（core P8 `43. b — …日b`），为 core 级既有格式模式，非本版缺陷；建议日后在 core-builder 层统一处理（非本轮范围）。与并行 round3 §6 裁决一致。

## 9. 携带项（12-06 晚填入轮）

- Final A、ACL/강등、AAA 本상 填入后须再校对一轮（core-ko round7 同样 pre-fill 定稿并留此携带项）。
- M3 时态句随 TO-FILL #4 填入轮处理（发售确认后改过去时）。
