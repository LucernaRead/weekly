# 独立校对报告 — 第 4 轮（2026-W50 ko-es，POST-SYNCB 确认重校）

**版本：** 2026-w50-ko-es（韩语 × 西班牙语）· VOL.7 · 刊期 2026-12-07–2026-12-13
**校对员：** 独立校对员（第 4 轮）· **校对日期：** 2026-12-07（UTC 05:17–05:40）
**核对对象：** B1/B2 同步后重渲染的印版/网版（2026-12-07 04:33 UTC）+ `.text.md` + 源码 + SVG + 核心对照
**结论：定稿（FINAL）** —— B1/B2 三处全在位（§1）；fill/fix6 全部存活（§2）；150 题全量重推、机械门禁全绿、P4/P5 几何目检干净（§3–§4）；零问题轮。round3 的定稿只覆盖 pre-fill 产品，本轮 FINAL 覆盖当前产品。

> 注：pre-syncB scratch（scratch-ko-sync-dec06 / fixB / fill）已被另一 agent 删除，sync 日志原路径已无；本轮依据生产目录源码 + KIT + 任务书逐项重验，未依赖已删日志。freeze prefix baseline 同样缺失，改用 P4-only 替代检查（与 syncB 同法）。

## 0. 产物核对（本轮实测）

| 产物 | 字节 | SHA-256 |
|---|---|---|
| 印版 `Lucerna-VOL7-ko-es.pdf` | 67,493,635 | `d9e32335682fcff1908045c3d2c3b4fbc06759d31c8feee65cf7e2eeb309e650` |
| 网版 `Lucerna-VOL7-ko-es-web.pdf` | 3,721,478（< 7 MB） | `df1868f6cad5a0d56203d48cb9a432c2aa7a226c389c7303302641436f3739b1` |
| 文本导出 `2026-w50-ko-es.text.md` | 42,602 / 1,158 行 / 560 项 | `3c667ae4adfc3e18e3de3543ddb7bc3aaff2075efc9edc0e41295962e6a93845` |

- 与任务书基线 SHA 逐字节一致；核心对照 core-ko 印版 `de39456d1019b928…`（68,918,710 B）已验。
- 印版/网版 pdftotext 三模式逐字节一致：default 52,996 / -layout 108,027 / -raw 52,008（`cmp` 全 RC=0）。
- 150 题；级别 A2 51 / B1 72 / B2 27；按版 10/18/18/18/18/18/12/38；Answers 附录 150/150，按页分组；P8 最小字号 9.975pt（答案区 329 spans 最小/中位 9.975pt；门槛 9.75pt）。
- print/web 文本与 `.text.md` 中 TO-FILL/TODO/FIXME/VOL.6/2026-w49/W49 均 0 命中。

## 1. B1/B2 在产品中逐项核实（源码 → SVG → 印版 → 网版 → `.text.md`）

| # | 项 | 核实结果 |
|---|---|---|
| B1 | P4 intro 恢复句 | content34.py:132 ✓ "FC서울은 이미 일곱 번째 우승을 확정했어요."；印版文字层 ×1、`.text.md` ×2（P4 正文 + P7 引文）；与 core-ko content34.py:132 逐字相同 |
| B1 | P7 引文来源 | content7.py:123 ✓ "「FC서울은 이미 일곱 번째 우승을 확정했어요」" + 西语译 "El FC Seúl ya tiene asegurado un séptimo título."（4면）；check_core P7 短语 8/8 verbatim，含本句 ✓ |
| B2a | :138 ACL | content34.py:138 ✓ "ACL — 서울·대전 본선 진출권 확정; 울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요"；旧串 "본선 직행 확정" 全版 0 ✓ |
| B2b | :139 강등 | content34.py:139 ✓ "광주 잔류 — 승강 플레이오프 뒤에 정해져요"（1 行式）；旧串 "강등 팀" 全版 0 ✓ |

- P4-only 替代检查 9/9 PASS：B1/B2a/B2b 新串仅在 P4，旧串全版无，P7 引文恰 1 处。
- ACL "pending" 行措辞与 KIT 同步记录一致，未重议（任务书：3 轮独立裁决已定，确认措辞未动即可）。

## 2. Fill / fix6 存活核查（全部在位）

| # | 项 | 核实结果 |
|---|---|---|
| F1 | 恢复句 + Q71 | "장원영은 여섯 번째로 사회를 봤어요" 正文 ×1（`.text.md`:607）；Q71 键 `6`，注 "Jang Won-young presenta los AAA por 6.ª vez"；附录 `71. 6` ✓ |
| F2 | "12월 18일까지" 5 处 | 正文（content56:150 / `.text.md`:751）✓；日期 box（:156 / :763）✓；Q90 选项 A（content56:233，"12월 18일 까지"——空格写法与 core-ko 逐字相同，继承非改动）✓；Q90 注 "hasta el 18 dic." ✓；附录 `90. A` ✓ |
| Final A | 比分/顺位 | "12월 6일 파이널A — 대전 3-1 울산, 강원 1-1 FC서울, 전북 2-1 인천" ✓；顺位 "FC서울 1위(74점), 대전 2위(59점), 울산 3위(57점), 강원 4위(55점·50득점), 전북 5위(55점·49득점), 인천 6위(52점)" ✓ |
| AAA | Day-2 대상 7 项 | 본상 box：Day-1 대상 5 项（ATEEZ/RIIZE/ITZY/김선호/고윤정）+ Day-2 대상 7 项（TXT · 노래 CORTIS · 뮤직 프론티어 CORTIS · NMIXX · 박지훈 · 김유정 · 변우석）✓；与 core 逐字相同 |
| fix6 | 时态修正 | 발매됐어요/나왔어요/개봉했어요 在位（content56:31、content34:20）；Q67/Q73/Q81 stems 均为 나왔어요 形，键 A / 3 / 句子键不变，Q81 键文本为新形 "EXO-KASE의 앨범은 12월 1일에 나왔어요." ✓ |
| fix6 | P5 标题 + Day-1 box | "AAA 2026 — 인기상과 본상이 정해졌어요" ✓；본상 box 完整（见上）✓ |
| fix6b | P5 溢出修复 | 본상 box 在 P5 渲染图上完整无溢出（§4 目检）；`sweep_fix6` 0 flags；occlusion 0 ✓ |
| fix5 | 先前修正存活 | Final B 比分/顺位、Q55 键 `12`、Q64 键 `a`、Q118 键 `B`、错字 `(지난)`、M1 12일 9 项全部在位（与 round3 §2–§3 一致，无回归）✓ |

## 3. 全量重校（150 题重推 + 门禁重跑 + 全文精读）

### 3.1 150 题全量比对（登记表 vs 附录 vs P8 印刷）

- 附录 150 项、编号 1–150 连续；与登记表逐项比对仅 1 处名义差异——Q150（登记表键为说明文字，附录/印刷为 `✓ Texto modelo…(156 caracteres)`），写作题既定印法（round1 已定观察，非不符）。范文 156 字（去空白）重数通过 ✓。
- Q55/Q64/Q118/Q71/Q90/Q67/Q73/Q81 逐题重推：题面—正文—登记表—附录四方一致（§2 表）。
- 抽查重推：P2 配对 25=b、26=a、27=c、28=d；P3 43=b、44=d、45=c、46=a；P4 61=b、62=d、63=c、64=a；P5 造句 79–82；P6 判断 Q97 틀리다、Q98 맞다、Q99 맞다、Q100 틀리다；P7 101–112；Q102 A 唯一；Q137–139 西语范文译文、Q140 韩语句子：与 round3 核实一致，未动 ✓。
- 星期重验（`date -d`，Asia/Seoul）：12-07 周一、12-09 周三、12-11 周五、12-12 周六、12-13 周日、12-05 周六、12-06 周日、11-28 周六、11-30 周一，全部与正文一致 ✓。
- 百分比合计：12월 50/40/10、1월 40/40/20，均 100% ✓。
- `.text.md` 全文 1,158 行逐行精读（P1–P8）：韩语拼写/日期/数字、西语讲解层（gloss 逐条对照正文，注释词均真实出现）无问题；P8 节标题 A–H 齐全，D 出现一次、C<D<E ✓。

### 3.2 机械门禁独立重跑（只读；日志 `scratch-ko-es-confirm/gates-r4-es.log`）

| 门禁 | 本轮实测 |
|---|---|
| `freeze.py baseline`（源码重建 vs 已发 SVG） | **8/8 字节一致**，rc=0 |
| P4-only 替代检查 | **9/9 PASS**（见 §1） |
| `p8.py extract` | 150/150（keys 150，noted 150） |
| `p8.py compare` 自比对 | CLEAN（missing=[]，keydiff=[]） |
| keycheck（三方：登记表 vs P8 印刷行） | 13 处名义差异 [44, 81, 92, 97, 109, 132, 133, 134, 135, 136, 138, 140, 150]，与 syncB 集逐项相同，全部为长注释 P8 解析截断 artifact，韩文键文本本身一致；无一涉及 55/64/118/71/90 |
| `occlusion_audit.py` | selftest OK（六类全触发），**0 flags** |
| `boxtitle_check.py` | 102 titles，1,204 body lines，**0 DEFECT，0 OBSERVE，1 marginal**（P5 'La juventud en cifras'，与 round3 同项，容差内） |
| `spill_sweep.py` | 53 boxes，421 candidates，**0 SPILL** |
| `check_core.py` / `check_gloss.py` | rc=0；core gloss 0 失败、短语 verbatim True、orphan 0；gloss 11 fails，全部为已裁定假阳性同类（指令句/词典形-屈折形/换行切分），与 B1/B2 改动无关 |
| f5_svgcheck | 1,260 visual lines，190 个选项 0 split |
| f8_check2 | 51 call-site strings，0 missing，答案键形行 0 条 |
| P8 最小字号 | 9.975pt（答案区 329 spans 最小/中位 9.975pt） |
| overflow sweep | 0 flags |
| leakage 扫描 | 0 命中 |
| 产品检查 | web < 7 MB；`.text.md` 8 页；registry 150 连续，P5 65–82、P6 83–100 连续 |
| check_p8d | P8 D 标题一次、C<D<E ✓ |
| pdftotext 三模式印版==网版 | default 52,996 / -layout 108,027 / -raw 52,008，`cmp` 全 RC=0 |

- 注：run.py 有 1 条 `FLOW OVERFLOW [P4-feature] y=1181 need 98`（与核心 FIX-B run 相同：末列 gloss box 被 clamp 在 y=1180；occlusion 0 为准，无重叠、无截断）。

## 4. 几何目检 P4/P5（当前印版渲染，100 DPI 全页）

- **P4**：干净。B1 句在正文首段；Final A/B 框四行完整（比分 + 顺位 + ACL 行 + 광주 잔류行）；승강 PO 段落完整；赛程表 12월 12일 2차전高亮；K리그 달력 "승강 2차전: 12월 12일"；Q64 选项 a 完整；练习 A–D 齐全；无溢出、重叠、压页脚。
- **P5**：干净。标题「인기상과 본상이 정해졌어요」；인기상 box 6 行 + 본상 box（Day-1 5 项 + Day-2 7 项）完整，无溢出（fix6b 修复在位）；冬令营框 "756개교 집계"完整；练习 65–82 齐全；页脚干净。

## 5. 说明与观察（不计入问题）

- **Q150** 登记表 vs 附录表述不一致仍在（见 §3.1），读者面正确，仅内部登记表措辞不统一，round1 已定为观察，不升级。
- **Q90 选项 A "12월 18일 까지"** 带空格，与 core-ko content56.py:233 逐字相同，为继承写法，非同步改动；键 A 不受影响。
- **P5 boxtitle marginal 1 项**与 round3 同项，容差内，不升级。
- **round1 观察 2**（P7 金句第 7 句西语译文省略 범주）仍为可接受简化，不改。**F3 时态项**（核心版已记录的印前暂缓）本轮不重复列为问题。

## 6. 结论

**定稿（FINAL）。** B1/B2 三处全在位（§1）；fill/fix6 全部存活（§2）；150 题全量重推仅 Q150 既定名义差异（§3.1）；门禁全绿（§3.2）；P4/P5 几何目检干净（§4）。零问题轮。本 FINAL 覆盖当前产品（印版 `d9e32335…` / 网版 `df1868f6…`）；round3 的 FINAL 只覆盖 pre-fill 产品，已被本次重渲染取代。

本轮工作日志与全部核查日志：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-es-confirm/`（`run-gates-r4.sh`、`gates-r4-es.log`、`freeze-out-r4-es/`、`p8-extract-r4-es.json`、`occlusion-r4-es.json`、`boxtitle-r4-es/`、`spill-r4-es/`、`print-r4-*.txt`、`web-r4-*.txt`、`pg-4.png`、`pg-5.png`）。

## 附：本轮核查方法摘要

只读核验，未改版源码，未渲染、未 commit/push、未跑 `lint --write`、未碰推循环/stash。产物 SHA 实测；源码 grep 五层核对；印版/网版文字层三模式 `cmp`；150 题附录全量比对登记表 + 重点题逐题重推；`.text.md` 1,158 行逐行精读；P4/P5 当前印版全页目检；全部机械门禁以 `tools/venv/bin/python` 共享工具独立重跑（freeze 重建在 scratch 副本内进行）；B1/B2 与核心逐字对照；星期经 `date -d` 重验。
