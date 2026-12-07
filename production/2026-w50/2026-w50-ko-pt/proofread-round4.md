# Lucerna Weekly 2026-w50 韩语×葡萄牙语版 — 独立校对第 4 轮报告（syncB 后确认重校）

**刊期：** 2026-12-07（月）– 2026-12-13（日） · **VOL.7** · **校对轮次：** 第 4 轮（syncB 后确认重校，独立校对员）
**校对日期：** 2026-12-07 · **核对对象：** `production/2026-w50/2026-w50-ko-pt/` syncB 后成品
（print PDF、web PDF、8 SVG、8 PNG 卡、`2026-w50-ko-pt.text.md`）+ SYNC-LOG（syncB）+ KIT §"core fix6 + evening-fill 同步" + FIX6-SCOPE.md
**SOP：** 按 §8 全量校对 + 附则一几何审计；SOP.md 全文已读（本地版为准）。
**说明：** 本轮为 syncB 重渲染后的全量确认重校（SOP §8.4：重渲染后须从头再做一轮全量校对）。
round3 的 FINAL 针对瘦身后、fill/syncB 前的产品，不覆盖本产品；本轮结论只针对下表这套产物。
syncB 日志的基线目录已被清理 agent 误删（AGENTS.md 2026-12-07 记），本轮不依赖已删基线，
全部结论均为本轮独立重测（freeze diff 直接对 core-ko 跑；keycheck 直接重跑）。

## 结论：FINAL — 本轮零问题

**本轮未发现任何问题。** B1/B2 在位且与核心逐字一致；fill/fix6 全部存活且逐项对过
外部信源（Final A 三家韩媒、AAA Day 2 Soompi/MyDramaList）；150 题逐题独立重推全对；
全部机械门禁独立复跑全绿；8 卡逐版目检干净。
本版达到 SOP §8.4 定稿标准（一整轮全量校对零问题），**FINAL，计入台账**。

## 问题清单

**无。** 本轮零问题，缺陷清单为空。

---

## 1. 产物核实（校对的是 syncB 后这套产物）

| 产物 | 大小 | SHA-256（本轮重测） | 与任务书/syncB 基线 |
|---|---|---|---|
| print `Lucerna-VOL7-ko-pt.pdf` | 8,913,892 B | `d5fb9e239a8c53511c8d149b9b7d068244485b6d09ee6a0ee6e2d0883da1a1c3` | 一致 |
| web `Lucerna-VOL7-ko-pt-web.pdf` | 3,180,604 B（< 7 MB） | `03e41eb635494e1e5f8d3326d040d4865350ffce2bf19d313140a0fa48974499` | 一致 |
| `2026-w50-ko-pt.text.md` | 42,577 B，1,158 行 | `7287a5b5033eefc0601cb27f9ec8d2e26769100e9b70ebdec9f1203fde8b7624` | 一致 |
| `ABSTRACT.txt` | 411 B，单行 | `360aa6756c7fc3cc7ee9bf78e38d2440262eecff8512d6443db9833f98ef472d` | 未动，与 round3 一致 |
| core-ko（参照基线） | print 68,918,710 B | `de39456d1019b928`（任务书所载，与 SYNC-LOG 一致） | — |

## 2. B1/B2 在产品中（本轮逐项实测）

- **B1：** P4 intro 含 `FC서울은 이미 일곱 번째 우승을 확정했어요.`（print/web 文字层各 1 处；
  源码 `content34.py:132`）；P7 金句栏同一句引文 1 处（`content7.py:123`，页码标注 4면），
  `check_core.py` P7 phrases 5/5 ok（含该句 verbatim）。
- **B2a :138：** `ACL — 서울·대전 본선 진출권 확정; 울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요` 在位；
  旧文 `본선 직행 확정` 全卷 0 处。
- **B2b :139：** `광주 잔류 — 승강 플레이오프 뒤에 정해져요` 在位；旧文 `강등 팀 — 승강` 全卷 0 处。
- **check_core.py（本轮重跑）：** gloss fails **0**；P7 phrases verbatim **True**；orphan issues **0**。
- **check_gloss.py（本轮重跑）：** 11 miss，与 round3 同集，逐项核实为已知误报三类
  （练习说明句 ×5 `빈칸에 알맞은 말을 넣으세요` 等、词典形 vs 屈折形 ×2 `사회를 보다`/`방청 신청`、
  换行拆分 ×2 `다음 주`/`문장이 맞으면 맞다` 等）——无新增 miss。

## 3. Fill / fix6 存活核实（本轮逐项实测 + 外部信源复核）

- **F1：** P5 正文 `장원영은 여섯 번째로 사회를 봤어요`；Q71 题干 `장원영은 ___번째로 AAA 사회를 봤어요`，键 **6**（P8 印刷键 + registry + Answers 三方一致）。
- **F2：** `12월 18일까지` 5 处：P5 正文、P5 日期 box、Q90 选项 A（纸面 `12월 18일 까지`，空格为排版断行）、
  P8 键 90 **A**（注 `até 18 de dezembro`）、Answers 节。Q90 唯一解 A。
- **Final A（12-06）：** 纸面 `대전 3-1 울산, 강원 1-1 FC서울, 전북 2-1 인천`；
  顺位 `FC서울 1위(74점), 대전 2위(59점), 울산 3위(57점), 강원 4위(55점·50득점), 전북 5위(55점·49득점), 인천 6위(52점)`。
  本轮对三家 12-06 赛后报道复核（fourfourtwo、일간스포츠、스타뉴스）：比分与顺位、得失球（강원 50 / 전북 49）**逐项一致**。
- **AAA Day-2 대상（7 类）：** 纸面 `가수 TXT · 노래·뮤직 프론티어 CORTIS · 퍼포먼스 NMIXX · 배우 박지훈 · 여배우 김유정 · 남배우 변우석`
  （CORTIS 独占 노래 + 뮤직 프론티어 2 类，计 7 类 / 6 人）。本轮对 Soompi / MyDramaList / kpopguidebook Day-2 名单复核：**逐项一致**。
  Day-1 box 亦在位：`대상: 앨범 ATEEZ · 무대 RIIZE · 뮤직 아이콘 ITZY · 배우 김선호 · 여배우 고윤정`，与 Day-1 公布一致。
- **ACL pending 行：** 措辞与裁定一致，未改动：`울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요`（:138 后半句）。
  按任务书不重议——仅核实措辞未变。
- **fix6 时态：** P5 回归段 `발매됐어요` ×1 / `나왔어요`（`발매돼요` 0 处）；P3 电影段 `개봉했어요` ×2；
  残留 `개봉해요` ×5 全为 청어 12-09（刊期内将来，E2 排除项，正确）；Q67/Q73 题干与 Q81 键已同步为过去时
  （`언제 나왔어요?` / `12월 ___일에 나왔어요` / 键 `EXO-KASE의 앨범은 12월 1일에 나왔어요`）。
- **fix6b P5 溢出修复：** 본상 box 在 P5 卡上完整无截断；trims 在位（`EXO의 새 유닛`、`HUI의 'Christmas Recipe'` 去 `크리스마스 프로젝트`；Disney+ 句无）；
  spill 0（见 §5）。P4-feature 旧警告 `FLOW OVERFLOW y=1181` 的 gloss box 在 P4 卡上目检完整、无截断、无重叠（occlusion 0 为准）。

## 4. 150 题逐题独立重推（本轮从头重做，不抄 round3）

**方法：** 通读 `.text.md` 全文 1,158 行（P1–P8 正文 + 全部练习题面），逐题从题面与正文重推答案，
再与 P8 印刷键核对；另跑三方机械核对（registry.json vs P8 印刷键 vs `.text.md` Answers 节）。
**结果：150/150 键与题面/正文一致，实质不符 0。**

- 三方核对：registry == P8 提取键 == `.text.md` Answers，**149/150 精确一致，0 不符**；
  唯一例外 Q150 为自由写作题（registry 键为占位说明、P8 键为 `✓`、`.text.md` 答案指向 H 节范文，
  三者均为该题的既定写法，非不符；与 round3 同裁定）。
- 分布：按版 10/18/18/18/18/18/12/38；与 round3 一致。
- 重点重核（逐题重推）：Q55（键 `12`）、Q64（键 `a`）、Q118（键 `B`，选项 `A. 9 · B. 12`）；
  Final B 相关题 Q47/Q52/Q61–Q64（比分/顺位与 P4 赛程框逐字对应）；Q67/Q73/Q81（fix6 时态同步后键不变）；
  Q71（键 6）、Q75（键 10，AAA 两天约 10 万席）、Q90（键 A，F2）；Q137–Q139 翻译题
  （葡语译文正确：`11 de dezembro é sexta-feira`——12-11 确为星期五；`A melhor altura para o kimjang em Gangneung é 12 de dezembro`；
  `O festival de inverno de Seul dura 52 dias`）；Q141–Q144 配对、Q133–Q136 造句、Q83–Q100 P6 表读数与判断题。
- **日期星期（`date -d`，Asia/Seoul 独立核验）：** 12-07 月、12-11 金、12-12 土、12-13 日、12-18 金、12-06 日、
  12-05 土、12-09 水、12-16 水、12-24 木、12-25 金、12-29 火、12-31 木、2027-01-04 月、2027-01-07 木、
  2027-01-31 日、2027-02-09 火、11-28 土、11-30 月、11-26 木、11-22 日、11-19 木、11-23 月、
  12-01 火、12-02 水、12-03 木、12-04 金——**全卷所写星期全部正确**。
- P8 写作范文 156 字（P8 卡片印「156자의 예가 있어요」；`.text.md` H 节与 round3 独立重数一致）。

### p8 keydiff=[137,138,139] 裁决（沿用 round3 / nl-de / nl-pt 先例）

- `p8.py compare`（core-ko P8 vs ko-pt P8）：**CLEAN**，missing=[]、extra=[]、keydiff=[137,138,139]。
  三题均为 E 翻译题答案键按读者语重定向（韩→葡 vs 韩→中），属构造预期，非失败。
- `p8.py compare`（self）：**CLEAN**，keydiff=[]。`p8.py extract`：noted set = **150/150**。

## 5. 机械门禁实测结果（本轮独立复跑，`tools/venv/bin/python`；驱动脚本与输出存于本轮 scratch）

| 门禁 | 本轮实测 | 结论 |
|---|---|---|
| `tools/freeze.py diff`（core-ko → ko-pt） | CJK **+12** / Latin **+431**；新增 CJK 12 字为读者语注释中引用的韩字（p7 `월/일`、p8 `시/수/정/어/청`）；与 round3 值逐项一致 | 通过 |
| `tools/p8.py extract` | noted set = **150/150**（1–150 连续） | 通过 |
| `tools/p8.py compare`（self） | **CLEAN**：keydiff=[] | 通过 |
| `tools/p8.py compare`（core-ko P8 vs ko-pt P8） | **CLEAN**：keydiff=[137,138,139]（翻译题韩→葡 vs 韩→中，属预期差异，已裁决，见 §4） | 通过 |
| 三方答案核对（registry.json vs P8 印刷键 vs `.text.md` Answers） | TOTAL 150；编号 1–150 连续；**实质不符 0**；唯一例外 Q150 为写作题既定写法 | 通过 |
| keycheck（`keycheck-fix6.py`，本轮重跑） | 7 mismatches [81, 132, 134, 135, 138, 139, 150]，与 syncB 值逐字节一致；逐项核实均为 P8 印刷**注**的截断/换行提取 artefact（键本身全对）+ Q150 既定写法；无实质不符 | 通过（informational） |
| `tools/occlusion_audit.py` | **0 flags**（自检通过：6 类 planted 标记全部触发，干净对照静默；本版 + core-ko 均为 0，NEW vs core 0） | 通过 |
| `tools/boxtitle_check.py` | 102 titles、1,201 body lines，**0 DEFECT、0 OBSERVE、0 marginal** | 通过 |
| `tools/spill_sweep.py` | 53 boxes、419 candidates，**0 SPILL**（419 OBSERVE 为候选计数，非缺陷） | 通过 |
| print/web 文字一致性 | PyMuPDF 逐页 8/8 一致；pdftotext `-layout` 全文 md5 两者一致 `b78178a2…` | 通过 |
| P8 答案最小字号（PyMuPDF 独立实测，775 spans） | **9.975pt**（≥9.75pt 下限；与 syncB 值一致） | 通过 |
| `check_core.py` / `check_gloss.py`（独立重跑） | check_core 0 issues（gloss 0 / phrases verbatim True / orphan 0）；check_gloss 11 miss 均核实为误报（见 §2） | 通过 |
| `.text.md` + 内容断言 | Answers 150/150；B1 句 print/web 各 1 处；:138/:139 在位、旧文 0 处；Final A 比分/顺位在 print 文字层；`인쇄 시점에 채워요` 0 处；web < 7 MB | 通过 |
| 内部标记扫描 | print/web 提取文本中 `TO-FILL`/`TODO`（大小写敏感）/`FIXME`/`VOL.6`/`2026-w49`/`占位`/`待写` 均为 0 命中（`todos` 1 处为葡语词，非标记）；全卷中文表意字 0 个；SVG 文本节点 `(지남)` 0 残留、CJK 仅 `三色蛾` 3 字（masthead 品牌 mark，core-ko p1 同样 1 处，继承非新增） | 通过 |
| 工作树说明 | 本轮未改动任何构建源码与版文件，未重渲染、未取锁、未 commit、未 push、未发 Discord、未跑 lint --write；未改 index.json | — |

## 6. 8 版逐版看渲染图（本轮全部看过）

P1–P8 全部目检：无溢出、无重叠、无压页脚、无孤行标题；页脚「Página N de 8」齐全。
P4：B1 句在 intro、Final A 框 + :138/:139 + gloss Nota 框完整，Q47–64 完整；
P5：AAA 본상 box（Day-1 + Day-2 대상）完整无截断，回归段过去时，Q65–82 完整；
P7：金句 8/8 逐字出自正文，B1 句标注 (4면)，Q101–112 完整，读者来信栏诚实注明为例信；
P8：150 题答案区完整，Q150 范文注「156자」在位。P3/P6 栏下半留白为空白、非缺陷（沿用 round1–3）。

## 观察项（不计入问题，沿用 round1 / round2 / round3 / core round 5 裁定，均未动）

- **练习题干的现在时惯用（P3/P5/P7，非阻塞）：** Q36「언폴드엑스는 ___월 26일에 시작돼요」、Q67「EXO-KASE의 앨범은 언제 나와요？」（已改 `나왔어요`）、
  Q71「장원영은 ___번째로 AAA 사회를 봐요」（已改 `봤어요`）——Q67/Q71 已随 fix6 改为过去时；Q36 仍为全卷练习题干现在时提问框惯用，日期与事实正确。
- **B2 「예정」定义措辞偏松（P7，非阻塞）：** B2 导语「예정은 정해진 날짜에 가까워요」。「가까워요」表述较松，但这是该栏自己的定义原文，
  Q112 的 B 项与之逐字对应、答案唯一，学习者不会因此选错。不列为问题；如改定义须同步改 Q112 B 项，**建议不动**。
- **Q110 C 干扰项陈旧（P7，非阻塞）：** C「12월 4일 목표」虽陈旧（12월 4일은 웰리힐리 실제 개장일，不再是任何一家的 목표），
  但对 오크밸리仍错、键唯一，不列为问题（core round 5 裁定原文）。
- **P5 日历框提及正文未展开的 김종현（非阻塞）：** 「12월 첫 주 노래 달력」框「12월 4일 – 마크, 김종현」中的 김종현
  未在 P5 正文段落中出现；但事实本身已核实属实（김종현 싱글 『행복지수』12-04 18:00 发行，round1 已核），
  日历框的职责即为列出当日全部发售，不列为问题。
- **P8 配对题简析末尾重复选项字母（非阻塞，妆容性冗余）：** 全部 16 条配对题简析（Q25–28、Q43–46、Q61–64、Q141–144）
  均以键字母结尾，此为核心登记表沿用的简析格式（core-ko 中文简析同样带尾字母），内容本身无误；不必为此单独重走校对。
- **P4-feature gloss box clamp 警告（非阻塞，已目检）：** run.py 旧警告 `FLOW OVERFLOW [P4-feature] y=1181` 仍在（syncB 全 8 版同现）；
  P4 卡目检 Nota 框完整、无截断、无重叠，occlusion 0 为准。

## 未验证清单

- **TO-FILL #5–#9 的事实本身**（韩史审议 12-07、12-11 当日新闻、Oak Valley 开业确认、12-07–13 实际天气、读者来信）：
  成稿时尚未发生或尚未公布，本轮只核实了占位诚实（P7 读者来信栏已注明为例信），未核实事实本身；填入后须重走一轮全量校对（SOP §8.4）。
  TO-FILL #1（Final A/ACL·강등）、#3（AAA 本상）、#4（F3 过去时）已于本轮填入并核实（见 §3）。
- **6 张图片的授权 API 未在本轮重复调用**（沿用 core round 1 2026-11-30 的 Wikimedia Commons API 复核；本轮逐一对过图注文字与卡片，无冒充当周照片）。

## 复核方法备注

- 全文精读以渲染成品（print/web PDF 提取文本 + 8 张 PNG 卡逐页目检）为准，`.text.md` 仅作对照；
  构建源码仅用于确认 B1/B2/F1/F2 的源码出处与 fix6/fix6b 存活。
- 150 题答案为**独立重推**（逐题读题面与正文推导，再与 P8 印刷键核对）+ 登记表-vs-P8-vs-`.text.md` 三方核对，
  非仅跑工具；日期全部用 `date -d`（Asia/Seoul）独立核验；Final A 与 AAA Day-2 对 2026-12-06 赛后/颁奖报道复核（三家韩媒 + Soompi/MyDramaList）。
- 本轮 scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-pt-confirm/`
  （run-gates-round4.py / gates-round4.json / p8-extract-*.json / p8-compare-*.json / occlusion.json /
  freeze-diff.json / three-way-round4.json / keycheck-pt.json）。

## 下一步（给协调员）

1. **本轮结论为 FINAL：** syncB 后确认重校零问题，ko-pt 可计入台账、走入仓流程。
2. KIT §9 的 SVG 指纹为瘦身后/填入前值（p3/p4/p5/p6/p8 已随 fill/syncB 变化）；入仓前如需更新 KIT 指纹，须由构建方按实测重写，不在本轮改动。
3. 印前 TO-FILL #5–#9 按期填入；填入后重走校对（SOP §8.4）。
4. 观察项 6 项建议继续不动（见上）。
