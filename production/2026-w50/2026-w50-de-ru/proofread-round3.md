# 独立校对报告 · 第 3 轮（重派）— 2026-W50 德语 × 俄语版 (VOL.7)

- 刊期：2026-12-07–2026-12-13 · VOL.7 · 8 版 · 150 题
- 校对员：独立校对员（第 3 轮，重派），2026-12-02（UTC 约 13:35–14:05）
- 派单：第十五任恢复协调员（2026-12-02 13:35 UTC）补空出的槽位
- 核验对象：fix1 重渲染后的产物（`production/2026-w50/2026-w50-de-ru/`）——三产物 SHA-256 与任务书、FIX1-LOG §4、KIT §5 **逐字一致**，核对的是 fix1 新版，非 round2 的旧版：
  - print PDF `Die-Lucerna-VOL7-de-ru.pdf` 14,403,856 B、`0af62163451a0f9d5285e679bd767cce5bbf8ade94b6c96af6cd2023c43f7f8a`
  - web PDF `Die-Lucerna-VOL7-de-ru-web.pdf` 1,786,587 B（< 7 MB）、`412dc2e503d16a71d1896e2230ce999de1d438aa18b7efda1fb024de60b7482c`
  - `.text.md` 50,490 B、1185 行、`8e7f1a254fa1921ebdc3e43633fb292f30338d1e107ef90d76836f8752703a74`
- 依据：SOP 全文（本地版，commit 1462daca，git fetch 失败故以本地版为准）；round1/round2 报告、FIX1-LOG、DE-FIX2-SYNC-CHECK 仅作待复核项清单，不作证据——本轮全部结论均为独立重测
- Scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-ru-round3/`（本轮门禁日志 `gates-round3b.log`、freeze 差分 `freeze-diff-{ru,fr,en,es,it}-round3b.json`、残留扫描 `residual-scan-round3b.txt`、答案比对 `answers-check-b.txt`、五层核验 `five-layer-source-b.txt` 均存于此）
- 说明：只校对，不改源码、不渲染、不跑 `lint --write`、不碰 index.json、不 commit、不 push。freeze baseline 未重跑（它须重跑构建，即渲染，任务明令不渲染；但本轮实测 8 张 shipped SVG 的 SHA 与 fix1 baseline 8/8 验证过的哈希逐字节相同，故 baseline 结论随产物原样成立，见 §6）。**另注**：本轮进场时该路径已有一份同日 07:47–08:30 的 round3 报告（亦为定稿结论）；本次重派为从头独立重验，不复述其结论——门禁、答案比对、残留扫描、卡面目检、事实新鲜核查均为本轮自跑自查（日志后缀 round3b），结论与之相同。

## 结论：定稿（零问题）

**本轮全量重校零问题。**fix1 的 21 处改动（R2-1、R2-2、残留补译 R-1–R-12）全部落位且正确；fix2/fix3（E1–E4、fix3 spielt、fix4 23pt）源码/SVG/print/web/.text.md 五层全部在位、旧串全部为 0；150 题逐题重推全部正确；日期星期全对；事实逐项新鲜核查无过期（Spotify Wrapped 预测于本轮进行中兑现，见 §4）；8 版逐版目检无溢出/遮挡/截断；机械门禁独立重跑全绿；俄语讲解层残留扫描 0 残留（仅 2 个已裁定的 P4 误报片段，见 §7）。

按 SOP §8 第 4 条，一整轮全量校对零问题即定稿。**本版定稿，可交付。**

---

## §1 fix2/fix3/fix4 五层核验（源码 / SVG / print / web / .text.md）

方法：源码 grep（行号以字符串为准；绝未 import 任何 content*.py）+ SVG 文本归一化抽取 + print/web pdftotext（default 与 -layout 双模式，空白归一化）+ `.text.md` 全文 grep。SVG 与 PDF 的个别整句 0 命中均为栏间穿插/换行切分所致（见注），非缺失。

| 项 | 源码 | SVG（归一化） | print（flat 归一化） | web | .text.md | 旧串 |
|---|---|---|---|---|---|---|
| fix1 Donnerstag ×3 | content12.py:169/:181/:241 ✓ | p2 2× + p3 1× ✓ | 2× + 框题 1× ✓ | 同 print ✓ | 3× ✓ | `Mittwoch, dem 10. Dezember` 全层 0 |
| E1 Beschlussempfehlung / Drucksache 21/9062 | content56.py:157 ✓ | p6 各 1× ✓ | 1× / 0×（栏间穿插，见注） | 同 print ✓ | 各 1× ✓ | `aus dem Entwurf ist falsch` / `Wer den Entwurf zitiert` 全层 0 |
| E1 新引句 | content7.py:121 `Wer 560,92 zitiert…` + 俄 gloss `560,92 — это не решение.` ✓ | p7 1× ✓ | 1×（flat 计 2× 含 P6 原文） | 同 print ✓ | 2× ✓ | — |
| E2 wird | content34.py:151 `wird am 1. und 2. Dezember gespielt` ✓ | p4 1× ✓ | 1×（归一化后） | 同 print ✓ | 1× ✓ | `wurde am 1. und 2. Dezember gespielt` 全层 0 |
| E3 18. Dezember | content56.py:160 `Der Bundesrat befasst sich am Freitag, dem 18. Dezember…` ✓ | p6 1× ✓ | 2×（含赛程注半决赛 18.12.） | 同 print ✓ | 2× ✓ | `muss sich noch mit dem Begleitgesetz befassen` 全层 0 |
| E3 Q91 键 A | content56.py:253–254（core）键 A，注 `Der Termin steht fest`；本版 p8 extract 实测 `91 -> 'A'` ✓ | p6 选项 A 1× ✓ | 1×（归一化后） | 同 print ✓ | 行 823 题干 + 行 1177 答案 `91. A (дата назначена)` ✓ | `Ein Termin steht noch nicht fest` 仅剩题干选项 B（预期，未改题干） |
| E4 der Pfeil | core content56.py:45/:123 `der Pfeil — der Wurfpfeil`；本版 content56.py:45 `der Pfeil — дротик`、:123 `Pfeil` / `дротик`（读者语形态，语义同）✓ | p5 `der Pfeil` 1×、`дротик` 2×（p5 + p8）✓ | `дротик` 2× | 同 print ✓ | `дротик` 2× ✓ | `Darts-Wurf` 全层 0；`Wurfpfeil` 本版 0×（预期：俄语版词框译作 дротик，见 §8） |
| fix3 spielt | content34.py:150 `Deutschland spielt am Freitag, dem 4. Dezember…` ✓ | p4 1× ✓ | 0×（栏间穿插，见注） | 同 print ✓ | 1× ✓ | `spielte am Freitag` 全层 0；`spielte` 全版仅剩 Q118 选项 C（见 §2） |
| fix4 框题 23pt | content56.py:35 `WRAPPED & DSCHUNGELCAMP`, 23 ✓（core 同为 23，fix4 stand） | p5 `font-size="23"` 1× ✓ | — | — | — | — |
| 560,92 计数 | — | 6×（p1 1 + p6 3 + p7 2） | 6× | 6× | 6× | — |

注（栏间穿插）：print -layout 文本中 `Drucksache` 与 `21/9062` 分处相邻两行、`Der Bundesrat befasst sich am` 与 `Freitag, dem 18. Dezember, mit dem` 分处相邻两行、`Deutschland spielt am Freitag…` 被他栏文本隔开——SVG 归一化文本与 `.text.md` 均含整句，属 PDF 文本提取的栏间穿插伪影，非缺失（与 DE-FIX2-SYNC-CHECK 的核查结论一致）。

## §2 fix1 逐项重验（21 处，全部通过）

### R2-1 — P7「SÄTZE DER WOCHE」8 条 gloss 译俄

源码 `content7.py:115–122`（`phrases` 第二元）+ P7 卡 + `.text.md` 行 949–991 三重核实：8 条引句德语原文不动、页码标注 `Seite N · A2/B1/B2` 不动，gloss 全为俄语；旧德语 gloss 串在 `content*.py` 中 0 残留。8 句引句逐字出自本期正文（P1/P3/P3/P2/P5/P4/P6/P6），页码标注 Seite 1/3/3/2/5/4/6/6、级别 A2/A2/A2/A2/B1/B1/B2/B2 全部正确。译名与本版既有译法一致（`Люсия`、`свеча`、`решение`）。

| # | 俄语 gloss（在版） |
|---|---|
| 1 | Воскресенье, когда горит третья свеча. |
| 2 | Адвент, Ханука и Люсия празднуют свет. |
| 3 | Адвент означает: кто-то придёт. |
| 4 | Билет дорожает: 66,80 евро вместо 63 евро. |
| 5 | Wrapped — это личное, и всё же им делятся все. |
| 6 | Дальше проходят только две лучшие команды. |
| 7 | 560,92 — это не решение. |
| 8 | Политика и рынки — декабрь может и то, и другое. |

### R2-2 — P4 手球句恢复核心原文

- 源码 `content34.py:150` 与 P4 卡、`.text.md` 行 427 三重核实：`… gegen Serbien (18 Uhr) — die Ergebnisse erscheinen in VOL.8.`，与 core-de `.text.md` 逐字相同 ✓
- `.text.md` 全文 `die Ergebnisse stehen noch aus` 为 **0 处**（仅剩三处合法 `stehen noch aus`：MD12 句、Hochfilzen 句、赛程注——均非该句）✓
- 同页赛程注、DFB 句、Hochfilzen 句未动 ✓

### 残留补译 R-1–R-12（逐项核实：源码 + `.text.md` + 卡面）

| # | 位置 | 核实 |
|---|---|---|
| R-1 | P1「DAS WORT DER WOCHE」释义 | `content12.py:110` 俄语在位；卡面 P1 右栏可见 ✓ |
| R-2 | P2「UND SIE?」邀约 | `content12.py:204` 俄语在位；P2 卡可见 `А вы? У вас есть Deutschlandticket? …` ✓ |
| R-3 | P3「UND SIE?」邀约 | `content34.py:65` 俄语在位；P3 卡可见 ✓ |
| R-4 | P4「UND SIE?」邀约 | `content34.py:162` 俄语在位；P4 卡可见 ✓ |
| R-5 | P5「UND SIE?」邀约 | `content56.py:56` 俄语在位；P5 卡可见；`самый слушаемый артист` 沿用 P5 词表既有译法 ✓ |
| R-6 | P7 页首说明句 | `content7.py:15` 俄语在位；P7 卡首行可见，两行收进版式 ✓ |
| R-7 | P7 诊所注释 1 | `content7.py:140` `Глагол стоит на втором месте — …` ✓ |
| R-8 | P7 诊所注释 2 | `content7.py:141` `sinken (непереходный) — senken (переходный): …` ✓ |
| R-9 | P7 诊所注释 3 | `content7.py:142` `Der Advent — мужского рода, а не среднего. Но: das Adventswochenende.` ✓ |
| R-10 | P7 诊所注释 4 | `content7.py:143` `die Steuer (единственное число) — die Steuern (множественное число): …` ✓ |
| R-11 | P7 无来信说明 | `content7.py:87` `К моменту сдачи номера настоящих писем и текстов не поступило — они появятся в VOL.8.` ✓ |
| R-12 | P7「NOCH EIN WORT」 | `content7.py:106` 缩短版俄语在位；P7 卡实测 **3 行**，与德语原文行数相同，spill 复测 0 SPILL（见 §6）；P1 释义（R-1）保留完整句 ✓ |

12 条德语旧串在 `content*.py` 中 grep 为 0。P7 三栏课程正文、例句、FALSCH/RICHTIG 句对、读者来信例文、邀稿句、`IN DER NÄCHSTEN AUSGABE` 仍为德语——与 fr/en/es/it 四版一致，核心层，不动 ✓。P7 导语首句 `Diese Seite gehört der Sprache: …` 保留德语——四版均保留，核心层 ✓。

---

## §3 150 题逐题重推（全部正确）

方法：`.text.md` 全文通读（1185 行）逐题对题面/原文/图表验算 + `p8.py extract` 印刷键 150 条 × 答案附录（行 1153 起）逐条直比 0 错配；MUSTER 空白切分重数 **100**，与标题一致。

- **P1 Q1–10**：dritte / 12.12 / 13.12 / 555,94 / 0,1 / die Slowakei / B / C / A / C ✓
- **P2 Q11–28**：66,80 Euro / 10.12 / 30.11 / 21.12 / 13.12；算术 63+3,80=66,80、3,80×12=45,60、13.12−2 天=11.12、20−13=7 天、Aachen 1.257；配对 b/d/a/c（Abo=月票、kündigen=解约、zustimmen=同意、Suchanfrage=搜索提问）✓
- **P3 Q29–46**：R/F（29 R、30 F、31 R、32 F、33 R）；词 34–38；39 B（36+Schamasch）、40 A、41 C、42 A；句序 43–46 动词第二位/被动态 ✓
- **P4 Q47–64**：47 B（So 13.12 17:30）、48 C（Dortmund 24 分居首）、49 B（10 分）、50 A、51 C（mindestens neun）；配对 52–55 b/d/a/c；比较级 56–59 mehr/später/früher/mehr（24>23、17:30>15:30、飞镖 11.12 早于顶赛 13.12、10>8）；时刻 60–64 A/B/C/A/C ✓
- **P5 Q65–82**：65 A（2.12）、66 B（Mitte November）、67 B（18）、68 B（keinen einzigen）、69 B；词 70–75；sollen 句 76–79；80 R、81 F（Januar 2027）、82 R ✓
- **P6 Q83–100**：图表 83–88（49/63/66,80、+3,80/+5/+9）；89 A（555,94）、90 B（2,05）、91 A（Termin steht fest，18.12）、92 C（27.11）；语法 93 wurde、94 ob、95 sucht、96 beginnt；97–100 Haushalt/Stromsteuer/Mindestmaß/Kilowattstunden ✓
- **P7 Q101–112**：101 leuchtet、102 an、103 Kerzen、104 A；105–108 Adventskranz/Weihnachtsmarkt/Stromsteuer/A；109 soll、110 würde、111 ob 从句动词居末、112 B ✓
- **P8 Q113–150**：完形 113–120（A/A/A/B/A/A/A/B；116 B `schaut`——主语 Lena 单数，A `sehen` 为复数形故错；118 A `spielt`——C `spielte` 为过去时故错，全版仅剩的 `spielte` 在此作干扰项，属预期）；121–128 B/B/C/B/A/B/B/B；129–132 A/B/B/A；句序 133–136；改写 137–140；配对 141–144 b/c/d/a；对话 145–149 A/B/A/A/A；150 开放题 ✓
- 编号连续性：`p8.py extract` 实测 noted set 1–150 全数，无缺号、无重号；`p8.py compare` CLEAN（missing=[]、extra_count=0、uncertain=[]、keydiff=[]）；答案附录 150/150，印刷键逐条直比 0 错配。

---

## §4 日期星期（`date -d`，Europe/Berlin，全期逐项）

Mo 07.12. / Di 08.12. / Mi 09.12. / Do 10.12. / Fr 11.12. / Sa 12.12. / So 13.12.2026 全部正确；Fr 27.11.（预算表决）✓；So 29.11. 第一主日 ✓；So 06.12. 第二主日 ✓；So 20.12. 第四主日 ✓；Fr 04.12. Chanukka 开始 ✓；Sa 12.12. 结束 ✓；Fr 11.12. 第八支蜡烛 ✓；Mi 02.12. Wrapped 预测日 ✓；Mo 30.11. 同意截止 ✓；Mo 21.12. 假期开始（首批五州）✓；Do 24.12. 平安夜 ✓；Fr 2027-01-01（票价生效日）✓；Fr 18.12. 联邦参议院 ✓；Wrapped 2021–2025 五个发布日（1.12.2021、30.11.2022、29.11.2023、4.12.2024、3.12.2025）皆星期三 ✓。**全期无错误的星期配对。**另核：P2 “13.12. 到平安夜还有 11 天”（24−13=11）✓；5+10+1=16 州 ✓；Chanukka 1+2+…+8=36 支蜡烛 ✓。

---

## §5 事实新鲜核查（2026-12-02 约 13:45 UTC 重查，全部属实、无过期）

- **预算**：bundestag.de 重新核实——Fr 27.11.2026、90 分钟终辩、555,94 Mrd. €、316:260、无弃权、Drucksache 21/9062 在列；560,92 为委员会 Beschlussempfehlung 阶段数（非政府草案、非表决数），正文表述逐字属实 ✓。2026 年预算 524,54 Mrd. €，555,94−524,54=31,40 ✓。政府草案为 555,43 Mrd. €（bundestag.de），与正文“560,92 不是政府草案”一致 ✓。
- **Spotify Wrapped（本轮进行中兑现）**：本轮核查时 Wrapped 2026 已于今日 12 月 2 日约 13:00 UTC 上线（9to5Mac 13:33:58Z 报道、LadBible 13:00 GMT 报道、Consequence“available as of today, December 2nd”）——正文的预测（“Mittwoch, den 2. Dezember — ausdrücklich eine Prognose, keine Bestätigung”）**被证实，而非被证伪**；Q65 键 A（2.12）、Q70/Q128 均正确，无需任何修改。按发稿时点（11 月 30 日）“bis jetzt kein Datum genannt”亦属实 ✓。统计口径“1 月 1 日至 11 月中旬”符合 Spotify 官方方法说明（F-2 不成立，见 §8）✓。
- **丛林营**：截至 2026-12-02 08:02 更新，RTL 仍未确认任何选手（“Spekulationen … kommentieren wir nicht”；“eine offizielle Bestätigung … steht weiterhin aus”）；12 月 2 日新增的 Jochen Horst、Edda Pilz、Elsa Latifaj、Samuel Sohebi 等传闻仍为“soll” rumors，不在本期点名的 Michelle、Serkan Yavuz、Thomas Helmer 三人之列，正文“unbestätigte Gerüchte”定性逐字属实；20. Staffel、2027 年 1 月、“längste Staffel ever”、18 集（2026 年 17 天）、主持 Zietlow/Köppen ✓。
- **Deutschlandticket**：66,80 € 自 1.1.2027、63 → 66,80（+3,80/月、+45,60/年）、退订截止 10.12.2026（星期四 ✓）、30.11. 同意截止与 31.12. 解约、仅 15.10. 前购票者适用——全部正确 ✓。
- **Nürnberg 排名**：Ferienwohnungen.de（2026-11-19 发布）：Nürnberg 1.345、Aachen 1.257、Erfurt 1.236（每千居民 Google 搜索，2025 年 11–12 月数据）——与正文数字逐字相同；正文“Achtung: … zeigen Suchinteresse, keine Besucherzahlen”与来源口径一致 ✓。
- **德甲**：bundesliga.com——MD11 后 Dortmund 24、Bayern 23、Freiburg 23、Leipzig 22、Leverkusen 22 ✓；MD13 赛程（Fr HSV–Schalke 20:30、Sa 四场 15:30 + Gladbach–Frankfurt 18:30、So Mainz–Freiburg 15:30、Hoffenheim–Bayern 17:30、Bremen–Leverkusen 19:30）与正文/赛程表逐场相符。
- **欧冠 MD6**：Di 8.12. Bayern–Slavia、Man. United–Leipzig；Mi 9.12. Dortmund–Inter、Stuttgart–Lille；MD5 后 Dortmund 10、Bayern 8、Stuttgart 7、Leipzig 6 ✓。
- **手球**：EM 3.–20.12.、德国 F 组布拉迪斯拉发、对瑞典 Fr 4.12. 18:00、对塞尔维亚 So 6.12. 18:00、对斯洛伐克 Di 8.12. 18:00、前二进卡托维兹主轮、半决赛 18.12.、决赛 20.12.、队长 Döll ✓。
- **欧冠/手球/杯赛/飞镖/冬季两项结果**：MD12（4.–6.12.）、杯赛 16 强（1.–2.12.）、手球（4.–8.12.）、Hochfilzen（4.–6.12.）截至本轮均未开赛或正文一律诚实占位（“stehen noch aus — sie erscheinen in VOL.8”），无预写 ✓。冬季两项：Hochfilzen 4.–6.12.、Le Grand-Bornand 10.–13.12.、女子 Massenstart So 13.12. **12:15 CET**——与赛程表逐字相符（IBU 赛历）✓。
- **电影**：“Der Kater mit Hut” 德国公映 **Do 10.12.2026**、动画片、Warner Bros.（多源一致，含 berlin.de、Kinopolis）✓。
- **电力税**：20,50 € → 1 €/MWh、住户 2,05 → 0,1 ct/kWh、含增值税约 2,3 ct 减负（1,95×1,19≈2,32）、仅至 31.12.2027、Mindereinnahmen 4,98 Mrd. €、3.500 kWh ≈ 81 €/年（3.500×2,32 ct=81,20）✓；0,1 ct = 1 €/MWh 为欧盟最低税率，Q99 有题框供词 ✓。
- **圣诞假期**：5 州 21.12.、10 州 23.12.、Bayern 24.12. ✓。
- **Chanukka**：Hebcal 5787——Fr 4.12. 日落始、Sa 12.12. 夜幕止、第八支蜡烛 Fr 11.12.、一年两安息日、36 支 + Schamasch ✓。
- **“60% KI-Tools”**：Google Shopping Report 2026 / Ipsos（Google 德国博客）：“rund 60 % der deutschen Shopper*innen nutzen aktiv KI-Tools” ✓。
- **不碰国际政治**：全期为德国国内政治（预算、电力税——红线允许的目标国国内政治）、文化、体育、青年生活；无战争、地缘、外交内容 ✓。
- **TO-FILL 9 项均诚实占位**：MD12 结果、杯赛 16 强结果、手球结果、Wrapped（全期标注预测，本轮已兑现）、飞镖抽签（正文完全未提）、Hochfilzen 结果、联邦参议院日期（18.12.，Q91 键 A）、真实读者来信、MD12 后积分榜——均无预写 ✓。

---

## §6 8 版逐版看图（cards/ 逐张目检）

- **P1**：刊头、俄语副刊头、头条、两栏头条、Прим 俄语注（`Kerze anmachen = зажечь свечу` 在版）、DIE WOCHE IN ZAHLEN、JETZT ÜBEN 1–6、FRAGEN DER WOCHE、IN DIESER AUSGABE、DAS WORT DER WOCHE（R-1 俄语释义在版）、Christmarkt 图 + 图说、KURZ & GUT、BLITZQUIZ 7–10、页脚“Страница 1 из 8”——无溢出、无遮挡、无截断；P1 首段无首字下沉（T-2，见 §8）✓
- **P2**：UND SIE? 俄语在版；RECHNEN WIR MAL 三算式；DAS DEUTSCHLANDTICKET / WUSSTEN SIE DAS? / DIE ADVENTSZEIT 三框（框题 `Kündigen bis Donnerstag, 10. Dezember!` 在版）；练习 11–28、配对 25–28 选项 a–d 齐全——干净 ✓
- **P3**：FESTWÖRTER 6 条俄语、UND SIE? 俄语、Chanukkia 图 + 出处、练习 29–46——干净 ✓
- **P4**：手球句核心原文在版（卡面中栏可见 `die Ergebnisse erscheinen in VOL.8.`）；DFB 句 `wird am 1. und 2. Dezember gespielt` 在版；SPIELPLAN 11 行 + 注；kopfball 图 + 图说；UND SIE? 俄语；练习 47–64——干净 ✓（赛程表漏列瑞典一场为核心既存遗漏，见 §8）
- **P5**：WRAPPED & DSCHUNGELCAMP 框（框题 23pt，fix4）、JUGENDWÖRTER 6 条俄语（`der Pfeil — дротик` 在版）、UND SIE? 俄语、WOCHENPLAN（Mo 07.12.–So 13.12. 星期全对）、Kepler 图、练习 65–82——干净 ✓
- **P6**：DIE ZAHLEN（555,94 / 316:260 / 0,1 / 4,98 / 66,80）、E1 段（Beschlussempfehlung / Drucksache 21/9062 在版）、Bundesrat 18. Dezember 在版、Deutschlandticket 柱状图（49/58/63/66,80，条长单调递增）、练习 83–100——干净 ✓
- **P7**：页首俄语说明句、SÄTZE DER WOCHE 8 条俄语 gloss、NOCH EIN WORT 3 行无溢出、FEHLERKLINIK 4 条俄语注释、LESERBRIEFE 无来信俄语说明、DER WERKZEUGKASTEN 俄语、IN DER NÄCHSTEN AUSGABE、练习 101–112、Lesesaal 图——干净 ✓
- **P8**：LÜCKENTEXT 113–120、WISSENSFRAGEN 121–128、LESEVERSTEHEN 129–132、SÄTZE BAUEN 133–136、UMSCHREIBEN 137–140、WÖRTER PAAREN 141–144、DIALOG 145–149、SCHREIBEN 150、MUSTER（100 词）、ANTWORTEN 附录 1–150（俄语注释）、Fussball 1905 图、页脚“Страница 8 из 8”——答案区完整、无侵入页脚带 ✓

---

## §7 机械门禁（本轮独立重跑，日志 `scratch-de-ru-round3/gates-round3b.log`）

| 门禁 | 本轮实测结果 |
|---|---|
| 三产物 SHA | 与任务书/FIX1-LOG/KIT §5 逐字一致（见页首） |
| SVG 哈希 | 8 张与 FIX1-LOG 逐字节相同（p1 `0dd84151…`、p2 `eae21665…`、p3 `89b804e6…`、p4 `90d7a37c…`、p5 `da5567bc…`、p6 `a4762eee…`、p7 `be7b495a…`、p8 `72988ca2…`） |
| `freeze.py baseline` | 未重跑（须重跑构建 = 渲染，任务明令不渲染；shipped SVG 哈希与 fix1 baseline 8/8 验证过的哈希相同，baseline 结论随产物成立） |
| `freeze.py diff`（core-de vs 本版） | rc=0；added CJK 3（仅 U+3000）；added Latin 201——与 fix1 同值；removed 290 项全量分类见 §8，0 核心正文丢失 |
| `p8.py extract` | 150/150，set 1–150 全数；键抽查 91='A'、118='A'、75='Pfeil' |
| `p8.py compare` | rc=0，**CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[] |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全触发，clean 对照静默）；**0 flags** |
| `boxtitle_check.py` | 26 titles，482 body lines，**0 DEFECT，0 OBSERVE，0 marginal** |
| `spill_sweep.py` | 32 boxes，99 candidates，**0 SPILL，99 OBSERVE** |
| `sweep_text_overflow_de.py` | **0 flags**（right>1890 或 y>2690 或 left<0） |
| print/web 文字层 | pdftotext 各 **52,116 字节，逐字节一致**；逐页一致（p1 5,392 / p2 5,251 / p3 5,258 / p4 5,933 / p5 5,495 / p6 5,722 / p7 6,319 / p8 12,746 B）；8 页，1462.5×2025 pt；-layout 模式亦逐字节一致 |
| P8 最小字号（PyMuPDF，双 PDF） | **9.75pt**，恰在 §1.1 下限（≥9.75pt）；P1–P7 min 11.625–12.75pt；P8 含 14.625pt ×49 spans、13.875pt ×14 spans（T-1，见 §8） |
| core-de 当前 stand | print `ca9f8cdc…` / web `896e6717…`，与 DE-FIX2-SYNC-CHECK 的 fix4 stand 一致 ✓ |

---

## §8 俄语讲解层审计与残留扫描（de-nl round2 同款方法）

**方法**：本轮新跑 `freeze.py diff` core-de vs 本版 + fr/en/es/it 四版（`freeze-diff-{ru,fr,en,es,it}-round3b.json`）→ 复用 `scratch-de-nl-round2-cont/residual_scan.py`：取四版 removed 串交集，减去本版 removed 串，余下即“四版已译走、本版仍保留”的德语串；另 eyeball 本版 added 串（917 项）。

**结果：0 残留。** 扫描仅报 2 串（P4），经直接核对均为**误报**，非讲解层残留：

| 串 | 裁定 | 证据 |
|---|---|---|
| `Die besten zwei Teams jeder Gruppe` | 误报：德语核心正文 | core-de P4 SVG 原样含有 1×；本版 P4 卡在版；fr/en/es/it 之所以“删掉”它，只因四版该句所在段落换行不同导致行片段对不上 |
| `die Ergebnisse erscheinen in VOL.8.` | 误报：德语核心正文（R2-2 恢复句） | core-de P4 SVG 原样含有 1×；本版已恢复（§2）；fr/en/es/it 四版 P4 SVG grep 为 0——四版手球句仍为旧措辞 `stehen noch aus`，是四版各自的冻结偏差，不是本版残留 |

**removed 全量分类（290 项）**：P1–P8 全部为讲解层（家具、题干指令、gloss 词头/释义、P8 答案注释、P7 金句 gloss 与诊所注释等），每项均有俄语对应译文在版；无一条德语核心正文句被删（除行切分片段外）。德语讲解家具串全版 grep 为 0（`Antworten auf Seite 8`、`Ergänzen Sie`、`Wählen Sie`、`Ordnen Sie`、`Entscheiden Sie` 在 SVG 与 `.text.md` 中均为 0）。

**added 串 eyeball**：新增串除俄语译文、数字、标点外，仅有 gloss 词头结构（`der X = ` / `die X — ` 等，德语词头 + 俄语释义，讲解层正常结构）与 `VOL.7` 家具，及 P8 答案注释内德语键/例句（属答案本身）；无未译德语讲解句。

---

## §9 已知待复核项裁决（逐项独立复核，不抄前人结论）

| 项 | 裁决 | 依据 |
|---|---|---|
| R2-1（P7 gloss 8 条未译） | **已修，通过** | 见 §2 |
| R2-2（P4 手球句偏离核心） | **已修，通过** | 见 §2；核心原文已恢复 |
| 残留 12 串（R-1–R-12） | **已修，通过** | 见 §2；0 旧串残留 |
| fix2 E1–E4 / fix3 / fix4 | **已同步，通过** | 见 §1 五层表 |
| F-2 Wrapped 口径 | **不成立，不是问题** | 本轮重新外部复核：Spotify 官方方法说明即为“1 月 1 日至 11 月中旬”；预测日 12 月 2 日已于本轮进行中兑现（§5），正文全期标注预测 ✓ |
| core ABSTRACT「555.94 亿欧元」10 倍错 | **本版不存在，不阻定稿** | 本版 `ABSTRACT.txt` 正确写为俄语 `555,94 миллиарда евро`；本版任何文件均无此错 |
| T-1（P8 字号低于阶梯） | **仍在，未变，不阻塞** | P8 min 9.75pt 恰在 §1.1 下限；14.625pt/13.875pt spans 与核心一致，协调员已裁定不管，模板级，本版未变、未恶化 |
| T-2（P1 无首字下沉） | **仍在，未变，不阻塞** | P1 卡目视确认，无首字下沉；与核心一致，模板级 |
| P4 赛程表漏列瑞典一场 | **核心既存遗漏，不计本版问题** | 核心 `content34.py` 赛程表与本版逐行相同；正文提及瑞典（4.12. 对瑞典）、赛程注提及“(Schweden, Serbien)”，信息未丢 |
| Q99 Mindestmaß | **不计问题** | 题框供词、事实正确（欧盟最低税率 0,1 ct/kWh = 1 €/MWh），排除法可解 |
| E4 `Wurfpfeil` 本版 0× | **不是问题** | 俄语版词框按读者语形态译作 `der Pfeil — дротик`（content56.py:45/:123），语义即修复后含义；旧 `Darts-Wurf` 全层 0；11 版同步核查已确认此形态 |

---

## §10 交付物核对

- **ABSTRACT.txt**：俄语单行、无 ASCII 双引号、含刊名/目标语/A2–B2/150 题与本期真实主题（VOL.7、三节光明节、预算 555,94 亿、Deutschlandticket 66,80、手球 EM、Wrapped、丛林营），事实只取本期内容；SHA `86484075100db4fe2f29af407c0f45a3560d230e168f319e0d5bd0f9dfcab904` 与 KIT §5 一致 ✓
- **KIT §5**：三产物尺寸/SHA、SVG 哈希（16 位前缀）、cards 总量（8,879,746 B，本轮实测一致）、`.text.md` 行数/题数均与本轮实测一致 ✓
- **目录与跨版引用**：P1 目录（S.2–S.8 标题与级别）与各版实际内容一致；“См. страницу 3”（P1→P3）、“См. страницы 3 и 7”（本周词）、各版“Ответы на странице 8”、“（Seite 6）”、P4 图注“（Seite 4）”、P5“mehr dazu auf Seite 7”（sollen 专栏）全部正确 ✓
- **图片与出处**：6 张图逐张核对——P1 christmarkt.jpg（PD，19 世纪石版画）、P3 chanukkia.jpg（Pietro Borrani, Turin um 1830，CC0，Met 馆藏）、P4 kopfball.jpg（DVIDS，2010，PD；图注未谎称是德甲画面）、P5 christkind.jpg（Kepler 1903，PD）、P7 lesesaal.jpg（Highsmith，PD）、P8 fussball1905.jpg（1905 瑞士–法国，PD）；每图均有德语图说 + 小字出处 ✓
- **KIT §1 题量登记**：{1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38} = 150，与 `.text.md` 结构一致 ✓

---

## §11 结论

**定稿（零问题）。**本轮从头全量校对：fix1 21 处改动全部落位正确；fix2/fix3/fix4 五层全部在位；150 题逐题重推 0 错；日期星期 0 错；事实新鲜核查 0 过期（Wrapped 预测于本轮进行中兑现）；8 版目检 0 溢出/遮挡/截断；机械门禁全绿；俄语讲解层残留扫描 0 残留。无版级问题，无需再修，可按 SOP §9 交付（入仓走 `insert.py --bundle`，本轮不执行）。

继承观察（不计问题，核心/协调员所有）：T-1、T-2 未变；P4 赛程表瑞典行缺失为核心既存遗漏；KIT §8 所列 TO-FILL 与 VOL.8 承诺（12 月 20 日第四主日、手球决赛、MD12 / 杯赛 / 手球结果、真实读者来信）均已在正文中诚实占位，下一期须兑现（SOP §10）。
