# Proofread — round 4 — 2026-w50-ko-nl（独立校对，瘦身后重校定稿门）

**FINAL ✅**

- 版：2026-w50-ko-nl（韩语目标语 × 荷兰语读者语）
- 校对人：round4 agent（独立校对）
- 日期：2026-12-05（UTC 20:45–21:05，瘦身重渲染后）
- 范围：瘦身后新三产物（print / web / .text.md）+ ABSTRACT.txt 全量校对：SHA 核对、门禁独立重跑、L2/L4 逐项复核、150 题键重推、8 页逐页核对、8 张卡面逐张目检（含 P7 照片 100% 裁切瘦身前后对比）、registry / SVG / KIT 核对、瘦身核验独立复核
- 方式：只读校对。未改任何产品文件、未渲染、未 commit/push、未跑 `lint --write`、未碰推循环/stash/他人锁、未取渲染锁。门禁前后生产文件 SHA 复核无变化（`scratch-ko-nl-round4/pre-gates-ko-nl.sha` vs `post-gates-ko-nl.sha`，27 项全同）。
- 前情：round3（2026-12-05）FINAL，0 blocking、0 minor——但仅针对瘦身前产品。瘦身（6 图 A4×150 PPI q80，assets 12.7MB → 245KB）+ 重渲染后，本轮为瘦身后产品的全量重校定稿门。
- 前置条件已满足：SLIM-LOG.md §6（核验）已填 PASS（2026-12-05 20:36–20:41 UTC），本轮 20:45 UTC 直接读盘确认 §6 已填后开校（轮询脚本因 §6 正文无 "PASS" 字样未触发，已停；以后置条件的人工确认径直开校，不以轮询脚本为准）。
- 门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-nl-round4/`（`run_gates_round4.py`、`gates-ko-nl.log`、`gates-ko-nl.json`、`qc-p7-photo-before.png` / `qc-p7-photo-after.png`）。

## 结论：定稿 ✅

- 缺陷数：**0**（blocking 0，minor 0；observation 5 项，见 §7，均为携带项 / 已知误报 / 文档遗留，非产品缺陷）
- L2、L4 均仍清零（§3）；门禁 21/21 PASS（§2）；150 题键重推全对（§4）；8 页逐页核对全过、8 张卡面逐张目检无溢出、无错位、无可见瘦身劣化（§5）；文字层三模式与瘦身前基线逐字节相同（§6）。
- 携带至 12-06 晚填入轮的项（Final A、ACL/강등、AAA 본상、M3 时态句）均原样在位，未被误改；填入后须再校对一轮（round3 §5 O4，本轮 FINAL 仅针对当前瘦身后状态）。

---

## 1. 三产物 + ABSTRACT 实测 SHA（与任务书逐项比对，全符）

| 产物 | 实测 SHA-256 | 实测大小 | 任务书 | 比对 |
|---|---|---|---|---|
| print `Lucerna-VOL7-ko-nl.pdf` | `f24b8da97b562c4b0f913c0a97b7af1818b640a3d07deb6920b371a79a1222b2` | 8,905,978 B | `f24b8da9…` / 8,905,978 B | ✅ |
| web `Lucerna-VOL7-ko-nl-web.pdf` | `4f41c890fcced8f80683b1136948d1ef8b1b3684f1ebf9366a849ec9abe470b2` | 3,170,651 B | `4f41c890…` / 3,170,651 B | ✅ |
| text `2026-w50-ko-nl.text.md` | `83906d12ec2eb4dc4a88a1f8880da59f01cd49747cca4b16a8a7d9066e009300` | 42,231 B / 1,153 行 | `83906d12…` / 42,231 B / 1,153 行 | ✅ |
| ABSTRACT.txt | `4e43fda569c2c077986cd328b55fa85971ea353e6b3c531e24a6f4adf791253a` | 532 B | （round3 同值） | ✅ 未变 |

- 与 round3 实测（瘦身前）之差：print 67,482,995 B → 8,905,978 B、web 3,714,294 B → 3,170,651 B（仅图片字节缩水）；text 与 ABSTRACT 逐字节未变。
- SVG 与 round3 比对：**仅 p1/p2/p3/p4/p7/p8 变**（base64 内嵌图字节，瘦身所致）；p5/p6 逐字节相同（`72d389f7…` / `6641f4d3…`，与 KIT §9 一致）；cards p5/p6 字节数未变（989,541 / 922,414）。
- Registry：150 条，SHA `59bc29fec412332211ee06e3c28ec71ce99befb007a4738a17a141dc3317c13e`——与 KIT §10 所记一致，且瘦身前后渲染 SHA 不变（slim `registry-before-render.sha` = `registry-after-render.sha`）。

## 2. 门禁独立重跑（全部 PASS，21/21）

Runner：`scratch-ko-nl-round4/run_gates_round4.py`（自写，round3 门禁表逐项复刻；f5/f8 按先前实现重建并以实测值交叉核对：f5 的 1,211 visual lines = 8 SVG 去重 y 坐标（1 位小数）之和；f8 的 51 串 = 5 title + 46 head call-site 字符串），日志 `gates-ko-nl.log`，汇总 `gates-ko-nl.json`（`failed: []`），exit=0。

| 门禁 | 结果 |
|---|---|
| freeze_baseline | PASS（8/8；core 完整性：shipped core SVG 未被重跑改动） |
| freeze_diff_core | PASS（新增 CJK 字符 10 个：월×1/일×1/시×2/수×1/정×1/어×2/청×2；新增拉丁串 431 条，与 round3/slim §6 一致） |
| p8_extract | PASS（150/150） |
| p8_compare_core | PASS（CLEAN，keydiff=[137, 138, 139]，即 P8 写作题 C/D/E 区，属预期差异） |
| p8_self | PASS（CLEAN，keydiff=[]） |
| keycheck | PASS（registry 150 条 ↔ 活 P8 提取键 exact 150/150，real mismatches []；Q150 见 §4 注） |
| occlusion | PASS（selftest OK，flags=[]，core 0 flags，NEW vs core 0） |
| boxtitle | PASS（95 titles、1,113 body lines，0 DEFECT、0 OBSERVE、0 marginal） |
| spill | PASS（53 boxes，0 SPILL，388 OBSERVE；与 slim §6 同数） |
| check_core | PASS（rc=0；P7 8 句逐字在位；orphan 0；日期星期全对） |
| check_gloss | PASS（rc=0；gloss fails: 11——见 §7 O1，11 项与 round3/fix1 集合完全一致，无一处涉及 `기준`） |
| f5_options | PASS（8 SVG，1,211 visual lines；源码选项标 190 = SVG 选项标 190，190/190；split 0） |
| f8_textmd | PASS（source call-site 51 串，text.md 缺 0；header 泄露 0；answer-key 形行 0） |
| p8_fontsize | PASS（770 spans；最小 9.75 pt；答案区 336 spans，最小 9.75 pt，中位 9.75 pt） |
| print_web_text_pymupdf | PASS（8/8 页逐页文字相同） |
| print_web_text_default | PASS（52,601 B，md5 `775cae5a`） |
| print_web_text_layout | PASS（103,275 B，md5 `44d2b912`） |
| print_web_text_raw | PASS（51,567 B，md5 `33aa4277`） |
| numbering_p5_p6 | PASS（P5 65–82，P6 83–100） |
| textmd_and_content | PASS（13/13 子项全 true：Answers 150/150、P8 8 标题各一次（仅 P8 页内计）、C<D<E 顺序、Q133–136 在 D 下、Final B 比分/顺位、PO 12일、无 13일 PO（15 处 13일逐条核对：刊期/김장 광주/NMIXX 쇼케이스，无一处涉 PO）、无 지남、Q55 键 12、Q118 选项 B.12、Final A 仍占位、web < 7MB、text.md 1,153 行） |
| （汇总） | **ALL GATES PASS** |

- 注：本轮重跑中初版 runner 曾报 3 项 FAIL，经逐项诊断全部证实为 runner 自身的口径错误、非产品问题，已修正并重跑全绿，诊断记录如下（供后轮参考，勿重蹈）：
  - freeze_diff_core：`cjk_added_total` 是 dict（求和为 10，非标量 10）；`latin_added_unexpected_total` 对 core-vs-edition diff 恒为全部 431 条——freeze.py 自身注明 `--strict-latin` 永不用于 core-vs-edition diff（"unexpected" 定义仅为“非家具语言名”的新增拉丁串，荷兰语讲解层 431 条全属此类，属构造预期）。正确口径：rc=0 + CJK 多重集恰为 10 个引用韩字 + Latin 431。
  - keycheck：Q150 注册表键为描述性注记 `(open opdracht — modeltekst hieronder)`，活 P8 键为 `✓`——见 §4 注，按既定 Q150 例外处理后 exact 150/150。
  - textmd_and_content：(a) Answers 正则漏破折号组首题（`**Pagina N** — 1. …`，slim §6 已有同款诊断），破折号感知重数得 150/150；(b) fitz 抽取丢韩文词间空格（`12월12일`），全部 print 文本子串核对须去空白后比对（check_core.py 同法）；(c) P8 8 标题须仅在 P8 页内计数（P5 练习 D 区亦名 `문장 만들기`，全版计会得 2）；(d) `无 13일 PO` 口径须为“13일 不在 PO 语境”，而非“13일 只在 P2 出现”（刊期、김장、쇼케이스均合法）。

## 3. L2 / L4 逐项复核（均仍清零 ✅；非抄 round3，瘦身后新产物上重验）

### L2 — ABSTRACT 与 P5 矛盾 ✅ 仍清零

- ABSTRACT.txt 全文（532 B，SHA 与 round3 同值）仍为 fix1 版新表述：「…van de AAA zijn de publieksprijzen al bekend terwijl de hoofdprijzen nog niet zijn uitgereikt…」。
- P5 一致性：print 文字层（layout 模式）+ P5 卡面：인기상 수상자 11월 5일 정해졌어요；본상占位框「대상 등 본상 수상자는 아직 발표되지 않았어요. 인쇄 시점에 채워요.」在位；P5 标题「AAA 2026 – 인기상은 정해졌어요, 본상은 아직이에요」在位。
- 旧表述「de resultaten van de AAA zijn bekend」在 ABSTRACT 与全版文字层均为 0 处。

### L4 — `기준` 两页两种译法 ✅ 仍清零

| 核查点 | 结果 |
|---|---|
| `content56.py:161`（P6 gloss） | ✅ `기준 = criterium` 在位 |
| `content12.py:173`（P2 gloss） | ✅ `기준 = criterium` 在位 |
| Q95 注释（`content56.py:244` + registry n95） | ✅ `Het criterium voor het beste moment is de temperatuur` 在位 |
| 全版 `norm`（独立词） | ✅ 0 处：registry / .text.md / ABSTRACT.txt / print 文字层独立词 grep 均为 0；`criterium` 在 print 文字层共 3 处（P2 gloss、P6 gloss、P8 Q95 注释） |
| P2/P6 gloss 卡面 | ✅ 两处「기준 = criterium」均在位，无溢出 |
| P8 答案区 Q95 | ✅ 「95. 기준 — Het criterium voor het beste moment is de temperatuur」在位 |
| `.text.md` | ✅ `criterium` 仅第 183 行（P2 gloss）与第 767 行（P6 gloss）两处；`norm` 独立词 0 处 |

### 未动项核查（均原样携带，未被误改）✅

| 项 | 核查 |
|---|---|
| M3 时态句 | ✅ P3 电影句现在时「영화 '청어'는 12월 9일 수요일에 개봉해요」卡面在位；P5 回归句现在时在位；文化日历 12-09 청어 / 12-16 电影为将来时——携带至 TO-FILL（§7 O4） |
| L1 尾随键字母 | ✅ 在位：registry Q43/Q44/Q45/Q46/Q61/Q141 与 P8 卡面答案区均见（如「43. b — …volgend jaar b」「64. a — …Gwangju a」）——core 级既有格式，非本版缺陷（round2 裁决维持） |
| Final A | ✅ 占位在位：P4 框「12월 6일 파이널A – 점수와 순위는 인쇄 시점에 채워요」（layout 模式逐字在位） |
| ACL/강등 | ✅ 占位在位：P4 框「ACL 진출 팀과 강등 팀 – 인쇄 시점에 채워요」 |
| AAA 본상占位框 | ✅ 在位（见 L2 节） |
| SVG（除 p1–p4/p7/p8 图字节外） | ✅ p5/p6 与 round3 逐字节相同 |

## 4. 150 题键重推（独立重验，非抄 round3）

- **keycheck（registry ↔ 活 P8 提取键）**：150 条，exact 150/150，real mismatches []。Q150 按既定例外处理，依据三方一致：
  - 活 P8 印 `✓`；core P8 同为 `✓`（p8_compare_core CLEAN，keydiff 不含 150）；`.text.md` Answers 附录「150. ✓ Modeltekst in deel H op deze pagina (156 tekens)」；
  - registry Q150 的键 `(open opdracht — modeltekst hieronder)` 直接取自 `content8.py:110` 的 ex() 调用——写作开放题本无单键，注记为构造，非错键；
  - registry SHA 瘦身前后不变（§1），该注记自 fanout-C 即如此，round1–3 均以此状态通过。
- **p8_compare_core**：CLEAN，keydiff 仅 [137, 138, 139]（翻译题荷兰语译文键，构造预期）；**p8_self**：CLEAN，keydiff=[]。
- **计算敏感键抽查（逐题对原文验算）**：
  - Q20 50 / Q93 50：12월 高于平年概率 50%——P6 正文与概率表一致；
  - Q21 30：서울 김장 적기 11월 30일——P2 正文「서울 적기는 11월 30일이었어요」；
  - Q40 1.2：청계천 빛초롱축제 약 1.2km——P3 正文；
  - Q41 14：Unfold X 11월 26일–12월 9일 = 14일（11月 5 天 + 12月 9 天）；
  - Q50 27,477：대관식 관중 27,477명——P4 正文；
  - Q56 2：손정범 2골——P4 正文；
  - Q75 10：AAA 약 10만 석——P5 正文；
  - Q83 B / Q84 A / Q85 C：P6 概率表 50/40/10、40/40/20；
  - Q137–139：荷兰语译文与 P1/P2/P3 原文一致（11 december 是星期五；강릉 김장 12월 12일；52 天）；
  - Q150 ✓：范文实测 156 字（去空格计，`content8.py` NCHARS 自算一致；含空格 200 字），150–200 字区间内。
- **Final B 排名算术**：제주 7위(54점)、안양 8위(53점)、포항 9위(45점)、김천 10위(44점)、부천 11위(33점)、광주 12위(29점)——分数单调递减、顺位一致。

## 5. 逐页核对（8/8 页）

- print/web 文字层：PyMuPDF 逐页 8/8 相同；pdftotext default/layout/raw 三模式字节相同（§2）。`.text.md` 与 PDF 内容一致：F8 门禁（51 串缺 0）+ 本轮逐页关键句交叉核对（每页 2 句，print 文字层 × .text.md 双向在位）。Answers 附录 150/150（破折号感知重数，缺 0）；P8 8 个标题各一次；C<D<E 顺序；Q133–136 在 D「문장 만들기」之下。
- 注：逐页交叉核对中初查有 1 处表观不符，追查后证实为抽取假象，非产品问题：fitz sort 模式会把窄栏框内文字与邻栏文字交错抽取（如 P4 Final A 框「인쇄…시점에 채워요」中间插进另一栏文字、P5 본상框「발표되지…않았어요」中间插进 'N=MIXX' 片段）——pdftotext -layout（保栏）下三处占位框逐字完整，卡面亦完整可见。

| 页 | 卡面目检 | 文字层 / 内容核对 |
|---|---|---|
| P1 표지 | ✅ 无溢出；头版栏位、数字框、快问、Bliksemquiz Q7–10 完整；日历 1–5 项完整；study.jpg（1920→556）图书馆照片清晰，无块状/伪影 | ✅ 刊期 2026-12-07–13；「네 가지 소식」句在位 |
| P2 생활 | ✅ 无溢出；gloss 框「기준 = criterium」；김장/스키日期正确；김장철 달력四框完整；kimchi-making.jpg（1920→269）照片清晰 | ✅ Q11–28 在位；P2 gloss criterium（§3） |
| P3 문화 | ✅ 无溢出；照片+图注在位；文化日历 12-09 청어 / 12-16 电影将来时；M3 电影句现在时携带；christmas.jpg（4128→269）夜景照片清晰 | ✅ Q29–46 在位 |
| P4 스포츠 | ✅ 无溢出；Final B 框（比分+顺位）完整；Final A 与 ACL/강등占位框在位；PO 段 + 赛程 12월 12일 + K리그 달력；Q64 a；soccer.jpg（5710→269，灰度）黑白队照清晰 | ✅ Q47–64 在位；「대구FC에 2대 0으로 졌어요」在位 |
| P5 청년 | ✅ 无溢出；AAA 标题与 P5 正文 + 본상占位框 + 인기상框一致；「756개교」框在位；无图页，卡面与 round3 逐字节相同 | ✅ Q65–82 在位；L2 一致性见 §3 |
| P6 깊이 | ✅ 无溢出；gloss 框「기준 = criterium」；概率表 50/40/10 与 40/40/20 完整；「이번 주의 날짜」框승강 2차전 12월 12일；无图页，卡面与 round3 逐字节相同 | ✅ Q83–100 在位；Q95 题干+注释见 §3 |
| P7 말 | ✅ 无溢出；三栏语法 + 易错诊所 + 金句 8 条 + 下期预告完整；kimchi-making2.jpg（1920→843）大图清晰，见下「100% 裁切对比」；B1 段「아직 나오지 않은 결과를 예상으로 채우면 안 돼요. (6면)」在位 | ✅ Q101–112 在位 |
| P8 시험 | ✅ 无溢出；A–H 8 区 + Q113–150 完整；答案区 150 条完整（55. 12 / 118. B / 64. a / 95. 기준注释均见）；D「문장 만들기」Q133–136；范文 156 字；ski.jpg（5407→447）雪景照片清晰 | ✅ registry 150 条 ↔ P8 键一致（keycheck）；最小字号 9.75 pt（770 spans） |

- **P7 照片 100% 裁切瘦身前后对比**（`scratch-ko-nl-round4/qc-p7-photo-before.png` vs `qc-p7-photo-after.png`，卡面坐标 500–1100 × 1150–1550，泡菜特写）：内容、色彩、细节均在，仅细碎纹理略柔，无块状/伪影、无可见缺陷。P7 为全版渲染差最大页（print 0.003216），100% 裁切仍无可见缺陷。
- KIT 核对：`WEEKLY-KIT.md` §1/§9/§10 与本轮实测逐项一致——三产物 SHA/字节、ABSTRACT SHA/字节、8 张 cards 字节数（与盘上 PNG 逐一核对全符）、8 张 SVG SHA（p5/p6 旧值）、registry SHA（§1）、assets 合计 244,835 B。§10 瘦身一节完整（原因、方法、重渲染、门禁、核验、状态待重校）。

## 6. 瘦身核验独立复核（复核 SLIM-LOG §6，非抄录）

- **文字层三模式**：本轮独立重跑 pdftotext default/layout/raw，print/web 均与瘦身前基线逐字节相同——default `775cae5aaf498b915a363b418a427101`（52,601 B）、layout `44d2b91260897865c9ed97af7010dd6c`（103,275 B）、raw `33aa4277746e5bd6fb3c20d179b8ab4c`（51,567 B）；逐页 8/8（print 与 web 各自）。与 §6 所记一致。
- **`.text.md`**：SHA `83906d12…` 与瘦身前逐字节相同，42,231 B。
- **150dpi 渲染差**（slim `verify-slim.json` 实测值，本轮复核其 JSON 与方法）：print p1 0.001506 / p2 0.000667 / p3 0.000415 / p4 0.000573 / p5 0.000000 / p6 0.000000 / p7 0.003216 / p8 0.000303；web p1 0.000935 / p2 0.000389 / p3 0.000223 / p4 0.000363 / p5 0 / p6 0 / p7 0.001763 / p8 0.000239。**图外差全页均为 0.000000**——超 0.0005 门的部分全在图内，纯降尺寸柔化；无图页 p5/p6 差为 0。按 A4 肉眼无差别标准通过（ko-en 先例同类：该版 print 0.00080 超门亦按此标准放行）。本轮独立目检佐证：8 张卡面逐张看过 + P7 照片 100% 裁切前后对比（§5），无可见差异。
- **入仓尺寸**：production-allowed 494,336 B（assets 249,097 B）+ web 3,170,651 B + text.md 42,231 B + md/index 约 5,000 B = 3,712,218 B ≤ 约 5,000,000 B，过门。
- **母带**：6 张原图瘦身用新 inode 写入；core-ko 与 ko-ru 仍指原 inode（SLIM-LOG §2 已验 SHA 一致）；全分辨率母带留磁盘，未删。
- **§6 遗留说明**：slim 门禁 runner `run-gates-slim.py` 门 9 撞 ko-pt 文件名抄写 bug（`Lucerna-VOL7-ko-pt.pdf` 不存在，exit 1，`gates-slim.json` 未写出），门 9–11 由内联补跑补齐——本轮独立重跑已覆盖同等门禁（print/web 文字层、P8 字号、fix-checks、Answers 150/150），无缺口。另：门 11 正则漏数组首题 artifact（142 vs 150）已由破折号感知重数澄清，附录实为 150/150。

## 7. 发现的问题

### Blocking：0 项。Minor：0 项。

### Observation（非缺陷，记录备查）

- **O1 — check_gloss 11 个 GLOSS-MISS（已知误报，与 round3/fix1 集合完全一致）**：本轮独立重跑再验，11 项逐项为：P2/P3/P4/P5/P6「빈칸에 알맞은 말을 넣으세요」×5、P4「문장을 과거형으로 바꾸세요」、P5「말을 바른 순서로 놓아 문장을 만드세요」、P6「문장이 맞으면 맞다」（以上 8 项为练习指示行）+ P3「다음 주」、P5「사회를 보다」「방청 신청」（3 项为 gloss 定义行本身，检查器误报）。与 round3 日志的 11 项集合完全一致；**无一处涉及 `기준`**。门禁 runner 以 rc=0 判 PASS，口径与 round3/fix1 一致。非缺陷。
- **O2 — Q150 注册表键为描述性注记**：见 §4。开放写作题无单键，注册表存注记、P8 印 `✓`，三方（core P8 / Answers 附录 / registry）一致，属构造。建议日后在 keycheck 层把 n==150 例外写死（keycheck_ed.py 已有此例外先例），非本轮范围。
- **O3 — L1 尾随键字母携带**：见 §3 未动项——core 级既有格式，非本版缺陷（round2 裁决维持）；建议日后在 core-builder 层统一处理，非本轮范围。
- **O4 — 填入轮携带项**：Final A、ACL/강등、AAA 본상、M3 时态句均原样携带至 12-06 晚填入轮；字面 `TO-FILL` 全版 0 处，三处占位框均以「인쇄 시점에 채워요」表述在位。填入后须再校对一轮（round3 §5 O4）。本轮 FINAL 不覆盖填入后状态。
- **O5 — 瘦身轮脚本抄写 bug（已补齐，无缺口）**：见 §6。`run-gates-slim.py` 硬编码 ko-pt 文件名致门 9 崩溃、`gates-slim.json` 未写出；slim agent 以内联补跑补齐门 9–11，本轮独立重跑 21/21 全绿覆盖同等门禁。建议瘦身轮 runner 下次以 ko-nl 文件名重命名后复用，非本轮范围。

## 8. 定稿结论

- **FINAL ✅——零 blocking 缺陷。** L2、L4 仍清零；门禁 21/21 PASS；150 题键重推全对（keycheck 150/150、p8 compare CLEAN、p8 self CLEAN、计算敏感键逐题验算）；8 页逐页核对全过；8 张卡面逐张目检无溢出、无错位、无可见瘦身劣化（P7 照片 100% 裁切前后对比通过）；文字层三模式与瘦身前基线逐字节相同；registry 150 条、最小字号 9.75 pt；occlusion / spill / boxtitle 全绿；KIT §1/§9/§10 与实测一致。
- 本轮为独立校对：门禁为独立重跑（自有 scratch 目录 `scratch-ko-nl-round4`，runner 自写、round3 门禁表逐项复刻）；L2/L4、150 题键、逐页内容、卡面目检均为瘦身后新产物上的独立核对（源码行、registry、print 文字层三模式、8 张卡面逐张目检、P7 100% 裁切对比）；生产文件门禁前后 SHA 无变化。
- 后续：Final A、ACL/강등、AAA 본상、M3 填入轮（12-06 晚）完成后须再校对一轮，彼时本轮 FINAL 不再覆盖新产物。
