# FIX1-LOG — 2026-w50-zh-cn-de（round1 16 项修复记录）

- 校对报告：版目录 `proofread-round1.md`（版专属第 1 轮，2026-12-02 21:53，未定稿，16 项问题：高 11 / 中 4 / 低 1）
- 本日志只记修复，不定稿。修后须另派 round2 全量重校（SOP §8.4）。

## fix1（2026-12-02 22:01–23:02，渲染员 zh-cn-de-fix1，锁 token `zh-cn-de-fix1-20261202-2200-pid18470`）

工作目录：`hidden_files/w50/scratch-zh-cn-de-fix1/`（日志 `render-fix1.log`，门禁 `gates-de.json`、`freeze-diff-de.json`、`p8-de.json`、`boxtitle-de/`）。

### 修复逐项（源码改动均以 grep 计数核验在位，2026-12-05 fix1b 复核）

| 项 | 位置 | 修法 | 核验 |
|---|---|---|---|
| H1 | P1 日历第 2 条 | 山东对浙江 → 山东对广厦 | `content12.py` 广厦 1 / 浙江 0 |
| H2 | P3 化学奖人名 | 菅井贤藏 → 相井健三 | `content34.py` 相井 1 / 菅井 0 |
| H3 | P4 正文赛季结束日 | 2027年6月6日 → 2027年4月7日 | `content34.py` 4月7日 1 / 6月6日 0 |
| H4 | P4 赛程 12-08 行 | 山东–浙江 → 山东–广厦 | `content34.py` 山东–广厦 1 |
| H5 | P4 赛程 12-09 行 | 北京–福建 → 北控–福建；补 浙江–宁波 一场 | 北控 1 / 浙江–宁波 1 / 北京–福建 0 |
| H6 | P4 赛程 12-11 行 | 第 11 轮 → 第 12 轮 | `content34.py` 第12轮 12月11日 1 |
| H7 | P4 Notes 术语 | 轮次 → 赛程（德译 der Spielplan） | 赛程 4 / 轮次 0；`sàichéng 赛程 — der Spielplan` |
| H8 | Q54 题干+键 | 题干 6月→4月；键 6→7；德析 7. April 2027 | `content34.py:222-223`；6. Juni 0 |
| H9 | P7 下期预告 | 冬至到了 → 冬至快到了，按核心语序全文同步 | `content7.py` 快到了 1 / 到了 0；预告句与核心逐字一致 |
| H10 | Q112 键 | 数据 → 数字；德析 shùzì — die Zahlen; erst die Zahlen prüfen, dann die Behauptungen. | `content7.py:57` |
| H11 | Q149 选项 A | 预报 → 数字；答案简析 Erst die Zahlen, dann die Behauptungen. | `content8.py:94` |
| M1 | P7 预告框压页脚 | 预告框 py +18→−50（`py = fy + 66 + 4*110 - 50`）、框高 118→100 | `content7.py:137-138`；框底 fy+556=2577.66 < 页脚带 2580 |
| M2 | P5 框题右溢 75.1px | 德文框题缩短为 `Ein Tag` | `content56.py:28` 框题 `12月12日，一天怎么过　Ein Tag` |
| M3 | P1 分隔线划过「雕。」 | 本周词框德文内容缩短，末行脱离 y=1844 分隔线 | 见 fix1 门禁 occlusion LINEX 0（下） |
| M4 | 盘上 `.text.md` 旧 stub | 重渲染后以 SVG 格式新导出件替换盘上文件 | 盘上文件 51,737 B（fix1 时），见下 |
| L1 | P1 日历框附注末行溢出 6.3px | （fix1 未留单项记录；见 fix1b 节实测） | fix1b 实测 0 SPILL：SVG 附注末行基线 y=1339.3、框底 1358.0（墨迹下缘约 1344，框内约 14px）；round1 旧渲染测得基线 y=1364.3，两版之间日历流上移约 25px（其间唯一触及日历流的改动是 H1 的队名替换，疑为折行变化） |

### fix1 渲染与门禁（2026-12-02 23:01–23:02）

- `run.py` RC=0（TOTAL 150，OVERFLOW 0）；`render.py` RC=0；`webpdf.py` RC=0；`.text.md` 重导出并替换盘上文件。
- 门禁 `gates.py` **RC=1，唯一失败项为 occlusion 1 flag**，其余 34 项全过：freeze repro 8/8、freeze diff 新增 CJK 0、p8 150/150 CLEAN（keydiff 空）、print/web 文字 8/8 一致（pdftotext 各 49,686 B）、P8 最小字号 9.98pt、boxtitle 0 DEFECT、spill_sweep 未跑。
- 失败项：`[COVER] p7-ciyu.svg 'Erst die Vorhersage prüfen, dann eine Jacke anziehen. (S. 2)' — 81% of ink covered by later rect box [88.0, 2477.7, 1862.0, 2577.7]`（即 M1 修后引入的新遮盖，见 fix1b 节根因）。
- fix1 三产物：print PDF 20,467,503 B `83bebf779a243d91b457048b8c164cad2c6aeef6874f09f997e513bf29c52ff3`；web PDF 2,612,383 B `179a103d9edca96364db1bb7c58b108d930f2e6cb47c09b9ba502cf62db27cdc`；`.text.md` 51,737 B `cf7d2703fac8c547687fca6149fca44f74edb61c5664f1ac297adf49271b4f3d`。

## fix1b（2026-12-05 01:07–04:30，接续员 zh-cn-de-fix1b2）

工作目录：`hidden_files/w50/scratch-zh-cn-de-fix1b/`（前任 fix1b 日志 `render-fix1b.log`；本轮日志 `render-fix1b2.log`、`gates-rerun.log`；脚本 `wait-and-render-fix1b2.sh`、`gates-rerun.sh`）。

### 前任 fix1b 留下的状态（01:07–01:56，未渲染）

- 前任已把 `content7.py` 金句行距 110→100（含注释说明几何），SHA `78fa884c36f550dd809e09b90459887287553ffe76fd4eede93e39a1605d9015`，与 fix1 渲染时 `c58fc975…` 不同。
- 前任三轮等锁（每轮 20 分钟）均未拿到锁（锁当时在各家之间流转，未进入 stale），从未渲染。本轮接续时核验：该改动在位，未重改；其余 15 项 fix1 修复逐项 grep 核验在位（见上表）。
- 另：前任 fix1 等锁脚本 `scratch-zh-cn-de-fix1/wait-and-render.sh` 的 pid 18470 已死（04:06 `ps` 无此进程），无残留等锁脚本在跑。

### P7 遮盖根因（fix1 的 M1 修引入）

- M1 修把预告框上移：`py = fy + 66 + 4*110 - 50 = fy + 456`，框高 100 → 框顶 fy+456、框底 fy+556。fy = max(1712, img_end+44) = 2021.66（P7 image ends 1977.66），故框为 [88.0, 2477.7, 1862.0, 2577.7]，与 occlusion 报告的 rect 逐值一致。
- 但金句栏行距仍为 110：末行（i=7，「先看预报，再加衣服」）德文句基线在 fy+66+3*110+70.7 = fy+486.7，墨迹下缘约 fy+493，已落入框顶 fy+456 之下 → 81% 被盖。fix1 的 M1 只移了框，没移金句行距。
- 注意：框底 fy+556 = 2577.66 仍在页脚带（y>2580）之上，M1 的页脚修复本身未被破坏。

### fix1b 修法（只动金句行距，不动预告框）

- `content7.py` 金句循环：行距 `110 → 100`（`cyq = fy + 66 + (i % 4) * 100`）；预告框 `py` 公式与框高 100 保持 fix1 原样。
- 几何验算（`tools/venv/bin/python` 实测 `text_w`/`wrap`，非目测）：
  - 8 条金句中文各 1 行、德文各 1 行（栏宽 colw=873，最宽德文句 531.3px）。
  - 末行德文基线 fy+66+3*100+70.7 = fy+436.7，墨迹下缘约 fy+442，**框顶 fy+456 之上约 14px**。
  - 单行块高约 76px < 行距 100px，行间无重叠；首行中文墨迹顶约 fy+72，标题墨迹底约 fy+32，无碰撞。
- 源码改动仅此一处（+注释）；其余 15 项 fix1 修复未动。

### fix1b 渲染（2026-12-05 04:22–04:24，锁 token `zh-cn-de-fix1b2-20261205-0409-pid15030`）

- 锁：实测共享锁为 `hidden_files/w50/render.lock.d`（`lock_lib.sh` 默认）；任务书所写 `tools/render.lock.d` 不存在。取锁 5 秒紧轮询，第 2 轮 04:22:13Z 拿到；渲染后验 token 释放。
- 内存：渲染前 available 1,370MB（≥500MB 门）；磁盘 57G 空闲。
- `run.py` RC=0（TOTAL 150，OVERFLOW 0，8 SVG）；`render.py` RC=0；`webpdf.py` RC=0；`.text.md` 重导出并替换盘上文件（51,737 B）。
- 首轮 `gates.py` RC=1：除 occlusion 外全过（occlusion 0 flags——**P7 遮盖已修掉**），仅 2 项 FAIL：`stub text.md export rc=2` 与 `stub core text.md export rc=2`。根因：`gates.py` 在 `GATES_SCR`（本 scratch）下找 `export_ed.py`，前任只拷了 `export_textmd.py`、漏了 `export_ed.py`，致 stub 导出报 rc=2，随后 `gates.py:366` 读不到 `text-stub-de.md` 崩溃、未写 `gates-de.json`。非内容问题。
  - 处理：从 `scratch-zh-cn-fanout-c/export_ed.py` 拷入本 scratch（SHA `79d2f6f191c3446dc55b26beaca27a7513c5807dfbf7b600c6adb887f0c33089`，与 fix1 / render 副本逐字节一致），重新取锁重跑 `gates.py`（`gates-rerun.sh`，锁 token `zh-cn-de-fix1b2-gates-20261205-0425-pid…`，产品 SHA 重跑前后一致）。
- `spill_sweep.py`（fix1 门禁未跑，fix1b 补跑）：**33 框、96 候选、0 SPILL、96 OBSERVE**，RC=0。L1 在 fix1 渲染后已无溢出：SVG 实测附注末行基线 y=1339.3、框底 1358.0（墨迹下缘约 1344，框内约 14px）；P1 卡目检亦确认末行完整在框内。

### fix1b 门禁（重跑后，2026-12-05 04:28–04:30，`gates-de.json`）

**36/36 PASS，FAILURES: none，`gates.py` RC=0。** 逐项：

- occlusion rc=0、自检 6/6、**0 flags**；p8 提取 RC=0、**150/150**、compare **CLEAN**、keydiff 空；stub 导出 RC=0（版+核心）；freeze repro RC=0 TOTAL 150、直接 SHA **8/8**；freeze diff RC=0、新增 CJK **0**；print/web 文字 **8/8**（posdiff 0 / msdiff 0，各页 329/333/292/298/303/310/490/1809）；pdftotext 相等非空（各 49,686 B）；P8 答案区最小字号 **9.98pt**（median 9.98pt，319 段）；P8 徽章 = 核心（A2 13 / B1 23 / B2 2）；§1.1 纸色/调色板/无描边矩形；VOL.7=11（=核心）、VOL.5=0；**boxtitle 0 DEFECT**（53 框题、526 行）；残留英文 0（leftover token 仅 `ernten`，非映射残留）；`.text.md` 标题/逐页行数/总行数 = 核心（113/116/103/110/103/108/97/300，总 2,118）；CJK 增 0、减 = 徽章+页眉行；registry 150 == 核心、无空 notes；核心 SVG 重导出逐字节一致。

### fix1b 三产物（新 SHA + 大小）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-de.pdf` | 20,467,499 B | `a8929e9971355680a7f2b4bea24593947cf5db460cec80fd3ac3305ede45b287` |
| web PDF `Lucerna-VOL7-zh-cn-de-web.pdf` | 2,612,374 B | `33341a2ba0cc213a5db34b1030ecab1cb271492cdb1cb7790e655168bacc5079` |
| `.text.md`（SVG 格式导出） | 51,737 B | `cf7d2703fac8c547687fca6149fca44f74edb61c5664f1ac297adf49271b4f3d` |

- `.text.md` SHA 与 fix1 时相同：行距改动只移动文字位置，不改任何字符串，导出内容逐字节不变。属预期，非漏渲染（print/web PDF SHA 均已变；freeze repro 8/8 确认 SVG 已重生成）。
- 门禁重跑前后三产物 SHA 一致（freeze repro 确定性复现）。

### fix1b 8 卡目检（2026-12-05 04:26–04:30，新渲染 PNG 卡，重点 P7）

- **P7：** 8 条金句两列完整可见；末行「先看预报，再加衣服」/ `Erst die Vorhersage prüfen, dann eine Jacke anziehen. (S. 2)` 与绿框之间有明显白边，无遮盖；预告框全文在框内（`冬至快到了`，语序与核心一致），页脚行清晰无互压；诊所/句式/园地/毛笔图均干净。
- **P1：** 日历第 2 条「山东对广厦」；TO-FILL 附注末行完整在框内；本周词「采冰人把江里的冰切下来，做成冰雕。」与 y=1844 分隔线无接触；雪教堂图+出处干净。
- **P2：** 干净（流感、接种图、冬季词语卡、练习区）。
- **P3：** 「化学奖给了亨利·卡甘和相井健三」；木刻图、TO-FILL 框干净。
- **P4：** 「到2027年4月7日结束」；赛程 12-08 山东–广厦、12-09 北控–福建+浙江–宁波、12-11 第12轮；Notes「赛程 — der Spielplan」；Q54「到2027年4月__日结束」。均干净。
- **P5：** 框题「12月12日，一天怎么过　Ein Tag」完整在框内；其余干净。
- **P6：** 图表三柱方向/长度正确，脚注含来源；练习区干净。
- **P8：** 54. 7（7. April 2027）、112. 数字、149. A（选项 A. 数字，简析 Erst die Zahlen, dann die Behauptungen.）均在位；150 题答案区完整，页脚干净。
- 目检结论：8/8 无溢出、无遮盖、无重叠；与机械门禁一致。

## 状态

- **fix1 + fix1b 完成：16 项源码修复全部在位，机械门禁 36/36 + spill 0 SPILL，8 卡目检通过。**
- **仍未定稿。** 按 SOP §8.4，须另派 round2 版专属全量重校（从头再做一轮全量校对），一整轮零问题才算定稿。
