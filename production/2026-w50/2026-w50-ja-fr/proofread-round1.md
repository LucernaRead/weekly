# W50 ja-fr proofread round1 报告

- **刊期**：2026-12-07–2026-12-13，**VOL.7**
- **校对员**：round1 独立校对（subagent）
- **日期**：2026-12-02
- **范围**：`production/2026-w50/2026-w50-ja-fr/` 全量（源码 / SVG / print PDF / web PDF / .text.md），对照 `production/2026-w50/core-ja/`（round5 定稿，fix1 已落地）
- **结论：未定稿（3 个问题，同一根因）**

> 根因：本版 fanout 快照取自 fix1 之前（2026-12-01，core round4 状态）的核心；core-ja 的 fix1（2026-12-02，「6戦の合計点」→「2戦の合計点」）未继承。三个可见问题全是 fix1 改动的三个位置，见 §1–§2。修好后按 SOP §8 第 4 条须整期重渲染并从头再做一轮全量校对。

## 0. 三产物 SHA 核实

| 产物 | 字节 | SHA-256 | 核对 |
|---|---|---|---|
| print PDF `Lucerna-VOL7-JA-FR.pdf` | 19,419,720 | `dead35ff396c896150f48abb4ffb55d81258759a16676b3af3f5d83d47f123c9` | ✓ 与 KIT §3 一致 |
| web PDF `Lucerna-VOL7-JA-FR-web.pdf` | 2,326,073（<7 MB） | `a122ffdab42a17b3c56831d21d299364dfe47c45ce29af2cffb5d69d784ed2bd` | ✓ 与 KIT §3 一致 |
| `.text.md` `2026-w50-ja-fr.text.md` | 53,600（3995 行） | `74eef024cc80eef7190c9e3e7104d1bb3d2310ddef98f07464c909b5c94427ee` | ✓ 与 KIT §3 一致 |

## 1. fix1 五层在位核查——全部未通过

fix1 内容（core round5 §1、§10.10）：GP 系列积分 = 每人最多参加 **2 站**的合计，不是 6 站（ISU 规则；系列赛共 6 站 ≠ 个人加 6 站）。本轮新鲜核查再确认：U.S. Figure Skating「Each athlete or team is eligible to score points in up to two of the six scheduled events」；ISU 官方解说「you can compete in a maximum of two Grand Prix events」。

| 层 | 检查 | 结果 |
|---|---|---|
| 源码 | `content56.py:155`「シリーズポイント — 6戦の合計点」；`content8.py:80` rights a「6戦の合計点」；Q143 法语简析「le total des points de 6 compétitions」 | ✗ 三处仍为 6（core 已为 2 / 2 / 2场） |
| SVG（去标签文本） | P6 `6戦` ×1 / `2戦` ×0；P8 `6戦` ×1 / `2戦` ×0、`6 compétitions` ×1（core P6/P8 各 `2戦` ×1、`6戦` ×0） | ✗ |
| print PDF（`pdftotext` 默认） | 「6戦の合計点」×2；「6 compétitions」×1；`2戦` ×0 | ✗ |
| web PDF | 与 print 完全相同：×2 / ×1 / ×0 | ✗ |
| `.text.md` | P6 框「— 6 / 戦の合計点」（约 2490 行）；P8 F-a「a. 6 / 戦の合計点」（约 3561 行）；答案 143「le total des points de 6 compétitions a」（3973 行） | ✗ |

独立佐证（两条与 KIT 基线无关的证据）：

- 构建者自带工具 `verify_fanout_ja.py fr`（对照**当前** core）现报 `problems=1`：`content8.py: frozen rights changed: '2戦の合計点' -> '6戦の合計点'`，RC=1。KIT §3 的「verify-only 0 问题」是对 fix1 前核心的结论，基线已过期。
- `freeze.py diff`（当前 core → 本版）：P8 新增串含 `= le total des points de 6 compétitions a`；Latin added 423（KIT 对旧核心记 422，多出的 1 个即 P6/P8 的 `6` 数字串）。P6 框字串角色为 `var`（不在 fanout 工具的 NEVER 冻结角色集内），故 verify-only 未报 P6，只报了 content8 rights——P6 须凭直接文本比对认定（本轮已做，见上表）。

## 2. 问题清单

| # | 位置 | 问题 | 应改为 |
|---|---|---|---|
| 1 | P6 右栏「GPのポイント」框 | 「シリーズポイント — 6戦の合計点」——事实错误：每人最多参加 2 站，系列积分是 2 站合计；6 站是系列赛总站数。卡片目检已在渲染图上确认 | 「シリーズポイント — 2戦の合計点」 |
| 2 | P8 F 组（141–144 配对）右项 a | 「6戦の合計点」——同上事实错误；且该项是 Q143 的正确配对项，学生按正确答案学到的仍是错规则 | 「2戦の合計点」 |
| 3 | P8 答案 143 法语简析 | 「143. a — シリーズポイント = le total des points de 6 compétitions a」——法语讲解层同样是 6（译自 fix1 前中文简析「6场比赛的合计积分」） | 「le total des points de 2 compétitions」 |

修复范围（供协调员，仅三处，无其他改动）：`content56.py:155`、`content8.py:80`（rights a）、Q143 法语简析（`translations_ja.py` / `translations.json` 的 fr 值）。修后重跑 run.py + 全部门禁 + 重渲染 + 本轮全量校对重做（SOP §8.4）。

## 3. 150 题逐题重推——除 §2 外全部通过

- AST 提取（`ex-audit-r1.py`，不执行源码）：**TOTAL 150**；按页 10/18/18/18/18/18/12/38；级别 A2 48 / B1 75 / B2 27；题型 Compléter 50 / Choix multiple 51 / Associer 12 / Former une phrase 8 / Vrai ou faux ? 11 / Texte à trous 13 / Traduire 4 / Rédaction 1；与 core round5 的题量/页分布/级别分布逐项一致。
- 注册表答案键 vs P8 印出答案键：**Q1–149 零差异**；唯一差异为 Q150（注册表注「tâche ouverte」vs P8「✓」——开放写作题，预期差异）。
- 单选题键分布：64 个（51 三选 + 13 二选）A24/B23/C17 = 三选 A17/B17/C17 + 二选 A7/B6，与 core 完全一致，未回退。
- 逐题重推要点（全文 1161 视觉行 + 注册表全文已通读）：
  - Q7–10（P1 流行語）、Q11–28（P2 ボーナス/年賀状）、Q29–46（P3 FNS/紅白）、Q47–64（P4 GP/NHK/J1）、Q65–82（P5 M-1/ちいかわ）、Q83–100（P6 图表/J1/ボーナス）、Q101–112（P7 三级语言点）、Q113–149（P8 综合评估）、Q150 范文——题干与正文/图表逐一核对，键全部可由题面唯一推出，无歧义项（Q50 干扰项 B「219.02点」为 AFP 通稿误值，属有意干扰项，键 C「305.31」无歧义；Q30 干扰项 A「堺雅人と芦田愛菜」实为红白主持人，跨话题混淆干扰项，键 B 无歧义；Q68 选项 C「大ヒットした漫画」vs 正文「大ヒット漫画」同义，无歧义）。
  - 算术全验：1.2875+1.0875=2.375；5990−500=5490；30−28=2；15+15=30；15+13=28；13+11=24。
  - Q113–120 曜日完形键 A/B/A/B/A/B/A/B，与 12/1 火、12/2 水、12/3 木、12/9 水、12/10 木、12/12 土、12/13 日、12/14 月逐一吻合（见 §4）。
  - Q133–136 造句、Q137–140 日→法翻译（键为法语句，与 core 中文键对应，语义一致）、Q141–144 配对（流行語 c / 年賀状 b / シリーズポイント a / 締切 d；键 a 所指的右项文字即问题 #2）、Q145–149 对话完形（Q146「聞き」正确ます形词干；Q148「きれい」正确な形容词谓语）。
  - **H 范文 Q150 字数独立重数：175 字**（150–200 字区间内），与标注一致。范文文本逐字核对无误。
  - P7 診所 4 项正确；P7 金句 8 句逐字出自本期正文，页码标注全部正确（第1/2/3/4/5/6/3/3面）。
  - P7 下期预告所列日期（今年の漢字 12/14、M-1 決勝 12/20、天皇杯準々決勝 12/23、全日本フィギュア 12/24–27、紅白曲目発表）全部与 §5 核实结果一致。

## 4. 日期核实——20 个日期全部一致

`date -d`（Asia/Tokyo）逐项核对：12/1 火、12/2 水、12/3 木、12/4 金、12/5 土、12/6 日、12/7 月、12/9 水、12/10 木、12/12 土、12/13 日、12/14 月、12/19 土、12/20 日、12/23 水、12/27 日、12/31 木、2027-01-01 金、2027-02-13 土、2027-06-06 日——与文中全部星期标注一致，**0 不符**。

## 5. 事实新鲜核查——除 §2 外全部确认，无矛盾

2026-12-02 联网核查，来源为官方/通讯社/主办方口径（与 core round5 同日复核一致）：

- **GP 积分规则**（见 §1）：每人最多 2 站；15/13/11/9/7/5/4/3；系列积分 = 2 站合计。島田麻央 30（15+15），中井亜美 30（15+15），千葉百音 28（15+13），三浦佳生 28（法国第 2 13 + 中国第 1 15），长冈・森口组 24（中国第 3 11 + NHK 第 2 13）。**本版 P6/P8 的「6戦」与此规则直接矛盾，是本轮唯一事实错误。**
- **NHK杯**（11/27–29，京王アリーナTOKYO）：マリニン 305.31（SP 114.81 世界纪录 + FS 190.50），シン・ジア 220.84（SP 75.31 + FS 145.53），千葉百音 214.57 第 2，长冈・森口组 195.69 第 2——与正文、Q50–56、Q88–92 全部一致。注：AP 通稿仍误写シン・ジア为 219.02（本轮搜索再见该误值）；正文用 220.84 正确，219.02 仅作 Q50 干扰项 B。
- **流行語大賞 2026**（12/1 14:00 发表）：年間大賞「りくりゅう」，トップテン 10 語（消費税1％、あかり、信じているからな、AI暴走、言語化、酷暑日、好きすぎて滅！、ちいかわ（現象）、ナフサ、ボンボンドロップシール）——TO-FILL 槽位 1 已可填，但按设计仍留空（见 §9，非问题）。
- 其余事实（J1 赛程、年賀状日程、ちいかわ票房、M-1、FNS、紅白、三省堂、ボーナス、年末ジャンボ、今年の漢字、天皇杯、全日本フィギュア、京都灯光、KFC）与 core round5 §5 的逐项核实一致，本轮通读正文无矛盾；M-1 準決勝（12/3）、FNS 第1夜（12/2 晚）、J1 第18節（12/4–6）、ボーナス平均額（12/10）在校对时点尚未发生，槽位 3–6 无法也无须提前填写。

## 6. 机械门禁——除 fix1 缺口外全绿

脚本 `run-gates-r1.sh`，完整日志 `gates-r1.log`（工作目录见 §12）；驱动退出码 0，每门 RC=0。

| 门 | 结果 |
|---|---|
| `freeze.py baseline` | **8/8 SVG 字节一致**；shipped SVG 未被本次运行改动 |
| `freeze.py diff`（当前 core → 本版） | 新增 CJK 13 字（U+3000 ×10、語 ×1、ま ×1、す ×1，皆可解释，见 KIT §5）；CJK 总量 core 13073 → edition 10594（removed 全是中文讲解层）；Latin added 423（KIT 对旧核心记 422，多 1 个即 §1 的 `6` 数字串）；P8 新增串含 `= le total des points de 6 compétitions a`（问题 #3） |
| `verify_fanout_ja.py fr` | **problems=1**（问题 #2：frozen rights `2戦の合計点` → `6戦の合計点`）；其余：无残留中文讲解串、冻结角色逐字节一致、角色序列 1:1 |
| `p8.py extract` | 标注集 **150/150** |
| `p8.py compare`（当前 core P8 vs 本版 P8） | **CLEAN**，missing=[] extra=0，keydiff=[137, 138, 139, 140]（E 节翻译题，法语键 vs 中文键，预期；与 KIT 一致）；自比对亦 CLEAN。注：该门只比对答案键，**不能**发现 §2 的文字错误（键 a 未变） |
| `occlusion_audit.py` | 自测 6/6 类触发，干净对照静默；全 8 页 **0 flags** |
| `checks-r1.py` | 8 个金句 BARE 各 ×2；P6 图表矩形 30/30/28/28/24 |
| `bandscan-r1.py` | 顶条碰撞 ok/ok；图表标签墨水末端 < 条形起点 |
| `sweep-r1.py` | **0 flags**（right>1890 或 y>2690） |
| `wrap-check-r1.py`（法语题型名适配后独立重验） | 179 个单选选项 + 48 个配对右项，**0 失败**；28/28 权威列表整行在同一行。注：原脚本按中文题型名匹配，在法语注册表上只检到 0+0，已用适配版重验并以适配版结论为准 |
| `lines-r1.py` | 1161 视觉行 → `ja-fr-lines-r1.txt` |
| `pdf-check-r1.py` | 8 页；print/web 每页字符数一致 [2418, 2784, 2304, 2470, 2319, 2330, 3279, 10502]，总计 28,406；**P8 最小字号 9.975 pt**（785 个跨度，0 个低于 9.75 pt 下限）；页尺寸 1462.5×2025 pt |
| `boxtitle_check.py` | 44 个标题，520 行正文，**0 DEFECT，0 OBSERVE，0 临界** |
| `spill_sweep.py` | 36 个框，129 个候选，**0 SPILL**，129 OBSERVE（仅信息性） |
| `pdftotext` 三模式 print vs web | 默认 51,330 B / `-layout` 103,915 B / `-raw` 50,356 B，三模式均字节一致（`cmp` RC=0） |

## 7. 8 版逐版目检——除 §2 外全部通过

逐版目视 `cards/` 渲染图：

| 页 | 目检结果 |
|---|---|
| P1 | 干净。头版、TO-FILL 槽位 1–2 留空如设计、歌川広重浮世绘 + 图注 + 来源、Q7–10 单行选项、页脚完整。 |
| P2 | 干净。TO-FILL 槽位 6 留空、Q11–28 全部清晰、选项单行、无溢出。 |
| P3 | 干净。TO-FILL 槽位 5 留空、东京塔夜景图 + 图注 + 来源、Q29–46 全部清晰。 |
| P4 | 干净。TO-FILL 槽位 4 留空、Q47–64 全部清晰；Q58「開幕」とは何ですか在 C 组在位（见 §10）。 |
| P5 | 干净。嵐山图 + 图注 + 来源、TO-FILL 槽位 3 留空、Q65–82 全部清晰。 |
| P6 | **问题 #1 在位**：右栏「GPのポイント」框「シリーズポイント — 6戦の合計点」渲染清晰可读（即错误本身清晰可见）。其余干净：图表条形比例正确（30/30/28/28/24），Q83–100 全部清晰。 |
| P7 | 干净。診所 4 项、金句 8 句、下期预告完整，无溢出；讲解层全部法语（见 §8）。 |
| P8 | **问题 #2、#3 在位**：F 组右项 a「6戦の合計点」、答案 143「le total des points de 6 compétitions」渲染清晰可读。其余干净：150 条答案齐全清晰；H 范文 + 嵐山红叶图 + 图注 + 来源；无溢出。 |

无溢出、无重叠、无页脚侵入、无穿字线、无图注/来源缺失。

## 8. 法语目标语层与日语讲解层审计——通过

- **讲解层残留扫描**：全 8 页 SVG 去标签文本的新增 CJK 字符集 vs core 为 0（新增 CJK 仅 U+3000/語/ま/す，见 §6，均可解释）；`verify_fanout_ja.py fr` 的 TR 源串扫描除 §2 的 frozen rights 一项外无残留中文讲解串；疑似简体中文单字（国/所/果/正/清/都等）逐项核对，均为日文正文中的正常汉字用法（中国・重慶、場所、結果、正しい、清水寺等），非中文讲解残留。
- **P7 逐串扫描**（de 家族 B 组曾出现 P7 gloss 未译成读者语的同类遗漏，本轮重点复核）：診所 4 项法语说明（`Avec « 明日 », on met le futur.` / `Après « ます », on n’ajoute plus « です ».` / `Relie deux actions avec la forme en て.` / `Mets le mot de temps en début de phrase.`）、框架盒（`Structure : merci de … avant … .`）、读者来信法语注（`Une lettre d’exemple. Aucune vraie lettre ni devoir ; les deux dans VOL.8. Nouveau thème : « Mon kanji de l’année ».`）、金句 8 条法译 + 页码、词汇表法译（`carte de vœux / début des envois / date limite / mot à la mode / mot nouveau / nommé / un vote / la participation / l’envoi`）——**全部法语，零中文/零未译残留**。
- **其余各页讲解层**：P1 gloss/栏目名（`À la une / Semaine en chiffres / On s’entraîne / Quiz éclair / En bref / Mot de la semaine / Dans ce numéro`）、P2（`Primes d’hiver et cartes de vœux / Mots de décembre / À toi / Exercices page 2`）、P3–P6 栏目副题与 Note 框、P8（`Exercices et réponses / Réponses — groupées par page / Une courte note en français avec chaque réponse / Rédaction (pas de réponse unique)`）——逐页核对，**全部法语**。页脚 `Lucerna　HEBDOMADAIRE JAPONAIS VOL.7　Texte en japonais　Explications en français`、页码行 `Page {n} sur 8`、gloss 前缀 `Note — `、P8 分隔符 `— Page {N} —` 均在位。
- **ABSTRACT.txt**：260 字节法语一段，无 ASCII 双引号，事实与正文一致（含刊名、目标语、A2–B2、150 问；所列主题流行語/FNS/GP/M-1/紅葉/ボーナス/年賀状均在本期）。

## 9. TO-FILL 槽位 1–6 在位核查——全部按设计留空

| 槽位 | 内容 | 在位状态 |
|---|---|---|
| 1 | 流行語大賞结果（P1 大賞名 + トップテン） | 空白 `___` + TO-FILL 注在位（P1 两处：正文段 + 「今年の新語」框） |
| 2 | 三省堂ベスト10（P1 mini-feature + P7 B1 栏） | 空白「ベスト10は、___ です。」两处在位 + P1 TO-FILL 注在位 |
| 3 | M-1 準決勝结果（P5） | 空白 `___` + TO-FILL 注在位 |
| 4 | J1 第18節结果（P4 closing strip） | 空白 `___` + TO-FILL 注在位 |
| 5 | FNS 第1夜内容（P3） | 空白 `___` + TO-FILL 注在位 |
| 6 | 公務員冬ボーナス平均額（P2） | 空白 `___ 円` + TO-FILL 注在位 |

无任何一道题依赖任一槽位（键全部已定）。填数超出本校对任务范围，不得在本轮填写；填数须另起一轮并重新全量校对。
供协调员参考的事实观察（非本轮发现）：截至 2026-12-02，槽位 1–2 的 12/1 结果已公开（流行語大賞：大賞「りくりゅう」，前十见 §5；三省堂前十 12/1 晚发表，大奖「ギュられる」——core round5 已记）。槽位 3–6 尚无法填写（赛事分别在 12/3、12/2 晚、12/4–6、12/10）。

## 10. core-ja 继承项核查

- **Q58**：题干「開幕」とは何ですか（A. 休みに入ること / B. 大会が終わること / C. 大会が始まること），注册表键 C；P8 答案 58「C — Ouverture = le début de la compétition」一致；法语简析正确；P4 卡片目检确认题干在 C 组在位。**通过，无问题。**
- **fix2 继承**：NHK杯 220.84（P4 正文 + 结果框 + Q54/Q55 键）、年賀状 20日/27日（P2、P7、Q19/Q23/Q104 键）、GP 12/13 无比赛（P4 closing strip、Q61 键 ×）、Q84 选项 C「2027年6月6日」——**全部在位**。
- **fix3 继承**：P4 closing strip「12日（土よう日）の夜は、エキシビションです。13日（日よう日）は、競技もエキシビションもありません。」在位；Q118 键 B（12日）正确。
- **fix1 继承**：**未继承，见 §1–§2（本轮唯一问题根因）。**

## 11. 沿用注记（非问题，与 core round5 状态相同）

1. P2「中央値は、30万円台です。」——正文未注明统计总体/来源。按 20 多岁/小企业口径为真，按整体中位数则不然；教学点（中位数低于平均数）在任何口径下成立。无题目考查该句。**不计为问题**；建议以后版本注明总体。
2. P6「大企業は年間5.2か月から5.4か月、全産業は年間4.5か月から4.7か月です。」——未逐字核实。量级佐证：人事院 2026 年调查民间发放月数 4.72 个月。无题目考查该句。**不计为问题**。

## 12. 工作目录与证据

- 本轮工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fr-round1/`——`gates-r1.log`、`run-gates-r1.sh`、`ex-audit-r1.py/.json/.txt`、`freeze-diff-r1.json`、`p8-extract-r1.json`、`p8-compare-r1.json`、`p8-compare-self-r1.json`、`occlusion-r1.json`、`ja-fr-lines-r1.txt`、`print-r1-*.txt` / `web-r1-*.txt`（三模式）、`boxtitle-r1/`、`spill-r1/`、`checks-r1.py`、`bandscan-r1.py`、`sweep-r1.py`、`wrap-check-r1.py`、`pdf-check-r1.py`、`lines-r1.py`。
- `freeze-out-r1/`（freeze baseline 重建副本，34 MB）已清理；其余证据文件保留。
- 本轮未修改任何源码、SVG、PDF 或 KIT 文件；未 commit、未 push、未跑 lint。
