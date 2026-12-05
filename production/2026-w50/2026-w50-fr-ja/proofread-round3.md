# 校对报告 — W50 fr-ja 第 3 轮

**结论：定稿。0 个问题。**

- 版：2026-w50-fr-ja（法语周报 VOL.7，日语讲解版），刊期 2026-12-07–2026-12-13
- 校对员：独立校对员 round 3；日期 2026-12-01（UTC）/ 2026-12-02
- 核对产物（SHA 与任务书 / KIT 一致）：print `9c3c95bcb7ff74967111cdfb733abf706fb80b8dcca5ef5d46b352af1edb0043`（16,653,036 B，8 页）；web `68bd3a538d03a8f14063461434f13a90c3e43de483059b7a7e8e285e33e49fd5`（1,581,985 B，8 页）；`.text.md` `d8eab45c625cc4767cb41137f218d8f4c16cd955c869d7b92702646ab8b67175`（51,859 B）
- 只读核查：未改任何版文件；未重渲染、未跑 insert.py，未 commit/push，未发 Discord；未取锁
- 本轮为 Q58 同步（core-fr fix2）后的全量重校（SOP §8）：print + web PDF + 8 SVG + 8 PNG 卡 + .text.md 逐版精读；150 题逐题独立重推；日语讲解层逐项对照；事实与日期星期逐项核验；机械门禁独立复跑（含 boxtitle_check.py、spill_sweep.py）
- round2 报告（09:03，旧 SHA 产物）为同步前结论，已撤销；本轮以新 SHA 产物为准从头重做

---

## 一、Q58 同步三处落地核验（全部落实，Lille 口径）

| 位置 | 文句 | 核实 |
|---|---|---|
| P4 讨论框（content34.py:161） | « Le Mans peut-il rester en Ligue 1 après sa victoire contre Lille ? » | SVG / PNG 卡面均可见 ✓ |
| P4 Q58 题干（content34.py:193） | « Lille a perdu contre ___ , le promu. » | SVG / PNG 卡面均可见 ✓ |
| P8 答案注记（expl.py `n_micro4c`） | « 58. Le Mans（ル・マンがリールに勝つ）» | SVG（跨 tspan 换行）、print/web 文字层、PNG 卡面均可见 ✓ |

- 旧写法残留：`*.py` / `*.svg` 内「victoire à Marseille / Marseille a perdu / gagne à Marseille」**0 处**（其余 Marseille 出现均为积分榜「Marseille 21」/赛程「Auxerre – Marseille 0-2」「Lyon – Marseille」等合法引用，非 Q58 旧写法）。
- 与 P4 赛果表一致：「Le Mans – Lille 2-1, le promu continue de surprendre」——Le Mans 为升班马（le promu），Lille 败于 Le Mans；P4 赛果表为 J12，Q58/讨论框指 J11（2026-11-22 Marseille 2–3 Le Mans），轮次不同，无矛盾（沿用 14:22 裁决，不重议）。
- freeze-diff 新增 CJK 3577 字（KIT 同步注记 3579−2，恰为 Q58 注记「ル・マンがマルセイユで勝つ」13 字 → 「ル・マンがリールに勝つ」11 字）✓

## 二、fix1 三处落地核验（全部在位）

| 键 | 改后文句 | 落地核实 |
|---|---|---|
| `box_senat`（expl.py:133） | 法案は混合委員会に送られます。 | P6「LES PHRASES DES JOURNAUX」第一条，PNG 卡面完整印出、无溢出 ✓ |
| `n_fill5f`（expl.py:297） | フュチュロスコープに行く | P8 Q72 注记「72. aller（フュチュロスコープに行く）」，SVG（跨 tspan）/ print·web 文字层 / PNG 卡面均可见 ✓ |
| `n_gp3`（expl.py:316） | 四つの不定形：choisir | 源码已改对；SVG 全页 grep「四つの不定形」**0 处**——该注记在任何一页都不印出（P8 只印「99. choisir」，属 PRINT_NOTES 121/150 设计，不列为问题，见 §三） |

- 旧文句残留：`*.py` / `*.svg` 内「映画に行く」「下院に戻ります」「四つの時制」**0 处**（FIX1-LOG.md / round1·round2 报告内的引用除外）。

## 三、已知裁决不重议

- **Q58 canonical 为 Lille**：三处口径一致（§一），不再立项。
- **Q99 不在 PRINT_NOTES**：P8 只印「99. choisir」，属设计（121/150），不列为问题。注记文本本身正确（四不定形 gagner / voter / s'illuminer / choisir，答案 choisir 无误）。
- **B4（12 月 12 日场景文本）**：P8 C 节 Martin 一家场景文本（「Samedi 12 décembre, la famille Martin reste à la maison le matin…」）为已知填数轮项，不阻定稿。Q125–129 逐题复核均与该文本一致（§四）。
- **Q117C（干扰项 C "mercredi 26"）**：P8 Q117 题干「A. dimanche 22　B. dimanche 29　C. mercredi 26」中 C 项为已知填数轮项，不阻定稿。正确答案 B（决赛为 11 月 29 日周日）无误；11 月 26 日实为周四（`date -d` 已核），C 项仅为干扰项。

---

## 四、150 题独立重推结果

逐题重推（题面 + 正文/图表独立重推，再与 P8 答案键比对；非机械 compare）：

- **150/150 一致**，无例外。
- 按版：P1 Q1–10 ✓；P2 Q11–25 ✓（配对 22a/23b/24c/25d：SVG 坐标核对定义 a–d 顺序与词一一对应）；P3 Q26–43 ✓；P4 Q44–61 ✓（配对 49a/50b/51c/52d：SVG 核对 a. corner / b. derby / c. coup franc / d. gardien；Q44 A. 40–34 ✓；Q56=29、57=Lens、58=Le Mans、59=Paris FC、60=14e、61=Katowice ✓）；P5 Q62–78 ✓（配对 73a/74b/75c/76d：SVG 核对 a. prime / b. plateau / c. séance / d. bonne affaire；Q72=aller ✓）；P6 Q79–96 ✓（配对 85a/86b/87c/88d：SVG 核对 a. sénateur / b. rejeter / c. vote / d. commission）；P7 Q97–108 ✓（Q99=choisir ✓；Q104 met ← mettre ✓；Q105–108 订正句 ✓）；P8 Q109–150 ✓（配对 140a/141b/142c/143d/144e：SVG 核对；Q109–116 填空与选项逐一核对，Q113 propose（Le cinéma 单数）、Q114 aimé（avoir + 过去分词、无前置直宾故不变）均复算无误；Q145–149 对话填空 ✓；Q150 开放作文 ✓）。
- 题号完整性：印刷版文字层含 Q1–149 全部题干编号（Q150 为 H ÉCRITURE 开放作文、无数字题干，属设计；分组题号 22–25 / 49–52 / 73–76 / 85–88 / 140–144 以范围形式出现，Q145–149 以对话内 (145)___ 形式出现，均已逐一核对）；P8 答案键 150/150 齐全，无缺号、无重号；.text.md 答案附录 150/150，与 p8 extract 键逐号一致（Q150 仅附注记文字不同，答案「自由問題」一致）。
- 级别徽章：SVG 徽章实数 A2 49 · B1 65 · B2 20（共 134 枚）；与按题分级 A2 52 · B1 75 · B2 23 之差恰为 5 组共用徽章（22–25 少 3、49–52 少 3、73–76 少 3、85–88 少 3、140–144 少 4，共 16），与 KIT 一致 ✓；P8 级别徽章与核心版一致（A2 16 / B1 15 / B2 7，post-gates 实测）。
- 金句 8/8 逐字出自本期 P1–P6 正文（97–104 题源句逐句核对出处与页码：P1×2、P3×2、P4、P5、P6×2）；范文《Mon samedi 12 décembre》实数 97 词，在 80–100 词要求内（逐词重数）。
- 目录与跨版引用：P1 目录页码/级别与各版一致；P1「La suite, page 6」（预算→P6 ✓）、EN BREF 三条页码 ✓；P2「ET VOUS ? … (page 7)」✓；P3「POUR OU CONTRE ? … (page 7)」✓；P7 文法点页码引用（P4/P2/P1/P6）与 97–104 题源句页码全部逐一核对无误。唯一存疑点见观察项 3（P1「Suite en pages 3 et 4」，核心冻结原文）。

## 五、日期、数字、人名、地名核对

- 日期星期：`date -d`（Europe/Paris）核验 38 个日期，全部正确：12 月 7 日周一、8 日周二、9 日周三、10 日周四、11 日周五、12 日周六、13 日周日；11 月 29 日周日、26 日周四、18 日周三、27 日周五、28 日周六、22 日周日、20 日周五、30 日周一、4 日周三、9 日周一、14 日周六；12 月 5 日周六、6 日周日、4 日周五、3 日周四、1 日周二、2 日周三、15 日周二、16 日周三、17 日周四、18 日周五、19 日周六、20 日周日、24 日周四；10 月 23 日周五、10 日周六；2027 年 1 月 2 日周六、3 日周日、4 日周一、2 月 6 日周六、4 月 18 日周日（总统大选首轮，周日 ✓）。
- 数字复算全对：Smic 1 501,94 − 1 477,93 = 24,01 €，涨幅 1,62%（≈1,6%）；时薪 12,31 → 12,51 €（+1,62%）；« natalophobie » 3 600 vs 月均 110（≈ +3 200%）；孤独相关搜索约 350 → 约 12 300（≈ +3 400%）；法甲第 12 轮 9 场进球 1+7+4+3+5+2+2+5+4 = 33 球；Téléthon 自 1987 年起第 40 届（2026−1987+1）；1920 年法国队合影距今 106 年；橄榄球 40-34 得分构成自洽（法国 4 达阵 20 + 4 附加射门 8 + 4 罚踢 12 = 40；南非 4 达阵 20 + 4 附加射门 8 + 2 罚踢 6 = 34；79 分钟 33-34 后法国达阵 + 附加射门得 7 分反超）。
- 议会投票数 P1/P6 一致：201–124、115–1、458–0、194–119；积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21 在 P1 与 P4 一致。
- 人名/地名：Bruegel（1525–1569）、Méliès（1861–1938）、Chéret（1836–1932）、Atget（1857–1927）图注年份无误；其余人名、地名、机构名与核心版一致，未发现拼写问题。

## 六、日语讲解层核对

- `expl.py` 310 键；`n_` 键 128/128 与核心版 1:1 齐全；`stem_e1`–`stem_e5` 为冻结法语原文。
- 讲解 gloss 逐项抽查：P1（un essai / la sirène / arracher / une pénalité）、P2（le Smic / une revalorisation / un coup de pouce / un préavis / la solitude / un don / la collecte；日期表各日注释与正文事件一致：12 月 7 日 Sécu 回下院 + 法国–法罗群岛手球、8 日光祭结束、9 日上院预算採決 + 电影、11 日 Star Academy + Auxerre–Toulouse、12 日 Miss France + PSG–Paris FC、13 日 Lyon–Marseille）、P3（s'illuminer / un lumignon / une œuvre / une candidate / la couronne；节日词表 10 条）、P4（un quintuplé / un triplé / un derby / la trêve / un tour principal / un corner；解说员用语 4 句；足球词表 8 条）、P5（un prime / nommé / immunisé / sauvé / une plateforme；电视词表 8 条；ACHETER MALIN、OÙ SORTIR、LE CINÉMA DU MERCREDI 日语段）、P6（CMP 相关 5 条、报纸用语 3 条——第一条已修为「法案は混合委員会に送られます。」、其余两条无误）、P7（文法点 8 条、编辑部评论 2 段、来週预告）——全部忠实准确。
- 词表类 gloss（如 P2 的 revalorisation / coup de pouce / collecte）为主题词汇设计，与核心版词表做法一致，不作缺陷（SOP §8「注释的词须出现在正文」指译注本身；词表框的功用即教相关新词，round1/round2 同此口径）。
- 家具字符串与徽章：« フランス語テキスト　日本語の解説 — 日本語読者のための版 »（P1 页眉下）与 KIT 一致；页脚配对标识每版可见（« Le Lucerna　フランス語週刊 VOL.7　本文はフランス語　解説は日本語　Nページ（全8ページ）»）。
- P8 注记为简写版（29 题无括号注记但答案全部印出），与核心版设计一致，非缺陷；注记内容除已修 Q72 外均与答案键及题面一致。

---

## 七、.text.md 核对

- 与 print 全文逐段比对一致：标题、正文、练习题干、讲解层、答案附录均与印刷版相符；Q58 三处 Lille 写法均在（P4 讨论框/题干、P8 答案附录「58. Le Mans（ル・マンがリールに勝つ）」）。
- 答案附录 1–150 齐全，与 P8 答案键逐号一致（机械核对，§四）；VOL.8 提及 16 处（SVG `grep -o` 计数，与 KIT 一致）；TO-FILL 字面 0 处。
- ABSTRACT.txt：一行日语，无 ASCII 双引号，与 KIT 一致。

## 八、门禁结果（独立重跑，全部只读；输出存档于 scratch-fr-ja-round3-proof/）

| 门禁 | 结果 |
|---|---|
| 产物 SHA（print / web / .text.md） | 与任务书 / KIT 一致 ✓ |
| print/web 文字层逐页比对（pdftotext） | 8/8 页逐字节一致，各 52,344 B ✓ |
| `freeze.py baseline`（重建复现） | **8/8** SVG 字节一致，哈希与 KIT 逐一相符 ✓ |
| `freeze.py diff`（核心 vs 本版） | 新增 CJK 字符 **3577**（与 KIT 同步注记一致）；新增拉丁字符串 294 条 ✓ |
| `freeze.py diff --strict-cjk` | rc=1（预期：讲解层即 CJK） |
| `audit_freeze_diff.py` v2（冻结字面逐条核对） | **PASS**（冻结字面 0 缺失，新增数字 token 0 个；326 条冻结字面）✓ |
| `p8.py extract` | 印出注记 **121/150**（parse: joined）✓ |
| `p8.py compare`（核心 vs 本版） | **CLEAN**，noted=121，missing=[]，extra_count=0，keydiff=[150] ✓ |
| `occlusion_audit.py` | **0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）✓ |
| `boxtitle_check.py` | 41 titles, 403 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** ✓ |
| `tools/spill_sweep.py`（本轮新增必跑项） | 33 奶油盒、127 候选，**0 SPILL**，127 OBSERVE（均为邻栏标题/说明行等同流测试未通过项，非溢出），rc=0 ✓ |
| 栏头溢出扫查（sweep，right>1890 或 y>2690） | **0 flags** ✓ |
| `probe_cjk.py` | **CLEAN**，0 hits ✓ |
| `post_gates.py` | **ALL OK**：print/web 文字层 8/8 逐 token 一致（posdiff=0、msdiff=0）；pdftotext 印刷版/网页版均为 52,344 B 且逐字节一致；P8 答案区最小字号 print/web 均为 **11.25pt**（≥ 9.75pt 下限，达 SOP §1.1 目标，spans=674）；P8 级别徽章与核心版一致（A2 16 / B1 15 / B2 7）；§1.1 样式审计 clean ✓ |
| 页数 / 版式 | print/web 均为 8 页、1462.5 × 2025 pt ✓ |

注：`spill_sweep.py` 为本轮任务书新增必跑项，实测 0 SPILL；本组另跑的 fix1 组 sweep（`sweep_text_overflow.py`）同样 0 flags，两者口径互补，均已存档。

## 九、P1–P8 逐版目检（cards/*.png）

8 版全部目视，无溢出、无重叠、无错图、无缺图：P1 橄榄球 1920 合影 + 预算三句 + 快讯 + 闪电问答；P2 勃鲁盖尔冬景 + 日期说法表 + 练习（C/D 栏头位置见观察项 1–2，非问题）；P3 梅里爱月球图 + 灯光节 + 电影；P4 体育全文 + Q58 与赛果表同版可见（J11/J12 已裁决）；P5 夏雷海报 + 星学院 + 电影；P6 预算日程表 + 民调 + 比较级，修复句「法案は混合委員会に送られます。」在「LES PHRASES DES JOURNAUX」框内完整无溢出；P7 利特雷版画 + 金句 8 句 + 诊所 + 读者园地（明确标注编辑部示例）+ VOL.8 预告；P8 综合评估 + 答案区（Q58/Q72 注记完整无重叠）+ 阿特热街景。页脚、页码、徽章每版齐全。6 张配图出处齐全（P1/P2/P3/P5/P7/P8 各一图，P4/P6 无图；`assets/CREDITS.md` 已核，全部公版）。

## 十、观察项（非问题，不阻塞定稿）

1. P2 `D LES MOTS` 栏头孤立于第 3 栏底（round2 裁定 2 沿用）：SVG 实测 y=2431（第 3 栏）、22–25 题在第 4 栏顶。阅读顺序未乱，内容无缺失、无错位、无溢出、无遮挡；属 fan-out 重排的版式小疵，不构成问题。
2. 同类栏头落栏底（本轮新记，与第 1 项同类）：P2 `C COMPRÉHENSION` 栏头落在第 2 栏底、19–21 题在第 3 栏；P5 会话练习栏头「会話を完成させよう」落在第 2 栏底、Q77–78 在第 3 栏。阅读顺序与内容均无影响，无溢出/遮挡；与第 1 项同一定性，建议后续 fan-out 注意栏头与首项同栏。
3. P1「Suite en pages 3 et 4」（核心冻结原文，非本版引入）：该句紧接 Miss France 句与「Une semaine en quatre temps」句；Miss France 正文在 P3（主篇）与 P5（青年角度），P4 全版无「Miss」出现（SVG 计数 P4: 0）。措辞上「pages 3 et 4」不精确。定性：该句与 core-fr 逐字相同（core-fr text.md:43），属核心冻结文本——本版 freeze 审计 PASS，fan-out 不得改动；核心版已过 round4 定稿。本轮不将其列为本版问题，记入此处供父线决定是否向核心 escalate。
4. 个别日语 gloss 为学习者向意译（非误译）：「une bougie — 小さな炎」「un élève — 学校の候補者」「la trêve — 期間のあいだの休み」。在上下文中可理解，不误导，不列为问题。

---

## 附：工作记录

- 工作日志与门禁输出：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-ja-round3-proof/`（r3b-gates.log、r3b-freeze*.log、freeze-diff*.json、p8-extract.json、p8-compare.json、occlusion.json、r3b-boxtitle.log、r3b-sweep.log、r3b-spill.log、r3b-audit-freeze.log、r3b-probe-cjk.log、r3b-post-gates.log、post-gates-ja.json）
- 本报告：`production/2026-w50/2026-w50-fr-ja/proofread-round3.md`
