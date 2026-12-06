# FIX1-LOG — 2026-W50 ko-it（VOL.7）· round1 R1-1 修復

- 任务：只改 round1 唯一轻问题 R1-1；全量重渲染 + 全部门禁 + 8 卡目检；修完 ≠ 定稿（须 round2，另派）。
- 执行：ko-it-fix1 · 2026-12-05 07:00–07:20 UTC。

## 1. 改动（R1-1，唯一一处）

- 位置：`content56.py:236`（P6 B 组 Q92 的 `e.ex` 注）→ P8 答案区 `92. A — …`；`registry.json` Q92 note 由 `dump_reg.py` 随重建同步刷新。
- 原文：`Dal 2027: storia coreana = livello 3+ storia coreana`
- 改后：`Dal 2027: storia coreana = HanNeungGeom livello 3+`
- 题键 A 不变；事实不变；韩语正文、其余 149 题一字未动。
- **到场核实**：接手时 `content56.py:236` 已是改后措辞（mtime 2026-12-05 04:40:45 UTC，round1 报告 04:39 落盘之后）；旧串在 `content56.py` 中已无命中。旧措辞当时仍残留在 `registry.json:736`、出厂 SVG（p8）与三产物中，故仍须全量重建。本员未再改源码——改动原文以上述到场状态为准，核实方式：`grep -n "storia coreana" content56.py registry.json` + `sed -n '236p' content56.py`。

## 2. 渲染（单锁 + 内存门）

- 锁：只用 `hidden_files/w50/render.lock.d`；token `ko-it-fix1-2026-12-05T07:00:49Z`，07:00:49Z 起等（前任 it-de-fix1 07:00:54Z 释放），第 6 次尝试取到，07:05:25Z 验 token 后释放。未查/未取 `tools/render.lock.d`。
- 内存：渲染前 available 1579MB（≥500MB 门）；开工初 456MB 时未开渲染，等回升后才动手。
- 命令（`tools/venv/bin/python`）：`run.py` rc=0（TOTAL 150；0 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE）→ `dump_reg.py` rc=0（registry 150）→ `render.py` rc=0 → `tools/webpdf.py` rc=0 → `textmd.py` rc=0（546 项）→ `append_answers_b2.py` rc=0（附录 150/150）。
- 流末端与重建前一致：P1 headline 1706/1828、quiz 2491/2540；P2 ex 2309/2580；P3 ex 2113/2580；P4 ex 2053/2580；P5 ex 2284/2580；P6 feature 1062/1180、ex 2224/2580；P7 a2 1181、b1 1187、b2 1214、teaser 2544.7；P8 ex 531/1252、keys 2442/2540、photo 864.82。
- 日志：`hidden_files/w50/scratch-ko-it-fix1/`（`wait-lock-single.log`、`render-fix1-mem.log`、`run-fix1.log`、`dumpreg-fix1.log`、`render-fix1.log`、`webpdf-fix1.log`、`textmd-fix1.log`、`append-fix1.log`、`products-before.sha`、`products-after.sha`、`svg-before.sha`、`svg-after.sha`、`gates-fix1.log`、`gates-fix1.json`、`run-gates-fix1.py`）。

## 3. 三产物新 SHA（实测）

| 产物 | 字节 | SHA-256 |
|---|---|---|
| 印版 `Lucerna-VOL7-ko-it.pdf` | 67,481,036 | `405352c0b2491c15d6d53711f8d9fa969a910b80febe37b7052c4b82dd869747` |
| 网版 `Lucerna-VOL7-ko-it-web.pdf` | 3,710,011（< 7 MB） | `5846776c0da66f0ff867c928c964da1f10b54ad2e32bc641513a6413572d2cb1` |
| 文本 `2026-w50-ko-it.text.md` | 41,910（1129 行，546 项 + Answers 150/150） | `600df816024419da123e0c0387ee83cbd4b01cb29e234f787c7f00247dbc32a4`（未变：注不在 .text.md 内，键未动） |

- 旧 SHA（round1 核对）：印版 `f501103f…f0e0e` / 网版 `64f08e88…59c75a` / 文本同上。
- SVG：仅 p8 变化（`2727961b…` → `e7d7fcbe…`），其余 7 张逐字节不变——佐证只改 R1-1 一处。
- 抽查：印版/网版提取文本均含 `92. A — Dal 2027: storia coreana = HanNeungGeom livello 3+`；旧串在两版 PDF、registry、SVG 中均为 0 命中。

## 4. 门禁（构建方全校，最终 SVG 与最终渲染成品）

- PASS — freeze baseline：8/8 SVGs byte-identical，rc=0
- PASS — freeze diff：CJK 净增 12（与 round1 同值：P7 월/일 ×1；P8 10 字）；Latin +429
- PASS — p8 extract 150/150；compare CLEAN（missing=[] extra=[] keydiff=[137, 138, 139]，翻译题豁免）
- PASS — occlusion 0 flags（selftest OK，6 类全触发，干净对照静默）
- PASS — boxtitle 0 DEFECT（95 titles，1063 body lines，0 OBSERVE，0 marginal）
- PASS — spill 0 SPILL（53 boxes，399 candidates，0 SPILL）
- PASS — check_core rc=0（gloss 0 失败；P7 短语 8/8 原文；orphan 0；日期全验）
- PASS — check_gloss 11 fails，全部为 KIT §5 已裁定假阳性同集，无新 fails
- PASS — print/web 文字层：pdftotext 三模式逐字节一致（raw 52,492 B / -layout 102,731 B / -raw 51,450 B，print==web）；PyMuPDF 逐页 8/8 相等（82,778 B）；两版各 8 页
- PASS — P8 最小字号 9.975pt ≥ 9.75pt（印版/网版同值；P8 全 775 spans）
- PASS — .text.md：1129 行，标题 `# VOL.7 · Korean text · Italian explanations`；Answers 附录 150 条 distinct、1–150 连续
- PASS — 泄漏扫描：TO-FILL / TODO / FIXME / VOL.6 / 2026-w49 / W49 均为 0

## 5. 8 卡目检（2026-12-05，最终渲染 cards/，逐张读完）

- P1 표지、P2 생활、P3 문화、P4 스포츠、P5 청년、P6 깊이 읽기、P7 말 공부、P8 시험과 답——无溢出、无重叠、无压页脚、无豆腐块、无截断选项。
- P6 Q92 题干完整（`2027년부터 9급 공무원 한국사 과목은 무엇으로 대체돼요? A. 한능검 3급 이상 · B. 수능 성적 · C. 면접`）；P8 答案区 92. A 新注在卡片上肉眼可读，答案 1–150 齐全，末行远在页脚之上；P7 Q102 三选项完整三行；6 张照片图注与出处齐全。

## 6. 状态

- fix1 完成：R1-1 已修 + 全量重渲染 + 门禁全绿 + 8 卡目检通过。**修完 ≠ 定稿**——须 round2 从头全量校对（另派），零问题方可定稿。
- 未做：未 reset、未 stash、未 git push、未跑 lint --write、未碰其他周/版、未 commit。
