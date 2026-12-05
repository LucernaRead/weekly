# 校对报告 — W50 fr-ja 第 4 轮

**结论：未定稿。1 个问题。**

- 版：2026-w50-fr-ja（法语周报 VOL.7，日语讲解版），刊期 2026-12-07–2026-12-13
- 校对员：独立校对员 round 4；日期 2026-12-02（UTC）
- 核对产物（SHA 与任务书 / KIT / SYNC-LOG 一致）：print `8ed757b084158a5e956ac8c4dd98a92d05bdfd2f2fb09f16366c13f13ce58802`（16,653,037 B，8 页）；web `843d39d9d1892253cb8a6bc7690079454d4e9da16d68a69b051ae590663ab4f2`（1,581,973 B，8 页）；`.text.md` `5043fbd8c45f7e2330f8d2e990cce8b84d91e39fe5f953452441f3a174b68123`（51,856 B）
- 只读核查：未改任何版文件；未重渲染、未跑 insert.py，未 commit/push，未发 Discord；未取锁；未直接 import content*.py；未写 /tmp
- 本轮为 Q117 同步（core-fr fix3）后的全量重校（SOP §8）：print + web PDF + 8 SVG + 8 PNG 卡 + .text.md 逐版精读；150 题逐题独立重推；日语讲解层 128 个 `n_` 注记逐项对照核心版；事实与日期星期逐项多源核验；机械门禁独立复跑
- round3 报告的定稿结论只覆盖重渲染前产物（旧 SHA），已失效；本轮以新 SHA 产物为准从头重做

---

## 一、问题清单（1 项，阻塞定稿）

### P1 — Q63 答案注记错置：`n_photo2` 译成「ジュネです」，应为「生徒たちが投票した」

| 项目 | 证据 |
|---|---|
| 源码 | `expl.py:288` `"n_photo2": "ジュネです"` |
| 核心版对照 | `core-fr/expl.py:275` `"n_photo2": "Les élèves ont voté"`（盘上核心版已是正确写法；任务书所称核心版该行 "C'est Jeunet" 在当前盘上不存在——核心版或已在 fix3 修复，或任务书记述为旧态；以盘为准） |
| 题面 | Q63（`content56.py:27-28`）：« Ydriss a été éliminé... A. par le public　B. par les élèves　C. par les professeurs »，键 **B**；正文（`content56.py:19`）：« les élèves ont voté, quatre voix contre deux, en faveur de Brieuc » |
| 错置来源 | 「ジュネです」（= "C'est Jeunet"）是 Q123 的正确注记：`n_mcq_b7`（`content8.py:107`：« Changer l'eau des fleurs », c'est... A. un film de Jeunet），以及 Q30 的 `n_vf5`——两处用「ジュネです」均正确；该句被误抄进 Q63 的 `n_photo2` 槽位 |
| SVG P8 | 0 处（Q63 不在 `PRINT_NOTES` 内，注记不印出） |
| print / web 文字层 | 0 处（P8 答案区印「63. B」，无注记） |
| `.text.md` | 答案附录 `63. B`，无注记（`:1081`） |
| 影响面 | **潜伏缺陷**：三产物与 P8 均未印出该错注记，读者不可见；但注记本身是错的——答案键 B 正确，注记却指向无关的 Jeunet/电影题。`PRINT_NOTES` 一改或任何全量注记导出都会把它带上版面 |
| 修复指向 | `expl.py:288` `"n_photo2"` 改为「生徒たちが投票した」（与核心版 "Les élèves ont voté" 对应）。改后须重渲染 + 全部门禁重跑 + 另派 round5 全量重校（本轮只报告、不修） |

**其余 127 个 `n_` 注记逐项对照核心版全部忠实**（机械比对：`n_` 键 128/128 两版集合相同，逐条目视仅此一处错置；`n_vf5`、`n_mcq_b7` 的「ジュネです」均正确在位）。

---

## 二、Q117 同步五层核验（全部落实）

| 层 | `mercredi 26` | `jeudi 26` | 说明 |
|---|---|---|---|
| 源码 | 0 | Q117 选项 C（`content8.py:101`）、Q119 选项 C（`:103`，未动） | 与 core-fr 逐字节相同 |
| SVG（8 页） | 0 | P1 ×2（正文 « jeudi 26 novembre »）、P8 ×2（Q117、Q119 选项 C） | 仅 P8 变化，余 7 页与同步前一致 |
| print 文字层 | 0 | 4 | 与 web 逐字节一致 |
| web 文字层 | 0 | 4 | 与 print 逐字节一致 |
| `.text.md` | 0 | 4（`:41`、`:105` 正文 + `:989` Q117 + `:993` Q119） | — |

- 答案键 B（dimanche 29）未变；Q119 未动；Q117 题干「A. dimanche 22　B. dimanche 29　C. jeudi 26」完整无溢出（P8 卡面目视）。
- 日期核实：`date -d`（Europe/Paris）——2026-11-26 确为周四（jeudi），2026-11-29 确为周日（dimanche）；Q117 干扰项 A dimanche 22 亦为周日但非决赛日，B 为唯一正确答案。

## 三、round3 已知项复核（全部仍在位）

| 项 | 核实 |
|---|---|
| Q58 Lille 口径三处 | `content34.py:161`「sa victoire contre Lille」、`:193`「Lille a perdu contre ___ , le promu」、expl.py `n_micro4c`「ル・マンがリールに勝つ」；旧写法「victoire à Marseille / Marseille a perdu / gagne à Marseille」全版 0 处 |
| fix1 D1 `box_senat` | `expl.py:133`「法案は混合委員会に送られます。」；P6「LES PHRASES DES JOURNAUX」第一条，卡面完整印出 ✓ |
| fix1 D2 `n_fill5f` | `expl.py:297`「フュチュロスコープに行く」；P8 答案区「72. aller（フュチュロスコープに行く）」✓ |
| fix1 L1 `n_gp3` | `expl.py:316`「四つの不定形：choisir」；P7 Q99 桥接「文法ポイント：不定形の動詞が四つ — gagner, voter, s'illuminer, choisir。」✓；旧文句「映画に行く」「下院に戻ります」「四つの時制」全版 0 处 |

## 四、150 题独立重推结果

逐题重推（题面 + 正文/图表独立重推，再与 P8 答案键比对；非机械 compare）：

- **150/150 一致**，无例外（答案键本身全部正确；唯一问题是 §一 的 Q63 注记文字，键 B 无误）。
- 按版：P1 Q1–10 ✓；P2 Q11–25 ✓（配对 22a/23b/24c/25d：don→a、lumignon→b、se rétracter→c、pluie verglaçante→d）；P3 Q26–43 ✓；P4 Q44–61 ✓（配对 49a/50b/51c/52d；Q56=29、57=Lens、58=Le Mans、59=Paris FC、60=14e、61=Katowice ✓）；P5 Q62–78 ✓（配对 73a/74b/75c/76d；Q63=B par les élèves ✓、Q72=aller ✓）；P6 Q79–96 ✓（配对 85a/86b/87c/88d；Q79–84 图表读数与 P6 日程表逐项核对 ✓）；P7 Q97–108 ✓（Q99=choisir、Q104 met ← mettre、Q105–108 订正句 ✓）；P8 Q109–150 ✓（Q113 propose：主语 Le cinéma 单数；Q114 aimé：avoir + 过去分词、无前置直宾故不变；Q117=B、Q119=C；Q120 irais：si + 未完成过去 → 条件式；Q145–149 对话填空 ✓；Q150 开放作文 ✓）。
- 机械交叉核对：P8 SVG 提取的 150 个键（`tools/p8.py extract`）与 `.text.md` 答案附录逐号比对——**149/150 逐字一致**，唯一差异为 Q150：`.text.md` 附录用完整 writing_key 长句，SVG P8 印短式「自由問題」——即 `p8.py compare` 的 keydiff=[150]，与 round3 相同的已知接受态，非缺陷。
- 题号完整性：P8 答案键 150/150 齐全，无缺号、无重号；`.text.md` 答案附录 150/150；印出注记 121/150（`PRINT_NOTES` 设计，Q63 等 29 题无括号注记但答案全部印出）。
- 级别徽章：P8 级别徽章与核心版一致（A2 16 / B1 15 / B2 7，post-gates 实测）。
- 金句 8/8 逐字出自本期 P1–P6 正文（源码 grep 核对）；范文《Mon samedi 12 décembre》实数 97 词，在 80–100 词要求内（逐词重数）。
- 目录与跨版引用：P1 目录页码/级别与各版一致；P1「La suite, page 6」✓；P2「(page 7)」✓；P3「(page 7)」✓；P7 文法点页码引用与 97–104 题源句页码逐一核对无误。P1「Suite en pages 3 et 4」见观察项 2（核心冻结原文）。

## 五、日期、数字、人名、地名核对

- 日期星期：`date -d`（Europe/Paris）核验 38 个日期，全部正确：12 月 7 日周一、8 日周二、9 日周三、10 日周四、11 日周五、12 日周六、13 日周日；11 月 29 日周日、26 日周四、18 日周三、27 日周五、28 日周六、22 日周日、20 日周五、30 日周一、4 日周三、9 日周一、14 日周六；12 月 5 日周六、6 日周日、4 日周五、3 日周四、1 日周二、2 日周三、15 日周二、16 日周三、17 日周四、18 日周五、19 日周六、20 日周日、24 日周四；10 月 23 日周五、10 日周六；2027 年 1 月 2 日周六、3 日周日、4 日周一、2 月 6 日周六、4 月 18 日周日（总统大选首轮，周日 ✓）。
- 数字复算全对：Smic 1 501,94 − 1 477,93 = 24,01 €，涨幅 1,62%；时薪 12,31 → 12,51 €；法甲第 12 轮 9 场进球 1+7+4+3+5+2+2+5+4 = 33 球；Téléthon 自 1987 年起第 40 届（2026−1987+1）；1920 年法国队合影距今 106 年；橄榄球 40-34 得分构成自洽（法国 4 达阵 20 + 4 附加射门 8 + 4 罚踢 12 = 40；南非 4 达阵 20 + 4 附加射门 8 + 2 罚踢 6 = 34）。
- 议会投票数 P1/P6 一致：201–124、115–1、458–0、194–119；积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21 在 P1 与 P4 一致。
- 人名/地名：Bruegel（1525–1569）、Méliès（1861–1938）、Chéret（1836–1932）、Atget（1857–1927）图注年份无误；其余人名、地名、机构名与核心版一致，未发现拼写问题。

## 六、事实新鲜核实（多源，2026-12-02 实测）

- **橄榄球决赛**：法国 40-34 胜南非，11 月 29 日周日 Twickenham，首届 Championnat des nations 首冠，Attissogbe 84 分钟（哨后）制胜达阵，法国一度 13 人应战、赛后登顶世界第一——Reuters / AFP（Boursorama）/ Orange / Rugbypass 四源一致 ✓。Ramos 4 罚踢 + 4 附加射门全中（Orange）✓。
- **CMP 失败**：11 月 26 日周四，7 名众议员 + 7 名参议员未能达成共识，文本回下院新读，50 天期限当晚午夜到期——AFP（Fortuneo）/ Franceinfo（FranceMag）/ Cadremploi 多源一致 ✓。堵点为 2023 退休改革暂停问题 ✓。
- **Smic**：12 月 1 日起 +1,6%，净月薪 1 501,94 €（原 1 477,93 €，+24,01 €），时薪 12,31 → 12,51 €，11 月 9 日社会会议后宣布、11 月 25 日法令——service-public.gouv.fr（官方）/ LégiSocial 多源一致 ✓。
- **法甲第 12 轮**：9 场全部比分与报纸一致（Brest–Paris FC 1-0、Angers–Lens 2-5、Le Havre–Strasbourg 1-3、Le Mans–Lille 2-1、Nice–Troyes 4-1、PSG–Lorient 2-0、Auxerre–Marseille 0-2、Toulouse–Rennes 3-2、Lyon–Monaco 1-3）；Sima 五球、Wahi 帽子戏法；积分榜 PSG 29、Paris FC 第二、Marseille/Brest/Lille 21——Ligue1.com / Transfermarkt / 多家复盘一致 ✓。注：Q58/讨论框指 J11（11 月 22 日 Marseille 2–3 Le Mans），与 J12 的 Le Mans–Lille 2-1 轮次不同，无矛盾（沿用 round3 裁决）。
- **预算日程**：参议院 11 月 29 日通过预算收入部分 194–119，12 月 9 日周三 16 h 30 后整体庄严投票，12 月 17 日周四午夜为 70 天期限（宪法第 47 条）——Public Sénat / Sénat 议程多源一致 ✓。Sécu 预算参议院 11 月 18 日 201–124 通过、15 票弃权 ✓。
- **Fête des Lumières**：12 月 5–8 日，27 件作品，时间表周六 19–23 h、周日 18–22 h、周一/周二 19–23 h，部分作品延至 2027 年 1 月 3 日——fetedeslumieres.lyon.fr（官方）/ france.fr 一致 ✓。
- **Miss France 2027**：12 月 12 日周六 Arena Futuroscope，31 名候选人，TF1 21 h 10，Foucault 第 32 年主持 + Thierry Baumann，主题 « Les Miss et la mode »，Hinaupoko Devèze 为继任者加冕——Wikipedia / coulisses-tv / clsnews 一致 ✓；Mandy Goudal（38 岁、二孩母亲）为史上最年长候选人 ✓。
- **Téléthon**：第 40 届，12 月 4–5 日，parrain Patrick Fiori，ambassadeur Gabin，捐款号 36 37——France Télévisions / AFM-Téléthon（官方）一致 ✓。
- **Star Academy 第 14 季**：11 月 28 日周六 face-à-face 专场，Ydriss 被淘汰——学员投票 4 比 2 支持 Brieuc，Mélina 由观众救回，Leeloo 由教师救回，Cameron 击败 Félix 获豁免；剩 10 名学员；12 月 5 日周六 21 h 10 音乐剧主题黄金档——Puremédias / Orange / 多家一致 ✓（此即 Q63 正解的外部证据）。
- **3% 平台税**：11 月 26 日周四参议院通过 Cédric Vial 修正案 I-3054（搜索引擎/社交网络/视频平台/通讯软件 + 利用新闻的 AI 服务，税率 3%，违政府意见；未成法律，须走完议会程序）——PPC Land / Sénat 修正案记录多源一致 ✓；「Rien n'est acquis」表述准确。
- **女手欧锦赛**：12 月 3–20 日，五国合办；法国 E 组卡托维兹：12 月 5 日 18 h 对波兰、7 日 20 h 30 对法罗群岛、9 日 20 h 30 对乌克兰；主轮 11/13/15/16 日；半决赛 18 日、决赛 20 日；小组赛仅 beIN SPORTS——FFHandball（官方）/ Orange 一致 ✓；备战德国两场：11 月 26 日负 27-32、11 月 28 日 Neu-Ulm 平 34-34 ✓。
- **总统大选民调**：Ifop（11 月 13–16 日场、18 日发布）Le Pen 35 / Mélenchon 19,5；Elabe（11 月 12–13 日场、14 日左右发布）Le Pen 33 / Mélenchon 17；报纸所写「Le Pen 31–36%、Mélenchon 17–19,5%、误差 1,5–3,1 点」与各假设区间一致 ✓。

## 七、日语讲解层核对

- `expl.py` 310 键；`n_` 键 128/128 与核心版集合相同；`stem_e1`–`stem_e5` 为冻结法语原文。
- 讲解 gloss 逐项核对：P1（un essai / la sirène / arracher / une pénalité）、P2（le Smic / une revalorisation / un coup de pouce / un préavis / la solitude / un don / la collecte；日期表各日注释与正文事件一致）、P3（s'illuminer / un lumignon / une œuvre / une candidate / la couronne；节日词表 10 条）、P4（un quintuplé / un triplé / un derby / la trêve / un tour principal / un corner；解说员用语 4 句；足球词表 8 条）、P5（un prime / nommé / immunisé / sauvé / une plateforme；电视词表 8 条；ACHETER MALIN、OÙ SORTIR、LE CINÉMA DU MERCREDI 日语段）、P6（CMP 相关 5 条、报纸用语 3 条——第一条已修为「法案は混合委員会に送られます。」、其余两条无误）、P7（文法点 8 条、编辑部评论 2 段、来週预告）——除 §一 的 `n_photo2` 外全部忠实准确。
- 词表类 gloss（如 P2 的 revalorisation / coup de pouce / collecte）为主题词汇设计，与核心版词表做法一致，不作缺陷（SOP §8「注释的词须出现在正文」指译注本身；词表框的功用即教相关新词，round1–3 同此口径）。
- 家具字符串与徽章：« フランス語テキスト　日本語の解説 — 日本語読者のための版 »（P1 页眉下）与 KIT 一致；页脚配对标识每版可见（« Le Lucerna　フランス語週刊 VOL.7　本文はフランス語　解説は日本語　Nページ（全8ページ）»）。
- P8 注记为简写版（29 题无括号注记但答案全部印出），与核心版设计一致，非缺陷。

## 八、.text.md 核对

- 与 print 全文逐句比对一致：292 个法语句中，除 16 处 .text.md 排版结构件（页眉、配对题号范围「22–25 … / …」等跨栏拼接形式）外，全部正文句均在 SVG/print 中逐字在位；标题、正文、练习题干、讲解层、答案附录均与印刷版相符；Q117/Q119 四处 `jeudi 26` 均在（见 §二）。
- 答案附录 1–150 齐全，与 P8 答案键逐号一致（§四机械核对）；VOL.8 提及 16 处（与 KIT 一致）；TO-FILL 字面 0 处。
- ABSTRACT.txt：一行日语，无 ASCII 双引号，与 KIT 一致。

## 九、门禁结果（独立重跑，全部只读；输出存档于 scratch-fr-ja-round4/）

| 门禁 | 结果 |
|---|---|
| 产物 SHA（print / web / .text.md） | 与任务书 / KIT / SYNC-LOG 一致 ✓ |
| print/web 文字层逐页比对（pdftotext） | 8/8 页逐字节一致，各 52,341 B ✓（同步前 52,344 B，差值 −3 恰为 mercredi→jeudi 的字符差） |
| `freeze.py baseline`（重建复现） | **8/8** SVG 字节一致，哈希与 KIT 逐一相符 ✓ |
| `freeze.py diff`（核心 vs 本版） | 新增 CJK 字符 **3577**；新增拉丁字符串 294 条 ✓ |
| `freeze.py diff --strict-cjk` | rc=1（预期：讲解层即 CJK） |
| `audit_freeze_diff.py` v2（冻结字面逐条核对） | **PASS**（冻结字面 0 缺失，新增数字 token 0 个）✓ |
| `p8.py extract` | 印出注记 **121/150**（parse: joined）✓ |
| `p8.py compare`（核心 vs 本版） | **CLEAN**，noted=121，missing=[]，extra_count=0，keydiff=[150] ✓ |
| `occlusion_audit.py` | **0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）✓ |
| `boxtitle_check.py` | 41 titles, 403 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** ✓ |
| `tools/spill_sweep.py` | 33 奶油盒、127 候选，**0 SPILL**，127 OBSERVE（均为邻栏标题/说明行等同流测试未通过项，非溢出），rc=0 ✓ |
| 栏头溢出扫查（sweep，right>1890 或 y>2690） | **0 flags** ✓ |
| `probe_cjk.py` | **CLEAN**，0 hits ✓ |
| `post_gates.py` | **ALL OK**：print/web 文字层 8/8 逐 token 一致（posdiff=0、msdiff=0）；pdftotext 印刷版/网页版均为 52,341 B 且逐字节一致；P8 答案区最小字号 print/web 均为 **11.25pt**（≥ 9.75pt 下限，达 SOP §1.1 目标，spans=674）；P8 级别徽章与核心版一致（A2 16 / B1 15 / B2 7）；§1.1 样式审计 clean ✓ |
| 页数 / 版式 | print/web 均为 8 页、1462.5 × 2025 pt ✓ |

## 十、P1–P8 逐版目检（cards/*.png）

8 版全部目视，无溢出、无重叠、无错图、无缺图：P1 橄榄球 1920 合影 + 预算三句 + 快讯 + 闪电问答；P2 勃鲁盖尔冬景 + 日期说法表 + 练习（C/D 栏头位置见观察项 1，非问题）；P3 梅里爱月球图 + 灯光节 + 电影；P4 体育全文 + Q58 与赛果表同版可见；P5 夏雷海报 + 星学院 + 电影，Q63 题面完整；P6 预算日程表 + 民调 + 比较级，修复句「法案は混合委員会に送られます。」在「LES PHRASES DES JOURNAUX」框内完整无溢出；P7 利特雷版画 + 金句 8 句 + 诊所 + 读者园地（明确标注编辑部示例）+ VOL.8 预告；P8 综合评估 + 答案区（Q117「B. dimanche 29 C. jeudi 26」、Q119「C. jeudi 26」完整无重叠；答案附录「117. B（決勝は日曜29日）」「119. C（CMPは木曜26日に決裂）」在位；「63. B」无注记）+ 阿特热街景。页脚、页码、徽章每版齐全。6 张配图出处齐全（P1/P2/P3/P5/P7/P8 各一图，P4/P6 无图；`assets/CREDITS.md` 已核，全部公版）。

## 十一、观察项（非问题，不阻塞定稿）

1. P2 `D LES MOTS` 栏头孤立于第 3 栏底（round2 裁定沿用）、`C COMPRÉHENSION` 栏头落在第 2 栏底；P5 会话练习栏头「会話を完成させよう」落在第 2 栏底、Q77–78 在第 3 栏。阅读顺序与内容均无影响，无溢出/遮挡；属 fan-out 重排的版式小疵，不构成问题。
2. P1「Suite en pages 3 et 4」（核心冻结原文，非本版引入）：Miss France 正文在 P3（主篇）与 P5（青年角度），P4 全版无「Miss」出现（SVG 计数 P4: 0）。措辞上「pages 3 et 4」不精确。定性：该句与 core-fr 逐字相同，属核心冻结文本——本版 freeze 审计 PASS，fan-out 不得改动；记入此处供父线决定是否向核心 escalate（round3 同项沿用）。
3. 个别日语 gloss 为学习者向意译（非误译）：「une bougie — 小さな炎」「un élève — 学校の候補者」「la trêve — 期間のあいだの休み」。在上下文中可理解，不误导，不列为问题（round3 同项沿用）。

---

## 附：工作记录

- 工作日志与门禁输出：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-ja-round4/`（gates_round4.sh、r4-*.log、freeze-diff*.json、p8-extract.json、p8-compare.json、occlusion.json、r4-spill.log、r4-post-gates.log、post-gates-ja.json、print.txt、web.txt）
- 本报告：`production/2026-w50/2026-w50-fr-ja/proofread-round4.md`
- **下一步（协调员）**：修 `expl.py:288` `n_photo2` →「生徒たちが投票した」后重渲染，重跑全部门禁，另派 round5 全量重校；round5 零问题方可定稿。
