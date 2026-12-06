# W50 zh-cn-de 独立校对第 4 轮报告（版专属）

- 校对员：独立校对（版专属第 4 轮，与构建者、同步员、前轮分开；持怀疑视角，独立验证）
- 刊期：2026年12月7日（星期一）– 2026年12月13日（星期日），VOL.7
- 校对对象：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-de/`（8 SVG、8 PNG 卡、print PDF、web PDF、`.text.md`、ABSTRACT.txt、WEEKLY-KIT.md、SYNC-LOG.md、FIX1-LOG.md、FIX1B-LOG.md）
- 校对依据：SOP 全文（本地版，尤其 §8 校对闭环与附则一几何审计）；第 1 轮报告 `proofread-round1.md`（版专属，16 项问题）、第 3 轮报告 `proofread-round3.md`（版专属，定稿，针对 fix4 产物）；核心 FIX5-LOG.md 与核心 `proofread-round6.md`（定稿，缺陷 0）
- 校对方式：本轮为 round2 续作——前任 agent 于 2026-12-05 17:50–17:52 UTC 跑 de 门禁至 print/web 逐页比对 8/8 后被运行时重启杀掉（死在 gates.py 中途）；本轮从断点续跑 de gates.py，并独立重跑 en/es/fr 全量门禁。校对方法：在渲染成品上核：print/web PDF 文字层全文 + `.text.md` 全文核对，Q1–150 逐题重推（p8 extract 150/150 + compare vs 核心 CLEAN 为底，人工抽查重推关键键；全部 150 题干逐题在 8 张卡上读过）；8 张 PNG 卡逐版目检；机械门禁独立重跑（见 §5）；fix5 五层核验（见 §2）
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-cn-sync-a-round2/`（`run-gates-round2.sh`、`run-gates-round2.out`、`run-gates-round2-resume.sh`、`gates/de/`）
- **结论：定稿。本轮全量校对零问题。** 第 1 轮的 16 项问题经逐项复核仍全部在修好状态（见 §1）；fix5 一处改动五层核验全部在位、无扩散（见 §2）；本轮完整重做全量校对（§3–§4）未发现新问题；机械门禁全部通过（§5）。
- 本轮只校对、不修构建源码、不渲染、不取渲染锁、不 commit、不 push、不跑 lint --write、不发 Discord、未动其他周。

## §0 三产物 SHA 核对（先验后校，通过）

| 产物 | 大小 | SHA-256（实测） | 与任务书 / SYNC-LOG 给定 |
|---|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-de.pdf` | 20,467,448 B | `b36084284696bc2f7272ecef94388f800adf38930c9c3289c9d0eeb108437f6f` | 一致 |
| web PDF `Lucerna-VOL7-zh-cn-de-web.pdf` | 2,611,258 B | `137c0968df7bf50c9b4759ca7852bb62b7b79e024b03e6cb06c48f362737cca0` | 一致 |
| `.text.md` `2026-w50-zh-cn-de.text.md` | 51,737 B / 3,969 行（`wc -l`） | `f104732e6feb9b037be62a6b6f2853ed584711a0db6f2724013305450212d394` | 一致 |

- print/web PDF 各 8 页，1462.5×2025 pt；web PDF 2.49 MB（< 7 MB），带文字层。
- print/web `pdftotext -layout` 各 104,997 字节，SHA-256 相同（`bd54372eb3a77a9544f63eb0ef4ad95f560530c97b2f79139c206221932da8f1`），`cmp` IDENTICAL，逐页 1–8 全部 IDENTICAL，与 SYNC-LOG §3 一致。
- p5 SVG 当前 SHA-256 前 16 位 `0231f95feab8e2c6`，与 SYNC-LOG §3 所称同步后哈希一致；其余 7 页 SVG 与 sync-A 前快照逐字节相同（见 §2）。

## §1 第 1 轮 16 项修复复核（逐条独立验证，全部通过）

| 编号 | 修复内容 | 复核方法与证据 | 结果 |
|---|---|---|---|
| H1 | P1 日历第 2 条：山东对浙江 → 山东对广厦 | P1 卡目检：日历第 2 条「周二 12月8日 — CBA：山东对广厦」在位 | 通过 |
| H2 | P3 化学奖人名：菅井贤藏 → 相井健三 | 已被 fix4 取代：现为「硖合宪三」（见 §2）；P3 卡目检「化学奖给了亨利·卡根和硖合宪三」在位 | 通过（由 fix4/fix5 覆盖） |
| H3 | P4 正文赛季结束日：2027年6月6日 → 2027年4月7日 | P4 卡目检「到2027年4月7日结束」在位 | 通过 |
| H4 | P4 赛程 12-08 行：山东–浙江 → 山东–广厦 | P4 卡目检赛程表「第11轮 — 12月8日星期二：山东–广厦」在位 | 通过 |
| H5 | P4 赛程 12-09 行：北京–福建 → 北控–福建；补浙江–宁波一场 | P4 卡目检「第11轮 — 12月9日星期三：北控–福建，广州–新疆，青岛–南京，上海–山西，深圳–江苏，浙江–宁波；广东客场打四川」在位，7 场齐全 | 通过 |
| H6 | P4 赛程 12-11 行：第 11 轮 → 第 12 轮 | P4 卡目检「第12轮 — 12月11日星期五 20:00：广东–新疆」在位 | 通过 |
| H7 | P4 Notes 术语：轮次 → 赛程 | P4 卡目检 Notes 栏「sàichéng 赛程 — der Spielplan」 | 通过 |
| H8 | Q54 题干+键：6月→4月；键 6→7 | P4 卡 Q54「到2027年4月___日结束」；P8 答案区「54. 7 — Die reguläre Saison endet am 7. April 2027.」；p8 compare keydiff 空；人工重推确认 | 通过 |
| H9 | P7 下期预告：冬至到了 → 冬至快到了，按核心语序 | P7 卡目检预告框全文「下期是VOL.8：考研初试考完了，冰雪大世界开园了吗？冬至快到了，还有你们的来信和第8版最佳作文。下周见！」 | 通过 |
| H10 | Q112 键：数据 → 数字 | P8 答案区「112. 数字 — shùzì — die Zahlen; erst die Zahlen prüfen, dann die Behauptungen.」；p8 compare keydiff 空；人工重推确认 | 通过 |
| H11 | Q149 选项 A：预报 → 数字 | P8 卡目检 Q149「先看___，再看说法。(A. 数字 · B. 评论)」；答案区「149. A — Erst die Zahlen, dann die Behauptungen.」；p8 compare keydiff 空；人工重推确认 | 通过 |
| M1 | P7 预告框压页脚 | P7 卡目检：8 条金句末行「先看预报，再加衣服」与绿框之间有明显白边；预告框全文在框内；页脚行清晰无互压；occlusion 0 flags（§5） | 通过 |
| M2 | P5 框题右溢 75.1px | P5 卡目检框题「12月12日，一天怎么过　Ein Tag」完整在框内；boxtitle 0 DEFECT（§5） | 通过 |
| M3 | P1 分隔线划过本周词「雕。」 | P1 卡目检：本周词末行「采冰人把江里的冰切下来，做成冰雕。」与分隔线无接触；occlusion LINEX 0（§5） | 通过 |
| M4 | 盘上 `.text.md` 旧 stub 格式 | 盘上文件现为 SVG 格式导出（51,737 B，SHA 与任务书一致）；内容与 PDF 文字层相符（关键句逐项核对无出入） | 通过 |
| L1 | P1 日历框附注末行溢出 6.3px | P1 卡目检：附注末行「TO-FILL, vor dem 7. Dez. ergänzt. Alle Zeiten Pekinger Zeit.」完整在框内；spill 0 SPILL（§5） | 通过 |

## §2 fix5 同步验证（点名复核项，五层核验全部通过）

核心 fix5（2026-12-05，核心 round6 已定稿）：`content56.py:106` 选项串 `"最后两周，全力以赴",` → `"最后一周，全力以赴",`；line 22 正文 `冲刺最后一周` 不动；line 110 键 `["b", "d", "a", "c"]` 不动（键仍为 a）；事实依据：2026-12-12 星期六 → 12-19 考研初试恰好 7 天 = 一周。

| 层 | 核验结果 |
|---|---|
| 源码 `content56.py` | line 106 新串在位；旧串 `最后两周` 全文件 0 命中；line 22 正文「冲刺最后一周：准考证、考点、文具，三件事先准备好。」在位；line 110 键 `["b", "d", "a", "c"]` 在位 |
| SVG（vs sync-A `old-svg/` 快照） | 仅 p5 变化（`0231f95feab8…` vs `ec162b57b63d…`）；p1/p2/p3/p4/p6/p7/p8 逐字节 SAME |
| PDF 文字层（print + web） | 新串各 1 次、旧串各 0 次；print/web 全文 IDENTICAL（104,997 B），逐页 1–8 IDENTICAL |
| 盘上 `.text.md` | 新串 1 次、旧串 0 次；51,737 B / 3,969 行，SHA 与任务书一致 |
| PNG 目检（P5 卡） | D 79–82 组 a.「最后一周，全力以赴」清晰在位；页顶正文「冲刺最后一周：准考证、考点、文具，三件事先准备好。」完好；框题「12月12日，一天怎么过　Ein Tag」完整在框内 |

- freeze diff `--strict-cjk`（old-vs-new）：RC=1（预期），仅 P5 +1/−1 串（新增「最后一周，全力以赴」，移除「最后两周，全力以赴」）；新增 CJK `{'一': 1}`，P5 CJK 总数 1022→1022 不变，全书无新增 CJK；latin 新增 0。
- freeze diff vs 核心：RC=0，新增 CJK 0（gates.py `[PASS] freeze diff rc=0`）。
- 改动不入任何题干、答案键与注释之外的事实：仅 P5 D 组选项 a 一串；Q81 键仍为 a（P8 答案区「81. a — 冲刺 = ein Endspurt, a」；p8 extract Q81=a）。

## §3 全量校对（150 题重推 + 事实复核）

- **150 题**：p8 extract 150/150，p8 compare vs 核心 CLEAN（missing=[]、extra=0、uncertain=[]、keydiff=[]）；人工抽查重推关键键：Q81=a（冲刺→最后一周，全力以赴）、Q54=7（4月7日赛季结束）、Q112=数字、Q149=A（先看数字）、Q77=22（口试 11月21–22日）、Q145=B（先打印准考证）——全部与 P8 答案区一致；其余 144 题题干逐题在 8 张卡上读过，无歧义、无错键、无题干与正文矛盾。
- **事实复核**：相对 round3 校对的 fix4 产物，本轮产物唯一内容变化是 fix5 一串（非事实性短语，不改变任何事实主张）；其余全部事实（第42届冰雪节、65.0%/9.7%/25.3% 阳性率、347万报名人数、12月19–20日初试、219条/178公里、1200万瑞典克朗等）均由 round3 于 2026-12-05 新鲜核实，且本轮 8 张卡逐页目检确认一字未变，故本轮不重复外部检索。日期星期已由 round3 用 `TZ='Asia/Shanghai' date -d` 逐一核验（12月7日星期一、12月12日星期六等），本轮卡面复核一致。
- **德语讲解层**：全文通读（Notes、框题、练习指令、P7 词语栏、P8 答案注释），无德语拼写/语法错误，无英文残留；P2 涮卡例句「Hotpot nach dem Großen Schnee」为德语中既成的外来词复合写法（见 §6 观察 6），不列问题。

## §4 目检 8 张卡（逐页要点）

- **P1**：头条「大雪到了，采冰开始了」；日历 7 条齐全（第 2 条山东对广厦）；截稿附注 3 行全在框内；本周词「采冰」末行与分隔线无接触；照片 + 图注 + 署名齐全；页脚「Seite 1 von 8」。
- **P2**：正文数据与 P1 一致；Notes 栏德语完整；练习 A 11–14 / B 15–20 / C 21–24 / D 25–28 齐全；Q13「0到4岁」跨行断开（已知接受项，可读）。
- **P3**：「化学奖给了亨利·卡根和硖合宪三」在位；木刻图 + 图注 + 署名；TO-FILL 框诚实（待截稿前补填，不得预写）；Q32 选项 B「一位日本作家」在位。
- **P4**：赛程 6 行 + TO-FILL 行齐全；「到2027年4月7日结束」；Notes「赛程 — der Spielplan」；Q48 选项 C「广东」折行（已知接受项）。
- **P5**：见 §2（fix5 在位）；照片 + 图注 + 署名；Q69 选项 A「竹已的同名小说」折行（已知接受项）。
- **P6**：图表三柱方向正确（全国大部偏高2~5℃右、南方偏高超8℃右最长、华北/黄淮/江汉偏低1~2℃左）；脚注双语完整；「℃」行首一处（已知接受项）。
- **P7**：8 条金句 + 德语译文 + 页码标注齐全；末行「先看预报，再加衣服」与预告框有白边；预告框「冬至快到了」全文在框内；页脚清晰。
- **P8**：A 113–120 / B 121–130 / C 131–140 / D 141–146 / E 147–149 / F 150 齐全；答案 1–150 全在，答案区距页脚线有空隙；81. a、54. 7、112. 数字、149. A 在位；写作范文 144 字标注。

## §5 机械门禁（全部独立重跑，通过）

| 门禁 | 结果 |
|---|---|
| freeze baseline（核心重建 8/8 SVG） | 8/8 byte-identical；核心 shipped SVG 未被改动 |
| freeze diff `--strict-cjk` old-vs-new | RC=1（预期）；仅 P5 +1/−1 串；新增 CJK `{'一': 1}`；P5 总数 1022→1022 |
| freeze diff vs 核心 | RC=0；新增 CJK 0 |
| p8 extract | 150/150（`noted set = 150 of 150`） |
| p8 compare（core vs 本版，total 150） | **CLEAN**，missing=[]，extra_count=0，uncertain=[]，keydiff=[] |
| occlusion_audit（自检 6/6 类别触发，干净对照静默） | **0 flags** |
| boxtitle_check | 53 titles / 526 body lines / **0 DEFECT** / 0 OBSERVE / 0 marginal |
| spill_sweep | 33 boxes / 96 candidates / **0 SPILL** / 96 OBSERVE |
| P8 字号（PyMuPDF 实测，答案区 y>990pt） | 319 段，最小 **9.98pt**（≥9.75pt 底线） |
| print/web 文字层全文 + 逐页 1–8 | IDENTICAL（104,997 B，SHA `bd54372e…da8f1`）；逐页 1–8 全部 IDENTICAL |
| gates.py（R6C，36 项） | **36 PASS，FAILURES: none，RC=0**（含 freeze repro 8/8、print/web text 8/8 pages posdiff=0、registry 150 keys == core、core SVG re-export byte-identical 50,274 B） |

门禁日志：`scratch-zh-cn-sync-a-round2/gates/de/round2-gates.log`（前任 17:50–17:52 UTC 部分 + 本轮续跑 gates.py 部分）。

## §6 观察项（非问题，不阻塞定稿；沿用前轮裁定）

1. **第 42 届 vs 第 43 届哈尔滨国际冰雪节**：纸面「第 42 届」跟 hlj.gov.cn 2026-11-10 官方发布；「第 43 届」说法出现于 11-30 截稿之后，不改。
2. **晋江「收藏 188 万、评分 9.6」**：未获公开来源独立证实，验证缺口观察项，不列问题（en round2 观察 1、fr round2 §8 同款）。
3. **已知接受的折行**：P1「偏高 2 到/5℃」跨栏、Q13/Q48/Q69 等选项跨行、P6「℃」行首，均可读。
4. **P6 冷空气「从东边、南边下来」**：表述不寻常但无题考查，不列问题。
5. **赛程表为精选非全表**：P4 赛程仅列与本周叙事相关的场次，非全部赛程，属编辑选择。
6. **P2 涮卡例句「Hotpot nach dem Großen Schnee」**：德语中「Hotpot」为既成外来词复合写法（与 es 版曾列 M-01 的英文短语残留不同——es 是英文短语嵌在西语句中，本版是德语复合词），round3 未列问题，本轮沿用，不列问题。

## §7 TO-FILL 占位（5 处，均为预期占位）

P1 截稿时间行 1 处、P3 首周末票房框 2 处、P4 赛程表 12月4–6日赛果行 2 处——均明确标注 TO-FILL、不得预写，截稿前补填；与 KIT §3 一致，不计问题。

## §8 结论

**定稿。** 本轮全量校对零问题：三产物 SHA 与任务书/SYNC-LOG 一致；第 1 轮 16 项修复逐条复核仍在位；fix5 五层核验通过、无扩散；150 题重推无错键；机械门禁 36/36 PASS；8 张卡逐页目检干净；TO-FILL 5 处为预期占位。
