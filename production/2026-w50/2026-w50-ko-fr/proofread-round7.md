# W50 ko-fr Round 7 校对报告（post-R6-1-fix re-proof，SOP §8）

- 版：2026-w50-ko-fr，刊期 2026-12-07–2026-12-13，VOL.7
- 校对日期：2026-12-07
- 校对员：round7 独立校对（post-R6-1-fix）
- **结论：FINAL——0 项阻塞问题。** R6-1 已修复并验证；事实已新鲜重核；全部回归与机械门禁通过。
- 前提：round6 的 NOT FINAL 仅因 R6-1；本轮为 FIX6 重渲后产品的完整重校。

## 0. 成品指纹（实测，与 FIX6 基线逐字节一致）

| 产物 | 字节 | SHA-256 |
|---|---|---|
| 印版 `Lucerna-VOL7-ko-fr.pdf` | 8,915,555 | `10ab6badcfff4d31d01342d526165a543a1aa02c320d0411b7c39077936bbe52` |
| 网版 `Lucerna-VOL7-ko-fr-web.pdf` | 3,176,803（< 7 MB） | `ec4ccf8d1c92967a113817f5f4b6031b9b59b2efe3f9c0743ca3907915fafdcc` |
| 文本导出 `2026-w50-ko-fr.text.md` | 42,596 / 1,158 行 / 560 项 + Answers 附录 150/150 | `e73717170712062f2c9635229d273d125a5a2a92d4e750c9ff8c39acddb0d3de` |

依据核心：core-ko FIX-B print `de39456d1019b928`（实测一致）。registry.json `c3af4a75…0fa7`，与 round6/FIX6 相同，未动。

## 1. R6-1 修复验证：通过

- 源码 content56.py:72/78：gloss 现为 `Les vacances d'hiver varient selon l'école.`（一行）；韩文原文 `756개교 집계예요.` 未动；无练习被触碰。
- 印版文字层：该 gloss 在一行（default:1261）；`l'écol` 行尾断片 0 处，`e: 756` 行首 0 处；全版无 `l'écol` 残留。
- 全版 SVG 拉丁断词扫描（scan_latin_break.py，FIX6 同款）：CLEAN，0 真断词（唯一候选 P8 `soir`+`b` 已裁决为假阳性：`soir` 为完整词，次行为新题 `25. b`）。
- P5 卡片目检（110dpi 全页 + 220dpi 放大）：겨울방학 계획 box 内韩文完整（含 `756개교 집계예요.`），gloss 一行完整在框内，无截断、无溢出。

## 2. 事实新鲜重核（2026-12-07 当日检索，非沿用 round5）

- **K League Final A（12-06）**：대전 3-1 울산、강원 1-1 FC서울、전북 2-1 인천——일간스포츠/머니투데이/포포투三源一致。最终顺位：FC서울 1위 74점、대전 2위 59점、울산 3위 57점、강원 4위 55점·50득점、전북 5위 55점·49득점、인천 6위 52점——与版面逐字一致。
- **Final B**：제주 7위 54점、안양 8위 53점、포항 9위 45점、김천 10위 44점、부천 11위 33점、광주 12위 29점——与版面一致。
- **AAA Day-2 대상 7 项**（Soompi/스타뉴스/kpopstarz）：가수 TXT、노래 CORTIS、뮤직 프론티어 CORTIS、퍼포먼스 NMIXX、배우 박지훈、여배우 김유정、남배우 변우석——与版面 7 项逐字一致；장원영 6번째 사회（t2online "sixth consecutive assignment"）亦确认。
- **ACL pending 行**：wording 未动——「울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요」；多源确认 3–5 位出战大会确由 코리아컵结果决定（pending 状态属实），按任务要求不重议裁定。

## 3. 回归：round6 全部通过项存活

- B1/B2：P4 恢复句、P7 引文逐字一致；ACL tuple「본선 진출권 확정」、광주 잔류 1 行式在位；旧串全产品 0 残留；check_core gloss fails 0、verbatim True、orphan 0。
- F1：Q71 键 `6`；F2：「12월 18일까지」5 处齐全（P6 正文、P6 日期 box、Q90 选项 A、registry Q90 注 `au plus tard le 18 déc.`、附录 Q90 键 A）。
- Final A + Final B、AAA Day-1 5 项、fix6 时态（발매됐어요/나왔어요/개봉했어요）、Q67/Q73/Q81 全部在位且与 core 逐字一致。
- fix6b P5 spill 0（§5）；round5 O1–O4 沿用，无变化。

## 4. 150 题逐题重推

通读 `.text.md` 全文（1,158 行），逐题按正文重推题键：Q1–Q150 全部与正文一致（含配对集 Q25–28、Q43–46、Q61–64、Q141–144；Q137–139 法译；Q150 写作）。三方比对（registry vs 附录 vs P8 印键）：附录 150/150 连续，registry 对附录 0 差异（Q150 名义差异与 round5 相同：印 `✓`、registry 为开放题标记）。日期星期 `date -d`（Asia/Seoul）全核：12-05 六、12-06 日、12-07 一、12-09 三、12-11 五、12-12 六、12-13 日、12-16 三、12-18 五、12-24 四、12-25 五、11-28 六、11-30 一。

## 5. 机械门禁：独立重跑，全部通过（RC=0）

脚本与日志在 `hidden_files/w50/scratch-ko-fr-round7/`（`run-gates-r7.sh`、`gates-fix7.log`，29 次运行全 RC=0）：

- `freeze.py baseline`：8/8 SVG 与源码重建逐字节相同。
- freeze diff vs round6 基线：**仅 P5 一处**——删 `…l'écol` + `e: 756 écoles comptées.`，增 `Les vacances d'hiver varient selon l'école.`；其余 7 页 0 变化，全版 CJK 0 变化。
- P4-only check 9/9 PASS；`p8.py extract` 150/150；自比对 CLEAN（missing=[]、extra=0、keydiff=[]）。
- keycheck：mismatch 15 项，与 round6 集逐项相同 [44, 81, 89, 90, 92, 97, 109, 115, 133, 134, 135, 136, 138, 140, 150]——全部为 P8 长注解析截断的已知 artefact 类，无一涉及 FIX6 改动。
- `occlusion_audit.py`：0 标记。`boxtitle_check.py`：102 标题、1,203 正文行、0 缺陷。`spill_sweep.py`：53 框、425 候选、0 溢出。
- `check_gloss.py`：11 项未命中，与 round5/round6 名义值相同（已裁决串）。`f5_svgcheck.py`：1,263 visual lines，190 选项 0 split；`f8_check2.py`：51 call-site strings，0 missing；P8 最小字号 9.975pt（≥9.75pt 门槛）。
- `pdftotext` 三模式印版==网版逐字节相同：默认 52,934 B、`-layout` 107,496 B、`-raw` 51,937 B。
- 泄漏扫描（TO-FILL/TODO/FIXME/VOL.6/2026-w49/W49）：0 命中。产品检查（8 页、registry 150 连续、P5 65–82 / P6 83–100、web < 7 MB）PASS；check_p8d PASS。
- 已知 cosmetic 警告（与 core FIX-B run 2 相同，非新问题）：`FLOW OVERFLOW [P4-feature] col 2 y=1181 need 98 bottom 1180`——见观察 R7-O1。
- Registry 分布：按页 10/18/18/18/18/18/12/38；按级 A2 51 / B1 72 / B2 27；按型与 round5/round6 相同。
- ABSTRACT.txt：单行法语，无 ASCII 引号，含刊名/目标语/A2–B2/150 题/真实话题。✓

## 6. 8 页精读 + P4/P5 卡片目检

P4 全页目检：Final A/B box、ACL 行、광주 잔류、B1 句、Note boxes、왜 box、「12월의 축구 일정」表、Q47–64 全部清晰完整。P5 全页目检：AAA 两 box、F1 句、时态句、Q65–82 完整；R6-1 修复处干净（§1）。其余 6 页文本层已逐行精读，无新增问题；P8 答案 1–150 齐全。

## 7. 观察项（均无需修改，不构成问题）

| 编号 | 位置 | 内容 |
|---|---|---|
| R7-O1 | P4「왜…」Note box | box 底边轻触「12월의 축구 일정」栏目标题的绿色分隔线（即 §5 的 FLOW OVERFLOW，1px 越界）；文字无一被盖、无断行，occlusion 0 标记；与 core FIX-B run 2、round6 同态。无需修改 |
| R5-O1～O4 | 沿用 round5 | P2/P6 12 月 1 日首尔气温 1°之差（在已公布预报区间内）；P5「756개교 집계」未找到单源（有「학교마다 달라요」限定）；Q77 注 `numéros` 可接受；`.text.md` 首行双 `#` 导出器格式。四项均无需修改 |

## 8. 结论

**FINAL。** R6-1 已修复并三重验证（源码/文字层/全版扫描 + 目检）；K League 与 AAA 事实当日新鲜重核全部一致；150 题重推无误；全部机械门禁 RC=0；freeze diff 证明 FIX6 仅动了 P5 gloss 一行。本版可定稿。
