# W50 zh-cn-es 独立校对第 5 轮报告（版专属）

- 校对员：独立校对（版专属第 5 轮，与构建者、同步员、前轮分开；持怀疑视角，独立验证）
- 刊期：2026年12月7日（星期一）– 2026年12月13日（星期日），VOL.7
- 校对对象：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-es/`（8 SVG、8 PNG 卡、print PDF、web PDF、`.text.md`、ABSTRACT.txt、WEEKLY-KIT.md、SYNC-LOG.md、FIX1-LOG.md）
- 校对依据：SOP 全文（本地版，尤其 §8 校对闭环与附则一几何审计）；第 3 轮报告 `proofread-round3.md`（版专属，2026-12-05 11:35，11 项缺陷 R-01–R-11 + 1 轻微 M-01）、第 4 轮报告 `proofread-round4.md`（版专属，定稿，针对 fix1 产物）；核心 FIX5-LOG.md 与核心 `proofread-round6.md`（定稿，缺陷 0）
- 校对方式：本轮为 round2 续作——前任 agent 于 2026-12-05 17:50–17:52 UTC 跑 de 门禁至 print/web 逐页比对后被运行时重启杀掉；本轮从断点续跑 de gates.py，并独立重跑 en/es/fr 全量门禁。校对方法：在渲染成品上核：print/web PDF 文字层全文 + `.text.md` 全文核对，Q1–150 逐题重推（p8 extract 150/150 + compare vs 核心 CLEAN 为底，人工抽查重推关键键；全部 150 题干逐题在 8 张卡上读过）；8 张 PNG 卡逐版目检；机械门禁独立重跑（见 §5）；fix5 五层核验（见 §2）
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-cn-sync-a-round2/`（`run-gates-round2.sh`、`run-gates-round2.out`、`run-gates-round2-resume.sh`、`gates/es/`）
- **结论：定稿。本轮全量校对零问题。** FIX1 的 13 项修复逐条复核仍全部在位（见 §1）；fix5 一处改动五层核验全部在位、无扩散（见 §2）；本轮完整重做全量校对（§3–§4）未发现新问题；机械门禁全部通过（§5）。
- 本轮只校对、不修构建源码、不渲染、不取渲染锁、不 commit、不 push、不跑 lint --write、不发 Discord、未动其他周。

## §0 三产物 SHA 核对（先验后校，通过）

| 产物 | 大小 | SHA-256（实测） | 与任务书 / SYNC-LOG 给定 |
|---|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-es.pdf` | 20,464,383 B | `d2587ef2104fbe62975e2eec7536c0229b732adabe98b203d6242f8e632bf24f` | 一致 |
| web PDF `Lucerna-VOL7-zh-cn-es-web.pdf` | 2,606,753 B | `2c463c5f7d65bf2dda7d6ba497b86eb14c649bb12b247b286fce4b4e50aefdc8` | 一致 |
| `.text.md` `2026-w50-zh-cn-es.text.md` | 52,224 B / 3,972 行（`wc -l`；KIT §3 写 3,973 行，见 §6 观察 5） | `4ffd16afacbe2ac7112c8835e3df1fd605d86ce0025890ed972ba941bd35ba7a` | 一致 |

- print/web PDF 各 8 页，1462.5×2025 pt；web PDF 2.49 MB（< 7 MB），带文字层。
- print/web `pdftotext -layout` 各 106,656 字节，SHA-256 相同（`12a0ef323126f8b27981b31746b1e16db47b7809d62d0b44ff2f920b45b4d241`），`cmp` IDENTICAL，逐页 1–8 全部 IDENTICAL，与 SYNC-LOG §3 一致。
- p5 SVG 当前 SHA-256 前 16 位 `cf7752832e25c2a8`，与 SYNC-LOG §3 所称同步后哈希一致；其余 7 页 SVG 与 sync-A 前快照逐字节相同（见 §2）。

## §1 FIX1 13 项修复复核（逐条独立验证，全部通过）

| # | 来源 | 修复内容 | 复核方法与证据 | 结果 |
|---|---|---|---|---|
| 1 | R-01 | P3 人名：亨利·卡甘和菅井贤藏 → 亨利·卡根和硖合宪三 | P3 卡目检「化学奖给了亨利·卡根和硖合宪三」在位 | 通过 |
| 2 | R-02 | P4 正文赛季结束日：2027年6月6日 → 2027年4月7日 | P4 卡目检「到2027年4月7日结束」在位 | 通过 |
| 3 | R-02 | Q54 题干+键：6月→4月；键 6→7 | P4 卡 Q54「到2027年4月___日结束」；P8 答案区「54. 7 — La temporada regular termina el 7 abr. de 2027.」；p8 extract Q54=7；p8 compare keydiff 空 | 通过 |
| 4 | R-03 | 赛程 12-08 行 + P1 日历：山东–浙江 → 山东–广厦 | P4 卡目检赛程表「第11轮 — 12月8日星期二：山东–广厦」；P1 卡日历第 2 条「周二 12月8日 — CBA：山东对广厦」 | 通过 |
| 5 | R-04 | 赛程 12-09 行：北京–福建 → 北控–福建；行末补浙江–宁波（当日 7 场） | P4 卡目检「第11轮 — 12月9日星期三：北控–福建，广州–新疆，青岛–南京，上海–山西，深圳–江苏，浙江–宁波；广东客场打四川」一行放下，7 场齐全，无溢出 | 通过 |
| 6 | R-05 | 赛程 12-11 行：第 11 轮 → 第 12 轮 | P4 卡目检「第12轮 — 12月11日星期五 20:00：广东–新疆」在位 | 通过 |
| 7 | R-06 | P4 Notes 术语：轮次 → 赛程 | P4 卡目检 Notes 栏「sàichéng 赛程 — el calendario」 | 通过 |
| 8 | R-07 | Q112 键：数据 → 数字 | P8 答案区「112. 数字 — shùzì — los números; mira primero los números, luego las afirmaciones.」；p8 extract Q112=数字；keydiff 空 | 通过 |
| 9 | R-08 | Q149 选项 A：预报 → 数字 | P8 卡目检 Q149「先看___，再看说法。(A. 数字 · B. 评论)」；答案区「149. A — Mira primero los números, luego lo que dicen.」；p8 extract Q149=A；keydiff 空 | 通过 |
| 10 | R-09 | P7 下期预告：冬至到了 → 冬至快到了，按核心语序 | P7 卡目检预告框全文「下期是VOL.8：考研初试考完了，冰雪大世界开园了吗？冬至快到了，还有你们的来信和第8版最佳作文。下周见！」 | 通过 |
| 11 | R-10 | P5 框题右溢 +55.1px：缩短西语半句 | P5 卡目检框题「12月12日，一天怎么过　Un día」完整在框内；boxtitle 0 DEFECT（§5） | 通过 |
| 12 | R-11 | P1 截稿框溢出 +6.30px：缩短法文/西文两刀 | P1 卡目检截稿段 4 行全在框内，末行「Horas de Pekín.」与目录框有空隙；spill 0 SPILL（§5） | 通过 |
| 13 | M-01 | P2 词语卡「涮」例句英文残留：Hot pot → Caldo caliente（全西语） | P2 卡目检「Caldo caliente después de la Nieve Mayor」全西语 | 通过 |

## §2 fix5 同步验证（点名复核项，五层核验全部通过）

核心 fix5（2026-12-05，核心 round6 已定稿）：`content56.py:106` 选项串 `"最后两周，全力以赴",` → `"最后一周，全力以赴",`；line 22 正文 `冲刺最后一周` 不动；line 110 键 `["b", "d", "a", "c"]` 不动（键仍为 a）；事实依据：2026-12-12 星期六 → 12-19 考研初试恰好 7 天 = 一周。

| 层 | 核验结果 |
|---|---|
| 源码 `content56.py` | line 106 新串在位；旧串 `最后两周` 全文件 0 命中；line 22 正文「冲刺最后一周：准考证、考点、文具，三件事先准备好。」在位；line 110 键 `["b", "d", "a", "c"]` 在位 |
| SVG（vs sync-A `old-svg/` 快照） | 仅 p5 变化（`cf7752832e25…` vs `639dce425d2d…`）；p1/p2/p3/p4/p6/p7/p8 逐字节 SAME |
| PDF 文字层（print + web） | 新串各 1 次、旧串各 0 次；print/web 全文 IDENTICAL（106,656 B），逐页 1–8 IDENTICAL |
| 盘上 `.text.md` | 新串 1 次、旧串 0 次；52,224 B / 3,972 行，SHA 与任务书一致 |
| PNG 目检（P5 卡） | D 79–82 组 a.「最后一周，全力以赴」清晰在位；页顶正文「冲刺最后一周」完好；框题「12月12日，一天怎么过　Un día」完整在框内 |

- freeze diff `--strict-cjk`（old-vs-new）：RC=1（预期），仅 P5 +1/−1 串（新增「最后一周，全力以赴」，移除「最后两周，全力以赴」）；新增 CJK `{'一': 1}`，P5 CJK 总数 1022→1022 不变，全书无新增 CJK；latin 新增 0。
- freeze diff vs 核心：RC=0，新增 CJK 0（gates.py `[PASS] freeze diff rc=0`）。
- 改动不入任何题干、答案键与注释之外的事实：仅 P5 D 组选项 a 一串；Q81 键仍为 a（P8 答案区「81. a — 冲刺 = un esprint final, a」；p8 extract Q81=a）。

## §3 全量校对（150 题重推 + 事实复核）

- **150 题**：p8 extract 150/150，p8 compare vs 核心 CLEAN（missing=[]、extra=0、uncertain=[]、keydiff=[]）；人工抽查重推关键键：Q81=a（冲刺→最后一周，全力以赴）、Q54=7（4月7日赛季结束）、Q112=数字、Q149=A（先看数字）、Q77=22（口试 11月21–22日）、Q145=B（先打印准考证）——全部与 P8 答案区一致；其余 144 题题干逐题在 8 张卡上读过，无歧义、无错键、无题干与正文矛盾。
- **事实复核**：相对 round4 校对的 fix1 产物，本轮产物唯一内容变化是 fix5 一串（非事实性短语，不改变任何事实主张）；其余全部事实均由 round3（2026-12-05 11:35，新鲜检索核实）与 round4 复核，且本轮 8 张卡逐页目检确认一字未变，故本轮不重复外部检索。日期星期已由 round3 用 `TZ='Asia/Shanghai' date -d` 逐一核验，本轮卡面复核一致。
- **西班牙语讲解层**：全文通读（Notas、框题、练习指令、P7 词语栏、P8 答案注释），无西语拼写/语法错误，无英文残留（M-01 已修为全西语，见 §1）。

## §4 目检 8 张卡（逐页要点）

- **P1**：头条「大雪到了，采冰开始了」；日历 7 条齐全（第 2 条山东对广厦）；截稿段 4 行全在框内；本周词「采冰」末行与分隔线无接触；照片 + 图注 + 署名齐全；页脚「Página 1 de 8」。
- **P2**：正文数据与 P1 一致；Notas 栏西语完整；练习 A 11–14 / B 15–20 / C 21–24 / D 25–28 齐全；涮卡例句全西语；Q13「0到4岁」跨行断开（已知接受项，可读）。
- **P3**：「化学奖给了亨利·卡根和硖合宪三」在位；木刻图 + 图注 + 署名；TO-FILL 框诚实（待截稿前补填，不得预写）。
- **P4**：赛程 6 行 + TO-FILL 行齐全；12月9日 7 场一行放下无溢出；「到2027年4月7日结束」；Notes「赛程 — el calendario」。
- **P5**：见 §2（fix5 在位）；照片 + 图注 + 署名。
- **P6**：图表三柱方向正确（全国大部偏高2~5℃右、南方偏高超8℃右最长、华北/黄淮/江汉偏低1~2℃左）；脚注双语完整；「℃」行首一处（已知接受项）。
- **P7**：8 条金句 + 西语译文 + 页码标注齐全；末行「先看预报，再加衣服」与预告框有白边；预告框「冬至快到了」全文在框内；页脚清晰。
- **P8**：A 113–120 / B 121–130 / C 131–140 / D 141–146 / E 147–149 / F 150 齐全；答案 1–150 全在，答案区距页脚线有空隙；81. a、54. 7、112. 数字、149. A 在位；写作范文 144 字标注；答案 112 折 2 行可读（见 §6 观察 4）。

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
| spill_sweep | 33 boxes / 91 candidates / **0 SPILL** / 91 OBSERVE |
| P8 字号（PyMuPDF 实测，答案区 y>990pt） | 316 段，最小 **9.98pt**（≥9.75pt 底线）；0 处 < 9.75pt |
| print/web 文字层全文 + 逐页 1–8 | IDENTICAL（106,656 B，SHA `12a0ef32…b4d241`）；逐页 1–8 全部 IDENTICAL（13,712 / 11,221 / 10,738 / 10,191 / 9,460 / 10,349 / 12,055 / 28,930 B） |
| gates.py（R6C，36 项） | **36 PASS，FAILURES: none，RC=0**（含 freeze repro 8/8、print/web text 8/8 pages posdiff=0、registry 150 keys == core、core SVG re-export byte-identical 50,274 B） |

门禁日志：`scratch-zh-cn-sync-a-round2/gates/es/round2-gates.log`。

## §6 观察项（非问题，不阻塞定稿；沿用前轮裁定）

1. **第 42 届 vs 第 43 届哈尔滨国际冰雪节**：纸面「第 42 届」跟 hlj.gov.cn 2026-11-10 官方发布；「第 43 届」说法出现于 11-30 截稿之后，不改。
2. **晋江「收藏 188 万、评分 9.6」**：未获公开来源独立证实，验证缺口观察项，不列问题（en round2 观察 1、fr round2 §8 同款）。
3. **已知接受的折行**：P1「偏高 2 到/5℃」跨栏、Q13/Q48/Q69 等选项跨行、P6「℃」行首，均可读。
4. **P8 答案 112 折 2 行**：keys flow 末行 2550.5，距页脚线 2596 余 45.5px，0 flags、目检可读，不构成缺陷（round4 已记观察）。
5. **行数口径**：KIT §3 写 `.text.md` 3,973 行，本轮实测 `wc -l` 为 3,972 行——这是 `wc -l` 与导出器 `split('\n')` 的计数口径差（同一文件，SHA 一致），round4 §2 已说明，不构成问题。

## §7 TO-FILL 占位（5 处，均为预期占位）

P1 截稿时间行 1 处、P3 首周末票房框 2 处、P4 赛程表 12月4–6日赛果行 2 处——均明确标注 TO-FILL、不得预写，截稿前补填；与 KIT §3 一致，不计问题。

## §8 结论

**定稿。** 本轮全量校对零问题：三产物 SHA 与任务书/SYNC-LOG 一致；FIX1 13 项修复逐条复核仍在位；fix5 五层核验通过、无扩散；150 题重推无错键；机械门禁 36/36 PASS；8 张卡逐页目检干净；TO-FILL 5 处为预期占位。
