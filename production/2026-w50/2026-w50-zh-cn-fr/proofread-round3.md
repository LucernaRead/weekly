# W50 zh-cn-fr 独立校对第 3 轮报告（版专属）

- 校对员：独立校对（版专属第 3 轮，与构建者、同步员、前轮分开；持怀疑视角，独立验证）
- 刊期：2026年12月7日（星期一）– 2026年12月13日（星期日），VOL.7
- 校对对象：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-fr/`（8 SVG、8 PNG 卡、print PDF、web PDF、`.text.md`、ABSTRACT.txt、WEEKLY-KIT.md、SYNC-LOG.md、FIX1-LOG.md）
- 校对依据：SOP 全文（本地版，尤其 §8 校对闭环与附则一几何审计）；第 2 轮报告 `proofread-round2.md`（版专属，定稿，针对 fix4 产物）；核心 FIX5-LOG.md 与核心 `proofread-round6.md`（定稿，缺陷 0）
- 校对方式：本轮为 round2 续作——前任 agent 于 2026-12-05 17:50–17:52 UTC 跑 de 门禁至 print/web 逐页比对后被运行时重启杀掉；本轮从断点续跑 de gates.py，并独立重跑 en/es/fr 全量门禁。校对方法：在渲染成品上核：print/web PDF 文字层全文 + `.text.md` 全文核对，Q1–150 逐题重推（p8 extract 150/150 + compare vs 核心 CLEAN 为底，人工抽查重推关键键；全部 150 题干逐题在 8 张卡上读过）；8 张 PNG 卡逐版目检；机械门禁独立重跑（见 §5）；fix5 五层核验（见 §2）
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-cn-sync-a-round2/`（`run-gates-round2.sh`、`run-gates-round2.out`、`run-gates-round2-resume.sh`、`gates/fr/`）
- **结论：未定稿。1 项轻微缺陷 M-01（P2 涮卡例句英文残留，见 §1）。** 除 M-01 外：fix5 五层核验通过、无扩散（§2）；150 题重推无错键；机械门禁 36/36 PASS（§5）；8 张卡逐页目检除 M-01 外干净；TO-FILL 5 处为预期占位。按 SOP §8.4，一整轮全量校对须零问题才算定稿，故本版未定稿——修一串即可，见 §8。
- 本轮只校对、不修构建源码、不渲染、不取渲染锁、不 commit、不 push、不跑 lint --write、不发 Discord、未动其他周。

## §0 三产物 SHA 核对（先验后校，通过）

| 产物 | 大小 | SHA-256（实测） | 与任务书 / SYNC-LOG 给定 |
|---|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-fr.pdf` | 20,461,689 B | `0a71a74e6a88fae064f9cfa310350779eac8f5f0189d0b7f60c3c547a2fc4b3f` | 一致 |
| web PDF `Lucerna-VOL7-zh-cn-fr-web.pdf` | 2,604,506 B | `2749398622f7cec0b582d975b1e8a89beb86d4ef427689a48453e99e1eec1119` | 一致 |
| `.text.md` `2026-w50-zh-cn-fr.text.md` | 52,647 B / 3,977 行（`wc -l`） | `1e0c62af2fdb1431006d223fdde02ea1e70d6f8463d54b0d9d60ae5b71ed0018` | 一致 |

- print/web PDF 各 8 页，1462.5×2025 pt；web PDF 2.48 MB（< 7 MB），带文字层。
- print/web `pdftotext -layout` 各 109,509 字节，SHA-256 相同（`8410f813e010d05fc4da6b6e5050807a6fc269e5ec4a92b4d2cb77218e4dea26`），`cmp` IDENTICAL，逐页 1–8 全部 IDENTICAL，与 SYNC-LOG §3 一致。
- p5 SVG 当前 SHA-256 前 16 位 `fdf960773ae2b8f9`，与 SYNC-LOG §3 所称同步后哈希一致；其余 7 页 SVG 与 sync-A 前快照逐字节相同（见 §2）。

## §1 缺陷清单（1 项轻微）

| 编号 | 缺陷 | 证据 | 严重度 |
|---|---|---|---|
| M-01 | P2 词语卡「涮」例句含英文残留：`Hot pot après la Grande Neige`——法语版例句中嵌英文短语「Hot pot」，不是全法语 | 源码 `content12.py:224`：`("涮", "shuàn · cuire dans l'eau bouillante", "Hot pot après la Grande Neige")`；P2 卡目检：涮卡末行「Hot pot après la Grande Neige」清晰可见；盘上 `.text.md:706` 同串 1 次；print 文字层同串 1 次 | 轻微（同 es M-01 级别） |

- **同类先例**：es 版 round3 将完全相同的句式列为 M-01（`Hot pot después de la Nieve Mayor` → `Caldo caliente después de la Nieve Mayor`，全西语），FIX1 已修掉，es FIX1-LOG §5 将「Hot pot」列为旧串、核查 0 命中。本版 round2 未发现此项（round2 报告、KIT、FIX1-LOG、SYNC-LOG 均无「Hot pot」记录），属 round2 漏检，本轮新发现。
- **为什么是缺陷**：本版讲解层其余全部为法语（同卡 Notes 栏即法语「cuire dans l'eau bouillante」）；es 版已按“例句须全读者语”修掉同款，de 版「Hotpot nach dem Großen Schnee」是德语复合词写法、en 版是英文本版——fr 版的英文双词短语嵌在法语句中与这两者不同。按本项目已执行的标准，应改全法语。
- **修法建议**：只改 `content12.py:224` 一串，改为全法语，例如「Fondue chinoise après la Grande Neige」（fondue chinoise 为法语中火锅的标准说法；确切措辞由修方定，须保持为自然法语例句且与 Notes 栏「cuire dans l'eau bouillante」一致）。不改其他任何内容。
- **影响面**：仅 P2 一卡一串；不入题干、题面、答案键与注释；修后重渲染只变 p2 SVG + 两 PDF + `.text.md`，须下一轮 delta 复核（该串五层 + 全量门禁重跑确认无扩散）。

## §2 fix5 同步验证（点名复核项，五层核验全部通过）

核心 fix5（2026-12-05，核心 round6 已定稿）：`content56.py:106` 选项串 `"最后两周，全力以赴",` → `"最后一周，全力以赴",`；line 22 正文 `冲刺最后一周` 不动；line 110 键 `["b", "d", "a", "c"]` 不动（键仍为 a）；事实依据：2026-12-12 星期六 → 12-19 考研初试恰好 7 天 = 一周。

| 层 | 核验结果 |
|---|---|
| 源码 `content56.py` | line 106 新串在位；旧串 `最后两周` 全文件 0 命中；line 22 正文「冲刺最后一周：准考证、考点、文具，三件事先准备好。」在位；line 110 键 `["b", "d", "a", "c"]` 在位 |
| SVG（vs sync-A `old-svg/` 快照） | 仅 p5 变化（`fdf960773ae2…` vs `d046f11d99e9…`）；p1/p2/p3/p4/p6/p7/p8 逐字节 SAME |
| PDF 文字层（print + web） | 新串各 1 次、旧串各 0 次；print/web 全文 IDENTICAL（109,509 B），逐页 1–8 IDENTICAL |
| 盘上 `.text.md` | 新串 1 次、旧串 0 次；52,647 B / 3,977 行，SHA 与任务书一致 |
| PNG 目检（P5 卡） | D 79–82 组 a.「最后一周，全力以赴」清晰在位；页顶正文「冲刺最后一周」完好；框题「12月12日，一天怎么过　Un jour」完整在框内 |

- freeze diff `--strict-cjk`（old-vs-new）：RC=1（预期），仅 P5 +1/−1 串（新增「最后一周，全力以赴」，移除「最后两周，全力以赴」）；新增 CJK `{'一': 1}`，P5 CJK 总数 1022→1022 不变，全书无新增 CJK；latin 新增 0。
- freeze diff vs 核心：RC=0，新增 CJK 0（gates.py `[PASS] freeze diff rc=0`）。
- 改动不入任何题干、答案键与注释之外的事实：仅 P5 D 组选项 a 一串；Q81 键仍为 a（P8 答案区「81. a — 冲刺 = un sprint final, a」；p8 extract Q81=a）。

## §3 全量校对（150 题重推 + 事实复核 + round2 遗留）

- **150 题**：p8 extract 150/150，p8 compare vs 核心 CLEAN（missing=[]、extra=0、uncertain=[]、keydiff=[]）；人工抽查重推关键键：Q81=a（冲刺→最后一周，全力以赴）、Q54=7（4月7日赛季结束）、Q112=数字、Q149=A（先看数字）、Q77=22（口试 11月21–22日）、Q145=B（先打印准考证）——全部与 P8 答案区一致；其余 144 题题干逐题在 8 张卡上读过，无歧义、无错键、无题干与正文矛盾。
- **round2 遗留**：round2（针对 fix4 产物，print `d71ee0ce…6cf7`）结论为定稿、问题数 0；本轮针对 fix5 新产物独立重校，除新发现 M-01 外无其他问题。FIX1（2026-12-05 07:36，P1 SPILL +6.30px，缩短法文）仍在位：P1 卡截稿段 3 行全在框内，末行「Toutes les heures sont à l'heure de Pékin.」与目录框有空隙；spill 0 SPILL（§5）。
- **事实复核**：相对 round2 校对的 fix4 产物，本轮产物唯一内容变化是 fix5 一串（非事实性短语，不改变任何事实主张）；其余全部事实均由 round2 于 2026-12-05 核实，且本轮 8 张卡逐页目检确认一字未变，故本轮不重复外部检索。日期星期已由 round2 用 `TZ='Asia/Shanghai' date -d` 逐一核验，本轮卡面复核一致。
- **法语讲解层**：全文通读（Notes、框题、练习指令、P7 词语栏、P8 答案注释），除 M-01 外无其他英文残留、无拼写/语法错误。

## §4 目检 8 张卡（逐页要点）

- **P1**：头条「大雪到了，采冰开始了」；日历 7 条齐全（第 2 条山东对广厦）；截稿段 3 行全在框内（FIX1 修复仍在位）；本周词「采冰」末行与分隔线无接触；照片 + 图注 + 署名齐全；页脚「Page 1 sur 8」。
- **P2**：正文数据与 P1 一致；Notes 栏法语完整；练习 A 11–14 / B 15–20 / C 21–24 / D 25–28 齐全；**涮卡例句「Hot pot après la Grande Neige」含英文残留（M-01，见 §1）**；Q13「0到4岁」跨行断开（已知接受项，可读）。
- **P3**：「化学奖给了亨利·卡根和硖合宪三」在位；木刻图 + 图注 + 署名；TO-FILL 框诚实（待截稿前补填，不得预写）。
- **P4**：赛程 6 行 + TO-FILL 行齐全；「到2027年4月7日结束」；Notes「赛程 — le calendrier」。
- **P5**：见 §2（fix5 在位）；照片 + 图注 + 署名。
- **P6**：图表三柱方向正确（全国大部偏高2~5℃右、南方偏高超8℃右最长、华北/黄淮/江汉偏低1~2℃左）；脚注双语完整；「℃」行首一处（已知接受项）。
- **P7**：8 条金句 + 法语译文 + 页码标注齐全；末行「先看预报，再加衣服」与预告框有白边；预告框「冬至快到了」全文在框内；页脚清晰。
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
| boxtitle_check | 53 titles / 521 body lines / **0 DEFECT** / 0 OBSERVE / 0 marginal |
| spill_sweep | 33 boxes / 94 candidates / **0 SPILL** / 94 OBSERVE |
| P8 字号（PyMuPDF 实测，答案区 y>990pt） | 318 段，最小 **9.98pt**（≥9.75pt 底线）；0 处 < 9.75pt |
| print/web 文字层全文 + 逐页 1–8 | IDENTICAL（109,509 B，SHA `8410f813…dea26`）；逐页 1–8 全部 IDENTICAL（13,540 / 11,424 / 10,758 / 10,083 / 9,610 / 10,515 / 12,094 / 31,485 B） |
| gates.py（R6C，36 项） | **36 PASS，FAILURES: none，RC=0**（含 freeze repro 8/8、print/web text 8/8 pages posdiff=0、registry 150 keys == core、core SVG re-export byte-identical 50,274 B） |

门禁日志：`scratch-zh-cn-sync-a-round2/gates/fr/round2-gates.log`。

## §6 观察项（非问题，不阻塞定稿；沿用前轮裁定）

1. **第 42 届 vs 第 43 届哈尔滨国际冰雪节**：纸面「第 42 届」跟 hlj.gov.cn 2026-11-10 官方发布；「第 43 届」说法出现于 11-30 截稿之后，不改。
2. **晋江「收藏 188 万、评分 9.6」**：未获公开来源独立证实，验证缺口观察项，不列问题（en round2 观察 1 同款）。
3. **「30 小时热度破万」无直接来源**：P5 正文「2023年，同名剧集在优酷上线，30小时热度破万」未获直接来源证实，验证缺口观察项，不列问题（round2 §8 沿用）。
4. **崇礼 177 vs 178 公里口径差**：正文「总长178公里」与个别来源 177 公里口径差，round2 已记观察，沿用，不列问题。
5. **已知接受的折行**：P1「偏高 2 到/5℃」跨栏、Q13/Q48/Q69 等选项跨行、P6「℃」行首，均可读。

## §7 TO-FILL 占位（5 处，均为预期占位）

P1 截稿时间行 1 处、P3 首周末票房框 2 处、P4 赛程表 12月4–6日赛果行 2 处——均明确标注 TO-FILL、不得预写，截稿前补填；与 KIT §3 一致，不计问题。

## §8 结论

**未定稿。1 项轻微缺陷 M-01（P2 涮卡例句英文残留）。** 其余全部通过：三产物 SHA 与任务书/SYNC-LOG 一致；fix5 五层核验通过、无扩散；150 题重推无错键；机械门禁 36/36 PASS；8 张卡逐页目检除 M-01 外干净；TO-FILL 5 处为预期占位。

**下一步**：改 `content12.py:224` 一串为全法语（建议「Fondue chinoise après la Grande Neige」，确切措辞由修方定）→ 重渲染 → 下一轮校对 delta 复核该串五层（源码/SVG/两 PDF 文字层/`.text.md`/P2 卡）+ 全量门禁重跑确认无扩散；其余事实与题键本轮已验过，不须重做全部事实核查。
