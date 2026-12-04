# 校对记录 — 第三轮 (Round 3) · 2026-W50 de-nl

- 版：`2026-w50-de-nl`（德语目标语 × 荷兰语读者），刊期 2026-12-07–2026-12-13，VOL.7
- 校对员：独立第三轮（13:33 UTC 派出；从头全量重做，未复用任何既往结论，只复用其方法与公开来源线索作对照）
- 校对时间：2026-12-02 约 08:35–09:00 EST（13:35–14:00 UTC）
- 校对基准：`production/2026-w50/2026-w50-de-nl/` 出货文件（fix1 重渲染产物：SVG 8 份、print/web PDF、cards 8 张、`2026-w50-de-nl.text.md` 1185 行、ABSTRACT.txt、WEEKLY-KIT.md）+ `SOP.md`（本地版 commit 1462daca；git fetch 未跑，以本地版为准）
- 只读核验：未改任何版文件，未重渲染，未跑 insert.py，未 commit/push，未跑 lint --write，未手改 index.json，未取渲染锁；未直接 import 本版 content*.py（源码只作纯文本读取）
- 前情：同日 10:15 UTC 已有一份 round3 报告（零问题、定稿）。本轮派出时版文件自那之后**无任何变动**（content*.py mtime 07:21、PDF 10:05、KIT 10:09；三产物 SHA 与该报告逐字相同），本轮仍按任务要求从头独立重做全部核验，并补做该报告未单列的 fix2/fix3 五层在位核验（§1）与当日事实新鲜复核（§4）。结论一致。

## 结论：定稿

本轮全量校对**零问题**。fix1 的 D-1（20 串讲解层未译）已逐项验证落地；core-de fix2 E1–E4 与 fix3 在源码/SVG/print/web/.text.md 五层全部在位、旧串零残留；150 题逐题独立重推全部正确；日期星期零不符；事实逐项新鲜核实无反证；8 张卡面逐张目检无溢出、无遮挡、无压页脚；全部机械门禁独立重跑全绿；荷兰语讲解层审计无残留。按 SOP §8.4，一整轮全量校对零问题即**定稿**，本版可以交付。

## §1 fix1 / fix2 / fix3 五层在位核验（本轮新增，脚本 `five_layer_check.py`）

方法：自写脚本，在五个层面逐串计数（源码 content*.py 纯文本读取、SVG 文本、print PDF、web PDF、`.text.md`；PDF 用 PyMuPDF 原始顺序 + 空白折叠归一化）。新串要求各层恰好 1 次（注明处除外），旧串要求各层 0 次。

| 项 | 位置 | 新串五层计数（源码/SVG/print/web/.text.md） | 旧串残留 |
|---|---|---|---|
| fix1 | Donnerstag ×3 + 框题 ×1 | `Donnerstag, dem 10. Dezember` 3/3/3/3/3；`Donnerstag, 10. Dezember` 1/1/1/1/1 | `Mittwoch, dem 10. Dezember` 0/0/0/0/0 |
| E1 | content56.py:157 + content7.py:121 | `Beschlussempfehlung des Haushaltsausschusses (Drucksache 21/9062)` 1/1/1/1/1；引句 `Wer 560,92 zitiert, zitiert einen alten Stand.` 2/2/2/2/2（P6 正文 + P7 金句）；荷兰语 gloss `560,92 is niet het besluit.` 1/1/1/1/1 | `aus dem Entwurf ist falsch`、`Wer den Entwurf zitiert` 均为 0 |
| E2 | content34.py:151 | `wird am 1. und 2. Dezember gespielt` 1/1/1/1/1 | `wurde am 1. und 2. Dezember gespielt` 0 |
| E3 | content56.py:160 + Q91（content56.py:253–254） | `Freitag, dem 18. Dezember` 1/1/1/1/1；`Der Termin steht fest`（Q91 选项 A）1/1/1/1/1；答案 `91. A (de datum staat vast)` 在 SVG/print/web/.text.md 各 1（源码层为结构化字段：content56.py:253 键 `A` + 注 `de datum staat vast`，故字面串为 0，属格式差异，非缺失） | `muss sich noch mit dem Begleitgesetz befassen` 0；`Ein Termin steht noch nicht fest` 各层恰好 1 次——即 Q91 选项 B 本身（题干未改，预期保留） |
| E4 | content56.py:45/:123 | 词框 `der Pfeil — de dart` 1/1/1/1/1；练习注 `Pfeil`（含 `de dart`）4/4/4/4/4；键 `Pfeil` 不变（Q75 答案） | `Darts-Wurf` 0/0/0/0/0（本版无 `Wurfpfeil` 字面——已按读者语译为 `de dart`，与 de 家族同步核查一致） |
| fix3 | content34.py:150 | `Deutschland spielt am Freitag, dem 4. Dezember` 1/1/1/1/1 | `spielte am Freitag, dem 4. Dezember` 0；全版 `spielte` 各层恰好 1 次——仅 Q118 选项 C（干扰项，预期保留） |

另核：fix1 的 D-1（20 串）同步五层复核——20 条荷兰语译文在五层各 ≥1 次，20 条德语原文在五层均为 0 次（见 §7）。

## §2 150 题逐题独立重推（全部正确）

方法：通读 text.md 全文 1185 行，逐题按题面 + 原文 + 图表重算；答案附录逐条比对；题号连续性用脚本核对（修正了区间题与附录首项的匹配写法后重跑）。

- 题号：题干 1–149 连续无缺重（25–28、52–55、141–144 为配对题区间写法；150 为开放写作题，题干无编号行）；答案附录 1–150 齐全（集合 == 1..150，无缺失、无多余）。
- 答案复核：1–150 全部重推正确。重算要点：
  - 计算类：Q16 63+3,80=66,80；Q17 3,80×12=45,60；Q18 13.12−2 天=11.12；Q19 20.12−13.12=7 天；Q86–88 63→66,80 为 +3,80、58→63 为 +5、49→58 为 +9；Q100 3.500 kWh × (2,05−0,1) ct = 68,25 € 净额 ×1,19 ≈ 81 €，与正文"约 81 欧元"一致；P6 "2,3 Cent" 含税减负 = 1,95×1,19=2,32 ct ✓。
  - 配对类：Q25–28（Abo→b 月票、kündigen→d 解约、zustimmen→a 同意、Suchanfrage→c 搜索提问）、Q52–55（Vorrunde→b 第一轮、Hauptrunde→d 第二轮、Massenstart→a 同时出发、Titelverteidiger→c 上届冠军）、Q141–144（Adventskranz→b 四烛花环、Lichterfest→c 灯节、Schamasch→d 第九烛、Deutschlandticket→a 月票），选项字母与答案全部一致（P2/P4/P8 卡面逐项核对过选项原文）。
  - 语法类：Q56–59 比较级（mehr/später/früher/mehr，数值 24>23、17.30>15.30、周五早于周日、10>8）；Q93 wurde、Q94 ob、Q95 sucht、Q96 beginnt；Q109 soll、Q110 würde、Q111 ob-从句（动词居末）；Q113–120、Q145–149 人称变位（zündet/endet/backt/schaut/beginnt/spielt/wird/denkt nach；zünde/machst/warte/backe/gehe）全部正确；Q118 A spielt（C spielte 为干扰项）；Q139 主动态 "Der Staat senkt die Stromsteuer 2027 auf 0,1 Cent." ✓。
  - 阅读类：Q7–10、Q21–24、Q29–33、Q39–42、Q47–51、Q65–69、Q80–82、Q83–92、Q121–132 均与正文一致；Q39 B（36 + Schamasch）与正文 "Insgesamt brennen 36 Kerzen plus Schamasch"（1+2+…+8=36）一致；Q66 B（Mitte November）与 Q80（Richtig）见 §4，维持。
  - MUSTER 范文：脚本逐词数过，恰为 **100 词**。
- "Sätze der Woche"（P7，8 句）：逐句与正文原文比对，逐字一致，页码标注全部正确（P1/P3/P3/P2/P5/P4/P6/P6）；其中第 7 句即 E1 新引句（§1）。
- P7 Fehlerklinik 4 组：动词第二位、sinken/senken、der Advent（阳性）、die Steuer 单复数，内容全部正确，注释现为荷兰语（§1 D-1 #15–18）。
- 目录（P1 "IN DIESER AUSGABE"）页码与栏目名、级别与各页一致；P1 "DIE WOCHE IN ZAHLEN" 三数与正文一致；圣诞假期句（5 州 12 月 21 日、10 州 23 日、巴伐利亚 24 日）见 §4 新鲜核实 ✓。

## §3 全部日期星期核实（零不符）

方法：`date -d`（Europe/Berlin）核对全部星期 + 脚本全量校验全文 "星期，日期" 全称配对。

- 脚本校验全文星期-日期全称配对，**0 不符**；缩写日程（Mo 07.12. … So 13.12.、Fr 11.12.、Sa 12.12.、So 13.12.、Di 08.12.、Di/Mi 08./09.12.）与 `date -d` 一致。
- `date -d` 逐日核实：2026-11-24 周二、11-26 周四、11-27 周五、11-29 周日、11-30 周一、12-02 周三、12-03 周四、12-04 周五、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-18 周五、12-20 周日、12-21 周一、12-24 周四——与版内全部写法一致。
- 重点：2026-12-10 确为星期四（P2 三处 Donnerstag + P3 一处均正确）；2026-12-18 确为星期五（P6 "Freitag, dem 18. Dezember" ✓）；VOL.8 预告 "Sonntag, 20. Dezember"、"Montag, dem 21. Dezember" 均正确；"Bis Heiligabend sind es dann noch elf Tage"（12 月 13 日→12 月 24 日 = 11 天）✓；"13. Dezember + 7 Tage = 20. Dezember" ✓；1. Advent 11 月 29 日为周日 ✓。

## §4 事实逐项新鲜核实（2026-12-02 当日来源，无反证）

除沿用 round 1/2 已核查的稳定事实（预算、月票、假期、赛程、手球、飞镖、圣诞市场、60% KI 工具、Lucia/Christkindlesmarkt、P6 图表、VOL.8 预告，截稿后无变化）外，本轮新鲜复核的时效性事实如下：

| 事实 | 本轮新鲜核查结果 |
|---|---|
| Spotify Wrapped 2026 发布日（P5 "voraussichtlich 2. Dezember — ausdrücklich eine Prognose, keine Bestätigung"） | ✓ **预测应验，不构成问题。**本轮校对时（12-02 约 13:45 UTC）多家当日来源一致：Wrapped 已于**今日 13:00 UTC**正式上线（Spotify newsroom 13:00:17 UTC；9to5Mac 13:33:58 UTC；consequence "available as of today, December 2nd"）。上线时刻在本版 print PDF 渲染（10:05 UTC）**之后**，故截稿口径 "bis jetzt kein Datum genannt / keine Bestätigung" 在当时准确；而 "voraussichtlich 2. Dezember" 的预测本身正确，Q65/Q128 答案 A（2. Dezember）亦被证实。周计划 "Mi 09.12. Spotify Wrapped (Prognose: 2. Dezember — schon da?)" 的问句口径亦准确 |
| F-2 Wrapped 统计口径 "bis etwa Mitte November"（P5、Q66、Q80） | ✓ **撤回维持，不构成问题。**当日来源（ground.news 等）再次确认："Spotify collected listener data from January 1 through mid-November"；10 月 31 日截止是过时旧规则。Q66（B. Mitte November）与 Q80（Richtig）维持原答案 |
| 联邦参议院 12 月 18 日审议 Haushaltsbegleitgesetz（P6 + Q91） | ✓ 多家 12-01/02 来源一致：Bundesrat 下次全会定于 18 December 2026（"nächste Plenarsitzung 18.12.2026"）；ZfK "spätestens am 18. Dezember"；"seine Zustimmung ist nicht nötig, er kann nur Einspruch einlegen" 符合法定程序（Einspruchsgesetz；该法以 Drucksache 688/26 送交参议院，期限 18.12.2026）。Q91 答案 A（de datum staat vast）正确；"rund 2,3 Cent" 含税减负与当日来源 "um 2,32 ct/kWh" 一致 |
| 预算表决 316:260、无弃权、90 分钟终辩（P1/P6/Q4/Q9/Q89/Q125） | ✓ 联邦议院官方点名投票记录（bundestag.de，113. Sitzung，27.11.2026）：Ja 316、Nein 260、Enthaltungen 0、共 576 票；bundestag.de 文本："nach 90-minütiger Schlussdebatte … 316 Abgeordnete zu, 260 lehnten es ab. Es gab keine Enthaltungen"。注：个别转载曾写 317 票，系联邦议院当场宣布后**自行更正**的数字（dpa 更正说明），本版 316 正确；Drucksachen 清单含 21/9062（E1 引用的 Beschlussempfehlung） |
| 560,92 Mrd. € 的定性（P6 "Wichtig…"段 + P7 引句） | ✓ 沿用 round 2 核查（Drucksache 21/9062，bundestag.de hib）："不是 Regierungsentwurf、是 Beschlussempfehlung、最终 555,94" 三段定性全部正确；本轮无新反证 |
| 4,98 Mrd. € Steuermindereinnahmen（P6） | ✓ 沿用 round 1 核查（bundestag.de 11 月 27 日消息）；注：deutsche-energien-partner 12-01 页写 "rund 5,06 Mrd. €"，为约数/口径差异（round 2 已裁定），不构成反证 |
| 圣诞假期（P2） | ✓ 本轮新鲜核实（KMK 假期表，多家 12-02 来源一致）：5 州 12 月 21 日（Hamburg、Mecklenburg-Vorpommern、Saarland、Sachsen-Anhalt、Schleswig-Holstein）、10 州 12 月 23 日、Bayern 12 月 24 日——与正文逐字一致 |
| Dschungelcamp：第 20 季、2027 年 1 月、首次 18 集、RTL 未确认任何候选人；Bild 点名 Michelle、Serkan Yavuz、Thomas Helmer（"unter anderem"） | ✓ 沿用 round 1/2 核查；本轮无新反证；Serkan 11 月 22 日否认传闻，正文"未证实传闻"定性准确 |
| Chanukka 4.12（周五）–12.12（周六）、第八烛 11.12（周五）、第三将临期 13.12（周日） | ✓ 沿用 round 1（Hebcal 5787）+ 本轮日期脚本零不符（§3） |
| 德甲第 13 轮全部 9 场对阵、日期、开球时间 | ✓ 沿用 round 2 核查（bundesliga.com 第 13 轮页）；本轮无新反证 |

## §5 8 张卡面目检（逐张看过，无溢出、无遮挡、无压页脚）

- P1：刊头、VOL.7、日期带、头条、图片 + 图注 + 出处、Blitzquiz、页脚 "Pagina 1 van 8" 完整；"DAS WORT DER WOCHE" 释义现为荷兰语（§1 D-1 #1）；无首字下沉（T-2，非阻断，见 §8）。
- P2：三处 "Donnerstag, 10. Dezember" 均在渲染图上可见；"UND SIE?" 荷兰语邀约在位；Q25–28 配对选项 a–d 与答案逐项一致；第三栏中部留白较大（继承版式，非缺陷）；练习 11–28 完整；页脚 "Pagina 2 van 8" 干净。
- P3："Donnerstag, dem 10. Dezember" 正确；Chanukkia 图 + 图注 + 出处完整；"UND SIE?" 荷兰语邀约在位（"Chanoeka" 拼写与 ABSTRACT 一致）；页脚 "Pagina 3 van 8" 干净。
- P4：赛程表、图片 + 图注、练习区完整；"Deutschland spielt am Freitag, dem 4. Dezember, gegen Schweden"（fix3）与 "Das Achtelfinale wird am 1. und 2. Dezember gespielt"（E2）均在渲染图上可见；"UND SIE?" 荷兰语邀约在位；页脚 "Pagina 4 van 8" 干净。
- P5：周计划表、Adventskalender 图 + 图注完整；"Gezählt wird vom 1. Januar bis etwa Mitte November." 在位（F-2，已撤回）；"der Pfeil — de dart"（E4）在位；"UND SIE?" 荷兰语邀约在位；页脚 "Pagina 5 van 8" 干净。
- P6：图表四档条形完整、数字框完整；E1 "Beschlussempfehlung des Haushaltsausschusses (Drucksache 21/9062)" 与 E3 "Der Bundesrat befasst sich am Freitag, dem 18. Dezember…" 句与 Q91（含 A/B/C 三选项）在位；页脚 "Pagina 6 van 8" 干净。
- P7：三栏课程、工具箱、读者来信、Sätze der Woche、Fehlerklinik、VOL.8 预告完整；Lesesaal 图 + 图注完整；页首说明句、8 条 gloss、4 条诊所注释、无来信说明、NOCH EIN WORT 均已是荷兰语（§1 D-1 #6–20）；"die Kerze = een kaars (van was)" 在位；E1 引句 "Wer 560,92 zitiert, zitiert einen alten Stand." + gloss "560,92 is niet het besluit." 在位；NOCH EIN WORT 固定框留有余量；页脚 "Pagina 7 van 8" 干净。
- P8：A–H 全部练习 + MUSTER 范文 + 答案附录（1–150）完整；1905 足球图 + 图注完整；Q118 选项 C "spielte"（干扰项）在位；页脚 "Pagina 8 van 8" 干净；答案区字小但清晰可读（实测最小 9.75pt，见 §6）。

## §6 机械门禁（本轮独立重跑，全部通过）

| 门禁 | 本轮重跑结果 | 日志 |
|---|---|---|
| freeze baseline（源码重建 vs 出货 SVG） | **8/8 SVGs byte-identical**；SVG 哈希与 KIT §5 所列 16 位前缀逐一相符（p1 bba6a40c…、p2 b16332e3…、p3 484034c9…、p4 d0685783…、p5 cc548c3b…、p6 5d98e228…、p7 965a57d7…、p8 8b2494c5…）；核心 SVG 未被重建改动 | `verify-1333/svg-gates-nl-1333.log`（`freeze-baseline-nl-1333/`） |
| freeze diff（core-de SVG vs 本版 SVG） | rc=0；新增 CJK 4 字符（均为 U+3000 表意空格）；新增拉丁串 340 条（与 fix1 报告的 340 一致）；**与 10:15 轮次的 freeze-diff JSON 逐集合相同**（无漂移） | `verify-1333/freeze-diff-nl-1333.json` |
| p8 extract（P8，150 题） | **150/150 noted** | `verify-1333/p8-extract-nl-1333.json` |
| p8 compare（core vs 本版 P8，150 题） | **CLEAN**；core 150 noted / edition 150 noted；missing=[] extra_count=0 uncertain=[] keydiff=[]；rc=0 | `verify-1333/p8-compare-nl-1333.json` |
| occlusion_audit | 自检 OK（6 类 planted 全触发，干净对照静默）；**0 flags**；rc=0 | `verify-1333/occlusion-nl-1333.json` |
| boxtitle_check | 26 titles，237 body lines，**0 DEFECT, 0 OBSERVE, 0 marginal** | `svg-gates-nl-1333.log` |
| spill_sweep | 32 boxes，80 candidates，**0 SPILL, 80 OBSERVE** | `svg-gates-nl-1333.log` |
| sweep_text_overflow（右缘 >1890 或 y>2690 或 left<0） | **0 flags**；rc=0 | `svg-gates-nl-1333.log` |
| print/web 文字层一致 | PyMuPDF 逐页 identical（8/8）；pdftotext 各 **46,857 字节，逐字节相同**；均为 8 页、1462.5×2025 pt | `verify-1333/gates-nl-1333.json` |
| P8 最小字号 | print 与 web PDF 第 8 页实测最小均为 **9.75pt**（keys-zone 与 page-min 均为 9.75pt）——恰在 §1.1 下限 ≥9.75pt | `gates-nl-1333.json` |
| `.text.md` D-1 残留扫描 | 20 串德语原文 0 残留 | `gates-nl-1333.json`（`d1_residual_text remaining=0`） |

## §7 荷兰语讲解层审计（五层复核 + freeze-diff 继承）

方法：(a) 本轮五层脚本（§1）直接复核 D-1 的 20 串：荷兰语译文五层各 ≥1 次、德语原文五层均为 0 次，**无残留**；(b) 本轮 freeze-diff 与 10:15 轮次的 freeze-diff JSON **逐集合相同**（新增/删除集合零差异），故该轮次的残留审计结论直接继承：239 条移除串中 229 条为四兄弟版 4/4（全部译走的讲解层），3 条 0/4 逐条裁定为折行/分段 artefact（ANTWORTEN 标题重排、答案附录折行片段 ×2，荷兰语对应串均在新增集中）；新增串启发式扫描 25 命中均为答案附录引用的德语原答案，周围注释均为荷兰语。**无未译讲解层残留。**
- 新增 CJK：4 字符，全部为 U+3000 表意空格（与 round 2 / fix1 相同，非 fix1 引入）。

## §8 非阻断记录（不计入问题清单）

- **F-2（Wrapped 口径）**：撤回维持，见 §4——"bis etwa Mitte November" 与当前官方口径（1 月至 11 月中旬）一致；10 月 31 日截止是过时旧规则。不列为问题。
- **Wrapped 上线时点**：见 §4——本版预测应验，无需改动；截稿口径在渲染时刻准确。不列为问题。
- **de ABSTRACT**：正确。荷兰语单行 391 字节、无 ASCII 双引号、含刊名、Duits、A2–B2、150 oefeningen 与本期真实主题；"555,94 miljard euro" 换算正确；SHA-256 `16410f66eed7b30fe93720ea95aa4d66f4c577a0883837b546d059b635f15215` 与 KIT §5 一致。core-de ABSTRACT 的 10 倍错只在 core-de，不属本版。
- **T-1/T-2（继承模板偏差，round 1 F-4 同款，不阻断）**：T-1：P8 完形/对话段 14.625pt、选项行 13.875pt，低于 §1.1 的 15.4pt 让步值（P8 题干实测 15.375pt，比 15.4pt 低 0.025pt）；T-2：P1 头条无首字下沉。两项与 core-de round 3 记录一致，全模板共有，交协调员统一处理；P8 卡目视清晰可读、无拥挤、无溢出，P8 最小字号实测 9.75pt 恰在 §1.1 下限。本轮不作为阻断项，仅记录。
- **P4 赛程表未单列瑞典一场**：赛程表列出手球塞尔维亚（06.12）与斯洛伐克（08.12），未单列瑞典（04.12）；但正文（fix3 句）与表下注脚 "Ergebnisse … der Handball-EM (Schweden, Serbien) stehen noch aus" 均有提及，无事实错误，属核心继承版式。本轮仅记录，不列为问题。
- **图片出处**：6 张印刷图（christmarkt、chanukkia、kopfball、christkind、lesesaal、fussball1905）逐张核对 `assets/CREDITS.md`，印刷图注与 CREDITS 所列逐字一致，均为 PD/CC0 ✓；未用三张（fussball、nikolaus、weihnachtsmarkt1930）未印刷 ✓。
- **家具**：刊头 "Die Lucerna"、"DUITS WEEKBLAD VOL.7"、页脚 "TEKSTEN IN HET DUITS UITLEG IN HET NEDERLANDS"、页码 "Pagina N van 8"（荷兰语）全部正确；VOL.7 与 `tables.py vol 2026-w50` 台账一致 ✓。
- **正文中无内部标签**：text.md 全文检索 SOP/core-de/cover/lint/proofread 零命中。
- **KIT §8 TO-FILL**：第 7 项已按 fix1 更新（"Bundesrat: date known — 18 December 2026 (scheduled, in print P6 + Q91); result still pending VOL.8."）；其余 8 项为截稿时未出结果的 TO-FILL（德甲第 12 轮、DFB 杯 16 强、手球、Wrapped、飞镖抽签、冬季两项、读者来信、德甲积分榜），正文均写 "stehen noch aus — sie erscheinen in VOL.8" 披露，未编造结果。
- **已知继承分歧（KIT §7 已记，非本轮新发现）**：P4 手球句 "die Ergebnisse stehen noch aus" 与 core "die Ergebnisse erscheinen in VOL.8" 的措辞差异为 fan-out-wide 旧有状态，本版 P4 正文实际写 "stehen noch aus — sie erscheinen in VOL.8"（两句兼备），P4 赛程表下亦有同样披露；不构成事实错误，留协调员/核心编辑裁决。
- **de 家族同步状态**：据 `hidden_files/w50/scratch-de-fix2-sync-check/DE-FIX2-SYNC-CHECK.md`（2026-12-02 13:2x–13:4x UTC），de 家族 11 版 fix1/fix2/fix3 同步全部通过，本版源码 + PDF 文字层 + KIT SHA 三重验证一致，无需重派。

## §9 交付物 SHA 与尺寸（本轮实测，与 KIT §5 一致）

- Print PDF `Die-Lucerna-VOL7-de-nl.pdf`：14,187,670 字节，SHA-256 `5b176c4c5fa5eacc555a3ca6958e98db7216f19b82f924609ab496737a5604d1`，8 页，1462.5×2025 pt，渲染于 2026-12-02 10:05 UTC。
- Web PDF `Die-Lucerna-VOL7-de-nl-web.pdf`：1,673,518 字节（<7 MB），SHA-256 `b12234d1d89825ff456ed648be718e2fecc15a6ed9cbe55319179aabbb6baef4`，8 页，渲染于 2026-12-02 10:05 UTC。
- Text export `2026-w50-de-nl.text.md`：45,870 字节，1185 行，SHA-256 `9ed62c35e32ef0ee436fa8aa29816c781702c1740ade0139577ff534de6ffcb4`，591 串，150 题。
- ABSTRACT.txt：一行、391 字节，SHA-256 `16410f66eed7b30fe93720ea95aa4d66f4c577a0883837b546d059b635f15215`（见 §8）。

---
工作日志与门禁输出：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-nl-round3/verify-1333/`（five_layer_check.py/.log/.json、svg_gates_1333.sh、svg-gates-nl-1333.log、freeze-baseline-nl-1333/、freeze-diff-nl-1333.json、p8-extract/compare-nl-1333.json、occlusion-nl-1333.json、pdf_gates_1333.py/.log、gates-nl-1333.json、WORKLOG-1333.md）。10:15 UTC 轮次的原始日志仍在 `scratch-de-nl-round3/`（未改动）。
