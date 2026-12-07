# Proofread round6 — W50 ja-es (2026-w50-ja-es) — M1 修复全量复核

- 校对员：独立校对员（round6），怀疑视角，在渲染成品上核
- 日期：2026-12-07（UTC）
- 对象：`production/2026-w50/2026-w50-ja-es/`（M1 fix+sync 后重渲染）
- 依据：SOP §8；round5（2026-12-06，未定稿，M1 一项）；M1-FIX-LOG.md（`scratch-ja-m1-fix-dec06/`）

## 结论：定稿（零问题）

- **M1 已彻底修复**：round5 的 10 句日文 + 1 句西文全部改为过去形，另加 scope 扩展的 :76（`31組が挑んだ`）与 P5 lede（`開かれました / ありました`），共 13 处时制改动；答案键 150/150 与 round5 逐一相同，零改动。
- 其余全部通过：机械门禁独立重跑全绿，时制一致性全版扫查无其他同类问题，TO-FILL 恰为 2 处，P1/P5/P7 改动卡目检无溢出。
- 按 SOP §8.4：本轮全量校对零问题 → **定稿**。

## §1 三产物 SHA 核对（任务基线，与磁盘实测一致）

| 产物 | SHA-256（任务基线） | 磁盘实测 | 字节 |
|---|---|---|---|
| print `Lucerna-VOL7-JA-ES.pdf` | `8bae0be8983df9520e49ae43075280b73c8bc676a4c1c3bbe2cbc9a44475e2b6` | 一致 | 19,437,432 |
| web `Lucerna-VOL7-JA-ES-web.pdf` | `f648c82b0ed4bb3376635598d3da810dd245ce3675f20f76ff08dc4df860a2e8` | 一致 | 2,369,941 |
| text `2026-w50-ja-es.text.md` | `b38e553f5f8dcabf0ea1b4db5ce5ddebff3dc5738c294897ecbd1c6353649c2b` | 一致 | 54,373（3999 行） |

- core-ja 三产物 SHA 与任务基线逐一核对一致（print `c74bb155…`、web `6f80eda6…`、text `a3bc85ac…`）。

## M1 验证（13 处，源码 + SVG + print + web + text.md 五层）

换行会把词切开，逐层计数以去空白拼接后的 flat 文本为准；五层一致：`発表されました` ×13、`発表されます` ×6、`挑んだ` ×1、`se anunció` ×1、`se anuncia` ×4。

| # | 位置 | 现文（已改过去形） | 层 |
|---|---|---|---|
| 1 | content12.py:27，P1 绿横幅 | `12月1日（火）午後2時、東京會舘で発表されました。` | 五层 ✓ |
| 2–3 | content12.py:40，P1 头条第 1 段 ×2 | `1日（火よう日）に発表されました。` / `12月1日…午後2時に…発表されました。` | 五层 ✓ |
| 4 | content12.py:42，P1 头条第 3 段 | `三省堂の『今年の新語2026』も、1日の夜7時に発表されました。` | 五层 ✓ |
| 5 | content12.py:54，练习 1 题干 | `流行語の大賞は12月 ___ 日に発表されました。`（键 1 不变） | 五层 ✓ |
| 6 | content12.py:58，练习 3 题干 | `三省堂の新語は12月1日の夜 ___ 時に発表されました。`（键 7 不变） | 五层 ✓ |
| 7 | content12.py:127，P1 迷你特写 | `12月1日（火よう日）の夜7時に発表されました。` | 五层 ✓ |
| 8 | content12.py:151，Q7 | `流行語の大賞はいつ発表されましたか。`（键 A 不变） | 五层 ✓ |
| 9 | content7.py:33，P7 B1 段 | `12月1日に、両方が発表されました。` | 五层 ✓ |
| 10 | content7.py:116，P7「今週のフレーズ」#1 | 日文 `発表されました。` + 西文 `se anunció el martes 1 de diciembre.` | 五层 ✓ |
| 11 | content12.py:76，P1 趋势栏 | `M-1準決勝 — 3日（木）31組が挑んだ` | 五层 ✓ |
| 12–13 | content56.py:17，P5 lede | `16時から…開かれました。…ライブビューイングもありました。` | 五层 ✓ |

- 计数说明：`発表されました` ×13 = M1 10 句 + :76 不计 + P5 lede 不计；另 3 句既存过去形（11 月 5 日提名 ×2——P1 正文与 P8 答案 107、11 月 13 日紅白）合计 13。`se anunció` ×1 仅 M1 第 10 项。
- **Keepers 仍为未来形，未误改**：`発表されます` ×6——content12.py:64（今年の漢字练习，12/14）、:173（slot-6 冬奖，12/10）、content7.py:56（今年の漢字练习）、:123（今年の漢字 quote，12/14）、content56.py:133（冬奖，12/10）、content34.py:21（P3 今年の漢字，12/14）；`se anuncia` ×4 均为 12 月 14 日今年の漢字项（content7.py:55/:123、content8.py:30、content12.py:63）。逐条核对，全部是真未来事件。
- **时制一致性全版扫查**：flat 文本扫 `発表されます` ×6（上）、`挑む` ×0、`放送されます` ×3（12/9 FNS 第 2 夜、12/31 紅白 ×2）、`決まります` ×3（12/20 败者复活 + 今年の漢字选法泛指 ×2）、`開かれます` ×2（12/10–12 GP 决赛）、`始まります` ×5（12/19 冬歇、12/20 年賀状/败者复活、2027/2/13 J1 再开）、`se anunciará` 0、`anunciará` 0——无一处把已发生事件说成未来。无其他同类缺陷。
- **先前修复仍在位**：R2-M1 `Estructura: … antes de …, por favor.` ×1（` , por favor` 0）、R2-M2 `La prima de los funcionarios se paga el 10 de diciembre.` ×1、R2-M3 `ser elegido candidato` ×2（`elegido como candidato` 0）、fix1 `2戦の合計点` ×2 + `el total de puntos de 2 competiciones` ×1（`6戦` 0）。P7 卡目视确认 R2-M1 框无空格。

## TO-FILL：恰为 2 处

- content12.py:174（slot 6，12 月 10 日冬奖平均额）与 content56.py:20（M-1 败者复活，12 月 20 日后填）；源码 ×2、text.md ×2、SVG 各 ×1（P2、P5）。旧填空串 ×0。

## 机械门禁（全部独立重跑，见 scratch-ja-es-round6-dec06，RC=0）

| 门禁 | 独立重跑结果 |
|---|---|
| run.py / ex_audit | TOTAL 150（编号 1–150 连续）；P8 键与 round5 **150/150 逐一相同** |
| freeze baseline（clean dir 重跑 run.py，8 SVG sha256） | **8/8** |
| freeze diff vs core | CJK **13**（U+3000 ×10、語 ×1、ま ×1、す ×1——与 round5 填数构成逐字相同，M1 只改既有串内时制字符）；Latin 426（同 round5） |
| p8.py extract | **150/150**（parse: lines） |
| p8.py compare vs core | **CLEAN**，keydiff [137, 138, 139, 140]（E 节翻译题预期，round4 裁定未变） |
| p8.py compare 自比对 | **CLEAN**，keydiff [] |
| occlusion_audit.py（阳性对照先过） | **0 flags** |
| checks.py / bandscan / sweep / wrap-check / lines.py | 全过（wrap-check R4 0 remaining；sweep 0 flags；1194 可视行，同 round5） |
| pdf-check | 8 页；print/web 每页字符数一致 [2493, 2832, 2384, 2548, 2380, 2337, 3281, 10631]，合计 28,886；P8 spans 789，最小字号 9.975 pt ≥ 9.75 pt 门；页尺寸 1462.5×2025 pt |
| boxtitle_check.py | **0 DEFECT**（44 titles，528 body lines），0 OBSERVE |
| tools/spill_sweep.py | **0 SPILL**，124 OBSERVE（仅信息性邻项注记）；36 boxes |
| verify_fanout_ja.py es / verify-fill.py es | problems=0 / problems=0 |
| pdftotext | print = web 逐字节一致，三模式：default 52,131 B、-layout 107,263 B、-raw 51,150 B；web 2,369,941 B < 7 MB |

- 字符数注记：print 总字符 28,886，较 round5 的 28,873 增加 13——恰为 13 处时制改动每处 +1 字（`ます`→`ました` ×10、`挑む`→`挑んだ` ×1、P5 lede ×2），与改动清单逐项对应。非异常。

## 目检（改动卡）

- **P1**：横幅 `発表されました`、趋势栏 `31組が挑んだ`、练习 1/3 题干过去形、Q7 `発表されましたか`、迷你特写过去形；练习 6 今年の漢字 keeper 未来形正确；无溢出、无重叠。
- **P5**：lede `開かれました / ありました / 決まりました` 过去形；TO-FILL 行在位；9 组名单、31 组数字完整；无溢出。
- **P7**：B1 段 `両方が発表されました`、フレーズ #1 `発表されました / se anunció`、今年の漢字 quote `発表されます / se anuncia`（12/14，正确）；R2-M1 框无空格；无溢出。

## 未核实项（非缺陷，沿用 round5）

- P6「大企業は年間 5.2 か月から 5.4 か月、全産業は年間 4.5 か月から 4.7 か月」：round2/round4 均未找到直接出处；无任何一题依赖该组数字。不列为问题。
- 观察 O1（ABSTRACT.txt 开头英文片段）、O4（keydiff 137–140 预期差）、O5（FNS 18:30 关东ローカル）、O6（J1 冬歇 12/19 措辞）、O7（text.md 3999 行 vs KIT 称 4000 行）：均与 round5 相同，未变，不阻塞。

## 门禁输出存档

- scratch：`hidden_files/w50/scratch-ja-es-round6-dec06/`（run-gates-r6.sh、gates-es.log、gates-r6-console.txt、ex-audit-r6-es.json/.txt、freeze-diff-r6-es.json、p8-extract-r6-es.json、p8-compare-r6-es.json、p8-compare-self-r6-es.json、occlusion-r6-es.json、ja-es-text-r6-es.txt、ja-es-lines-r6-es.txt、print-r6-es-default/-layout/-raw.txt、web-r6-es-*.txt、boxtitle-r6-es/、spill-r6-es/、verify-fill.py、print/web-r6-raw.txt 及 .flat）
- 未动源文件、无 commit、无 push、无 lint --write；未取渲染锁（门禁只读既有成品；freeze baseline 在 scratch 内重建，不碰 live 目录）。
