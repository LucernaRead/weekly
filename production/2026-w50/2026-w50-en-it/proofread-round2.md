# 校对报告 — 2026-w50-en-it（round2）

**结论：定稿（零问题）**

- 版：2026-w50-en-it（目标英语，读者意大利语），VOL.7，刊期 2026 年 12 月 7–13 日
- 校对方式：SOP §8 独立全量校对（怀疑视角，在 fix1 新产物上从头重校），只读校对，未改版文件
- SOP：本地 `/home/hatch/workspace/weekly-git/SOP.md`（commit 1462daca；git fetch 失败，以本地版为准）
- 校对日期：2026-12-02
- 工作目录：`hidden_files/w50/scratch-en-it-round2/`（门禁日志 `gates-run.log`，门禁 JSON `gates/`）

---

## 一、产物 SHA 核实（与 fix1 报告逐项一致）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print `The-Lucerna-VOL7-en-it.pdf` | 16,976,176 B | `135fe9fd552c4d0d3045e34771fff2a2e0db159ad91286f488b2f6403cba9ecd` |
| web `The-Lucerna-VOL7-en-it.web.pdf` | 1,745,249 B | `ca506b3da72fab9d6be8aad5ee3d953ce4cdfc678df496f2aaea2ddbc5191e97` |
| text `2026-w50-en-it.text.md` | 53,882 B，1,333 行 | `b653561847050f3ebfdf94ab866c8ffbfcee9fd763641851199216c2022e5dc2` |
| ABSTRACT.txt | 305 B | `2c9df5e8d0672c7afdfef68cada55feea1419404d3b31f53cab83df7e2d92b76` |

---

## 二、fix1 两项四层重验（全部落地）

### 修复 1（P1 SEARCHES 图注溢出）

- 源码 `content12.py:84-85`：新文案在位（`"L'interesse cambia durante la giornata."` / `"Interesse relativo, non numeri esatti."`），旧字符串 `di ricerca cambia` / `non numeri esatti di ricerca` 在两源码文件全文 0 命中。
- SVG `svg/p1-front.svg`：新文案各 1 处，旧文案 0 处。
- print / web PDF 文字层：新文案各命中，旧文案 0 命中。
- text.md：新文案 1 处，旧文案 0 命中。
- 目视：P1 卡两行收在奶油面板内，左右留白明显；`boxtitle_check.py` **0 DEFECT，0 OBSERVE，0 marginal**（20 titles，190 body lines，rc=0）。

### 修复 2（P3 Moyin 时间措辞）

- 源码 `content34.py:20`：`"He went on to earn a first in his degree."` 在位；旧句 `while he was filming` 在两源码文件全文 0 命中。
- SVG `svg/p3-culture.svg`：去标签折叠空白后新句完整命中，旧句 0 命中；该段在 P3 仍占 10 行，末行 `champion.` 位置不变。
- print / web PDF 文字层：新句命中，旧句 0 命中；text.md：新句 1 处，旧句 0 命中。
- 目视：P3 卡该段无版式变化。

---

## 三、150 题逐题重推（独立重算，非沿用 round1 结论）

- 全文重读 `2026-w50-en-it.text.md`（1,333 行）P1–P8 及答案附录 1–150；编号连续 1–150；每页题数 10/17/18/18/18/18/12/39，与 core 一致。
- 每题答案均对照正文/图表重推，无误；附录 150/150 与题面一致。重点复核：
  - 配对题按**印刷 SVG 字母顺序**逐项核对（非仅 text.md 顺序）：
    - P2：a=place to sit, b=ice, c=list of train times, d=box → Q24 c, Q25 a, Q26 b, Q27 d ✓
    - P3：a=one play, b=list of best-selling songs, c=biggest bake, d=one song → Q38 b, Q39 d, Q40 a, Q41 c ✓
    - P4：a=plan, b=five points, c=to be place, d=way restarts → Q56 b, Q57 d, Q58 c, Q59 a ✓
    - P5：a=trophy, b=three times, c=win again, d=last darts → Q74 c, Q75 b, Q76 d, Q77 a ✓
    - P8 F：a=five points, b=list of train times, c=last game, d=list of final names → Q141 c, Q142 d, Q143 b, Q144 a ✓
  - Q83 / Q126 同干异卷：P6 Q83 选项无 26%，键 B（£443）唯一正确；P8 Q126 见第六节已知项。
  - Q116 “The darts ___ on December 11” 键 start：与正文复数用法一致（“the darts start”、“the darts never stop”）。
  - Q81 “The public is voting”：集合名词单数可接受（core round6 O5 已裁定）。
  - Q145 对话复核：print PDF 文字层核实 Q145–150 全部在位；“Will it arrive by Christmas? — Yes, by Monday.” 逻辑自洽（周五 12 月 18 日 First Class 寄出，周一 12 月 21 日到达，在圣诞节前）。
  - Q34 opens / Q35 won / Q36 took / Q37 is / Q94 rises / Q95 rise / Q96 halve / Q97 meet / Q98 entered / Q99 rose：均与正文动词形态一致。
  - P7 drills 词库 vote / charts / starts / shortlist / was / would / whether / streams 与 Q100–107 逐一对应。
  - 金句（P7）：8 句全部与本期 P1–P6 原文逐字一致（含页码标注：P1/P2/P3/P4/P5/P6/P6/P3）。
  - P8 印刷答案附录与 registry 一致：`p8.py compare` CLEAN（见第四节）；附录 Q126 键 B。

---

## 四、日期星期核实（`date -d`，TZ Europe/London）

2026-12-07 周一、12-13 周日、12-12 周六、12-06 周日、12-18 周五、12-21 周一、12-23 周三、12-25 周五、12-28 周一、12-24 周四、11-24 周二、11-27 周五、11-29 周日、11-30 周一、11-23 周一、11-25 周三、11-28 周六、11-21 周六、11-06 周五、12-11 周五、2027-01-03 周日、01-04 周一、01-05 周二、01-06 周三、12-14 周一、12-19 周六。**纸面全部星期表述与实历一致。**

---

## 五、事实新鲜核查（2026-12-02 新查公开来源）

- **SPOTY（新查）**：12 月 13 日周日 17:45，Salford 直播，BBC One + iPlayer，主持 Clare Balding/Gabby Logan/Alex Scott；9 奖中 5 个公众投票；短名单 12 月 7 日周一公布（Sporting Life：“Shortlist announced December 7… revealed across multiple BBC channels on Monday December 7”）；新增 BBC Men's Footballer of the Year 五人 Bellingham/Kane/Mbappé/Rodri/Yamal，投票 11 月 27 日 9:00 截止。纸面全部一致。
- **I'm a Celebrity 决赛（新查）**： listings 仍为 12 月 7 日周一 21:00 ITV1（第 22 集决赛），ITV 未确认——与纸面 T3 表述一致（cstonline：“The final is listed for Monday 7 December, but ITV hasn't confirmed it.”）。
- **其余事实**：round1 于 2026-12-01/02 逐项新查确认无误（Ofgem £2,166/+26%/£443、£100 Payment、Nations Championship 六场比分、2035 女足世界杯、Bake Off、Christmas Number One、两部电影、Strictly、飞镖、John Lewis、National Curriculum、Poundland、新时刻表、Matchweek 15、学校假期、White Christmas、Winter Wonderland）；本轮复核纸面数字与 round1 核实值逐项一致，且 SPOTY / jungle 两项时效最强的事实已于今日重新核查无变化。无新事实变动。

---

## 六、已知 core-en 继承项（逐项核实，在位，注明，不阻定稿）

1. **TO-FILL T1–T4（4/4 在位）**：SVG grep：P1 T1 + T3、P4 T4、P5 T2；text.md 同 4 处；位置与措辞与 core 一致。填数轮事项。
2. **P1 spill +10.40px（core-origin）**：`spill_sweep.py` 本轮唯一 SPILL 与 round1 完全相同：P1 IN BRIEF 奶油框（底边 y=2290）末行 “Palace. (p. 5)” 在 y=2300.4，低于框底 10.40px。P1 卡目视确认该行落在奶油框下方的白纸上；与 core-en 同框同文同坐标（KIT 已载）。须 core-fix，不在本版修复范围。
3. **Q126 双正确答案（core-en 继承）**：P8 B Q126 “The energy bill rises by... A. 26% · B. £443 · C. £100”，键为 B，但 A（26%）同样正确（正文：“the typical household bill rises by 26% — from £1,723 a year to £2,166 a year. That is £443 more.”）。填数轮修题干。

---

## 七、机械门禁独立重跑（全部重跑确认）

| 门禁 | 结果 |
|---|---|
| `gates_post.py` | **ALL PASS**。run log HEAD=0 FLOW=0 BOXTITLE=0，total150=True；p8 extract 74/150；p8 compare **CLEAN，keydiff=[150]**（Q150 为开放写作题，key 已翻译，合法）；freeze repro **8/8 SVG 字节一致**；print/web 文字 8/8 页，posdiff=0，msdiff=0（各页 token 数 881/950/1061/894/981/1112/986/1868）；pdftotext print = web = **48,343 B，字节一致**；P8 答案区最小字号 **11.25pt**（中位 11.25pt，134 spans）；P8 level chips core = edition {A2:6, B1:12, B2:4}；§1.1 SVG 审计：off-palette {}，无金色，0 描边矩形，VOL.7 计数 11 = core 11，纸色 `#fbfaf6` 填充 8，footer `·` 0 |
| `freeze.py diff` core vs it | rc=0。新增 CJK 9 个，全部为 U+3000（SOP §1.1 分隔符，无 CJK 正文）；删除 226 个字符串、新增 274 个（工具 stdout 口径；JSON 明细每页删 19/22/21/18/18/18/35/75、增 21/24/22/18/19/19/38/81）。逐页审计 JSON 明细：删除项均为英文家具/注释（“English Weekly VOL.7”、“Fill in”、“Match the words”、“Correct it” 等）及换行位移短碎片（P3 Moyin 句、P1 “A shortlist is short…” 句——两句全文均在版内 SVG 核实存在）；新增项均为意大利语讲解层（P3 含 fix1 新句换行碎片）。**无正文被删** |
| `occlusion_audit.py` | 自检 OK（6 类预埋全部触发），**0 flags**；core 0；NEW vs core 0 |
| `boxtitle_check.py` | **0 DEFECT，0 OBSERVE，0 marginal**（20 titles，190 body lines），rc=0 |
| `spill_sweep.py` | **1 SPILL，152 OBSERVE**（34 boxes，153 candidates）；唯一 SPILL 即第六节第 2 项已知 core-origin 项；rc=1 仅因此一项 |
| P8 最小字号 | 11.25pt ✓（≥ 11.25pt 目标） |

---

## 八、意大利语讲解层审计

- 扫描 SVG 可见文本 91 行意大利语指令/注释行（Nota / Leggi / Completa / Riscrivi / Abbina / Correggi / Risposte / Frasi d'oro）：全部为意大利语；其中英文词均为所教英文结构或术语（to vote、will + verbo、past simple、the passive = be + participio passato、second conditional = if + past simple），无英语残留。
- 答案注释类型全部为意大利语（Completa la frase / Scelta multipla / Abbina le parole / Riscrivi / Lettura di un grafico / Testo con buchi / Correggi l'errore / Parafrasi / Dialogo / Scrittura）；P8 附录注释为意大利语短注。
- 家具文字为意大利语（刊别副标、页脚 “Pagina N di 8”、“TESTI IN INGLESE / SPIEGAZIONI IN ITALIANO”）。
- ABSTRACT.txt：意大利语单行，含本期真实主题（SPOTY、Strictly 半决赛、圣诞冠军单曲、法国对南非 40-34、冬季账单）、150 题、A2–B2、答案在第 8 页。无模板套话。
- P6 练习账单验算：£80 + £63 = £143/月 → £1,716/年；+26% ≈ +£37/月 → £180/月，与纸面一致；图表数字与正文一致。

---

## 九、8 页逐页精读 + 8 卡目检

8 张卡（`cards/p1-front.png` … `p8-test.png`，1950×2700）已逐张目视检查：

- **P1**：版式干净；SEARCHES 图注两行收在面板内（fix1 落地）；TO-FILL T1/T3 在位；除已知 IN BRIEF spill 外无异常。
- **P2**：干净。Flying Scotsman 图、DID YOU KNOW、AND YOU?、SAY IT 三短语框、THE CALENDAR 均无异常；Q11–27 与题干一致。（注：B WILL 栏导语 “Riscrivi con will + verbo (promesse e cose che succederanno).” 跨栏断行，第 2 栏顶续 “che succederanno).”——文字完整可读，与 core 版式相同，非缺陷。）
- **P3**：干净。Christmas-tree cake 图、THE CAKE、FIVE SENTENCES 均无异常；Moyin 段为 fix1 新句，10 行版式未动；Q32 选项 A “618 films” vs D “618 cinemas” 为有意近义干扰项，键 D 正确。
- **P4**：干净。TO-FILL T4 在位；MATCHWEEK 15 栏 10 场时间与核实一致；1923 年 FA Cup 决赛白马照片说明无误。
- **P5**：干净。TO-FILL T2 在位；Alexandra Palace 图、THE TREBLE、SPEAK UP 均无异常。
- **P6**：干净。A PRACTICE BILL 验算自洽；THREE WINTER NUMBERS 与正文一致。
- **P7**：干净。金句 8 句逐字核对；Samuel Johnson 画像说明（Sir Joshua Reynolds，1772）无误；READERS' CORNER 与 AN EXAMPLE LETTER 的编辑说明自洽；NEXT WEEK VOL.8 预告与刊期衔接一致（Strictly 决赛周六、圣诞冠军计票周五开、学校周五放假）。
- **P8**：干净。Cloze A、选择题、阅读、句型、改写、配对、对话、写作题齐全；答案附录完整 1–150；Q126 双答案为已知继承项（见第六节）。

---

## 十、问题清单

**无。本轮全量重校零问题。**

已知非阻定稿项见第六节（TO-FILL T1–T4、P1 spill +10.40px、Q126 双正确答案——三项均为 core-en 继承，本轮逐项核实仍在位，按任务要求注明，不阻定稿）。

---

## 十一、后续

本报告为只读校对，未修改任何版文件。结论：**定稿**。
