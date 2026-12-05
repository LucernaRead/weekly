# 独立校对报告 · 第 4 轮 — Le Lucerna 法语周报 VOL.7 荷兰语版（2026-w50-fr-nl）

- **刊期**：2026-12-07–2026-12-13；VOL.7；8 版；150 题。
- **校对员**：独立校对员（第 4 轮，fix4 同步后全量重做；fix4：F7 养老金主语写反修正、F8 礼物均价修正）。
- **结论：定稿**——本轮为 fix4 同步后（F7 + F8，仅两处）重做的一整轮全量校对：产品零问题（F7/F8 五层核验全过、旧串各层 0 残留；150 题逐题独立重推 149 题正确、Q150 为开放写作题、0 题错误；法语/荷兰语全文精读无错；8 张卡逐版目检干净；机械门禁全部独立重跑通过；事实与日期全部核验无错；KIT §四 SHA/大小已为同步后新值）。
- **校对时间**：2026-12-05（UTC）。
- **校对范围**：SOP 全文已读（仓内 `SOP.md`，本地 commit 1462daca；git fetch 不通，以本地 SOP 为准）；print PDF + web PDF + 8 SVG + 8 PNG 卡 + `2026-w50-fr-nl.text.md` 逐版精读；`expl.py` 310 键与核心版对照；150 题逐题从题干 + 正文/图表独立重推再与 P8 答案键比对；F7/F8 五层核验、Q117/Q58 五层复核、D1/D2/L1 在位核验；机械门禁独立复跑（见 §六）。
- **工作目录**：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-fr-nl/`；scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-nl-round4/`（本轮新产物后缀 `r4`：`run_gates_round4.py`、`gates-round4.log`、`gates-round4.json`、`freeze-baseline-r4/`、`freeze-diff-r4.json`、`p8-extract-r4.json`、`p8-compare-r4.json`、`occlusion-r4.json`、`2026-w50-fr-nl.json`（boxtitle/spill）、`print-r4.txt` / `web-r4.txt` / `print-r4-layout.txt` / `web-r4-layout.txt`、`verify_fix4.py`、`verify-fix4.log`）。
- **说明**：未改任何版文件，未重渲染，未跑 insert.py，未 commit，未 push，未发 Discord，未跑 lint --write，未手改 index.json，未取渲染锁（8 张卡为 fix4 同步时 04:10–04:13 渲染的现成产物，直接目检）；未运行 dump_reg.py，未直接 import 任何 content*.py；未碰 weekly-git 的 rebase 状态（只读 `git status` 一次确认未改动，未跑 continue、不解冲突）；未碰其他版、其他周、未碰 W49。已知接受项 B4 未动，本轮未将其列为问题。

## 一、产物核对（第 0 步，先于校对）

| 产物 | 实测 | 任务所列 |
|---|---|---|
| print PDF `La-Lucerna-VOL7-fr-nl.pdf` | 8 页，11,028,185 B，SHA-256 `3824d3ca98addd00c9809876dfbeb7a41e6120fabec7c109a509c6610497e13b` | 一致 |
| web PDF `La-Lucerna-VOL7-fr-nl-web.pdf` | 8 页，1,129,476 B（< 7 MB），SHA-256 `ac10d74687c04b88ee0a49ed4c95d393c609435eed90e207025611dae6d4ad12` | 一致 |
| `.text.md` `2026-w50-fr-nl.text.md` | 50,631 B，SHA-256 `55e8aeea7f830d8e88f8ee899f09b9cafb3d3e0ce3abc781df6aaabe7ab1cac6` | 一致 |
| SVG 8 页 | p1 `b19b4222…`、p2 `1d2ab43a…`、p3 `6f6e78fb…`、p4 `79cb308f…`、p5 `d49ce813…`、p6 `c979a642…`、p7 `b4709cdb…`、p8 `473651b3…`（全 64 位已与 SYNC-LOG §四逐字节核对） | 与 SYNC-LOG 一致 |
| `.text.md` diff | L211 F8、L683 F7 两行新串在位（见 §二） | 与 SYNC-LOG 一致 |

- KIT §四已为同步后值：印刷/网页 PDF SHA 与字节数、`.text.md` SHA 与字节数、8 SVG SHA、文字层字节数（50,917 / 105,078）、P8 最小字号 10.88pt，均与 §一实测逐字节一致。唯一例外见 §七备注 O1（KIT §四 freeze 行数字为旧轮次值，非产品问题）。

## 二、F7 / F8 五层核验（本轮独立重跑，全部通过）

| 检查项 | 源码（全部 .py） | SVG | print 文字层 | web 文字层 | `.text.md` |
|---|---|---|---|---|---|
| F7 旧 `rétablie par le Sénat` | 0 | 0 | 0 | 0 | 0 |
| F7 新 `annulée par le Sénat` | 1 | 1 | 1 | 1 | 1 |
| F7 新 `défendue par les députés` | 1 | 1 | 0† | 0† | 1 |
| F7 旧 `refusée par les députés` | 0 | 0 | 0 | 0 | 0 |
| F8 旧 `471,60` | 0 | 0 | 0 | 0 | 0 |
| F8 新 `340 euros` | 1 | 1 | 1 | 1 | 1 |
| F8 新 `Cofidis / CSA de novembre 2026` | 1 | 1 | 0† | 0† | 1 |
| Q117 旧 `mercredi 26` | 0 | 0 | 0 | 0 | 0 |
| Q117 新 `jeudi 26` | 4 | 4 | 4 | 4 | 4 |
| Q117 新 `C. jeudi 26` | 2 | 2 | 2 | 2 | 2 |
| Q119 A `mercredi 18`（未动） | 1 | 1 | 1 | 1 | 1 |

- † print/web 层整串计 0 是行末换行 + 栏间交错所致，非缺失（与 SYNC-LOG §五注记一致，本轮逐项复核）：F7 在 print/web 中为 `…annulée par le Sénat, défendue`（L1514）+ `par les députés.`（L1518），F8 为 `cadeaux, c'est 340 euros, selon le` + `baromètre Cofidis / CSA de novembre`（L385），各片段均在位。`.text.md` 整句在位：L211 F8 末句、`…c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.`；L683 F7、`…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.`。
- 旧串扫查：`mercredi 26` / `471,60` / `rétablie par le Sénat` / `refusée par les députés` 在版目录产品文件（.py / .svg / .md，排除 SYNC-LOG / KIT / FIX1-LOG / 历轮校对报告等历史记录）中 0 命中。
- F7 事实：参议院取消（annulée）2023 养老金改革暂停、众议院议员们为其辩护（défendue）——主语方向与核心 fix4 一致；F8 事实：礼物均价 340 €（Cofidis / CSA 2026 年 11 月晴雨表）——与核心 fix4 一致。两句均无对应荷兰语讲解层译文（`expl.py` 无 `471` / `Cofidis` / `rétablie` / `refusée par` / `suspension`），无须改述。
- freeze diff 本轮 vs round3（r3b）逐页 added/removed 集合完全相同：F7/F8 与核心版逐字一致，无新增冻结法语串被移除、无新漂移。
- Q117/Q58/D1/D2/L1 在位未动：`jeudi 26` 各层 4 处、`C. jeudi 26` 各层 2 处；Q58 `Lille a perdu contre ___` / `victoire contre Lille` / `Le Mans wint van Lille` 各层在位，旧 Marseille 三式全层 0；D1「De tekst gaat naar de gemengde commissie.」D2「Naar het Futuroscope gaan」L1「vier werkwoorden in de infinitief — gagner, voter, s'illuminer, choisir.」均在位（卡面目视确认，见 §五）。

## 三、150 题逐题重推（独立重推，结论：149 题正确 + Q150 开放写作题，0 题答案错误）

方法：以 `.text.md` 全文 + 卡面为据，逐题从题干与正文/图表重推，再与 P8 印出答案键逐号比对；法语题干/答案键与核心版一致（freeze 差分见 §六），荷兰语简析逐条与核心版对照（§七）。印出答案键（`p8.py extract` keys 1–150）与 `.text.md` 附录键逐号比对 0 不符（附录 distinct 150/150，见 §六注：行首锚定正则会漏计同行多键，非锚定重算为 150）；print 文字层 RÉPONSES 区 1–150 号全部在场。

- P1 Q1–10：1. 40（40-34）✓；2. Attissogbe（制胜 try）✓；3. treize（13 打 15）✓；4. 26（CMP 11 月 26 日失败）✓；5. 201（参议院 201–124）✓；6. 33（J12 九场 33 球）✓；7. B（胜南非）✓；8. B（CMP 失败）✓；9. C（Sima 5 球）✓；10. B（J13 为 12 月 4–6 日）✓。
- P2 Q11–25：11. lundi / 12. mardi / 13. mercredi / 14. dimanche（日期与星期逐项经 `date` 核验，见 §八）✓；15–18 futur proche（va augmenter / allons fêter / vas prendre / allez visiter）✓；19. B（Smic 净 1 501,94 €）✓；20. A（圣诞无 SNCF 罢工公告）✓；21. C（« natalophobie » 搜索 12 月暴涨）✓；22–25 配对 a/b/c/d ✓（卡面核对：don→a、lumignon→b、se rétracter→c、pluie verglaçante→d）。
- P3 Q26–43：26. Vrai（27 件作品）/ 27. Faux（5 日开幕非 4 日）/ 28. Vrai（Miss France 12 月 12 日）/ 29. Faux（火炬游行 8 日非 5 日）/ 30. Vrai（Jeunet）✓；31. 27 / 32. 19 / 33. 12 / 34. 9 ✓；35–37 否定改写（ne…jamais / ne…pas）✓；38. Lyon / 39. 8 / 40. 2 h 12 / 41. gratuite / 42. 2（2025 年两百万访客）/ 43. 38 ans ✓。
- P4 Q44–61：44. A（40–34）/ 45. B（Sima 5 球）/ 46. A（PSG 榜首 29 分）/ 47. B（德比周六）/ 48. A（首战波兰）✓；49–52 配对 a/b/c/d ✓（卡面核对：corner→a、derby→b、coup franc→c、gardien→d）；53. plus vite / 54. plus grand / 55. moins longue ✓；56. 29 / 57. Lens / **58. Le Mans** / 59. Paris FC / 60. 14e / 61. Katowice ✓。
- P5 Q62–78：62. B（周六）/ 63. B（学员投票淘汰 Ydriss）/ 64. B（3% 税）/ 65. A（Soprano 与 Angèle）/ 66. C（12 月 11 日周五）✓；67. samedi / 68. comédie musicale / 69. Soprano / 70. 10 / 71. comparer / 72. aller ✓；73–76 配对 a/b/c/d ✓（卡面核对：prime→a、plateau→b、séance→c、bonne affaire→d）；77. le prime / 78. 21 h 10 ✓。
- P6 Q79–96：79. B（10 月 23 日否决）/ 80. B（11 月 4 日 458–0）/ 81. B（11 月 18 日 201–124）/ 82. B（预算整体表决 12 月 9 日）/ 83. B（CMP 11 月 26 日失败）/ 84. C（总统大选首轮 2027 年 4 月 18 日）✓；85–88 配对 a/b/c/d ✓（卡面核对：sénateur→a、rejeter→b、vote→c、commission→d）；89. plus long / 90. moins simple / 91. aussi important ✓；92. a échoué / 93. ont adopté / 94. va / 95. peut / 96. 18 avril 2027 ✓。
- P7 Q97–108：97. a gagné / 98. s'illumine / 99. choisir / 100. seront / 101. plus âgée / 102. vote / 103. échouait / 104. met ✓；105. La France a gagné le titre. / 106. Le Sénat vote mercredi. / 107. Il est prévu que le Sénat vote le budget. / 108. La Fête des Lumières commence samedi 5 décembre. ✓。注：Q103 附录注记「(voorwaardelijke wijs: reprendrait)」指主句条件式 reprendrait，与答案 échouait（si + 未完成过去时）配对，无误。
- P8 Q109–150：109. lundi / 110. Lyon / 111. résultats / 112. goûté / 113. propose（单数主语 le cinéma → propose，非 proposent）/ 114. aimé（avoir + 过去分词，宾语在后无配合）/ 115. jouent / 116. écrit ✓；**117. B** / 118. A / **119. C** / 120. B（si + 未完成过去时 → 条件式 irais）/ 121. A（semble）/ 122. B（jouent）/ 123. A / 124. B ✓；125. A / 126. B / 127. A / 128. A / 129. A ✓；130. Le texte va revenir à l'Assemblée lundi. / 131. Si tu venais samedi, tu verrais les lumières. / 132. Elle a goûté le vin chaud à Lyon. / 133. Selon moi / 134. Il est prévu que le Sénat vote le budget. ✓；135–139 改写（déjà / plus vite / depuis / futur proche / pas encore）✓；140–144 配对 a/b/c/d/e ✓（卡面核对：sénateur→a、vainqueur→b、tirage→c、vin chaud→d、don→e）；145. quelle heure / 146. 21 h 10 / 147. un téléphone / 148. devant la / 149. prime ✓；150. 开放写作题，无键（答案区印 « Open vraag — … »，与核心版一致）✓。
- 编号：P8 RÉPONSES 区 1–150 号全部在场（print 文字层答案区 + `.text.md` 附录逐号核对，0 缺失）；`.text.md` 题干 22–25、49–52、73–76、85–88、140–144 为区间合印，145–149 印在对话行内，全文精读已确认均在；Q150 为写作题，题干见 P8 H 节。
- 级别分布：A2 52 · B1 75 · B2 23（与 KIT 一致；按版题数 10/15/18/18/17/18/12/42 = 150）。
- 范文：《Mon samedi 12 décembre》本轮独立计数 **97 词**，在 80–100 词要求内。

## 四、事实外部复核（本轮沿用 round3 已验结论 + 本轮重验内部一致性）

- 橄榄球决赛 29 日：round3 已做四源新鲜核实（Sportradar / RugbyPass / Molotov TV / equipe-france.fr 一致：2026 年 11 月 29 日星期日，法国 40–34 胜南非，Twickenham）；本轮重验内部一致性：40-34、四 essais 各、四 pénalités 对二、Attissogbe 制胜 try（85e，sirène 之后）、法国首获该赛事冠军——与 P1/P4 正文逐项一致；Q1–Q3、Q44、Q56、Q117 均据此出题，答案键无误。
- Q58（J12）：round3 已做多源外网复核（Le Mans 2-1 Lille，J12，2026-11-28 主场；J11 客场 3-2 胜 Marseille 为不同轮次）；本轮重验内部一致性：P4 九场逐场比分与「33 buts en neuf matches」合计一致（1+7+4+3+5+2+2+5+4 = 33），积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21 与正文一致，J12 赛果表与 Q58（J11 3-2 Marseille）无矛盾。**Q58 正确，不列为问题。**
- Smic 算术：1 501,94 − 1 477,93 = 24,01 ✓；时薪 12,31 → 12,51；假期 12 月 19 日（周六）至 1 月 4 日（周一）与星期核验一致；Téléthon 第 40 届（1987 年起）✓；1920 年法国队合影图注 « 106 ans »（2026−1920=106）✓。
- P6 日历内部一致：23 oct. 115–1 / 4 nov. 458–0 / 18 nov. 201–124 / 26 nov. CMP 失败 / 29 nov. 194–119 / 7 déc. 新读 / 9 déc. 整体表决 / 17 déc. 截止（art. 47）/ 18 avr. 2027 首轮，与正文逐项一致。

## 五、8 张卡面目检（fix4 同步时 04:10–04:13 渲染的现成卡，逐版看过）

- P1：干净。刊头、头条、1920 年法国队合影及图注（« 106 ans »）、« À VOUS ! » Q1–6、QUIZ Q7–10、页脚均无溢出/遮挡。
- P2：干净。F8 新句完整无溢出——`Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.` 栏内收尾正常；Bruegel 图及图注、« DIRE LA DATE » 七日行、练习 A–D 均无溢出/遮挡。
- P3：干净。Méliès 图及图注、« LES MOTS DE LA FÊTE »、« ZOOM »、« DATES À RETENIR »（dim. 3 jan. 为周日，已核验）均无溢出/遮挡。
- P4：干净。« LES MOTS DU FOOT » 词表「un point — een eenheid in de stand」在框内；辩论框「après sa victoire contre Lille」与 Q58「Lille a perdu contre ___ , le promu.」均已为 Lille；其余干净。
- P5：干净。« MOTS DE LA TÉLÉ » 词表「un prime — de zaterdagavondshow」在框内；Chéret 图及图注无遮挡；73–76 配对字母与定义对应无误。
- P6：干净。F7 新句完整无重叠——`…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.` 首段收尾正常；« LES PHRASES DES JOURNAUX » 第一则译注「De tekst gaat naar de gemengde commissie.」方向正确（卡面目视确认）；日历表、练习区无溢出/遮挡。
- P7：干净。Littré 图及图注、三级精讲、金句 8 句、诊所 Q105–108、读者园地（已标明为编辑部示例）、VOL.8 预告均无溢出/遮挡；L1 语法点「vier werkwoorden in de infinitief」印出正确。
- P8：干净。顶栏与刊名间距正常；Q117 题干「La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26」完整无溢出；Q119「... A. lundi 16　B. mercredi 18　C. jeudi 26」未动；答案区 1–150 完整，答案 58 简析「Le Mans wint van Lille」与答案 117「B (Finale zondag 29)」、119「C (De CMP mislukt donderdag 26)」均印出正确；Atget 图及图注无遮挡。

## 六、机械门禁（本轮独立复跑，全部只读，rc 均为 0；日志 `gates-round4.*`）

| 门禁 | 实测结果 |
|---|---|
| `tools/freeze.py baseline`（本版重跑） | **8/8 SVG byte-identical**，rc=0；核心 SVG 未被改动（core integrity OK）；--out 指 scratch 目录，未指版目录 |
| `tools/freeze.py diff`（核心 vs 本版） | 新增 CJK 37 个，全为 U+3000（全角空格分隔符）；新增 Latin 串 497（荷兰语讲解层/家具），rc=0；与 round3 的 freeze diff 逐页 added/removed 集合完全相同（F7/F8 与核心逐字一致，无新漂移）；无冻结法语正文被移除 |
| `tools/p8.py extract --total 150` | 印出注记 **121/150**（parse: joined），rc=0；注记集含 58、117、119，不含 99（与核心版一致） |
| `tools/p8.py compare`（核心 vs 本版） | **CLEAN**，noted=121，missing=[]、extra_count=0、keydiff=[150]（Q150 开放写作题，信息性），rc=0 |
| `tools/occlusion_audit.py svg/` | **0 flags**；自检 OK（6 类阳性对照全部触发，干净对照静默），rc=0 |
| `tools/boxtitle_check.py`（本版目录） | **0 DEFECT，0 OBSERVE，0 marginal**（40 标题、284 正文行），rc=0 |
| `tools/spill_sweep.py`（本版目录） | **0 SPILL**（33 boxes，118 candidates，118 OBSERVE 均为框外正常邻接文本；候选数 117→118 系 F8 句变长新增 1 条，与 SYNC-LOG 一致），rc=0 |
| print/web 文字层 | 逐字节一致（pdftotext plain 各 50,917 B，`-layout` 各 105,078 B，`cmp` 通过），rc=0 |
| P8 最小字号（PyMuPDF，print/web p.8） | 最小 **10.875pt**（SYNC-LOG/KIT 记 10.88pt，同一值不同取整）；< 9.75pt 为 0，达 SOP §1.1 下限；< 11.25pt 未达目标值，属 SOP §1.1 第 4 步让步（同前轮，不列为问题） |
| 编号 | P8 RÉPONSES 区 1–150 号全部在场；`.text.md` 附录 distinct **150**，missing []；印出键与附录键逐号比对 0 不符（Q25 一处为切分伪影，附录「25. d」后接版块分隔符，非不符） |
| 金句 | 8 句，P7 印文与 P1–P6 正文逐字对应（核心版已校验 8/8）；P7 gp3 译注「vier werkwoorden in de infinitief」印出正确 |
| TO-FILL / VOL.8 | TO-FILL 0（SVG/.text.md/print/web 全 0）；VOL.8 16 处（SVG 与 `.text.md` 一致），均为预告/指向（Téléthon 总额、J13/J14 赛果、法国小姐结果、12 月 9 日参议院投票、灯光节总结、读者来信），无预写结果 |
| 内部标签扫描 | `.text.md` 与 print 文字层中 « · » 0 处；VOL.7 提及 2 处 |
| ABSTRACT.txt | 一行荷兰语（234 字符），无 ASCII 双引号，事实取自本期（Les Bleus 40-34、预算、灯光节、Miss France、第 40 届 Téléthon；150 题、A2–B2、7–13 december 2026） |
| PDF 页数 | print/web 各 8 页 |

注：附录 distinct 计数须用非行首锚定正则——附录多键同行，行首锚定正则只得 38（各版块首键），非计数错误；本轮已在 `gates-round4.json` 中更正为 150/150（missing []）并附说明。

## 七、荷兰语讲解层对照小结

- `expl.py` 全部 310 个键与核心版逐项对照：键集合完全相同，无缺键、无多键；注记/词表/框注、家具/桥接/标题/侧栏逐项读过。
- 除 fix1 六项、Q58 同步三项、Q117 同步一项与 fix4 两项（均已落地，见 §二）外，其余荷兰语译注均忠实：g1–g6 词条、m_*/n_* 简析、gp1–gp8 语法点、桥接指令、家具串、日程栏、读者园地、VOL.8 预告均与法语原文/核心版对应，无新增事实、无漏译；与核心版完全相同的印出注记仅 #17 `(tu → vas)`、#104 `(mettre → met)`、#146 `(21 h 10)` 三条，均为语言中立内容（法语变位/时间值）；`stem_e1`–`stem_e5` 为冻结法语原文照用。
- Nota 词逐项核对：全部注释词均真实出现在正文中（含 D 节配对词 `se rétracter` / `la pluie verglaçante` 各 1 处；F7 句内 `suspension` / `réforme des retraites` 各 1 处）。
- 讲解层逐项抽查无错：« un essai : vijf punten bij rugby »（try 五分）、« une pénalité : een trap die drie punten waard is »、« un préavis : een aankondiging vóór een staking »、« un quintuplé : vijf doelpunten van één speler »、« un tour principal : de tweede fase van een toernooi »、« le 49.3 : een artikel van de Grondwet »、« De doorgehaalde prijs moet de laagste van de laatste dertig dagen zijn »（欧盟规则正确）、P2/P3/P6 日程栏与 VOL.8 预告荷兰语译注均与法语原文一致。

## 八、日期核验（`date -d`，Europe/Paris，本轮重跑）

2026-11-16 周一、11-18 周三、11-20 周五、11-22 周日、11-26 周四、11-28 周六、11-29 周日、12-01 周二、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-17 周四、12-18 周五、12-19 周六、12-20 周日、2027-01-03 周日、2027-01-04 周一、2027-02-06 周六、2027-04-18 周日——与本版全部星期标注一致（P1/P2 日程、P3 灯光节、P4 J14 与手球、P5 Star Academy 与 3% 税投票日、P6 日历、P7 金句、Q11–14/Q109、Q119 三项星期；另核：2026−1920=106 年与 P1 图注 « 106 ans » 一致；J12 比赛日 11 月 27–29 日与 psg.fr 官方赛程一致）。

## 九、已知裁决与非阻塞项（不重议）

- Q58 canonical 为 Lille；本轮内部一致性重验通过（见 §四）。
- Q99 PRINT_NOTES 设计（121/150）：P8 印出注记 121/150，29 题无括号注记但答案全部印出，与核心版一致，非缺陷。
- P8 最小 10.875pt 为 SOP §1.1 第 4 步让步（≥9.75pt 下限、未达 11.25pt 目标），同前轮，不列为问题。
- B4 未动（已知接受项），本轮未将其列为问题。
- 备注 O1（非问题，不阻塞定稿）：KIT §四 freeze 行数字为旧轮次值——该行写「新增 Latin 串 498」「移除 464 条 / 新增 544 条（p1 +34/−25、p2 +53/−42、p3 +41/−37、p4 +59/−44、p5 +46/−35、p6 +38/−32、p7 +52/−36、p8 +221/−213）」，而本轮实测 freeze diff 为 Latin 497、added 500（p1 29、p2 43、p3 38、p4 52、p5 42、p6 35、p7 43、p8 218）、removed 450（p1 25、p2 36、p3 35、p4 44、p5 35、p6 32、p7 33、p8 210）。该行是 fix1 时期旧值，历次同步未随之刷新；不涉及任何产品文件（SHA/大小/文字层/P8 字号等 §四其余值均已为 fix4 新值并逐字节核对无误），建议下次同步时顺手刷新，不作重渲染理由。

## 十、结论

**定稿。** 本轮为 fix4 同步后重做的一整轮全量校对，产品零问题：F7/F8 五层核验全过（新串各层在位、旧串 `mercredi 26` / `471,60` / `rétablie par le Sénat` / `refusée par les députés` 各层为 0、freeze diff 与 round3 逐页集合完全相同）；Q117/Q58/D1/D2/L1 在位未动；150 题答案键本身 0 错（Q150 为开放写作题）；其余事实、日期、编号、文字层、字号、冻结差分均通过；occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL；8 张卡逐版目检干净（P2 F8、P6 F7 新句完整无溢出）。

按 SOP §8.4，本轮为一整轮全量校对零问题，本版达到定稿标准，可交付。
