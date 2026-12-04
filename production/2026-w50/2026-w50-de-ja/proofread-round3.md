# 校对记录 Round 3 — 2026-W50 · Deutsch × Japanese (2026-w50-de-ja)

- **校对员**：独立第三轮（fix1 后重校；从头完整做，不抄 round2 结论；round2 结论逐项独立复验）
- **校对时间**：2026-12-02 10:15–11:00 EST（fix1 渲染完成 2026-12-02 10:02–10:07 UTC 之后）
- **结论：未定稿** — fix1 的 21 处日译全部在位、德语旧串 0 残留（R2-1 已修好）；但本轮目检发现 1 项新布局缺陷（**R3-1：P3 练习 B 词框被分栏切断，第二行孤悬在下一栏顶部**）。另有 2 项核心继承的次要问题（M1、M2，仍在，须核心编辑裁定，不单独阻本版）。按 SOP §8.4 与仓内 AGENTS.md（定稿须"一整轮全量校对零问题"），须修复 R3-1 并重渲染后从头再做一轮全量校对，零问题方可定稿。
- **校对范围**：全文 1185 行（text.md）逐行精读；150 题逐题独立重推；全部"星期 + 日期"配对逐项 `date -d` 核验；核心事实逐项查公开来源新鲜核查；8 张卡面逐张目检（从本次 print PDF 新渲 100dpi PNG）；全部标准门禁只读重跑；日语讲解层审计（freeze-diff 移除串全量分类 + 残留扫描）。
- **只读核验**：未改任何版文件、未重渲染、未跑 insert.py、未 commit、未 push、未跑 lint --write、未手改 index.json、未取渲染锁、未 import content*.py（只读文本比对）。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-ja-round3/`（门禁日志、PDF 文本、8 张目检 PNG、R3-1 证据放大图 `p3-col2top.png` / `p3-col1bottom.png` / `r2-p3-col2top.png`）。

## §0 产物核验（与 brief 三产物 SHA 逐字节一致）

| 产物 | 实测 | 结论 |
|---|---|---|
| Print PDF `Die-Lucerna-VOL7-de-ja.pdf` | 16,933,760 字节，SHA-256 `5ab978d054e7fe26c6d8a9b3d4a9e29a66af0ccd122c6cc654a5a3f37bd5885b`，8 页，1462.5 × 2025 pt | 与 brief 一致 ✓ |
| Web PDF `Die-Lucerna-VOL7-de-ja-web.pdf` | 2,007,547 字节（< 7 MB），SHA-256 `79bc08e2b4547a44cf34cac7a9c335945e6f108ef3960d4614dc6ad223c91d22`，8 页 | 与 brief 一致 ✓ |
| `.text.md` `2026-w50-de-ja.text.md` | 46,604 字节，1185 行，SHA-256 `17468b21e284bb851050b3f33f54c7ba0bd096aa365c98fca9312aa940f5d3bb` | 与 brief 一致 ✓ |

## §1 问题总表

| 编号 | 位置 | 问题 | 性质 | 归属 |
|---|---|---|---|---|
| **R3-1（次要，布局）** | P3 练习 B（WÖRTER AUS DEM TEXT）词框 | 词框两行被分栏切断：第 1 行在第 1 栏底部，第 2 行「Lichtträgerin · Prolog」孤悬在第 2 栏顶部、直接压在 Q34 上方（见 §2） | 练习词框跨栏断裂；5 个词均在、可读、可做题，但版式明显断裂，读者须跨栏拼合词框 | 本版 fan-out 修复（核心词框完整，见 §2 对照） |
| M1（次要） | P4 赛程表 | 漏列瑞典一场（Fr 04.12. 18.00 Deutschland – Schweden）；正文与表下注均提及瑞典场 | 内容不一致；继承自 core-de（core 文本同缺） | 核心编辑裁定 |
| M2（次要） | P6 Q99 | 考了正文未引入的词 Mindestmaß（词框排除法可做对） | 教学弱项；继承自 core-de（core Q99 相同） | 核心编辑裁定 |

## §2 R3-1 — P3 练习 B 词框被分栏切断（次要，布局）

### 现象（print PDF 渲染成品上目视确认）

- P3 练习 B「WÖRTER AUS DEM TEXT」词框应为两行：`Adventskranz · Chanukkia · Schamasch · Lichtträgerin · Prolog`（text.md 第 375 行）。
- 实际渲染：第 1 行 `Adventskranz · Chanukkia · Schamasch ·` 落在第 1 栏最底部（页脚线上方最后一行）；第 2 行 `Lichtträgerin · Prolog`（橄榄绿粗体）出现在第 2 栏练习区最顶部、直接压在 Q34 题号上方，与词框本体及 B 栏目标题完全脱离，看上去像 Q34 的一条 stray 标题。
- 5 个词全部在版、可读，Q34–Q38 仍可凭词框做题；无文字丢失、重叠或截断；occlusion / boxtitle / spill 门禁均为 0（门禁不覆盖跨栏断裂）。

### 坐标证据（本轮实测）

- 第 1 行：SVG `x=88.0, y=2536.1`（第 1 栏）；print PDF P3 bbox `[66.0, 1891.0, 363.2, 1906.0] pt`。
- 第 2 行：SVG `x=538.5, y=1834.2`（第 2 栏）；print PDF P3 bbox `[403.9, 1364.7, 562.6, 1379.7] pt`，字号 15.0pt，颜色 0x46581f（与词框同色）。
- 证据放大图：`scratch-de-ja-round3/png/p3-col2top.png`（第 2 栏顶部孤行）、`p3-col1bottom.png`（第 1 栏底部 B 标题 + 说明、第 1 行在其下）。

### 归属核实（非核心继承，非 fix1 引入）

- **核心对照**：core-de 同一词框两行完整在第 2 栏（SVG `x=538.5, y=1893.7 / 1920.7`），紧贴 B 栏目标题下方，未断裂。故 R3-1 是本版 fan-out 特有：日语题干说明行高把 B 栏推到第 1 栏底部，词框第二行溢到下一栏顶。
- **fix1 前后**：round2 旧渲染（`scratch-de-ja-round2/page-3.png`）同一位置已有此孤行（`r2-p3-col2top.png`），fix1 未引入也未修掉；round2 目检漏检（其 P3 栏只写了"干净"）。本轮为首次检出。
- **其余词框已验无同类问题**：P2 D 组（25–28 + a–d 定义）完整在第 4 栏；P5 B 词框（Wrapped · Top-Künstler · Gerücht · Prognose · Session · Pfeil）完整两行；P6 D 词框（Haushalt · Stromsteuer · Mindestmaß · Kilowattstunde）完整两行。其余各页栏顶首行均为文章续行（正常分栏），无孤悬词框碎片。

### 严重度与修复指向

- **次要（minor），但阻定稿**：内容无损失、可做题；但词框断裂是读者肉眼可见的版式缺陷，且定稿标准为"一整轮全量校对零问题"。不降级为"已知记录"——这是本版特有、可修的缺陷，不是核心继承的模板偏差（T-1/T-2 类）。
- **修法建议**：让词框与其 B 栏目标题 + 说明保持在同一栏——例如把 B 块整体移至第 2 栏顶（或给词框段加 keep-together / 栏前断行），使词框如 core 一样完整呈现在一栏内。修后重渲染整期，再从头做一轮全量校对（round 4）。
- **注意**：修复只动 P3 练习区分栏，勿动 P3 正文/词表；修后须重验 P3 练习区全部题号 29–46 的位置与词框完整性。

## §3 fix1 验证 — R2-1 的 21 处日译全部在位（21/21，0 残留）

- **方法**：逐串在四处核验——SVG 文本、print PDF 块级文本（`get_text("blocks")`；注意 PyMuPDF `sort=True` 会交错多栏文本，整页子串搜索对 10 串失效，块级搜索为准）、web PDF 块级文本、`.text.md`。21/21 四处全在。
- **德语旧串**：0 处残留（SVG、双 PDF、.text.md 全查；刊头旧独立行已无，新行 `WÖCHENTLICH AUF DEUTSCH　毎週` 在 SVG 与 print 刊头在位）。
- **目视复核**：P1 刊头 + 本周一词日译、P2–P5 UND SIE? 各 4–5 行日译、P7 导语日译、Sätze der Woche 8 条 gloss、Fehlerklinik 4 条释义、NOCH EIN WORT、LESERBRIEFE defer 句、Werkzeugkasten 6 条——8 张 PNG 逐张看过，全部在位、无溢出、无重叠（见 §5 末）。
- **结论**：R2-1 已彻底修好，fix1 渲染（SHA 见 §0）即为本次校对对象，无需再动。

## §4 M1 / M2（核心继承，次要，仍存在，未修）

### M1 — P4 赛程表漏列瑞典一场

- **本版现状**：P4 `DER SPIELPLAN` 只有 `So 06.12. 18.00 Handball-EM: Deutschland – Serbien` 与 `Di 08.12. 18.00 Handball-EM: Deutschland – Slowakei`，无 `Fr 04.12. 18.00 Deutschland – Schweden` 一行；正文写明两场，表下注亦写 "(Schweden, Serbien)"。本轮 print 目视 + 文本核实：`Deutschland – Schweden` 表内 0 行，"Schweden" 正文提及 7 处。
- **继承核实**：core-de 同表同样只列两行，属核心原文问题。**不单独阻本版定稿**，须核心编辑裁定（补一行或加表头说明），核心改后同步全部 de 版。

### M2 — Q99 考了正文未引入的词 Mindestmaß

- **本版现状**：P6 Q99 "Das europäische ___ liegt bei 0,1 Cent."，词框含 Mindestmaß，答案 Mindestmaß；P6 正文从未出现 "Mindestmaß" 一词。词框排除法可做对。core-de Q99 完全相同。**不单独阻本版定稿**，须核心编辑裁定（正文补一句或换题）。

## §5 全量重校记录（本轮独立做）

### 星期 + 日期（`date -d`，Europe/Berlin 实测，全部正确）

So 13.12. / Sa 12.12. / Fr 11.12. / Do 10.12. / Fr 04.12. / Fr 27.11. / Di 08.12. / Mi 09.12. / Mo 30.11. / Mo 21.12. / So 29.11. / So 06.12. / So 20.12. / Mi 02.12. / Di 01.12. / Mo 07.12. / Fr 18.12. / Mi 23.12. / Do 24.12.；文中全部"星期 + 日期"配对与之相符；P5 周计划 Mo 07.12.–So 13.12. 全对。

### 事实新鲜核查（2026-12-02 当日新查，全部与正文相符）

- **E1 预算**：Bundestag 2026-11-27 通过，90 分钟终辩，555,94 Mrd.、316:260、无弃权、较 2026 年 +31,40 Mrd.；Drucksache 21/9062 将 555,435,744,000 改为 560,916,860,000（委员会建议，非政府草案）。P6 改写句每个分句均准确 ✓。
- **Stromsteuer**：20,50 → 1 €/MWh（住户 2,05 → 0,1 ct/kWh）、仅至 31.12.2027、减收 4,98 Mrd.、3500 kWh 约省 81 €（3500 × 1,95 ct × 1,19 ≈ 81,22 €，含增值税约 2,3 ct）；Bundesrat 下次全会 2026-12-18 ✓（支撑 Q91 键 A）。
- **Deutschlandticket**：63 → 66,80 €（2027-01-01 起）；49（2023-05）→ 58（2025-01）→ 63（2026-01）；2027 年起指数机制；10 月 15 日前签约者须 11 月 30 日前同意调价、12 月 10 日前可解约——全部相符 ✓。
- **德甲 13 轮**（12 月 11–13 日）：HSV–Schalke 周五 20:30；周六 15:30 Paderborn–Elversberg、Köln–Leipzig、Stuttgart–Union、Dortmund–Augsburg；周六 18:30 Gladbach–Frankfurt；周日 15:30 Mainz–Freiburg、17:30 Hoffenheim–Bayern、19:30 Bremen–Leverkusen——全部相符；11 轮后积分榜（多特 24、拜仁 23、弗赖堡 23、莱比锡 22、勒沃库森 22）与 11 轮赛果一致 ✓。
- **欧冠 6 轮**：Bayern–Slavia 周二 12 月 8 日 21:00 CET、Man Utd–Leipzig 同日、Dortmund–Inter 周三 12 月 9 日、Stuttgart–Lille 同日 ✓；5 轮后积分（多特 10、拜仁 8、斯图加特 7、莱比锡 6）✓。
- **手球女欧 F 组**：布拉迪斯拉发；德国–瑞典 周五 12 月 4 日 18:00、德国–塞尔维亚 周日 12 月 6 日 18:00、斯洛伐克–德国 周二 12 月 8 日 18:00；前二进卡托维兹主轮；决赛周末 12 月 18–20 日 ✓（佐证 M1 是真实遗漏：瑞典场确实存在）。
- **飞镖世锦赛**：2026-12-11 周五开幕、Alexandra Palace Great Hall（首次；每场 5,000+ 观众——3,200 为旧 West Hall 数）、决赛 2027-01-03、Littler 卫冕、至少 9 名德国选手（纪录）✓；抽签 11 月 30 日 ✓。
- **冬季两项**：Le Grand-Bornand 12 月 10–13 日、女子集体出发 周日 12 月 13 日 12:15 ✓；霍赫菲尔岑 12 月 4–6 日、女子追逐 周六 12 月 12 日 12:15 ✓。
- **Spotify Wrapped 2026**：截至 12 月 1 日尚未发布；12 月 2 日（周三）为预测、未证实；Spotify 11 月 30 日 teaser "drops soon"；2021 年以来均为星期三发布（2021-12-01、2022-11-30、2023-11-29、2024-12-04、2025-12-03）✓。正文全程明确标注为预测（"ausdrücklich eine Prognose, keine Bestätigung"），写法诚实。截止口径"1 月 1 日至 11 月中旬左右"与 Spotify 官方口径一致（F-2 驳回成立，见 §7）。
- **Dschungelcamp 2027**：第 20 季、2027 年 1 月、首次 18 集（"längste Staffel ever"）、RTL 未确认任何候选人；Bild 点名 Michelle、Serkan Yavuz、Thomas Helmer（均为 "soll" 未证实）✓。注：Serkan Yavuz 11 月 22 日据报否认了传闻——正文因全部标注为未证实传闻，仍诚实，无问题。
- **光明节 2026**：12 月 4 日傍晚开始、12 月 12 日夜结束；第 8 支蜡烛 12 月 11 日点燃；36 支 + shamash（1+…+8=36）；两个安息日 ✓。
- **其余**："Der Kater mit Hut" 德国上映 2026-12-10 周四、动画片 ✓；iPhone 18 Pro 为真实在售产品（2026-09-09 发布），"Oft gesucht" 写法可成立 ✓。

### 150 题核对（本轮逐题独立重推，无错题）

- text.md 答案附录 150/150 全在；p8 extract 150/150；p8 compare **CLEAN**（missing=[] extra=0 uncertain=[] keydiff=[]）。
- 逐题重推要点：Q25–28 配对 b/d/a/c ✓；Q39 B（36 + Schamasch）✓；Q52–55 b/d/a/c ✓；Q56–59 mehr/später/früher/mehr ✓；Q83–88 图表 A/C/B/B/B/A ✓；Q91 A ✓；Q93 wurde / Q94 ob / Q95 sucht / Q96 beginnt ✓；Q99 Mindestmaß（M2，词框排除法）✓；Q100 Kilowattstunden（复数）✓；Q113–120 A/A/A/B/A/A/A/B ✓；Q139 主动句 "Der Staat senkt die Stromsteuer 2027 auf 0,1 Cent." ✓；Q141–144 b/c/d/a ✓；Q145–149 A/B/A/A/A ✓；Q150 开放题 ✓。
- MUSTER 范文独立重数 = **100 词整**，与"(100語)"标注相符。
- 数学复核：63 + 3,80 = 66,80；3,80 × 12 = 45,60；49 → 58（+9）、58 → 63（+5）；13.12 − 2 天 = 11.12；20.12 − 13.12 = 7 天；555,94 − 524,54 = 31,40；3500 × 1,95 ct × 1,19 ≈ 81,22 € ✓。
- P7 金句 8 句逐字出自本期正文，页码标注（S.1/S.3/S.3/S.2/S.5/S.4/S.6/S.6）全部正确 ✓。

### 8 版逐版看图（从本次 print PDF 新渲 PNG，100dpi）

- **P1**：干净，无溢出/重叠/压页脚；图片 + 出处无误；fix1 #1/#2 在位（刊头「毎週」、本周一词日译）；T-1（无首字下沉）仍在，见 §7。
- **P2**：干净；UND SIE? 日译 5 行在框内无溢出；练习区无重叠。
- **P3**：**发现 R3-1**（见 §2）；其余干净：FESTWÖRTER、注、图片 + 出处、UND SIE? 日译 4 行均在位。
- **P4**：干净；UND SIE? 日译 4 行在位；赛程表目视确认 M1（无瑞典行，有塞尔维亚/斯洛伐克行）；手球句现在时、DFB 未来时在位。
- **P5**：干净；UND SIE? 日译 4 行、JUGENDWÖRTER、词框两行完整；周计划日期全对；图片 + 出处无误。
- **P6**：干净；图表比例正确（49/58/63/66,80）；D 词框完整两行；Q99 在位（M2）。
- **P7**：干净；fix1 全部在位——Werkzeugkasten 6 条日译、LESERBRIEFE defer 句日译、NOCH EIN WORT 日译、Sätze der Woche 8 条 gloss、Fehlerklinik 4 条释义、导语日译；图片 + 出处无误；无溢出/重叠。
- **P8**：干净；综合卷、MUSTER（100語）、答案附录 1–150 完整可读，无溢出/压页脚；页头 "SCHLUSSTEST 最終テスト Alle Antworten unten auf dieser Seite 答えはこのページの下部" 在位。

### 日语讲解层审计（除 R3-1 外全部通过）

- freeze-diff 移除串 292 条全部分类：家具（刊头副标、VOL.7、ERKLÄRUNGEN/TEXT AUF DEUTSCH、`Seite N von 8`、`— SEITE N —`、Antworten 提示、HINWEIS）、练习指令（Ergänzen Sie…、Wählen Sie…、Ordnen Sie zu… 等）、gloss/注（被日译替换）、P8 答案注（被日译替换，键与 p8 compare 一致）、21 处 fix1 串，另 P4 手球句一处措辞差异（见 §7）。**无德语正文被删、无新增德语正文。**
- 两处表面异常已核实为换行点 artifact，非删除：(a) p2 `Preise steigen.` 是核心 gloss "der Preisindex: eine Zahl, die zeigt, wie Preise steigen." 的尾片（讲解层，已被日译 `der Preisindex = 物価の上がり方を示す数値` 替换）；(b) p4 `Die besten zwei Teams jeder Gruppe` 与新增串 `besten zwei Teams jeder Gruppe` 为同一句，换行点因本版手球句更短而移动，"Die" 移到上一行，句意完整、两版 SVG 同坐标（x=538.5, y=912.16）。
- 冻结差分：新增 CJK **2383** 字（fix1 前 1749，+634 来自 21 处日译）；新增拉丁串 **195** 条（fix1 前 185，+10——日译 gloss 内保留的德语词头/专名）。
- 刊头家具翻译与兄弟版一致：core `DEUTSCHE WOCHENZEITUNG VOL.7 DRITTER ADVENT UND DREI LICHTERFESTE` → de-ja 日译；de-en 同式译英文。`Die Daten der Woche` 为 core 中 `RECHNEN WIR MAL` 框的右对齐副标（content12.py:229–230），本版以 `今週のデータ` 替换，框题保留——非删除。

## §6 门禁结果（本轮只读重跑，日志见 scratch-de-ja-round3/）

| 门禁 | 结果 |
|---|---|
| freeze baseline（core 重跑） | **8/8 SVG 逐字节一致**；核心 SVG 运行前后哈希不变 |
| freeze diff（core SVG vs 本版 SVG） | rc=0；新增 CJK 2383 字、新增拉丁串 195 条；移除串全部分类见 §5 末 |
| p8 extract / compare | **150/150；CLEAN**，missing=[] extra=0 uncertain=[] keydiff=[] |
| occlusion_audit | 自检 OK；**0 flags** |
| boxtitle_check | 31 标题、322 正文行；**0 DEFECT、0 OBSERVE、0 marginal** |
| spill_sweep | 32 框、82 候选；**0 SPILL、82 OBSERVE** |
| sweep_text_overflow_de | **0 flags** |
| print/web 文字层 | pdftotext 各 47,864 字节，**逐字节一致**；PyMuPDF 位置排序提取 P1–P7 一致、P8 差 5 个空格（web 19,765 vs print 19,760 字符——webpdf.py 跨度边界空白 artifact，往轮同状；SOP 附则四口径为 pdftotext，通过，非问题） |
| P8 最小字号 | 题干区最小 **9.75pt**，整页最小 9.75pt——恰为 §1.1 下限 |

## §7 修复清单（供下一轮）

1. **本版（阻定稿）**：R3-1（§2）：把 P3 练习 B 词框与其标题 + 说明保持在同一栏（建议 B 块整体移至第 2 栏顶，或词框段 keep-together / 栏前断行），使词框如 core 一样完整呈现。修后整期重渲染，**从头再做一轮全量校对（round 4）**，重点重验 P3 练习区 29–46 题位置与词框完整性。
2. **核心（次要，随同修复）**：M1（P4 赛程补瑞典场或加表头说明）、M2（P6 正文补 "Mindestmaß" 一句或换题）——由核心编辑裁定，核心改后同步到全部 de 版；若核心决定不改，须书面裁决记入 KIT。
3. 本轮教训：门禁全绿不等于版式无问题——occlusion/boxtitle/spill 均不覆盖"词框跨栏断裂"这类分栏流缺陷；P3 词框断裂在 round2 已存在而漏检。建议后续各版校对在目检时单列"词框/列表是否跨栏断裂"一项。

## §8 继承与已知（不计入新问题）

- T-1（P1 无首字下沉）、T-2（P8 字号低于阶梯）：见 round2 §4，本轮复验仍在，继承自核心模板，待协调员联合裁定。
- 手球句 core 措辞差异（本版 "die Ergebnisse stehen noch aus" vs core "die Ergebnisse erscheinen in VOL.8"）：de-en/es/fr/it 四版 B 版全部同为前者，事实一致，版内无矛盾，非问题。
- F-2（Wrapped 口径）驳回：本版 "vom 1. Januar bis etwa Mitte November" 与 Spotify 官方口径逐字相符；2026 年发布日预测未证实，正文已全程标注为预测。
- de ABSTRACT 10 倍错不在本版：本版 ABSTRACT.txt 为 "5559.4億ユーロ"，正确；错误在 core-de（见 round2 §4）。
- 9 项 TO-FILL（德甲 12 轮、DFB 杯、欧锦赛、Wrapped、飞镖抽签、霍赫菲尔岑、Bundesrat 结果、读者来信、12 轮后积分榜）正文均以"stehen noch aus — sie erscheinen in VOL.8"披露，未编造结果；VOL.8 预告承诺与之一致。
- P6 票价图表注为"PREIS-ENTWICKLUNG NACH ANGABEN DES DEUTSCHLANDTICKETS"；81 € 标注为例算、非官方数。
