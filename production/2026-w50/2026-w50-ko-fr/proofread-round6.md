# W50 ko-fr Round 6 校对报告（syncB 后确认重校，SOP §8 第 4 条）

- 版：2026-w50-ko-fr，刊期 2026-12-07–2026-12-13，VOL.7
- 校对日期：2026-12-07
- 校对员：round6 独立校对（post-syncB confirmation）
- **结论：NOT FINAL——1 项阻塞问题（R6-1）。其余全部通过。**
- 前提：round5 的 FINAL 授予的是 syncB 前产品，不覆盖本产品；本轮为 syncB 后产品的完整重校。

## 0. 成品指纹（实测，与 syncB 基线逐字节一致）

| 产物 | 字节 | SHA-256 |
|---|---|---|
| 印版 `Lucerna-VOL7-ko-fr.pdf` | 8,915,580 | `bf6517639e67a6a318130bc76c900065e90b9330755869774151660ac155cbaa` |
| 网版 `Lucerna-VOL7-ko-fr-web.pdf` | 3,176,834（< 7 MB） | `a72fdc952418933589adf9d96d018dc950eb5c737086ae1e6f96ecd1af529795` |
| 文本导出 `2026-w50-ko-fr.text.md` | 42,620 / 1,158 行 / 560 项 + Answers 附录 150/150 | `224781baea9cae73b7466274d9ee7df6fa137c50480474e9c6ff3cdfc31a039f` |

依据核心：core-ko FIX-B print `de39456d1019b928`（68,918,710 B），与 syncB SYNC-LOG 一致。

## 1. B1/B2 在产品中：全部确认

- B1：P4 intro 恢复句「FC서울은 이미 일곱 번째 우승을 확정했어요.」在源码（content34.py:132）、.text.md、印版文字层（P4 首段）三处在位；旧串无残留。
- B1 引用源：P7「本周金句」引文 content7.py:123「FC서울은 이미 일곱 번째 우승을 확정했어요」（法译 `Le FC Séoul a déjà assuré un septième titre.`，页码 4면）与 P4 句逐字一致——P7 引文的唯一原文来源已恢复。
- B2a：:138 ACL tuple「본선 진출권 확정」在位（源码 / .text.md / 印版 P4 box）；旧串「본선 직행 확정」全产品 0 残留。
- B2b：:139「광주 잔류 — 승강 플레이오프 뒤에 정해져요」（1 行式）在位；旧串「강등 팀」全产品 0 残留。
- check_core.py：gloss fails 0、phrases all verbatim True、orphan issues 0。

## 2. Fill / fix6 存活：全部确认

- F1：P5 正文「장원영은 여섯 번째로 사회를 봤어요」在位；Q71 键 `6`（注 `Jang Won-young présente les AAA pour la 6e fois`）。
- F2：「12월 18일까지」5 处齐全——P6 正文、P6 日期 box、Q90 选项 A（渲染作 `12월 18일 까지`，与源码空格一致）、Q90 注（`au plus tard le 18 déc.`）、Answers 附录 Q90 键 A；Q90 键 A。
- Final A：P4 box「12월 6일 파이널A — 대전 3-1 울산, 강원 1-1 FC서울, 전북 2-1 인천」+ 顺位「FC서울 1위(74점), 대전 2위(59점), 울산 3위(57점), 강원 4위(55점·50득점), 전북 5위(55점·49득점), 인천 6위(52점)」在位（源码 / 印版文字层）。
- Final B：P4 box 比分 + 顺位（제주 7위 54점 … 광주 12위 29점）在位。
- AAA Day 2：本상 box「2일 차 대상： 가수 TXT · 노래·뮤직 프론티어 CORTIS · 퍼포먼스 NMIXX · 배우 박지훈 · 여배우 김유정 · 남배우 변우석」在位——7 项（노래与뮤직 프론티어为两项），与 core-ko content56.py:27 逐字一致；Day-1 5 项亦在位。
- ACL pending 行： wording 未动——「울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요」，在位（源码 :138 / 印版 P4 box）；按任务要求不重议其正确性。
- fix6 时态：발매됐어요 / 나왔어요 / 개봉했어요 在位（content56.py:31、content34.py:20）；Q67 题干「EXO-KASE의 앨범은 언제 나왔어요?」与 core 逐字一致，Q73 题干「코드 쿤스트의 6집은 12월 ___일에 나왔어요.」与 core 逐字一致，Q81 键「EXO-KASE의 앨범은 12월 1일에 나왔어요.」。
- fix6b P5 overflow 修复：spill sweep 0 溢出（§6）；P5 卡片目检无溢出（§7，R6-1 除外）。

## 3. 阻塞问题（1 项）

| 编号 | 位置 | 问题 | 证据 |
|---|---|---|---|
| R6-1 | P5 右栏「겨울방학 계획」box，法语 gloss 行 | 法语单词 `l'école` 被从中间断开、无连字符换行：第 1 行末 `…selon l'écol`，第 2 行首 `e: 756 écoles comptées.` | P5 卡片目检 + 放大裁图确认；印版文字层同（`l'écol` 成行）；源码 content56.py:72/78 的 gloss 串本身正确（`Les vacances d'hiver varient selon l'école : 756 écoles comptées.`），是渲染换行把词断开了。全版 SVG 拉丁换行扫描只此一处真断词（另两处候选为正常词界换行） |

- 性质：排版可见错误（法语词断行须带连字符），不是内容判断问题；自 F5 起即存在，round5 的 P5 目检未检出，round5 FINAL 不覆盖本产品——本轮检出即须修。
- 修复方向（builder 定）：缩短该 gloss（如去 `: 756 écoles comptées` 的重复信息或改写短句），使 `l'école` 不落行末；改源码 → 整期重渲染 → 另起完整重校轮（round 7）。本轮不改、不渲染。

## 4. 150 题逐题独立重推

通读 `.text.md` 全文（1,158 行），逐题按正文重推题键：Q1–Q150 全部与正文一致（含配对集 Q25–28 b/a/c/d、Q43–46 b/d/c/a、Q61–64 b/d/c/a、Q141–144 a/c/d/b；Q137–139 法译；Q150 写作）。三方比对（registry vs 附录 vs P8 印键）：附录 150/150 连续，registry 对附录仅 Q150 名义差异（印为 `✓`、registry 键为开放题标记，写作题预期如此，与 round5 相同）。

## 5. 日期星期：`date -d` 核实（Asia/Seoul）

12-05 六、12-06 日、12-07 一、12-09 三、12-11 五、12-12 六、12-13 日、12-16 三、12-18 五、12-24 四、12-25 五、11-28 六、11-30 一——文中星期写法全部正确。

## 6. 机械门禁：独立重跑，全部通过（RC=0）

脚本与日志在 `hidden_files/w50/scratch-ko-fr-confirm/`（`run-gates-r6.sh`、`gates-r6.log`）：

- `freeze.py baseline`：8/8 SVG 与源码重建逐字节相同（p1 `a3cf98dd…`、p2 `842507af…`、p3 `4373e3d9…`、p4 `49622483…`、p5 `b7f6aeb0…`、p6 `41733a05…`、p7 `02b72529…`、p8 `03890a8b…`）。
- freeze diff 说明：pre-syncB prefix 已于 2026-12-07 ~04:59 UTC 被另一 agent 删除（后查明为 00:54 派出的清理 agent 所删；AGENTS.md 2026-12-07 增补），故用 syncB 同款 `p4_only_check.py` 替代：9/9 PASS（B1/B2a/B2b 新串仅在 P4，旧串全版无，P7 仅引文 1 处）。
- `p8.py extract` 150/150；自比对 CLEAN（missing=[]、extra=0、keydiff=[]）。
- keycheck：mismatch 15 项 [44, 81, 89, 90, 92, 97, 109, 115, 133, 134, 135, 136, 138, 140, 150]，与 syncB 集逐项相同——全部是 P8 长注解析截断的已知 artefact 类（每对的韩文键完全一致），无一涉及 syncB 改动。
- `occlusion_audit.py`：自检通过，0 标记。`boxtitle_check.py`：102 标题、1,204 正文行、0 缺陷。`spill_sweep.py`：53 框、425 候选、0 溢出。
- `check_core.py` rc=0（§1）；`check_gloss.py` 11 项未命中，与 round5 / syncB 的名义值相同（已裁决串）。
- `f5_svgcheck.py`：1,264 visual lines，190 选项 0 split；`f8_check2.py`：51 call-site strings，0 missing；P8 最小字号 9.975pt（≥9.75pt 门槛）。
- `pdftotext` 三模式印版==网版逐字节相同：默认 52,958 B、`-layout` 107,625 B、`-raw` 51,961 B。
- 泄漏扫描（TO-FILL/TODO/FIXME/VOL.6/2026-w49/W49）：0 命中。产品检查（8 页、registry 150 连续、P5 65–82 / P6 83–100、web < 7 MB）PASS；check_p8d PASS。
- 已知 cosmetic 警告（与 core FIX-B run 2 相同，非新问题）：`FLOW OVERFLOW [P4-feature] col 2 y=1181 need 98 bottom 1180`——见观察 R6-O1。
- Registry 分布：按页 10/18/18/18/18/18/12/38；按级 A2 51 / B1 72 / B2 27；按型与 round5 相同。
- ABSTRACT.txt：单行法语，无 ASCII 引号，含刊名/目标语/A2–B2/150 题/真实话题。✓

## 7. 8 页精读 + P4/P5 卡片目检

P4 卡片：B1 句、Final A/B box、ACL 行、광주 잔류、gloss Note 全部在位清晰；Q47–64 题面完整。P5 卡片：AAA 两 box、F1 句、时态句、Q65–82 完整；唯 R6-1 一处断词。其余 6 页（P1/P2/P3/P6/P7/P8）文本层已逐行精读，无新增问题；P8 答案 1–150 齐全。

## 8. 观察项（均无需修改，不构成问题）

| 编号 | 位置 | 内容 |
|---|---|---|
| R6-O1 | P4「왜…」Note box | box 底边轻触「12월의 축구 일정」栏目标题的绿色分隔线（即 §6 的 FLOW OVERFLOW，1px 越界）；文字无一被盖、无断行，occlusion 0 标记；与 core FIX-B run 2 同态，8 版同款。无需修改 |
| R5-O1～O4 | 沿用 round5 | P2/P6 12 月 1 日首尔气温 1°之差（在已公布预报区间内）；P5「756개교 집계」未找到单源（有「학교마다 달라요」限定）；Q77 注 `numéros` 可接受；`.text.md` 首行双 `#` 导出器格式。四项均无需修改 |

## 9. 事实新鲜度说明（诚实记录）

本轮未重做全网事实检索：事实层已由 round5 于 2026-12-02 新鲜核实，且 freeze baseline 8/8 证明源码到 SVG 与 round5 后历次同步一致、除 syncB 三处外无改动；syncB 三处事实（FC서울 7 冠、ACL 진출권、광주 잔류）沿用 core FIX-B 的裁定与 round5 的 K 联赛核实（11 月 28 日 4–1 大田、27,477 人、孙正范 2 球、7 冠年份表）。R6-1 修复重渲后，round 7 须重跑本轮全部内容。

## 10. 结论

**NOT FINAL。** 除 R6-1 外全部通过：B1/B2 在位、fill/fix6 存活、150 题重推无误、全部机械门禁 RC=0、日期全核、P4/P5 目检干净。修好 R6-1（缩短 P5 法语 gloss → 重渲染 → round 7 完整重校）后方可定稿。
