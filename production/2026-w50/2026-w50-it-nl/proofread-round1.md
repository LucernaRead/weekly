# 校对报告 Round 1 — 2026-w50-it-nl

**结论：未定稿**

版：`production/2026-w50/2026-w50-it-nl/`（目标语 it，读者母语 nl；刊期 2026-12-07–2026-12-13，VOL.7）。
校对员：round1（续作，2026-12-02 13:01 UTC 派出）。上一任 10:59 被中断；本轮复用其门禁脚本独立重跑全部机械门禁，全文重读、150 题逐题重推、事实外部新鲜核实、8 卡逐版目检。
核对产物：print `La-Lucerna-VOL7-it-nl.pdf`（12,070,894 B，sha256 `bf7a383df4a42bca9e019066831a25ee2b6223de568c03fa2127de439d5db94b`）、web `La-Lucerna-VOL7-it-nl-web.pdf`（1,071,515 B，sha256 `2e6298f21d2278b6f74d69568ded02086d8b2417fc3d5240fe98c2355666c1a9`）、`.text.md`（44,610 B，sha256 `2fede336c2e777612a6e76bef7dccadc98c4fc57d29ae1c7cbcf9410a5c99ac4`）——均为 fix1 后产物，与 FIX1-LOG 一致。

## 问题清单（只报告、不修）

### P1 — 核心级事实错：P6 UEFA 赛季排名印错（R2-3）

- 版面印：P6 `IL RANKING UEFA` 框「Nel ranking stagionale l'Italia è 7ª con 9,214 punti.」
- 核实：意大利 2026/27 **赛季**排名实为 **第 6**，9,214 分本身正确。
  - Football Italia《Italy cut gap in race for extra Champions League spot》：「Italy remain sixth in the UEFA coefficient rankings」；赛季排名表：England 10.500, Portugal 9.900, Belgium 9.600, Germany 9.571, Turkiye 9.500, **Italy 9.214**, Spain 9.125。
  - UEFA 官网 EPS 表（2026/27 赛季）：1 England 10.500、2 Portugal 9.900、3 Belgium 9.600、4 Germany 9.571、5 Türkiye 9.500——意大利以 9.214 列第 6。
  - football-coefficient.eu 意大利页：当季系数 **9.214**（总分 64.5 / 7 队），与版面分值逐字一致；五年总排名意大利第 2（93.446），与「赛季排名」不是同一张表。
- 处理：**本版不要擅自改成 6ª**——该句冻结自核心 build 11，单改本版会与核心印张及全部姊妹版脱节。局部修复随 core-it fix6 同步一次做。

### P2 — 核心级事实错：Gubbio 点灯时间印错（三处）

- 版面印：P2 正文「A Gubbio, lunedì 7 dicembre, **alle 18.20**, si accende l'albero…」、LO SAPEVI 框「7 dicembre, **ore 18.20**」、GUBBIO 专框栏头「Lunedì 7 dicembre, **ore 18.20**」。
- 核实：2026 年点灯为 **17:30**，与圣彼得广场同步点亮（梵蒂冈 11 月 18 日公告，800 周年圣方济各纪念首次连线）。
  - holiday.it《Vatican Christmas Tree 2026》：「The Christmas tree in St Peter's Square is lit on Monday 7 December 2026 at 17:30. For the first time, the tree on Monte Ingino above Gubbio switches on at the same moment」；并明言「Do not trust an 18:00 start for Gubbio. Earlier listings… gave 18:00… This year it comes on with the Vatican tree at 17:30」。
  - karlobag.eu（引梵蒂冈城国政府声明）：两地仪式同在 17:30；Gubbio 大使 Bebe Vio Grandis 点灯。
  - 其余 Gubbio 事实均核实无误：750 米、8,500 米电缆、Guinness 自 1991 年、Alberaioli 志愿者自 1981 年、底宽约 450 米、亮灯至 2027 年 1 月 10 日、Bebe Vio Grandis、首次与圣彼得广场直播连线。
- 处理：与 P1 同理——冻结核心正文，**本版不单改**，随 core-it fix6 同步一次改（18.20 → 17:30，三处同改）。

### P3 — 未能核实（存疑，非已证实错误）

- P2「Lunedì 7 dicembre le lezioni sono sospese in **14** tra regioni e province autonome；restano aperte Emilia-Romagna, Lazio, Lombardia, Marche, Sardegna, Toscana e Basilicata」及 Q15 答案键 14。
  - mondoexpat 学校日历汇总称 12 月 7 日停课的是 **13** 个地区/自治省，其表列 Molise 为不停课、Basilicata 为未决；与本版「14 区、Molise 停课、Basilicata 不停课」不一致。
  - 地区校历 + 各校自主调整本就可变，现有公开来源无法证实也无法证伪。列为待核，不作定稿阻断的已证实问题；如修，随 core 同步。

## fix1 两项验证（均在位）

1. **Q45 / Q134 答案键恢复意大利语原键**：P8 印刷行 `45. Santa Lucia è domenica 13 dicembre. — Soggetto + verbo + data`、`134. Il sorteggio è a Belfast. — Soggetto + verbo + luogo`；SVG 内 grep 各命中 1 次；同句荷兰语译文仅出现在注解处（Q32 注解 `Santa Lucia is op zondag 13 december`），正确未动。
2. **配对题指引三处 `Koppel woorden`**：P2（25–28）、P4（52–55）、P8（141–144）各 1 处，共 3 处；长版 `Koppel woorden aan definities` 全版 SVG 与 .text.md 均为 0 处；P4 目检确认无溢出（上一轮 TEXTX 已消除）。

## 门禁独立重跑（本轮，`scratch-it-nl-round1/gates-round1-rerun.log`）

| 门禁 | 结果 |
|---|---|
| freeze baseline（自复现） | rc=0，**8/8 SVG byte-identical**，核心 SVG 未动 |
| freeze diff（核心 vs 本版） | rc=0；新增 CJK 36 字，全为 U+3000（家具分隔符）；新增 Latin 串 373 条，均为荷兰语讲解层（工具按 CJK 版口径标 unexpected，属口径标注） |
| p8 extract | 150/150 noted |
| p8 compare vs 核心 | **CLEAN**，missing=[]，extra=[]，keydiff=[150]（Scrittura 注解改向，与 it-pt 相同，信息性；45、134 已消除） |
| occlusion_audit | 自检 OK（6 类 planted 全触发）；**0 flags**，核心 0，NEW vs core 0 |
| boxtitle_check | **0 DEFECT**，24 titles，209 body lines，0 OBSERVE |
| spill_sweep | **0 SPILL**，29 boxes，62 candidates，62 OBSERVE |
| 印/网文字层 | 各 8 页，pdftotext 各 **45,382 B，逐字节相同**；PyMuPDF 逐页 sort 文本亦相同 |
| P8 最小字号（印 + 网） | **9.75pt**（恰为 SOP §1.1 下限，与核心同） |
| .text.md RISPOSTE | distinct 150，missing=[]，extra=[] |
| SVG sha256 | 与 FIX1-LOG 所列 8 个值逐一一致 |

注：freeze diff 本轮 Latin 新增 373 条，上一任 10:55 跑为 372 条（p6 +31/−22 对 +30/−21）；8 个 SVG sha256 两轮完全一致，属工具计数口径的 run 间波动，非版面变化。

## 全文精读与 150 题逐题重推

- 意大利语正文逐版精读：拼写、重音、性数配合、变位、标点无问题；荷兰语讲解层逐项对照正文，无漏译、无错译（注释的词均真实出现在正文里）。
- 150 题逐题对照题面、原文、图表重推：**全部键正确**（含 Q85 `35−33=2`、Q86 `33+32=65` 两道算式；Q88 键 A「dati reali」——意甲积分经外部核实确为真实数据，见下）。
- 编号连续 1–150 无缺重；目录（P1 IN QUESTO NUMERO）与跨版引用、页码、级别徽章均与正文一致；P7「本周金句」8 条全部摘自本期正文（P1/P2/P3/P4/P5/P6 各有出处）。
- 日期星期逐项核对（`date -d`，Europe/Rome）：2026-12-01 二、12-02 三、12-03 四、12-04 五、12-05 六、12-06 日、12-07 一、12-08 二、12-09 三、12-10 四、12-11 五、12-12 六、12-13 日、12-14 一、12-16 三、12-18 五、11-23 一、11-29 日、11-30 一、2027-01-07 四、2027-02-16 二、2027-02-20 六、2027-11-22 一、2027-11-28 日——版内全部星期表述与之相符；P7 诊所两条星期纠错（1 日为星期二、13 日为星期日）正确。
- 8 卡逐版目检（cards/ P1–P8 PNG，1950×2700）：无溢出、无重叠、无压页脚；图片 7 幅均带出处；P4 配对指引短版在版无压字；P6 UEFA 框「7ª」错印在版面清晰可见（即 P1 问题）。

## 事实外部新鲜核实（已核实无误的要点）

- **Euro 2028 抽签**：12 月 6 日周日 18:00 CET（当地 17:00）贝尔法斯特；意大利为 12 个第一档之一，避开其余 11 队与版面所列完全一致（FIGC）；54 队、12 组、小组第一 + 8 个成绩最好第二名出线；决赛圈 2028-06-09–07-09，英格兰/苏格兰/威尔士/爱尔兰；预选赛 2027 年 3 月开打、11 月结束。
- **意甲第 13 轮**：football-coefficient.eu 12 轮后积分（Lazio 32、Roma 30、Inter 29、Como 26、Milan 27、Juventus 21、Frosinone 20）+ 本版 8 场结果逐项加算，版面 7 强积分（35/33/32/29/27/23/21）全部吻合；Monza–Fiorentina 3–0（Varela 45' 点球、51'，Robinson 59'，11 月 23 日周一，Monza 升至 10 分、Fiorentina 留 9 分）经 Football Italia 等多源逐字核实。
- **欧冠第 5 轮后排名**：Como 第 3（12 分）、Inter 第 12（9 分）、Roma 第 25（5 分）、Napoli 第 28（4 分），经 inter.it 官方积分榜逐字核实；4 场比分（Como–AEK 1–0、Man City–Napoli 2–2、Inter–Stoccarda 2–0、PSG–Roma 2–2）亦核实；第 6 轮 12 月 8–9 日，欧联/欧协 12 月 10 日。
- **La Scala《Otello》**：12 月 7 日 18:00，Chung 首任音乐总监、Michieletto 首执导开幕夜、Jagde/Buratto/Salsi；Rai 1 17:45 直播、Rai Radio 3；Prima Diffusa 11 月 30 日–12 月 7 日约 40 处、Under 30 预演 12 月 4 日；1976 年 12 月 7 日同剧 Kleiber/Zeffirelli 首度电视直播开幕夜（50 周年）核实。
- **Santa Lucia**：锡拉库萨 12 月 13 日周日，10:30 宗座弥撒、15:00 银像出堂至 Santa Lucia al Sepolcro；银像 1599 年 Pietro Rizzo 制；西西里 12 月 13 日不食面包面食、cuccìa（煮麦配 ricotta）与 Palermo arancine；北方夜 12→13 日送礼（letterina、干草与胡萝卜喂驴）；Lucia 源自 lux。
- **Sarà Sanremo**：12 月 11 日周五 21:30、Rai 1、Teatro del Casinò；6 位决赛选手及曲名与版面逐字一致（Florinda《Senza 'e te》、Petit《Sei tu》、Santamarea《Tutto questo mare dentro》、Lens《Che scemo》、Nausica e l'Inganno《Ancora》、Primogenito《Ho già le mie battaglie》）；音乐委员会定胜负、无 televoto；胜者为第 24 位 Campione，其余 23 Big 同晚由 De Martino 揭晓；Sanremo 2027 为 2 月 16–20 日 Ariston 剧院。
- **预算案（manovra）**：DPB 10 月 15 日送布鲁塞尔、2027 增长 +0,8%、赤字 3,4% GDP；部长会议 10 月 28 日通过，约 260 亿欧元、157 条；修正案 6,558 件（11 月 23–24 日提交）；Irpef 33% 档延至 55,000 欧元；forfettario 上限 100,000 欧元；卫生基金 146,3 亿（+3,4 亿）。
- **圣诞集市**：Bolzano 112 间小木屋、11 月 27 日起、Walther 广场；Trento 11 月 20 日、Aosta 11 月 21 日、Verona 11 月 20 日、Milano Duomo 与 Roma Navona 均 12 月 1 日。
- **BookCity**：第 15 届、11 月 23–29 日、11 月 29 日周日 Franco Parenti 剧院闭幕（Samantha Harvey + Paolo Giordano）；「537 场 BookCity 策划活动」与官方总数 1,360 场的分口径一致（策划场 + 城市/省场）。
- **Torino Film Festival**：第 44 届、11 月 24 日–12 月 2 日（周三闭幕）；获奖者 TO-FILL。
- **Coppa Italia 16 强**：Inter–Genoa 12 月 1 日（Inter 1–0 已赛）、Como–Cremonese 12 月 2 日、Juventus–Sassuolo 12 月 3 日；单场定胜负、平局直进点球（无加时）核实。
- **下期预告电影**：Avengers: Doomsday 与 Dune – Parte Tre 均于意大利 12 月 16 日周三上映。
- **圣诞学校假期**：多数地区 12 月 23 日起、2027 年 1 月 7 日周四返校（mondoexpat；Sicilia 例外 1 月 8 日）。

未独立核实（非错误，仅列备查）：TotoFestival 具体数字（「quasi 16.000  schedine」、Emma 30,7% / Alfa 22,8% / Jalisse 22,5%）——三人确为最被看好之列（All Music Italia 预测名单、Polymarket 均含三人），但精确百分比与票数未在公开来源中找到；Q69 键（Emma 最被看好）不受影响。BookCity 2027 日期（11 月 22–28 日）未在所查来源中见到；「I Swear」12 月 9 日上映未查；「约 700 件 segnalati」为委员会程序细节，未逐项核实。

## 已裁定接受（不构成问题）

- **38 条动词范式注解原样留意大利语**（P8 答案简析：`essere: …`、`aprire al passato prossimo: …`、`Soggetto + verbo …`、`se + congiuntivo …`、`35 − 33 = 2` 等，含 2 条算式共 38 条）：裁定接受，与 it-pt 先例一致——其为目标语范式标注（不定式 + 变位例句 + 意大利语语法术语），学习者可读；其余 112 条简析均为荷兰语，无漏译。
- **TO-FILL 7 处**（5 项：Euro 2028 分组、13 轮周一场次、Coppa Italia 16 强结果、Torino 获奖者、Sarà Sanremo 优胜者 + 23 Big）：核心 KIT 披露的印前填数项，印前填入，非本版缺陷。
- **P8 最小字号 9.75pt**：恰为 SOP §1.1 下限，与核心同值，接受。
- **ABSTRACT.txt**：荷兰语单行，无 ASCII 双引号，内容与本期主题一致。

## 报告与门禁存档

- 本报告：`production/2026-w50/2026-w50-it-nl/proofread-round1.md`
- 门禁重跑日志：`hidden_files/w50/scratch-it-nl-round1/gates-round1-rerun.log`（gates-round1.json 为本轮重跑值）
- 上一任门禁日志（10:55，复用对照）：`hidden_files/w50/scratch-it-nl-round1/gates-round1.log`
- 本轮未 commit、未 push、未跑 lint --write、未手改 index.json、未直接 import content*.py、未取渲染锁（fix1 渲染已完成，无需重渲染）。
