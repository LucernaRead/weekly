# 独立校对报告 — 第 4 轮（2026-W50 ko-de，SYNC-B 后确认重校）

**版本：** 2026-w50-ko-de（韩语 × 德语）· VOL.7 · 刊期 2026-12-07–2026-12-13
**校对员：** 独立校对员（第 4 轮）· **校对日期：** 2026-12-07（UTC 05:20–05:35）
**核对对象：** SYNC-B 后重渲染的印版/网版（2026-12-07 04:23 UTC）+ `.text.md` + 源码 + SVG + 新制卡片
**结论：定稿（FINAL）** —— B1/B2 三处同步全部在位、填数/fix6 全部存活、150 题全量重推无误、全部机械门禁独立重跑全绿、P4/P5/P8 几何目检干净，零问题轮。按 SOP §8 与 repo AGENTS.md（定稿须一轮零问题 + 几何重叠审计 0 flags），本版定稿。**注：round3 授予的 FINAL 覆盖的是 pre-syncB 产物，已随本次重渲染失效；本轮 FINAL 是当前产物的唯一有效定稿。**

## 0. 产物核对（本轮实测，与 SYNC-B 日志逐字节一致）

| 产物 | 字节 | SHA-256 |
|---|---|---|
| 印版 `Lucerna-VOL7-ko-de.pdf` | 67,494,724 | `ab031124e7f7159d38769b6d624b70036380ba32ef038a00ed8034442960110b` |
| 网版 `Lucerna-VOL7-ko-de-web.pdf` | 3,723,265（< 7 MB） | `c6166a8add082e6d05de011840459ffcd0d4331a3908cd0651df1ab3fe3b17f2` |
| 文本导出 `2026-w50-ko-de.text.md` | 42,512 / 1,158 行 / 560 项 | `bb2bd4e64ed7005d7834a33d103e0465ce324a45a83876b671a4a79e07576894` |

- 印版/网版 pdftotext 三模式逐字节一致：default 52,210 / -layout 105,142 / -raw 51,224（`cmp` 全 RC=0）。
- 150 题；级别 A2 51 / B1 72 / B2 27；按版 10/18/18/18/18/18/12/38；Answers 附录 150/150，按页分组；P8 最小字号 9.975pt（767 spans；答案区 321 spans 最小/中位均为 9.975pt；门槛 9.75pt）。
- print/web 文本与 `.text.md` 中 TO-FILL/TODO/FIXME/VOL.6/2026-w49/W49 均 0 命中；"인쇄 시점에 채워요" 0 处（全部占位已填）。
- 核心对照：core-ko 固定版 print `de39456d1019b928`（68,918,710 B），B1 句与 core-ko content34.py:132 逐字一致、Q90 题干与 core-ko content56.py:233 逐字一致、AAA box 与 Final A 顺位行与核心一致。

## 1. B1/B2 同步核查（源码 → SVG → 印版 → 网版 → `.text.md`，五层全在位）

| 项 | 源码 | SVG | 印版 | 网版 | `.text.md` |
|---|---|---|---|---|---|
| B1 P4 intro 恢复句「FC서울은 이미 일곱 번째 우승을 확정했어요.」 | content34.py:132 ✓ | ✓（p4_only_check PASS） | ✓ ×2（P4 正文 + P7 引文） | ✓ ×2 | :473 ✓ |
| B1 P7 引文 sourced（content7.py:123 唯一原文来源） | ✓ | ✓ | ✓ | ✓ | :995 「…」+ 德译 "Der FC Seoul hat den siebten Titel schon sicher." + "3면" 页码正确 ✓ |
| B2a :138 ACL tuple「본선 진출권 확정」 | ✓ | ✓ | ✓ ×1 | ✓ ×1 | :485 ✓；旧串「본선 직행 확정」全层 0 |
| B2b :139 강등 tuple「광주 잔류 — 승강 플레이오프 뒤에 정해져요」 | ✓ | ✓ | ✓ ×1 | ✓ ×1 | :487 ✓；旧串「강등 팀」全层 0 |
| ACL pending 行（3 轮裁定正确，措辞未动，不重议） | ✓ | ✓ | ✓ | ✓ | :485 "ACL — 서울·대전 본선 진출권 확정; 울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요" ✓ |

- `p4_only_check.py` 9/9 PASS：B1 仅 P4+P7（P7 为引文）、B2a/B2b 仅 P4、旧串全版 0。
- check_core：gloss fails **0**、phrases verbatim **True**、orphan **0**（rc=0）。

## 2. 填数 / fix6 存活核查（全部在位，无回归）

| 项 | 核实 |
|---|---|
| F1 恢复句 + Q71 | 正文 "장원영은 여섯 번째로 사회를 봤어요" ✓；登记表 Q71 键 `6`、注 "Jang Won-young moderiert AAA zum 6. Mal"、附录 `71. 6` ✓ |
| F2 "12월 18일까지" 5 处 | 正文 P6 段 ✓、날짜 box "12월 18일까지 — 수시 최초 합격자 발표" ✓、Q90 选项 A "12월 18일 까지"（与核心逐字一致的隔空写法）✓、Q90 注 "Erste Zulassungsergebnisse bis zum 18. Dez." ✓、附录 `90. A` ✓ |
| K League Final A 比分/顺位 | "12월 6일 파이널A — 대전 3-1 울산, 강원 1-1 FC서울, 전북 2-1 인천" ✓；"파이널A 최종 순위 — FC서울 1위(74점), 대전 2위(59점), 울산 3위(57점), 강원 4위(55점·50득점), 전북 5위(55점·49득점), 인천 6위(52점)" ✓（与核心一致；강원/전북 同分以 득점区分，正确） |
| AAA Day 2（7 대상） | box "대상: 앨범 ATEEZ · 무대 RIIZE · 뮤직 아이콘 ITZY · 배우 김선호 · 여배우 고윤정. 2일 차 대상: 가수 TXT · 노래·뮤직 프론티어 CORTIS · 퍼포먼스 NMIXX · 배우 박지훈 · 여배우 김유정 · 남배우 변우석." ✓——Day-2 为 7 个奖项（노래与 뮤직 프론티어为两项，同获奖者 CORTIS）、6 位获奖者；与 core-ko 逐字一致 |
| fix6 时态修正 | 발매됐어요 / 나왔어요 / 개봉했어요 全在 ✓；Q67/Q73/Q81 题干为修正后时态，键不变（Q67 A、Q73 3）；Q81 键文本 "EXO-KASE의 앨범은 12월 1일에 나왔어요." ✓ |
| AAA Day-1 box + P5 标题 | 「AAA 2026 — 인기상과 본상이 정해졌어요」✓；Day-1 대상 5 项在 box 内 ✓ |
| fix6b P5 overflow 修补 | Disney+ 全版 0 ✓；EXO/HUI 短语已压缩 ✓；sweep_fix6 0 flags（见 §4） |
| fix5 存活 | Final B 比分/顺位、Q55 键 `12`、Q64 键 `a`、Q118 键 `B`、错字 `(지난)` 全部在位 ✓ |

## 3. 150 题全量重推

- **附录全量比对：** `.text.md` 附录 150 项、编号 1–150 连续，与登记表逐项比对仅 1 处名义差异——Q150（登记表键为说明文字 `(offene Aufgabe — Mustertext unten)`，附录/印刷为 `✓ Mustertext in Abschnitt H auf dieser Seite (156 Zeichen)`），写作题既定印法，非不符（与 round3 一致）。
- **P4 Q47–64 逐题从题面与正文重推：** Q47 Final B 12월 5일 → A ✓；Q48 Final A 12월 6일 → B ✓；Q49 대관식 서울–대전 4대 1 → A ✓；Q50 관중 27,477명 → A ✓；Q51 2차전 광주월드컵경기장 → B ✓；Q52–56 填空 5/6/9/12/2 ✓；Q57–60 过去形变换句与正文事实一致 ✓；Q61–64 配对 b/d/c/a ✓。附录与登记表四方一致。
- **Q55/Q64/Q118：** 键 12 / a / B，注均为 12 日，四方一致（与 round3 一致，未动）。
- **Q113/Q114 김장题：** 강릉 12일 → A、광주 13일 → B ✓。
- **星期核实（`date -d`，Asia/Seoul）：** 2026-11-28 周六、12-05 周六、12-06 周日、12-09 周三、12-12 周六、12-13 周日、12-18 周五——正文全部星期标注正确。
- **德语讲解层：** 登记表 150/150 带德语注；P4 gloss 行「진출권 = Qualifikationsplatz · 잔류 = Klassenerhalt · 동시 = gleichzeitig · 확정 = feststehen」✓；P7 引文德译正确（见 §1）；check_gloss 11 fails 与 SYNC-B 逐项相同，全部为已裁定假阳性同类（指令句/词典形-屈折形/换行切分），与 B1/B2 改动无关。

## 4. 机械门禁独立重跑（只读；日志 `scratch-ko-de-confirm/gates-r4-de.log`，SCRIPT_RC=0）

| 门禁 | 本轮实测 |
|---|---|
| `freeze.py baseline`（源码重建 vs 已发 SVG） | **8/8 字节一致**，rc=0；已发 SVG 哈希重跑前后不变 |
| `p8.py extract` | 150/150 |
| `p8.py compare` 自比对 | CLEAN（missing=[]，keydiff=[]） |
| keycheck（三方：登记表 vs P8 印刷行） | 3 处名义差异 [81, 138, 150]，与 SYNC-B 集逐项相同；Q81/Q138 键逐字一致（仅长注解析截断/换行 artifact），Q150 为写作题既定印法；无一涉及 B1/B2/Q55/Q64/Q118 |
| `occlusion_audit.py` | selftest OK（六类全触发），**0 flags** |
| `boxtitle_check.py` | 102 titles，1,210 body lines，**0 DEFECT，0 OBSERVE** |
| `spill_sweep.py` | 53 boxes，421 candidates，**0 SPILL** |
| `check_core.py` / `check_gloss.py` | rc=0；gloss 0 失败 / 11 fails（与 SYNC-B 逐项相同，见 §3） |
| f5_svgcheck | 1,255 visual lines，190 个选项 0 split |
| f8_check2 | 51 call-site strings，0 missing，答案键形行 0 条 |
| P8 最小字号 | 9.975pt（答案区 321 spans 最小/中位 9.975pt） |
| sweep_fix6 | 0 flags |
| leakage 扫描 | 0 hits |
| product checks / check_p8d | PASS（registry 150 连续、P5 65–82、P6 83–100；P8 D 标题一次、C<D<E） |
| pdftotext 三模式印版==网版 | default 52,210 / -layout 105,142 / -raw 51,224，`cmp` 全 RC=0 |

注：pre-8-sync freeze 前缀目录已被其他 agent 删除（见 SYNC-B 日志），本轮未做前缀 freeze diff；替代核查为 freeze baseline 8/8 重建一致 + p4_only_check 9/9 + 自比对 CLEAN，三者合围 B1/B2 变更范围。

## 5. 几何目检（本轮从当前 SVG 新制卡片，780px + P4 全分辨率裁切）

- **P4**：干净。Intro 含恢复句；"최종전 결과"框四行完整（Final B 比分 + 顺位 + Final A 比分 + 顺位 + ACL 行 + 광주 잔류行）；승강 PO 段落完整；赛程表 12월 12일 2차전高亮；K리그 달력 "승강 2차전: 12월 12일"；Q47–64 完整；无溢出、页脚无侵入。
- **P4 왜 gloss box（FLOW OVERFLOW 警告点）**：run.py 1 条 `FLOW OVERFLOW [P4-feature] y=1181 need 98` 与核心 FIX-B run 2 相同；全分辨率裁切核实：왜段落完整（"다른 경기 결과를 보고 경기하면 안 되기 때문이에요. 그래서 최종전은 모두 동시에 시작해요."），gloss box 「Hinweis – 결과 = Ergebnis」完整在位、无重叠、无截断——警告为 clamp  cosmetic，occlusion 0 为准。
- **P5**：干净。AAA 标题 + 대상 box（Day-1 5 项 + Day-2 6 位获奖者）完整；圣诞回归段时态正确；冬令营框 "756개교 집계"完整；Q65–82 完整；第 3 栏下半留白为空白、非缺陷（round3 同裁）。
- **P8**：干净。Q113–150 完整；答案区 1–150 齐全（`118. B`、`55. 12` 可见）；范文 156 字 + 滑雪照片干净。

## 6. 说明与观察（不计入问题）

- **round1 F3（三处德语观察项）仍在：** P7 金句 "In der Nacht von Seoul gehen die Lichter an." / "Wahrscheinlichkeit ist ein Monatsdurchschnitt." / "Geplantes und Ergebnisse unterscheiden." 均未改。round1 定为观察（不改结论），本轮不升级为问题，仅记录。
- **SYNC-LOG 措辞：** SYNC-B 日志称 F2 "12월 18일까지" 5 处——实测字面串 2 处（正文 + 日期 box），其余 3 处为 Q90 选项 A 的隔空写法 "12월 18일 까지"、Q90 德语注 "bis zum 18. Dez."、附录 `90. A`；5 处事实载体齐全，无缺失，只是计数口径为"载体"非"字面串"。内容无误，不报为缺陷。
- **Q150** 登记表键为说明文字、印刷键为 `✓`，写作题既定印法，非不符。

## 7. 结论

**定稿（FINAL）。** B1/B2 三处同步五层全在位（§1）；填数/fix6/fix5 全部存活（§2）；150 题全量重推无误（§3）；门禁全绿（§4）；P4/P5/P8 几何目检干净（§5）。零问题轮。本轮 FINAL 覆盖当前产物：印版 `ab031124e7f7…`（67,494,724 B）、网版 `c6166a8add08…`（3,723,265 B）、`.text.md` `bb2bd4e64ed7…`（42,512 B）。

本轮工作日志与全部核查日志：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-de-confirm/`（`run-gates-r4.sh`、`gates-r4-de.log`、`check_core-r4.log`、`freeze-out-r4-de/`、`p8-extract-r4-de.json`、`p8-compare-self-r4-de.json`、`keycheck-r4-de.json`、`occlusion-r4-de.json`、`boxtitle-r4-de/`、`spill-r4-de/`、`cards-r4/`、`WORK-LOG.md`）。

## 附：本轮核查方法摘要

只读核验，未改版源码，未渲染 PDF（印版/网版/`.text.md` 均未动；freeze baseline 重建在 scratch 副本内进行，已发 SVG 哈希重跑前后不变）、未 commit/push、未跑 `lint --write`、未碰推循环/stash。产物 SHA 实测（与 SYNC-B 日志逐字节一致）；源码/SVG/印版/网版/`.text.md` 五层核对 B1/B2 与填数项；与 core-ko 逐字比对 B1 句、Q90 题干、AAA box、Final A 顺位行；150 题附录与登记表全量比对 + P4 Q47–64 逐题从题面与正文重推；8 张卡片从当前 SVG 新制并逐张目检（P4 왜 box 全分辨率裁切）；全部机械门禁以 `tools/venv/bin/python` 共享工具独立重跑。
