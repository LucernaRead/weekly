# 校对记录 Round 4 — 2026-W50 · Deutsch × Japanese (2026-w50-de-ja)

- **校对员**：独立第四轮（fix2 后重校；从头完整做，不抄 round3 结论；round3 结论逐项独立复验）
- **校对时间**：2026-12-02 11:00–13:00 EST（fix2 渲染完成 2026-12-02 13:45–13:52 UTC 之后；事实核查为当日新鲜检索）
- **结论：定稿** — 本轮全量重校零新问题：R3-1 已修好（五层复核通过，见 §2）；fix1 的 21 处日译四层全在（见 §3）；core 同步 FIX1–FIX4 逐项在位（见 §4）；150 题逐题独立重推无错（见 §5）；全部日期星期 `date -d` 核实无误（见 §6）；核心事实逐项以公开来源当日新鲜核实，全部相符（见 §7，其中 Wrapped 预测当日应验、飞镖恰 9 名德国选手）；8 页逐页目检干净（见 §8）；全部标准门禁只读重跑全绿（见 §9）。M1、M2 仍在——均为核心继承的次要问题，按 round3 §1/§4 与 KIT §7 的既定裁定不单独阻本版定稿，仍待核心编辑裁定（见 §1、§10）。按 SOP §8.4，本轮即为零新问题的全量校对轮，本版可定稿。
- **校对范围**：全文 1185 行（text.md）逐行精读；150 题逐题独立重推；全部"星期 + 日期"配对逐项 `date -d` 核验；核心事实逐项查公开来源当日新鲜核查；8 张卡面逐张目检（本次 fix2 渲染的 cards/，1950px）；全部标准门禁只读重跑；日语讲解层审计（freeze-diff 与 round3 逐字节比对一致）；既往 fix 项源码/SVG/print/web/.text.md 五层复核。
- **只读核验**：未改任何版文件、未重渲染、未跑 insert.py、未 commit、未 push、未跑 lint --write、未手改 index.json、未取渲染锁、未 import content*.py（只读文本比对；freeze baseline 的 build-copy 在 scratch 内重跑，不动版文件）。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-ja-round4/`（门禁日志、PDF 门禁 JSON、R3-1/21 串验证脚本）。注：本轮开工时磁盘配额一度满（EDQUOT），scratch 目录 11:00 建失败、后重试建成；门禁脚本一度以 `/tmp/de-ja-r4` 为临时 scratch，完工后全部日志已归档进上述工作目录（gates-ja-r4.json 因配额波动暂留 /tmp，内容见 §9）。

## §0 产物核验（与 KIT §5 / FIX2-LOG §5 三产物逐字节一致）

| 产物 | 实测 | 结论 |
|---|---|---|
| Print PDF `Die-Lucerna-VOL7-de-ja.pdf` | 16,933,733 字节，SHA-256 `97996a5558140a82903b984019449d78441329db5f5ad02ee58ba02d13aeb407`，8 页，1462.5 × 2025 pt | 与 KIT 一致 ✓ |
| Web PDF `Die-Lucerna-VOL7-de-ja-web.pdf` | 2,007,540 字节（< 7 MB），SHA-256 `f211b84f347831dff2966daeaccf95f0215540199ffd8e1bd680b758cb193e04`，8 页 | 与 KIT 一致 ✓ |
| `.text.md` `2026-w50-de-ja.text.md` | 46,604 字节，1185 行，SHA-256 `17468b21e284bb851050b3f33f54c7ba0bd096aa365c98fca9312aa940f5d3bb` | 与 KIT 一致 ✓（fix2 无文字改动） |
| SVG | p3 `299b8b1e9ffd2bd4…`，其余 7 个与 KIT §5 一致 | 与 KIT 一致 ✓ |

## §1 问题总表

| 编号 | 位置 | 问题 | 性质 | 归属 |
|---|---|---|---|---|
| **无新问题** | — | 本轮全量重校未发现任何新问题（R3-1 已修好；150 题、日期、事实、版式、门禁全部通过） | — | — |
| M1（次要，仍在） | P4 赛程表 | 漏列瑞典一场（Fr 04.12. 18.00 Deutschland – Schweden）；正文与表下注均提及瑞典场 | 内容不一致；继承自 core-de（core 文本同缺）；本轮 print 目视 + 文本复核：表内 `Deutschland – Schweden` 0 行，"Schweden" 正文提及 7 处 | 核心编辑裁定；**不单独阻本版定稿**（round3 §1/§4、KIT §7 既定裁定；修法须经核心同步全部 de 版，本版不得单方面改表） |
| M2（次要，仍在） | P6 Q99 | 考了正文未引入的词 Mindestmaß（词框排除法可做对） | 教学弱项；继承自 core-de（core Q99 相同）；事实本身正确：欧洲最低标准确为 1 €/MWh = 0,1 ct/kWh（见 §7 预算核查，NWB 引用的法案原文即称"europäische Mindestmaß"） | 核心编辑裁定；**不单独阻本版定稿**（同上） |

## §2 R3-1 复核 — P3 练习 B 词框已完整在同一栏（已修好，五层通过）

- **目视（cards/p3-kultur.png）**：B 块在第 2 栏顶——标题「B　WÖRTER AUS DEM TEXT」、bridge「枠の中の言葉で補いなさい。」、词框两行「Adventskranz · Chanukkia · Schamasch · / Lichtträgerin · Prolog」、Q34–38 全部同在第 2 栏、自上而下连续；A 块（29–33）整栏在第 1 栏；C 块（39–42）在第 3 栏；D 标题 + 说明在第 3 栏底、Q43–46 在第 4 栏顶（与 core-de 同形，属继承版式）。round3 的缺陷形态（第 1 行在第 1 栏底、第 2 行孤悬第 2 栏顶压 Q34）已消除，无新断裂。
- **SVG 坐标（p3-kultur.svg，本轮实测，与 FIX2-LOG §7 一致）**：B 字母 x=538.5 y=1839.245（第 2 栏左缘）；标题片段 x=584.5 y=1839.245（同行，因「B　」前缀右移）；bridge x=538.5 y=1885.745；词框 1 行 x=538.5 y=1944.47；2 行 x=538.5 y=1971.47（27px 行距）；Q34「34.」x=610.5 y=2027.47（同栏）。四要素按栏归属全在第 2 栏。
- **print 与 web PDF 第 3 页（PyMuPDF 逐 span，两份坐标逐项一致）**：标题 x=438.4 y=1365.7、bridge x=403.9 y=1396.5、词框 1 行 x=403.9 y=1447.3、2 行 x=403.9 y=1467.6、Q34「34.」y=1507.4、Q34 题干 y=1528.7（= SVG ×0.75）。
- **源码**：`bslib4.py:106-118` `Flow.newcol()` 在位；`content34.py:101-105` 注释 + `e.newcol()` 在位；词框原串恰 1 处；`.text.md` SHA 与 fix1 轮一致（无文字改动）。
- **其余词框已验无同类问题**：P2 D 组（25–28 + a–d）完整在第 4 栏；P5 B 词框完整两行；P6 D 词框完整两行；P3 A/C/D 块无跨栏碎片。

## §3 fix1 验证 — R2-1 的 21 处日译四层全部在位（21/21，0 残留）

- **方法**：逐串在四处核验——SVG 文本、print PDF、web PDF、`.text.md`。本轮注意：PyMuPDF `sort=True` 整页子串搜索对 11 串假阴性（多栏交错），块级搜索对 10 串假阴性（PDF 换行在 CJK 串内插入空格）；正确口径是 round3 `verify21_r3.py` 的空白不敏感比对（strip 全部空白后全文档搜索），本轮以此重跑（`verify21_r4b.py`）：**21/21 四处全在**。
- **德语旧串**：0 处残留（SVG、双 PDF、.text.md 全查；刊头旧独立行已无，新行 `WÖCHENTLICH AUF DEUTSCH　毎週` 在位）。
- **目视复核**：8 张卡面逐张看过——P1 刊头 + 本周一词日译、P2–P5 UND SIE? 各 4–5 行日译、P7 导语日译、Sätze der Woche 8 条 gloss、Fehlerklinik 4 条释义、NOCH EIN WORT、LESERBRIEFE defer 句、Werkzeugkasten 6 条——全部在位、无溢出、无重叠（见 §8）。

## §4 core 同步 FIX1–FIX4 逐项复核（源码 + .text.md + SVG + print，全部在位）

| 项 | 内容 | 本轮核验 |
|---|---|---|
| fix1 | Mittwoch → Donnerstag ×3（P2 正文 :169、右栏框 :181、Achtung 句 :241） | content12.py 三处全为 Donnerstag；"Mittwoch + 10. Dezember" 0 处；其余 Mittwoch 均正确（12 月 9 日欧冠、12 月 2 日 Wrapped，均为星期三） |
| fix2 E1 | 560,92 新定性句 + P7 引句/gloss | P6 正文「Die Zahl 560,92 … ist nicht der Regierungsentwurf — sie stand in der Beschlussempfehlung des Haushaltsausschusses (Drucksache 21/9062). Beschlossen wurden 555,94 Milliarden Euro.」在位；P7 引句「Wer 560,92 zitiert, zitiert einen alten Stand.」在位（P6 正文 + P7 各 1 次）；gloss「560.92は決定額ではない。」在位 |
| fix2 E2 | Achtelfinale "wurde" → "wird" | 「Das Achtelfinale wird am 1. und 2. Dezember gespielt」恰 1 处；旧句 0 |
| fix2 E3 | Bundesrat 新句 + Q91 键 B → A | 「Der Bundesrat befasst sich am Freitag, dem 18. Dezember, mit dem Begleitgesetz — seine Zustimmung ist nicht nötig, er kann nur Einspruch einlegen.」在位；答案附录 91. A（日程は決まっている） |
| fix2 E4 | Pfeil gloss "Darts-Wurf" → 镖本身 | ja 版「der Pfeil — ダーツの矢」在位（JUGENDWÖRTER + Q75 答案注，共 2 处）；"Darts-Wurf" 全版 0 处；"Wurfpfeil" 0 处（该词为 core-de 德语 gloss 措辞，ja 版对应日译已在位） |
| fix3 | 手球 "spielte" → "spielt" | 「Deutschland spielt am Freitag, dem 4. Dezember, gegen Schweden」在位；content34.py 内 "spielte" 0 处（全版唯一 "spielte" 是 Q118 选项 C，与 core 相同） |
| fix4 | P5 boxtitle 24 → 23pt | content56.py:35 `p.text(..., "WRAPPED & DSCHUNGELCAMP", 23, ...)`；SVG 内 font-size="23" 恰 1 处；P5 卡面目视标题无右溢 |
| round1 V1 | FESTWÖRTER Lichtträgerin | 「die Lichtträgerin — 光をもたらす女性」在位（P3 FESTWÖRTER + 注 + 词框 gloss 一致） |
| round1 V3 | toolbox Kerze | 「die Kerze = ろうそく」在位（P7 Werkzeugkasten）；P1 bridge 词头「Kerze anmachen = ろうそくに火をつける」在位 |

## §5 150 题核对（本轮逐题独立重推，无错题）

- text.md 答案附录 150/150 全在（缺失 []）；p8 extract 150/150；p8 compare **CLEAN**（missing=[] extra=0 uncertain=[] keydiff=[]）。
- 逐题重推要点：Q1–10（dritte / 12.12. / 13.12. / 555,94 / 0,1 / Slowakei / B / C / A——560,92 为陷阱项 / C）✓；Q11–15（66,80 / 10.12. / 30.11. / 21.12. / 13.12.）✓；Q16–20（66,80 / 45,60 / 11.12. / 7 / 1.257）✓；Q21–24（B/A/B/A）✓；Q25–28 配对 b/d/a/c ✓；Q29–33（R/F/R/F/R）✓；Q34–38（Adventskranz / Chanukkia / Schamasch / Lichtträgerin / Prolog）✓；Q39 B（36 + Schamasch）✓；Q40–42（A/C/A）✓；Q43–46 成句（动词第二位、受动态）✓；Q47–51（B/C/B/A/C）✓；Q52–55 b/d/a/c ✓；Q56–59 mehr/später/früher/mehr ✓；Q60–64（A/B/C/A/C）✓；Q65–69（A/B/B/B/B）✓；Q70–75（Wrapped / Top-Künstler / Prognose / Gerücht / Session / Pfeil）✓；Q76–79 sollen ×4 ✓；Q80–82（R/F/R）✓；Q83–88 图表 A/C/B/B/B/A ✓；Q89–92（A/B/A/C）✓；Q93 wurde / Q94 ob / Q95 sucht / Q96 beginnt ✓；Q97–100（Haushalt / Stromsteuer / Mindestmaß（M2，词框排除法）/ Kilowattstunden 复数）✓；Q101–104（leuchtet / an / Kerzen / A）✓；Q105–108（Adventskranz / Weihnachtsmarkt / Stromsteuer / A）✓；Q109 soll / Q110 würde / Q111 ob 句 / Q112 B ✓；Q113–120（A/A/A/B/A/A/A/B）✓；Q121–128（B/B/C/B/A/B/B/B）✓；Q129–132（A/B/B/A）✓；Q133–136 成句 ✓；Q137–140 改写（含 Q139 主动句 "Der Staat senkt die Stromsteuer 2027 auf 0,1 Cent."）✓；Q141–144 b/c/d/a ✓；Q145–149 A/B/A/A/A ✓；Q150 开放题 ✓。
- MUSTER 范文独立重数 = **100 词整**（脚本重数，与"(100語)"标注相符）。
- 数学复核：63 + 3,80 = 66,80；3,80 × 12 = 45,60；49 → 58（+9）、58 → 63（+5）、63 → 66,80（+3,80）；13.12 − 2 天 = 11.12；20.12 − 13.12 = 7 天；555,94 − 524,54 = 31,40；3500 × 1,95 ct × 1,19 ≈ 81,22 €；13.12 至 24.12 为 11 天 ✓。
- P7 金句 8 句逐字出自本期正文，页码标注（S.1/S.3/S.3/S.2/S.5/S.4/S.6/S.6）全部正确 ✓（逐句与正文比对）。
- P1 IN DIESER AUSGABE 页码与级别（S.2–S.8）与 KIT §1 一致 ✓；"3ページ参照""3ページと7ページ参照"与词条实际位置一致 ✓。

## §6 星期 + 日期（`date -d`，Europe/Berlin 实测，全部正确）

So 13.12. / Sa 12.12. / Fr 11.12. / Do 10.12. / Fr 04.12. / Fr 27.11. / Di 08.12. / Mi 09.12. / Mo 30.11. / Mo 21.12. / So 29.11. / So 06.12. / So 20.12. / Mi 02.12. / Di 01.12. / Mo 07.12. / Fr 18.12. / Mi 23.12. / Do 24.12. / So 2027-01-03（飞镖决赛日）；文中全部"星期 + 日期"配对与之相符；P5 周计划 Mo 07.12.–So 13.12. 全对；P2 圣诞假期分组（21.12. 五州 / 23.12. 十州 / 24.12. 巴伐利亚）与 KMK 日历一致（见 §7）。

## §7 事实新鲜核查（2026-12-02 当日新查，全部与正文相符）

- **Spotify Wrapped 2026（预测当日应验）**：本轮核查时 Wrapped 已于今日（周三 12 月 2 日）上线——与正文预测的分毫不差（"tippen viele auf Mittwoch, den 2. Dezember"）。正文按 11 月 30 日截稿口径写作"Spotify hat bis jetzt kein Datum genannt… ausdrücklich eine Prognose, keine Bestätigung"，诚实；P5 周计划"Mi 09.12. Spotify Wrapped (Prognose: 2. Dezember — schon da?)" 的设问现已有肯定答案，无需改文（预测已应验，且刊期 12 月 7–13 日读者打开时 Wrapped 早已上线，文中"schon da?"正相呼应）。另核：2021 年以来五届均为星期三（2021-12-01、2022-11-30、2023-11-29、2024-12-04、2025-12-03），口径"1 月 1 日至 11 月中旬左右"与 Spotify 官方口径一致。
- **E1 预算**：Bundestag 2026-11-27 通过，90 分钟终辩，555,94 Mrd.、316:260、无弃权、较 2026 年 524,54 Mrd. +31,40 Mrd.；Drucksache 21/9062 将 555,435,744,000 改为 560,916,860,000（委员会建议，非政府草案）；NWB 证实 Haushaltsbegleitgesetz 同日三读通过，Stromsteuer 20,50 → 1 €/MWh（住户 2,05 → 0,1 ct/kWh，含增值税约 2,3 ct）、仅至 31.12.2027、减收 4,98 Mrd.；Zuckergetränkesteuer 自 2028-01-01（25/30/35 Cent/L）；Spirituosensteuer +20%（Schaumweinsteuer 上调取消）；Bundeszuschuss zur gesetzlichen Rentenversicherung 进一步削减；Bundesrat 12 月 18 日处理该法（Merkur 同）。P6 改写句每个分句均准确 ✓。注：某低权重聚合站 FAQ 写"Der Bundesrat muss noch zustimmen"，与正文"seine Zustimmung ist nicht nötig, er kann nur Einspruch einlegen"相左——后者符合该法 Einspruchsgesetz 的定性及 NWB/Merkur 报道，不采信前者。
- **Deutschlandticket**：63 → 66,80 €（2027-01-01 起）；49（2023-05）→ 58（2025-01）→ 63（2026-01）；2027 年起指数机制；bahn.de 官方：10 月 15 日前签约者须 11 月 30 日前同意调价（否则 12 月 31 日终止）、每月 10 日前可解约——全部相符 ✓。
- **德甲 13 轮**（12 月 11–13 日）：HSV–Schalke 周五 20:30；周六 15:30 Paderborn–Elversberg、Köln–Leipzig、Stuttgart–Union、Dortmund–Augsburg；周六 18:30 Gladbach–Frankfurt；周日 15:30 Mainz–Freiburg、17:30 Hoffenheim–Bayern、19:30 Bremen–Leverkusen——全部相符（bundesliga.com / DFB Datencenter）；11 轮后积分榜（多特 24、拜仁 23、弗赖堡 23、莱比锡 22、勒沃库森 22）与 DFB 表一致 ✓。
- **欧冠 6 轮**：Bayern–Slavia 周二 12 月 8 日 21:00 CET、Man Utd–Leipzig 同日、Dortmund–Inter 周三 12 月 9 日、Stuttgart–Lille 同日 ✓；5 轮后积分（多特 10、拜仁 8、斯图加特 7、莱比锡 6）✓。
- **手球女欧 F 组**：布拉迪斯拉发；德国–瑞典 周五 12 月 4 日 18:00、德国–塞尔维亚 周日 12 月 6 日 18:00、斯洛伐克–德国 周二 12 月 8 日 18:00；前二进卡托维兹主轮；半决赛 12 月 18 日、决赛 12 月 20 日；队长 Antje Döll ✓（佐证 M1 是真实遗漏：瑞典场确实存在）。注：ran.joyn.de 一处把塞尔维亚场写作 15:30，但 kicker 赛程表、teamdeutschland.de、Dyn 均为 18:00，正文 18:00 成立。
- **飞镖世锦赛**：2026-12-11 周五开幕、2027-01-03 周日决赛、Alexandra Palace Great Hall（首次；每场 5,000+ 观众——3,200 为旧 West Hall 数）、首场晚场 19:00 GMT = 20:00 MEZ、Littler 卫冕、**恰 9 名德国选手**（Schindler、Springer、Pietreczko、Clemens、Hopp、Wenig、Klose、Krohne、Weber，历史纪录）——正文"mindestens neun"准确 ✓；抽签 11 月 30 日 ✓。
- **冬季两项**：Le Grand-Bornand 12 月 10–13 日（周四女冲刺、周五男冲刺、**周六 12 月 12 日 12:15 女追逐 / 14:45 男追逐**、**周日 12 月 13 日 12:15 女集体出发 / 14:45 男集体出发**）——P4 赛程表"So 13.12. 12.15 Massenstart Frauen"与 P5 周计划"Sa 12.12. Verfolgung in Le Grand-Bornand"均准确；"die ersten Massenstarts"指本赛季首个集体出发站（霍赫菲尔岑 12 月 4–6 日无集体出发）✓；霍赫菲尔岑结果待出 ✓。
- **光明节 2026**：12 月 4 日傍晚开始、12 月 12 日夜结束；第 8 支蜡烛 12 月 11 日点燃；36 支 + shamash（1+…+8=36）；两个安息日（"This year Chanukah has two Shabbatot"）✓。
- **圣诞假期**：KMK 日历——12 月 21 日五州（Hamburg、Mecklenburg-Vorpommern、Saarland、Sachsen-Anhalt、Schleswig-Holstein）、12 月 23 日十州、12 月 24 日巴伐利亚——与正文逐字相符 ✓。
- **圣诞市场排名**：Ferienwohnungen.de 分析——Nürnberg 1.345、Aachen 1.257、Erfurt 1.236（每 1,000 居民 Google 搜索量，2025 年 11–12 月数据），正文 caveat（"sie zeigen Suchinteresse, keine Besucherzahlen"）与来源口径一致 ✓。
- **60% KI-Tools**：Google Shopping Report 2026（Ipsos 受 Google 委托，n=4,095）——"Rund 60 Prozent … hätten beim Weihnachtseinkauf aktiv KI-Tools oder KI-gestützte Suchfunktionen genutzt"；Google 官方博客同句。注记：该调查实地为 2025 年 10 月–2026 年 1 月（上一季），Google 以 2026 年图景发布；正文措辞与 Google 官方博客逐字一致，不构成错误，记为口径注记（见 §10）。
- **Dschungelcamp 2027**：第 20 季、2027 年 1 月、首次 18 集（"längste Staffel ever"）、RTL 未确认任何候选人；Bild 点名 Michelle、Serkan Yavuz、Thomas Helmer（均为 "soll" 未证实；Serkan 11 月 22 日据报否认）✓；正文"unter anderem"留有余地，12 月 2 日新增传闻名（Isabell Horn 等）不影响正文准确性。
- **其余**："Der Kater mit Hut" 德国上映 2026-12-10 周四、首部动画长片 ✓；iPhone 18 Pro 为真实在售产品（2026-09-09 发布），"Oft gesucht"（Google 博客 top 3：PlayStation 5、iPhone 18 Pro、Nintendo Switch 2）写法可成立 ✓；DFB-Pokal 八分之一决赛 12 月 1–2 日、四分之一决赛 2027 年 2 月 2–3 日及 9–10 日 ✓。

## §8 8 版逐版看图（本次 fix2 渲染的 cards/，1950px，逐张目检）

- **P1**：干净，无溢出/重叠/压页脚；图片 + 出处无误；fix1 #1/#2 在位（刊头「毎週」、本周一词日译）；T-1（无首字下沉）仍在，见 §10。
- **P2**：干净；UND SIE? 日译 5 行在框内无溢出；练习区无重叠；Q25–28 配对表完整。
- **P3**：**R3-1 已修好**（见 §2）；其余干净：FESTWÖRTER、注、图片 + 出处、UND SIE? 日译 4 行均在位；D 块标题在第 3 栏底、Q43–46 在第 4 栏顶（与 core 同形）。
- **P4**：干净；UND SIE? 日译 4 行在位；赛程表目视确认 M1（无瑞典行，有塞尔维亚/斯洛伐克行）；手球句现在时、DFB 未来时在位。
- **P5**：干净；UND SIE? 日译 4 行、JUGENDWÖRTER、词框两行完整；周计划日期全对；图片 + 出处无误；WRAPPED & DSCHUNGELCAMP 标题无右溢（fix4 在位）。
- **P6**：干净；图表比例正确（49/58/63/66,80 柱形递增）；D 词框完整两行；Q99 在位（M2）。
- **P7**：干净；fix1 全部在位——Werkzeugkasten 6 条日译、LESERBRIEFE defer 句日译、NOCH EIN WORT 日译、Sätze der Woche 8 条 gloss、Fehlerklinik 4 条释义、导语日译；图片 + 出处无误；无溢出/重叠。
- **P8**：干净；综合卷、MUSTER（100語）、答案附录 1–150 完整可读，无溢出/压页脚；页头 "SCHLUSSTEST 最終テスト Alle Antworten unten auf dieser Seite 答えはこのページの下部" 在位。

## §9 门禁结果（本轮只读重跑，日志见 scratch-de-ja-round4/）

| 门禁 | 结果 |
|---|---|
| freeze baseline（本版源码重跑） | **8/8 SVG 逐字节一致**，rc=0 |
| freeze diff（core-de SVG vs 本版 SVG） | rc=0；新增 CJK **2383** 字、新增拉丁串 **195** 条；**与 round3 的 freeze-diff JSON 逐键逐值完全一致**（含 removed 串多重集）——round3 的 292 条移除串全部分类结论继续成立，无新增德语正文、无德语正文被删 |
| p8 extract / compare | **150/150；CLEAN**，missing=[] extra=0 uncertain=[] keydiff=[] |
| occlusion_audit | 自检 OK；**0 flags** |
| boxtitle_check | 31 标题、322 正文行；**0 DEFECT、0 OBSERVE、0 marginal** |
| spill_sweep | 32 框、82 候选；**0 SPILL、82 OBSERVE** |
| sweep_text_overflow_de | **0 flags** |
| print/web 文字层 | pdftotext 各 47,862 字节，**逐字节一致**；PyMuPDF 位置排序提取 P1–P7 一致、P8 差 5 个空格（web 19,765 vs print 19,760 字符——webpdf.py 跨度边界空白 artifact，往轮同状；SOP 附则四口径为 pdftotext，通过，非问题） |
| P8 最小字号 | 题干区最小 **9.75pt**，整页最小 9.75pt——恰为 §1.1 下限 |

## §10 继承与已知（不计入新问题）

- **M1、M2**：见 §1——核心继承，次要，仍在，待核心编辑裁定；按 round3 与 KIT 既定裁定不单独阻本版定稿。
- **T-1（P1 无首字下沉）、T-2（P8 字号低于阶梯）**：见 round2 §4，本轮复验仍在，继承自核心模板，待协调员联合裁定。
- **手球句 core 措辞差异**（本版 "die Ergebnisse stehen noch aus" vs core "die Ergebnisse erscheinen in VOL.8"）：de-en/es/fr/it 四版 B 版全部同为前者，事实一致，版内无矛盾，非问题。
- **F-2（Wrapped 口径）驳回**：本版 "vom 1. Januar bis etwa Mitte November" 与 Spotify 官方口径逐字相符；2026 年发布日预测已于今日应验（周三 12 月 2 日），正文全程标注为预测。
- **de ABSTRACT 10 倍错不在本版**：本版 ABSTRACT.txt 为 "5559.4億ユーロ"，正确；错误在 core-de（见 round2 §4）。ABSTRACT.txt 与 KIT §5 逐字一致。
- **60% KI-Tools 口径注记**：数字出自 Google Shopping Report 2026（Ipsos 调查实地为 2025 年 10 月–2026 年 1 月），Google 官方博客以同一措辞发布；正文与之一致，非问题，仅记注。
- **9 项 TO-FILL**（德甲 12 轮、DFB 杯、欧锦赛、Wrapped、飞镖抽签、霍赫菲尔岑、Bundesrat 结果、读者来信、12 轮后积分榜）正文均以"stehen noch aus — sie erscheinen in VOL.8"披露，未编造结果；VOL.8 预告承诺与之一致。其中 Wrapped 与飞镖抽签（11 月 30 日）已在核查当日出结果，但截稿口径诚实，无需追改。
- **图片**：6 张印刷图出处与 `assets/CREDITS.md` 逐一核对（christmarkt PD、chanukkia CC0、kopfball PD、christkind PD、lesesaal PD、fussball1905 PD），印刷 credit 与卡面一致；未用图 3 张未印。
- **P6 票价图表注**为"PREIS-ENTWICKLUNG NACH ANGABEN DES DEUTSCHLANDTICKETS"；81 € 标注为例算、非官方数。

## §11 结论

**定稿。** 本轮为 fix2 后的从头全量校对：R3-1 已修好并经五层复核；fix1 21 串、core FIX1–FIX4 全部在位；150 题、日期、事实、8 页目检、全部机械门禁均通过；零新问题。M1、M2 为核心继承的次要问题，按既定裁定不单独阻本版，由核心编辑裁定、核心改后同步全部 de 版；若核心决定不改，须书面裁决记入 KIT。
