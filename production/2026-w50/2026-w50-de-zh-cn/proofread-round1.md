# 校对第 1 轮报告 — 2026-w50-de-zh-cn（de × zh-cn）

**结论：未定稿。**

发现 1 项事实错误（阻塞性，P2 三处同源）+ 1 项讲解层轻微措辞问题（次要）。
除此之外，本轮全部核查通过。定稿须待问题 1 在核心层修正、相关版面重衍生/重渲染后，再做一轮复核。

- 校对员：第 1 轮（独立全量）
- 校对日期：2026-12-01（UTC）
- 工作日志与中间文件：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-zh-cn-proof1/`
- 本版目录：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-de-zh-cn/`
- 方式：只读核验。未改任何版文件，未重渲染，未跑 insert.py，未 commit/push，未发 Discord，未取渲染锁，未手改 index.json。
- Python：一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`。

## 0. 产物 SHA 核对（与 WEEKLY-KIT.md 一致）

| 产物 | 大小 | sha256 | 核对 |
|---|---|---|---|
| print `Die-Lucerna-VOL7-de-zh-cn.pdf` | 15,655,099 B | `c9a6981980668b3a10b574a95b0d6fe2e6158a292a50c1cdf6623055a8b4a6d8` | ✅ 一致 |
| web `Die-Lucerna-VOL7-de-zh-cn-web.pdf` | 1,999,046 B | `19d3f079a1dd2da8abb05453f87513d92443961a3a91b7c8113ff2dbc19f5f25` | ✅ 一致 |
| `2026-w50-de-zh-cn.text.md` | 45,843 B / 1193 行 | `50a013856e2086e307c2a1694927b0c065202aee78e9cba7f7e762844bfd4dfb` | ✅ 一致 |
| `ABSTRACT.txt` | 334 B | `b87ca80ca87a2d7814fad067554fca8edff24bae8092de1e12b667294aec398f` | ✅ 一致 |

核心指纹亦核实与 KIT 一致（print `1771f1b7…` 14,186,195 B；web `0641f6dc…` 1,672,003 B；核心 text `9ee7f79f…` 45,657 B）。

---

## 1. 问题清单

### 问题 1（阻塞 · 事实错误）——P2 三处“星期三，12 月 10 日”错误，2026 年 12 月 10 日是星期四

**位置：** P2 正文、P2 右栏 `DAS DEUTSCHLANDTICKET` 框、P2 底部 `Achtung` 段，共 3 处（渲染后 PDF 文字层已确认在位，`print-p2.txt` 第 42/105/168 行）。

1. P2 正文：`Wer kündigen will, muss bis Mittwoch, dem 10. Dezember, kündigen.`（content12.py:169）
2. P2 右栏框：`Kündigen bis Mittwoch, 10. Dezember!`（content12.py:181）
3. P2 底部：`Achtung: Die Kündigung des Deutschlandtickets muss bis Mittwoch, dem 10. Dezember, bei der Bahn sein.`（content12.py:241）

**证据：**

- `TZ=Europe/Berlin date -d 2026-12-10` → **Thursday（星期四）**；星期三是 12 月 9 日。
- **本期内自相矛盾：** 同一期 P3 写的是正确的 `Am Donnerstag, dem 10. Dezember, startet „Der Kater mit Hut"`（content34.py:22，P3 已渲染在位）；P5 `DER WOCHENPLAN DER REDAKTION` 写的是 `Do 10.12. Kino: „Der Kater mit Hut"`——两处都把 12 月 10 日定为星期四，与 P2 的三处“星期三”直接冲突。
- 全期系统性星期核查：用正则抽取全部“星期 + 日期”配对共 57 项，54 项正确，仅此 3 处错误（另 1 项为 P5 句式误报：`erschienen an einem Mittwoch zwischen dem 29. November und dem 4. Dezember` 中的 Mittwoch 指历年发行的星期规律，非指定日期配对；且 2026 年 12 月 2 日确为星期三，与预测一致，不构成问题）。
- 其余星期-日期配对全部正确，例如：13.12 星期日、12.12 星期六、11.12 星期五、4.12 星期五、27.11 星期五、8.12 星期二、30.11 星期一、2.12 星期三、6.12 星期日、20.12 星期日、21.12 星期一、23.12 星期三、24.12 星期四、2027-01-01 星期五；P5 周计划 Mo 07.12–So 13.12 七项全对。

**来源与修复指向：**

- 错误在**冻结德语正文**中，与核心 `core-de` 逐字相同（核心 content 亦为三处 `Mittwoch, dem 10. Dezember`）。扩散版无权改冻结正文，**须由核心方修正后重衍生/重渲染**。
- 与本期其余两处一致的最小修法是把三处 `Mittwoch` 改为 `Donnerstag`（日期 10. Dezember 不动）；若真实截止日确为星期三，则应改为 9. Dezember——以核心方核实为准。答案键不受影响（Q12 答案只写 `10. Dezember`，无星期）。
- 另注：核心定稿 round3 称“零问题”，此错误漏网，核心侧复核时值得注意。

### 问题 2（次要 · 讲解层措辞）——P7 工具箱 `die Kerze = 蜡做的光` 表述不准

**位置：** P7 `DER WERKZEUGKASTEN` 第二行。

- 现文：`die Kerze = 蜡做的光`。蜡烛是实物（蜡烛），“蜡做的光”作为释义不准确，易让 A2 读者误解词义；同页 P1 词汇条 `Kerze anmachen：点蜡烛` 的译法是正确的。
- 建议：改为 `die Kerze = 蜡烛`。属讲解层措辞，可随问题 1 的修复一并改，不阻塞定稿本身（但本轮结论已由问题 1 决定为未定稿）。

---

## 2. 150 题逐题重推结果：150/150 答案键核实无误

方法：不抄答案附录，逐题按正文/图表/语法规则独立重推，再与 P8 答案附录及 `.text.md` 答案区逐项比对。

- 题干编号：1–150 齐全（25–28、52–55、141–144 为连线组，150 为开放作文）；答案附录 1–150 键齐全，无重复、无缺号。
- 重推结果：**150/150 一致，0 出入**。抽样复核要点：
  - P1：Q1 dritte / Q2 12. Dezember / Q3 13. Dezember / Q4 555,94 / Q5 0,1 / Q6 die Slowakei / Q7–10 B/C/A/C。
  - P2：Q11–20 全部按正文重算（63+3,80=66,80；3,80×12=45,60；13.12−2 天=11.12；20.12−13.12=7 天；Aachen 1.257）；Q25–28 连线 b/d/a/c 与正文一致。
  - P3：Q29–46（含 36+Schamasch、Advent=Ankunft、Kerzenkranz、10.12）全部一致。
  - P4：Q47–64（Dortmund 24 分居首、CL Dortmund 10 分、比较级 mehr/später/früher/mehr、赛程表时刻 20.30/18.30/18.00/15.30/19.30）全部一致。
  - P5：Q65–82（Wrapped 2.12、截至 11 月中旬、18 集、0 候选人、至少九名德国人、sollen 改写、Q81 Falsch 因丛林营 2027 年 1 月）全部一致；Q75 `Pfeil (掷镖)` 三方一致。
  - P6：Q83–100（票价史 49/58/63/66,80；差额 +3,80/+5/+9；555,94 亿；现行 2,05 欧分；Bundesrat 日期未定；Q93 wurde / Q94 ob / Q95 sucht / Q96 beginnt；Q97–100 Haushalt/Stromsteuer/Mindestmaß/Kilowattstunden）全部一致。
  - P7：Q101–112（leuchtet / an / Kerzen / dunkel / Adventskranz / Weihnachtsmarkt / Stromsteuer / Deutschland+Ticket / soll / würde / ob 从句 / B）全部一致。
  - P8：Q113–150（zündet…an / endet / backt / schaut / beginnt / spielt / wird / denkt…nach；Q121–132；排序题 133–136；改写题 137–140，含 Q139 主动态 `Der Staat senkt die Stromsteuer 2027 auf 0,1 Cent`，与 P7 纠错诊所 sinken/senken 教学一致；Q141–144 连线 b/c/d/a；对话题 145–149 zünde/machst/warte/backe/gehe；Q150 开放题）全部一致。
- P7 `SÄTZE DER WOCHE` 8 句引文逐句与正文原文比对，全部逐字一致（含页码与级别标注）。

## 3. 日期、数字、人名、地名逐项核对

- **星期-日期：** 见问题 1。除 3 处错误外其余 54 项配对全对（`date -d`，Europe/Berlin）。
- **算术：** 66,80−63=3,80；3,80×12=45,60；58→63=+5；49→58=+9；316+260=576（无弃权票）；20,50 €/MWh=2,05 ct/kWh、1 €/MWh=0,1 ct/kWh；含增值税减负 (2,05−0,1)×1,19≈2,3 ct；3.500 kWh 例算 3.500×0,0195×1,19≈81 €；555,94−31,40=524,54（2026 年预算，未明示）；Chanukka 1+2+…+8=36 支+Schamasch；16 个联邦州 = 5（12 月 21 日放假）+10（12 月 23 日）+Bayern（12 月 24 日）；MUSTER 范文逐词数 = 恰好 100 词。全部正确。
- **摘要数字：** ABSTRACT 写 5559.4 亿欧元 = €555.94bn 的正确换算（与日语版一致）；核心 ABSTRACT.txt 的 `555.94 亿欧元` 少 10 倍是核心旧写法，本版未照抄，正确。
- **节日历法：** 降临节四个主日 11 月 29 日/12 月 6 日/13 日/20 日全对；Chanukka 12 月 4 日（星期五）开始、12 月 12 日（星期六）傍晚结束、第八支蜡烛 12 月 11 日（星期五）点燃、跨两个安息日（12 月 5 日、12 月 12 日）全对；Luciafest 每年 12 月 13 日；“12 月 13 日距平安夜 11 天”正确。
- **人名地名：** Antje Döll（手球队长）、Luke Littler（飞镖卫冕冠军）、Serkan Yavuz / Thomas Helmer / Michelle（均明确标注为 Bild 未证实传闻，配 sollen 教学）、Richard Ernst Kepler（1903）、Pietro Borrani（都灵约 1830）、Carol M. Highsmith；Bratislava、Kattowitz、Le Grand-Bornand、Hochfilzen、Alexandra Palace / Great Hall——均无误。另经公开检索核实：飞镖世锦赛 2026/27 起移入 Great Hall，单场容量 5,000+（原 West Hall 约 3,200），正文“vor über 5.000 Fans pro Session”正确；赛期 12 月 11 日–1 月 3 日与正文一致。
- **赛程内部一致性：** P4 正文赛程与 `DER SPIELPLAN` 表逐项一致；P5 周计划与 P3/P4/P6 日期一致（Do 10.12 电影、Fr 11.12 飞镖+德甲、Sa 12.12 Chanukka 结束、So 13.12 第三降临节+焦点战）。
- **TO-FILL 9 项：** 源码计数与核心完全相同（`stehen noch aus` 4/4；`erscheinen in VOL.8` 5/5；`voraussichtlich` 8/8；`Auslosung` 0/0；`ein Termin stand nicht fest` 1/1；`nach dem 11. Spieltag` 2/2；P7 读者来信披露句已按简体中文译出并在位）。

## 4. 德语正文与简体中文讲解层对照

- **简繁各自原生：** 本版 `.text.md` 繁体字命中 0（以 讓/說/國/學/會/來/時/實/對/開/關/長/門/問/題/報/電/視/發/頭/蘭/萬/與/興/擔/據/歡/觀/價/認/話/語/讀/誰/邊/還/進/遠/適/選/體/麵/點 等字表扫描）；与 zh-tw 版逐行比对 171 行不同，讲解层各自独立撰写，**无互译关系**。
- **讲解层抽查：** P1–P8 全部讲解条（`讲解｜`/`译注｜`、UND SIE? 译文、金句译文、工具箱、答案注）逐条对照德语原文，词义准确、级别适配（A2 释义用简单中文），无漏译、无错译；仅问题 2 一处措辞不准。
- **P6 数字框与图表：** `DIE ZAHLEN` 五项（555,94 / 316:260 / 0,1 / 4,98 / 66,80）与正文逐字相同；票价柱状图 49/58/63/66,80 与正文一致；三行 recap 数字留德语原文。
- **图片说明：** 6 幅图说全部进 `.text.md` 且为简体中文，credit 行保留原文；图说内容与图片相符（P1 纽伦堡圣诞市场石版画、P3 银烛台、P4 头球、P5 1903 年降临节日历、P7 国会图书馆阅览室、P8 1905 年足球），授权信息与 KIT 一致（公版/CC0）。

## 5. P1–P8 逐页目检（cards/ PNG，1950×2700）

- P1：版式干净，头版、问题栏、本期内容、词汇条、图说、BLITZQUIZ 均在位，无溢出、无遮挡。
- P2：版式干净；**三处“星期三，12 月 10 日”在渲染页上清晰可见**（正文左栏、右栏框、底部 Achtung 段）——问题 1 的目检证据。
- P3：干净；`Am Donnerstag, dem 10. Dezember` 在位——与 P2 冲突的目检证据；烛台图与图说在位。
- P4：干净；赛程表 11 行与正文一致；头球图与图说在位。
- P5：干净；周计划 Mo–So 七项星期缩写全对（Do 10.12）；降临节日历图在位。
- P6：干净；数字框、票价柱状图（柱长与数值成比例）均正确。
- P7：干净；金句 8 条、纠错诊所 4 组、读者来信披露句、阅览室图均在位。
- P8：版式密集但完整；150 题题干与答案区（9.75pt）均在页内，无溢出；MUSTER 范文在位；1905 年足球图在位。

## 6. 门禁只读重跑结果（全部独立重跑，输出见 scratch 目录）

| 门禁 | 结果 |
|---|---|
| SHA 核对（print/web/text/ABSTRACT） | ✅ 与 KIT 逐项一致 |
| `p8.py extract`（本版 P8） | ✅ 150/150 noted |
| `p8.py compare`（核心 vs 本版） | ✅ CLEAN，150/150，missing=[]，extra=0，keydiff=[] |
| `occlusion_audit.py`（本版 svg/） | ✅ 自检 OK（6 类 planted 全触发，干净对照静默）；**0 flags** |
| `freeze.py baseline`（核心自复现） | ✅ **8/8 SVG byte-identical**，核心 SVG 未动 |
| `freeze.py diff`（核心 vs 本版） | ✅ 新增 CJK **2145** 字，新增 Latin 串 **231**，与 KIT 完全一致 |
| `adjudicate_de_c.py zh-cn` | ✅ **PASS**（Layer A 未解释 0；Layer B 未解释 0） |
| 栏头溢出扫查 `sweep_de_c.py` | ✅ **0 flags**（zh-cn；ko/zh-tw 亦 0） |
| print/web 文字层逐页比对（pdftotext） | ✅ 8 页逐字节相同，各 **46,619 B**（P1 4,943 / P2 4,802 / P3 4,792 / P4 5,586 / P5 5,019 / P6 4,999 / P7 5,460 / P8 11,018） |
| P8 最小字号（PyMuPDF） | ✅ print 与 web 均为 **9.75pt**（恰为下限，与核心同；全版最小字号亦为 9.75pt） |
| TO-FILL 计数 | ✅ 与核心完全相同（见 §3） |
| `.text.md` 答案键完整性 | ✅ 1–150 齐全，无重复 |

注：`tools/gates.py` 为 W47-nl 专用脚本（路径硬编码 W47），不适用于本版；本轮按任务要求以其对应的各单项工具（p8/occlusion/freeze/adjudicate/sweep/文字层/字号）逐项只读重跑，覆盖全部门禁内容。未重跑 `run.py` 渲染（任务红线：不重渲染）。

## 7. 已核查、不构成问题的事项（备查）

- P5 “Alle fünf Ausgaben seit 2021 erschienen an einem Mittwoch zwischen dem 29. November und dem 4. Dezember”：指历年发行星期规律，2021–2025 年 Wrapped 均在星期三发布，2026 年预测 12 月 2 日星期三亦吻合；不是指定日期配对错误。
- P2/P5 “Oft gesucht: PlayStation 5, iPhone 18 Pro, Nintendo Switch 2”：表述为搜索热度（非在售声明），未声称 iPhone 18 Pro 已上市；不作问题计。
- 核心 ABSTRACT.txt 的 `555.94 亿欧元` 少 10 倍：核心文件旧写法，本版已正确写为 5559.4 亿欧元；核心文件未动，留待核心方处理（KIT 附注已载明）。

## 8. 修复建议（供核心方 / 下一轮）

1. 核心 `core-de/content12.py` 三处 `Mittwoch, dem 10. Dezember` / `Mittwoch, 10. Dezember` 改为 `Donnerstag`（或经核实改日期为 9. Dezember）；随后重衍生 de 各读者版并重渲染，复核 P2 三处与 P3/P5 一致。
2. 本版 P7 工具箱 `die Kerze = 蜡做的光` 改为 `die Kerze = 蜡烛`（讲解层，随同批修复）。
3. 修复后须再派一轮独立全量校对，零问题方可定稿；本轮其他结论（150 题、门禁、版式）届时只需复核受影响的 P2 与 P7。

---

*报告文件：`proofread-round1.md`（本版目录内）。中间文件：`scratch-de-zh-cn-proof1/`（p8-extract.json、p8-compare.json、occlusion.json/log、freeze-diff.json/log、freeze-baseline/、adjudicate.log、sweep.log、print-p1..8.txt、web-p1..8.txt）。*
