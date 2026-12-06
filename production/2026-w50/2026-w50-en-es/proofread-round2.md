# 校对报告 round 2 — 2026-w50-en-es（目标英语 × 读者西班牙语，VOL.7）

**结论：定稿。**

本轮为 SOP §8.4 要求的修复后独立全量重校（round 1 唯一问题经 fix1 修复后，从头重做）。新发现问题：**0**。以下所列已知项与观察均不构成问题。

校对员：独立 round 2（与 round 1、fix1 不同人）。日期：2026-12-02。SOP：本地 `SOP.md`（commit 1462daca；git fetch 失败、隧道断，以本地版为准）。工作区：`hidden_files/w50/scratch-en-es-round2/`（门禁日志 `gates/`，卡面裁剪 `qc/`）。只读校对：除本报告外未改动任何版文件；未 import 本版 `content*.py`。

## 三产物（与 FIX1-LOG.md 逐字节核对一致）

| 产物 | SHA-256 | 大小 | 页数 |
|---|---|---|---|
| print `The-Lucerna-VOL7-en-es.pdf` | `0ca59dc76825897f72d7392eb94e5360d7595e2360f441ccf66abe2068a60196` | 16,980,151 B | 8 |
| web `The-Lucerna-VOL7-en-es.web.pdf` | `f79f91a628e9028f9d54c3d1145dfbb7c18d774d3f913c9e8c458e0d457e1302` | 1,749,261 B（< 7 MB） | 8 |
| `.text.md` `2026-w50-en-es.text.md` | `f02a6dd6c0f128b94f2678867937d3528ba07b08296812892ef5991da2a2d1b8` | 54,443 B | 1,333 行 |

core-en 未变（print `d7ae494e…` 16,972,595 B；web `70fe3ccc…` 1,741,679 B；text `e253ba97…` 53,052 B）。ABSTRACT.txt SHA `697fd747…`，338 B，西班牙语单行，无 ASCII 双引号。

## 1. fix1 四层核实（round 1 唯一问题：P1 SEARCHES 框脚注西语行溢出 +5.5px）

旧句 `Interés relativo, no cifras exactas de búsqueda.` → 新句 `Interés relativo, no cifras exactas.`（`content12.py:85`）。

| 层 | 新句 | 旧句 |
|---|---|---|
| 源码 `content12.py` | 1 | 0 |
| SVG `svg/p1-front.svg` | 1 | 0 |
| print 文字层 | 1 | 0 |
| web 文字层 | 1 | 0 |
| `.text.md:91` | 1 | 0 |

卡面：P1 卡放大裁剪（`qc/p1-searches.png`）确认新句完整落在奶油框内，右缘留白充足。修复确认。

## 2. 门禁（全部独立重跑）

| 门禁 | 结果 | 日志 |
|---|---|---|
| freeze baseline（core 自复现） | 8/8 SVG 逐字节一致，core 未变 | `gates/freeze-baseline.log` |
| freeze diff（core-en vs 本版 SVG） | 新增 CJK 9 个，均为 U+3000 全角空格（P1 +2，P2–P8 各 +1，§1.1 分隔符，无 CJK 正文）；新增拉丁串 272（P1 21 / P2 29 / P3 25 / P4 25 / P5 25 / P6 23 / P7 50 / P8 74），均为西语讲解层；删除 217（P1 19 / P2 22 / P3 17 / P4 18 / P5 18 / P6 18 / P7 36 / P8 69），逐项核对（`gates/removed-strings.txt`）全为家具 / 英语 `Note:` 碎片 / P8 英语答案注，被西语等价句替换，无正文删除；P1/P7/P8 新增串抽查（`gates/added-p178.txt`）均有对应西语等价句 | `gates/freeze-diff-es.json` / `.log` |
| p8 extract | noted 75/150 | `gates/p8-extract-es.log` |
| p8 compare | EXTRA_ONLY，missing=[]，extra=[95]（已裁定接受：本版印 Q95 注，core 过滤掉），keydiff=[150]（Q150 开放题键已译，合理） | `gates/p8-compare-es.json` |
| occlusion_audit | 0 flags；自测 6 类 planted 均触发、干净对照静默 | `gates/occlusion-es.json` |
| boxtitle_check | 20 标题，191 正文行，**0 DEFECT，0 OBSERVE，0 marginal**——round 1 唯一 DEFECT 已消除 | `gates/boxtitle-es.log` |
| spill_sweep | rc=1（预期），34 框，152 候选，**1 SPILL，151 OBSERVE**；唯一 SPILL 即已知 core 继承项（见 §7） | `gates/spill-es.log` |
| print/web 文字层对照（textdiff.py） | **TEXTDIFF-OK**：8/8 页，posdiff=0，msdiff=0；每页 token 886/959/1068/894/984/1115/982/1893（print/web 相同）；pdftotext 原始抽取 print = web = 103,782 B，SHA `8a5cfa41…` 逐字节一致；token 层抽取 print = web = 48,651 B 一致；web 1,749,261 B | `gates/textdiff-es.log` |
| P8 字号 | 答案区最小 11.25pt，中位 11.25pt，135 spans（SOP §1.1 目标） | 同上 |

## 3. 150 题逐题重推

- 答案附录恰好 150 条，编号连续 1–150（全文件 naive 计数 158 = 150 答案 + P8 填空题干 112–119，非错误）。
- 分布与 core 一致：P1 10 / P2 17 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 39。
- MCQ 键逐项对题干核对：Q7 D、Q8 C、Q9 C、Q10 A、Q20 B、Q21 A、Q22 C、Q23 B、Q28 D、Q29 A、Q30 D、Q31 C、Q32 D、Q33 C、Q46 B、Q47 A、Q48 D、Q49 C、Q50 A、Q51 D、Q64 A、Q65 D、Q66 B、Q67 C、Q68 A、Q69 D、Q82 D、Q83 B、Q84 C、Q85 D、Q86 A、Q87 D、Q88 A、Q89 B、Q90 C、Q91 B、Q92 B、Q93 A、Q120 C、Q121 B、Q122 C、Q123 B、Q124 A、Q125 B、Q127 D、Q128 A、Q129 B、Q130 C、Q131 C、Q132 B——全部正确。
- 配对题 5 组 × 4 逐字母核对：P2（24 c / 25 a / 26 b / 27 d）、P3（38 b / 39 d / 40 a / 41 c）、P4（56 b / 57 d / 58 c / 59 a）、P5（74 c / 75 b / 76 d / 77 a）、P8 F（141 c / 142 d / 143 b / 144 a）——全部正确。
- 填空 Q112–119：Sunday / writes / starts / have / start / writes / change / watches——全部正确（115 have、116 start 为复数主语）。
- 改写/填空 Q16–19、34–37、42–45、52–55、60–63、70–73、78–81、94–99、100–107、133–136 全部正确；纠错 Q108–111 正确；阅读 Q129–132、对话 Q145–149 正确；改述 Q137–140  model 答案合理；Q150 开放题带 model 文本。
- Q150 model 文本 97 词（naive 99 token 减 2 个独立 em-dash token），在 80–100 目标内，与 KIT 一致。
- 8 句金句全部在 SVG 中出现两次（正文 + P7；第 7 句另在 P8 model 中出现，共 3 次），逐字一致。

## 4. 日期星期（`date -d`，TZ Europe/London 全核）

2026-12-07 Mon、12-13 Sun、12-12 Sat、12-06 Sun、12-18 Fri、12-21 Mon、12-23 Wed、12-25 Fri、12-28 Mon、2027-01-04 Mon、01-05 Tue、01-06 Wed、11-27 Fri、11-24 Tue、11-29 Sun、11-30 Mon、11-23 Mon、11-25 Wed、11-28 Sat、11-21 Sat、11-16 Mon、11-18 Wed、12-11 Fri、2027-01-03 Sun、12-14 Mon、11-06 Fri、12-01 Tue——文中全部「星期 + 月日」写法与日历一致，包括圣诞节周五、学校返校 1 月 4 日周一、苏格兰 1 月 5–6 日周二/周三、北爱假期 12 月 21 日周一至 1 月 1 日周五。

## 5. 事实新鲜核实（2026-12-02 公开来源重查，未沿用旧报告结论）

- **Ofgem 限价**：2027 年 1 月 1 日–3 月 31 日 +26%，£1,723 → £2,166（+£443），2026 年 11 月 25 日公布；443/1723 = 25.7% ≈ 26%。✓
- **SPOTY**：2026 年 12 月 13 日周日 17:45 GMT，Salford，BBC One + iPlayer；9 奖中 5 项公众投票；短名单 12 月 7 日周一；新增 BBC 年度男足奖，五人 Bellingham/Kane/Mbappé/Rodri/Yamal，投票 11 月 27 日周五 9 a.m. 截止；Kane 获 2026 金球奖。✓
- **SPOTY 候选人**：McIlroy 2025 赢大师赛、2026 年 4 月 12 日卫冕（背靠背，史上第 4 人）；Kerr 一英里世界纪录 3:42.66（2026 年 7 月 18 日伦敦，11 月 9 日 ratified，破 El Guerrouj 1999 年 3:43.13）；Amy Hunt 欧锦赛（伯明翰）四金（100m、200m、4×100m、混合 4×100m，欧洲纪录 39.97）；Matt Weston 米兰-科尔蒂纳冬奥会钢架雪车金牌 + 混合团体金牌，首位单届冬奥两金的英国人。✓
- **Poundland**：2026 年 11 月 25 日周三进入破产管理，AlixPartners 联合管理人 Clare Kennedy / Daniel Imison / Kevin Wall；英爱约 600 店；约 11,000 岗位受影响（文中「more than 10,000」安全）；门店照常营业。✓
- **Nations Championship 决赛**：法国 40–34 南非，2026 年 11 月 29 日周日，Twickenham；半场 20–3；Attissogbe 第 85 分钟（80+5，85 分钟转化）制胜 try，源自无争 scrum；双方各四 try；法国升世界第一；2027 世界杯在澳大利亚。决赛周末六场比分全对：意大利 23–21 斐济、爱尔兰 38–14 澳大利亚（11 月 27 日周五）；威尔士 40–10 日本、英格兰 8–26 新西兰（11 月 28 日周六）；阿根廷 34–26 苏格兰、法国 40–34 南非（11 月 29 日周日）。✓
- **2035 女足世界杯**：FIFA 2026 年 11 月 23 日周一非常代表大会确认，鼓掌通过，唯一申办，「All Together」；48 队、104 场；申办评分 4.3/5；拟 19 座球场（英格兰 14、北爱 1、苏格兰 2、威尔士 2），另 3 座可能增至 22 座、16 城——文中「19 to 22 stadiums in 16 cities」与申办措辞完全一致；英国自 1966 年以来首办世界杯；文中点名的 Wembley/Emirates/Tottenham/Etihad/St James'/Old Trafford 均在名单上。✓
- **Strictly**：半决赛 2026 年 12 月 12 日周六 18:30，每对两支新舞，结果 12 月 13 日周日；主持 Emma Willis、Josh Widdicombe、Johannes Radebe；Blackpool 11 月 21 日周六，Tower Ballroom，三对并列榜首 39/40——Cach Mercer & Maddie Ingoldsby（Jive "Mambo No. 5"）、John Nellis & Katya Jones、Tabby Stoecker & Mark Karmalita；八对；Lacey Turner 博彩热门（Betfred 4/6，领先 Tabby Stoecker 11/4，截至 11 月 28 日）；音乐剧周 12 月 5 日周六，结果 12 月 6 日周日。✓
- **飞镖**：2027 PDC 世锦赛 2026 年 12 月 11 日–2027 年 1 月 3 日，Alexandra Palace Great Hall 首次使用（西厅 19 年后），128 人，£5m 奖金，冠军 £1m；Littler 卫冕冠军，2025 年 7–3 胜 van Gerwen、2026 年 7–1 胜 van Veen；抽签 11 月 30 日周一；Phil Taylor（2004–2006）之后第二位有望三连冠者；平安夜/圣诞节/节礼日/除夕无赛（标准赛程）。✓
- **圣诞 No.1**：第 75 届；计票周 12 月 18 日周五–12 月 24 日周四 23:59；结果圣诞节 12 月 25 日周五 BBC Radio 1 Official Chart 13–15 点公布，2020 年以来首次圣诞日揭晓（LadBaby）；Rodrigo "take me home (4 christmas)" 11 月 6 日周五发行，首周 No.8，第 13 首 UK Top 10，2026 年首支节日 Top 10；Elton John & CMAT "Step Into Christmas"；Sam Fender 翻唱 Stones "You Can't Always Get What You Want"（John Lewis 广告 "Gloria and Pickles"，11 月 3 日发布，Kristin Scott Thomas）；James Blunt "Another Year" 11 月 27 日发行；Jamie Miller 候选；Hawkstone Farmers Choir 赢得 2026 BGT（第 19 季，决赛 5 月 30 日，首个夺冠合唱团）；Wham! "Last Christmas" 2023、2024 年 No.1，博彩热门；Kylie Minogue "XMAS" 赢得 2025 年；Mariah Carey 候选。✓
- **Bake Off**：Moyin Odeniran，22 岁，Loughton, Essex，King's College London 政治经济学生，赢得第 17 季，决赛 2026 年 11 月 24 日周二，胜 Tom Whittaker 和 Mo Mahir；决赛三题：柑橘庆典蛋糕、九个 crème brûlée 甜甜圈、致敬英国标志性风景的 showstopper；拍摄期间学位获一等。✓
- **电影**：Screen Daily 表——Wicked: For Good 第二周末 11 月 28–30 日 £7.7m，累计 £32.1m；Zootropolis 2 £6m / 618 影院，较首部 2016 年 £3.6m 开画 +67%；全球三日 $497.2m，史上动画开画最大；Wicked 11 月 21 日开画。首部 Zootropolis（2016）全球 >$1bn + 奥斯卡最佳动画长片。✓
- **课程改革**：2026 年 11 月 30 日周一公布（DfE，教育大臣 Lucy Powell）；十余年来最大变革；小学每日阅读乐趣时间、中学定期阅读时间；新增法定 Year 8 阅读检查；目标 2035 年前阅读劣势差距减半；≥80% 达预期阅读标准（2026 年 75%；非弱势 81% vs 弱势 63%，18 点差距）；£650,000 National Year of Reading → 永久 National Reading Movement；阅读乐趣 2026 年五年来首次上升（NLT 调查 36.1% vs 2025 年 32.7%）；职业 GCSE 自 2029 年 9 月（机器人/AI/农业等 11 个指示领域）；公民课自小学必修，数字/媒体/金融素养，小学毕业口语（oracy）评估；「disagree agreeably」为 Oracy Education Commission 主席 Geoff Barton 原话。✓
- **列车时刻表**：新时刻表 2026 年 12 月 13 日周日；每周 700,000+ 额外座位、2,000+ 额外班次（DfT，11 月 30 日公布）；Southeastern 每周 1,100 班；Northern 每周约 70 班（多为周日），曼彻斯特/利物浦/谢菲尔德 +16,000 座；Chiltern 每周约 60,000 座（DfT 表 59,481），伦敦–西米德兰兹每小时两班；时刻表每年改两次（5 月/12 月）。✓
- **Royal Mail**：Second Class 末班 12 月 18 日周五；First Class + Tracked 24 为 12 月 21 日周一；Special Delivery Guaranteed 12 月 23 日周三；12 月 25 日至 28 日周一无收寄派送，12 月 29 日周二恢复正常（Royal Mail 官网服务更新页 + 二次来源一致）。✓
- **£100 家庭能源补贴**：一次性 £100，英格兰市政税 A–D 档约 2,000 万户，2027 年 1 月起经地方议会发放；£2.6bn 计划（财政大臣 John Healey，秋季预算）；A–D 档中位家庭实际冬季涨幅 £274（Nesta 分析）。✓
- **学校假期**：英格兰/威尔士多数地方议会 12 月 18 日周五放假、2027 年 1 月 4 日周一返校；苏格兰 1 月 5 日周二（格拉斯哥）或 1 月 6 日周三（爱丁堡）返校；北爱圣诞假期 12 月 21 日周一–1 月 1 日周五；文中自带「dates change from place to place」提示。✓
- **编辑红线**：无国际政治；英文版无美国新闻（仅 Zootropolis 全球票房 + 2031 世界杯一行背景）；目标国国内政治（SPOTY/能源/课程）允许。✓

## 6. 西语讲解层

- `.text.md` 中 `Note:` 残留 0；`Nota` 6 处全为西语（P1 vote/shortlist；P3 五句；P4 短句；P5 treble 20；P6 bill/price cap ×2）。SVG 17 个 `Nota` 文本节点均为西语（换行切分所致）。
- 家具全西语：kicker「SEMANARIO INGLÉS · VOL.7 · SPOTY · STRICTLY · THE JUNGLE」；页脚「TEXTO EN INGLÉS　EXPLICACIONES EN ESPAÑOL」；「Página N de 8」；栏目指令（Lee / Completa / Reescribe / Relacionar las palabras / Rellena / Corrige / Opciones / Respuestas en la página 8）；西语数字格式（1.100 servicios、7,7 millones、2.166 libras、497,2 millones）。
- TODO/FIXME = 0。跨页引用一致：P1「Page 5 has the dancers/darts」、P2「Page 5 has the darts, page 1 has the votes」、P4「(p. 4)」、IN THIS ISSUE 页码、P7 Readers' Corner 承诺（VOL.6 承诺 VOL.7 起登真实来信；无来信到达，承诺顺延至 VOL.8）与 NEXT WEEK VOL.8。P2 AND YOU? 与 P7 NEXT WEEK 均指向 VOL.8。
- 唯一与 core 不同的英语正文改动：P1 词框「Shortlist.」前缀（「Shortlist. A shortlist is short: only the final names are on it.」），与 fr/it 版同款惯例，语法无误，非问题。

## 7. `.text.md` 与 print/web 对照

- SVG 文本 vs `.text.md` 正文的 token 多重集对照：差异仅为导出格式——`.text.md` 独有 token 为标记（EXERCISE: ×116、MATCH: ×40、页标题等）；SVG 独有 token 为重复家具/等级芯片（·、A2/B1/B2 芯片、每组「Completa」/「Reescribir」标签、选项字母、页脚「SEMANARIO INGLÉS VOL.7」/「Página N de 8」）。
- 含西语的 SVG 文本节点 166 个：47 个未在 `.text.md` 中逐字出现，全部由 SVG 换行切分（例「Nota — a timetable = la lista de horarios」为换行碎片，完整句在 `.text.md` 中）或省略的家具页脚解释；每条 Nota 句内容均在 `.text.md` 中；P8 答案碎片均以单条 registry 行存在。`.text.md` 无内容缺失。
- `.text.md` 答案 registry 与 P8 印出答案一致（p8 compare 仅 extra=[95]、keydiff=[150]）。

## 8. 8 卡逐页目检（`cards/p1-front.png` … `cards/p8-test.png`，1950×2700）

P1–P8 全部看过，无溢出、无重叠、无页脚侵入。P1 SEARCHES 脚注已在框内（§1）；P8 答案区末行距页脚横线留白充足（`qc/p8-bottom.png`）；P7 金句页码归属（P1/P2/P3/P4/P5/P6/P3）与正文一致；P3–P6 图片说明与正文对应；每页页脚「Página N de 8」与「SEMANARIO INGLÉS VOL.7」齐全。

## 9. 已知不阻定稿项（注明，不列为问题）

1. **TO-FILL T1–T4（4/4 在位，填数轮事项）**：T1（P1 短名单/优胜者）、T2（P5 半决赛名单）、T3（P1 丛林决赛日期/优胜者）、T4（P4 Matchweek 15 赛果），均在 `.text.md` 中（T1 43–45 行、T3 51–53 行、T4 453–455 行、T2 561–563 行），措辞与 core 一致，印前填数。
2. **P1 spill +10.40px（core-en 继承）**：spill_sweep 唯一 SPILL，IN BRIEF 末行「Palace. (p. 5)」BELOW +10.40px（框底 y=2290.0，行 y=2300.4）。卡面放大裁剪（`qc/p1-inbrief.png`）确认：该行贴框底边线、字迹完整可读，仅 10.4px 越过奶油框底边，非新增。
3. **Q126 双正确答案（core-en 继承，填数轮修题干）**：P8 Q126「The energy bill rises by… A. 26% · B. £443 · C. £100」中 A 与 B 均真，印出键为 B。填数轮修题干时处理。

## 10. 观察（非问题）

- **Q149 软歧义（core 观察）**：对话题 Q149「See you (149)__!」键为 tomorrow；soon 在语境中亦可接受，属 core 已有观察，不改。
- **「Shortlist.」前缀**：见 §6，fr/it 同款惯例，非问题。
- **P8-keys flow 坐标**：KIT 注 P8-keys flow 2571/2560（超 flow 底 11px），但渲染显示答案区与页脚横线间留白充足（§8 裁剪），无实际影响。
- **「·」（U+00B7）**：core 与本版每页计数相同（P1 13 / P2 11 / P3 15 / P4 14 / P5 14 / P6 30 / P7 0 / P8 185），为继承家具（kicker/日历分隔），非新增缺陷；SOP §1.1 偏好全角空格作分隔符，但此处为 core 设计，round 1 亦未 flag。

## 问题清单

无新问题。round 1 唯一问题已由 fix1 修复并经四层核实（§1）。
