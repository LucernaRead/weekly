# W50 zh-cn-ko 校对 round5（sync-B fix5 后全量重校）

**结论：定稿。** 本轮为 sync-B fix5 重渲染后的一整轮完整独立全量校对（SOP §8），**零问题**：fix5 改句五层全部在位、仅 p5 一处变化；§10.2 的 fail_ed=1 裁决经独立重跑复核成立；150 键重推零差异；门禁全套独立重跑全部通过；P5 卡面目检干净。round4 的其余内容无回归（其余 7 张 SVG 与 round4 目检过的版本逐字节一致）。

**校对员**：zh-cn-ko round5（独立校对，只校对、不改源码、不重渲染、不 commit、不 push）。
**校对时间**：2026-12-05 约 21:00–21:10 UTC。
**校对对象**：sync-B fix5 重渲染产物（2026-12-05 20:48–20:52 UTC）。

## §1 实测表（三产物 SHA + 大小，现场量，不抄同步报告）

| 产物 | SHA-256（现场重算） | 大小 | mtime (UTC) |
|---|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-ko.pdf` | `e07e7fa483a84da4205baf20ee0b67446f848af681e0dc951c9a78a1e18f07cc` | 22,335,332 B | 2026-12-05 20:50:45 |
| web PDF `Lucerna-VOL7-zh-cn-ko-web.pdf` | `ada1025e3796830b2b7827ad1e1e741254757f56997f39ecb7def8908bfbc776` | 2,880,387 B（< 7 MB） | 2026-12-05 20:52:20 |
| `.text.md` `2026-w50-zh-cn-ko.text.md` | `05d7257a97f76898f87c514afae02a44d7f2f7f78ee33c9baff692d6db6e22c2` | 54,913 B / 6,855 行（`wc -l`） | 2026-12-05 20:52:22 |

与任务书所给 SHA/大小逐字节一致。改前 → 改后差量正是一字替换量级（print −3 B、web 同字节数、text 同字节数不同 SHA）。

SVG SHA（独立重算，与 sync-b `ko/new-svg-real-sha.txt` 逐项一致）：p1 `ed26b7db…`、p2 `4359bf2d…`（与 12-02 一致）、p3 `166b7e4d…`、p4 `fba08a81…`、p5 `dd3ce774…`（fix5 新值）、p6 `c67c5140…`（与 12-02 一致）、p7 `9830569e…`、p8 `d160545f…`。Cards 8 张均为 1950×2700。

## §2 fix5 改句五层在位（Q81「最后两周」→「最后一周」）

| 层 | 新串「最后一周」 | 旧串「最后两周」 | 说明 |
|---|---|---|---|
| 源码 `content56.py` | 2（第 22 行正文「冲刺最后一周」+ 第 106 行选项） | 0 | ✓ 键仍为 `["b", "d", "a", "c"]`（第 110 行未动） |
| SVG（8 张合计） | 2（仅 p5：正文 + 选项 a） | 0 | ✓ 其余 7 张 0 命中 |
| print PDF 文字层 | 2（正文 + 选项 a） | 0 | ✓ |
| web PDF 文字层 | 2（正文 + 选项 a） | 0 | ✓ |
| `.text.md` | 2（第 2497 行正文 + 第 2885 行选项） | 0 | ✓ |

- p5 文本节点 diff（fix5 前 `old-svg/p5-qingnian.svg` vs 新 SVG）：561 个节点，仅一处不同——「最后两周，全力以赴」→「最后一周，全力以赴」。其余 7 张 SVG 字节一致。
- 活树旧串仅 `WEEKLY-KIT.md` L145 一处：round4 开放项 R3-11 的历史注记（「待核心定后处理」），非产物文本，不计。
- 改句依据复核：2026-12-12 星期六 → 2026-12-19 星期六，正好 7 天 = 一周（`date -d`，Asia/Shanghai）；刊期 12月7日星期一 – 12月13日星期日。「最后一周」正确。
- Soai 姓名：SVG p3 / print / web / `.text.md` 中「硖合宪三」各恰好 1 次；旧名「卡甘」「菅井」「相井」全树 0 命中。

## §3 150 题逐题重推

**方法**：`tools/p8.py extract` 从 P8 SVG 答案区提取 150 键，与 round4 逐题重推表逐项比对；Q81 由题干独立重推；Q54/Q112/Q149 在 print 文字层与 `.text.md` 答案区双重核对；`.text.md` 答案区（第 4937 行起）逐键解析与 P8 键表比对。

**结果**：题号 1–150 连续无缺（extract 150/150）；**150 键全部正确，零差异**。逐题结论与 round4 §4 表逐项一致：

| 页 | 题号 | 核对结果 |
|---|---|---|
| P1 | Q1–6 填空 | 全对（大雪、7、万、9、10、12） |
| P1 | Q7–10 闪电问答 | 全对（C/B/A/C） |
| P2 | Q11–15 单选 | 全对（B/A/C/B/A） |
| P2 | Q16–20 填空 | 全对（毒株、65.0、14、15、涮） |
| P2 | Q21–24 数字 | 全对（9.7、25.3、22、4） |
| P2 | Q25–28 配对 | 全对（b/d/a/c） |
| P3 | Q29–33 单选 | 全对（A/C/B/C/A） |
| P3 | Q34–38 填空 | 全对（六耳、取经、三、瑞典、斯德哥尔摩） |
| P3 | Q39–42 数字 | 全对（5、500、10、9） |
| P3 | Q43–46 配对 | 全对（c/d/a/b） |
| P4 | Q47–51 单选 | 全对（C/A/B/A/C） |
| P4 | Q52–56 填空 | 全对（广东、天津、**7**、178、56） |
| P4 | Q57–60 读赛程 | 全对（8、10、11、7点35分） |
| P4 | Q61–64 配对 | 全对（b/c/d/a） |
| P5 | Q65–69 单选 | 全对（B/C/A/B/A） |
| P5 | Q70–74 填空 | 全对（准考证、347、19、六、12） |
| P5 | Q75–78 数字 | 全对（11、3、22、188） |
| P5 | Q79–82 配对 | 全对（b/d/a/c；Q81 键 a，见下） |
| P6 | Q83–87 单选 | 全对（A/B/C/B/A） |
| P6 | Q88–92 填空 | 全对（5、8、8、北、距平） |
| P6 | Q93–96 图表 | 全对（2、8、2、预报） |
| P6 | Q97–100 配对 | 全对（c/d/a/b） |
| P7 | Q101–104 | 全对（股、A、雨夹雪、C） |
| P7 | Q105–108 | 全对（A、3、A、10） |
| P7 | Q109–112 | 全对（C、预报、B、**数字**） |
| P8 | Q113–120 判断 | 全对（A/B/A/B/A/A/B/B） |
| P8 | Q121–130 大测验 | 全对（A/B/C/B/C/A/B/C/A/B） |
| P8 | Q131–140 完成句子 | 全对（21、65.0、六耳、广东、347、距平、5、125、12、暖和） |
| P8 | Q141–146 读答 | 全对（C/A/B/C/B/哈尔滨） |
| P8 | Q147–149 情景说话 | 全对（A、A、**A**） |
| P8 | Q150 写作 | 题干无误；范文 144 字，120–180 字区间内（P8 键记 ✓，无字母键） |

- **Q81 独立重推**：题干词表第 3 词为「冲刺」，键表 `["b", "d", "a", "c"]` 第 3 项为 `a`；选项 a 现为「最后一周，全力以赴」，与正文「冲刺最后一周」一致。键 a 正确，未因改句变动。
- **Q54/Q112/Q149**：`54. 7`、`112. 数字`、`149. A` 在 print 文字层与 `.text.md` 答案区均在位。
- **`.text.md` 答案区比对**：143/150 直接解析命中；其余 7 项为导出器逐字换行 artifact，非缺失——Q60「7点35分」在 text.md 第 5719–5722 行逐字分行（`60. 7` / `点` / `35` / `分`），内容完整；Q66/Q67/Q76/Q77/Q107/Q128 均在答案区在位（66. C、67. A、76. 3、77. 22、107. A、128. C）；Q150 为写作题。
- **韩语讲解层**：未改动处与 round4 一致（p2/p6 SVG 字节一致；其余页仅 p5 一节点变化）；P8 答案注释全为韩语，每条有解释。

## §4 事实与日期回归核对

- 本轮唯一内容变动是 Q81 选项一字（§2）；其余正文与 round4 核实过的版本一致（p2/p6 SVG 与 12-02 字节一致；其余页的文本节点 diff 仅 p5 一处）。
- 日期星期（`date -d`，Asia/Shanghai）：2026-12-07 星期一、2026-12-12 星期六、2026-12-13 星期日、2026-12-19 星期六、2026-12-20 星期日、2026-12-22 星期二、2027-04-07 星期三；与 round4 §5 一致，无变动。

## §5 §10.2 fail_ed=1 裁决独立复核（结论：成立，非回归）

SYNC-LOG §10.2 称三版 `fail_ed=1` 唯一来源是 freeze diff rc=1；ja/ko 多出的 vs-核心 rc=1 是 fix5 前已有的版属性。本轮用 fix5 前 `old-svg/` 快照独立重跑三向比对，逐项复核：

| 比对（`--strict-cjk`） | rc | 新增 CJK / Latin | 结论 |
|---|---|---|---|
| vs-核心（新版 SVG） | 1 | 3921 / 181 | 与 SYNC-LOG 一致 |
| vs-核心（fix5 前旧快照） | 1 | 3922 / 181 | **fix5 前同样 rc=1**——vs-核心 rc=1 不是 fix5 造成的；fix5 使其减 1（恰为改掉的「两」字：核心 fix5 后已是「一」，旧版「两」算新增、新版「一」不再新增） |
| 旧版-vs-新版 | 1 | 1 / 0 | 唯一来源：仅 p5 +1/−1 串，新增 CJK {一：1}，各页 CJK 总数不变（P5 1234→1234），新增 Latin 0 条 |

- 审计要点：「一」字在旧版 P1 SVG 已有 23 处（本轮实测），全书层面无新增 CJK 字；工具按页口径报 FAIL 属预期内，与核心 FIX5-LOG §6.4 同款处理。
- 非 strict 口径下三向比对全部 rc=0。**裁决成立：fail_ed=1 不构成拦路问题。**

## §6 机械门禁（共享工具独立重跑）

| 门禁 | 命令 / 方法 | 结果 |
|---|---|---|
| freeze baseline | 未重跑（会重渲染，与任务红线冲突）；沿用 sync-b 渲染时跑出的 8/8，交叉验证：盘上 8 张 SVG SHA 与 sync-b `ko/new-svg-real-sha.txt` 逐项一致 | 记录 8/8 已交叉验证 |
| freeze diff core→edition | `tools/freeze.py diff --core-svg core-zh-cn/svg --edition-svg …/svg`（+ `--strict-cjk` 复核，见 §5） | 非 strict **rc=0**；strict rc=1 经审计为预期内（§5） |
| freeze diff 旧版→新版 | `tools/freeze.py diff --core-svg ko/old-svg --edition-svg …/svg`（+ `--strict-cjk`） | 非 strict **rc=0**；strict rc=1 唯一来源为 p5 一字替换（§5） |
| p8 提取 | `tools/p8.py extract --p8 …/svg/p8-ceyan.svg --total 150` | **150/150**，题号 1–150 齐全 |
| p8 比对（本版 vs 核心） | `tools/p8.py compare --core-p8 core-zh-cn/svg/p8-ceyan.svg --edition-p8 …/svg/p8-ceyan.svg --total 150` | **CLEAN**（missing=[]、extra_count=0、uncertain=[]、**keydiff=[]**） |
| 几何遮挡审计 | `tools/occlusion_audit.py …/svg --json <scratch>/occlusion.json` | **0 flags**（自检 6 类全触发） |
| boxtitle | `tools/boxtitle_check.py <edition-dir>` | **0 DEFECT、0 OBSERVE**（53 titles、867 body lines） |
| spill sweep | `tools/spill_sweep.py <edition-dir>` | **0 SPILL**（33 boxes、144 candidates、144 OBSERVE；3 条 [observe] 均为 P7 既有 `X, / 그다음 / Y.` 句式框） |
| head_check | `tools/head_check.py <sync-b run.log>` | **PASS，0 defects** |
| 文字层 | `pdftotext -layout` print/web 两份 PDF | 各 89,062 字节，**SHA-256 相同**（`718e89e0…2f1`），`cmp` IDENTICAL；逐页 P1–P8 亦全部一致；TO-FILL 各 5 次 |
| P8 答案区字号 | PyMuPDF 取 print PDF 第 8 页答案区（y>990 pt）958 个文字段 | **最小 9.98 pt，0 处低于 9.75 pt 底线**（SOP §1.1） |

## §7 卡片目检（重点 P5；其余 7 张 SVG 与 round4 目检版逐字节一致）

| 页 | 目检结果 |
|---|---|
| P5 青年 | **干净（逐张看过 `cards/p5-qingnian.png`）。**修正项在位——D 词语配对 81. 冲刺 → a.「最后一周，全力以赴」；页顶正文「冲刺最后一周：准考证、考点、文具，三件事先准备好。」完整；框题「12月12日，一天怎么过　하루」落框内无右溢；考试小日历、Note 栏、高频词、练习 A–D 齐全，无溢出/遮挡。 |
| P1/P2/P3/P4/P6/P7/P8 | 未重看：其 SVG 与 round4 目检过的版本逐字节一致（p1/p3/p4/p7/p8 与 round4 SHA 相同；p2/p6 与 12-02 一致），cards 均为 1950×2700；round4 目检结论全部有效，无回归。 |

## §8 已核实无问题项（本轮明确裁定不列为问题）

- **TO-FILL 5 处完好**（非拦路项，12 月 6–7 日填数轮）：P1 截稿时间行 1 次、P3 截稿前补填框 2 次（中文 + 韩语译注）、P4 赛程表 1 次 + 韩语译注 1 次；print/web/`.text.md` 各 5 次，与 round4 一致。
- **R3-11（Q81「最后两周」）已关闭**：核心 fix5 已裁决并执行，本版已同步（§2）。round4 §6 的开放项至此结清。
- **「一」字新增**：仅为 p5 当页口径计数，全书层面无新增 CJK 字（§5）。
- **Q60「7点35分」在 `.text.md` 中逐字分行**：导出器换行 artifact，内容完整（§3）。
- **ABSTRACT.txt**：韩语单行摘要，内容与本期主题、150 题、A2–B2 分级一致，与 round4 一致。
- **红线合规**：无中国国内政治、无国际政治；其余内容与 round4 核实过的版本一致，无变动。

## §9 门禁日志与工作文件

- 本轮 scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-cn-ko-reproof/`（`WORK-LOG.md`、`five-layer.txt`、`print.txt`/`web.txt` 及逐页文字层、`gates/`：freeze-diff 三向（strict/非 strict）、p8、occlusion、boxtitle、sweep、headcheck 日志与 JSON）。
- 未改任何源码、未重渲染、未 commit、未 push、未跑 lint --write、未碰推循环、未碰锁、未动核心与其他版、未改 ledger/run-log。
