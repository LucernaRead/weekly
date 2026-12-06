# 校对报告 — 2026-w50-en-pt（第 1 轮）

**校对员：** 独立第 1 轮校对（fan-out 成品核对）
**日期：** 2026-12-01
**对象：** `2026-w50-en-pt`（目标语英语，读者母语葡萄牙语），VOL.7，8 页，150 题
**依据：** SOP §8 全量校对；本地 SOP commit 1462daca（git fetch 失败、隧道断，以本地版为准）

## 结论：未定稿

**未定稿，原因有二：**

1. **TO-FILL 占位 4/4 仍在**（T1–T4，结果 2026-12-06/07/12–14 才产生，属已知未填数，非内容缺陷）：
   - T1（P1 SPOTY 短名单）：短名单 12-07 公布、冠军 12-13 公布，待填。
   - T2（P6 Strictly）：Musicals Week 12-06 结束，半决赛名单待填。
   - T3（P1 I'm a Celebrity）：决赛日期与冠军待填（ITV 未确认决赛日）。
   - T4（P6 英超）：Matchweek 15（12-12–14）赛果待填。
   - `.text.md` 与 PDF 文字层中各 4 处，一致。
2. **内容缺陷 1 项（F1，core-en 继承，须在 core 修 + fan-out）：** P8 Q126 双正确答案。

除 F1 外，本轮未发现其他内容缺陷。机械门禁全部通过（见下）。

---

## 问题清单

### F1 — P8 Q126：两个选项都正确（内容缺陷，core-en 继承）

- **位置：** P8，Q126（Answers 区亦然）。
- **题干：** "The energy bill rises by... A. 26% · B. £443 · C. £100"，答案键为 B。
- **问题：** A（26%）与 B（£443）均为事实正确。正文（P6）写明 "rises by 26% — from £1,723 a year to £2,166 a year. That is £443 more"；Ofgem 2026-11-25 公告亦同时确认两数（cap £1,723 → £2,166，+26%，+£443）。学习者选 A 会被判错。
- **核实：** core-en `.text.md` 同题同键同缺陷；core 1–6 轮校对报告中无 Q126 记录（grep 无命中）；已在印刷版 P8 卡片上目视确认。P6 Q83 同题干但选项为 £100 / £443 / £274，唯一正确，不受影响。
- **建议修法（core 修 + fan-out）：** 题干加限定，如 "rises by how much money"（或 "by how many pounds"），或删去 26% 选项。

### 已知非缺陷（本版继承，不列入问题）

- **Spill 1：** P1 IN BRIEF "Palace. (p. 5)" +10.4px 超出框底。spill_sweep 独立重跑确认（34 框、152 候选、仅此 1 处 SPILL）。core-en 继承，属填数轮项；P1 卡片目视确认仅为视觉微瑕、可读、无重叠。

---

## 观察（非缺陷，不阻塞）

- **O1 — P8 G 对话 Q146：** 答案 "Monday" 被下一行 "— Monday, December 21." 回显。core 对话设计软冗余；学习者仍须先自行产出该词，不判为缺陷。
- **O2 — P5 "more than 5,000 fans in every session"：** PDC 口径为 36 场共约 180,000 人次（场均 5,000）。无法证伪，不判为缺陷。
- **O3 — 已确认的 core 既有写法（与 W49 一致，原样继承）：** P8 Q149 "tomorrow"/"soon" 软歧义；Q62/Q133 空格折行；P2 "B WILL" 桥接断行；P3–P7 下栏留白；P4 "France take" 标题现在时。

---

## 核实记录

### 1. 成品 SHA（与 KIT 一致）

| 成品 | SHA-256 | 大小 | 页数 |
|---|---|---|---|
| print `The-Lucerna-VOL7-en-pt.pdf` | `f69020ccff705d3d81e8fd8386f90b7cc04bd2fb0b6928eb97b6d5250bf24822` | 16,982,261 B | 8 |
| web `The-Lucerna-VOL7-en-pt.web.pdf` | `930a3db74b9a2d1c1808633a61686d2dc2e27dfdd6858f365d53f58a4b806c62` | 1,751,328 B | 8 |
| `.text.md` | `3bff05ef1c5ca8ca370400428c6422e29a632df7d3d03b8fd8a968447c6312f8` | 54,078 B | — |

`ABSTRACT.txt`（葡语单行，324 B，无 ASCII 双引号，真实话题，A2–B2，150 题，答案 p.8）核实无误。

### 2. 机械门禁（独立重跑，日志见 `hidden_files/w50/scratch-en-pt-round1/`）

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline`（core-en 自复现） | **8/8 SVG 逐字节一致**，exit 0；已发 core SVG 未变 |
| `freeze.py diff`（core vs 本版） | 新增 CJK 9（全为 U+3000）、新增拉丁串 268，与 KIT 一致 |
| `tools/p8.py compare`（core vs 本版 P8） | **EXTRA_ONLY**；missing=[]，extra=[95]，keydiff=[150]，与 KIT 一致（Q95 注释为印刷缩短；Q150 答案键已翻译） |
| `tools/occlusion_audit.py` | 自测通过（6 类植入全触发、干净对照静默）；**0 flags**；core 0 flags；NEW vs core 0 |
| `tools/boxtitle_check.py` | 20 标题、191 正文行；**0 DEFECT、0 OBSERVE、0 边缘** |
| `tools/spill_sweep.py` | 34 框、152 候选；**1 SPILL**（即上述已知 P1 项）；151 OBSERVE；exit 1 为工具的"发现 spill"码，非运行失败 |

### 3. 文字层对照（`.text.md` vs PDF 文字层）

- print 与 web 的 `pdftotext` 输出**逐字节一致**（各 48,538 B，8 页）。
- TO-FILL 标记两边各 4 处；Answers 区恰 150 条、1–150 连续；样例文本 97 词（字母数字 token；原始切分计 99，因两个独立 em-dash 计为 token，非缺陷）；题干对账 150（116 条 `EXERCISE:` + 40 条 `MATCH:` = 20 道匹配题 + 8 条完形选项行 + 5 处对话填空 + 1 道写作题）。
- 金句 8/8 在 PDF 中逐字出现，各 ×2（No.7 ×3：正文 + P7 + 样例文本）。早期脚本两次计 1 为 pdftotext 栏位交错假象，已用片段搜索解决。
- 每页题数对账：P1 10 / P2 17 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 39 = 150。全部匹配集、MCQ 选项、完形选项、drill 答案、error-clinic 订正、P8 答案 1–150 均逐题干核对无误（除 F1）。

### 4. 逐页目视（8 张卡片，1950×2700 PNG）

P1–P8 全部干净：无溢出、无重叠、无页脚侵入、无截断（除已知项）。备注：P2 SAY IT 条带 "=..." 行位于奶油框下沿（spill sweep 的 OBSERVE，属条带设计，可读）；P3 Q42 / P4 Q62 / P8 Q133 空格折至自成一行（已知 core 观察，与 W49 相同）；P7 drills 词表跨栏断行属正常流式排版；P7/P8 页脚 "Página N de 8" 正确；P8 答案区密集但 11.25pt 可读（与 KIT 一致）。

### 5. 日期星期（全部以 `date -d` 核实，Europe/London）

2026-11-06 Fri、11-21 Sat、11-23 Mon、11-24 Tue、11-25 Wed、11-27 Fri、11-28 Sat、11-29 Sun、11-30 Mon、12-01 Tue、12-05 Sat、12-06 Sun、12-07 Mon、12-11 Fri、12-12 Sat、12-13 Sun、12-14 Mon、12-18 Fri、12-19 Sat、12-21 Mon、12-24 Thu、12-25 Fri、2027-01-01 Fri、01-03 Sun、01-04 Mon、01-05 Tue、01-06 Wed。刊内所有星期表述均正确。

### 6. 事实核实（2026-12-01 公开来源新鲜核实，全部正确）

- **SPOTY：** 2026-12-13 周日 17:45 GMT，Salford（MediaCity/dock10），BBC One + iPlayer；短名单 2026-12-07 周一公布；9 奖中 5 项公众投票；新增 BBC 年度男足球员奖，5 名候选 Bellingham / Kane / Mbappé / Rodri / Yamal；投票 2026-11-27 周五 9am 截止；Kane 获 2026 金球奖（25 年来首位英格兰人）。
- **SPOTY 候选人：** Amy Hunt 欧锦赛 4 金（2026-08-10–16 伯明翰：100m、200m、4x100m、混合 4x100m，欧洲纪录 39.97，单届欧锦赛 4 金第一人）；Josh Kerr 一英里世界纪录 3:42.66（2026-07-18 伦敦钻石联赛，破 El Guerrouj 1999 年 3:43.13）；Matt Weston 冬奥双金（米兰-科尔蒂纳 2026：男子钢架雪车 + 与 Tabitha Stoecker 的混合团体，首位单届冬奥两金的钢架雪车选手）；Rory McIlroy 大师赛两连冠（2026-04-12/13，史上第 4 位背靠背夺冠者）；Littler 卫冕飞镖冠军（2026 决赛 7–1 胜 Gian van Veen，第二冠）。
- **Nations Championship 决赛：** 法国 40–34 南非，2026-11-29 周日，Twickenham（Allianz Stadium），Attissogbe 第 85 分钟制胜达阵（多源：RugbyPass、Reuters、TSN/AP），半场 20–3，双方各 4 个达阵，观众 64,017，法国升世界第一；制胜达阵源自第 83 分钟无争抢 scrum。决赛周末六场比分全对：周五 11-27 意大利 23–21 斐济、爱尔兰 38–14 澳大利亚；周六 11-28 威尔士 40–10 日本、英格兰 8–26 新西兰；周日 11-29 阿根廷 34–26 苏格兰。
- **Ofgem：** 2026-11-25 周三公布，cap +26%，2027-01-01 至 2027-03-31，典型 Direct Debit 双燃料 £1,723 → £2,166/年（+£443）。"自 2023 年春季以来最高季度 cap"表述正确。
- **£100 家庭能源补贴：** 英格兰 council tax A–D 段约 2,000 万户，£2.6bn，2027 年 1 月起经地方议会发放；Nesta：A–D 段家庭今冬实际账单中位数涨 £274（E 段以上 £455，无补贴），扣 £100 后仍差 £174。
- **Poundland：** 2026-11-25 周三进入破产管理，AlixPartners 联合管理人 Clare Kennedy、Daniel Imison、Kevin Wall；约 600 家英爱门店；10,000–11,000 岗位受险（刊内 "more than 10,000" 安全）；门店照常营业；所有者 Gordon Brothers。
- **Strictly：** S24E23 半决赛 2026-12-12 周六 18:30 BBC One；主持 Emma Willis、Josh Widdicombe、Johannes Radebe；每对两支全新编舞；Musicals Week 2026-12-05 周六、结果 12-06 周日；决赛 2026-12-19 周六；新职业舞者 Maddie Ingoldsby 为五位新人之一。黑池 2026-11-21：Cach Mercer & Maddie Ingoldsby Jive "Mambo No. 5" 39/40，与 Tabby Stoecker & Mark Karmalita（Charleston）、John Nellis & Katya Jones（维也纳华尔兹）三方并列榜首；Lacey Turner 为博彩热门（刊内未写赔率数字，无需核赔率）。
- **2035 女足世界杯：** 2026-11-23 周一确认，FIFA 特别大会，唯一有效申办，一致通过，"All Together"，48 队、104 场，19 座拟建球场（英格兰 14、苏格兰 2、威尔士 2、北爱 1）+ 3 座可能 = 22 座、16 座城市，FIFA 评估 4.3/5，英国自 1966 年以来首办世界杯；2031 年主办国美国/墨西哥/哥斯达黎加/牙买加。刊内 "19 to 22 stadiums in 16 cities" 准确。
- **圣诞冠军单曲：** 第 75 届；计票周 2026-12-18 周五至 12-24 周四 23:59；2026-12-25 周五圣诞节当天 BBC Radio 1 Official Chart 13:00–15:00 揭晓（自 2020 年以来首次圣诞当天揭晓）。Rodrigo "take me home (4 christmas)" 2026-11-06 周五 Interscope 发行，首周 No.8，个人第 13 首 UK Top 10；竞争者含 Elton John & CMAT、Sam Fender（John Lewis "Gloria and Pickles" 广告曲）、Jamie Miller、Hawkstone Farmers Choir；Wham! "Last Christmas" 2023、2024 两连冠，Kylie Minogue "XMAS" 获 2025 年冠军；Hawkstone Farmers Choir 为 2026 年 Britain's Got Talent 冠军；James Blunt 圣诞单曲 2026-11-27 发行。
- **影院：** 英爱周末 2026-11-28–30：Wicked: For Good 第一 £7.7m（第二周末，累计 £32.1m）；Zootropolis 2 第二 £6m（618 家影院，较首部 2016 年 £3.6m 首周 +67%）；全球 3 天 $497.2m（5 天 $556.4m），动画片史上最大全球开画；英国 2026-11-28 周六上映，美国 11-26 周三。首部 Zootropolis（2016）全球 $1.024bn，获奥斯卡最佳动画长片。
- **Bake Off：** Moyin Odeniran，22 岁，Loughton, Essex，获第 17 季冠军，决赛 2026-11-24 周二 Channel 4，胜 Tom Whittaker 与 Mo Mahir；决赛：柑橘庆典蛋糕、九个焦糖布丁甜甜圈、致敬英国标志性风景的 showstopper；伦敦国王学院政治经济专业学生，拍摄期间获一等学位。
- **飞镖：** 2027 PDC 世锦赛 2026-12-11 周五至 2027-01-03 周日，Alexandra Palace Great Hall（19 年来首次，之前在 West Hall），128 人，£5m 奖金池、冠军 £1m；抽签 2026-11-30 周一；平安夜、圣诞节、节礼日、除夕夜无比赛。
- **Royal Mail：** 2nd Class 2026-12-18 周五；Tracked 48 12-19 周六；1st Class + Tracked 24 12-21 周一；Special Delivery Guaranteed 12-23 周三。2026-12-25–28 无收寄正确（12-28 为节礼日补休银行假日）。
- **铁路：** DfT 2026-11-30 公布，新时刻表 2026-12-13 周日，公营运营商每周 2,000+ 班次、70 万+ 座位；Southeastern +1,100/周；Northern 约 70/周多为周日（+16,000 座，曼彻斯特–利物浦–谢菲尔德，RMT 协议后）；Chiltern 约 60,000 座/周（工作日 25 班新增，伦敦–西米德兰兹每小时两班）；Transport for Wales 直通西威尔士–布里斯托；时刻表每年改两次（5 月、12 月）。
- **课程改革：** 2026-11-30 周一公布（教育大臣 Lucy Powell），十余年来首次大改；小学每日阅读乐趣时间、中学定期阅读时间；新增法定 Year 8 阅读检查；目标 2035 年前阅读劣势差距减半、达标率 ≥80%（2026 年为 75%）；小学起必修公民课、数字/媒体/金融素养；小学末口语评估（"disagree agreeably"）；新职业 GCSE（含机器人、AI、农业）2029 年起；National Year of Reading（2026 年 1 月启动）转为永久 National Reading Movement（+£650,000）；阅读乐趣 2026 年五年来首次上升。
- **学校假期：** 英格兰/威尔士多数 2026-12-18 周五放假、2027-01-04 周一返校；北爱圣诞假 2026-12-21 周一至 2027-01-01 周五；苏格兰 2027-01-05 周二（格拉斯哥/阿伯丁）或 01-06 周三（爱丁堡）返校；各地日期因议会/信托而异（刊内已注明）。
- **I'm a Celebrity 第 26 季：** ITV1 每晚 21:00，2026-11-16 周一开播；11 人入营，Leigh Francis 第 3 集（11-18 周三）加入（共 12 人；AJ Odudu 回归）；首次淘汰 2026-11-30 周一（Leomie Anderson）；节目表指向决赛 2026-12-07 周一 21:00 ITV1（21:00–22:40），ITV 未确认；热门 Wayne Rooney；Chloe Burrows 赔率因来源/日期而异；首位轮椅使用者 Ade Adepitan。
- **英超 Matchweek 15：** 周六 12-12 Fulham–Brentford、Ipswich–Newcastle、Liverpool–Leeds 15:00，Man City–Chelsea 17:30；周日 12-13 Arsenal–Bournemouth、Brighton–Everton、Sunderland–Forest 14:00，Coventry–Villa 16:30，Palace–Man Utd 19:00；周一 12-14 Hull–Spurs 20:00（三源一致）。
- **天气：** Met Office 展望与刊内一致：12 月初温和、多雨、多风，气温高于均值数度，西部大雨；雪仅限苏格兰最高山区；周中高压带来夜间霜冻与雾；白圣诞定义为圣诞节当天见到一片雪花飘落（Met Office 官方定义）。

### 7. 已核查并排除的疑点（非问题）

- P2 SAY IT 条带 "= not later than Friday" / "= inside it" / "say it from December 1" 保留英文：与 core-en 及 en-es / en-fr fan-out 一致，属既定跨版惯例（条带注释视为 core 英语教学内容，仅条带标题翻译）。已跨版 grep 核实。
- Kicker "·" 分隔符（"SEMANÁRIO INGLÊS · VOL.7 · ..."）：与 core-en 家具一致；SOP §1.1 的禁 "·" 规则针对章节标题/页脚/页行，不针对 kicker 标签行或 MCQ 选项分隔符。
- P1 SEARCHES 说明缩短、P8 Q59/Q105 注释缩短：均按 KIT 执行，已在印刷版核实。

---

## 待办（供填数轮 / core 修）

1. 填 T1–T4（结果产生后）。
2. 修 F1（core-en Q126 题干加限定 + fan-out 同步）。
3. 跟进已知 spill（P1 "Palace. (p. 5)" +10.4px，填数轮项）。
