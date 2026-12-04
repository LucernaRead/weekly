# 独立校对报告 · 第 1 轮 — 2026-W50 德语 × 俄语版 (VOL.7)

- 刊期：2026-12-07–2026-12-13 · VOL.7 · 8 版 · 150 题
- 校对员：独立校对员（第 1 轮，重派），2026-12-01（UTC 约 00:30–06:00）
- 核验对象：`production/2026-w50/2026-w50-de-ru/` 渲染成品（print PDF `Die-Lucerna-VOL7-de-ru.pdf` 14,341,716 B、SHA-256 `aea95a039f5d95f98b5adea1dba5181703ffefff6123b2eac033aaa08b53363d`；web PDF `Die-Lucerna-VOL7-de-ru-web.pdf` 1,764,079 B、SHA-256 `07f5d75ad23b4273a06510a773fd27a2b8f9dac69605321e458de9c243cf5a9f`；`.text.md` 49,332 B、1,185 行——三者哈希与 KIT §5 一致，核对的是 2026-12-01 02:30/02:31 渲染的旧版，非核心修复后的同步版）
- 依据：SOP 全文（本地版）；核心第 3 轮报告 `core-de/proofread-round3.md`（仅作对照，不作证据）；KIT `WEEKLY-KIT.md`（仅作对照，不作证据）
- Scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-ru-proof1/`（本轮门禁重跑日志、PDF 文本、逐项核查记录均存于此；前任 02:56–02:58 的门禁日志亦在该目录，本轮全部门禁独立重跑，不复述前任结论）

## 结论：未定稿

**本轮发现版级问题 1 项：重大 0 项、中等 0 项、轻微 1 项（R1-1，P1 注释层德语词头缺失）。** 另有已知核心缺陷 3 处（§2），已在核心源码与核心 PDF 修复，但本版旧 PDF 仍印着旧文、尚未同步——按任务要求单独列在 §2，不计入本版问题清单。

按 SOP §8 第 4 条，一整轮全量校对零问题才算定稿。本轮有 1 项轻微版级问题，故**未定稿**。修复指向明确（§1）：改一处源码字符串 → 整期重渲染 → 从头再做一轮全量校对。

---

## §1 版级问题清单

| 项 | 位置 | 证据 | 定性 | 修复指向 |
|---|---|---|---|---|
| R1-1 | P1 注释行（`content12.py:42`，`f.bridge`），印在 P1 正文第 3 段下方 | 注释链印为：`… der Adventskranz = венок с четырьмя свечами · зажечь свечу · das Lichterfest = …`。其中 `зажечь свечу`（点蜡烛）是俄语译文，却**没有任何德语词头**——读者无法知道它译的是哪个德语表达（正文用的是 `anzünden` / `zündet … an`，核心注释原文是 `Kerze anmachen`）。同链其余 4 段均为 `德语 = 俄语` 形式；核心原文 `Kerze anmachen`（无冒号的德语短语）被翻译时整个词头丢掉了。横向核对 10 个姊妹版：fr / es / it / ko / zh-cn 均保留 `Kerze anmachen` 作词头（de-fr：`Kerze anmachen : allumer une bougie`），仅 ja / pt / nl 与本版同病。P1 卡目视确认该行如实印出。 | 轻微（讲解层缺陷，不影响德语正文与答案） | `2026-w50-de-ru/content12.py:42`：`· зажечь свечу ·` 改为 `· Kerze anmachen = зажечь свечу ·`，与 de-fr / de-es / de-it / de-ko 的做法一致 |

---

## §2 已知核心问题（不计入本版问题清单，待核心修复后同步）

核心级缺陷：2026-12-10 是星期四，核心 P2 三处曾写 “Mittwoch, dem 10. Dezember”。

**核验——本版旧 PDF 中三处确实存在（空白归一化后实测）：**

| # | 位置 | 本版旧 PDF 实测 |
|---|---|---|
| K-1 | P2 正文第 2 段末 | `… muss bis Mittwoch, dem 10. Dezember, kündigen.`（print/web 文本均有；P2 卡目视确认） |
| K-2 | P2 右栏 `DAS DEUTSCHLANDTICKET` 框标题 | `Kündigen bis Mittwoch, 10. Dezember!`（print/web 文本均有；P2 卡目视确认） |
| K-3 | P2 底部 `RECHNEN WIR MAL` 右侧 Achtung 框 | `… muss bis Mittwoch, dem 10. Dezember, bei der Bahn sein.`（print/web 文本均有；P2 卡目视确认） |

另：P3 “Kino der Woche” 的 `Am Donnerstag, dem 10. Dezember, startet „Der Kater mit Hut“` 自始正确，不在缺陷之列；本版 PDF 中 `Donnerstag, dem 10. Dezember` 共 1 处（即 P3 这一处），`Mittwoch, dem 10. Dezember` 共 2 处 + `Kündigen bis Mittwoch` 1 处，合计 3 处缺陷。

**核验——核心源码与核心 PDF 均已修复：**

- 核心源码 `core-de/content12.py:169、181、241` 三处现均为 `Donnerstag`（`grep` 实测；`Mittwoch, dem 10. Dezember` 在核心源码中 0 命中）。
- 核心 print PDF `core-de/Die-Lucerna-VOL7-de.pdf`（2026-12-01 05:25 重渲染）：空白归一化后 `Donnerstag, dem 10. Dezember` ×3、`Mittwoch, dem 10. Dezember` ×0、`Kündigen bis Donnerstag` ×1。
- 本版修复方式：待核心修复同步重渲染本版（fan-out 不自行改德语正文），重渲染后须从头再做一轮全量校对。
- 附带印证：本轮重跑的 `freeze.py diff` 相对前任 02:56 的基线多出 3 条 added Latin（188 → 191），恰为核心改 Donnerstag 后三处字符串差异所致，与本缺陷一一对应，无其他新增差异。

---

## §3 本轮全量校对核实通过清单（逐项实测，非复述 KIT / 第 1–3 轮）

- **编号连续性**：`p8.py extract` 实测出厂 SVG noted set 1–150 全数，无缺号、无重号；`p8.py compare` CLEAN（missing=[]、extra_count=0、uncertain=[]、keydiff=[]）。P8 印刷答案 150 条与 `.text.md` 答案附录 1–150 逐条对过，无缺漏。
- **150 题答案逐题复核**：全部 150 条答案键逐条对题面 / 原文 / 图表验算，全部正确。要点：Q16 63+3,80=66,80 ✓；Q17 3,80×12=45,60 ✓；Q18 13.12.−2 天=11.12. ✓；Q19 7 天 ✓；Q20 Aachen 1.257 ✓；Q25–Q28 配对（b/d/a/c）✓；Q32 Chanukkia 九臂故“四臂”错 ✓；Q39 36+Schamasch（8 夜 1+2+…+8=36 支 + Schamasch）✓；Q52–Q55 配对（b/d/a/c）✓；Q56–Q59 比较级（24>23、17:30>15:30、Darts-WM 早于 Topspiel、10>8）✓；Q76–Q79 sollen + 不定式 / haben ✓；Q83–Q88 图表读数（49→58 差 9、58→63 差 5、63→66,80 差 3,80）✓；Q90/Q126 2,05 Cent 为现行住户税率 ✓；Q93–Q96 变位（wurde/ob/sucht/beginnt）✓；Q99 Mindestmaß 0,1 Cent = 1 €/MWh 欧盟最低税率 ✓；Q100 Kilowattstunden（复数）✓；Q109 soll / Q110 würde（Konjunktiv II）✓；Q111 `Es ist fraglich, ob RTL die Namen bestätigt.`（ob 从句动词居末）✓；Q113–Q120 完形（zündet an/endet/backt/schaut/beginnt/spielt/wird/denkt nach）✓；Q124 Adventskranz 四支蜡烛 ✓；Q139 主动态 `Der Staat senkt die Stromsteuer 2027 auf 0,1 Cent.` ✓；Q141–Q144 配对（b/c/d/a）✓；Q145–Q149 对话人称（zünde/machst/warte/backe/gehe）✓；Q150 开放题 ✓；Q43–Q46、Q133–Q138 句序（动词第二位）✓；Q1–Q15、Q21–Q24、Q29–Q31、Q33–Q38、Q40–Q51、Q60–Q75、Q80–Q82、Q83–Q92、Q97–Q108、Q121–Q132 逐题验算全部正确 ✓。Q12 键为 `10. Dezember`（仅日期，无星期），不受 §2 缺陷影响 ✓；Q42 键为 `10. Dezember`，题面星期（Donnerstag）正确 ✓。
- **日期星期（`date -d`，Europe/Berlin 实测，全期逐项）**：Mo 07.12. / Di 08.12. / Mi 09.12. / Do 10.12. / Fr 11.12. / Sa 12.12. / So 13.12.2026 全部正确；Fr 27.11.（预算表决）✓；So 29.11. 第一主日 ✓；So 06.12. 第二主日 ✓；So 20.12. 第四主日 ✓；Fr 04.12. Chanukka 开始 ✓；Sa 12.12. 结束 ✓；Fr 11.12. 第八支蜡烛 ✓；Mi 02.12. Wrapped 预测日 ✓；Mo 30.11. 同意截止 ✓；Mo 21.12. 假期开始（首批五州）✓；Do 24.12. 平安夜 ✓；Fr 2027-01-01（票价生效日）✓；P2 “13.12. 到平安夜还有 11 天”（24−13=11）✓；5+10+1=16 州 ✓；Wrapped 2021–2025 五个发布日（1.12.2021、30.11.2022、29.11.2023、4.12.2024、3.12.2025）皆星期三 ✓。**唯一错误的星期配对就是 §2 的三处 “Mittwoch, 10. Dezember”，其余全部正确。**
- **预算数 555,94 亿（本轮重新外部复核，Bundestag 官网）**：Fr 27.11.2026、90 分钟终辩、555,94 Mrd. €、316:260、无弃权、草案 560,92 Mrd. €——与正文逐字相符；dpa-AFX 的 317 票更正为 316 票一事与正文用 316 一致 ✓（bundestag.de 文本存档链接见工作日志）。
- **Deutschlandticket（本轮重新外部复核，deutschlandticket.de + bahn.de + DVB）**：66,80 € 自 1.1.2027、63 → 66,80（+3,80/月、+45,60/年）、退订截止 10.12.2026、30.11. 同意截止与 31.12. 解约、仅 15.10. 前购票者适用——全部正确；10.12.2026 为星期四（日历实测），与 §2 缺陷的定性一致 ✓。
- **Chanukka（本轮重新外部复核，Hebcal / Chabad / Wikipedia）**：5787 年始于 Fr 4.12. 日落、止于 Sa 12.12. 夜幕、第八支蜡烛 Fr 11.12.、一年两安息日、36 支蜡烛 + Schamasch——与正文逐项相符 ✓。
- **德甲第 13 轮（本轮重新外部复核，实时赛程源）**：Fr 11.12. 20:30 HSV–Schalke、Sa 12.12. 15:30 四场（Paderborn–Elversberg、Köln–Leipzig、Stuttgart–Union、Dortmund–Augsburg）+ 18:30 Gladbach–Frankfurt、So 13.12. 15:30 Mainz–Freiburg、17:30 Hoffenheim–Bayern、19:30 Bremen–Leverkusen——与正文 / 赛程表逐场相符 ✓。MD11 后积分榜 Dortmund 24、Bayern 23、Freiburg 23、Leipzig 22、Leverkusen 22 与 KIT 来源一致 ✓。
- **欧冠 MD6**：Di 8.12. Bayern–Slavia Prag、Man. United–Leipzig；Mi 9.12. Dortmund–Inter、Stuttgart–Lille；MD5 后 Dortmund 10、Bayern 8、Stuttgart 7、Leipzig 6 ✓（与核心第 3 轮核实一致，赛程表逐场对过）。
- **手球（本轮重新外部复核，handball-world / dyn.sport）**：EM 3.–20.12.、五国合办、德国 F 组布拉迪斯拉发、对瑞典 Fr 4.12. 18:00、对塞尔维亚 So 6.12. 18:00、对斯洛伐克 Di 8.12. 18:00、前二进卡托维兹主轮、半决赛 18.12.、决赛 20.12. 卡托维兹、队长 Döll——与正文逐项相符 ✓。
- **电影（本轮重新外部复核，Kinopolis / Zoo Palast / berlin.de）**：“Der Kater mit Hut” 德国公映 Do 10.12.2026、动画片 ✓。
- **电力税**：20,50 € → 1 €/MWh、住户 2,05 → 0,1 ct/kWh、含增值税约 2,3 ct 减负、仅至 31.12.2027、Steuermindereinnahmen 4,98 Mrd. €、3.500 kWh ≈ 81 €/年验算（3.500 × 2,32 ct = 81,20）✓（与核心第 3 轮核实一致，正文数字逐项对过）。
- **圣诞假期（KMK 假期表口径）**：5 州 21.12.（Hamburg、Mecklenburg-Vorpommern、Saarland、Sachsen-Anhalt、Schleswig-Holstein）、10 州 23.12.、Bayern 24.12.——与 P2 正文逐字相符；Q14 加 `zuerst` 后 21. Dezember 为唯一解 ✓。
- **Spotify Wrapped**：全期标注为预测（正文 “ausdrücklich eine Prognose, keine Bestätigung”、事实框、周计划 “Prognose: 2. Dezember”、P8 完形、MUSTER 均带 “voraussichtlich”）；“五个版本自 2021 起均为 11.29–12.04 之间的星期三”经 `date -d` 逐日核实正确 ✓；“Gezählt wird vom 1. Januar bis etwa Mitte November”与 Spotify 方法说明一致 ✓。
- **丛林营**：20. Staffel、2027 年 1 月、首次 18 集、主持 Zietlow/Köppen、RTL 未确认任何一名选手、Bild 三名仅作 “soll” 谣言——与正文一致；Q67 干扰项 C “20” 为季号，教学上成立 ✓。
- **TO-FILL 9 项均诚实占位、无预写**：① MD12 结果（P4 “stehen noch aus — sie erscheinen in VOL.8”，表格注 “nach dem 11. Spieltag”）✓；② 杯赛 16 强结果（P4 “alle acht Ergebnisse erscheinen in VOL.8”）✓；③ 手球结果（P4 “die Ergebnisse stehen noch aus”）✓；④ Wrapped（全期标注为预测）✓；⑤ 飞镖抽签（正文完全未提，未预写）✓；⑥ Hochfilzen 结果（P4 “stehen noch aus”）✓；⑦ 联邦参议院日期（P6 “ein Termin stand nicht fest”，Q91）✓；⑧ 真实读者来信（P7 披露）✓；⑨ MD12 后积分榜（P4 表格明确标注 “nach dem 11. Spieltag”）✓。
- **不碰国际政治**：全期内容为德国国内政治（预算、电力税——红线允许的目标国国内政治）、文化、体育、青年生活；无战争、地缘、外交内容 ✓。
- **P7 “本周金句” 8 句逐字出自本期正文**：逐句核对 P1/P2/P3/P4/P5/P6 原文，8/8 逐字一致；页码标注（Seite 1/3/3/2/5/4/6/6）与级别标注全部正确 ✓。
- **讲解层对照（俄语层全量抽查）**：26 条 gloss/bridge 行逐行核对——除 R1-1 外，每条俄语注释的德语词均真实出现在正文里，译文准确；FESTWÖRTER / JUGENDWÖRTER 词表 6+6 条、P7 工具箱 6 条逐条核对无误；P1/P2/P3/P4/P5/P6 注释词均有文可依 ✓。核对中排除了三项疑似：① P7 `die Kerze = свет из воска` 为核心原文 `ein Licht aus Wachs` 的忠实翻译，11 个 fan-out 版一致，非本版错误；② P3 `die Wiedereinweihung = праздник повторного освящения храма` 为核心注释 `das Fest, als der Tempel wieder eingeweiht wurde` 的忠实翻译；③ P5 `der Pfeil — бросок дротика` 为核心 `Darts-Wurf` 的忠实翻译；④ `.text.md` 第 817 行在阅读器中显示的 `выбе��ите` 经字节核查为显示伪影——文件内 0 个 U+FFFD，源码、SVG、print/web PDF 均为正确 `выберите` ✓。
- **目录与跨版引用**：P1 目录（S.2–S.8 标题与级别）与各版实际内容一致；“См. страницу 3”（P1→P3）✓；“См. страницы 3 и 7”（本周词）✓；各版 “Ответы на странице 8” ✓；P1 “（Seite 6）”、P4 图注 “（Seite 4）” 自指正确 ✓；P5 “mehr dazu auf Seite 7”（sollen 专栏）✓。
- **图片与出处**：6 张图逐张核对——P1 christmarkt.jpg（PD，19 世纪石版画；馆藏说法已删）✓、P3 chanukkia.jpg（Pietro Borrani, Turin um 1830，CC0，Met 馆藏）✓、P4 kopfball.jpg（DVIDS，2010，PD；图注未谎称是德甲画面）✓、P5 christkind.jpg（Kepler 1903，PD）✓、P7 lesesaal.jpg（Highsmith，PD）✓、P8 fussball1905.jpg（1905 瑞士–法国，PD）✓；每图均有德语图说 + 小字出处 ✓。
- **MUSTER 100 词**：空白切分重数 100，与标题 “(100 слов)” 一致 ✓。
- **ABSTRACT.txt**：俄语单行、无 ASCII 双引号、含刊名 / 目标语 / A2–B2 / 150 题与本期真实主题（VOL.7、三节光明节、预算 555,94 亿、Deutschlandticket 66,80、手球 EM、Wrapped、丛林营），事实只取本期内容 ✓。
- **8 版逐版看图**：P1–P8 卡面逐张目检——无溢出、无遮挡、无压页脚、无截断句；P1 首段无首字下沉（继承自核心，见 §5）；页脚 “Страница N из 8” 8/8 正确；P8 答案区 9.75pt 小字完整、无侵入页脚带 ✓。

## §4 机械门禁（本轮独立重跑，只读）

| 门禁 | 本轮实测结果 |
|---|---|
| `freeze.py diff`（核心 SVG vs 本版 SVG） | rc=0；added CJK 3（仅 U+3000 表意空格）；added Latin 191（讲解层翻译，预期内；相对前任基线 +3，恰为 §2 三处 Mittwoch→Donnerstag 差异，见 §2） |
| `p8.py compare` | rc=0，**CLEAN**：core 150 noted / edition 150 noted，missing=[]、extra_count=0、uncertain=[]、keydiff=[] |
| `p8.py extract` | 150/150，set 1–150 全数 |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全触发，clean 对照静默）；**0 flags** |
| 右缘 / 页脚 sweep（`sweep_de-proof1.py`，right>1890 或 y>2690 或 left<0） | 本版 **0 flags**（pt/nl/ja 三版同跑亦 0） |
| P8 最小字号（PyMuPDF，两 PDF） | P8 min **9.75pt**，恰在 §1.1 下限（≥9.75pt）；P1–P7 min 11.625–12.75pt |
| print/web 文字层 | pdftotext 各 **50,942 字节、逐字节一致**；8 页、1462.5 × 2025 pt，两 PDF 一致 |
| PDF SHA-256 | print `aea95a03…53363d`（14,341,716 B）；web `07f5d75a…f5a9f`（1,764,079 B，< 7 MB） |

## §5 继承观察（不计问题，沿用核心第 3 轮的模板评估口径）

- P1 头条首段无首字下沉（SOP §1.1 要求首字下沉；W46 33/33 零问题版亦无）。核心第 3 轮已列为模板评估、不影响核心定稿；本版继承核心版式，未变、未恶化，留待协调员裁定，不作本版问题。
- P8 练习题干 15.375pt、完形与对话段落 14.625pt、选项行 13.875pt——低于 P8 15.4pt 让步值，继承结构（W47 §8 O1，待协调员联合裁定），未变、未恶化，不作本版问题。
- P8 答案区字号恰在 9.75pt 下限，无需扩版。
- KIT §8 所列 9 项 TO-FILL 与 VOL.8 承诺（12 月 20 日第四主日、手球决赛、MD12 / 杯赛 / 手球结果、真实读者来信）均已在正文中诚实占位，下一期须兑现（SOP §10）。
