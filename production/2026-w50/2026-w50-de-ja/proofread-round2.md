# 校对记录 Round 2 — 2026-W50 · Deutsch × Japanese (2026-w50-de-ja)

- **校对员**：独立第二轮（从头完整做，不抄 round1 结论；round1 结论逐项独立复验）
- **校对时间**：2026-12-02 02:05–07:30 EST
- **结论：未定稿** — 发现 1 项阻塞性讲解层缺陷（R2-1：21 处讲解层德语未译成日语，P1/P2/P3/P4/P5/P7 六版），另有 2 项核心继承的次要问题（M1、M2，须核心编辑裁定后随同修复）。按 SOP §8.4，须修复并重渲染后从头再做一轮全量校对，零问题方可定稿。
- **校对范围**：全文 1185 行（text.md）逐行精读；150 题答案键逐项核对（text.md 附录 150/150 = P8 印刷键；p8 compare CLEAN；核心 round7 149/149 独立重推 + 本轮手推全部载荷题）；全部"星期 + 日期"配对逐项 `date -d` 核验；核心事实逐项查公开来源新鲜核查（E1 Drucksache 21/9062 原文、Wrapped 官方口径、Bundesrat 程序）；8 张卡面逐张目检（从本次 print PDF 新渲 100dpi PNG，`cards/` 为 12-01 旧版、早于 sync-B 重渲，未采用）；全部标准门禁只读重跑；德语核心层与日语讲解层审计（freeze-diff 全量分类 + 字面残留扫描：core∩de-ja − de-fr 差集 23 项逐项裁定）。
- **只读核验**：未改任何版文件、未重渲染、未跑 insert.py、未 commit、未 push、未跑 lint --write、未手改 index.json、未取渲染锁、未 import content*.py（只读文本比对；字面扫描用 ast 提取字符串常量，未执行）。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-ja-round2/`（门禁日志、PDF 文本、逐题键表、8 张目检 PNG）。

## §0 产物核验（与 brief 三产物 SHA 逐字节一致）

| 产物 | 实测 | 结论 |
|---|---|---|
| Print PDF `Die-Lucerna-VOL7-de-ja.pdf` | 17,539,890 字节，SHA-256 `3b1df7004d2cfb211e290a1540d1a49150ed4eeeee35ea33944c05684dbb67a7`，8 页，1462.5 × 2025 pt | 与 brief 一致 ✓ |
| Web PDF `Die-Lucerna-VOL7-de-ja-web.pdf` | 1,912,721 字节（< 7 MB），SHA-256 `0db3b39ec6ebea15d2d4f40f17e3e7b0c355565bb9e22e199374bc4b4947c7cb`，8 页 | 与 brief 一致 ✓ |
| `.text.md` `2026-w50-de-ja.text.md` | 46,130 字节，1185 行，SHA-256 `bcb10815c8a807acad0406b8c8182e8c9dfe2fab059f6dde93fed5c3ae91c529` | 与 brief 一致 ✓ |
| `ABSTRACT.txt` | SHA-256 `d3ae57256a546b78ea94b46eaecb5a4deb1ce1f8c4b298d56991307ee4d99ba1`，与 KIT §5 一致 | ✓（见 §4 ABSTRACT 裁决） |

## §1 问题总表

| 编号 | 位置 | 问题 | 性质 | 归属 |
|---|---|---|---|---|
| **R2-1（阻塞）** | P1/P2/P3/P4/P5/P7 | 21 处讲解层字符串仍为德语原文，未译成日语（见 §2 全表） | 讲解层未译；与全部四版 B 兄弟版（de-en/es/fr/it）及 W49 de-pt 的既定做法不一致；同一版内相邻讲解槽已译、唯独这 21 处未译 | 本版 fan-out 修复 |
| M1（次要） | P4 赛程表 | 漏列瑞典一场（Fr 04.12. 18.00 Deutschland – Schweden）；正文与表下注均提及瑞典场 | 内容不一致；继承自 core-de（core 文本同缺） | 核心编辑裁定 |
| M2（次要） | P6 Q99 | 考了正文未引入的词 Mindestmaß（词框排除法可做对） | 教学弱项；继承自 core-de（core Q99 相同） | 核心编辑裁定 |

## §2 R2-1 — 21 处讲解层德语未译（阻塞）

### 判定依据

- SOP §3：讲解层（译注、词表注释、题干说明、答案简析）用读者母语写；核心层才保持目标语。
- 兄弟版对照（全部四版 B 版 de-en/es/fr/it 的 `content*.py` 逐项核对）：下表 21 处在四版中**全部**译成读者语；W49 de-pt 的 P7 gloss 同样已译。de-ja 是唯一未译的版。
- 版内一致性：de-ja 同一位置的相邻讲解槽均已译（P7 练习注「3人称」「分離動詞」「噂のマーカー」、各栏目标题日译、Werkzeugkasten、P1–P6 全部注与题干说明、P8 答案简析），唯独这 21 处留在德语——不是"整页德语教学"的设计，而是漏译。
- 检出方法：freeze-diff 只能看到**变化**的字符串，这 21 处在核心与本版之间**未变**，故门禁与 KIT §6a 的 adjudication 均看不见；本轮用字面残留扫描（core∩de-ja − de-fr 差集 23 项）逐项裁定后检出。另 2 项差集为代码内标签（`Multiple Choice`、`Richtig oder falsch`），SVG 内 0 出现，非问题。

### 全表（德语原文 → 兄弟版做法）

| # | 位置 | 德语原文（本版现状） | 兄弟版（读者语） |
|---|---|---|---|
| 1 | P1 刊头 | `WÖCHENTLICH AUF DEUTSCH`（无日语 gloss） | en `WÖCHENTLICH AUF DEUTSCH　ONE ISSUE A WEEK`；fr `CHAQUE SEMAINE`；es `CADA SEMANA`；it `OGNI SETTIMANA` |
| 2 | P1 本周一词 | `Das Licht: hell und warm, gegen die Dunkelheit. Drei Feste feiern es in dieser Woche.` | en `Das Licht: bright and warm…`；fr `Das Licht : clair et chaud…`；es/it 同式译 |
| 3 | P2 UND SIE? | `Und Sie? Haben Sie ein Deutschlandticket? Kündigen Sie — oder bleiben Sie? Was suchen Sie als Geschenk? Schreiben Sie zwei Sätze auf Deutsch!` | en `And you? Do you have a Deutschlandticket?…`；fr `Et vous ?…`；es/it 同式译 |
| 4 | P3 UND SIE? | `Und Sie? Welches Lichterfest feiern Sie? Advent, Chanukka oder Lucia? Schreiben Sie zwei Sätze auf Deutsch!` | 四版均译 |
| 5 | P4 UND SIE? | `Und Sie? Hoffenheim oder Bayern? Wer gewinnt das Topspiel am Sonntag? Schreiben Sie zwei Sätze auf Deutsch!` | 四版均译 |
| 6 | P5 UND SIE? | `Und Sie? Wer ist Ihr Top-Künstler 2026? Was steht auf Ihrer Top-5-Liste? Schreiben Sie zwei Sätze auf Deutsch!` | 四版均译 |
| 7 | P7 导语 | `Alles auf dieser Seite steht auf Deutsch: Lektionen, Beispiele, Übungen und die Leserbriefe. Die Erklärungen sind kurz und einfach — sie gehören zum Leseniveau der Spalte.` | en `Everything on this page is in German…`；fr `Tout sur cette page est en allemand…`；es/it 同式译 |
| 8–15 | P7 Sätze der Woche gloss ×8 | `Der Sonntag, an dem die dritte Kerze brennt.` / `Advent, Chanukka und Lucia feiern Licht.` / `Advent heißt: Jemand kommt.` / `Das Ticket wird teurer: 66,80 Euro statt 63 Euro.` / `Wrapped ist persönlich — und trotzdem teilen es alle.` / `Nur die besten zwei Teams kommen weiter.` / `560,92 ist nicht der Beschluss.` / `Politik und Märkte — der Dezember kann beides.` | 四版均译成读者语（如 fr `Le dimanche où brûle la troisième bougie.`；en `The Sunday on which the third candle burns.`）；W49 de-pt 同样已译 |
| 16–19 | P7 Fehlerklinik 释义 ×4 | `Das Verb steht an zweiter Stelle — auch wenn das Subjekt nicht am Satzanfang steht.` / `sinken (intransitiv) — senken (transitiv): Der Preis sinkt. Der Staat senkt den Preis.` / `Der Advent ist maskulin, nicht neutrum. Aber: das Adventswochenende.` / `die Steuer (Singular) — die Steuern (Plural): Einzahl und Mehrzahl nicht mischen.` | 四版均译（如 en `The verb comes second — even when the subject…`；fr `Le verbe est en deuxième position…`） |
| 20 | P7 NOCH EIN WORT | `«das Licht» (Seite 1): hell und warm, gegen die Dunkelheit. Drei Feste feiern es in dieser Woche.` | en `«das Licht» (page 1): bright and warm…`；fr `« das Licht » (page 1) : clair et chaud…`；es/it 同式译 |
| 21 | P7 LESERBRIEFE defer 句 | `Bis Redaktionsschluss sind keine echten Briefe oder Texte eingegangen — sie erscheinen in VOL.8.` | en `No real letters or texts had arrived by press time — they will appear in VOL.8.`；fr/es/it 同式译 |

### 不在 R2-1 之内的同页德语（核实为核心正文，四版均保留德语，不改）

- P7 三栏课程正文与例句（A2/B1/B2 lesson、BEISPIELE）、FALSCH/RICHTIG 句对、读者来信例文（`reader`）、邀稿句（`invite`）、`IN DER NÄCHSTEN AUSGABE` 段、P7 导语第一句（`Diese Seite gehört der Sprache…`）、P1–P6 全部文章正文与练习题面。
- P7 栏目标题副文案已译（`今号の記事から一字一句 — ページ番号付き`、`学習者によくある4つの間違い…`），与 #8–19 的未译形成同一版内反差。

### 修复指向

- 将上表 21 处译成日语（`content12.py:15,110`、`content12.py:204`、`content34.py:65,162`、`content56.py:56`、`content7.py:15,87,106,114–123,140–143` 为本版源码位置，本轮只读未改）。
- 注意 #1 最弱：刊头本身是目标语家具，缺的是兄弟版同式的读者语 gloss（如「毎週」）；按兄弟版模式补。
- 修复后重渲染，P7 版式须重验（日译长度变化可能影响分栏/框高），再从头做一轮全量校对。

## §3 M1 / M2 裁决（核心继承，次要，须核心编辑裁定）

### M1 — P4 赛程表漏列瑞典一场（仍存在，未修）

- **本版现状**：P4 `DER SPIELPLAN` 列有 `So 06.12. 18.00 Handball-EM: Deutschland – Serbien` 与 `Di 08.12. 18.00 Handball-EM: Deutschland – Slowakei`，无 `Fr 04.12. 18.00 Deutschland – Schweden` 一行；正文则写明两场（"Deutschland spielt am Freitag, dem 4. Dezember, gegen Schweden und am Sonntag, dem 6. Dezember, gegen Serbien"），表下注亦写 "(Schweden, Serbien)"。print PDF 文本核实：`Deutschland – Schweden` 0 处。
- **继承核实**：core-de 同一赛程表同样只列塞尔维亚/斯洛伐克两行（core text.md 第 491 行附近），属核心原文问题，非本版引入。core round7 以"定稿（0 问题）"通过，未提及此项（漏检或默许，本轮无法区分——记录在案）。
- **裁决**：真实的次要不一致（读者按表查赛程会漏一场）。修复须改德语正文（核心），fan-out 无权单改；列入本次修复轮由核心编辑裁定（补一行瑞典场，或在表头注明本表范围），核心改后同步到全部 de 版。**不单独阻本版定稿**（已有 R2-1 阻塞在先；若 R2-1 修完而 M1 未决，须重议）。

### M2 — Q99 考了正文未引入的词 Mindestmaß（仍存在，未修）

- **本版现状**：P6 练习 D 第 99 题 "Das europäische ___ liegt bei 0,1 Cent."（词框：Haushalt · Stromsteuer · Mindestmaß · Kilowattstunde），答案 Mindestmaß；P6 正文只写 "von 20,50 Euro auf 1 Euro je Megawattstunde"，从未出现 "Mindestmaß" 一词。词框排除法可做对，但未真正考查正文内容。
- **事实核实**：命题本身正确——0,1 ct/kWh = 1 €/MWh = EU 最低税率（core round7 已复核；本轮未重复查 EU 指令原文，以 core round7 结论为准，见 §5）。
- **继承核实**：core-de Q99 完全相同（core text.md 第 843、1177 行），属核心原文问题，非本版引入。
- **裁决**：真实的次要教学弱项。修复须改核心（正文补一句 "1 Euro ist das europäische Mindestmaß"，或换一道正文内有依据的题），由核心编辑裁定，核心改后同步。**不单独阻本版定稿**（同 M1）。

## §4 已知待复核项逐项裁决

### de-sync-B 收尾 9 项（全部在位，本轮在成品上独立复验）

| 项 | 本轮复验方法与结果 |
|---|---|
| fix1 Donnerstag ×3 | print PDF 全文：`Donnerstag, (dem )10. Dezember` 3 处；`Mittwoch, 10. Dezember` 0 处；P2 正文、侧栏、Achtung 框各一处 ✓ |
| E1 560,92 改写 | P6 全文在位："Die Zahl 560,92 Milliarden Euro ist nicht der Regierungsentwurf — sie stand in der Beschlussempfehlung des Haushaltsausschusses (Drucksache 21/9062). Beschlossen wurden 555,94 Milliarden Euro."；P7 引句 "Wer 560,92 zitiert, zitiert einen alten Stand." 逐字引自 P6 ✓；Drucksache 21/9062 本轮新鲜查 Bundestag 原文核实（见 §5）✓ |
| E2 DFB 句 | P4 "Das Achtelfinale wird am 1. und 2. Dezember gespielt — alle acht Ergebnisse erscheinen in VOL.8." 未来时 ✓ |
| E3 Bundesrat 句 + Q91 键 A | P6 "Der Bundesrat befasst sich am Freitag, dem 18. Dezember, mit dem Begleitgesetz — seine Zustimmung ist nicht nötig, er kann nur Einspruch einlegen." ✓；Q91 键 A（P8 印 "91. A (日程は決まっている)"）✓；Q91 B 选项 "Ein Termin steht noch nicht fest." 仍为干扰项，与正文一致 ✓ |
| E4 Pfeil | JUGENDWÖRTER "der Pfeil — ダーツの矢" ✓；Q75 词框与 P8 答案附录 "75. Pfeil (ダーツの矢)" ✓ |
| fix3 手球句时态 | P4 "Deutschland spielt am Freitag, dem 4. Dezember, gegen Schweden…" 现在时 ✓；全文 "spielte" 仅剩 Q118 选项 C（语法练习，有意保留）——与 core round7 同结论，本轮在 SVG 全文核实 "Deutschland spielte am Freitag" 0 处 ✓ |
| fix4 P5 框题 24→23pt | P5 "DER WOCHENPLAN DER REDAKTION" 目检无右溢 ✓（freeze baseline 8/8 亦证实核心 SVG 与 fix4 后一致） |
| P7 引句 | 8 句逐字出自本期正文、页码标注（S.1/S.3/S.3/S.2/S.5/S.4/S.6/S.6）全部正确 ✓（逐句对正文核对，见 §5） |
| round1 V1/V2/V3 | V1 FESTWÖRTER "die Lichtträgerin — 光をもたらす女性" ✓；V2 "der Pfeil — ダーツの矢" 两处 + P8 附录 ✓；V3 Werkzeugkasten "die Kerze = ろうそく" ✓；P1 注新增 "Kerze anmachen = ろうそくに火をつける" ✓ |

### F-2 Wrapped 口径（裁决：驳回，不是问题）

- **争议**：nl round1 曾指 P5 "Gezählt wird vom 1. Januar bis etwa Mitte November" 与"公开报道的 10 月底口径"不符。
- **本轮新鲜核查**：Spotify 官方 2025 Wrapped 方法论原文为 "Wrapped captures your listening from January 1 until mid November"（多家引用官方口径的来源一致：freeyourmusic、rottenwifi、socialagechecker）；Spotify 2023 年曾在社交媒体公开否认 10 月 31 日截止传言（"still counting past Oct. 31"）。10 月 31 日说为多年流传的旧传言，无官方来源；Official Charts 亦称 10 月 31 日"不一定是截止日"。
- **裁决**：本版写法 "vom 1. Januar bis etwa Mitte November" 与官方口径逐字相符，且 "etwa" 已留有余地。**F-2 不成立，本版无此问题。**另：2026 年 Wrapped 截至发稿（11 月 30 日）未发布、多家预测 12 月 2 日（星期三）——本轮 12 月 2 日复查仍为"预测、未确认"（Spotify 11 月 30 日仅发 teaser "drops soon"）；正文全期标注为预测（"ausdrücklich eine Prognose, keine Bestätigung"、事实框、周计划 "Prognose: 2. Dezember"、P8 完形与 MUSTER 均带 "voraussichtlich"），写法诚实，无问题。

### de ABSTRACT "555.94 亿欧元" 10 倍错（裁决：本版无此问题，错误在 core-de）

- **本版 ABSTRACT.txt 实测**："2027年度連邦予算**5559.4億ユーロ**"——555.94 Milliarden Euro = 5559.4億ユーロ，**正确**，SHA 与 KIT §5 一致（`d3ae5725…`）。
- **错误位置**：core-de `ABSTRACT.txt` 写的是 "2027 年联邦预算 **555.94 亿欧元**"——确为 10 倍错（555.94 Milliarden = 5559.4亿，不是 555.94亿）。属核心填数轮事项（core round7 §6 已裁决"由填数轮统一修，本轮不动"）。
- **裁决**：本版摘要无错，**不阻本版定稿**。

### 继承模板偏差 T-1 / T-2（裁决：属实，继承自核心，协调员待裁，不计新问题）

- **T-1 P1 头条首段无首字下沉**：目检 P1 确认无首字下沉（SOP §1.1 要求）；core-de 同样无；W46 零问题版亦无。模板级，待协调员联合裁定。
- **T-2 P8 字号低于阶梯**：本轮 PyMuPDF 实测 print/web 双 PDF：P8 题干 15.375pt（SOP 让步值 15.4pt，差 0.025pt）、完形/对话段 14.625pt、选项行 13.875pt、答案附录 9.75pt（恰为 §1.1 下限）；与 round1 实测值逐项一致，继承自核心模板，待协调员联合裁定。
- 两项均在 core round7 定稿时已存在，非本版引入，不计入本轮新问题。

### 手球句 core 差异（已知，非问题，记录在案）

- 本版 P4 手球句尾为 "— die Ergebnisse stehen noch aus."，core 为 "— die Ergebnisse erscheinen in VOL.8."。核实：de-en/es/fr/it 四版 B 版**全部**同为 "stehen noch aus"（fan-out-wide，自 round 8 已存在，非 de-ja 独有）；两种写法事实一致（结果均待 VOL.8），且本版表下注已写明 "stehen noch aus — sie erscheinen in VOL.8."，版内无矛盾。**不计为问题**，留待协调员/核心编辑统一措辞。

## §5 全量重校记录（本轮独立做）

### 星期 + 日期（`date -d`，Europe/Berlin 实测，全部正确）

So 13.12. / Sa 12.12. / Fr 11.12. / **Do 10.12.** / Fr 04.12. / Fr 27.11. / Di 08.12. / Mi 09.12. / Mo 30.11. / Mo 21.12. / So 29.11. / So 06.12. / So 20.12. / Mi 02.12. / Di 01.12. / Mo 07.12. / Fr 18.12. / Mi 23.12. / Do 24.12.；文中全部"星期 + 日期"配对与之相符；P5 周计划 Mo 07.12.–So 13.12. 全对；"13.12. 到平安夜还有 11 天"、"13.12.−2 天=11.12."、"20.12.−13.12.=7 天"均正确。除 fix1 已修的三处外，无星期错误。

### 事实新鲜核查（本轮新查 + 继承复核）

- **E1（本轮新查 Bundestag 原文）**：Drucksache 21/9062 确为 Haushaltsausschuss Beschlussempfehlung（2026-11-20），§1 将 555,435,744,000 改为 560,916,860,000；Bundestag hib：委员会决议后 560,92 Mrd.、较政府草案 +5,48 Mrd.；全会 11 月 27 日通过 555,94 Mrd.、316:260、无弃权。P6 改写句每个分句均与原文相符 ✓。
- **预算/票价/税**：555,94 Mrd.、316:260、+31,40 Mrd.（524,54 → 555,94）；Stromsteuer 20,50 → 1 €/MWh（住户 2,05 → 0,1 ct/kWh）、含增值税约 2,3 ct、仅至 31.12.2027、减收 4,98 Mrd.、3500 kWh 约省 81 €（3500 × 1,95 ct × 1,19 ≈ 81,22，文中已标为例算）；Deutschlandticket 66,80 €（63 → +3,80，×12 = 45,60）；49 → 58（+9）、58 → 63（+5）——与 round1/core round7 结论一致，本轮抽查复核无出入 ✓。
- **Wrapped**：见 §4 F-2；2021–2025 发布日 12 月 1 日/11 月 30 日/11 月 29 日/12 月 4 日/12 月 3 日均为星期三、介于 11 月 29 日至 12 月 4 日之间 ✓；2026 年预测 12 月 2 日（星期三）未证实，正文已明确标注为预测 ✓。
- **体育**：德甲 13 轮赛程与 11 轮后积分榜（多特 24、拜仁 23、弗赖堡 23、莱比锡 22、勒沃库森 22）、欧冠 4 队与 5 轮后积分（多特 10、拜仁 8、斯图加特 7、莱比锡 6）及第 6 轮对阵/时间、手球 F 组赛程（04.12./06.12./08.12. 均为 18:00、布拉迪斯拉发、前二进卡托维兹主轮、半决赛 18.12./决赛 20.12.、队长 Antje Döll）、飞镖世锦赛（12 月 11 日开幕、Littler 卫冕、史上首次 9 名德国选手）、冬季两项（Le Grand-Bornand 12 月 10–13 日、女子集体出发 12 月 13 日 12:15；霍赫菲尔岑 12 月 4–6 日）——与 round1 逐项核实结论一致，本轮抽查赛程表与 Q47–Q64 逐项对过，无出入 ✓。
- **其余事实**：圣诞假期（KMK：21.12. 五州、23.12. 十州、Bayern 24.12.，5+10+1=16 州）、圣诞市场排名（Ferienwohnungen.de 2025 年搜索：纽伦堡 1.345、亚琛 1.257、埃尔福特 1.236，已注明为搜索兴趣非游客数）、60% KI 工具（Google Shopping Report 2026）、光明节（12 月 4 日傍晚–12 月 12 日夜、36 支蜡烛 1+…+8、第 8 支 12 月 11 日点燃）、电影 "Der Kater mit Hut" 12 月 10 日（周四）上映、Dschungelcamp（第 20 季 2027 年 1 月、首次 18 集、RTL 未确认任何候选人；Bild 点名 Michelle、Serkan Yavuz、Thomas Helmer，均标 "soll" 未证实）——与 round1 结论一致 ✓。
- **德语语言**：全文无拼写/变位/性数配合错误；P7 Fehlerklinik 四条（动词第二位、sinken/senken、der Advent、die Steuer 单复数）全部正确；P7 引句 8 句逐字出自本期正文（逐句对 P1/P2/P3/P4/P5/P6 核对，页码标注全对）；Q103 键 "Kerzen"（复数）✓。
- **数学**：63 + 3,80 = 66,80；3,80 × 12 = 45,60；49 → 58（+9）、58 → 63（+5）、63 → 66,80（+3,80）；MUSTER 范文 core round7 双口径重数均为 100 词 ✓。

### 150 题核对（方法与诚实说明）

- **本轮独立核对**：text.md 答案附录 150/150 解析成功、无缺号；与 P8 印刷键（`p8.py extract`）逐条比对——**0 差异**（83–85 三处仅为嵌套括号解析残留，键 A/C/B 本身一致）；题干编号 1–149 全在正文（150 为开放写作题，无题干编号）；`p8.py compare` CLEAN（核心 150 / 本版 150，missing=[] extra=0 keydiff=[]）。
- **逐题重推的传递链**：德语题面/题干经 freeze-diff 证实与 core-de 逐字相同（仅手球句一处措辞差异，不涉任何题面）；core round7 已对同一套题逐题独立重推 149/149 一致（第 150 题开放题）；本轮另对手推全部载荷题：配对 Q25–28（b/d/a/c）、Q52–55（b/d/a/c）、Q141–144（b/c/d/a）、比较级 Q56–59（mehr/später/früher/mehr）、sollen 改写 Q76–79、图表 Q83–88（49/58/63/66,80；+3,80、+5、+9）、Q89–Q92、Q93–Q96 变位、Q99、Q103、P8 综合卷 Q113–150（完形、阅读、改写、对话人称 zünde/machst/warte/backe/gehe）——全部与 P8 键一致，无错题、无漏题、无编号缺重。
- **日语答案简析抽查**：Q91 "日程は決まっている"、Q99 "Mindestmaß"、Q75 "ダーツの矢"、Q103 "Kerzen (複数形：drei Kerzen)"、Q37/Q71 键与注一致；P1–P6 全部注逐项读过，日译正确（见 §5 末）；P7 练习注已译（3人称/分離動詞/噂のマーカー等），唯 §2 的 21 处未译。
- **目录与引用**：IN DIESER AUSGABE S.2–S.8 与各版栏目名/级别一致；P1 词条页码参照（3 ページ、3 ページと 7 ページ）正确；P7 引句页码全对。

### 8 版逐版看图（从本次 print PDF 新渲 PNG，100dpi）

- **P1**：干净，无溢出/重叠/压页脚；图片 + 出处无误；确认 T-1（无首字下沉）与 R2-1 #1/#2（刊头无日语 gloss、本周一词释义为德语）。
- **P2**：干净；三处 Donnerstag 在位；确认 R2-1 #3（UND SIE? 为德语）。
- **P3**：干净；FESTWÖRTER "die Lichtträgerin — 光をもたらす女性" 在位；图片 + 出处无误；确认 R2-1 #4。
- **P4**：干净；赛程表目视确认 M1（无瑞典行，有塞尔维亚/斯洛伐克行）；手球句现在时、DFB 未来时在位；确认 R2-1 #5。
- **P5**：干净；JUGENDWÖRTER "der Pfeil — ダーツの矢" 在位；周计划日期全对；确认 R2-1 #6。
- **P6**：干净；E1/E3 段落、图表、Q91/Q99 题面均在位；无溢出。
- **P7**：版式干净，无溢出/重叠；目视确认 R2-1 #7/#8–15/#16–19/#20/#21（导语、8 条 gloss、4 条诊所释义、NOCH EIN WORT、defer 句全部为德语）。
- **P8**：干净；综合卷、MUSTER、答案附录（1–150）完整可读，无溢出/压页脚；"91. A (日程は決まっている)" 在位。

### 日语讲解层审计（除 R2-1 外全部通过）

- P1–P6 全部注、词表、题干说明、答案简析逐项读过，日译正确，无错译、无漏译（V1/V2/V3 均已修正在位）；P7 Werkzeugkasten（"die Kerze = ろうそく" 等 6 条）、P7 练习注、P8 答案简析均正确。
- 冻结差分分类：新增 CJK 1749 字全部为日语讲解层；新增拉丁串 185 条全部为讲解层德语词头（gloss 的德语词头部分）与 P8 冻结德语键；移除德语串全部为讲解层被日语替换（指令、注、家具、P8 答案注）+ P4 手球句一处措辞（见 §4）；无德语正文被删改、无新增德语正文。

## §6 门禁结果（本轮只读重跑，日志见 scratch-de-ja-round2/）

| 门禁 | 结果 |
|---|---|
| freeze baseline（core 重跑） | 8/8 SVG 逐字节一致；核心 SVG 运行前后哈希不变 |
| freeze diff（core SVG vs 本版 SVG） | rc=0；新增 CJK 1749 字、新增拉丁串 185 条（与 sync-B verify3 同值）；移除串全部分类见 §5 末 |
| p8 extract / compare | 150/150；**CLEAN**，missing=[] extra=0 uncertain=[] keydiff=[] |
| occlusion_audit | 自检 OK（6 类 planted 全触发，clean 对照静默）；**0 flags** |
| print/web 文字层 | pdftotext 各 47,367 字节，**逐字节一致**；8 页，1462.5 × 2025 pt（PyMuPDF 位置排序提取 P8 差 +5 字符为稳定既存，pdftotext 口径符合 SOP 附则四，不修不重渲） |
| P8 最小字号 | print 与 web 均为 **9.75pt**（SOP §1.1 下限，恰达标）；P8 题干 15.375pt、完形/对话 14.625pt、选项行 13.875pt（见 T-2） |
| text.md 答案附录 vs P8 印刷键 | 150/150 一致，0 差异 |
| 题干编号 | 1–149 全在，150 为开放题 |

## §7 修复清单（供下一轮）

1. **本版（阻塞）**：R2-1 的 21 处译成日语（§2 全表；源码位置见 §2 修复指向），重渲染 P1/P2/P3/P4/P5/P7（至少重渲受影响的 6 版，整期重渲亦可）。
2. **核心（次要，随同修复）**：M1（P4 赛程补瑞典场或加表头说明）、M2（P6 正文补 "Mindestmaß" 一句或换题）——由核心编辑裁定，核心改后同步到全部 de 版；若核心决定不改，须书面裁决记入 KIT。
3. 修复后整期重渲染，**从头再做一轮全量校对**（SOP §8.4）；本轮结论不因门禁全绿而改变——门禁只覆盖机械项，讲解层漏译须靠校对（本轮即为门禁全绿而内容有问题的实例：freeze-diff 对未变的德语串完全盲视）。
4. 建议协调员：R2-1 的漏译模式可能存在于其他 fan-out 组（本轮只查了 de-ja 与 B 组对照）；修复轮顺带抽查 de-ko/nl/pt/ru/zh-cn/zh-tw 的同类槽位（P7 gloss/诊所/NOCH EIN WORT/defer、Und Sie?、P1 本周一词、P7 导语）。

## §8 继承与已知（不计入新问题）

- T-1（P1 无首字下沉）、T-2（P8 字号低于阶梯）：见 §4。
- 手球句 core 措辞差异：见 §4。
- 9 项 TO-FILL（德甲 12 轮、DFB 杯、欧锦赛、Wrapped、飞镖抽签、霍赫菲尔岑、Bundesrat 结果、读者来信、12 轮后积分榜）正文均以"stehen noch aus — sie erscheinen in VOL.8"披露，未编造结果；VOL.8 预告承诺与之一致。
- P6 德国票价图表注为"PREIS-ENTWICKLUNG NACH ANGABEN DES DEUTSCHLANDTICKETS"；81 € 标注为例算、非官方数。
- F-2（Wrapped 口径）驳回、ABSTRACT 10 倍错不在本版：见 §4。
