# 校对记录 Round 1 — 2026-w50-en-es（目标语英语 × 读者西班牙语）

**未定稿：1 个问题**

校对员：独立全量校对 round1（2026-12-01）。校对对象 SHA 逐字核对无误（见下）。
本轮发现 1 个新问题（P1 SEARCHES 脚注西语行溢出奶油框右缘 +5.5px，boxtitle_check
判 DEFECT，相对核心为回归）。其余全量检查零问题。已知裁决（TO-FILL T1–T4、
P1 IN BRIEF spill、Q126 双正确答案）按任务要求不重议、不计入。

## 1. 校对对象核对（SHA 逐字核对，全部相符）

| 产物 | SHA-256 前 8 位 | 大小 | 核对 |
|---|---|---|---|
| 印刷 PDF `The-Lucerna-VOL7-en-es.pdf` | `c629fb44` | 16,980,157 B，8 页 | ✓ 相符 |
| 网页 PDF `The-Lucerna-VOL7-en-es.web.pdf` | `e39ab792` | 1,749,272 B（< 7 MB），8 页 | ✓ 相符 |
| `.text.md` `2026-w50-en-es.text.md` | `83f57702` | 54,456 B，1,333 行 | ✓ 相符 |
| 核心对照 `core-en/` 印刷 PDF | `d7ae494e` | 16,972,595 B | ✓ 与 KIT 一致 |
| 核心对照 `core-en/` 网页 PDF | `70fe3ccc` | 1,741,679 B | ✓ 与 KIT 一致 |
| 核心对照 `core-en/` text | `e253ba97` | 53,052 B | ✓ 与 KIT 一致 |
| ABSTRACT.txt | `697fd747` | 338 B，西班牙语单行，无 ASCII 双引号 | ✓ 与 KIT 一致 |

## 2. 问题清单（1 个）

### 问题 1（唯一）：P1 SEARCHES 框脚注西语行溢出框右缘 +5.5px

- **位置**：P1 右栏 SEARCHES 框（奶油框 `x=1439.5, y=588, w=422.5, h=668`，
  右缘 x=1862.0）内最后一行脚注，SVG `p1-front.svg`，文字基线 y=1244，19pt：
  > “Interés relativo, no cifras exactas de búsqueda.”
- **证据**：
  - `tools/boxtitle_check.py`（独立重跑，exit=1）：`P1 [BODY] DEFECT over=+5.5px
    (right) core=-22.0 backup=None | regression vs core | 'Interés relativo, no
    cifras exactas de búsqueda.'`；全版 20 titles、191 body lines，仅此 1 DEFECT，
    0 OBSERVE、0 marginal。日志：`scratch-en-es-round1/gates/boxtitle-es.log`。
  - 相对核心为回归：核心同一行英文 “Relative interest, not exact search
    counts.” 墨迹右缘止于 x=1840.0（框内 −22.0px）；西语译文更长，墨迹右缘
    x=1867.5，越过框右缘 5.5px，落在框外新闻纸上（卡片放大裁图
    `scratch-en-es-round1/qc/p1-searches-footnote.png` 可见句末 “búsqueda.”
    贴在/越过框界）。
  - 成因：西语译文比英文原文长，单行未折行。不是核心继承问题，是本次
    fan-out 填文引入的回归。
- **应改法**：缩短该行西语（例如改为 “Interés relativo, no cifras exactas。”，
  或折成两行），使墨迹右缘回到框内（≤1862.0，留 ≥2px 余量）；改构建源码后
  整期重渲染，boxtitle_check 复跑至 0 DEFECT，再从头重做一轮全量校对。
  注意奶油色 `#f0eee5` 与新闻纸 `#fbfaf6` 对比极弱，肉眼不易察觉，以工具
  测量为准。

## 3. 机械门禁（全部独立重跑，日志在 `scratch-en-es-round1/gates/`）

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline`（核心自复现） | **8/8 SVG byte-identical**，核心 SVG 前后 hash 不变 |
| `freeze.py diff`（核心 vs 本版） | 新增 CJK 9 个，全为 U+3000 全角空格（§1.1 分隔符，无 CJK 正文）；新增拉丁串 272 个，全为西语讲解层；移除串 217 个逐条核过，全部是家具/英文注释/`Note:` 碎片/P8 英文答案简析，无一篇正文被删。`freeze-diff-es.json` |
| `p8.py extract`（P8 SVG） | noted set **75/150** |
| `p8.py compare`（vs 核心） | **EXTRA_ONLY**，missing=[]，extra=[95]（已裁定接受：本版印 Q95 简析，核心过滤掉），keydiff=[150]（Q150 开放题键译文，合理） |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全触发，clean 对照静默）；**0 flags**，核心 0 flags，NEW vs 核心 0 |
| `boxtitle_check.py` | **1 DEFECT**（即问题 1，P1 +5.5px），exit=1 |
| `spill_sweep.py` | 34 框、152 候选、**1 SPILL**、151 OBSERVE；唯一 SPILL 即已知裁决的 P1 “Palace. (p. 5)” BELOW +10.40px（见 §6），exit=1 系该已知项所致，无新增 |
| print/web 文字层 | 8/8 页，逐页 token 位置差 0、多重集差 0（888/959/1068/894/984/1115/982/1893）；pdftotext print = web = **48,664 B，逐字节一致** |
| P8 答案区字号 | 最小 **11.25pt**（SOP §1.1 目标值；135 spans，中位 11.25pt） |
| 构建日志 | `build-es-rerun.log`：0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE；TOTAL exercises: 150 |
| ABSTRACT.txt | SHA `697fd747…` 与 KIT 一致；cards 合计 9,406,490 B，与 KIT 一致 |

## 4. 150 题逐题重推（编号连续、答案键逐项核对）

- 答案附录 1–150 编号连续无缺重（脚本核验 last=150）；题型分布与核心一致：
  P1 10 / P2 17 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 39。
- MCQ 51 题（含图表读数 6 题）：逐题核对选项含正确答案键；Q83（P6 图表题，
  选项 £100/£443/£274，键 B）与 Q126（P8，选项 26%/£443/£100）是两道不同题，
  Q83 仅 B 真，Q126 的双真问题见 §6。
- 配对 20 题（P2/P3/P4/P5/P8 各 4 题）：映射逐项核对全对（24–27、38–41、
  56–59、74–77、141–144）。
- Cloze Q112–119：时态/人称逐项核对全对（112 Sunday；113 writes；114 starts；
  115 have；116 start；117 writes；118 change；119 watches）。
- 改写/填空 Q16–19、34–37、42–45、52–55、60–63、70–73、78–81、94–99、
  100–107、133–136：动词形式逐项核对全对（Q94 “rises”、Q95 “rise”、
  Q99 “rose”、Q104 “was”、Q105 “would”、Q106 “whether” 均与题干时态一致）。
- 改错 Q108–111：纠正句全对（is / will be announced / is / If I had）。
- 阅读 Q129–132、对话 Q145–149：145 Christmas（“arrive by Christmas? — Yes,
  by Monday”）、146 Monday、147 Friday（12 月 18 日确为星期五）、148 stamps、
  149 tomorrow；Q149 的 tomorrow/soon 软歧义见 §7 观察项（核心已记录，非问题）。
- 释义 Q137–140、写作 Q150：开放题，键为合理示范句；范文 97 词（80–100 词
  目标内；脚本初数 99 含 2 个 em dash token，扣除后为 97，与 KIT 一致）。
- 金句 8/8：逐字出自本期正文（P1/P2/P3/P4/P5/P6×2/P3），在正文+ P7 各出现
  2 次，第 7 句另现于 P8 范文，共 3 次；页码标注全对。

## 5. 日期星期核验（`date -d`，Europe/London，全部相符）

2026-12-07 Mon、12-13 Sun、12-12 Sat、12-06 Sun、12-18 Fri、12-21 Mon、
12-23 Wed、12-25 Fri、12-28 Mon、2027-01-04 Mon、01-05 Tue、01-06 Wed、
11-27 Fri、11-24 Tue、11-29 Sun、11-30 Mon、11-23 Mon、11-25 Wed、
11-28 Sat、11-21 Sat、11-16 Mon、11-18 Wed、12-11 Fri、2027-01-03 Sun、
12-14 Mon、11-06 Fri。文中全部 “Weekday, Month DD” 写法与日历一致，
包括：圣诞日星期五、学校复课 1 月 4 日星期一、苏格兰复课 1 月 5–6 日
星期二/三、北爱假期 12 月 21 日星期一至 1 月 1 日星期五。

## 6. 事实逐项新鲜核实（核心来源 + 本轮独立复核）

- **Ofgem 能源上限**：本轮联网复核 Ofgem 官方新闻稿——2027-01-01 至
  03-31 上限 +26%，典型户 £1,723 → £2,166/年（+£443），2026-11-25 公布；
  与本期 P6/Q82–83/Q94–95/Q126 全部数字一致。算术：2166−1723=443；
  443/1723=25.7%≈26%。
- **SPOTY**：本轮联网复核——2026-12-13 星期日 17:45 GMT、Salford、BBC One +
  iPlayer；9 奖中 5 项公众投票；短名单 12 月 7 日星期一公布；新设 BBC
  Men's Footballer of the Year 五人名单 Bellingham / Kane / Mbappé /
  Rodri / Yamal；投票 11 月 27 日星期五 9 a.m. 截止；Kane 获 2026 金球奖。
  与本期 P1 全部一致。
- **Poundland**：本轮联网复核多家报道——2026-11-25 星期三进入 administration，
  AlixPartners（Kennedy / Imison / Wall）接管，约 600 店、10,500–11,000
  岗位有险、门店暂营业。与本期 P6（“more than 10,000 jobs”）一致。
- **其余事实**（据核心 KIT 来源逐项对过原文，均与核心一致，无新增疑点）：
  Nations 决赛法国 40–34 南非（11 月 29 日星期日，Twickenham，85 分钟
  Attissogbe 制胜 try，半场 20–3；周末六场比分全对）；WWC 2035 英/北爱/
  苏/威联合主办（11 月 23 日星期一 FIFA 确认，48 队，19–22 场馆 16 城，
  评分 4.3/5，唯一申办、一致通过）；Strictly 半决赛 12 月 12 日星期六
  18:30、三位新主持、每对两支新舞、Blackpool 39/40 Jive “Mambo No. 5”；
  飞镖世锦赛 12 月 11 日星期五开赛、128 人、£5m 奖金、冠军 £1m、Littler
  7–3（2025）/ 7–1（2026）、抽签 11 月 30 日星期一；圣诞冠军单曲计票周
  12 月 18 日星期五至 12 月 24 日星期四 23:59、12 月 25 日星期五 BBC
  Radio 1 13:00–15:00 揭晓、Rodrigo 单曲首周第 8、其第 13 首 UK Top 10；
  Bake Off Moyin（22 岁、Loughton、系列 17、决赛 11 月 24 日星期二，
  击败 Tom Whittaker / Mo Mahir，三道考题全对）；影院 Wicked £7.7m
  第二周末/累计 £32.1m、Zootropolis 2 £6m/618 影院（较首部 £3.6m 高
  67%：6/3.6=1.667）、全球 $497.2m 三日；新课纲 11 月 30 日星期一公布、
  Year 8 阅读检查、80% 目标（2026 年 75%；非弱势 81% vs 弱势 63%）、
  2029 年新职业 GCSE；列车新时刻表 12 月 13 日星期日（700,000 座/周、
  Southeastern +1,100 班、Northern 约 70 班、Chiltern 约 60,000 座/周）；
  Royal Mail 截邮日 12 月 18 日星期五二等 / 12 月 21 日星期一一等 /
  12 月 23 日星期三特快、12 月 25–28 日无收派；£100 Household Energy
  Payment（英格兰 A–D 档，约 2,000 万户，£2.6bn 成本；A–D 档中位户实际
  冬季涨幅 £274）；练习账单算术：£80+£63=£143/月 → £1,716/年，
  26% 涨 £37/月 → £180/月，全对。
- 红线：无国际政治；英文版无美国新闻（仅 Zootropolis 全球票房与 2031
  WWC 一行上下文）；目标国国内政治（SPOTY/能源/课纲）均在允许范围。

## 7. 讲解层（西班牙语）与目标语正文冻结核对

- freeze diff 逐项核过：目标语正文（文章、标题、练习题面、选项、图表、
  金句）与核心逐字一致；唯一英文正文改动是 fan-out 通用惯例——P1
  “本周词”框句首加 “Shortlist.”（“Shortlist. A shortlist is short: …”，
  fr/it 版同款同行），语法无误，不计问题。
- 讲解层全母语：全部 `Nota:` 行为西班牙语（6 处），`Note:` 残留 0；
  全部题干说明、练习指示、答案简析均为西班牙语；西语数字格式正确
  （1.100 servicios、7,7 millones、2.166 libras、497,2 millones）；
  TODO/FIXME 0；“·” 页脚分隔符 0（§1.1 要求）。
- 家具西语化完整：刊别 “SEMANARIO INGLÉS · VOL.7”；页脚
  “TEXTO EN INGLÉS　EXPLICACIONES EN ESPAÑOL”；页码 “Página N de 8”；
  章节指示（Lee / Completa / Reescribe / Relacionar las palabras /
  Rellena / Corrige / Opciones / Respuestas en la página 8）全西语。
- 跨版引用核对：P1 “Page 5 has the dancers/darts”、P2 “Page 5 has the
  darts, page 1 has the votes”、P4 “(p. 4)”、IN THIS ISSUE 各版页码，
  全部与实际版面一致；P7 读者园地承诺与 VOL.6 衔接一致（无真实来信、
  编辑示例 + 明确披露，承诺顺延至 VOL.8）；P2 AND YOU?、P7 NEXT WEEK
  均指向 VOL.8。
- TO-FILL T1–T4 共 4 处标记齐全（P1 T1/T3、P4 T4、P5 T2），措辞与核心一致。

## 8. 8 张卡逐张目检（cards/ P1–P8，溢出/重叠/压页脚）

- **P1**：版面干净； masthead、头条、TO-FILL 两框、SEARCHES、IN THIS ISSUE、
  词框、IN BRIEF、LIGHTNING QUIZ、页脚均无重叠。除问题 1（脚注行越框界，
  肉眼仅见句末贴边）与已知 P1 spill（“Palace. (p. 5)” 在框外白纸上、
  页脚绿线上方，见 §6）外无异常。
- **P2**：干净。SAY IT 三框、THE CALENDAR、DID YOU KNOW、AND YOU?、练习
  A–D 均无溢出/重叠；Q17 空白折行属核心已知排版形态。
- **P3**：干净。COMING SOON、THE CAKE、FIVE SENTENCES、练习 A–D 均正常；
  页脚 “Página 3 de 8” 清晰。
- **P4**：干净。MATCHWEEK 15 框、WHY TWICKENHAM?、练习 A–D 均正常；
  Q62 空白独占一行属核心已知形态。
- **P5**：干净。SEMI-FINAL LIST（TO-FILL T2）、THE DARTS IN NUMBERS、
  THE TREBLE、练习 A–D 均正常。
- **P6**：干净。READ THE CHART、A PRACTICE BILL、THREE WINTER NUMBERS、
  A BILL IS A NUMBER、WHAT IS A PRICE CAP?、练习 A–C 均正常。
- **P7**：干净。WORDS/GRAMMAR 四栏、GOLDEN SENTENCES 8 句、DRILLS、
  ERROR CLINIC、TOOLBOX、READERS' CORNER、AN EXAMPLE LETTER、NEXT WEEK
  VOL.8 均正常；无重叠。
- **P8**：干净。A–H 八组、MODEL、ANSWERS 1–150（分 — PÁGINA 1–8 —）
  均完整；答案末行距页脚绿线有清晰空隙（KIT 所称 P8-keys 2571/2560
  的 11px 越流底为流坐标记录，渲染图上无压页脚，见
  `scratch-en-es-round1/qc/p8-bottom.png`）；页脚 “Página 8 de 8” 清晰。

## 9. 已知裁决（不重议、不计入问题）

- TO-FILL T1–T4（SPOTY 名单/冠军、Strictly 半决赛名单、丛林决赛日期/
  冠军、Matchweek 15 赛果）：填数轮处理，本版 4 处标记齐全。
- P1 spill：IN BRIEF 框末行 “Palace. (p. 5)” BELOW +10.40px（框底 y=2290，
  行基线 y=2300.4），核心起源缺陷，本轮 spill_sweep 与卡片目检均复现，
  与 fr/de/it 版一致；修复属核心（`core-en/content12.py:131`，框高
  416 → ~444）+ 重渲染，本版不改。
- Q126 双正确答案：P8 B 组 “The energy bill rises by... A. 26% · B. £443 ·
  C. £100”——Ofgem 上限 £1,723 → £2,166，+26% = +£443，A 与 B 同真；
  答案键 B 已印，属核心继承的已知项。

## 10. 观察项（已核实，不计为问题）

- Q149 “See you (149)___!”：tomorrow/soon 均可填，属核心 KIT 已记录的
  已知观察（与 W49 同类软歧义），非缺陷；键 tomorrow 在对话语境（周五
  寄件）下为最自然答案。
- “Shortlist.” 句首（§7）：fan-out 通用惯例，fr/it 版同款，语法无误。
- P8 答案区流坐标 2571/2560（§8）：渲染图实测末行与页脚绿线间空隙清晰，
  occlusion 0 flags，不构成压页脚。

## 11. 工作目录与复现

- 本轮 scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-es-round1/`
  （门禁日志与 JSON 在 `gates/`；目检裁图在 `qc/`：`p1-searches-footnote.png`、
  `p1-inbrief-bottom.png`、`p8-bottom.png`）。
- 本轮未改版文件、未渲染、未 commit、未 push、未发 Discord。
- 下一步：修复问题 1（缩短 P1 SEARCHES 脚注西语行）→ 整期重渲染 →
  boxtitle_check 复跑至 0 DEFECT → 从头再做一轮全量校对（SOP §8 循环规则）；
  P1 spill 与 TO-FILL 按核心/填数轮既定路径处理。
