# Proofread — round 3 — 2026-w50-ko-nl（独立校对，定稿门）

**FINAL ✅**

- 版：2026-w50-ko-nl（韩语目标语 × 荷兰语读者语）
- 校对人：round3 agent（独立校对）
- 日期：2026-12-05（UTC 19:xx–20:xx，fix1 重渲染后）
- 范围：fix1 后新三产物（print / web / .text.md）+ ABSTRACT.txt 全量校对：SHA 核对、门禁独立重跑、L2/L4 逐项核实、8 页逐页核对、8 张卡面逐张目检、registry / SVG / KIT 核对
- 方式：只读校对。未改任何产品文件、未渲染、未 commit/push、未跑 `lint --write`、未碰推循环/stash/他人锁、未取渲染锁（本轮无需重渲染）。门禁前后生产文件 SHA 复核无变化（`scratch-ko-nl-round3/pre-gates-ko-nl.sha` vs `post-gates-ko-nl.sha`，39 项全同）。
- 前情：round2（2026-12-05）NOT final，阻塞项 2 项轻缺陷 L2（ABSTRACT 与 P5 矛盾）、L4（`기준` 两页两种译法）；fix1 修完并重渲染。本轮为 fix1 后的定稿门复核。
- FIX1-LOG 位置：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-nl-fix1/FIX1-LOG.md`（版内无 FIX1-LOG；本轮门禁日志在 `goals/.../hidden_files/w50/scratch-ko-nl-round3/`）。

## 结论：定稿 ✅

- 缺陷数：**0**（blocking 0，minor 0；observation 5 项，见 §5，均为携带项 / 已知误报 / 文档遗留，非产品缺陷）
- L2、L4 均已清零（§3）；门禁 21/21 PASS（§2）；8 页逐页核对全过（§4）；8 张卡面逐张目检无溢出、无错位（§4）。
- 携带至 12-06 晚填入轮的项（Final A、ACL/강등、AAA 본상、M3 时态句）均原样在位，未被误改；填入后须再校对一轮（round2 §8 携带项，本轮 FINAL 仅针对当前 fix1 后状态）。

---

## 1. 三产物 + ABSTRACT 实测 SHA（与任务书逐项比对，全符）

| 产物 | 实测 SHA-256 | 实测大小 | 任务书 | 比对 |
|---|---|---|---|---|
| print `Lucerna-VOL7-ko-nl.pdf` | `cb4f5b3aa81d3e5ba12a5032ee76f86e077216cbacfe1c32346a8e6346b8eae0` | 67,482,995 B | `cb4f5b3a…` / 67,482,995 B | ✅ |
| web `Lucerna-VOL7-ko-nl-web.pdf` | `1a20572c916ae09cfb040f0591f61368489691fa545764b9314c23b4ba8ff52c` | 3,714,294 B | `1a20572c…` / 3,714,294 B | ✅ |
| text `2026-w50-ko-nl.text.md` | `83906d12ec2eb4dc4a88a1f8880da59f01cd49747cca4b16a8a7d9066e009300` | 42,231 B / 1,153 行 | `83906d12…` / 42,231 B / 1,153 行 | ✅ |
| ABSTRACT.txt | `4e43fda569c2c077986cd328b55fa85971ea353e6b3c531e24a6f4adf791253a` | 532 B | `4e43fda5…` / 532 B | ✅ |

- 与 round2 实测（sync-B）之差：print +11 B、web +15 B、text +5 B（恰为 `norm`→`criterium` 的 5 字符）、ABSTRACT 475 B → 532 B——与 FIX1-LOG §4 所述变化量一致。
- fix1 `products-after-ko-nl.sha` 三项与本轮实测逐字节一致；`svg-after-ko-nl.sha` 8 项与盘上 SVG 逐字节一致。
- SVG 与 sync-B 比对（`scratch-ko-sync-b/svg-after-ko-nl.sha`）：**仅 p6-gipi.svg 变**（`980f722d…` → `6641f4d3…`，即 L4 一处）；p1/p2/p3/p4/p5/p7/p8 逐字节相同，符合任务书要求。

## 2. 门禁独立重跑（全部 PASS，21/21）

Runner：`scratch-ko-nl-round3/run_gates_round3.py ko-nl`（fix1 runner 的逐字复刻，仅改输出目录），日志 `gates-ko-nl.log`，汇总 `gates-ko-nl.json`（`failed: []`），exit=0。

| 门禁 | 结果 |
|---|---|
| freeze_baseline | PASS（8/8；baseline 哈希 `72d389f777ae717c`，与 round2/fix1 同值） |
| freeze_diff_core | PASS（CJK +10：월/일 ×1，시×2 / 수×1 / 정×1 / 어×2 / 청×2；Latin +431——与 round2/fix1 实测完全相同） |
| p8_extract | PASS（150/150，Q1–150 全在位） |
| p8_compare_core | PASS（CLEAN，keydiff=[137, 138, 139]，即 P8 写作题 C/D/E 区，属预期差异） |
| p8_self | PASS（CLEAN，keydiff=[]） |
| keycheck | PASS（registry ↔ P8 键一致；nominal wraps [81, 133, 134, 135, 138]，real mismatches []） |
| occlusion | PASS（selftest OK，flags=[]） |
| boxtitle | PASS（95 titles、1,113 body lines，0 DEFECT、0 OBSERVE、0 marginal） |
| spill | PASS（53 boxes，0 SPILL，388 OBSERVE；与 round2/fix1 同数） |
| check_core | PASS（n issues: 0；gloss occurrence fails: 0；P7 8 句逐字在位；orphan 0） |
| check_gloss | PASS（rc=0；gloss fails: 11——见 §5 O2，11 项与 round2/fix1 集合完全一致，无一处涉及 `기준`） |
| f5_options | PASS（8 SVG，1,211 visual lines；190/190，split 0） |
| f8_textmd | PASS（source call-site 51 串，text.md 缺 0；header 泄露 0；answer-key 形行 0） |
| p8_fontsize | PASS（770 spans；最小 9.75 pt；答案区 324 spans，最小 9.75 pt，中位 9.75 pt） |
| print_web_text_pymupdf | PASS（8/8 页逐页文字相同） |
| print_web_text_default | PASS（52,601 B，md5 `775cae5a`） |
| print_web_text_layout | PASS（103,275 B，md5 `44d2b912`） |
| print_web_text_raw | PASS（51,567 B，md5 `33aa4277`） |
| numbering_p5_p6 | PASS（P5 65–82，P6 83–100） |
| textmd_and_content | PASS（13/13 子项全 true：Answers 150/150、P8 8 标题各一次、C<D<E 顺序、Q133–136 在 D 下、Final B 比分/顺位、PO 12일、无 13일 PO、无 지남、Q55 键 12、Q118 选项 B.12、Final A 仍占位、web < 7MB） |
| （汇总） | **ALL GATES PASS** |

- 注：fix1 门禁数值与本轮独立重跑逐项相同（default/layout/raw md5、spans、counts 全同），fix1 报告无虚报。
- 另：round2 报告正文 §2 表里写的 check_gloss「gloss fails: 0」是误读——round2 自己的 `gates-ko-nl.log` 里同样是 `gloss fails: 11`（fix1 FIX1-LOG §5 已指出；本轮直接重跑 `check_gloss.py` 再验，确为 11，见 §5 O2）。门禁 runner 以 rc=0 判 PASS，与 sync-B/round2/fix1 口径一致。

## 3. L2 / L4 逐项核实（均已清零 ✅）

### L2 — ABSTRACT 与 P5 矛盾 ✅ 已修

- ABSTRACT.txt 全文（532 B，单行）现为：「…FC Seoel heeft de zevende titel al binnen en **van de AAA zijn de publieksprijzen al bekend terwijl de hoofdprijzen nog niet zijn uitgereikt**, met 150 oefenvragen van A2 tot B2.」
- 与 P5 一致性三方核对：
  - P5 正文： 「인기상 수상자는 11월 5일에 정해졌어요」（人气奖 11-05 已定）——print 文字层（default 模式）+ P5 卡面均在位；
  - P5「본상」占位框： 「대상 등 본상 수상자는 아직 발표되지 않았어요. 인쇄 시점에 채워요.」（大奖待公布）——print 文字层 + P5 卡面均在位；
  - P5 标题亦称：「AAA 2026 – 인기상은 정해졌어요, 본상은 아직이에요」——与新摘要表述一致。
- 旧表述「de resultaten van de AAA zijn bekend」/「resultaten van de AAA」在 ABSTRACT 与全版文字层均为 0 处；`criterium` 在 print 文字层共 3 处（P2 gloss、P6 gloss、P8 Q95 注释），与预期一致。
- ABSTRACT 文本不进 PDF/文本导出：`.text.md` 与 8 个 SVG 中旧表述 0 处（与 FIX1-LOG §1 一致）。

### L4 — `기준` 两页两种译法 ✅ 已修，统一为 criterium

| 核查点 | 结果 |
|---|---|
| `content56.py:161`（P6 gloss） | ✅ `f.gloss("기준 = criterium · 포근하다 = zacht.")`——fix1 唯一改动处，在位 |
| `content12.py:173`（P2 gloss） | ✅ `f.gloss("적기 = beste moment · 전망 = voorspelling · 기준 = criterium.")`——本来就是 criterium，未动 |
| Q95 注释（`content56.py:244` + `registry.json` n95） | ✅ `Het criterium voor het beste moment is de temperatuur`——本来就是 criterium，未动 registry |
| 全版 `norm`（独立词） | ✅ 0 处：content*.py / registry.json / .text.md / ABSTRACT.txt 独立词 grep 为 0；`textmd.py`/`svglib.py`/`check_core.py` 里的 `norm` 均为代码标识符（`norm` 变量、`normalized`、`normal`），非荷兰语词；p4/p8 SVG 里的 `norm` 子串位于 base64 图片数据内，非文本 |
| P2 gloss 卡面 | ✅ 「Uitleg – 적기 = beste moment · 전망 = voorspelling · 기준 = criterium.」在位，无溢出 |
| P6 gloss 卡面 | ✅ 「Uitleg – 기준 = criterium · 포근하다 = zacht.」两行容纳，无溢出；Q95 题干「김장 적기의 ___은 기온이에요.」在位；概率表 50/40/10 与 40/40/20 完整 |
| P8 答案区 Q95 | ✅ 「95. 기준 — Het criterium voor het beste moment is de temperatuur」在位（print 文字层 + P8 卡面答案区均见） |
| `.text.md` | ✅ `criterium` 仅第 183 行（P2 gloss）与第 767 行（P6 gloss）两处；`norm` 独立词 0 处 |
| registry | ✅ 150 条；Q95 note 为 criterium（见上） |

### 未动项核查（均原样携带，未被误改）✅

| 项 | 核查 |
|---|---|
| M3 时态句 | ✅ P3 电影句现在时「영화 '청어'는 12월 9일 수요일에 개봉해요」卡面在位；P5 回归句现在时在位；文化日历 12-09 청어 / 12-16 电影为将来时——携带至 TO-FILL #4 |
| L1 尾随键字母 | ✅ 在位：registry Q43「…volgend jaar b」、Q44「…Cheonggyecheon d」、Q45「…9 december c」、Q46「…9 december a」、Q61「…onderste 6 b」、Q141「…wordt uitgereikt a」；P8 卡面答案区同样可见（「43. b — …volgend jaar b」「64. a — …Gwangju a」）——core 级既有格式，非本版缺陷（round2 裁决维持） |
| Final A | ✅ 占位在位：P4 框「12월 6일 파이널A – 점수와 순위는 인쇄 시점에 채워요」（print 文字层 + 卡面） |
| ACL/강등 | ✅ 占位在位：P4 框「ACL 진출 팀과 강등 팀 – 인쇄 시점에 채워요」（print 文字层 + 卡面） |
| AAA 본상占位框 | ✅ 在位（见 L2 节） |
| SVG（除 p6 外） | ✅ 与 sync-B 逐字节相同（§1） |

## 4. 逐页核对（8/8 页）

- print/web 文字层：PyMuPDF 逐页 8/8 相同；pdftotext default/layout/raw 三模式字节相同（§2）。本轮另用 `pdftotext -layout` 抽取双版比对：8 页、layout 文本逐字节相同。
- `.text.md` 与 PDF 内容一致：F8 门禁（51 串缺 0）+ 本轮逐页关键句交叉核对（每页 2 句，print 文字层 × .text.md 双向在位；见下表注）。Answers 附录 150/150（本轮独立计数，缺 0）；P8 8 个标题各一次；C<D<E 顺序；Q133–136 在 D「문장 만들기」之下。
- 注：逐页交叉核对中初查有 6 处表观不符，逐一追查后全部证实为抽取/写法假象，非产品问题：(1) P3 电影句引号为直引号 `'청어'`，非弯引号；(2) P4 为「승강 플레이오프 2차전은 12월 12일이에요」全称；(3) P5 본상占位句在 layout 模式因分栏穿插而断开，default 模式归一化后完整在位；(4) P6 Q95 题干空白 `___` 在 default 模式抽取中与题干分行，卡面完整可见；(5) P7「예상으로 채우면 안 돼요」两段在 default 模式抽取中分处两处，卡面整句可见；(6) P8 Q95 荷兰语注释只在 PDF 答案区，`.text.md` Answers 附录按设计只列键（「95. 기준」），Q55/Q64/Q118 的完整注释同样不在 .text.md 中，口径一致。

| 页 | 卡面目检 | 文字层 / 内容核对 |
|---|---|---|
| P1 표지 | ✅ 无溢出；头版栏位、数字框、快问、Bliksemquiz Q7–10 完整；日历 1–5 项完整（item 4：승강 PO 2차전 12월 12일） | ✅ 刊期 2026-12-07–13；「네 가지 소식」句在位 |
| P2 생활 | ✅ 无溢出；gloss 框「기준 = criterium」；「(지난)」已修正；김장/스키日期正确；김장철 달력四框完整 | ✅ Q11–28 在位；P2 gloss criterium（§3） |
| P3 문화 | ✅ 无溢出；照片+图注在位；文化日历 12-09 청어 / 12-16 电影将来时；M3 电影句现在时携带 | ✅ Q29–46 在位 |
| P4 스포츠 | ✅ 无溢出；Final B 框（比分+顺位）完整；Final A 与 ACL/강등占位框在位；PO 段 + 赛程 12월 12일 + K리그 달력；Q64 a | ✅ Q47–64 在位；「대구FC에 2대 0으로 졌어요」在位 |
| P5 청년 | ✅ 无溢出；AAA 标题与 P5 正文 + 본상占位框 + 인기상框一致；「756개교」框在位（L3 已裁决，round2 §6） | ✅ Q65–82 在位；L2 一致性见 §3 |
| P6 깊이 | ✅ 无溢出；gloss 框「기준 = criterium」；概率表 50/40/10 与 40/40/20 完整；「이번 주의 날짜」框승강 2차전 12월 12일 | ✅ Q83–100 在位；Q95 题干+注释见 §3 |
| P7 말 | ✅ 无溢出；三栏语法 + 易错诊所 + 金句 8 条 + 下期预告完整；김치 사진在位；B1 段「아직 나오지 않은 결과를 예상으로 채우면 안 돼요. (6면)」在位 | ✅ Q101–112 在位 |
| P8 시험 | ✅ 无溢出；A–H 8 区 + Q113–150 完整；答案区 150 条完整（55. 12 / 118. B / 64. a / 95. 기준注释均见）；D「문장 만들기」Q133–136；范文 156 字；滑雪照片在位 | ✅ registry 150 条 ↔ P8 键一致（keycheck）；最小字号 9.75 pt（770 spans） |

- KIT §9 核对：`WEEKLY-KIT.md` §9（2026-12-05 18:53 UTC 实测值）与本轮实测逐项一致——三产物 SHA/字节、ABSTRACT SHA/字节、8 张 cards 字节数（与盘上 PNG 字节数逐一核对全符）、8 张 SVG SHA、registry 150 条。fix1 日志位置已补记。
- Registry：150 条；Q95 note 为 criterium（§3）；keycheck real mismatches []。

## 5. 发现的问题

### Blocking：0 项。Minor：0 项。

### Observation（非缺陷，记录备查）

- **O1 — KIT §1 仍为 fanout-C 旧尺寸**：`WEEKLY-KIT.md` §1 仍写 fanout-C 的旧尺寸（print 67,481,794 B、web 3,710,933 B），与实测不符；§9 已是本轮实测值。产品本身正确，仅 KIT §1 未刷新——fix1 FIX1-LOG §7 已留遗留说明，建议下次 KIT 刷新时一并改 §1。非本轮定稿阻塞。
- **O2 — check_gloss 11 个 GLOSS-MISS（已知误报，与 round2/fix1 集合完全一致）**：本轮直接重跑 `check_gloss.py` 再验，11 项逐项为：P2/P3/P4/P5/P6「빈칸에 알맞은 말을 넣으세요」×5、P4「문장을 과거형으로 바꾸세요」、P5「말을 바른 순서로 놓아 문장을 만드세요」、P6「문장이 맞으면 맞다」（以上 8 项为练习指示行）+ P3「다음 주」、P5「사회를 보다」「방청 신청」（3 项为 gloss 定义行本身，如「다음 주 = volgende week.」，检查器误报）。与 round2 日志去重后的 11 项集合完全一致（round2 日志里 15 行系同一输出重复记录一次所致，去重后即 11 项），与 fix1 报告一致；**无一处涉及 `기준`**。门禁 runner 以 rc=0 判 PASS，口径与 round2/fix1 一致。非缺陷。
- **O3 — L1 尾随键字母携带**：见 §3 未动项——core 级既有格式，非本版缺陷（round2 裁决维持）；建议日后在 core-builder 层统一处理，非本轮范围。
- **O4 — 填入轮携带项**：Final A、ACL/강등、AAA 본상、M3 时态句均原样携带至 12-06 晚填入轮；填入后须再校对一轮（round2 §8）。本轮 FINAL 不覆盖填入后状态。
- **O5 — round2 报告笔误**：round2 §2 表 check_gloss 写「gloss fails: 0」，实为 11（其自家日志即 11；fix1 已指出）。本轮独立重跑确认为 11（O2）。仅为报告笔误，不影响 round2 的 NOT final 结论（其阻塞项仍是 L2/L4，当时确实未修）。

## 6. 定稿结论

- **FINAL ✅——零 blocking 缺陷。** L2、L4 已清零；门禁 21/21 PASS；8 页逐页核对全过；8 张卡面逐张目检无溢出、无错位；registry 150 条、key 与核心一致、最小字号 9.75 pt；occlusion / spill / boxtitle 全绿。
- 本轮为独立校对：门禁为独立重跑（自有 scratch 目录 `scratch-ko-nl-round3`，runner 逐字复刻 fix1 版）；L2/L4 与逐页内容为独立核对（源码行、registry、print 文字层 default/layout 双模式、8 张卡面逐张目检）；生产文件门禁前后 SHA 无变化。
- 后续：Final A、ACL/강등、AAA 본상、M3 填入轮（12-06 晚）完成后须再校对一轮，彼时本轮 FINAL 不再覆盖新产物。
