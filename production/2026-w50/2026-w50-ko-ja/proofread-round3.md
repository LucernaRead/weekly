# Proofread — round 3 — 2026-w50-ko-ja （瘦身后重校，2026-12-05）

- 版：2026-w50-ko-ja（韩语目标语 × 日语读者语）
- 校对人：round3 agent（ko-ja slim 后重校）
- 日期：2026-12-05（UTC 20:40–21:10 左右）
- 范围：瘦身后三产物 SHA 核对 + 瘦身核验独立复核（文字层 md5、渲染差、原图/母带）+ 门禁独立重跑 + 150 题键独立重推 + 8 张卡面目检 + fix5/round1 遗留复核
- 方式：只读校对。未改源码、未渲染产品、未 commit/push、未跑 `lint --write`、未碰推循环/stash/ledger/run-log、未碰渲染锁。门禁前后三产物 SHA 复核无变化（`gates-round3.json` products_pre == products_post）。
- 前情：round2（2026-12-05）对瘦身前产品给过定稿（pre-fill）；其后瘦身落地（6 图 A4×150 PPI q80，assets 12.7MB → 245KB）+ 重渲染，本轮为瘦身后产品的全量重校。

## 结论：定稿 ✅（pre-fill）

- 缺陷数：**0**（新发现缺陷 0；瘦身未引入任何文字/内容变化；round2 的定稿结论在瘦身后产品上完整复核通过）
- 观察项（非缺陷）：1 项（§7：ABSTRACT 措辞偏模糊，round2 已记录，本轮未变）
- 携带 TO-FILL（非缺陷，12-06 晚填入轮再校对）：Final A / ACL·강등 / AAA 本상 占位（§4）；M3 时态句按 TO-FILL #4 顺延（§6）

---

## 1. 三产物 SHA（实测，与任务令给定值逐项一致）

| 产物 | SHA-256 | 大小 | 与任务令 |
|---|---|---|---|
| print `Lucerna-VOL7-ko-ja.pdf` | `16573b7ee69921b9b56d5353a051aad7b85fbee33b2c4b76a92aba8ba6712da5` | 14,415,102 B | ✅ 一致（旧 72,992,117 B `3158a35e…` 已取代） |
| web `Lucerna-VOL7-ko-ja-web.pdf` | `2fdc4734b2ae1145cfd1a8822a735ff92ee33008c7aa88d1abb9e945079fec0e` | 3,585,998 B | ✅ 一致（旧 4,129,652 B `f186b9e8…` 已取代） |
| text `2026-w50-ko-ja.text.md` | `f57d32001ccca18c8a032040ac6712dfbb1c1caac5db032d8bfbe9b12cf9fa78` | 42,516 B / 1,153 行 | ✅ 一致（未变） |

## 2. 门禁独立重跑（全部 PASS）

Runner：`scratch-ko-ja-round3/run_gates_round3.py`，日志 `gates-round3.log`，`gates-round3.json`。

| 门禁 | 结果 |
|---|---|
| freeze_baseline | PASS（8/8 SVG 逐字节复现；8 个 SHA 与 KIT §9 瘦身后值一致） |
| freeze_diff_core | PASS（CJK +2,893，Latin +11，与 round2 逐项相同：P1 99 / P2 226 / P3 190 / P4 141 / P5 230 / P6 137 / P7 295 / P8 1,575） |
| p8_extract | PASS（150/150，Q1–150 全在位） |
| p8_compare_core | PASS（CLEAN，keydiff=[137, 138, 139]，见 §5 裁决） |
| p8_self | PASS（CLEAN，keydiff=[]） |
| keycheck | PASS（registry 150 条 ↔ P8 键一致；Q150 见 §5 注记，属表示差异非不匹配） |
| occlusion | PASS（自检 6 类全触发，flags=0；EDGE 类含在内） |
| boxtitle | PASS（88 titles，1208 body lines，0 DEFECT，0 OBSERVE） |
| spill | PASS（53 boxes，405 candidates，0 SPILL，405 OBSERVE；最大 y=1231.2 '있어요'，与 round2 同值） |
| check_core | PASS（phrases verbatim，orphan 0；日期星期全对：12-07 周一、12-09 周三、12-11 周五、12-12 周六、12-13 周日） |
| check_gloss | PASS（gloss fails 11，为韩语指示句缺日语 gloss 的既有项，文字未变故与瘦身无关） |
| print_web_text_pymupdf | PASS（8/8 页逐页文字相同，文字 86,323 B 两版相等） |
| print_web_text_default/layout/raw | PASS（三模式 md5 见 §3，print 与 web 交叉一致） |
| p8_fontsize | PASS（print/web 均为最小 9.975 pt，1,345 spans） |
| textmd_answers | PASS（修正正则后 150/150；见 §5 注记） |
| numbering / fix-checks | PASS（text.md 标题行一致；print 文本无 TO-FILL/TODO/FIXME、无 VOL.6/W49 泄漏） |
| （汇总） | **ALL GATES PASS** |

## 3. 瘦身核验独立复核（SLIM-LOG 逐项重测）

- **文字层 md5（pdftotext 三模式，print + web 共 6 份提取）**：default `154ee07d54472a469228e0b4c9e41bb3`、layout `0f22ac9ca130183f9495627e41fe3100`、raw `57ac0d5bc9f14bea8e6b9770fb7968ad`——**与瘦身前（`text-before.md5`）及瘦身后（`text-after.md5`）逐字节相同**，print 与 web 交叉一致。瘦身只动图、不动字，实测证实。
- **渲染差（72dpi，pdftoppm 光栅——与瘦身轮同一工具）**：print vs 瘦身前均值 **0.000799**（逐页：P1 0.001391 / P2 0.000541 / P3 0.000331 / P4 0.000545 / P5 0.000000 / P6 0.000000 / P7 0.003343 / P8 0.000243），与 SLIM-LOG 逐页逐值相同；web vs 瘦身前均值 **0.000496**（P7 最差 0.001787），≤ 0.0005 过门。当前产品 vs 瘦身轮 after 渲染：**print/web 全部 8 页均为 0.000000**——当前产品即瘦身产品，无二次变动。无图页 P5/P6 差值为 0，零字体漂移。
  - 方法注记：初次用 PyMuPDF 光栅重跑得均值 ~0.016（全页均匀，含无图页）——系光栅器抗锯齿差异，非产品差异；改用 pdftoppm 后与瘦身轮逐值重合，另以 P5 单页三方对照（pdftoppm 当前 vs 瘦身前 = 0.0、pdftoppm 瘦身前备份 vs 瘦身前 = 0.0）确认工具一致。错误方法的结果已从 `gates-round3.json` 中剔除，fitz 光栅目录已删。
- **原图**：6 张逐字节核对 `assets-after.sha` 全 OK，合计 **244,835 B**（SLIM-LOG §2 一致）；core-ko 母带 6 张逐字节核对瘦身前 SHA 全 OK，**母带未动**。
- **print 仍 14.4MB**：差额为日语 CJK 字体子集（与瘦身轮解释一致）；print PDF 不进 commit。
- **裁决（按 2026-12-04 用户标准）**：print 0.000799 与 ko-en 瘦版印刷 0.00080 一致，全部差异只在图区内、纯降尺寸效应，文字逐字节相同 + A4 肉眼无差别（§8 目检），**通过，不重做 225 PPI**。

## 4. fix5 13 处复核（三版同源，逐项在位；文字层未变，round2 结论复核通过）

| # | 改动 | 本轮核查 |
|---|---|---|
| M1-1 | PO 2차전 13일→12일（8 处） | ✅ print 文字层「55. 12」「64. a」「118. B」各 1×；11 处「13일」全为 광주 김장（12-13）或 나고야 쇼케이스，**승강 PO 的 13일 残留 0** |
| M1-2/3/4 | Q55 键 12 / Q64 键 a / Q118 键 B | ✅ 见上；P8 卡面「118. B」+ 选项「(A. 9 · B. 12)」目检在位 |
| M2-1/2/3 | Final B 比分/顺位/대구 2-0 | ✅ 「안양 1-0 광주」「제주 7위(54점)」「대구FC에 2대 0으로 졌어요」全在位，P4 卡面目检在位 |
| T1 | `(지남)`→`(지난)` | ✅ `(지남)` 0 残留；P2 卡面「서울 김장 적기: 11월 30일 (지난)」目检在位 |
| T2 | 昇降语境无 13일残留 | ✅ 见 M1-1 |
| 占位-1/2/3 | Final A、ACL/강등、AAA 本상 | ✅ 仍为预期占位：print 文本「인쇄 시점에 채워요」2 处（Final A + ACL·강등）、P5 本상框「대상 등 본상 수상자는 아직 발표되지 않았어요. 인쇄 시점에 채워요.」目检在位；12-06 晚填入 |

## 5. 150 题键独立重推

- **p8.py extract**：150/150；**compare core**：CLEAN，missing=[]，extra=[]，keydiff=[137, 138, 139]；**self**：CLEAN。
- **registry ↔ print 文字层**：150 条键逐字出现在 P8 答案区（pdftotext 层全匹配；PyMuPDF 排序文本对 13 条长句答案因跨栏排序漏检，属提取顺序伪报，pdftotext 层已证实在位）；**registry ↔ text.md Answers**：150/150（修正正则含 `— N. ` 页首号形式；朴素正则得 142、缺 [1, 11, 29, 47, 65, 83, 101, 113]，为 KIT §9 已载明的正则漏计，文件内 150 条齐全）。
- **抽查验算（19 题，跨 8 页各题型，逐题对照题面与原文）**：Q1=11、Q7=A、Q11=A、Q21=30、Q29=A、Q47=A、Q55=12、Q64=a、Q83=B（50%）、Q97=틀리다（「12월 내내 따뜻해요라고 쓰면 안 돼요」）、Q98=맞다、Q99=맞다、Q100=틀리다（成绩 12-11 非 12-07）、Q118=B、Q121=A、Q127=B、Q141=a、Q145=A——**全部正确**。
- **Q150 注记**：registry 的 key 是描述性注记「(作文問題、模範文は次のとおり）」，印刷键为 ✓；本轮独立抽取 core-ko P8 证实 core 的 150 键同样为 ✓——表示差异，非不匹配。p8.py compare CLEAN 为权威结论。
- **keydiff=[137, 138, 139] 裁决（按 nl-de/nl-pt 先例）**：三题为 E「翻訳」日语翻译句。edition 键：137「12月11日は金曜日です。」/ 138「江陵のキムジャン最適日は12月12日です。」/ 139「ソウル・ウィンターフェスティバルは52日間続きます。」；core 键为同一句的中文版（core 读者语）。语义逐句对应，仅读者语不同，属 fan-out 固有差异，**非缺陷，接受**。与 round2 §6、SLIM-LOG §6 裁决一致。

## 6. round1 遗留逐项裁决（复核）

| round1 项 | 本轮裁决 |
|---|---|
| **M1**（PO 日期 8 处 + Q55/Q64/Q118 键） | ✅ **已清零**，复核通过（§4） |
| **M2**（Final B 4 占位） | ✅ **已清零**，复核通过（§4）；Final A / ACL·강등仍为预期占位，属 TO-FILL #1/#2 |
| **M3**（P3 电影 / P5 回归现在时 → 过去时） | **携带 TO-FILL #4，非缺陷**——与 round2 §6 同一裁决，三版统一。grep 复核：`개봉했어요/발매됐어요/나왔어요` 0 命中（仍为现在时）；12-09 청어与 12-16 电影为将来时，未动 |
| 观察 (a)–(d) | 非阻塞，无动作（round1 已定性） |
| KIT §4 漏改（round2 观察 1） | 已解决：KIT §4 现写「次回合 12-12 周六 14:00」，「12-13 周日 14:00」旧行已无 |
| KIT §9 指纹过期（round2 观察 2） | 已解决：KIT §9 已刷新为瘦身后实测值（print `16573b7e…` / web `2fdc4734…` / text `f57d3200…`），与 §1 实测一致 |
| L1 式尾随键字母 | 与 ko-it/ko-nl 同一裁决：core 级既有格式模式，非本版缺陷（round2 §6 已裁决） |

## 7. 观察项（非缺陷）

1. **ABSTRACT 措辞偏模糊（非缺陷，记录而已，round2 已记）**：日语摘要写「AAA授賞式の結果」——授赏式确已举行且人气奖已定，措辞可解为授赏式的结果，不构成 ko-nl L2 式的 flat contradiction（P5 明说本상未公布）。本轮不报为缺陷；若要收紧，可在 12-06 填入轮把摘要改成与 P5 一致的表述（人气奖已定、本상未公布）。

## 8. 卡面目检（8/8，新瘦身卡面逐张看过）

- P1：头版栏位完整；图书馆照片（study.jpg，556×371）A4 下清晰，无溢出；「승강 PO 2차전」12월 12일 ✅
- P2：泡菜照片（kimchi-making.jpg，269×202）正常；`(지난)` 修正可见 ✅；日历框题在框内 ✅
- P3：圣诞夜灯照片（christmas.jpg，269×151）正常，夜景略暗系原片内容；「12月文化カレンダー」在框内；M3 电影句现在时可见，属携带 ✅
- P4：黑白足球队老照片（soccer.jpg，269×197）正常；Final B 框 + 赛程 12월 12일 + Q64 a ✅；Final A/ACL 占位框 ✅
- P5：无图，文字页干净；AAA 本상占位框 ✅；M3 回归句现在时可见，属携带 ✅
- P6：无图，文字页干净；概率表 50/40/10 与 40/40/20 完整；日期框「승강 2차전 – 12월 12일」✅
- P7：大泡菜照片（kimchi-making2.jpg，843×632）色彩鲜明、细节清楚，A4 距离干净——此页为渲染差最差页（0.003343），目检无块状/模糊，属纯降尺寸效应 ✅；「독자의 편지」框与下期预告完整 ✅
- P8：滑雪场照片（ski.jpg，447×140）正常；测评 A–H 与答案区 150 条完整；Q118 `(A. 9 · B. 12)`、D「문장 만들기」Q133–136、答案 `55. 12` / `118. B` / `64. a`、Q137–139 翻訳答案（日语）全在位 ✅
- 结论：8/8 通过，**瘦身图在 A4 下肉眼无差别**（近看略微软，正常距离干净，与 ko-en 先例一致）；无溢出、无重叠、无错位、无压页脚、无豆腐块。

## 9. 携带项（12-06 晚填入轮）

- Final A、ACL/강등、AAA 本상 填入后须再校对一轮（core-ko round7 同样 pre-fill 定稿并留此携带项）。
- M3 时态句随 TO-FILL #4 填入轮处理（发售确认后改过去时）。

## 10. 证据

- 门禁：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-ja-round3/`（`run_gates_round3.py`、`gates-round3.log`、`gates-round3.json`、`render-diff-round3.json`、`freeze-diff-ko-ja.json`、`p8-extract-ko-ja.json`、`p8-compare-ko-ja.json`、`p8-compare-self.json`、`p8-extract-core.json`、`occlusion-ko-ja.json`、`boxtitle-ko-ja/`、`spill-ko-ja/`、pdftoppm 72dpi 光栅 `cur-print-72dpi-*.png` / `cur-web-72dpi-*.png`、pdftotext 三模式提取 `txt-*.txt`）
- 瘦身轮证据（引用，未动）：`hidden_files/w50/scratch-ko-ja-slim/`（`assets-before.sha` / `assets-after.sha` / `text-before.md5` / `text-after.md5` / `before-pages-72dpi/` / `after-pages-72dpi/` / `before-web-72dpi/` / `after-web-72dpi/` / `before/` 旧三产物备份）
