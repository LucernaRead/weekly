# 校对报告 round 3 — 2026-w50-en-es（目标英语 × 读者西班牙语，VOL.7）

**结论：定稿（本轮重新确认）。**

本轮为台账交付清单内的重新确认轮：与 round 1、round 2、fix1 不同人，按 SOP
§8.4 对渲染成品做完整一轮独立全量校对（怀疑视角）。内容层面新发现问题：**0**。
唯一新发现为 **1 项文档类问题**（WEEKLY-KIT.md 的 Deliverables 等处仍写
fix1 前的旧数值/SHA，与实际产物不符，见 §1）；不涉及版面内容，不须重渲染，
但须在入仓前修正 KIT，否则台账记录与实物对不上。

校对员：独立 round 3。日期：2026-12-02。SOP：本地 `SOP.md`（commit
1462daca；git fetch 失败、隧道断，以本地版为准）。工作区：
`hidden_files/w50/scratch-en-es-round3/`（门禁日志 `gates/`）。只读校对：除本
报告外未改动任何版文件；未 import 本版 `content*.py`；未 commit/push，未跑
`lint --write`，未改 index.json。

## 三产物（实测 SHA，与 FIX1-LOG.md 逐字节核对一致）

| 产物 | SHA-256 | 大小 | 页数 |
|---|---|---|---|
| print `The-Lucerna-VOL7-en-es.pdf` | `0ca59dc76825897f72d7392eb94e5360d7595e2360f441ccf66abe2068a60196` | 16,980,151 B | 8 |
| web `The-Lucerna-VOL7-en-es.web.pdf` | `f79f91a628e9028f9d54c3d1145dfbb7c18d774d3f913c9e8c458e0d457e1302` | 1,749,261 B（< 7 MB） | 8 |
| `.text.md` `2026-w50-en-es.text.md` | `f02a6dd6c0f128b94f2678867937d3528ba07b08296812892ef5991da2a2d1b8` | 54,443 B | 1,333 行 |

core-en 未变（print `d7ae494e…` 16,972,595 B；web `70fe3ccc…` 1,741,679 B；
text `e253ba97…` 53,052 B）。ABSTRACT.txt SHA `697fd747…`，338 B，西班牙语
单行，无 ASCII 双引号，内容点名本期真实主题（SPOTY、Strictly 半决赛、圣诞
No.1、法国 40–34 南非、冬季账单）+ 150 题 + A2–B2。

## 1. 新发现问题（1 项，文档类）

### 问题 1：WEEKLY-KIT.md 多处仍写 fix1 前的旧产物数值/SHA

- **位置**：`WEEKLY-KIT.md` 的 "Deliverables" 节（第 14–20 行）、"Production
  history" 节（第 85、88 行）、"Gates" 节（第 124 行）。
- **证据**（实测值 vs KIT 所写）：
  - print：实测 16,980,151 B / `0ca59dc7…`；KIT 写 16,980,157 B /
    `c629fb44…`（第 14–15 行，round1 旧产物）。
  - web：实测 1,749,261 B / `f79f91a6…`；KIT 写 1,749,272 B /
    `e39ab792…`（第 16–17 行）。
  - 文字层：实测 48,651 B；KIT 写 48,664 B（第 18、85、124 行）。
  - `.text.md`：实测 54,443 B / `f02a6dd6…`；KIT 写 54,456 B /
    `83f57702…`（第 19–20、88 行）。
  - KIT 内 "Fix 1" 节与 FIX1-LOG.md 所记均为正确的 fix1 后数值，KIT 自身
    前后矛盾。
- **影响**：不涉及读者看到的版面；但 KIT 是该版的交付记录，SHA/字节与实物
  不符会误导入仓核对（`insert.py` 自测 PDF，不受影响，无运营风险）。
- **应改法**：把上述 6 处改成 fix1 后实测值（与本报告"三产物"表一致），
  不改其他行；改 KIT 不须重渲染、不须重做校对（改后由协调员核对本报告
  表格即可）。**入仓前修正。**

## 2. fix1 五层核实（round 1 唯一问题：P1 SEARCHES 脚注西语行溢出 +5.5px）

旧句 `Interés relativo, no cifras exactas de búsqueda.` → 新句
`Interés relativo, no cifras exactas.`（`content12.py:85`）。

| 层 | 新句 | 旧句 |
|---|---|---|
| 源码 `content12.py:85` | 1 | 0 |
| SVG `svg/p1-front.svg` | 1 | 0 |
| print 文字层（pdftotext） | 1 | 0 |
| web 文字层（pdftotext） | 1 | 0 |
| `.text.md:91` | 1 | 0 |

旧句全串仅存于历史记录文件（FIX1-LOG.md、WEEKLY-KIT.md "Fix 1" 节、
proofread-round1/2.md）中，不在任何构建源码或产物中。SVG 与 `.text.md`
中另有一处 "de búsqueda" 是另一合法句 "El interés de búsqueda cambia
durante el día."，与旧句无关。卡面 P1 目检确认新句完整落在 SEARCHES 奶油
框内，右缘留白充足。修复确认，无"修了未渲染"脱节（见 §7）。

## 3. 门禁（全部独立重跑，日志在 `gates/`）

| 门禁 | 结果 | 日志 |
|---|---|---|
| freeze baseline（core 自复现） | **8/8 SVG 逐字节一致**，core SVG 前后 hash 不变 | `gates/freeze-baseline.log` |
| freeze diff（core-en vs 本版） | 新增 CJK 9 个，均为 U+3000 全角空格（P1 +2，P2–P8 各 +1，§1.1 分隔符，无 CJK 正文）；新增拉丁串 272（P1 21 / P2 29 / P3 25 / P4 25 / P5 25 / P6 23 / P7 50 / P8 74），均为西语讲解层；删除 217（P1 19 / P2 22 / P3 17 / P4 18 / P5 18 / P6 18 / P7 36 / P8 69），本轮逐项核对（见 §4） | `gates/freeze-diff-es.json` / `.log` |
| p8 extract | noted **75/150** | `gates/p8-extract-es.log` |
| p8 compare | **EXTRA_ONLY**，missing=[]，extra=[95]（已裁定接受：本版印 Q95 注，core 过滤掉），keydiff=[150]（Q150 开放题键已译，合理） | `gates/p8-compare-es.json` |
| occlusion_audit | 自检 OK（6 类 planted 均触发、干净对照静默）；**0 flags**，core 0 flags，NEW vs core 0 | `gates/occlusion-es.json` |
| boxtitle_check | 20 标题，191 正文行，**0 DEFECT，0 OBSERVE，0 marginal** | `gates/boxtitle-es.log` |
| spill_sweep | rc=1（预期），34 框，152 候选，**1 SPILL，151 OBSERVE**；唯一 SPILL 即已知 core 继承项（见 §9） | `gates/spill-es.log` |
| print/web 文字层对照（textdiff.py） | **TEXTDIFF-OK**：8/8 页，posdiff=0，msdiff=0；每页 token 886/959/1068/894/984/1115/982/1893（print/web 相同）；pdftotext print = web = 48,651 B，逐字节一致；web 1,749,261 B | `gates/textdiff-es.log` |
| P8 字号 | 答案区最小 **11.25pt**，中位 11.25pt，135 spans（SOP §1.1 目标值） | 同上 |
| style_check（§1.1 SVG 审计） | rc=0；纸色 `#fbfaf6` 在位；页最小字号 P1–P5/P7 11.62pt、P6 12.75pt、P8 11.25pt；徽章 121 个（A2 41 / B1 56 / B2 24），0 错配；VOL.4/VOL.5 计数 0；调色板外 fills 9 个均为蛾标品牌色与 P1 副标题灰（逐色核对：core 与本版出现次数完全相同，属继承，非 fan-out 引入） | `gates/style-es.log` |

## 4. freeze diff 删除串逐项核对（217 条）

- P1–P5 删除串：家具（"English Weekly VOL.7"、"English text and notes"、
  "Page N of 8"、kicker、"Headline" 等）、英文 `Note:` 词注碎片、练习指示
  行（"Rewrite…"、"Fill in"、"Match the words" 等）及被西语等价句替换的
  搜索框英文行（"Relative interest, not exact search counts." 等）。
- P6 删除串：同类家具 + `Note:`（bill / price cap）+ 练习指示。
- P7 删除串：同类家具 + `Note:`（vote / chart / past simple / passive /
  second conditional / timetables）+ 读者园地英文旧文（VOL.6 承诺、编辑
  示例信说明），均由西语等价段替换。
- P8 删除串（69 条）：P8 英文答案注全套（键 + 简析，如 "126. B (the bill
  rises by £443)"、"112. Sunday (SPOTY is on Sunday)"），均由西语答案注
  替换；另 8 条 "— Page N —" 分隔符由西语 "— PÁGINA N —" 替换。
- **结论：无一篇正文（文章、标题、练习题面、选项、图表、金句）被删。**
  新增 272 拉丁串抽查与删除串一一对应（西语讲解层）。

## 5. 150 题逐题重推

- 答案附录恰好 150 条，编号连续 1–150（脚本核验）；分布与 core 一致：
  P1 10 / P2 17 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 39。
  正文 `EXERCISE:` 116 + `MATCH:` 40 = 156 个题面标记（含 P8 填空题干
  112–119 的 8 个 "Opciones" 行对应项，登记表 150 为准）。
- MCQ 键逐项对题干核对：Q7 D、Q8 C、Q9 C、Q10 A、Q20 B、Q21 A、Q22 C、
  Q23 B、Q28 D、Q29 A、Q30 D、Q31 C、Q32 D、Q33 C、Q46 B、Q47 A、Q48 D、
  Q49 C、Q50 A、Q51 D、Q64 A、Q65 D、Q66 B、Q67 C、Q68 A、Q69 D、Q82 D、
  Q83 B、Q84 C、Q85 D、Q86 A、Q87 D、Q88 A、Q89 B、Q90 C、Q91 B、Q92 B、
  Q93 A、Q120 C、Q121 B、Q122 C、Q123 B、Q124 A、Q125 B、Q127 D、Q128 A、
  Q129 B、Q130 C、Q131 C、Q132 B——全部正确。
- 配对题 5 组 × 4 逐字母核对：P2（24 c / 25 a / 26 b / 27 d）、P3（38 b /
  39 d / 40 a / 41 c）、P4（56 b / 57 d / 58 c / 59 a）、P5（74 c / 75 b /
  76 d / 77 a）、P8 F（141 c / 142 d / 143 b / 144 a）——全部正确。
- 填空 Q112–119：Sunday / writes / starts / have / start / writes /
  change / watches——全部正确（115 have、116 start 为复数主语；116 "the
  darts start" 与 P2/P5 正文自身用法一致）。
- 改写/填空 Q16–19、34–37、42–45、52–55、60–63、70–73、78–81、94–99、
  100–107、133–136 全部正确；纠错 Q108–111 正确；阅读 Q129–132、对话
  Q145–149 正确；改述 Q137–140 model 答案合理；Q150 开放题带 model 文本。
- Q150 model 文本 97 词（naive 99 token 减 2 个独立 em-dash token），在
  80–100 目标内，与 KIT 一致。
- 8 句金句全部在 SVG 中出现两次（正文 + P7；第 7 句另在 P8 model 中出现，
  共 3 次），逐字一致，页码标注 P1/P2/P3/P4/P5/P6/P6/P3 全对。
- P8 印出答案独立抽查：SVG 文本解析得印出答案 1–150 齐全（临时解析初数
  143 系 "— PÁGINA n —" 分隔符打断正则所致，逐个核对 8 个漏解析号
  1/11/28/46/64/82/100/112 均在印出文本中），与登记表键一致（p8
  compare 仅 extra=[95]、keydiff=[150]）。

## 6. 日期星期（`date -d`，TZ Europe/London 全核）

2026-12-07 Mon、12-13 Sun、12-12 Sat、12-06 Sun、12-18 Fri、12-21 Mon、
12-23 Wed、12-25 Fri、12-28 Mon、2027-01-04 Mon、01-05 Tue、01-06 Wed、
11-27 Fri、11-24 Tue、11-29 Sun、11-30 Mon、11-23 Mon、11-25 Wed、
11-28 Sat、11-21 Sat、11-16 Mon、11-18 Wed、12-11 Fri、2027-01-03 Sun、
12-14 Mon、11-06 Fri、12-01 Tue——文中全部「星期 + 月日」写法与日历一致，
包括圣诞节周五、学校返校 1 月 4 日周一、苏格兰 1 月 5–6 日周二/周三、
北爱假期 12 月 21 日周一至 1 月 1 日周五、飞镖决赛 2027 年 1 月 3 日周日。

## 7. 事实新鲜核实（2026-12-02 公开来源重查，未沿用旧报告结论）

- **Ofgem 限价**：2027 年 1 月 1 日–3 月 31 日 +26%，£1,723 → £2,166
  （+£443），2026 年 11 月 25 日公布；443/1723 = 25.7% ≈ 26%。✓
- **SPOTY**：2026 年 12 月 13 日周日 17:45 GMT，Salford，BBC One +
  iPlayer；9 奖中 5 项公众投票；短名单 12 月 7 日周一；新增 BBC 年度男足
  奖，五人 Bellingham/Kane/Mbappé/Rodri/Yamal，投票 11 月 27 日周五 9 a.m.
  截止；Kane 获 2026 金球奖。✓（短名单与冠军均未出，T1 仍为待填数。）
- **I'm a Celebrity 决赛（T3）**：本轮联网复核多源——电视节目表一致显示
  决赛为 12 月 7 日周一 21:00 ITV1（tvradar、The Tab、Memorable TV）；
  The Tab（11 月 23 日）称 ITV 尚未官方确认，Liverpool Echo 系（约 12 月
  1 日）称已确认。官方口径仍有歧义，**T3 仍记待填数、不作定稿结论**；
  本版措辞（"listings say … but ITV has not confirmed the date"）与现状
  相符，无须改动。胜者未知。✓
- **Strictly**：半决赛 2026 年 12 月 12 日周六 18:30，每对两支新舞，
  结果 12 月 13 日周日；音乐剧周 12 月 5 日周六、结果 12 月 6 日周日；
  半决赛名单未出，T2 仍为待填数。✓
- **Matchweek 15**：2026 年 12 月 12–14 日，未赛，T4 仍为待填数。✓
- **西班牙大选**：本版目标语为英语，全文通读无西班牙大选内容（仅一处
  "una elección" 为 vote 的西语释义），任务所指的"只认官方最终结果"
  规则不适用。✓
- **其余事实**（据 core KIT 来源逐项对过原文，均与 core 一致，本轮未发现
  反证）：Nations 决赛法国 40–34 南非（11 月 29 日周日，Twickenham，
  85 分钟 Attissogbe 制胜 try——core round 4/6 已按 BBC/Reuters/AP 证据
  裁定 85 分钟，本版一致）；WWC 2035（11 月 23 日周一 FIFA 确认，48 队，
  评分 4.3/5，19–22 场馆 16 城）；飞镖世锦赛 12 月 11 日周五开赛、128
  人、£5m 奖金、冠军 £1m、Littler 7–3（2025）/ 7–1（2026）；圣诞 No.1
  计票周 12 月 18 日周五至 12 月 24 日周四 23:59、12 月 25 日周五 BBC
  Radio 1 13:00–15:00 揭晓；Bake Off Moyin（22 岁、Loughton、系列 17、
  决赛 11 月 24 日周二）；影院 Wicked £7.7m 第二周末/累计 £32.1m、
  Zootropolis 2 £6m/618 影院（较首部 £3.6m 高 67%）、全球 $497.2m 三日；
  新课纲 11 月 30 日周一公布、Year 8 阅读检查、80% 目标（2026 年 75%；
  非弱势 81% vs 弱势 63%）、2029 年新职业 GCSE；列车新时刻表 12 月 13
  日周日（700,000 座/周、Southeastern +1,100 班、Northern 约 70 班、
  Chiltern 约 60,000 座/周）；Royal Mail 截邮日 12 月 18 日周五二等 /
  12 月 21 日周一一等 / 12 月 23 日周三特快、12 月 25–28 日无收派；
  £100 Household Energy Payment（英格兰 A–D 档，约 2,000 万户，£2.6bn
  成本；A–D 档中位户实际冬季涨幅 £274）；练习账单算术：£80+£63=£143/月
  → £1,716/年，26% 涨 £37/月 → £180/月，全对。
- 红线：无国际政治；英文版无美国新闻（仅 Zootropolis 全球票房与 2031
  WWC 一行上下文）；目标国国内政治（SPOTY/能源/课纲）均在允许范围。

## 8. 西语讲解层

- `.text.md` 中 `Note:` 残留 0；`Nota` 6 处全为西语（P1 vote/shortlist；
  P3 五句；P4 短句；P5 treble 20；P6 bill/price cap ×2）。SVG 17 个
  `Nota` 文本节点均为西语（换行切分所致）。
- 家具全西语：kicker「SEMANARIO INGLÉS · VOL.7 · SPOTY · STRICTLY ·
  THE JUNGLE」；页脚「TEXTO EN INGLÉS　EXPLICACIONES EN ESPAÑOL」；
  「Página N de 8」；栏目指令（Lee / Completa / Reescribe / Relacionar
  las palabras / Rellena / Corrige / Opciones / Respuestas en la página
  8）；西语数字格式（1.100 servicios、7,7 millones、2.166 libras、497,2
  millones）。
- TODO/FIXME = 0。跨页引用一致：P1「Page 5 has the dancers/darts」、
  P2「Page 5 has the darts, page 1 has the votes」、P4「(p. 4)」、IN THIS
  ISSUE 页码、P7 Readers' Corner 承诺（VOL.6 承诺 VOL.7 起登真实来信；
  无来信到达，承诺顺延至 VOL.8）与 NEXT WEEK VOL.8。P2 AND YOU? 与 P7
  NEXT WEEK 均指向 VOL.8。
- 唯一与 core 不同的英语正文改动：P1 词框「Shortlist.」前缀（「Shortlist.
  A shortlist is short: only the final names are on it.」），与 fr/it 版
  同款惯例，语法无误，非问题。
- 「·」（U+00B7）每页计数与 core 逐页相同（P1 13 / P2 11 / P3 15 /
  P4 14 / P5 14 / P6 30 / P7 0 / P8 185），为继承家具，非新增缺陷。

## 9. 8 张卡逐页目检（`cards/p1-front.png` … `cards/p8-test.png`，1950×2700）

P1–P8 全部看过，无溢出、无重叠、无页脚侵入。P1 SEARCHES 脚注已在框内
（§2）；P8 答案区末行距页脚横线留白充足；P7 金句页码归属（P1/P2/P3/P4/
P5/P6/P3）与正文一致；P3–P6 图片说明与正文对应；每页页脚「Página N de
8」与「SEMANARIO INGLÉS VOL.7」齐全。P2 Q17、P4 Q62 空白独占一行属
core 已知排版形态。

## 10. 源码—产物一致性（"修了未渲染"脱节检查）

- mtime：全部 `content*.py` 早于 SVG（最晚 `content12.py` 2026-12-02
  01:56 UTC，fix1 改动）< SVG 04:16 < print PDF 04:18 < web PDF 04:20 <
  `.text.md` 04:20。**无源码新于产物的脱节。**
- freeze baseline 8/8 逐字节一致亦证明 core 源码与 shipped SVG 一致。

## 11. 已知不阻定稿项（注明，不列为问题）

1. **TO-FILL T1–T4（4/4 在位，填数轮事项）**：T1（P1 短名单/优胜者）、
   T2（P5 半决赛名单）、T3（P1 丛林决赛日期/优胜者）、T4（P4 Matchweek
   15 赛果），SVG 与 `.text.md` 中各 1 处，措辞与 core 一致，印前填数。
   填数后须重渲染 + 重新做一轮全量校对（SOP §8 循环规则，本轮结论不
   延续到重渲染后的版本）。
2. **P1 spill +10.40px（core-en 继承）**：spill_sweep 唯一 SPILL，IN
   BRIEF 末行「Palace. (p. 5)」BELOW +10.40px（框底 y=2290.0，行
   y=2300.4）。卡面确认：该行贴框底边线、字迹完整可读，仅 10.4px 越过
   奶油框底边，非新增；修复属 core（`core-en/content12.py:131`，框高
   416 → ~444）+ 重渲染。
3. **Q126 双正确答案（core-en 继承，填数轮修题干）**：P8 Q126「The energy
   bill rises by… A. 26% · B. £443 · C. £100」中 A 与 B 均真，印出键为 B。
4. **Q149 软歧义（core 观察）**：对话题 Q149「See you (149)__!」键为
   tomorrow；soon 在语境中亦可接受，属 core 已有观察，不改。
5. **「Shortlist.」前缀**：见 §8，fr/it 同款惯例，非问题。
6. **P8-keys flow 坐标**：KIT 注 P8-keys flow 2571/2560（超 flow 底
   11px），但渲染显示答案区与页脚横线间留白充足（§9），无实际影响。

## 12. 工作目录与复现

- 本轮 scratch：
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-es-round3/`
  （门禁日志与 JSON 在 `gates/`）。
- 本轮未改版文件、未渲染、未 commit、未 push、未发 Discord。
- 下一步：修正 §1 的 KIT 数值（文档改动，不须重渲染）→ 填数轮填 T1–T4
  后重渲染 → 按 SOP §8 循环规则对重渲染版从头再做一轮全量校对。
