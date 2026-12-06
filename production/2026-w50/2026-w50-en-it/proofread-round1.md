# 校对报告 — 2026-w50-en-it（round1）

**结论：未定稿 — 2 个问题**

- 版：2026-w50-en-it（目标英语，读者意大利语），VOL.7，刊期 2026 年 12 月 7–13 日
- 校对方式：SOP §8 独立全量校对（怀疑视角，在渲染成品上核），只读校对，未改版文件
- SOP：本地 `/home/hatch/workspace/weekly-git/SOP.md`（commit 1462daca；git fetch 失败、隧道断，以本地 SOP 为准）
- 校对日期：2026-12-01/02

---

## 一、问题清单（2）

### 问题 1（阻塞 · 版式溢出）：P1 SEARCHES 图注两行溢出奶油色面板

- 位置：P1 右栏 SEARCHES OF THE WEEK 面板下方两行意大利语小字
- 源码：`content12.py:84-85`
  - L84：`"L'interesse di ricerca cambia durante la giornata."` 18.5pt，x=1461.5，y=1210
  - L85：`"Interesse relativo, non numeri esatti di ricerca."` 19pt，x=1461.5，y=1244
- 证据：
  - `boxtitle_check.py` 独立重跑：**2 DEFECT，rc=1**（工具读数 over=+10.5px / +5.5px）
  - 独立像素测量（Newsreader Regular 实测 + 渲染卡像素检查）：L84 行宽 422.5px，右缘 1884.0（墨迹最右 x=1881）；L85 行宽 406.3px，右缘 1867.8（墨迹最右 x=1872）；奶油面板右缘 1861/1862（像素核实 y=1000/1200/1230 处最后奶油色 x=1861）。L84 溢出约 20px，L85 溢出约 11px，伸进白色页边。裁剪图 `qc-p1-searches-caption.png`（scratch 目录）目视确认。
  - 相对核心版是回归：核心版同位置英文行收在面板内 22px（core −22.0px）。
- 修复方向：缩短 `content12.py:84-85` 两行意大利语文案（或缩小字号），改后重渲 P1，再全量重校。

### 问题 2（次要 · 事实措辞）：P3 “while he was filming” 时间表述不准

- 位置：P3 Bake Off 文章末段
- 源码：`content34.py:20`（f.para 内句）：“He earned a first in his degree while he was filming.”
- 证据：BBC 报道原文：“Despite his dissertation being due a month after filming wrapped, Odeniran achieved a first in his political economy degree at King's College London.”（另见 BBC Essex/Channel 4 通稿同款表述）毕业论文在拍摄结束一个月后才交，一等学位是在拍摄结束后才获得的，不是“拍摄期间”获得的。文中“while he was filming”在时间上不成立。
- 修复方向：改写为 “He went on to earn a first in his degree.” 或 “He balanced filming with his studies and went on to earn a first in his degree.”（THE CAKE 栏 “a first in his degree – and now a champion” 无时间表述，无需改。）

---

## 二、已知不阻定稿项（注明，不列为问题）

1. **TO-FILL T1–T4（4/4 在位）**：P1 T1（SPOTY 冠军）、T3（jungle 决赛日期与冠军）、P4 T4（Matchweek 15 赛果）、P5 T2（Strictly 半决赛名单）。填数轮事项。
2. **P1 spill +10.40px（core-en 继承）**：P1 IN BRIEF 奶油框（`content12.py:131`，框 1439.5,1874,422.5×416，底边 y=2290）末行 “Palace. (p. 5)” 在 y=2300.4，低于框底 10.40px。已核实与 core-en 及 en-de/es/fr 同框同文同坐标一致；裁剪图 `qc-p1-inbrief-spill.png` 目视确认该行落在奶油框下方的白纸上。`spill_sweep.py` 本轮唯一 SPILL 即此项。
3. **Q126 双正确答案（core-en 继承）**：P8 B Q126 “The energy bill rises by... A. 26% · B. £443 · C. £100”，键为 B，但 A（26%）同样正确。填数轮修题干。

---

## 三、门禁独立重跑（全部重跑确认）

| 门禁 | 结果 |
|---|---|
| `gates_post.py` | **ALL PASS**。run log HEAD=0 FLOW=0 BOXTITLE=0，total150=True；p8 extract 74/150；p8 compare **CLEAN，keydiff=[150]**（Q150 为开放写作题，key 已翻译，合法）；freeze repro **8/8 SVG 字节一致**；print/web 文字 8/8 页，posdiff=0，msdiff=0（各页 token 数 885/950/1062/894/981/1112/986/1868）；pdftotext print = web = **48,377 B，字节一致**；P8 答案区最小字号 **11.25pt**（中位 11.25pt，134 spans）；P8 level chips core = edition {A2:6, B1:12, B2:4}；§1.1 SVG 审计：off-palette {}，无金色，0 描边矩形，VOL.7 计数 11 = core 11，纸色 `#fbfaf6` 填充 8，footer `·` 0 |
| `freeze.py diff` core vs it | rc=0。删除字符串 222 个（每页 19/22/17/18/18/18/35/75），**无一长于 50 字符**——均为短家具/注释碎片被意大利语替换；新增 238 个，无一 >50 字符；新增 CJK 9 个，全部为 U+3000（SOP §1.1 分隔符，无 CJK 正文）。**无正文被删** |
| `occlusion_audit.py` | 自检 OK（6 类预埋全部触发），**0 flags**；core 0；NEW vs core 0 |
| `boxtitle_check.py` | **2 DEFECT，rc=1** → 见问题 1 |
| `spill_sweep.py` | **1 SPILL，152 OBSERVE**；唯一 SPILL 即已知 P1 +10.40px 项（见第二节） |
| P8 最小字号 | 11.25pt ✓ |

---

## 四、150 题逐题重推

- 全文读完 `2026-w50-en-it.text.md`（1,333 行）P1–P8 及 Answers 附录 1–150。
- 编号连续 1–150；每页题数 10/17/18/18/18/18/12/39，与 core 一致。
- 配对题逐字母按印刷 SVG 字母顺序核对（非仅 text.md 顺序）：
  - P2：a=place to sit, b=ice, c=list of train times, d=box → Q24 c, Q25 a, Q26 b, Q27 d ✓
  - P3：a=one play, b=list, c=biggest bake, d=one song → Q38 b, Q39 d, Q40 a, Q41 c ✓
  - P4：a=plan, b=five points, c=to be place, d=way restarts → Q56 b, Q57 d, Q58 c, Q59 a ✓
  - P5：a=trophy, b=three times, c=win again, d=last darts → Q74 c, Q75 b, Q76 d, Q77 a ✓
  - P8 F：a=five points, b=list of train times, c=last game, d=list of final names → Q141 c, Q142 d, Q143 b, Q144 a ✓
- P8 印刷答案附录 150/150 对 registry 核对无误：SVG 行解析直接命中 140 项；其余 10 项（11, 28, 44, 46, 64, 83/89, 105, 108, 109, 112）均为跨行拆分字符串，已逐一确认在印；3 处首 token 表观不符（95, 119, 149）为换行伪影，已确认 95. rise、119. watches、149. tomorrow 在印且键正确。注：印刷附录为紧凑版，省略 text.md registry 的 `[A2] Completa la frase —` 标签与长括号注释，故 token 多重集比对 text.md 不是正确检验；以 p8.py compare CLEAN 为准。
- Q116 “The darts ___ on December 11” 键 “start”：与本文复数用法一致（“the darts start”、“the darts never stop”）。Q81 “The public is voting” 单数集合名词可接受（core round6 O5）。
- Q145 对话题复核：附录 “145. Christmas (arrivare prima di Natale)” 与 registry 一致；对话 “Will it arrive by Christmas? — Yes, by Monday.” 逻辑自洽（卡片缩略图曾误读为 Friday，已用 PDF 文字层核实为 Christmas，无问题）。
- 金句（P7）：8 句全部与本期 P1–P6 原文逐字一致。
- Q126 双答案见第二节第 3 项（已知继承项）。

---

## 五、日期星期核实（`date -d`，TZ Europe/London）

2026-12-07 周一、12-13 周日、12-12 周六、12-06 周日、12-18 周五、12-21 周一、12-23 周三、12-25 周五、12-28 周一、12-24 周四、11-24 周二、11-27 周五、11-29 周日、11-30 周一、11-23 周一、11-25 周三、11-28 周六、11-21 周六、11-06 周五、12-11 周五、2027-01-03 周日、01-04 周一、01-05 周二、01-06 周三、12-14 周一。**纸面全部星期表述与实历一致。**

---

## 六、事实逐项新鲜核实（公开来源，2026-12-01/02 新查，不沿用旧报告结论）

全部确认无误（问题 2 除外）：

- **Royal Mail 末班邮寄**：Second Class 12 月 18 日周五；First Class/Tracked 24 为 12 月 21 日周一；Special Delivery Guaranteed 为 12 月 23 日周三；12 月 25–28 日无投递（12 月 28 日为 Boxing Day 替补银行假日）。
- **Ofgem 价格上限**：£2,166（+26%，£1,723→£2,166，+£443），11 月 25 日周二公布，2027 年 1 月 1 日–3 月 31 日生效，2023 年春季以来最高季度上限。
- **Household Energy Payment**：£100 一次性，英格兰 council tax A–D 档经地方议会发放，约 2,000 万户，£2.6bn；Nesta：A–D 档中位家庭实际冬季账单上涨 £274。
- **Nations Championship 决赛周末**（六场比分全部核对）：决赛法国 40–34 南非（Twickenham，11 月 29 日周日，Attissogbe 第 85 分钟制胜达阵，来自无争 scrum，半场 20–3，双方各 4 个达阵，法国升至世界第一）；意大利 23–21 斐济；爱尔兰 38–14 澳大利亚；威尔士 40–10 日本；英格兰 8–26 新西兰；阿根廷 34–26 苏格兰。
- **2035 女足世界杯**：11 月 23 日周一 FIFA 确认，鼓掌通过，唯一申办，“All Together”，FIFA 评分 4.3/5，48 支队，英国自 1966 年以来首届世界杯。文中“19 to 22 stadiums in 16 cities”为 FA 口径的区间表述（22 座球场/16 城），非错误。
- **Bake Off 第 17 季**：Moyin Odeniran，22 岁，Loughton 人，决赛 11 月 24 日周二，击败 Tom Whittaker 与 Mo Mahir；柑橘庆典蛋糕 / 九个焦糖布丁甜甜圈 / 英国风景 showstopper；KCL 政治经济学，一等学位。**唯时间措辞见问题 2。**
- **Christmas Number One 第 75 届**：计票周 12 月 18 日周五–12 月 24 日周四 23:59；圣诞日 BBC Radio 1 13:00–15:00 揭晓，2020 年以来首次圣诞日揭晓；Olivia Rodrigo “take me home (4 christmas)” 首周第 8，第 13 支英国 Top 10，11 月 6 日发行；Elton John & CMAT “Step Into Christmas”；Sam Fender 翻唱 Stones “You Can't Always Get What You Want”（本年度 John Lewis 广告曲）；James Blunt “Another Year” 11 月 27 日发行；Jamie Miller 为竞争者；Hawkstone Farmers Choir 赢得 2026 BGT；Wham! 2023 与 2024 年登顶；Kylie “XMAS” 去年夺冠。
- **电影**：Wicked: For Good 第二周末 £7.7m（11 月 28–30 日），累计 £32.1m，11 月 21 日上映；Zootropolis 2 首周末 £6m / 618 家影院，较首部 2016 年 £3.6m 首周末 +67%，全球三日 $497.2m，史上最大动画开画；首部 2016 年全球 $1.026bn、获第 89 届奥斯卡最佳动画长片。
- **SPOTY**：12 月 13 日周日 17:45，BBC One + iPlayer，Salford 直播，主持 Clare Balding/Gabby Logan/Alex Scott；短名单 12 月 7 日周一公布（Sporting Life / England Football 确认）；9 个奖项中 5 个由公众投票；新增 BBC Men's Footballer of the Year，提名 Bellingham/Kane/Mbappé/Rodri/Yamal，投票 11 月 27 日 9:00 截止；Kane 获 2026 金球奖；Amy Hunt 欧锦赛四金；Josh Kerr 3:42.66 英里世界纪录（伦敦，2026 年 7 月 18 日，已 ratified）；Matt Weston 2026 冬奥双冠（男子钢架雪车 + 混合团体搭档 Tabitha Stoecker）；McIlroy 2026 大师赛连冠。
- **Strictly 2026**：半决赛 12 月 12 日周六，决赛 12 月 19 日；新主持 Emma Willis + Josh Widdicombe + Johannes Radebe；Blackpool 11 月 21 日周六（八对）；Cach Mercer & Maddie Ingoldsby Jive “Mambo No. 5” 39/40，与 John Nellis/Katya Jones、Tabby Stoecker/Mark Karmalita 并列榜首；Musicals Week 12 月 5 日；Lacey Turner 为博彩热门。
- **飞镖 2026/27**：12 月 11 日–2027 年 1 月 3 日，首次进 Great Hall（每场 5,000+ 观众，原 West Hall 3,200），128 名选手，£5m 奖金、冠军 £1m，12 月 24/25/26/31 日休赛，抽签 11 月 30 日周一；Littler 2025 年决赛 7–3 胜 van Gerwen、2026 年 7–1 胜 van Veen；Phil Taylor 2004–2006 三连冠。
- **John Lewis 2026 广告**：“Gloria and Pickles”，Sam Fender 翻唱 Stones。
- **National Curriculum**（11 月 30 日周一公布）：十余年来最大改革；小学每日阅读乐趣时间、中学定期阅读时间、法定 Year 8 阅读检查、2035 年前阅读差距减半、80% 达标目标（2026 年为 75%）、非弱势 81% vs 弱势 63%、£650,000、National Year of Reading 转为永久 National Reading Movement、阅读乐趣 2026 年五年来首次上升；新职业 GCSE（工程与机器人、数据与 AI、创意产业、医疗健康、农业等）2029 年起分阶段引入；公民课自小学起必修；“disagree agreeably” oracy 表述属实。
- **Poundland**：11 月 25 日周三进入 administration，AlixPartners 接管，英国与爱尔兰约 600 家店，10,000+ 岗位有风险，门店照常营业，整体或分拆出售中。
- **新列车时刻表**（12 月 13 日周日起，DfT 11 月 30 日公布）：每周 700,000+ 额外座位、2,000+ 班次；Southeastern 每周 +1,100 班；Northern 约 70 班（多为周日，曼彻斯特/利物浦/谢菲尔德 +16,000 座）；Chiltern 每周约 60,000 座（141 班次，59,481 座）；时刻表每年改两次（5 月/12 月）。
- **Matchweek 15 全部 10 场及开球时间**：周六 Fulham–Brentford、Ipswich–Newcastle、Liverpool–Leeds 15:00、Man City–Chelsea 17:30；周日 Arsenal–Bournemouth、Brighton–Everton、Sunderland–Forest 14:00、Coventry–Villa 16:30、Palace–Man Utd 19:00；周一 Hull–Spurs 20:00。全部核对无误。
- **I'm a Celebrity**：决赛 listings 为 12 月 7 日周一 21:00 ITV1，ITV 未确认——与纸面 T3 表述一致。
- **学校假期**：英格兰/威尔士 12 月 18 日周五放假、1 月 4 日周一返校；北爱尔兰假期 12 月 21 日周一–1 月 1 日周五；苏格兰返校 1 月 5 日周二（格拉斯哥）/ 1 月 6 日周三（爱丁堡）。
- **White Christmas**：Met Office 定义为 12 月 25 日 24 小时内英国某地观测到一片雪花落下；2023 年为最近一次 white Christmas（11% 站点记录到降雪），2010 年为最近一次大范围 white Christmas。
- **Winter Wonderland**：Hyde Park，2026 年 11 月 19 日–2027 年 1 月 3 日，已开业。
- **SPOTY 短名单日期**：12 月 7 日周一公布已由 Sporting Life（“Shortlist announced December 7… revealed across multiple BBC channels on Monday December 7”）与 England Football（“the contender reveal on Monday 7 December”）确认。

---

## 七、意大利语讲解层

- 扫描 text.md 中 36 行意大利语层（说明、Nota 行、答案注释、家具文字）：3 处疑似英文词均为误报——“THE JUNGLE”（专有标题）、“Riscrivi con will + verbo” 中的 will（所教的英文结构）、P7 drills 词库中的 “was”（待填英文词）。无英语残留。
- 答案注释类型全部为意大利语（Completa la frase / Scelta multipla / Abbina le parole / Riscrivi / Lettura di un grafico / Testo con buchi / Correggi l'errore / Parafrasi / Dialogo / Scrittura）。
- 家具文字为意大利语（masthead 副标、页脚 “Pagina N di 8”、“TESTI IN INGLESE / SPIEGAZIONI IN ITALIANO”）。
- 内部标签 grep：svg 内 TBD/XXX 命中均在 base64 图片数据内，非可见文字。TO-FILL 按 SVG 统计：P1 T1+T3、P4 T4、P5 T2——4/4，位置正确。

---

## 八、.text.md 与 print/web 逐项对照

- print/web 文字层已证逐字节一致（见第三节）。
- text.md 正文句 95/95 出现在 print PDF 文字层（去空白紧凑比对）；其余 63 条“未命中”候选均为 text.md 的 “EXERCISE: …” 登记 shorthand（非印刷原文）或答案注释元数据，不在 PDF 中是正常的；印刷题干已在第四节逐题核对。
- PDF 文字层中 Q145–150 全部在位（“145.”–“150.” 均命中；早先按行首数字的正则漏检为换行伪影）。
- P8 附录 150/150 与 registry 一致（见第四节）。

---

## 九、8 页逐页精读 + 8 卡目检

8 张卡（`cards/p1-front.png` … `p8-test.png`，1950×2700）已逐张目视检查：

- **P1**：版式干净；TO-FILL T1/T3 在位；除问题 1 的 SEARCHES 图注溢出与已知 IN BRIEF spill 外无异常。
- **P2**：干净。Flying Scotsman 图、DID YOU KNOW、AND YOU?、SAY IT 三短语框、THE CALENDAR 均无异常；Q11–27 与题干一致。
- **P3**：干净。Christmas-tree cake 图、THE CAKE、FIVE SENTENCES 均无异常；除问题 2 的 Moyin 措辞外无异常。Q32 选项 A “618 films” vs D “618 cinemas” 为有意近义干扰项，键 D 正确。
- **P4**：干净。TO-FILL T4 在位；MATCHWEEK 15 栏 10 场时间与核实一致；1923 年 FA Cup 决赛白马照片说明无误。
- **P5**：干净。TO-FILL T2 在位；Alexandra Palace 图、THE TREBLE、SPEAK UP 均无异常。
- **P6**：干净。A PRACTICE BILL 自洽（£143/月 → £1,716/年；+26% → 约 £180/月）；THREE WINTER NUMBERS 与正文一致。
- **P7**：干净。金句 8 句逐字核对；Samuel Johnson 画像说明（Sir Joshua Reynolds，1772）无误；READERS' CORNER 与 AN EXAMPLE LETTER 的编辑说明自洽。
- **P8**：干净。Cloze A、选择题、阅读、句型、改写、配对、对话、写作题齐全；答案附录完整（见第四节）；Q126 双答案为已知继承项。

---

## 十、产品 SHA（本次新鲜实测，与 KIT 一致）

- print PDF `The-Lucerna-VOL7-en-it.pdf`（16,976,194 B）：
  `d404abb0f2076afb121b9f2f4b0d3262dba8cbfd7240f7305414c4de6f7b1467`
- web PDF `The-Lucerna-VOL7-en-it.web.pdf`（1,745,271 B）：
  `3e26844c7d7164ec6b3f840c12eb4a5992f64a6321817f6ec99f656edc2b5158`
- text `2026-w50-en-it.text.md`（53,916 B，1,333 行）：
  `34d9e205fa8fb2235d8741d5f4299a7679841add24263ebaf22d59480775d06d`
- ABSTRACT.txt（305 B）：
  `2c9df5e8d0672c7afdfef68cada55feea1419404d3b31f53cab83df7e2d92b76`

---

## 十一、后续

修复问题 1 与问题 2 后须重渲并**从头全量重校一轮**（SOP §8：任一发现 → 修源码 → 重渲 → 全量重校；零问题的一轮才算定稿）。本报告为只读校对，未修改任何版文件。
