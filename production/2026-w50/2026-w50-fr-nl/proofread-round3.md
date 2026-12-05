# 独立校对报告 · 第 3 轮 — Le Lucerna 法语周报 VOL.7 荷兰语版（2026-w50-fr-nl）

- **刊期**：2026-12-07–2026-12-13；VOL.7；8 版；150 题。
- **校对员**：独立校对员（第 3 轮，Q117 同步后全量重做；上一任 10:59 被中断，本轮接续其 scratch，关键门禁全部独立重跑）。
- **结论：定稿**——本轮为 Q117 同步后（`mercredi 26` → `jeudi 26`，仅一处）重做的一整轮全量校对：产品零问题（150 题逐题独立重推 149 题正确、Q150 为开放写作题、0 题错误；法语/荷兰语全文精读无错；8 张卡逐版目检干净；机械门禁全部独立重跑通过；事实与日期全部核验无错；KIT §四已更正为同步后值）。
- **校对时间**：2026-12-02（UTC 13:0x–13:2x）。
- **校对范围**：SOP 全文已读（仓内 `SOP.md`，本地 commit 1462daca；git fetch 失败是常态，以本地 SOP 为准）；print PDF + web PDF + 8 SVG + 8 PNG 卡 + `2026-w50-fr-nl.text.md` 逐版精读；`expl.py` 310 键与核心版对照；150 题逐题从题干 + 正文/图表独立重推再与 P8 答案键比对；Q117 五层核验、Q58 五层核验、D1/D2/L1 在位核验；机械门禁独立复跑（见 §六）。
- **工作目录**：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-fr-nl/`；scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-nl-round3-q117/`（本轮新产物后缀 `r3b`：`run_gates_round3b.py`、`gates-round3-q117b.log`、`gates-round3-q117b.json`、`freeze-diff-r3b.json`、`p8-extract-r3b.json`、`p8-compare-r3b.json`、`occlusion-r3b.json`、`print-r3b.txt` / `web-r3b.txt` / `print-r3b-layout.txt` / `web-r3b-layout.txt`；上一任 10:54–10:55 的 `r3` 门禁日志保留在同一目录，仅作对照，本轮结论不依赖它）。
- **说明**：未改任何版文件，未重渲染，未跑 insert.py，未 commit，未 push，未发 Discord，未跑 lint --write，未手改 index.json，未取渲染锁（8 张卡为同步时 10:26–10:27 渲染的现成产物，直接目检）；未直接 import content*.py。上一任 round3 报告（`proofread-round3.md` 旧版，针对 Q58 同步态产物）已被本报告覆盖——旧版所列产物 SHA 均为同步前值，已失效。

## 一、产物核对（第 0 步，先于校对）

| 产物 | 实测 | 任务所列 |
|---|---|---|
| print PDF `La-Lucerna-VOL7-fr-nl.pdf` | 8 页，11,028,112 B，SHA-256 `b9f56c82c2ccd1cf734e94a702d08722b5b4b16750fc098e5f526dfcd5ccb2cf` | 一致 |
| web PDF `La-Lucerna-VOL7-fr-nl-web.pdf` | 8 页，1,129,397 B（< 7 MB），SHA-256 `74d61c4b54a9949cf302e78f2abf2a2aeb4189a5f2b0d6dad787c33511c5bbe9` | 一致 |
| `.text.md` `2026-w50-fr-nl.text.md` | 50,590 B，SHA-256 `3bc1781ac6f50c052b4fe985fd3203f6d2ddebdb0d0b55c3e4e55aae032eab5e` | 一致 |
| SVG p8 `p8-exercices.svg` | `473651b3787d141b86309a644ed0fe6805d26d5d6dbe3bc8f0293bb1d1ed9b26` | 与 SYNC-LOG 一致 |
| SVG p1–p7 | p1 `b19b4222…`、p2 `004bde75…`、p3 `6f6e78fb…`、p4 `79cb308f…`、p5 `d49ce813…`、p6 `fc65fe30…`、p7 `b4709cdb…`（与同步前逐字节相同） | 一致 |

- 法语核心层与核心版一致：与核心版 `core-fr/content8.py` diff 仅剩 1 行（P8 keys 字号 14.5pt vs 15pt，KIT 已记的 SOP §1.1 第 4 步让步）；`content8.py` 相对同步前 diff 恰好 1 行（101 行 Q117 C）。
- `expl.py` 键集合与核心版完全相同（310 键，无缺键、无多键，本轮独立重算）。
- KIT §四已更正：本轮核对 KIT 第 40–43 行，印刷/网页 PDF SHA 与字节数、`.text.md` SHA 与字节数均为同步后新值，与 §一实测逐字节一致（Q58 同步员漏更新 KIT §四的问题已由 Q117 同步员随本次同步一并更正，见 SYNC-LOG §0/§6 与 KIT §五 sync-Q117 条）。

## 二、Q117 五层核验（本轮独立重跑，全部通过）

| 检查项 | 源码（全部 .py） | SVG | print 文字层 | web 文字层 | `.text.md` |
|---|---|---|---|---|---|
| `mercredi 26`（旧） | 0 | 0 | 0 | 0 | 0 |
| `jeudi 26`（新） | 4（`content8.py` Q117 C + Q119 C；`content12.py` ×2「jeudi 26 novembre」） | 4（p1 2 + p8 2） | 4 | 4 | 4（L41、L105、L989、L993） |
| `C. jeudi 26` | 2（Q117 C + Q119 C） | 2（p8） | 2 | 2 | 2 |
| `C. mercredi 26`（旧） | 0 | 0 | 0 | 0 | 0 |
| `mercredi 18`（Q119 A，未动） | 1 | 1（p8） | 1 | 1 | 1 |
| `dimanche 29`（Q117 B，答案） | 1 | 1（p8） | 1 | 1 | 1 |
| 答案键 `117. B (Finale zondag 29)` | — | 1 | 1 | 1 | 1 |
| 答案键 `119. C (De CMP mislukt donderdag 26)` | — | 1 | 1 | 1 | 1 |

- 事实：`date -d`（Europe/Paris）2026-11-26 为**星期四**，2026-11-29 为**星期日**；本轮另做外部新鲜核实（见 §三）：橄榄球决赛确为 11 月 29 日星期日，答案键 B 未变且正确；Q119 未动（A「lundi 16」16 日确为星期一、B「mercredi 18」18 日确为星期三、C「jeudi 26」26 日确为星期四，三项星期全部正确，仅 C 为 CMP 失败的正确日期）。
- D1/D2/L1 在位未动（空白归一化后 print 文字层各 1 处；裸 grep 为 0 系 pdftotext 换行断开所致，非缺失）：D1「De tekst gaat naar de gemengde commissie.」（P6 记者句，卡面目视确认）、D2「Naar het Futuroscope gaan」（P8 答案 72 注记）、L1 语法点以荷兰语印为「vier werkwoorden in de infinitief — gagner, voter, s'illuminer, choisir.」（P7 卡面目视确认）；旧串「Naar de film gaan」「vier tijden: choisir」五层全 0。
- Q58 五层核验（见 §四）：`Lille a perdu contre ___` 源码/SVG/print/web/`.text.md` 各 1；`victoire contre Lille` 各 1；`Le Mans wint van Lille` 源码 1、`.text.md` 1、print/web 文字层归一化后 1（SVG 内断行）；旧三式（`Marseille a perdu contre` / `victoire à Marseille` / `Le Mans wint in Marseille`）全层 0。

## 三、事实外部新鲜核实（本轮新验）

- **橄榄球决赛确为 29 日**：Sportradar（Nations Championship 2026 Final，Sunday, 29 November 2026，France 40–34 胜 South Africa）、RugbyPass（« Les Bleus l'ont fait ! … contre l'Afrique du Sud (40-34) »，29 November 2026，Twickenham）、Molotov TV（« finale … dimanche 29 novembre … Les Bleus l'emportent 40-34 »）、equipe-france.fr（« ce dimanche 29 novembre, à 17 h 40 … en finale du Championnat des Nations »）四源一致。Q117 B（dimanche 29）正确；A（dimanche 22，星期正确、日期错）与 C（jeudi 26，星期正确、日期错）均为合格干扰项。
- **决赛细节与正文一致**：40-34、Twickenham、Attissogbe 制胜 try（85e，sirène 之后）、四 essais 各、四 pénalités 对二、法国首获该赛事冠军——与 P1/P4 正文逐项一致；Q1–Q3、Q44、Q56、Q117 均据此出题，答案键无误。
- **Q58（J12）**：上一轮已做多源外网复核（Sportradar / Orange Sports / Flashscore / Soccerway / frenchfootballweekly 一致：Le Mans 2-1 Lille，J12，2026-11-28 主场；J11 客场 3-2 胜 Marseille 为不同轮次）；本轮重验内部一致性：P4 九场逐场比分与「33 buts en neuf matches」合计一致（1+7+3+2+5+4+2+5+4 = 33），积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21 与正文一致，J12 赛果表与 Q58（J11 3-2 Marseille）无矛盾。**Q58 正确，不列为问题。**

## 四、150 题逐题重推（独立重推，结论：149 题正确 + Q150 开放写作题，0 题答案错误）

方法：以 `.text.md` 全文 + 卡面为据，逐题从题干与正文/图表重推，再与 P8 答案键逐号比对；法语题干/答案键与核心版一致（freeze 差分无冻结法语串被移除，见 §六），荷兰语简析逐条与核心版对照（§七）。印出答案键与 `.text.md` 附录键逐号比对 0 不符（附录 150/150，本轮用行内正则独立重算；print 答案区 1–150 号全部在场）。

- P1 Q1–10：1. 40（40-34）✓；2. Attissogbe（制胜 try）✓；3. treize（13 打 15）✓；4. 26（CMP 11 月 26 日失败）✓；5. 201（参议院 201–124）✓；6. 33（J12 九场 33 球）✓；7. B（胜南非）✓；8. B（CMP 失败）✓；9. C（Sima 5 球）✓；10. B（J13 为 12 月 4–6 日）✓。
- P2 Q11–25：11. lundi / 12. mardi / 13. mercredi / 14. dimanche（日期与星期逐项经 `date` 核验，见 §八）✓；15–18 futur proche（va augmenter / allons fêter / vas prendre / allez visiter）✓；19. B（Smic 净 1 501,94 €）✓；20. A（圣诞无 SNCF 罢工公告）✓；21. C（« natalophobie » 搜索 12 月暴涨）✓；22–25 配对 a/b/c/d ✓。
- P3 Q26–43：26. Vrai（27 件作品）/ 27. Faux（5 日开幕非 4 日）/ 28. Vrai（Miss France 12 月 12 日）/ 29. Faux（火炬游行 8 日非 5 日）/ 30. Vrai（Jeunet）✓；31. 27 / 32. 19 / 33. 12 / 34. 9 ✓；35–37 否定改写（ne…jamais / ne…pas）✓；38. Lyon / 39. 8 / 40. 2 h 12 / 41. gratuite / 42. 2（2025 年两百万访客）/ 43. 38 ans ✓。
- P4 Q44–61：44. A（40–34）/ 45. B（Sima 5 球）/ 46. A（PSG 榜首 29 分）/ 47. B（德比周六）/ 48. A（首战波兰）✓；49–52 配对 a/b/c/d ✓；53. plus vite / 54. plus grand / 55. moins longue ✓；56. 29 / 57. Lens / **58. Le Mans（见 §三，通过）** / 59. Paris FC / 60. 14e / 61. Katowice ✓。
- P5 Q62–78：62. B（周六）/ 63. B（学员投票淘汰 Ydriss）/ 64. B（3% 税）/ 65. A（Soprano 与 Angèle）/ 66. C（12 月 11 日周五）✓；67. samedi / 68. comédie musicale / 69. Soprano / 70. 10 / 71. comparer / 72. aller ✓；73–76 配对 a/b/c/d ✓；77. le prime / 78. 21 h 10 ✓。
- P6 Q79–96：79. B（10 月 23 日否决）/ 80. B（11 月 4 日 458–0）/ 81. B（11 月 18 日 201–124）/ 82. B（预算整体表决 12 月 9 日）/ 83. B（CMP 11 月 26 日失败）/ 84. C（总统大选首轮 2027 年 4 月 18 日）✓；85–88 配对 a/b/c/d ✓；89. plus long / 90. moins simple / 91. aussi important ✓；92. a échoué / 93. ont adopté / 94. va / 95. peut / 96. 18 avril 2027 ✓。
- P7 Q97–108：97. a gagné / 98. s'illumine / 99. choisir / 100. seront / 101. plus âgée / 102. vote / 103. échouait / 104. met ✓；105. La France a gagné le titre. / 106. Le Sénat vote mercredi. / 107. Il est prévu que le Sénat vote le budget. / 108. La Fête des Lumières commence samedi 5 décembre. ✓。
- P8 Q109–150：109. lundi / 110. Lyon / 111. résultats / 112. goûté / 113. propose（单数主语 le cinéma → propose，非 proposent）/ 114. aimé（avoir + 过去分词，宾语在后无配合）/ 115. jouent / 116. écrit ✓；**117. B** / 118. A / **119. C** / 120. B（si + 未完成过去时 → 条件式 irais）/ 121. A（semble）/ 122. B（jouent）/ 123. A / 124. B ✓；125. A / 126. B / 127. A / 128. A / 129. A ✓；130. Le texte va revenir à l'Assemblée lundi. / 131. Si tu venais samedi, tu verrais les lumières. / 132. Elle a goûté le vin chaud à Lyon. / 133. Selon moi / 134. Il est prévu que le Sénat vote le budget. ✓；135–139 改写（déjà / plus vite / depuis / futur proche / pas encore）✓；140–144 配对 a/b/c/d/e ✓；145. quelle heure / 146. 21 h 10 / 147. un téléphone / 148. devant la / 149. prime ✓；150. 开放写作题，无键（答案区印 « Open vraag — … »，与核心版一致）✓。
- 编号：P8 RÉPONSES 区 1–150 号全部在场（print 文字层答案区 + `.text.md` 附录逐号核对，0 缺失）；`.text.md` 题干 22–25、49–52、73–76、85–88、140–144 为区间合印，145–149 印在对话行内，全文精读已确认均在；Q150 为写作题，题干见 P8 H 节。
- 级别分布：A2 52 · B1 75 · B2 23——本轮独立核实：SVG 原始徽章文本计数 A2 52 / B1 68 / B2 22，减 P1 目录栏级别串（A2 3、B1 3、B2 2）得题徽 49/65/20，再加区间合题共享徽章的折算（22–25 补 A2 3；49–52、73–76 补 B1 6；85–88 补 B2 3；140–144 补 B1 4）得 52/75/23，与 KIT 一致；按版题数 10/15/18/18/17/18/12/42 = 150。
- 范文：《Mon samedi 12 décembre》本轮独立计数 **97 词**，在 80–100 词要求内。

## 五、8 张卡面目检（同步时 10:26–10:27 渲染的现成卡，逐版看过）

- P1：干净。刊头、头条、1920 年法国队合影及图注（« 106 ans »，2026−1920=106，已核）、« À VOUS ! » Q1–6、QUIZ Q7–10、页脚均无溢出/遮挡。
- P2：干净。Bruegel 图及图注、« DIRE LA DATE » 七日行、练习 A–D 均无溢出/遮挡。
- P3：干净。Méliès 图及图注、« LES MOTS DE LA FÊTE »、« ZOOM »、« DATES À RETENIR »（dim. 3 jan. 为周日，已核验）均无溢出/遮挡。
- P4：干净。« LES MOTS DU FOOT » 词表「un point — een eenheid in de stand」在框内；辩论框「après sa victoire contre Lille」与 Q58「Lille a perdu contre ___ , le promu.」均已为 Lille；其余干净。
- P5：干净。« MOTS DE LA TÉLÉ » 词表「un prime — de zaterdagavondshow」在框内；Chéret 图及图注无遮挡。
- P6：干净。「LES PHRASES DES JOURNAUX」第一则译注「De tekst gaat naar de gemengde commissie.」方向正确（卡面目视确认）；日历表、练习区无溢出/遮挡。
- P7：干净。Littré 图及图注、三级精讲、金句 8 句、诊所 Q105–108、读者园地（已标明为编辑部示例）、VOL.8 预告均无溢出/遮挡；L1 语法点「vier werkwoorden in de infinitief」印出正确。
- P8：干净。顶栏与刊名间距正常；Q117 题干「La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26」完整无溢出；Q119「... A. lundi 16　B. mercredi 18　C. jeudi 26」未动；答案区 1–150 完整，答案 58 简析「Le Mans wint van Lille」与答案 117「B (Finale zondag 29)」、119「C (De CMP mislukt donderdag 26)」均印出正确；Atget 图及图注无遮挡。

## 六、机械门禁（本轮独立复跑，全部只读，rc 均为 0；日志 `gates-round3-q117b.*`）

| 门禁 | 实测结果 |
|---|---|
| `tools/freeze.py baseline`（本版重跑） | **8/8 SVG byte-identical**，rc=0；核心 SVG 未被改动（core integrity OK） |
| `tools/freeze.py diff`（核心 vs 本版） | 新增 CJK 37 个，全为 U+3000（全角空格分隔符）；新增 Latin 串 497（荷兰语讲解层/家具），rc=0；p8 移除串 210 条逐条核对，全为核心法语注记/家具串（荷兰语新增串对应在位，如 `58. Le Mans (Le Mans wint van Lille)` 对核心 `Mans (Le Mans gagne contre Lille)`）；无冻结法语正文被移除 |
| `tools/p8.py extract --total 150` | 印出注记 **121/150**（parse: joined），rc=0；注记集含 58、117、119，不含 99（与核心版一致） |
| `tools/p8.py compare`（核心 vs 本版） | **CLEAN**，noted=121，missing=[]、extra_count=0、keydiff=[150]（Q150 开放写作题），rc=0 |
| `tools/occlusion_audit.py svg/` | **0 flags**；自检 OK（6 类阳性对照全部触发，干净对照静默），rc=0 |
| `tools/boxtitle_check.py`（本版目录） | **0 DEFECT，0 OBSERVE，0 marginal**（40 标题、284 正文行），rc=0 |
| `tools/spill_sweep.py`（本版目录） | **0 SPILL**（33 boxes，117 candidates，117 OBSERVE 均为框外正常邻接文本），rc=0 |
| print/web 文字层 | 逐字节一致（pdftotext plain 各 50,876 B，`-layout` 各 104,910 B，`cmp` 通过），rc=0 |
| P8 最小字号（PyMuPDF，print/web p.8） | 最小 **10.875pt**；< 9.75pt 为 0，达 SOP §1.1 下限；< 11.25pt 未达目标值，属 SOP §1.1 第 4 步让步（同前轮，不列为问题） |
| 编号 | P8 RÉPONSES 区 1–150 号全部在场；`.text.md` 附录 150 键与印出键逐号比对 0 不符 |
| 金句 | 8 句，P7 印文与 P1–P6 正文逐字对应（核心版已校验 8/8）；P7 gp3 译注「vier werkwoorden in de infinitief」印出正确 |
| TO-FILL / VOL.8 | TO-FILL 0（SVG/.text.md/print/web 全 0）；VOL.8 16 处（SVG 与 `.text.md` 一致），均为预告/指向（Téléthon 总额、J13/J14 赛果、法国小姐结果、12 月 9 日参议院投票、灯光节总结、读者来信），无预写结果 |
| 内部标签扫描 | `.text.md` 与 print 文字层中 « · » 0 处；VOL.7 提及 2 处 |
| ABSTRACT.txt | 一行荷兰语，无 ASCII 双引号，事实取自本期（Les Bleus 40-34、预算、灯光节、Miss France、第 40 届 Téléthon；150 题、A2–B2、7–13 december 2026） |
| PDF 页数 | print/web 各 8 页 |

## 七、荷兰语讲解层对照小结

- `expl.py` 全部 310 个键与核心版逐项对照：键集合完全相同，无缺键、无多键；注记/词表/框注、家具/桥接/标题/侧栏逐项读过。
- 除 fix1 六项、Q58 同步三项与 Q117 同步一项（均已落地，见 §二）外，其余荷兰语译注均忠实：g1–g6 词条、m_*/n_* 简析、gp1–gp8 语法点、桥接指令、家具串、日程栏、读者园地、VOL.8 预告均与法语原文/核心版对应，无新增事实、无漏译；与核心版完全相同的印出注记仅 #17 `(tu → vas)`、#104 `(mettre → met)`、#146 `(21 h 10)` 三条，均为语言中立内容（法语变位/时间值）；`stem_e1`–`stem_e5` 为冻结法语原文照用。
- 宽松释义逐项核对，均忠实于核心版法语原释，非本版新增：« une couronne — de prijs » 对核心 « une couronne — le prix »；« une étoile — een ster die schittert » 对核心 « un astre qui brille »；« une danse — passen op muziek » 对核心 « des pas en musique »；« un élève — een kandidaat van de school » 对核心 « un candidat de l'école »；« une œuvre — een schepping » 对核心 « une création »。
- 讲解层逐项抽查无错：« un essai : vijf punten bij rugby »（try 五分）、« une pénalité : een trap die drie punten waard is »、« un préavis : een aankondiging vóór een staking »、« un quintuplé : vijf doelpunten van één speler »、« un tour principal : de tweede fase van een toernooi »、« le 49.3 : een artikel van de Grondwet »、« De doorgehaalde prijs moet de laagste van de laatste dertig dagen zijn »（欧盟规则正确）、P2/P3/P6 日程栏与 VOL.8 预告荷兰语译注均与法语原文一致。

## 八、日期核验（`date -d`，Europe/Paris，本轮重跑）

2026-11-16 周一、11-18 周三、11-20 周五、11-22 周日、11-26 周四、11-28 周六、11-29 周日、12-01 周二、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-17 周四、12-18 周五、12-19 周六、12-20 周日、2027-01-03 周日、2027-01-04 周一、2027-02-06 周六、2027-04-18 周日——与本版全部星期标注一致（P1/P2 日程、P3 灯光节、P4 J14 与手球、P5 Star Academy 与 3% 税投票日、P6 日历、P7 金句、Q11–14/Q109、Q119 三项星期；另核：2026−1920=106 年与 P1 图注 « 106 ans » 一致；J12 比赛日 11 月 27–29 日与 psg.fr 官方赛程一致）。

## 九、已知裁决与非阻塞项（不重议）

- Q58 canonical 为 Lille（14:22 裁决）；本轮内部一致性重验通过（见 §三）。
- Q99 PRINT_NOTES 设计（121/150）：P8 印出注记 121/150，29 题无括号注记但答案全部印出，与核心版一致，非缺陷。
- P8 最小 10.875pt 为 SOP §1.1 第 4 步让步（≥9.75pt 下限、未达 11.25pt 目标），同前轮，不列为问题。
- 上一任 round3（10:54–10:55）的门禁日志（`r3` 后缀）与本轮独立重跑（`r3b` 后缀）结果逐项一致；本轮结论以 `r3b` 独立重跑为准。

## 十、结论

**定稿。** 本轮为 Q117 同步后重做的一整轮全量校对，产品零问题：Q117 五层核验全过（`jeudi 26` 各层在位、`mercredi 26` 各层为 0、答案键 B 未变、Q119 未动、26 日确为周四、决赛确为 29 日且经外部四源新鲜核实）；Q58 正确（J11 Marseille 2–3 Le Mans 与 P4 J12 赛果表不同轮次，不列为问题）；KIT §四已更正为同步后值；150 题答案键本身 0 错（Q150 为开放写作题）；其余事实、日期、编号、文字层、字号、冻结差分均通过；occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL；8 张卡逐版目检干净。

按 SOP §8.4，本轮为一整轮全量校对零问题，本版达到定稿标准，可交付。
