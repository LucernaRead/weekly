# W50 zh-cn-ja 第五轮校对报告（sync-B fix5 后重校）

**结论：定稿。本轮零问题。**

校对对象：`production/2026-w50/2026-w50-zh-cn-ja/` sync-B fix5 同步后重渲染三产物（2026-12-05 20:41–20:45 UTC 渲染，2026-12-05 约 21:00–21:30 UTC 校对）：

| 产物 | 大小 | SHA-256（本轮实测） |
|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-ja.pdf` | 22,479,804 B | `533fc62423e67974c62c3b941a1b26bac95bb5de1948be1f37980bd484cd26ed` |
| web PDF `Lucerna-VOL7-zh-cn-ja-web.pdf` | 3,000,345 B | `ae598c41a34221c41fdca161f897ffa213210701517dfcca19e8bd47f136e511` |
| `2026-w50-zh-cn-ja.text.md` | 53,536 B，4,664 行（`wc -l` 4,663） | `3dc9b7c3ab6089ffff7a1f096ff49876e7edb4e568664957eb7516a28c4f5954` |

三产物 SHA 与任务书及 SYNC-LOG §10.3 所载逐字节一致。SVG 8 张短 hash：p1 `5d23b28f`、p2 `c26cb12c`、p3 `c5dee451`、p4 `933ea3af`、p5 **`c940ee0a`**（fix5，旧 `59f0f5b0` 已取代）、p6 `4cd57b56`、p7 `5b0924c6`、p8 `187497e6`——仅 p5 相对 round4 变化，其余 7 张逐字一致。

## §1 本轮定位

- round4（fix1 后全量校对）定稿，遗留唯一开放项：P5 匹配 81“最后两周”vs 正文“冲刺最后一周”，待核心裁决。
- 核心 fix5 已裁决：`content56.py:106`「最后两周，全力以赴」→「最后一周，全力以赴」（12 月 12 日→19 日正好 7 天 = 一周）；本版已同步 + 重渲染。
- 本轮为 fix5 后的完整独立全量校对（SOP §8）：fix5 改句五层在位核验、150 题逐题独立重推、全部日期星期核实、P5 卡面目检、机械门禁全部独立重跑（新日志见 §2）。未改动处回归：其余 7 张 SVG 字节与 round4 一致，p8 compare CLEAN、文字层逐字节一致佐证无回归。

## §2 fix5 改句五层在位（全部通过）

| 层 | 「最后一周」 | 「最后两周」 |
|---|---|---|
| 源码 `content56.py` | 2（L22 正文「冲刺最后一周」+ L106 选项） | 0 |
| SVG（8 张拼接） | 2（均在 p5） | 0 |
| print PDF 文字层 | 2 | 0 |
| web PDF 文字层 | 2 | 0 |
| `.text.md` | 2 | 0 |

- 核心 `content56.py:106` 已为「最后一周，全力以赴」；键仍为 `["b", "d", "a", "c"]`（L110 未动）；P8 讲解无时长、无需改。
- 活树「最后两周」残留仅历史记录（`WEEKLY-KIT.md` L175/L191、proofread-round3/round4、`FIX1-LOG.md` 的待裁决注记），非产物文本。
- round4 §5 开放项已闭合：Q81 键仍为 a，选项 a 现为「最后一周，全力以赴」，与正文「冲刺最后一周」一致。

## §3 机械门禁（本轮独立重跑，日志在 `hidden_files/w50/scratch-zh-cn-ja-reproof/gates/`）

| 门禁 | 结果 |
|---|---|
| freeze 基线 8/8 | 通过，rc=0；重建在 scratch 副本内进行（跑完已删），未动版目录与核心 SVG（core integrity 通过）；p5 现为 `c940ee0a` |
| freeze diff 旧版 vs 新版 `--strict-cjk` | rc=1（预期内）：仅 p5 +1/−1 串（「最后两周，全力以赴」→「最后一周，全力以赴」），新增 CJK {一：1}，各页 CJK 总数不变，新增 Latin 0 条 |
| freeze diff vs 核心 `--strict-cjk` | rc=1；新增 CJK 4,714 / Latin 181（见 §4 裁决复核） |
| `tools/p8.py` extract | 通过；150/150 题提取 |
| `tools/p8.py` compare vs 核心 | status CLEAN，missing=[]、extra_count=0、uncertain=[]、**keydiff=[]** |
| `tools/occlusion_audit.py` | 通过；自检 6 类全触发，**0 flags** |
| `tools/boxtitle_check.py` | 通过；31 titles、629 body lines，0 DEFECT、0 OBSERVE、0 marginal |
| `tools/spill_sweep.py` | 通过；33 boxes、106 candidates，0 SPILL、106 OBSERVE |
| `tools/head_check.py`（sync-B `ja/run.log`） | PASS，0 defects；run.log TOTAL 150（A2 54 / B1 72 / B2 24），FLOW OVERFLOW / HEAD TOO WIDE 0 条 |
| print/web 文字层 | 通过；`pdftotext -layout` 各 89,568 字节，SHA-256 相同（`a6d0a09968d5e6880e8db8fcdb82975d49a0d928f1b2ea8607240810aaec25a8`），`cmp` 逐字节相同；plain 各 50,758 字节亦相同；逐页 P1–P8 全部一致；均为 8 页 |
| `.text.md` 与 PDF 文字层对照 | 通过；CJK 字符多集互差 0（各 11,804）；TO-FILL 各 5 处 |
| P8 答案区字号（PyMuPDF 实测） | 通过；答案区（y>990 pt）843 个文字段，最小 **9.98 pt**，低于 9.75 pt 下限的 0 个 |
| ABSTRACT.txt | 在位；346 字节，单行，无 ASCII 双引号；内容与本版一致（150问、A2～B2、刊期 12月7–13日） |
| WEEKLY-KIT.md §3 | 已按 fix5 新 SHA/大小更新（旧值括号内注明已取代；p5 哈希亦更新） |

## §4 SYNC-LOG §10.2 裁决独立复核：`fail_ed=1` 的 vs-核心 rc=1 是版属性，非回归

SYNC-LOG §10.2 称：ja/ko 的 vs-核心 freeze diff rc=1 在 fix5 前就已存在——用 fix5 前 `old-svg/` 快照重跑同样 rc=1、总数几乎相同；ja/ko 读者层含假名/韩文（CJK 区字符），与中文核心逐字比对天然 rc=1。本轮独立复核如下：

- **重跑 fix5 前快照**：`freeze.py diff --core-svg <核心 svg> --edition-svg <sync-b/ja/old-svg> --strict-cjk`，rc=1，**新增 CJK 4,714 / Latin 181，与新版 vs-核心逐页完全相同**（p1 303 / p2 351 / p3 276 / p4 290 / p5 271 / p6 324 / p7 789 / p8 2,110；Latin 每页亦相同）。唯一差别在 p5「一」字计数 1→2，即 fix5 改掉的那一个字本身。
- **新旧差分**：旧版 vs 新版仅 p5 +1/−1 串，各页 CJK 总数不变——fix5 除该一字外未引入任何新增 CJK。
- **结论：裁决成立。** vs-核心 rc=1 在 fix5 前已存在、总数分毫不差，是日语读者层（假名/汉字讲解）与中文核心逐字比对的固有结果，不是 fix5 造成的回归。`fail_ed=1` 的另一半（旧版 vs 新版 rc=1）同样是预期内的一字替换。两处 rc=1 均不阻断。

## §5 150 题逐题复核

- 题号 1–150 连续、无缺重（p8 extract 150/150；P8 答案区 150 条齐全）；分级 A2 54 / B1 72 / B2 24；按页 10/18/18/18/18/18/12/38，与 run.py、核心一致。
- 逐题重推方法：AST 解析源码 `ex()` 130 条（含 Q150 作文）+ `match_set` 5 组 ×4 键，程序推导 150 键与 p8.json 逐一对齐（Q1–149 全等；Q150 为开放题，p8 记 ✓）；再逐条读过全部 150 题干核键与题面/原文/图表的一致性。**150 题键全部与题面/原文/图表一致，零问题。**
- 重点复核键：Q81=a（冲刺 →「最后一周，全力以赴」）、Q54=7、Q57=8（第 11 轮第一天 12月8日）、Q59=11（广东对新疆 12月11日）、Q69=A、Q112=数字、Q30=C、Q124=B、Q98=d；匹配组 Q25–28 b/d/a/c、Q43–46 c/d/a/b、Q61–64 b/c/d/a、Q79–82 b/d/a/c、Q97–100 c/d/a/b 全对；复测组 Q113–120、Q121–130、Q131–140 与原组键一致；小林段 Q141–149 与短文逐句一致。
- 范文（Q150）：源码实算 NCHARS=144 字，与 run.py、P8“144字”一致；字数在 120~180 要求内。`.text.md` 里「144\n字」为导出器断行，非缺陷（SVG 中「144字のモデル」完整在位）。
- 目录页码与正文一致（2版流感、3版大圣/诺贝尔、4版CBA、5版12月12日、6版预报、7版词语、8版测验）；P7 金句 8 条均摘自本期文章（round4 已逐条核对，P7 SVG 字节未变，无回归）。

## §6 事实新鲜核实与日期星期

- round3 §5 / round4 §5 事实表逐项重读，未发现反证；本轮未发现新的事实疑点。fix5 的事实依据复核：考研初试 12月19–20日（P5 正文、Q68/Q128 均在位），12月12日→19日正好 7 天 = 一周，「最后一周」成立。
- 日期星期（`TZ='Asia/Shanghai' date -d`）：2026-12-07 星期一、12-08 星期二、12-09 星期三、12-10 星期四、12-11 星期五、12-12 星期六、12-13 星期日；12-22 星期二（冬至）；2027-04-07 星期三（常规赛结束日）。纸面全部星期表述与日历一致，无日期错误。

## §7 P5 卡面目检（`cards/p5-qingnian.png` 逐张看过）

- 干净。修正项在位：D 词语配对 81. 冲刺 → a.「最后一周，全力以赴」；页顶正文「冲刺最后一周：准考证、考点、文具，三件事先准备好。」完整；框题「12月12日，一天怎么过 一日三事」落框内无右溢；考试小日历、Note 栏、高频词、练习 A–D 齐全，无溢出/遮挡。
- 其余 7 页 SVG 字节与 round4 一致（round4 已逐页目检干净），本轮未重看；p8 compare CLEAN + 文字层逐字节一致佐证无回归。

## §8 观察项（非问题，不阻塞定稿）

1. **TO-FILL 两项待 12 月 7 日截稿前补填**（5 处与核心一致）：CBA 12月4–6日赛果（含 12月6日辽宁–广东）、《西游记之真假美猴王》首周末票房与观众评价。填数后须另走一轮校对确认填入数字无误；本次定稿范围为填数前版本。
2. **P4 跨栏断行**（round4 观察项沿用）：“这一周的赛程表，往下看。12月4日到6日”句在左栏尾、“日的比赛结果，比赛打完后补填。”接中栏首，属多栏排版正常断行，句意连续，非缺陷。
3. **第 42 届冰雪节届数口径**（round4 观察项沿用）：纸面“第42届”是对的（hlj.gov.cn 2026-11-10 官方稿）；“43届”说法见于 11-30 截稿后的报道，指 2027-01-05 开幕式。不列为问题，特此记录以免后轮误改。
4. **Q149 题干别扭**（round4 观察项沿用）：“这条新闻说降温8℃，可信吗？ — 先看__，再看说法。(A. 预报 · B. 评论)”——键 A 无歧义，不改键。
5. **WEEKLY-KIT.md 出厂结论标题行（L7）仍写 round4 定稿**：§3 已更新为 fix5 新 SHA，标题行未同步改 round5，属 KIT 文字滞后，不影响产物。建议下轮 KIT 维护时同步；本次不因此判未定稿（KIT 不是产物，任务亦未要求改 KIT）。

## §9 结论

**定稿。** 本轮一整轮全量校对零问题（fix5 改句五层在位；150 题逐题重推零问题；SYNC-LOG §10.2 裁决独立复核成立；全部机械门禁全绿；P5 卡面目检干净）。定稿范围为 TO-FILL 填数前版本；TO-FILL 两项补填后另走一轮确认；round4 §5 开放项（P5 匹配 81）已由 fix5 闭合。

---
*校对员：zh-cn-ja round5。校对时点：2026-12-05 约 21:00–21:30 UTC。未改动任何源码、未重渲染、未 commit/push、未跑 lint --write、未碰推循环与 stash、未碰渲染锁。机械门禁日志：`hidden_files/w50/scratch-zh-cn-ja-reproof/gates/`（freeze.log、freeze-diff-oldnew.log/.json、freeze-diff-core.log/.json、freeze-diff-core-old.log/.json、p8-extract.log、p8-compare.log、p8.json、occlusion.log/.json、boxtitle.log、sweep.log、headcheck.log/.json、print-layout.txt、web-layout.txt、print-plain.txt、web-plain.txt、print-p1..p8.txt、web-p1..p8.txt、keycheck.log、ex-stems.txt）；工作日志：`hidden_files/w50/scratch-zh-cn-ja-reproof/WORK-LOG.md`。*
