# 校对报告（第 3 轮）— 2026-W50 de-pt

- 版：2026-w50-de-pt（Deutsch × Português），刊期 2026-12-07–2026-12-13，VOL.7
- 校对：第三轮独立校对（fix1 后全量重校），2026-12-02（UTC），由第十五任恢复协调员 13:33 UTC 派出
- 方法：SOP §8（本地版 commit 1462daca）。全文重读 print PDF（主）+ web PDF 复核；全部 150 题答案独立重推；全部日期星期逐日核对；全部事实断言按 2026-12-02 来源逐项新鲜核实；fix1/fix2/fix3 逐层核对（源码 / SVG / print / web / .text.md 五层）；葡语讲解层审计；全部机械门禁独立重跑（本轮日志后缀 r3b，与 10:39 的上一份 round3 文件及其日志相互独立）；8 张卡面逐张目检。上一份 round3 报告与 KIT 不作证据，本轮结论全部出自本轮重跑与新鲜核实。
- 说明：本轮开始时版目录已存在一份 10:39 的 proofread-round3.md（同名文件），本报告为 13:33 派单后的独立重校，覆盖该文件；结论一致（零问题），但全部证据均为本轮新跑。

## 结论：定稿

**零问题。** fix1（Donnerstag）与 fix2 E1–E4、fix3（spielt）全部五层在位、无旧串残留；150 题答案全对；日期、星期、算术全部正确；新鲜核实的全部事实断言与正文一致；葡语讲解层无德语残留、无内部标记；全部机械门禁通过；8 张卡面无溢出、无重叠、无压页脚、无词框/列表跨栏断裂。

## 1. 产物 SHA（与 KIT §5 逐字节一致，实测）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print `Die-Lucerna-VOL7-de-pt.pdf` | 14,194,551 B | `30fefda0ea6169eb646825573a371b547448d3bb117fa8acdb5eaa86c70bb6a6` |
| web `Die-Lucerna-VOL7-de-pt-web.pdf` | 1,680,376 B | `47637c982e8cc31b665c6b02326f2c927cfe4e8372e802b6cdd803ac3fd5f1af` |
| `2026-w50-de-pt.text.md` | 45,801 B / 1185 行 | `ae5f36906bf5d6fc157febef13bc1e1d4e13fc343909f8f294145332a8f8e7c2` |

双 PDF 各 8 页，1462.5 × 2025 pt；web < 7 MB。print/web 文字层逐字节一致（pdftotext 各 46,807 字节，`cmp` 干净）。ABSTRACT.txt SHA `81b2d7acde0d163b36947de392e053401b86da4d3a41f48c45026b3cf77d1092`，与 KIT 一致。

## 2. fix1 / fix2 / fix3 五层验证（源码 / SVG / print / web / .text.md）

SVG 层用文本节点拼接后核对（SVG 原始 grep 会因 tspan 断行报 0，属提取假象）；print 层个别长句因 pdftotext 栏间穿插在 flat 文本中不相邻，已用 -layout 模式与分词定位逐一确认在位。计数为整串出现次数。

| 项 | 源码 | SVG | print | web | .text.md |
|---|---|---|---|---|---|
| fix1 `Donnerstag, dem 10. Dezember`（×3：content12.py:169/:241、content34.py:22） | 3 | 3（p2×2、p3×1，拼接后） | 2（第 3 处为框内无 dem 句，见下行） | 2 | 3 |
| fix1 `Kündigen bis Donnerstag, 10. Dezember!`（content12.py:181） | 1 | 1 | 1 | 1 | 1 |
| E1 `Beschlussempfehlung`（content56.py:157） | 1 | 1 | 1 | 1 | 1 |
| E1 `Drucksache 21/9062` | 1 | 1（拼接后；分词各 1×） | 1（分词各 1×，栏间穿插） | 1 | 1 |
| E1 `Wer 560,92 zitiert`（content56.py:157 + content7.py:121） | 2 | 2（p6 + p7） | 2 | 2 | 2 |
| E1 P7 gloss `560,92 não é a decisão`（content7.py:121） | 1 | 1 | 1 | 1 | 1 |
| E2 `wird am 1. und 2. Dezember gespielt`（content34.py:151） | 1 | 1（拼接后） | 1 | 1 | 1 |
| E3 `Freitag, dem 18. Dezember`（content56.py:160） | 1 | 1 | 1 | 1 | 1 |
| E3 Q91 键 A 注 `Der Termin steht fest`（content56.py:254，题干选项 A） | 1 | 1（拼接后） | 1 | 1 | 1 |
| E3 Q91 P8 键：`p8.py extract` 91 → `A`；`compare` keydiff=[] | — | ✓ | ✓ | ✓ | `91. A` 1× |
| E4 `der Pfeil — o dardo`（content56.py:45，core-de 对应 `der Wurfpfeil`） | 1 | 1 | 1 | 1 | 1 |
| E4 `Pfeil` / `o dardo`（content56.py:123 练习） | 2 | 2 | 2 | 2 | 2 |
| fix3 `Deutschland spielt am Freitag, dem 4. Dezember, gegen Schweden`（content34.py:150） | 1 | 1（拼接后） | 1（栏间穿插，分词定位确认） | 1 | 1 |
| fix1 P4 `die Ergebnisse erscheinen in VOL.8`（content34.py:150，与 core-de 逐字节一致） | 1 | 1 | 1 | 1 | 1 |

旧串五层全部为 0：`Mittwoch, dem 10. Dezember`、`aus dem Entwurf ist falsch`、`Wer den Entwurf zitiert`、`wurde am 1. und 2. Dezember gespielt`、`muss sich noch mit dem Begleitgesetz befassen`、`Darts-Wurf`、`spielte am Freitag`、`die Ergebnisse stehen noch aus`、`uma luz de cera`。其余 `Mittwoch` 均为无关处（欧冠 Di/Mi 8./9.12.、Wrapped 预测 Mi 2.12.、P8 练习）。`spielte` 全版仅剩 Q118 选项 C（正确答案为 A `spielt`）。

## 3. 全文与答案

- `.text.md` 1185 行逐行重读，print PDF 文字层对照。P1–P8 内容、页码、交叉引用（目录 S.2–S.8、`Ver página 3`、`Ver páginas 3 e 7`、`Respostas na página 8`、页脚 `Página N de 8`）全部一致；VOL.7 一致；`TO-FILL` 字面 0 处。
- **150 题答案逐题独立重推：150/150 正确。** 题干编号 1–149（25–28、52–55、141–144 为分组题），150 为无编号的开放写作题（H SCHREIBEN，设计如此）；答案附录 1–150 顺序、无缺无重（8 个分节首项 1/11/29/47/65/83/101/113 逐行定位确认在位）。
- MUSTER 空白切分 **100 词**（实测计数），与标注 `(100 palavras)` 一致。
- P7 引句 8 条逐字出自正文（每条在正文 + P7 各出现 2 次），页码标注（pp. 1/3/3/2/5/4/6/6）与级别标注全部正确。
- 日期/星期（`date -d`，Europe/Berlin）：Mo 07.12. / Di 08.12. / Mi 09.12. / Do 10.12. / Fr 11.12. / Sa 12.12. / So 13.12.2026；Fr 27.11. 预算表决；So 29.11. 第 1 将临主日；So 06.12. 第 2 将临主日；So 20.12. 第 4 将临主日；Fr 04.12. 光明节开始、Sa 12.12. 结束、Fr 11.12. 第 8 支蜡烛；Mi 02.12. Wrapped 预测日；Mo 30.11. 同意截止；Mo 21.12. 圣诞假期开始；Fr 18.12. 联邦参议院；Do 24.12. 平安夜；Fr 2027-01-01 票价生效。全部正确。
- 算术：63 + 3,80 = 66,80；3,80 × 12 = 45,60；13.12. + 7 日 = 20.12.；13.12.→24.12. = 11 日；5 + 10 + 1 = 16 州；3.500 kWh × 2,32 ct ≈ 81 €/年；2,05 → 0,1 ct = 1,95 ct 净，× 1,19 ≈ 2,3 ct 含税；36 = 1+2+…+8 支光明节蜡烛 + Schamasch。全部正确。
- ABSTRACT.txt：单行葡语，含刊名、目标语、A2–B2、150 题、真实主题（将临主日、光明节、圣露西娅节、2027 预算 555,94 mil milhões、电力税、Deutschlandticket 66,80 €、女子手球欧锦赛、Spotify Wrapped、丛林营传闻），与正文事实一致；560,92 错误未出现于摘要（正文仅作旧数辨析）。

## 4. 事实新鲜核实（2026-12-02 来源，多源）

- **预算 / E1**：bundestag.de——Fr 27.11.2026、90 分钟终辩后通过，€555,94 Mrd.，316:260、无弃权；Drucksache 21/9062 确为财政委员会修正文件之一（21/9002、21/9008、21/9032、21/9060、21/9061、21/9062、21/9063、21/9301 并列）；560,92 为先前 envisaged 数（finchannel）。正文 E1 表述与官方记录逐项一致。
- **电力税 / E3**：Bundestag 27.11. 通过 Haushaltsbegleitgesetz，2027 年 20,50 → 1 €/MWh（家庭 2,05 → 0,1 ct/kWh，含税约 2,3 ct 减免），仅限 2027 年，4,98 Mrd. € Mindereinnahmen；Bundesrat 无需同意、仅可启动调解委员会或提出异议，下一次全会 Fr 18.12.2026，期限最迟 18.12.；附带糖饮料税、烈酒税 +20%、削减养老补贴。全部与正文一致。
- **Deutschlandticket**：2027-01-01 起 €66,80/月（63 → 66,80，+3,80/月、+45,60/年，首次按价格指数）；15.10. 前签约者须在 30.11. 前同意，否则 12-31 终止；解约须在 10.12. 前到 Bahn（Move 亦确认 10.12. 截止）。全部与正文一致。
- **女子手球欧锦赛**：12-03–12-20，五国合办；德国 F 组、布拉迪斯拉发；Fr 04.12. 18:00 对瑞典、So 06.12. 18:00 对塞尔维亚、Di 08.12. 18:00 对斯洛伐克；小组前二进卡托维兹主轮；决赛周 18.–20.12. 卡托维兹；队长 Antje Döll（teamdeutschland.de / dhb.de / handball-world.news）。全部与正文一致。
- **飞镖世锦赛**：11.12.2026–03.01.2027、Alexandra Palace、首次移师 Great Hall、每场 >5.000 观众、卫冕冠军 Littler；11-30 抽签确认恰好九名德国选手，正文「mindestens neun」仍成立；开幕 Fr 11.12. 20:00（pdc-europe.tv / darts-wm.org）。全部与正文一致。
- **丛林营**：第 20 季、2027 年 1 月、首次 18 集（最长一季）；RTL 迄今未确认任何候选人；Bild 点名 Michelle、Serkan Yavuz、Thomas Helmer（另有 Isabell Horn 等），均为未证实「soll」传闻，与正文表述一致。
- **Spotify Wrapped 2026**：截至 12-02 10:45 尚未发布，无官方日期；11-30 预热 "2026 Wrapped drops soon"；近五届均在周三发布（2021-12-01、2022-11-30、2023-11-29、2024-12-04、2025-12-03）；12-02 为预测、未确认。正文「明确为预测、非确认」「voraussichtlich」的写法诚实；统计口径「1 月 1 日至约 11 月中旬」与 Spotify 2025 官方方法说明一致。
- **德甲第 13 轮**：Fr 11.12. 20:30 HSV–Schalke；Sa 12.12. 15:30 Paderborn–Elversberg、Köln–Leipzig、Stuttgart–Union、Dortmund–Augsburg；Sa 18:30 Gladbach–Frankfurt；So 13.12. 15:30 Mainz–Freiburg、17:30 Hoffenheim–Bayern、19:30 Bremen–Leverkusen。第 11 轮后积分榜：Dortmund 24、Bayern 23、Freiburg 23、Leipzig 22、Leverkusen 22。
- **欧冠第 6 轮**：Di 08.12. 21:00 Bayern–Slavia、Man. United–Leipzig；Mi 09.12. 21:00 Dortmund–Inter、Stuttgart–Lille。第 5 轮后积分：Dortmund 10、Bayern 8、Stuttgart 7、Leipzig 6。
- **光明节 5787**：Fr 04.12. 日落至 Sa 12.12. 夜幕；第 8 支蜡烛 Fr 11.12.；含两个安息日；36 支蜡烛 + Schamasch。
- **《Der Kater mit Hut》**：德国影院首映 Do 10.12.2026，动画片，本周最大德语院线新片。
- **圣诞市场排名**：Ferienwohnungen.de，2025 年 11/12 月每 1.000 居民 Google 搜索量——Nürnberg 1.345、Aachen 1.257、Erfurt 1.236；正文正确标注为搜索热度、非游客数。
- **购物季**：约 60% 德国圣诞购物者用 KI-Tools 找礼物；常搜：PlayStation 5、iPhone 18 Pro、Nintendo Switch 2（Google Shopping Report 2026，2026-11-24 发布）。
- **冬季两项**：Hochfilzen 4.–6.12.；Le Grand-Bornand 10.–13.12.；首个 mass start So 13.12.，女子 12:15；追逐赛 Sa 12.12.。
- **DFB-Pokal**：16 强 1.–2.12.2026；八强 2027 年 2 月（「Viertelfinale erst im Februar 2027」正确）。八场 16 强结果正文如实推迟至 VOL.8，未编造。
- **圣诞假期**（KMK）：5 州自 Mo 21.12.（Hamburg、Mecklenburg-Vorpommern、Saarland、Sachsen-Anhalt、Schleswig-Holstein），10 州自 Mi 23.12.，Bayern Do 24.12.。

## 5. 葡语讲解层审计

- 全部 Nota 句、题干指令、答案附录简析逐项读过：讲解层全部为葡语；答案附录括号注中仅 2 处德语词，均为合法引用的德语键（`sollen + haben`；Q139 注释中引用的主动句 `Der Staat senkt die Stromsteuer`，即答案本身）。
- 内部标记扫描：TO-FILL / TODO / FIXME / XXX / Lorem / placeholder / SOP / KIT / cover / lint 全部 0 处。
- `ERKLÄRUNGEN AUF DEUTSCH` 0 处；P7 工具箱、引句、诊所全部为葡语。
- fix1 四项在卡面 P7/P4 上肉眼可见：工具箱 `die Kerze = uma vela (de cera)`、8 条引句葡语释义、4 条诊所葡语注释、P4 手球句新句。

## 6. 机械门禁（本轮独立重跑，全部通过；日志后缀 r3b）

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline` | rc=0，8/8 SVG 与重建逐字节一致 |
| `freeze.py diff`（core-de 对照） | rc=0；新增 CJK 4（全为 U+3000 表意空格：P1×1 + P8×3）；新增 Latin 306（fix 前 288，+18 为 fix1 葡语改写）。删除串共 257 条、**最长 ≤30 字符**（均为断行碎片），无任何德语正文长句被删；P8 长串仅为答案简析断行 |
| `p8.py extract` | 150/150 |
| `p8.py compare` | rc=0，CLEAN：core 150 题已注 / 本版 150 题已注，missing=[]、extra=0、uncertain=[]、keydiff=[]；Q91 键 A |
| `occlusion_audit.py` | rc=0，自检 OK（6 类预埋遮挡 BOXTITLE/COVER/EDGE/FOOTER/LINEX/TEXTX 全部触发，干净对照静默），0 flags |
| `boxtitle_check.py` | rc=0，26 titles、238 body lines，0 DEFECT / 0 OBSERVE / 0 marginal |
| `spill_sweep.py` | rc=0，32 boxes、80 candidates，0 SPILL / 80 OBSERVE |
| `sweep_text_overflow_de.py` | rc=0，0 flags（right > 1890 或 y > 2690） |
| P8 最小字号（PyMuPDF，双 PDF） | 9.75pt，恰为 SOP §1.1 下限；P1–P7 最小 11.62pt |

日志：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-pt-round3/`（`freeze-baseline-r3b.log`、`freeze-diff-r3b.log/json`、`p8-extract-r3b.log/json`、`p8-compare-r3b.log/json`、`occlusion-r3b.log/json`、`boxtitle-r3b.log`、`spill-r3b.log`、`sweep-r3b.log`、`print-r3b.txt`、`web-r3b.txt`、`print-r3b-layout.txt`、`five-layer-r3b.sh`）。

## 7. 卡面目检（8 张逐张，1950 px）

| 页 | 结果 |
|---|---|
| P1 front | 干净。刊头、横幅、头条、导读、DIE WOCHE IN ZAHLEN、FRAGEN DER WOCHE（5 问 + 装饰绿条）、IN DIESER AUSGABE、DAS WORT DER WOCHE、图片 + 图说 + 来源、BLITZQUIZ 7–10 均完整；无溢出、无重叠、无压页脚 |
| P2 leben | 干净。DIE ADVENTSZEIT（4 条）、RECHNEN WIR MAL、DAS DEUTSCHLANDTICKET、WUSSTEN SIE DAS?、UND SIE?、A–D 练习（含 D 词表 25–28 + a–d 选项）均完整 |
| P3 kultur | 干净。DREI LICHTERFESTE、FESTWÖRTER（6 条）、UND SIE?、DER TIPP、图片 + 图说 + 来源、A–D 练习均完整 |
| P4 sport | 干净。DER SPIELPLAN（11 行）完整；图片 + 图说；手球句已为新句「Deutschland spielt am Freitag, dem 4. Dezember…」；A–D 练习完整 |
| P5 jugend | 干净。DER WOCHENPLAN（7 行）、WRAPPED & DSCHUNGELCAMP、JUGENDWÖRTER（6 条，末条 `der Pfeil — o dardo`）、UND SIE?、图片 + 图说、A–D 练习均完整 |
| P6 vertiefung | 干净。DIE ZAHLEN、DIE DEBATTE IN EINEM SATZ、DER HAUSHALT IN DER WOCHE、价格图（49/58/63/66,80 € 柱长成比例）、E1/E3 段落、A–D 练习均完整 |
| P7 sprache | 干净。fix1 全部可见：工具箱 `die Kerze = uma vela (de cera)`、8 条引句葡语释义、4 条诊所葡语注释；SÄTZE DER WOCHE 8 条、FEHLERKLINIK 4 条、LESERBRIEFE、NOCH EIN WORT、VOL.8 预告条均完整 |
| P8 uebungen | 干净。A 填空 113–120 + 选项、B 121–128、C 阅读 129–132、D 133–136、E 137–140、F 词表 141–144、G 对话 145–149、H 写作 + MUSTER（100 词）、ANTWORTEN 附录（1–150）、图片 + 图说均完整可读 |

**词框/列表跨栏断裂单项**：逐页核对——P1 FRAGEN/目录、P2 ADVENTSZEIT/RECHNEN/D 词表、P3 FESTWÖRTER/DREI LICHTERFESTE、P4 SPIELPLAN、P5 WOCHENPLAN/JUGENDWÖRTER、P6 ZAHLEN/价格图、P7 WERKZEUGKASTEN/SÄTZE 8 条/FEHLERKLINIK 4 条、P8 F 词表/G 对话/ANTWORTEN 附录，全部完整、无任何框或列表在中途跨栏断裂（P2 D 栏目标题与条目分栏、P3 D 栏目标题与条目分栏、P8 答案附录跨栏续接均为正常版式流转，条目本身完整）。

## 8. 沿用观察（非问题，不构成未定稿理由）

- round 2 的 O-1（P4 赛程表未列瑞典赛，正文 + 脚注已说明）、O-2（Q99 "Mindestmaß" 仅见于词表/答案，未出现正文）：继承自 core-de，本轮确认状态未变，不作问题。
- 继承模板偏差 T-1（P8 填空/对话 14.625pt、选项 13.875pt，低于 15.4pt 特许值）与 T-2（P1 导读无首字下沉）：core-de 第 7 轮已登记，本版未变，不作问题。

## 9. 本轮未改动

未改任何版文件、未重渲染、未跑 `lint --write`、未 commit/push、未取渲染锁、未直接 `import content*.py`；工作日志与门禁输出仅写入 `hidden_files/w50/scratch-de-pt-round3/`（后缀 r3b 的新文件；未覆盖 10:39 上一轮的日志）。
