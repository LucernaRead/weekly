# 校对报告 · 第 4 轮（round4）— W50 ja-ko（M1 后确认）

- 结论：**FINAL — 0 issues**。M1 全部 14 处过去时在源码 + SVG + print + web + text.md 五层核实到位；D1/D2 存活；keepers 仍为未来时；150 题、卡面、全部机械门禁通过；无阻塞项。TO-FILL 恰为 2，按设计留空。
- 校对员：独立第 4 轮（M1 重渲染后全量重做；round3 的 FINAL 因 M1 重渲染作废）。日期：2026-12-07（UTC 08:25；M1 渲染 08:11–08:17 UTC 之后）。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-ko-round4-dec06/`（门禁日志 `gates-ko.log`、门禁 JSON、100 dpi 卡片 `png-ko/p1-1.png` / `p5-5.png` / `p7-7.png`、150 dpi P8 裁图 `png-ko/p8-answers-137-144.png` / `p8-answers-142-150.png`）

## 0. 产物核对——SHA 与 M1 基线逐字节一致

| 产物 | 大小 | SHA-256（本轮重测） |
|---|---|---|
| print `Lucerna-VOL7-JA-KO.pdf` | 21,758,442 B | `51283eaff7a993ffc21235deb7c3e260ff8ae6b64b432145a7ee4f3bff8d4e8c` |
| web `Lucerna-VOL7-JA-KO-web.pdf` | 2,526,738 B | `bb86012a796c5a9a1c99a2051589f36c5745d1177e1e2351c7488b37dce58078` |
| `.text.md` | 56,760 B | `9f1ff49c52aebc2b12376a8ffbdba60179edcbc6c728640f059f9cbc1741bac7` |

core-ja 三产物亦重测一致：print `c74bb155…64f6c`、web `6f80eda6…78d`、text `a3bc85ac…50`。

## 1. M1 核实——14 处全部过去时，五层逐项到位

空白归一化计数（源码 / SVG / text.md / print `-raw` 四层一致）：`発表されました` ×13、`挑んだ` ×1、`발표됐다` ×4、`발표했어요` ×1。

- content12.py：:27 封面横幅、:40 P1 第 1 段（×3）、:42 P1 第 3 段、:54 ex 1 词干（key 1）、:58 ex 3 词干（key 7）、:127 P1 mini-feature、:151 Q7（key A）——均为 `発表されました`；:76 趋势框 `31組が挑んだ`，旧 `挑む` 全版 0 处。
- content7.py：:33 P7 B1 lead `12月1日に、両方が発表されました。`；:116 フレーズ引用 `発表されました` + gloss `발표했어요`。
- content56.py:17 P5 lede：`開かれました` + `ありました`。
- 答案键未变（1 / 7 / A）。

## 2. KEEPERS——仍为未来时，一处未动

`発表されます` 归一化 ×6，全部是未来事件：今年の漢字 12 月 14 日 ×4（content12.py:64、content34.py:21、content7.py:56、content7.py:123）、slot-6 平均支给额 12 月 10 日 ×2（content12.py:173、content56.py:133）。

## 3. D1 / D2 存活——五层核实 + 卡面目视

- **D1**（content8.py:85）：`シリーズポイント = 2경기 합계 포인트 a`——源码/SVG/text.md/print 各 ×1；150 dpi 裁图目视 `143. a — …` 逐字确认；旧中文串全版 0 处。
- **D2**（content8.py:73）：`유행어 후보는 11월 5일에 발표됐어요。`——四层各 ×1；裁图目视 `139. … — 1면과 비교해 보세요` 逐字确认。

## 4. 5 处 M1 连带 + 时态 pass——预期偏差，不记问题

- verify_c problems=7，恰为已知 7 处：5 处 knock-on（notes `발표됐다` ×4：content12.py:53/:57/:150/:154；gloss `발표했어요` ×1：content7.py:116）+ D1 + D2；过滤后 0 PROBLEM。4 处 notes 在 P8 答案区卡面目视在位（1. / 3. / 7.A / 9.C）。
- 其余未来时全部挂在真实未来事件上（FNS 第 2 夜 12 月 9 日、冬奖/GP 12 月 10 日、M-1 決勝 12 月 20 日、紅白 12 月 31 日、J1 2027 年）；过去事件一律过去时。
- 裁决（不记问题）：P8 Q113 注 `유행어는 12월 1일 화요일에 발표해요`——해요체为答案注统一说明体，与 Dec 14 keeper gloss（content7.py:123，同一形式）相同，8 条 chronicle 注记古今日期一律此体；且为 M1 前已在产物（round3 已过）。
- 说明（非问题）：checks.py 的 PHRASE 0 命中旧句 `…発表されます。`——工具内置旧句清单未随 M1 更新，门禁 RC=0；产品本身已是过去时。

## 5. 全量重验——150 题、卡面、机械门禁

- `ex_audit.py`：**TOTAL 150**；A2 48 / B1 75 / B2 27；按页 10/18/18/18/18/18/12/38；单选键 A24/B23/C17——与 round3 逐项一致。
- p8：extract 150/150；vs core **CLEAN**，keydiff [137, 138, 139, 140]（E 节翻译题，137–140 译文逐条重读正确，139 为 D2 完整句）；self CLEAN。
- freeze：baseline **8/8 SVG 字节一致**；diff vs core CJK **3188** / Latin 40（与 M1-FIX-LOG 一致；round3 的 3187 + :76 的 1 字）。
- 门禁（`run-gates-r4.sh`，RC=0）：occlusion **0 flags**；boxtitle **0 DEFECT**（54/634）；spill **0 SPILL**（36/160）；sweep 0；wrap-check R4 0；KINSOKU 0；pdftotext 3 模式 print=web 逐字节相同（52175 / 92270 / 51240）；verify-fill **problems=0**。
- 卡面目检：P1/P5/P7 100 dpi 全页 + P8 答案区 137–150 150 dpi 裁图逐张看过——M1 改动处文字正确、无溢出、无重叠、无压页脚；P2 slot 6 与 P5 敗者復活 TO-FILL 注记清晰。

## 6. TO-FILL——恰为 2，按设计留空

P2 slot 6 平均支给额（content12.py:174，12 月 10 日发表后填）、P5 M-1 敗者復活 1 组（content56.py:20，12 月 20 日败者复活战后填）。五层均为 2 处。

**定稿：FINAL — 0 issues（M1 后确认）。**TO-FILL 两处填数后按既定流程另走一轮校对。本轮未 commit、未 push、未跑 `node lint.mjs --write`、未手改 index.json、未改任何源码或产品。
