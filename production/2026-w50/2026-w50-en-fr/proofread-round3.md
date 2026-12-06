# 校对报告 Round 3 — 2026-w50-en-fr（目标英语 · 读者法语 · VOL.7）

**结论：定稿（重新确认）**

本轮为独立全量重新确认校对（SOP §8：怀疑视角，在渲染成品上核）。150 题逐题重推、全部日期星期用 `date -d` 核实、事实逐项以公开来源新鲜核实、8 页逐页精读 + 8 卡逐张目检、法语讲解层全量核查、全部标准门禁独立重跑、既往 fix 项（core fix1–fix5 + fanout-A fix）在源码/SVG/print/web/.text.md 五层逐项复核。**未发现新的版内缺陷，未发现“修了未渲染”的脱节。** 下列三项为已知的核心继承/填数轮事项（round1 已裁定不阻定稿，本轮重新确认其状态未变）；另有一项核心继承观察。

## 产品身份（独立实测）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| 印刷 PDF `The-Lucerna-VOL7-en-fr.pdf` | 16,979,510 B，8 页 | `9a098db19e1e4e80553cb85c825c458023cd2aff184acd952e2aec307aaa1fbf` |
| 网络 PDF `The-Lucerna-VOL7-en-fr.web.pdf` | 1,748,596 B，8 页 | `d17c60ca956549cca7af409da74216a7fb044d705e9cf48239c634820a2898c3` |
| `.text.md` | 54,508 B，1,333 行 | `2439d39f96bae5ae60f17ef6b0301ee930efe3fda86aaf58e45d291045e29b03` |

三产物 SHA/字节与 KIT 记录逐字一致。ABSTRACT.txt 独立复核：法语、单行、无 ASCII 双引号、340 B，sha256 `846818e0e7c975b62804a416cd1129919d0155cbb849dbf9e4265815c81fd4a6`，与 KIT 一致。Core 指纹同步复核：core print `d7ae494e…` 16,972,595 B、core web `70fe3ccc…` 1,741,679 B、core text `e253ba97…` 53,052 B，均与 core KIT fix5 记录一致（core 未动）。

## 门禁（全部独立重跑，scratch：`hidden_files/w50/scratch-en-fr-round3/rerun/`）

- `freeze.py baseline`（core 构建复现）：**8/8 SVG 逐字节一致**。
- `freeze.py diff`（core vs 本版）：rc=0；新增 CJK 9（全为 U+3000 全角空格，SOP §1.1 分隔符）；新增拉丁串 275（法语讲解层）；移除串 254 次/214 条已逐条审计（见“法语讲解层”）。
- 本版复现（`run.py` 拷贝重跑）：rc=0，TOTAL 150，**8/8 SVG sha256 一致**——源码与已发成品同步，无“修了未渲染”脱节。
- `p8.py extract`：noted set 74/150；`p8.py compare`：**CLEAN**，missing=[]，extra_count=0，keydiff=[150]（Q150 开放题，译法合理）。
- `occlusion_audit.py`：自测 6 类植入全部命中、干净对照静默；本版 **0 flags**，core 0 flags，新增 0。（注：首次运行误加 `--selftest` 导致只跑自测未审计，已纠正重跑；正式结果以本次为准。）
- `boxtitle_check.py`：20 标题、192 正文行，**0 DEFECT，0 OBSERVE**。
- `spill_sweep.py`：rc=1，34 盒、152 候选，**恰 1 处 SPILL**——P1 IN BRIEF 盒，BELOW +10.40px，「Palace. (p. 5)」；其余 151 项 OBSERVE。卡片裁图目视确认该溢出（见下）。
- print/web 文字层：位置差 0、多重集差 0；`pdftotext` print = web = 48,785 B，逐字节一致；逐页 token 数 887/960/1073/896/990/1118/1006/1881，与 KIT 一致。
- P8 答案区最小字号 **11.25pt**（最小值与中位数，135 spans），达 SOP §1.1 目标；P8-keys 末行在页脚规则线上方结束（卡片目视确认）。
- P8 等级徽章（SVG 裸文本节点）：本版 A2 6 / B1 12 / B2 4 = core 6/12/4，一致；答案区级别分布 A2 59 / B1 67 / B2 24，与 core round6 一致。
- §1.1 SVG 规范审计：离调色板色集与 core **完全相同**（仅三色蛾 logo 色 + `#cac8ba` 副标题灰，core 同有，无新增离调色、无金色）；VOL.7 计 10 = core 10；纸色 `#fbfaf6` 填充 8；页脚 `·` 0。

## 既往 fix 项五层复核（源码 / SVG / print / web / .text.md）

全部在位，旧串清零；无“修了未渲染”脱节。核查方法为换行/标点归一化后的五层子串比对（SVG 按文本节点拼接；print/web 的三处初查 FAIL 经查为 pdftotext 多栏提取穿插所致，原文片段均在对应页 PDF 内，见注）。

| Fix | 新串五层 | 旧串五层 |
|---|---|---|
| fanout-A：P1 SEARCHES caption 缩短 | “L'intérêt change au cours de la journée.” 5/5 在位（`content12.py:84`）；`map_fr.json` 已同步新串 | “L'intérêt des recherches change” 5 层 0 次 |
| core fix5 R5-F1：SEARCHES 副标题 | 法语 “Ce que le monde cherche” 5/5 在位 | “What the English-speaking world is searching for” 5 层 0 次 |
| core fix4 R4-F2：85th 分钟 | “85th” TEXT 5 次 + SVG 5 次（另 P8 答案注为法语 “85e” 1 次，合计 6 处，与 fix5 记录一致） | “86th” 5 层 0 次 |
| core fix2 R2-F1：Zootropolis 英国上映日 | “opened on Saturday, November 28” 5/5；Q123 选项 B “Sat, Nov 28”；P7 “The film opens on Saturday.” | “Thursday, November 26” / “Thu Nov 26” 5 层 0 次 |
| core fix2 R2-F2：删 “Page 5 has the camp.” | — | “camp” 5 层 0 次 |
| core fix2 R2-F3：Q37 题干 | “The song ___ from this year's John Lewis Christmas advert.” 5/5，键 is | — |
| core fix2 R2-F4：by Friday 释义 | “by Friday = not later than Friday” 5/5 | — |
| core fix2 R2-F5：20–3 半场只出现一次 | “France led 20” TEXT 2 次（P4 正文 1 + P7 金句 1，符合预期） | — |
| core fix3 R3-F1：北爱尔兰假期 | “In Northern Ireland, the Christmas holiday runs from Monday, December 21, to Friday, January 1.” SRC/SVG/TEXT 在位；print/web 经原文片段核实同在（注） | — |
| core fix4 R4-F1：Q34 提示词 | “The counting week (open) ___ on December 18.” 5/5 | — |
| core fix1 F1：六场橄榄球决赛全列 | Italy 23–21 Fiji / Ireland 38–14 Australia / Wales 40–10 Japan / Argentina 34–26 Scotland / France 40–34 South Africa 均在位（注：Ireland 一场 print 层经片段核实） | — |
| core fix1 F3：飞镖例句 | “Moyin has won Bake Off” 在位 | “The darts have started already” 0 次 |
| core fix1 F4：checkout 进正文 | “The last darts are the checkout” SRC/SVG/TEXT 在位；print/web 经片段核实同在（注） | — |
| core fix1 F5：删 £2.50 标价 | — | “£2.50” 5 层 0 次 |
| core fix1 F6：frost 释义统一 | “ice on the ground in the morning” 5/5 | — |
| core fix1 O1：MATCHWEEK 15 补四场 | “Also: Fulham–Brentford, Ipswich–Newcastle, Arsenal–Bournemouth, Brighton–Everton.” 5/5 | — |
| core fix1 O2：SPEAK UP 改写 | “three sentences to learn” 5/5 | “three sentences for three weeks” 0 次 |
| core fix1 O3：数字说明 | “will be filled in before printing” 5/5 | — |

注：三处 print/web 层初查 FAIL（北爱句、Ireland 38–14、checkout 句）均为 pdftotext 多栏提取把句子切散所致，非缺失——已用逐页 pdftotext 片段核实原文行均在对应页的 print 与 web PDF 内（P2 “Northern Ireland, the Christmas / holiday runs from Monday, December”；P4 “Ireland beat Australia 38–14” 前后行；P5 “The last darts are the / checkout — the darts that win the game.”），SVG 层（权威顺序）三句完整在位。

## 150 题（逐题重推）

- 题号 1–150 连续，无缺号、无重号（答案区脚本核实，150 行）。
- 全部选择题答案对照正文重推：仅 Q126 双正确答案（见已知项）。其余单答案。
- 五组配对题逐字母对照 **SVG 坐标**核对：P2D（Q24–27 c/a/b/d）、P3C（Q38–41 b/d/a/c）、P4C（Q56–59 b/d/c/a）、P5C（Q74–77 c/b/d/a）、P8F（Q141–144 c/d/b/a）——全部正确，与 core round6 一致。
- 键分布：51 道选择/读图题 A12/B14/C13/D12，均衡；答案区级别 A2 59 / B1 67 / B2 24。
- Q150 范文 97 词（空格分词 99，另 2 个为独立 em dash），在 80–100 词指令内；KIT「97 words」正确。
- P7 全部 8 句金句与本期正文逐字核对（P1、P2、P3×2、P4、P5、P6×2），页码标注一致。
- 算术：£1,723→£2,166 = +£443，443/1723 = 25.7% ≈ Ofgem 自述 +26%；练习账单 £80+£63=£143/月，×12=£1,716，+26% ≈ +£37 → £180/月；Zootropolis 67%：6/3.6 = 1.667；700,000/7 ≈ 100,000/天。
- 完形 Q112–119 键：Sunday / writes / starts / have / start / writes / change / watches——逐空验算全对（见观察：6×B、2×C 偏斜仍在）。

## 日期与事实（全部用 `date -d` 核实星期；事实逐项以公开来源新鲜核实，2026-12-02）

- 文中全部日期星期均与 `date -d`（Europe/London）一致，包括：2026-12-13 周日、12-07 周一、12-12 周六、12-06 周日、12-18 周五、12-21 周一、12-23 周三、12-25 周五、2027-01-04 周一、01-05 周二、01-06 周三、11-27 周五、11-24 周二、11-29 周日、11-30 周一、11-25 周三、11-28 周六、11-21 周六、11-23 周一、11-06 周五、12-11 周五、2027-01-03 周日、12-14 周一、2027-01-01 周五、11-16 周一、11-18 周三、12-19 周六、12-24 周四。
- SPOTY（多源新鲜核实）：12 月 13 日周日、Salford、BBC One/iPlayer 17:45–19:15；9 奖中 5 项公众投票；新增 BBC 年度男足球员奖，提名 Bellingham/Kane/Mbappé/Rodri/Yamal，投票 11 月 27 日周五 9 时截止；主短名单截至 12 月 2 日仍未公布——与纸面“名单未出、填数轮填”一致。
- Strictly（多源新鲜核实）：半决赛 12 月 12 日周六 18:30，S24E23，两支全新舞蹈；音乐剧周 12 月 5–6 日；结果秀 12 月 13 日周日；决赛 12 月 19 日；主持 Emma Willis、Josh Widdicombe、Johannes Radebe。
- Ofgem（Ofgem 通稿 + 多家复核）：11 月 25 日周三公布；2027 年 1 月 1 日–3 月 31 日；典型账单 £1,723 → £2,166，+£443（+26%）。
- Poundland（多源新鲜核实）：11 月 25 日周三进入管理程序；AlixPartners 接管（Clare Kennedy、Daniel Imison、Kevin Wall）；约 600 店（英爱）；岗位有险 10,000–11,000（纸面“more than 10,000”安全）；门店照常营业。
- 其余事实沿用 core round6（2026-12-01）新鲜核实结论，未发现反证：橄榄球决赛周末六场比分、WWC 2035（11 月 23 日周一一致通过、48 队、104 场、19 至 22 个场馆）、飞镖世锦赛（12 月 11 日周五–2027 年 1 月 3 日周日、128 人、£5m/£1m）、英超第 15 轮全部 10 场与开球时间、Royal Mail 圣诞最后寄日、火车新时刻表（DfT 11 月 30 日公告、12 月 13 日周日）、圣诞冠军（75 届、计票 12 月 18 日周五–12 月 24 日周四、12 月 25 日周五 BBC Radio 1 揭晓）、Bake Off（Moyin Odeniran，22 岁，11 月 24 日周二胜出）、课程改革（11 月 30 日周一公布）、85th 分钟（BBC/Reuters 多源，见 core round6）。

## 8 卡目检（`cards/p1-front.png` … `p8-test.png`，逐张看过）

- P1：版式干净；SEARCHES caption “L'intérêt change au cours de la journée.” 在面板内，距右缘充足（fanout-A fix 目视在位）；**IN BRIEF 盒溢出裁图目视确认**——DARTS 条末行「Palace. (p. 5)」落在米色盒框之外、白纸上（已知核心继承项，非本版新问题；裁图 `rerun/qc-r3-spill-p1.png`）。其余无重叠、无侵页脚；LIGHTNING QUIZ 行干净；法语层完整（masthead、À la une、Ce que le monde cherche、说明行、页脚「Page 1 sur 8」）。
- P2：干净；Flying Scotsman 配图；THE CALENDAR 盒与正文日期一致；SAY IT 框与练习 A–D 无溢出；“B WILL”分栏与 Q16 空行换行均为已知接受项。
- P3：干净；圣诞树蛋糕配图；COMING SOON、THE CAKE、FIVE SENTENCES 各盒无溢出；Q42 空行换行为已知接受项；法语指令完整。
- P4：干净；1923 年 FA 杯决赛「White Horse Final」配图；MATCHWEEK 15 盒所列 10 场与正文及已核实赛程一致；TO-FILL T4 在位；Q62 空行换行为已知接受项。
- P5：干净；Alexandra Palace 配图；THE DARTS IN NUMBERS（128 人、£5m、£1m、三连冠）正确；THE TREBLE（treble 20 = 60，三 treble 20 = 180）正确；TO-FILL T2 在位。
- P6：干净；A PRACTICE BILL（£80+£63=£143/月、£1,716/年、+26% ≈ +£37 → £180/月）算术正确；READ THE CHART 与练习 Q82–87 一致。
- P7：干净；8 句金句与页码标注一致；ERROR CLINIC（108–111）与 THE DRILLS 词库（8 词对 8 空）一致；READERS' CORNER 与 AN EXAMPLE LETTER 为法语；NEXT WEEK VOL.8 在位。
- P8：干净；答案区在页脚规则线上方结束；MODEL 文 97 词；答案 112–150 与题干逐项对过（Q126 除外，见已知项）。Q137 答案「The show comes from Salford, live.」——卡片小字上逗号看似句号，print 文字层实为逗号，无误。

## 法语讲解层

- freeze-diff 移除串审计（254 次/214 条，逐条过目）：全部为已译页眉页脚/栏目/指令行、英语注释片段（17 条 `Note:`）、P8 答案注释行（64 条，法语译文在位）与 Readers' Corner 英文行（法语译文在位）——**无一条为正文，无一条为题干，无一条答案键丢失**。P1 词条 “A shortlist is short…” 以分行片段出现在移除清单中，系 SVG 换行切分所致，正文仍在版内（`.text.md` 与卡片均在位）。
- 新增串审计（275 条拉丁串）：全部为法语讲解、法语指令、法语注释，或被注释的英语词本身、英语专名及英语答案正文。
- 英语残留扫描：`.text.md` 中 `Note:`（英文形）0 次、`Note :`（法文形）6 次；TODO/FIXME/`Note: Note` 0 次。残留英文串均为设计内英文（栏目英文标题如 LIGHTNING QUIZ / GOLDEN SENTENCES、正文例句 “How do you say…？”、P8 “ANSWERS / MODEL” 双语标题、“Levels: 145–149 [A2]” 级别签），无未译英语说明文字。
- `.text.md` 与 print 对照：150 题答案编号连续；TO-FILL 4/4 在位；配对题顺序已由 SVG 坐标核实。

## 已知不阻定稿项（核心继承 / 填数轮事项，状态与 round1 相同）

1. **TO-FILL T1–T4（4/4 在位）**——`.text.md`（T1 SPOTY 冠军、T3 丛林决赛、T4 第 15 轮赛果、T2 Strictly 半决赛名单）。填数轮事项；填数后须重渲染 + 新一轮全量校对。
2. **P1 spill +10.40px**——P1 IN BRIEF 盒，DARTS 条末行「Palace. (p. 5)」溢出盒底。core-en 继承（core-en 同盒同坐标同溢出）；spill_sweep 与卡片裁图双重确认，仅此一处。修复须在 core 层改盒高（`core-en/content12.py:131`，416 → ~444）并全家族重渲染，本版单改会与 core 脱节，故不在本轮修。
3. **Q126 双正确答案**——题干「The energy bill rises by... A. 26% · B. £443 · C. £100」；A（26%）与 B（£443）均正确，答案行标 B。core-en 继承，填数轮修题干。

## 观察（核心继承，不阻定稿，不列为问题）

- **完形填空 Q112–119 键偏斜**：正确答案为 B,B,B,B,B,B,C,C（6×B、2×C、0×A）。core `content8.py` 完形选项位置所致；如需处理，在 core 层打乱正确选项位置。本版不改。
- **已知接受项未变**：P2 “B WILL” 分栏、Q62/Q133/Q134/Q136 空行换行、P3–P7 下栏空白、Q37/Q149 软歧义（O1/O2，按 core round6 裁定接受）。

## 方法与范围

- SOP 全文、weekly-git AGENTS.md、本版 WEEKLY-KIT.md、`.text.md` 全文（1,333 行）已通读；core-en proofread-round6 与本版 proofread-round1 已读，结论未沿用、全部关键项独立重验；事实以 2026-12-02 新鲜检索核实（SPOTY、Ofgem、Poundland、Strictly 四组多源；其余沿用 core round6 的 2026-12-01 新鲜核实，无反证）；门禁全部用共享工具独立重跑，未用手写替代；只读校对，未改任何版文件，未 import 本版 `content*.py`；未写 /tmp；未 commit/push、未跑 lint --write、未手改 index.json。
