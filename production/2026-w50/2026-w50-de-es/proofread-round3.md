# 校对记录 Round 3 — 2026-w50-de-es（德语 × 西班牙语读者版）

- 版：`production/2026-w50/2026-w50-de-es/`，VOL.7，刊期 2026-12-07–2026-12-13
- 校对员：round3（第十五任恢复协调员 2026-12-02 13:27 UTC 派出，独立完整一轮；只读，未改任何文件、未渲染、未取锁、未 import 任何 content*.py）
- 校对时间：2026-12-02（UTC 约 13:30–15:00）
- SOP：本地版 commit 1462daca（git fetch 失败、隧道断，以本地 SOP 为准）
- 核对对象：print PDF `Die-Lucerna-VOL7-de-es.pdf`、web PDF
  `Die-Lucerna-VOL7-de-es-web.pdf`、`2026-w50-de-es.text.md`（1971 行）、8 张
  `svg/*.svg`、8 张 `cards/*.png`、`WEEKLY-KIT.md`、`ABSTRACT.txt`
- 前置核查：先读 KIT §9 取三产物 SHA/字节并实测——**逐字一致，无需报停**
  （见下表）；再读 `scratch-de-fix2-sync-check/DE-FIX2-SYNC-CHECK.md`
  （de 家族 11/11 已同步）与本版 `proofread-round1.md`（K-1 + M-1/M-2）。

## 结论：定稿（本轮零问题）

**定稿。** 本轮完整一轮独立全量校对零问题：150 题逐题重推全对、8 张卡面逐张
目检无缺陷、fix1/fix2/fix3/fix4 五层在位、全部机械门禁实测通过、日期星期全对、
事实多源核实无误、西班牙语讲解层逐项核对无误。

**定稿范围说明（非问题，是既定流程交接）：** 本结论覆盖当前 stand（下表 SHA）。
KIT §6 登记的 9 项 TO-FILL 仍按计划待填数轮处理（正文均已用「Ergebnisse stehen
noch aus / erscheinen in VOL.8」明确披露，未编造任何赛果）；按 SOP §8.4，填数
改动源码后须重渲染并从头再做一轮全量校对——填数后的那一轮才是最终出厂门。
本轮新核实的事实状态已记入「TO-FILL 状态更新」一节，供填数轮直接取用：
其中 #4 Spotify Wrapped 已可确认（12-02 上线，预测命中）、#2 DFB-Pokal
12-01 四场赛果已出、12-02 四场今晚进行；其余仍为未来赛程。

## 三产物 SHA/字节（实测，与 KIT §9 逐字一致）

| 产物 | 字节 | SHA-256 |
|---|---|---|
| print `Die-Lucerna-VOL7-de-es.pdf` | 14,193,457 | `12729ed43a110bd7abd452cd6ea853177109f4520506118054d7067650d6c940` |
| web `Die-Lucerna-VOL7-de-es-web.pdf` | 1,679,301 | `48538f9713b8e327aaeca41fc727a2d0ddcd5cce2d4ff5943abdae78483be464` |
| `2026-w50-de-es.text.md` | 45,801 | `2bb9c5c3f6092e594684b5fa9b38f4438b6be6ed8b5496908363de2dc48674f1` |
| `ABSTRACT.txt` | 479 | `fff562cc1dfb18dc5d693bde8ad2ccb5819645ee6e0ea07daed32daf17582632` |

8 张 SVG 哈希亦与 KIT §9 逐个一致（p1 `209e2e28…`、p2 `2321915f…`、
p3 `dae83542…`、p4 `1437b2e1…`、p5 `b324c2c2…`、p6 `acc5c1aa…`、
p7 `32c1274e…`、p8 `5b6309dd…`）；8 张 cards 字节与 KIT §9 一致
（p1 1,509,827；p2 839,691；p3 949,148；p4 1,252,585；p5 1,075,336；
p6 896,626；p7 823,335；p8 1,232,976）。

## 问题清单

**无。** 本轮未发现任何问题（含 round1 的 K-1、M-1、M-2 均已验证修复，见下节）。

## fix1/fix2/fix3/fix4 五层复核（源码 / SVG / print / web / .text.md）

注：print/web 文字层为 pdftotext 提取；多栏长句在默认提取中按栏穿插分行，
故以逐页提取（`-f N -l N`）+ 剥标签 SVG 文本核对连续句；print 与 web
两模式（default 47,014 B、-layout 106,794 B）均逐字节一致。

| 项 | 源码 | SVG（剥标签后） | print 文字层 | web 文字层 | .text.md |
|---|---|---|---|---|---|
| fix1 Donnerstag ×3 | `content12.py:169/:181/:241` 三处 ✓；`Mittwoch, dem 10. Dezember` 0 处 | p2 SVG：`Donnerstag, dem 10. Dezember` 2× + `Donnerstag, 10. Dezember` 1×；`Mittwoch` 0× | P2 逐页：2× + 1×；旧串 0 | 与 print 逐字节一致 | L233/L278/L330 三处 ✓；旧串 0 |
| E1 Beschlussempfehlung / Drucksache 21/9062 | `content56.py:157` 全句 ✓ | p6：`Drucksache 21/9062` 1×；`Beschlussempfehlung` 1× | P6 逐页：分行连续（`Haushaltsausschusses (Drucksache` / `21/9062). Beschlossen wurden` / `555,94 Milliarden Euro. Wer 560,92 zitiert, zitiert einen alten Stand.`） | 同 print | L1195–1196 分行连续 ✓ |
| E1 新金句 | `content7.py:121` „Wer 560,92 zitiert, zitiert einen alten Stand.“ + gloss「560,92 no es la decisión.」✓ | p7：`Wer 560,92 zitiert` 1×；`560,92 no es la` 1× | P7 逐页 1× | 同 print | ✓（Sätze der Woche，Seite 6 · B2） |
| E2 wird | `content34.py:151`「Das Achtelfinale wird am 1. und 2. Dezember gespielt」✓；`wurde…gespielt` 0 处 | p4：`wird am 1. und 2. Dezember gespielt` 1× | P4 逐页 1× | 同 print | ✓（栏间分行，句完整） |
| E3 18. Dezember | `content56.py:160`「befasst sich am Freitag, dem 18. Dezember … Zustimmung nicht nötig, nur Einspruch」✓ | p6：`befasst sich am Freitag, dem 18. Dezember` 1× | P6 逐页：`Der Bundesrat befasst sich am` / `Freitag, dem 18. Dezember, mit dem`（分行连续） | 同 print | ✓ |
| E3 Q91 键 A | `content56.py` Q91 键 `A`，注「la fecha está fijada」；选项 B 原文保留于题干（预期）✓ | p8：`91. A`（答案附录）✓ | print `91. A` 1× | 同 print | L1866「91. A (la fecha está fijada)」✓ |
| E4 der Pfeil | `content56.py:45` 词框「der Pfeil — un dardo」；`:123` 练习「Pfeil / un dardo」✓；`Darts-Wurf` 全版源码+SVG+text.md 0 处 | p5：`un dardo` 1×、`Pfeil` 3×；p8：`Pfeil (un dardo)` 1× | print `un dardo` 2×、`75. Pfeil (un dardo)` 1× | 同 print | L985 词框；L1942「75. Pfeil (un dardo)」✓ |
| fix3 spielt | `content34.py:150`「Deutschland spielt am Freitag, dem 4. Dezember, gegen Schweden …」✓；`spielte am Freitag` 0 处（全文仅剩 Q118 选项 C 的 `spielte`，预期） | p4：`Deutschland spielt am Freitag` 1× | P4 逐页：`Deutschland spielt` / `am Freitag, dem 4. Dezember, gegen`（分行连续） | 同 print | ✓ |
| fix4 框题字号 | `content56.py:35` P5 框题 23pt（源码已核；卡面目检框题在框内，见卡面节） | — | — | — | — |

旧串全版清零（源码 + SVG + text.md + print/web 文字层）：
`Mittwoch, dem 10. Dezember`、`wurde am 1. und 2. Dezember gespielt`、
`muss sich noch mit dem Begleitgesetz befassen`、`Wer den Entwurf zitiert`、
`aus dem Entwurf ist falsch`、`Darts-Wurf`、`spielte am Freitag` 均为 0。
唯一历史提及在 `proofread-round1.md` 正文（非产品文件）。

### round1 遗留项复核

- **K-1（已修复）**：P2 三处现均为 Donnerstag（见上表 fix1 行）；P3 Kino
  「Am Donnerstag, dem 10. Dezember」与 P5 Wochenplan（Do 10.12.）一致，
  全版自洽。
- **M-1（已修复）**：P5 词框与 P8 答案 75 均为「der Pfeil — un dardo」
  （镖本身），round1 建议的改法已落地。
- **M-2（已修复）**：P5 Nota 与 JUGENDWÖRTER、Q74 答案注均为
  「die Session — una sesión (bloque de partidos)」，三处一致。

## 校对范围与方法

1. **全文精读**：`2026-w50-de-es.text.md` 全 1971 行逐行读完（P1–P8 正文、
   讲解层、全部练习、P8 答案附录）；另核对 8 张卡面原图。
2. **150 题逐题重推**：题号连续（P1 1–10、P2 11–28、P3 29–46、P4 47–64、
   P5 65–82、P6 83–100、P7 101–112、P8 113–150，无缺重）；每题对照正文/
   图表重算答案，含全部算术（63+3,80=66,80；3,80×12=45,60；
   13.12.−2 天=11.12.；20.12.−13.12.=7 天；49→58 +9、58→63 +5、
   63→66,80 +3,80；3500 kWh×1,95 ct×1,19≈81 欧元；2,05 ct 含税约
   2,3 ct 减负；Bundesliga MD11：Dortmund 24 / Bayern 23 / Freiburg 23 /
   Leipzig 22 / Leverkusen 22；欧冠第 5 轮：Dortmund 10 / Bayern 8 /
   Stuttgart 7 / Leipzig 6）、全部赛程时刻与配对题。结果：**150/150
   答案正确**；答案附录逐号核对 1–150 齐全（含 150 开放题）；B2 题 13 道
   （P6 9 道 + P7 109–112），与 KIT 一致。
3. **金句逐字核对**：P7 八句与 P1–P6 原文逐字一致（含页码标注
   Seite 1/3/3/2/5/4/6/6）；第 7 句为 fix2 新句，第 8 句
   「Die Politik rechnet, die Märkte leuchten: Der Dezember kann beides.」
   与 `content56.py:161` 逐字一致。
4. **范文**：Mustertext «Meine Woche im Advent» 实测 **100 词**（与标注一致）。
5. **Fehlerklinik**：四组正误对照正确（动词第二位 sinken/senken、
   der Advent 阳性、die Steuer 单复数）。
6. **日期/星期**：`date -d`（Europe/Berlin）核对 2026-11-27 至 2027-01-01
   全部相关日期，**全部正确**：11-27 周五（预算表决）、11-29 周日
   （第 1 主日）、11-30 周一（同意截止）、12-01 周二、12-02 周三
   （Wrapped 预测日）、12-04 周五（Chanukka 开始、手球–瑞典）、
   12-06 周日（第 2 主日、手球–塞尔维亚）、12-08 周二、12-09 周三、
   12-10 周四（fix1）、12-11 周五（第 8 支蜡烛、飞镖开幕）、12-12 周六
   （Chanukka 结束）、12-13 周日（第 3 主日、Luciafest）、12-18 周五
   （联邦参议院、手球半决赛）、12-20 周日（第 4 主日、手球决赛）、
   12-21 周一（5 州假期开始）、12-23 周三（10 州）、12-24 周四（拜仁）、
   2027-01-01 周五（票价生效）。
7. **事实新鲜核实（多源）**：预算（555,94 亿、316:260、无弃权、
   31,40 亿增量、草案 560,92 亿、Drucksache 21/9062）、电力税
   （20,50→1 欧元/MWh、2,05→0,1 ct/kWh、仅限 2027 年、4,98 亿减收）、
   Deutschlandticket（49→58→63→66,80）、Bundesliga 第 13 轮 9 场对阵与
   开球时间及 MD11 积分表、欧冠第 5 轮积分与第 6 轮对阵、手球女欧锦赛
   （F 组 Bratislava、主轮 Katowice、半决赛 12-18、决赛 12-20、队长
   Antje Döll）、飞镖世锦赛（12-11 开幕、卫冕冠军 Luke Littler、至少九名
   德国选手）、Dschungelcamp（第 20 季、18 集、RTL 未确认任何候选人）、
   「Der Kater mit Hut」12-10 上映、Chanukka 5787 年（12-04 日落–12-12、
   36 烛 + Schamasch、两安息日）、圣诞假期（5 州 12-21、10 州 12-23、
   拜仁 12-24）、冬季两项 Le Grand-Bornand（12-10–13、周日 12-13 女子
   集体出发 12:15）、Spotify Wrapped 五届周三规律（2021-12-01、
   2022-11-30、2023-11-29、2024-12-04、2025-12-03）——以上与 round1
   核实一致，无矛盾；**新增核实见 TO-FILL 状态更新**。
8. **西班牙大选条款（任务特别要求）**：本版为德语目标版，全版
   grep `Spanien/spanisch/Wahl/Elección/elecciones` **0 处**——无西班牙
   大选选题，该条款不适用（de-es 版无 es 目标选题）。
9. **西班牙语讲解层**：全部注释、题干、答案简析通读；与德语正文逐项对照
   （注释的词均真实出现在正文里）；P8 答案附录 157 条括号简析无德语残留；
   ABSTRACT.txt 一行西班牙语、无 ASCII 双引号、事实与本期一致
   （VOL.7、7–13 de diciembre de 2026、三光明节、555,94 亿预算、电力税、
   Bundesliga 第 13 轮、手球欧锦赛、Wrapped、Deutschlandticket、
   A2–B2、150 题）。
10. **内部标记扫描**：TO-FILL / TODO / FIXME / XXX / Lorem / placeholder /
    SOP / lint / cover 在源码 + text.md + ABSTRACT.txt 中 **0 处**。

## TO-FILL 状态更新（本轮新核实，供填数轮取用；不计入本轮问题）

KIT §6 登记的 9 项均仍为披露式占位（正文无字面 TO-FILL，text.md 计数 0），
本轮核实后状态如下（核实时间 2026-12-02 约 14:00 UTC）：

| # | 项 | 本轮核实后状态 |
|---|---|---|
| 1 | Bundesliga MD12 赛果（12-04–06）+ 新积分表 | 仍为未来赛程，不可填 |
| 2 | DFB-Pokal 16 强赛果（12-01–02） | **半可填**：12-01 四场已出（多源一致：Bayern 6-1 Hertha、Holstein Kiel 5-2 Köln、Stuttgart 2-1 Dynamo Dresden、Gladbach 1-2 Darmstadt）；12-02 四场今晚进行（Leverkusen–Leipzig、Kaiserslautern–Freiburg、Frankfurt–Dortmund、Bochum–Augsburg） |
| 3 | 手球欧锦赛赛果（德–瑞典 12-04、德–塞尔维亚 12-06） | 仍为未来赛程，不可填 |
| 4 | Spotify Wrapped：12-02 是否出现 | **可确认**：已于 2026-12-02 上线（多源：Consequence「available as of today, December 2nd」；LADbible 12-02 13:00 GMT 上线；GistMatrix「released Wrapped 2026 on Wednesday, 2 December 2026」）。本版预测（2. Dezember）命中，Q65/Q128 答案（2. Dezember）正确；填数轮可将「voraussichtlich / ohne Bestätigung」表述更新为已确认状态 |
| 5 | 飞镖世锦赛抽签（11-30）+ 德国选手首轮对阵 | 未在本轮核实（不在本版断言范围内；正文只写开幕 12-11 与「至少九名德国选手」，已核实无误） |
| 6 | 冬季两项 Hochfilzen 赛果（12-04–06） | 仍为未来赛程，不可填 |
| 7 | Bundesrat 对 Haushaltsbegleitgesetz 2027 的日期/结果 | E3 已更新为 12-18 审议（fix2）；结果仍待 12-18 |
| 8 | 真实读者来信 | 无（编辑部示例 + 披露再续，见 P7） |
| 9 | MD12 后的 Bundesliga 积分表 | 同 #1，不可填 |

## 机械门禁（本轮只读重跑，日志见 scratch-de-es-round3/）

| 门禁 | 结果 |
|---|---|
| freeze diff（core-de SVG vs 本版 SVG） | rc=0；新增拉丁串 339 条（与 KIT 一致）、新增 CJK 6 字（全为 U+3000 全角空格分隔符，P1 3 + P8 3）；其余德语正文冻结 |
| p8.py extract（本版 P8） | 150/150 |
| p8.py compare（核心 vs 本版） | **CLEAN**（missing=[]、extra_count=0、uncertain=[]、keydiff=[]） |
| occlusion_audit.py | 自检 OK（6 类 planted 全触发，clean controls 静默）；**0 flags** |
| boxtitle_check.py | 28 titles、236 body lines、**0 DEFECT、0 OBSERVE、0 marginal** |
| spill_sweep.py | 32 boxes、77 candidates、**0 SPILL**、77 OBSERVE |
| print/web 文字层 | pdftotext default 各 47,014 字节、-layout 各 106,794 字节，**逐字节一致** |
| P8 最小字号（PyMuPDF，web PDF） | **9.75 pt**（≥ SOP §1.1 下限 9.75 pt，与 KIT/核心同值） |
| sweep_text_overflow_de.py（右缘 >1890 或 y>2690） | **0 flags** |

门禁日志：`hidden_files/w50/scratch-de-es-round3/` 内 `freeze-diff-r3.txt`、
`p8-extract-r3.json`、`p8-compare-r3.json`、`occlusion-r3.json`、
`occlusion-r3.log`、`boxtitle-r3.log`、`spill-r3.log`、`print-r3.txt`、
`web-r3.txt`、`print-r3-layout.txt`、`web-r3-layout.txt`、
`print-r3.flat.txt`、`web-r3.flat.txt`、`p2/p4/p6/p7-r3.txt`（逐页提取）、
`svg-p2/p4/p6/p7.flat.txt`（SVG 剥标签文本）、`sweep-r3.log`。

## 8 张卡面目检（逐张看过）

| 卡 | 结论 |
|---|---|
| p1-front | 无溢出/遮挡/压页脚；头条 + 数字框 + FRAGEN DER WOCHE + 目录 + 插图与图说 + BLITZQUIZ 齐全；刊头/副标/VOL.7/刊期正确 |
| p2-leben | 无溢出/遮挡；三处 Donnerstag 在位；RECHNEN 框 + Achtung 框 + 练习 A–D 齐全；中栏下部留白为栏流常态（round1 同判） |
| p3-kultur | 无溢出/遮挡；Chanukkia 图 + 图说 + 出处齐全；中栏留白为栏流常态（round1 同判） |
| p4-sport | 无溢出/遮挡；E2「wird … gespielt」与 fix3「spielt am Freitag」在位；Spielplan 表 11 行 + 注释齐全；图片与图说齐全 |
| p5-jugend | 无溢出/遮挡；框题 WRAPPED & DSCHUNGELCAMP 在框内；「der Pfeil — un dardo」「die Session — una sesión (bloque de partidos)」在位；Wochenplan 7 行星期全对；图片与图说齐全 |
| p6-vertiefung | 无溢出/遮挡；E1/E3 长句完整在位；DIE ZAHLEN 数字框 5 行 + 图表 4 栏 + 练习 A–D 齐全 |
| p7-sprache | 无溢出/遮挡；三栏课程 + Sätze der Woche 8 句 + Fehlerklinik 4 组 + VOL.8 预告框齐全；图片与图说齐全 |
| p8-uebungen | 无溢出/遮挡；Schlusstest A–H + Mustertext（100 词）+ 足球 1905 图 + 答案附录（PÁGINA 1–8，150 题齐全）在位；页脚「Página 8 de 8」 |

观察（非问题）：P8 答案附录中 P3 的 45、46 两条随栏流排在第 2 栏顶部、
位于「— PÁGINA 4 —」标题之上（与 text.md 导出顺序一致，答案本身正确
齐全）；P2/P3 中栏留白为栏流常态。均不构成问题。

## 待办（给协调员）

1. 本版 round3 定稿（当前 stand，SHA 见上表）；填数轮按「TO-FILL 状态更新」
   一节处理 #2（12-01 四场已出、12-02 四场今晚）与 #4（Wrapped 已确认上线），
   其余 7 项仍待赛程/日期到来。
2. 填数改动源码后按 SOP §8.4 重渲染并从头再做一轮全量校对（round 4），
   零问题方可作为填数后最终定稿。
3. 无其他修复指向——本轮零问题，无需返工。
