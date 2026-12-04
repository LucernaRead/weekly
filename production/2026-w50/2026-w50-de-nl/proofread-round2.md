# 校对记录 — 第二轮 (Round 2) · 2026-W50 de-nl

- 版：`2026-w50-de-nl`（德语目标语 × 荷兰语读者），刊期 2026-12-07–2026-12-13，VOL.7
- 校对员：独立第二轮（接续；上一任校对员 2026-12-02 04:58 UTC 被 cron 超时中断、无报告；其已完成部分经本轮核实后复用，见 §4）
- 校对时间：2026-12-02 约 02:05–03:30 EST（07:05–08:30 UTC）
- 校对基准：`production/2026-w50/2026-w50-de-nl/` 出货文件（de-sync-B 同步后产物：SVG 8 份、print/web PDF、cards 8 张、`2026-w50-de-nl.text.md` 1186 行、ABSTRACT.txt、WEEKLY-KIT.md）+ `SOP.md`（本地版 commit 1462daca；git fetch 失败，以本地版为准）
- 只读核验：未改任何版文件，未重渲染，未跑 insert.py，未 commit/push，未跑 lint --write，未手改 index.json，未取渲染锁；未直接 import 本版 content*.py

## 结论：未定稿

本轮全量校对发现 **1 项缺陷（D-1，讲解层未译，共 20 串）**，另有 2 项非阻断记录（KIT  stale、继承模板偏差 T-1/T-2）。Round 1 的 F-2（Wrapped 统计口径）经本轮新鲜来源复核**撤回，不构成问题**（见 §2）。Round 1 的 K-1（Donnerstag）、F-1（Bundesrat + Q91）、F-3（die Kerze）三项修复均已在位（见 §4）。

按 SOP §8.4，一整轮全量校对零问题才算定稿——本轮有缺陷，故**未定稿**。修复须在 fan-out 层补译 D-1 的 20 串后整期重渲染，再从头做一轮全量校对；本版不得交付。

## §1 问题清单（本版问题，共 1 项缺陷）

### D-1（缺陷 · 版级讲解层）20 处讲解层文字留在德语，未译成荷兰语

**范围**：P1 1 串、P2–P5 各 1 串、P7 15 串，共 20 串（freeze 文本串按折行计为 45 个片段）。全部 20 串与 core-de 逐字相同，而 W50 的 de-fr/en/es/it 四版全部译成了读者语；W49 的 de-nl 与 de-pt 也全部译成了读者语。本版是离群者。

**发现方法**：freeze diff（core-de SVG vs 本版 SVG）+ 系统残留扫描：另跑 core→fr/en/es/it 四份 freeze diff，取“四版全部删掉（即已译走）、本版仍保留”的核心串集合；≥3/4 阈值复核结果与 4/4 完全一致，无边界漏网。新增串逐条目视：全部为荷兰语讲解（德语引文只出现在荷兰语注释内部作被释词，属正常引用）。

**清单**：

| # | 位置 | 未译原文（德语） | 对照：四兄弟版均已译 |
|---|---|---|---|
| 1 | P1「DAS WORT DER WOCHE」释义 | Das Licht: hell und warm, gegen die Dunkelheit. Drei Feste feiern es in dieser Woche. | en: "Das Licht: bright and warm, against the…"；fr/es/it 同样已译 |
| 2 | P2「UND SIE?」写作邀约 | Und Sie? Haben Sie ein Deutschlandticket? Kündigen Sie — oder bleiben Sie? Was suchen Sie als Geschenk? Schreiben Sie zwei Sätze auf Deutsch! | fr: "Et vous ? Avez-vous un…"；en: "And you? Do you have a…"；es/it 同 |
| 3 | P3「UND SIE?」写作邀约 | Und Sie? Welches Lichterfest feiern Sie? Advent, Chanukka oder Lucia? Schreiben Sie zwei Sätze auf Deutsch! | fr/en/es/it 均已译 |
| 4 | P4「UND SIE?」写作邀约 | Und Sie? Hoffenheim oder Bayern? Wer gewinnt das Topspiel am Sonntag? Schreiben Sie zwei Sätze auf Deutsch! | fr/en/es/it 均已译 |
| 5 | P5「UND SIE?」写作邀约 | Und Sie? Wer ist Ihr Top-Künstler 2026? Was steht auf Ihrer Top-5-Liste? Schreiben Sie zwei Sätze auf Deutsch! | fr/en/es/it 均已译 |
| 6–13 | P7「SÄTZE DER WOCHE」8 条 gloss | Der Sonntag, an dem die dritte Kerze brennt. / Advent, Chanukka und Lucia feiern Licht. / Advent heißt: Jemand kommt. / Das Ticket wird teurer: 66,80 Euro statt 63 Euro. / Wrapped ist persönlich — und trotzdem teilen es alle. / Nur die besten zwei Teams kommen weiter. / 560,92 ist nicht der Beschluss. / Politik und Märkte — der Dezember kann beides. | fr/en/es/it 8/8 均已译成读者语；与 core-de 逐字相同（content7.py `phrases` 第二元） |
| 14 | P7 页首说明句 | Alles auf dieser Seite steht auf Deutsch: Lektionen, Beispiele, Übungen und die Leserbriefe. Die Erklärungen sind kurz und einfach — sie gehören zum Leseniveau der Spalte. | fr: "Tout sur cette page est en allemand…"；en: "Everything on this page is in German…"；es/it 同 |
| 15–18 | P7「FEHLERKLINIK」4 条注释 | Das Verb steht an zweiter Stelle — auch wenn das Subjekt nicht am Satzanfang steht. / sinken (intransitiv) — senken (transitiv): Der Preis sinkt. Der Staat senkt den Preis. / Der Advent ist maskulin, nicht neutrum. Aber: das Adventswochenende. / die Steuer (Singular) — die Steuern (Plural): Einzahl und Mehrzahl nicht mischen. | fr/en/es/it 4/4 均已译；与 core-de 逐字相同（content7.py `clinic` 第三元） |
| 19 | P7「LESERBRIEFE」无来信说明 | Bis Redaktionsschluss sind keine echten Briefe oder Texte eingegangen — sie erscheinen in VOL.8. | fr: "Aucune vraie lettre ni aucun texte n'était arrivé à la clôture de la rédaction — ils paraîtront dans le VOL.8."；en/es/it 同 |
| 20 | P7「NOCH EIN WORT」 | «das Licht» (Seite 1): hell und warm, gegen die Dunkelheit. Drei Feste feiern es in dieser Woche. | fr: "« das Licht » (page 1) : clair et chaud, contre l'obscurité. Trois fêtes le célèbrent cette semaine."；en/es/it 同 |

**定性**：缺陷。理由：(1) SOP §3：讲解层（译注、词表注释、题干说明、答案简析）换母语发行时只译讲解层——这 20 串正是讲解层（引文释义、诊所注释、页首说明、写作邀约），不是核心层；(2) 本版其余讲解层全部是荷兰语（Uitleg 行、[Vul in]/[Beoordeel]、答案附录荷兰语括号注、P7 两栏目标题副行 "Letterlijk uit de artikelen…" 与 "Vier fouten die leerders vaak maken…" 均为荷兰语），这 20 串德语与本版自身框架自相矛盾——荷兰语栏目标题下挂着德语正文；(3) A2 读者正是靠 gloss/注释理解德语句子，未译等于该栏目的学习功能缺失；(4) 程序内先例一致：W49 de-nl/de-pt 与 W50 de-fr/en/es/it 共 6 版全部已译，本版与 W50 de-pt 为仅有的两个离群版（de-pt 同样未译，见本节末备注）。

**不属于 D-1 的相邻德语（已逐项排除）**：P7 三课正文（A2/B1/B2）、例句、练习题干、读者来信正文、"Diese Seite gehört der Sprache…" 首句、栏目标题（SÄTZE DER WOCHE / FEHLERKLINIK / LESERBRIEFE / NOCH EIN WORT / DER WERKZEUGKASTEN / "UND SIE?" 框题）、"Ein Beispiel der Redaktion!"、"Schreiben Sie uns Ihre Sätze…" 邀约句——以上在 fr/en/es/it 同样保留德语，属核心层，不计入。

**任务三项裁决**：

- **(a) P7 gloss 未译——构成缺陷。** 初步裁决成立：8 条 gloss（上表 #6–13）是 D-1 的一部分。content7.py `phrases` 8 条第二元与 core-de 逐字相同已核实；对照四兄弟版 8/8 已译、W49 de-nl/de-pt 曾译。
- **(b) P7 Fehlerklinik 4 条注释——与 gloss 算同一问题，不另计。** 4 条注释（上表 #15–18）与 gloss 同一根因（fan-out 漏译 P7 讲解块）、同一 SOP 依据（§3）、同一修复动作（一次 fan-out 补译 + 重渲染），故记为 D-1 的实例 #15–18，不单独立项。残留扫描另发现同一缺陷的 8 个实例（#1–5、#14、#19、#20），一并计入 D-1，共 20 串。
- **(c) F-2 Wrapped 口径——见 §2，撤回，不构成问题。**

**修复指向**：fan-out 层把 D-1 的 20 串译成荷兰语（可参照 W49 de-nl 译法与四兄弟版译法），重渲染后按 SOP §8.4 从头再做一轮全量校对。核心层无需改动。

**备注（de-pt 同病）**：W50 de-pt 同样未译 gloss 与 clinic（content7.py 逐字同 core-de）；另核实其 4 处 "Und Sie?"、P7 说明句、"Bis Redaktionsschluss…" 也留在德语。de-pt 属另一版的同类缺陷，由其校对轮次裁决，此处仅供协调员知悉，不计入本版问题。

### 非阻断记录（不计入问题清单）

- **K-1（KIT stale，非版面问题）**：本版 WEEKLY-KIT.md §8 TO-FILL 第 7 项仍写 "Bundesrat: date/result on the Haushaltsbegleitgesetz 2027 (not found in the checked sources)"——但日期（12 月 18 日）已在印刷版 P6 正文与 Q91 答案中（round 1 §8 第 4 项已要求更新，sync-B 未更新 KIT）。只改 KIT 文字，不动版面；随 D-1 修复一并更新为“日期已知：12 月 18 日（排期）；结果仍待 VOL.8”。
- **T-1/T-2（继承模板偏差，round 1 F-4 同款，不阻断）**：T-1：P8 完形/对话段 14.625pt、选项行 13.875pt，低于 §1.1 的 15.4pt 让步值（另：P8 题干实测 15.375pt，比 15.4pt 低 0.025pt）；T-2：P1 头条无首字下沉。两项与 core-de round 3 记录一致，全模板共有，交协调员统一处理；P8 卡目视清晰可读、无拥挤、无溢出，P8 最小字号实测 9.75pt 恰在 §1.1 下限。本轮不作为阻断项，仅记录。
- **Core ABSTRACT 10 倍错（不属本版）**：core-de ABSTRACT.txt（中文）"555.94 亿欧元" 应为 5559.4 亿欧元（555.94 Milliarden € = 5559.4 亿），按 core round 5 已知裁决由 12-02/06 填数轮统一修。本版荷兰语 ABSTRACT.txt 写 "555,94 miljard euro"，单位换算正确，无此问题。

## §2 F-2 裁决（任务项 c）：撤回——"bis etwa Mitte November" 不是问题

**原指控（round 1 F-2）**：P5 "Gezählt wird vom 1. Januar bis etwa Mitte November."（text.md:573、589；Q66 答案 B、Q80 答案 Richtig 均以此为据）与公开报道的 10 月底口径不符；证据为 wheniswrapped.com / jamwise.org 历史表所列 "around October 31 (reported)"（2020–2021 年有报道；2022–2024 年 "past October 31, exact date not published"）。

**本轮新鲜复核（2026-12-02 当日来源）推翻原指控**：

- 多家 2026-12-01/02 更新的来源一致称：Spotify 的统计窗口为 1 月 1 日至**大约 11 月中旬**，10 月 31 日截止是**过时的旧规则**。coingate（12-01 更新）："Spotify says Wrapped counts your listening from January 1 until about mid-November"、"Roughly mid-November, not October 31, which is an old rule that Spotify itself has said no longer applies"；designbeep："For the 2025 edition, Spotify said that Wrapped captured listening from January until mid-November"、"It does not give an exact cutoff day"；myunwrapped："in 2023 Spotify said Wrapped 'is still counting past Oct. 31'. The usual estimate now is around mid-November"；promptowy（德文版，12-01）："Erfasst werden Hördaten bis Mitte November"、"Einen taggenauen Stichtag kommuniziert Spotify nicht"；mystats.music："Spotify says Wrapped counts your listening from January 1 until mid-November"。
- 即：round 1 所据的 10 月 31 日口径是 2020–2021 年的历史数据，Spotify 自 2023 年起已明确统计延续到 10 月 31 日之后；2025 年版的官方口径即 1 月至 11 月中旬。本版句中的 "etwa"（大约）与 Spotify 不公布确切截止日的事实也一致。
- 其余 Wrapped 表述同步复核无误："Alle fünf Ausgaben seit 2021 erschienen an einem Mittwoch zwischen dem 29. November und dem 4. Dezember"（2021-12-01、2022-11-30、2023-11-29、2024-12-04、2025-12-03，均为星期三）✓；"tippen viele auf Mittwoch, den 2. Dezember — ausdrücklich eine Prognose, keine Bestätigung"——截至 2026-12-01，Spotify 仅于 11 月 30 日在 X 发 "2026 Wrapped drops soon" 预告，未公布日期，12 月 2 日为共识预测（多家 12-01 来源一致；截至本轮校对时 12-02 02:04 EST，尚无官方确认的上线消息，BuzzHerald "Drops Today" 为预测非确认）。本版 "voraussichtlich / Prognose, keine Bestätigung" 的措辞在截稿口径下准确。

**裁决**：F-2 撤回。Q66（B. Mitte November）与 Q80（Richtig）维持原答案，无需改动。本版 "bis etwa Mitte November" 四处（text.md:573、589、Q66、Q80）保留。

## §3 机械门禁（本轮独立重跑，全部通过）

| 门禁 | 本轮重跑结果 | 日志 |
|---|---|---|
| freeze diff（core-de SVG vs 本版 SVG） | rc=0；新增拉丁串 298 条（243 distinct，全为荷兰语讲解层，逐条目视）、新增 CJK 4 字符（均为 U+3000 表意空格）；与 sync-B verify3 的 freeze diff **逐集合相同**（新增/删除集合零差异），即所审 SVG 与 sync-B 产物无漂移；删除串即 §1 D-1 的残留扫描输入 | `scratch-de-nl-round2-cont/freeze-diff-nl.json/.log`；对照 fr/en/es/it：`freeze-diff-{fr,en,es,it}.json`；残留扫描：`residual_scan.py` + `residual-scan.txt` |
| freeze baseline | 未重跑（见注）：baseline 是构建者门（重跑核心构建），任务“不渲染”且 sync-B 已做 baseline verify3；校对员门为 diff，本轮已独立重跑 | — |
| p8 compare（core vs 本版 P8，150 题） | **CLEAN**；core 150 noted / edition 150 noted；missing=[] extra_count=0 uncertain=[] keydiff=[]；rc=0 | `scratch-de-nl-round2-cont/p8-compare-nl.json/.log` |
| occlusion_audit | 自检 OK（6 类 planted 全触发，干净对照静默）；**0 flags**；rc=0 | `scratch-de-nl-round2-cont/occlusion-nl.json/.log` |
| sweep_text_overflow（右缘 >1890 或 y>2690 或 left<0） | **de-nl 0 flags**（同批 pt/ru/ja 亦 0；TOTAL 0）；rc=0 | `scratch-de-nl-round2-cont/sweep-nl.log`（脚本复用 round 1 `sweep-proof1.py` 副本 `sweep-nl.py`） |
| print/web 文字层一致 | pdftotext 各 **46,884 字节，逐字节相同**；均为 8 页、1462.5×2025 pt | `scratch-de-nl-round2-cont/print.txt` / `web.txt` |
| P8 最小字号 | print 与 web PDF 第 8 页实测最小均为 **9.75pt**（PyMuPDF，337 spans）——恰在 §1.1 下限 ≥9.75pt | 本轮实测 |
| SVG 哈希 | 8 份与 KIT §5 所列 16 位前缀逐一相符（p1 c748d4ee…、p2 e2eeef95…、p3 8a7a23c5…、p4 61078b09…、p5 d1ba99c4…、p6 5d98e228…、p7 529e535f…、p8 8b2494c5…） | 本轮实测 |

注：freeze diff 的 298 条新增拉丁串中，round 1（旧核心/旧版）为 300 条、builder round 8 为 297 条；差值来自核心 fix1–fix4 同步后核心与本版同步变化后的净计数，不指示新问题（集合级与 sync-B verify3 完全一致已验证）。

## §4 全文通读与 150 题、日期核验（本轮独立重做 + 复用核实）

**通读**：本轮通读 text.md 全文 1186 行（wc -l 计 1185，末行无换行符；与 KIT §5 "1185 lines" 为同一文件），逐版精读德语拼写/变位/标点与荷兰语讲解层。除 §1 D-1 外未发现新的语言或内容问题；上一任校对员“全文已通读”的结论经本轮独立通读复核成立。

**150 题逐题重推**：题干 1–149 齐全（25–28、52–55、141–144 为配对题区间写法，无单独编号行；150 为开放写作题，题干无编号行）；答案附录 1–150 齐全（脚本核对集合 == 1..150，无缺失）。逐题按题面 + 原文 + 图表重推，**除 D-1（讲解层语言）与已撤回的 F-2 外，答案全部正确**；MUSTER 范文逐词数过，恰为 **100 词**。抽查要点与 round 1 一致（Q16 66,80；Q17 45,60；Q18 11.12；Q19 7 天；Q86–88 +3,80/+5/+9；Q100 3.500 kWh × (2,05−0,1) ct = 68,25 € 净额 ×1,19 ≈ 81 € 与正文一致；Q56–59 比较级、Q93–96、Q109–111、Q113–120、Q145–149 变位全部正确；Q39 B（36 + Schamasch）与正文一致）。"Sätze der Woche" 8 句逐字与正文一致、页码标注全部正确（P1/P3/P3/P2/P5/P4/P6/P6）；Fehlerklinik 4 组内容全部正确（仅注释语言未译，见 D-1）；目录页码/栏目名/级别与各页一致；"DIE WOCHE IN ZAHLEN" 三数与正文一致。

**日期全量校验**：脚本全量校验全文 "星期，日期" 全称配对与缩写日程（Mo 07.12. … So 13.12.、Fr 11.12.、Sa 12.12.、So 13.12.、Di 08.12.、Di/Mi 08./09.12.）——**零不符**。2026-12-10 确为星期四（`date -d`，Europe/Berlin）；Donnerstag 修复三处在位（text.md:187、205、245）；2026-12-18 确为星期五。

**Round 1 三项修复在位核实**：
- K-1 Donnerstag ×3 在位（text.md:187、205、245），"Mittwoch, dem 10. Dezember" 全文 0 处。
- F-1 Bundesrat 修复在位：P6 正文 "Der Bundesrat befasst sich am Freitag, dem 18. Dezember, mit dem Begleitgesetz — seine Zustimmung ist nicht nötig, er kann nur Einspruch einlegen."（text.md:721）；Q91 选项未变、答案附录已为 **91. A (de datum staat vast)**，与修复后正文一致。
- F-3 已修：text.md:919 "die Kerze = een kaars (van was)"。
- "555,94" 全文 16 处在位（其中 "555,94 Milliarden" 10 处）；"555,94 Milliarden Euro" 与 316:260、90 分钟终辩、+31,40 Mrd.（524,54→555,94）、560,92（Drucksache 21/9062，见 §5）全部一致。

## §5 事实新鲜核查（2026-12-02 当日来源复核）

除 §2（Wrapped）外，本轮新鲜复核的时效性事实如下；其余稳定事实沿用 round 1 的 2026-12-01 核查表（预算、月票、假期、赛程、手球、飞镖、圣诞市场、60% KI 工具、Lucia/Christkindlesmarkt、P6 图表、VOL.8 预告），截稿后无变化，未发现反证。

| 事实 | 本轮新鲜核查结果 |
|---|---|
| 联邦参议院 12 月 18 日审议 Haushaltsbegleitgesetz（P6 + Q91） | ✓ Merkur（经 baden24 2026-11-28 报道）与 rieder-enterprises 引述一致；2026-12-01/02 来源（deutsche-energien-partner、pedram-dadgar）仍列 "Bundesrat befasst sich laut ZfK spätestens am 18. Dezember"、"next plenary session is scheduled for 18 December 2026"；无推迟消息。2026-12-18 是星期五 ✓ |
| 560,92 Mrd. € 的定性（P6 "Wichtig…"段 + P7 引句） | ✓ 官方来源确认：Drucksache 21/9062（bundestag.de，20.11.2026）为 Haushaltsausschuss Beschlussempfehlung，§1 将 "555 435 744 000" 改为 "560 916 860 000"；bundestag.de hib："560,92 Milliarden Euro … 5,48 Milliarden Euro mehr als im Regierungsentwurf (21/7300)"；最终表决 555,94 Mrd. €（316:260）。"不是 Regierungsentwurf、是 Beschlussempfehlung、最终 555,94" 三段定性全部正确 |
| 德甲第 13 轮全部 9 场对阵、日期、开球时间 | ✓ bundesliga.com 第 13 轮页 + 多家赛程：周五 HSV–Schalke 20:30；周六 15:30 四场 + 18:30 Gladbach–Frankfurt；周日 Mainz–Freiburg 15:30、Hoffenheim–Bayern 17:30、Bremen–Leverkusen 19:30——与本版逐场一致 |
| Dschungelcamp：第 20 季、2027 年 1 月、首次 18 集、RTL 未确认任何候选人；Bild 点名 Michelle、Serkan Yavuz、Thomas Helmer（"unter anderem"） | ✓ prisma（12-01 更新）/rhein-wied-news/jux.news：18 集（Ad Alliance，"längste Staffel"）、1 月、RTL 未确认任何候选人；Bild 11 月 21–22 日点名 Michelle、Serkan Yavuz、Isabell Horn（另有 Thomas Helmer 等）；Serkan 11 月 22 日否认传闻，正文"未证实传闻"定性准确；"unter anderem" 措辞兜底 |
| Spotify Wrapped 2026 发布日预测 12 月 2 日（周三） | ✓ 截至 12-01 Spotify 未公布日期、仅 11-30 预告 "drops soon"；五届均在感恩节后星期三（11 月 29 日–12 月 4 日），2026 年感恩节 11 月 26 日→12 月 2 日为共识预测；截至本轮校对时无官方确认上线消息（见 §2） |
| 4,98 Mrd. € Steuermindereinnahmen（P6） | 沿用 round 1 核查（bundestag.de 11 月 27 日消息/NWB）；注：deutsche-energien-partner 12-01 页写 "rund 5,06 Mrd. €"，为约数/口径差异，不构成反证，不列为问题 |
| Chanukka 4.12（周五）–12.12（周六）、第八烛 11.12（周五）、第三将临期 13.12（周日） | ✓ 沿用 round 1（Hebcal 5787）+ 本轮日期脚本零不符 |

## §6 8 张卡面目检（逐张看过，无溢出、无遮挡、无压页脚）

- P1：刊头、VOL.7、日期带、头条、图片 + 图注 + 出处、Blitzquiz、页脚 "Pagina 1 van 8" 完整；无首字下沉（T-2）；"DAS WORT DER WOCHE" 释义德语在位（D-1 #1）。
- P2：三处 "Donnerstag, 10. Dezember" 均在渲染图上可见；其余版面干净；第三栏中部留白较大（继承版式，非缺陷）；"UND SIE?" 德语邀约在位（D-1 #2）。
- P3："Donnerstag, dem 10. Dezember" 正确；Chanukkia 图 + 图注 + 出处完整；"UND SIE?" 德语邀约在位（D-1 #3）。
- P4：赛程表、图片 + 图注、练习区完整；"UND SIE?" 德语邀约在位（D-1 #4）。
- P5：周计划表、Adventskalender 图 + 图注完整；"Gezählt wird vom 1. Januar bis etwa Mitte November." 在位（F-2，已撤回）；"UND SIE?" 德语邀约在位（D-1 #5）。
- P6：图表四档条形完整、数字框完整；"Der Bundesrat befasst sich am Freitag, dem 18. Dezember…" 句与 Q91 在位（F-1 已修）。
- P7：三栏课程、工具箱、读者来信、Sätze der Woche、Fehlerklinik、VOL.8 预告完整；Lesesaal 图 + 图注完整；P7 说明句、8 条 gloss、4 条诊所注释、无来信说明、NOCH EIN WORT 均德语在位（D-1 #6–20）；荷兰语栏目标题副行与德语正文并置，目视即见语言不一致。
- P8：A–H 全部练习 + MUSTER 范文 + 答案附录（1–150）完整；1905 足球图 + 图注完整；页脚 "Pagina 8 van 8" 干净；答案区字小但清晰可读（实测最小 9.75pt）。

## §7 交付物 SHA 与尺寸（本轮实测，与 KIT §5 一致）

- Print PDF `Die-Lucerna-VOL7-de-nl.pdf`：14,187,567 字节，SHA-256 `047f1e52995077d30cf892fad05e397249e9be4157ff44a683c243a546468e47`，8 页，1462.5×2025 pt，渲染于 2026-12-02 01:22 UTC。
- Web PDF `Die-Lucerna-VOL7-de-nl-web.pdf`：1,673,409 字节（<7 MB），SHA-256 `1c2bfa025e51a3219dc10a3c30474f8dcaf497f23227de9eef572f5088433e75`，8 页，渲染于 2026-12-02 01:24 UTC。
- Text export `2026-w50-de-nl.text.md`：45,900 字节，SHA-256 `6c4749ae82a993c2020129330558dc73ff4b36b3b97b52ac90f5e5a561690187`，1186 行。
- ABSTRACT.txt：一行、391 字节、无 ASCII 双引号、荷兰语，SHA-256 `16410f66eed7b30fe93720ea95aa4d66f4c577a0883837b546d059b635f15215`，与 KIT §5 一致；含刊名、Duits、A2–B2、150 oefeningen 与本期真实主题；"555,94 miljard euro" 换算正确 ✓。
- 图片出处：6 张印刷图（christmarkt、chanukkia、kopfball、christkind、lesesaal、fussball1905）逐张核对 `assets/CREDITS.md`，印刷图注与 CREDITS 所列逐字一致，均为 PD/CC0 ✓；未用三张（fussball、nikolaus、weihnachtsmarkt1930）未印刷 ✓。
- 家具：刊头 "Die Lucerna"、"DUITS WEEKBLAD VOL.7"、页脚 "TEKSTEN IN HET DUITS UITLEG IN HET NEDERLANDS"、页码 "Pagina N van 8"（荷兰语）全部正确；VOL.7 与 `tables.py vol 2026-w50` 台账一致 ✓。
- 正文中无内部标签（SOP/校对/core-de/cover/lint 等词只出现在 text.md 导出文件头一行，不在印刷内容中）。

## §8 下一步（给协调员）

1. Fan-out 层补译 D-1 的 20 串为荷兰语（P1 词释 1、P2–P5 写作邀约 4、P7 gloss 8 + 说明句 1 + 诊所注释 4 + 无来信说明 1 + NOCH EIN WORT 1；可参照 W49 de-nl 与 W50 de-fr/en/es/it 的译法），重渲染。
2. 同步更新本版 KIT §8 TO-FILL 第 7 项：Bundesrat 日期已知为 12 月 18 日（排期），结果仍待 VOL.8（非版面问题，随重渲染一并改）。
3. 按 SOP §8.4，修复后**从头再做一轮全量校对**（不得只抽查改动页），零问题方可定稿。
4. 提示：W50 de-pt 存在同类未译讲解层（gloss、诊所注释、写作邀约、P7 说明句、无来信说明均留德语），由其校对轮次裁决；本轮不代裁。

---
工作日志与门禁输出：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-nl-round2-cont/`（freeze diff ×5、残留扫描、p8、occlusion、sweep、文字层 print/web.txt、编号与星期校验日志、本报告对应的 WORKLOG.md）。
