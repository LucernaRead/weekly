# 独立校对报告 · 第 1 轮（重派）— 2026-W50 Deutsch × Português (2026-w50-de-pt)

- 刊期：2026-12-07–2026-12-13 · VOL.7 · 8 版 · 150 题
- 校对员：独立校对员（第 1 轮，重派），2026-12-01（UTC 05:27–06:00）
- 核验对象：`production/2026-w50/2026-w50-de-pt/` 渲染成品（print PDF `Die-Lucerna-VOL7-de-pt.pdf` 14,193,855 B、SHA-256 `92106105c3539273900e9942769d8fcc43c48ca0001f0cfa4978d09cc25eaf88`；web PDF `Die-Lucerna-VOL7-de-pt-web.pdf` 1,679,685 B、SHA-256 `865c9b15a9f6dadfe46136a8d1d68372c30befa8c1d85d26945e6dc0ea568ae3`；`.text.md` 45,643 B、SHA-256 `0ae2ffdc9cc10a88279eb347abd01521eace805ab8e70fde12c90b6725434dbf`——三者哈希与 KIT §5 逐字节一致；SVG 8 份哈希与 KIT §5 逐一相符；核对的是当前已渲染成品，非旧版）
- 依据：SOP 全文（`SOP.md`，开工时本地版）；核心第 3 轮报告 `production/2026-w50/core-de/proofread-round3.md`（仅作对照，不作证据）；KIT `WEEKLY-KIT.md`（仅作对照，不作证据）
- Scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-pt-proof1/`（freeze/p8/occlusion/edge 日志与 JSON 均存于此）
- 前任 scratch 为空（02:55），本轮从头完整重做；未改任何版文件、未重渲染、未跑 insert.py、未 commit、未 push、未发 Discord、未跑 lint --write、未手改 index.json、未取渲染锁。

## 结论：未定稿

**版级问题 0 项；已知核心问题 1 项（3 处同源），阻塞定稿。**

本轮从头全量重校：全文逐版精读 + 150 题答案逐题复核 + 全部日期星期逐项核验 + 关键事实逐项外部复核 + 8 张卡面逐版目检 + 机械门禁独立重跑。除下述已知核心缺陷外，零问题。但该缺陷真实存在于本版已渲染成品中（P2 三处均印错），按 SOP §8.4，修复（核心同步 + 本版重渲染）后须从头再做一轮全量校对，方可定稿。

---

## §1 已知核心问题（不计入本版问题清单；修复指向：核心同步）

| 项 | 位置 | 现状（本版成品实测） | 定性 | 修复指向 |
|---|---|---|---|---|
| K-1 | P2 正文 "Zwei Fristen gehören zu dieser Woche: … Wer kündigen will, muss bis **Mittwoch, dem 10. Dezember**, kündigen."（text.md L187；SVG `p2-leben.svg`；print/web PDF 文本层均印为 Mittwoch） | 错误。`date -d 2026-12-10`（Europe/Berlin）= **Donnerstag**；同期 P3 "Kino der Woche" 已正确写 "Am Donnerstag, dem 10. Dezember"（text.md L315；P3 卡目视确认），本版自相矛盾 | 事实错误（星期+日期配对错），核心级 | 待核心修复后同步：核心源码 `core-de/content12.py:169` 已改为 "Donnerstag, dem 10. Dezember"；核心 SVG 已于 2026-12-01 05:14 UTC 重渲染，三处均为 Donnerstag（本轮实测）；核心 text.md 亦已为 Donnerstag。本版须从已修复核心重新 fan-out + 重渲染 |
| K-2 | P2 右栏 "DAS DEUTSCHLANDTICKET" 框："Kündigen bis **Mittwoch, 10. Dezember!**"（text.md L205；SVG；双 PDF 文本层；P2 卡目视确认） | 同上，错误 | 同上 | 同 K-1（核心源码 `content12.py:181` 已改 "Donnerstag, 10. Dezember!"） |
| K-3 | P2 底部 "RECHNEN WIR MAL" 框右侧 Achtung 句："… muss bis **Mittwoch, dem 10. Dezember**, bei der Bahn sein."（text.md L245；SVG；双 PDF 文本层；P2 卡目视确认） | 同上，错误 | 同上 | 同 K-1（核心源码 `content12.py:241` 已改 "Donnerstag, dem 10. Dezember"） |

核验说明：
- 本版三处均在 SVG 源码层、print PDF 文本层、web PDF 文本层、卡面目视四重实测确认存在，非仅 text.md。
- 核心侧核验：核心源码三处已改 Donnerstag（`content12.py:169/181/241`，grep 实测）；核心已重渲染 SVG（`core-de/svg/`，2026-12-01 05:14 UTC）三处均为 Donnerstag（文本提取实测）；核心 text.md 三处均为 Donnerstag。核心修复已完成到 SVG 层，只差本版 fan-out 同步。
- 注意：核心第 3 轮报告 §3 曾写 "Mi 10.12. 退订截止 ✓"——该轮把星期核错了，缺陷由此漏网；本轮以 `date -d` 实测为准（2026-12-10 = Donnerstag）。

---

## §2 版级问题清单

无。本轮未发现任何版级问题（重大 0、中等 0、轻微 0）。

---

## §3 本轮全量校对核实通过清单（逐项实测，非复述 KIT/核心轮次）

### 编号与答案（150 题逐题重推）
- 编号连续 1–150，无缺号、无重号；`p8.py compare` CLEAN（见 §4）；答案附录 1–150 齐全。
- 150 条答案键逐条对题面/原文/图表验算，全部正确。抽查要点：Q16 63+3,80=66,80 ✓；Q17 3,80×12=45,60 ✓；Q18 13.12.−2 天=11.12. ✓；Q19 7 天 ✓；Q20 Aachen 1.257 ✓；Q25–Q28 配对（b/d/a/c）✓；Q39 36+Schamasch ✓；Q42 10.12. ✓；Q47–Q51（B/C/B/A/C）✓；Q52–Q55 配对（b/d/a/c）✓；Q56–Q59 比较级（mehr 24>23、später 17:30>15:30、früher Darts 早于 Topspiel、mehr 10>8）✓；Q60–Q64 赛程时刻 ✓；Q65–Q69（A/B/B/B/B）✓；Q70–Q75 词表 ✓；Q76–Q79 sollen 句 ✓；Q80–Q82（Richtig/Falsch/Richtig）✓；Q83–Q88 图表读数（49→58 差 9、58→63 差 5、63→66,80 差 3,80）✓；Q89–Q92（A/B/B/C）✓；Q93–Q96 变位（wurde/ob/sucht/beginnt）✓；Q97–Q100（Haushalt/Stromsteuer/Mindestmaß/Kilowattstunden）✓；Q101–Q112 ✓；Q113–Q120 完形人称（zündet/endet/backt/schaut/beginnt/spielt/wird/denkt nach）✓；Q121–Q128 ✓；Q129–Q132 ✓；Q133–Q140 造句/改写 ✓；Q141–Q144 配对（b/c/d/a）✓；Q145–Q149 对话人称（zünde/machst/warte/backe/gehe）✓；Q150 开放题 ✓。
- MUSTER 重数：空白切分 **100 词**，与 "Texto modelo (100 palavras)" 标注一致 ✓。
- P7 "本周金句" 8 句逐句核对本期正文，8/8 逐字一致；页码标注（Seite 1/3/3/2/5/4/6/6）与级别标注全部正确 ✓。
- 错误诊所 4 条（动词第二位、sinken/senken、der Advent、die Steuer 单复数）全部正确 ✓。

### 日期与星期（`date -d`，Europe/Berlin 实测；全部"星期 + 日期"配对逐项核对）
- 除 §1 三处外，**全部正确**：Mo 07.12. / Di 08.12. / Mi 09.12. / Do 10.12. / Fr 11.12. / Sa 12.12. / So 13.12.2026；Fr 27.11.（预算表决）✓；So 29.11. 第一主日 ✓；So 06.12. 第二主日 ✓；So 20.12. 第四主日 ✓；Fr 04.12. Chanukka 开始 ✓；Sa 12.12. 结束 ✓；Fr 11.12. 第八支蜡烛 ✓；Mi 02.12. Wrapped 预测日 ✓；Mo 30.11. 同意截止 ✓；Mo 21.12. 假期开始（首批五州）✓；So 13.12. 第三主日 + Luciafest ✓；周计划 Mo–So 七行缩写（Mo 07.12. … So 13.12.）全部正确 ✓；P8 对话 "Am Mittwoch, dem 2. Dezember" ✓；"Am Freitag, dem 27. November" ✓。
- P2 "13.12. 到平安夜还有 11 天" ✓；5+10+1=16 州 ✓；"13. Dezember + 7 Tage = 20. Dezember" ✓。

### 事实（本轮独立外部复核；核心第 3 轮已验过的逐项复核，不只引用）
- **预算**（bundestag.de）：Fr 27.11.2026、90 分钟终辩、555,94 Mrd. €、316:260、无弃权 ✓；+31,40 Mrd.（vs 2026）✓；560,92 为草案数、正文已明确定性为" falsch/alter Stand" ✓。
- **电力税**（Bundestag hib / 多家报道）：20,50 € → 1 €/MWh、住户 2,05 → 0,1 ct/kWh、含增值税约 2,3 ct 减负、仅至 31.12.2027、Steuermindereinnahmen 4,98 Mrd. €、EEG 补贴 16,5 → 11,52 Mrd. 对冲、糖税/烈酒 +20%/养老补贴削减——全部与正文一致；3.500 kWh ≈ 81 €/年验算（3.500 × 2,32 ct = 81,20）✓。Q99 "europäische Mindestmaß 0,1 Cent"：1 €/MWh = 0,1 ct/kWh 确为 EU 最低税率 ✓。Q90/Q126 "heute 2,05 Cent" ✓。
- **Deutschlandticket**：66,80 € 自 1.1.2027、63 → 66,80（+3,80/月、+45,60/年）、图表 49/58/63/66,80 四档 ✓；30.11. 同意截止与 31.12. 解约（仅 15.10. 前购票者适用，R2-3 限定已印）✓。
- **德甲**（bundesliga.com / DFB Datencenter，本轮独立复核）：MD11 后积分榜 Dortmund 24、Bayern 23、Freiburg 23、Leipzig 22、Leverkusen 22 ✓；MD13 九场赛程与时刻（Fr 11.12. 20:30 HSV–Schalke；Sa 12.12. 15:30 四场 + 18:30 Gladbach–Frankfurt；So 13.12. 15:30 Mainz–Freiburg、17:30 Hoffenheim–Bayern、19:30 Bremen–Leverkusen）逐场相符 ✓。
- **欧冠**（UEFA 表 / FBref）：MD5 后 Dortmund 10、Bayern 8、Stuttgart 7、Leipzig 6 ✓；MD6 对阵（Di 8.12. Bayern–Slavia、Man. United–Leipzig；Mi 9.12. Dortmund–Inter、Stuttgart–Lille）✓。
- **手球**（handball-world / ran / kicker）：EM 3.–20.12.、五国合办、德国 F 组布拉迪斯拉发、对瑞典 Fr 4.12. 18:00、对塞尔维亚 So 6.12. 18:00、对斯洛伐克 Di 8.12. 18:00、前二进卡托维兹主轮、半决赛 18.12.、决赛 20.12.、队长 Antje Döll——与正文逐项相符 ✓。
- **飞镖**（kicker / PDC Europe / live-darts）：11.12.2026–3.1.2027、Alexandra Palace、首次改用 Great Hall、"über 5.000 Fans pro Session"、卫冕冠军 Littler、首次至少九名德国选手、揭幕 11.12. 20:00（MEZ）——与正文逐项相符 ✓。
- **光明节**（Hebcal）：5787 年始于 Fr 4.12. 日落、止于 Sa 12.12. 夜幕、第八支蜡烛 Fr 11.12.、一年两安息日、36 支蜡烛 + Schamasch ✓。
- **圣诞假期**（KMK 假期表，核心第 3 轮已验）：5 州 21.12.、10 州 23.12.、Bayern 24.12. ✓；Q14 加 `zuerst` 后键唯一 ✓。
- **电影**（Kinopolis / Zoo Palast / Warner）："Der Kater mit Hut" 德国公映 Do 10.12.2026、动画片 ✓——与 P3 正确的 Donnerstag 写法一致。
- **丛林营**：20. Staffel、2027 年 1 月、首次 18 集（Ad Alliance）、RTL 未确认任何一名选手、Bild 三名（Michelle、Serkan Yavuz、Thomas Helmer）仅作 "soll" 谣言 ✓；Q67 干扰项 C "20" 为季号，教学上成立。
- **Spotify Wrapped**（Wikipedia / Spotify 方法说明）：全期标注为预测 ✓；"五个版本自 2021 起均为 11.29–12.04 之间的星期三"正确（2021: 1.12.、2022: 30.11.、2023: 29.11.、2024: 4.12.、2025: 3.12.，皆星期三）✓；"Gezählt wird vom 1. Januar bis etwa Mitte November" ✓。
- **圣诞市场排名**：Nürnberg 1.345、Aachen 1.257、Erfurt 1.236（每千居民搜索量），正文与事实框两次标注 "Suchinteresse aus 2025, keine Besucherzahlen" ✓。
- **礼物搜索**：PlayStation 5、Nintendo Switch 2（2025 年 6 月上市）✓；iPhone 18 Pro 于 2026 年 9 月 18 日上市（Apple 9 月 9 日发布），12 月为在售新品 ✓。
- **冬季两项**（IBU 赛程）：Le Grand-Bornand 10.–13.12.、首个 Massenstart So 13.12. 12:15（女子）、Sa 12.12. Verfolgung ✓；Hochfilzen 4.–6.12. ✓。
- **TO-FILL 9 项均诚实占位、无预写**（与 KIT §8 一致）：MD12 结果、杯赛 16 强结果、手球结果、Wrapped（全期标注预测）、飞镖抽签（正文未提）、Hochfilzen 结果、联邦参议院日期（P6 "ein Termin stand nicht fest"，Q91）、真实读者来信（P7 披露）、MD12 后积分榜（表格明确标注 "nach dem 11. Spieltag"）✓。
- **不碰国际政治**：全期为德国国内政治（预算、电力税——红线允许的目标国国内政治）、文化、体育、青年生活；无战争、地缘、外交内容 ✓。
- **VOL.8 预告**：So 20.12. 第四主日 ✓、手球决赛 So 20.12. ✓、假期 Mo 21.12. ✓，与 KIT §9 一致。

### 讲解层（葡语）对照
- 全部 Nota/词表/题干说明/答案简析均为葡语原生撰写；注释的德语词均真实出现在正文里（抽查：Adventskranz、Haushalt、Stromsteuer、Abo、kündigen、zustimmen、Suchanfrage、Preisindex、Ankunft、Wiedereinweihung、Schamasch、Lichtträgerin、Prolog、Vorrunde、Hauptrunde、Massenstart、Titelverteidiger、Jahresrückblick、voraussichtlich、Prognose、Gerücht、Session、Beschluss、Begleitgesetz、befristet、Steuermindereinnahmen、Bundeszuschuss、Kerze、anzünden、sollen——全文均有出现）。
- 葡语拼写/语法逐项读过：无错。"SEMANAL ALEMÃO VOL.7"、"EXPLICAÇÕES EM PORTUGUÊS"、"Ver página 3"、"Respostas na página 8"、"Completa/Calcula/Escolhe/Decide/Associa/Ordena/Reescreve" 各题干指令、"À letra, dos artigos deste número"、"Quatro erros frequentes"、"Todas as respostas com notas (pp. 1–8)"、"Texto modelo (100 palavras)" 均正确。
- 德语正文与核心逐行比对（`diff` 核心 text.md vs 本版 text.md）：除 §1 三处外，德语正文零差异；其余 150 处行差异全部是讲解层葡语翻译、家具葡语化、答案简析葡语化——fan-out 应有之变，无德语正文被改动。
- ABSTRACT.txt：单行葡语、无 ASCII 双引号，含刊名、目标语、A2–B2、150 道、真实主题（第三主日/光明节/圣露西节、555,94 亿、电力税、66,80 欧元、手球、Wrapped、丛林营），事实与正文一致 ✓。

### 目录与跨版引用
- P1 目录（S.2–S.8 标题与级别）与各版实际内容一致；"Ver página 3"（P1→P3）✓；"Ver páginas 3 e 7"（本周词）✓；各版 "Respostas na página 8" ✓；P1 "（Seite 6）"、P4 赛程表自指、P7 "mehr dazu auf Seite 7" 自指正确 ✓；页脚 "Página N de 8" 8 版齐全；VOL.7 各处一致（刊头、版眉、页脚、目录）✓。

### 图片与出处
- 6 张图逐张核对：P1 christmarkt.jpg（PD，19 世纪版画；馆藏说法已删，见核心 R2-2）✓、P3 chanukkia.jpg（Pietro Borrani, Turin um 1830，CC0，Met 馆藏）✓、P4 kopfball.jpg（DVIDS，2010，PD；图注未谎称是德甲画面）✓、P5 christkind.jpg（Kepler 1903，PD）✓、P7 lesesaal.jpg（Highsmith，PD）✓、P8 fussball1905.jpg（1905 瑞士–法国，PD）✓；每图均有德语图说 + 小字出处 ✓。

### 版式（8 版逐版看图，cards/ 全页）
- 无溢出、无重叠、无压页脚、无细线穿字；P1 图注与出处行干净；P2 Q14 换行整齐、RECHNEN 框 3 行清晰；P4 赛程表 11 行清晰；P6 图表四档 49/58/63/66,80 与柱长成比例；P8 答案区 150 条全部可读、无截断 ✓。
- P1 头条无首字下沉、P8 完形/对话段 14.625pt 与选项行 13.875pt 低于 §1.1 让步值 15.4pt：两项均为核心第 3 轮已登记的模板偏差 T-2/T-1（全模板共有、协调员已裁定不阻塞定稿），本版未变、未恶化，不重复计为本版问题。

---

## §4 机械门禁实测结果（本轮独立重跑，非复述 KIT）

| 门禁 | 命令（tools/venv/bin/python） | 实测结果 |
|---|---|---|
| 产物哈希 | `sha256sum` 三件 | **与 KIT §5 逐字节一致**：print 14,193,855 B `92106105…`、web 1,679,685 B `865c9b15…`、text 45,643 B `0ae2ffdc…`（1,185 行）；SVG 8 份哈希与 KIT §5 逐一相符 |
| freeze diff | `freeze.py diff --core-svg …/core-de/svg --edition-svg …/2026-w50-de-pt/svg` | **rc=0**：新增 CJK 4 字，全部为 U+3000 表意空格（P1 1 + P8 3）；新增 Latin 串 291（讲解层葡语翻译；KIT 第 8 轮记 288，差 3 为核心重渲染后断行重排所致——逐条核对新增串，全部是葡语讲解层碎片/德语词头+葡语释义，无新增德语正文）；无德语正文被删改（见 §3 比对） |
| p8 compare | `p8.py compare --core-dir …/core-de --edition-dir …/2026-w50-de-pt --target de --total 150` | **CLEAN**：core 150 noted / edition 150 noted，missing=[]、extra_count=0、uncertain=[]、keydiff=[] |
| occlusion audit | `occlusion_audit.py …/2026-w50-de-pt/svg`（含自检） | **0 flags**；自检 OK（6 类 planted 标记 BOXTITLE/COVER/EDGE/FOOTER/LINEX/TEXTX 全部触发，干净对照静默） |
| print/web 文字层 | `pdftotext`（默认模式） | 均为 **46,648 字节、逐字节一致**；两 PDF 均为 8 页、1462.5 × 2025 pt |
| P8 最小字号 | PyMuPDF 逐 span 实测 | print 与 web 版 P8 最小均为 **9.75pt**（恰为 §1.1 下限 9.75pt，不低于下限）；P1–P7 最小 11.62pt |
| PDF 边缘扫描 | `pdf_edge_scan.py …/2026-w50-de-pt` | **8 页、0 TOUCH、0 NEAR**；各边最小墨距 ≥ 53.6pt |
| 150 题 | p8 compare + 全文精读 | 150/150，编号连续，无缺重；150 条答案键逐条验算（见 §3） |

补充记录：
- 本轮未渲染 PDF、未取渲染锁、未修源码、未 commit、未 push、未发 Discord、未跑 lint --write、未手改 index.json；未直接 import content*.py。
- P1 "FRAGEN DER WOCHE" 每问下方的绿色粗横条——目视与几何审计均未发现遮挡文字，判定为装饰条，非问题（与核心第 1/2/3 轮同结论）。

---

## §5 观察项（非问题，不计入，不阻塞；供协调员知悉）

- O-1：P5 "JUGENDWÖRTER" 与 P5 Nota 均把 "der Pfeil" 释为葡语 "lançamento de dardos"（掷镖这个动作），而非 "dardo"（镖本身）。这是核心德语释义 "Darts-Wurf" 的忠实转译，非 fan-out 引入；Q75 题面 "Bei Darts wirft man einen ___." 键 "Pfeil" 不受影响。是否改释义属核心层决定，本轮不计为问题。
- O-2：P7 "DER WERKZEUGKASTEN" 把 "die Kerze" 释为 "uma luz de cera"，同样是核心德语释义 "ein Licht aus Wachs" 的忠实转译；"uma vela de cera" 更自然，但不构成错误。本轮不计为问题。

---

## §6 下一步（给协调员）

1. 本轮结论：**未定稿**——唯一阻塞项是 §1 的已知核心缺陷（P2 三处 Mittwoch）；版级问题为零。
2. 修复指向：从已修复的核心（源码三处已改、SVG 已于 2026-12-01 05:14 UTC 重渲染为 Donnerstag）重新 fan-out 同步本版三处，改 "Mittwoch" → "Donnerstag"（P2 正文、P2 "DAS DEUTSCHLANDTICKET" 框、P2 RECHNEN 框 Achtung 句），整期重渲染。
3. 按 SOP §8.4，修复重渲染后须**从头再做一轮全量校对**，一整轮零问题方可定稿。本校对员不执行修复与重渲染。
