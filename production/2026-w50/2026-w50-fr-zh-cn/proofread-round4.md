# W50 fr-zh-cn 第四轮校对报告（round4）

- **结论：定稿（零问题）**
- **实际轮次：round4**——盘上已存在 `proofread-round1/2/3.md`，按“最新+1”规则本轮为 round4；scratch 目录随之为 `scratch-fr-zh-cn-round4/`。
- **版别**：fr-zh-cn（法语核心 + 简体中文讲解层）
- **刊期**：2026-12-07 – 2026-12-13，VOL 7（`tables.py vol 2026-w50` 本轮重核：vol 7）
- **校对**：第四轮完整校对（round4，全量重做；fix5 同步后产物）
- **校对日期**：2026-12-05
- **校对范围**：`2026-w50-fr-zh-cn.text.md` 全文（1097 行，150 题）、8 张 SVG、cards/*.png 8 张、print/web 双 PDF
- **核验对象指纹**（本轮独立实测，与 SYNC-LOG.md fix5 节一致）：
  - print：`La-Lucerna-VOL7-fr-zh-cn.pdf`，12,487,194 字节，SHA-256 `ef81c22c3938ab972757c3eae9eed6a91833784469a8521db36f73173724998f`
  - web：`La-Lucerna-VOL7-fr-zh-cn-web.pdf`，1,500,651 字节（< 7 MB），SHA-256 `d39747aad27de0d61ba8252cb578533522316e5e6e3d15bee8e3ce6c3ed71a70`
  - .text.md：`2026-w50-fr-zh-cn.text.md`，49,779 字节，1097 行，SHA-256 `edb1ed39ae53f4eac16a84038ae824f3143ee9d73f8600f5d5679a5e71090703`
- 本轮只读核验，未改动任何版文件（版文件 mtime 仍为同步时 07:13–07:14 UTC；`find -newermt 2026-12-05 07:18` 仅见 SYNC-LOG.md 07:18:51，系同步员本人最后一次写日志）。未 import 任何 content*.py，未取锁，未跑 lint --write，未碰 rebase 状态，未渲染（只读卡面与既有 PDF）。按 SOP §8.4，一整轮全量校对零问题即定稿。

## 问题清单（0 项）

本轮全量校对**零问题**。round3 唯一问题 P1（核心 :115/:193 漂移）已由 fix5 同步消除，见下节；其余各轮已裁决项本轮重申无变化。

## round3 P1 复核：已消除（fix5 五层落地）

- **核心漂移消除**：`diff` 本版 vs 核心 `content8.py` / `content12.py` / `content56.py` 三文件均逐字节相同（rc=0）。round3 的两处旧句已不在任何产品层。
- **audit-freeze-diff v2 本轮独立重跑：PASS**——326 条冻结字面，changed 0；new digit tokens []；unexplained []（日志 `audit-freeze.log`）。round3 的 FAIL 已转为 PASS。
- **fix5 五层核验**（复用 E-B2 的 `verify_fix5.py`，本轮重跑，VERIFY-OK，日志 `verify-fix5.log`）：

| 检查 | 源码 | SVG | print | web | .text.md |
|---|---|---|---|---|---|
| T1 新串 `achètent des lumignons au marché de Noël` | 1 | 1 | 1 | 1 | 1 |
| T2 新串 `on présentait les candidates de Miss France et les équipes du derby` | 1 | 1 | 1 | 1 | 1 |
| 旧串 `donnent au Téléthon` / `J'ai donné au 36 37` / `vendaient des gâteaux` | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| `36 37`（仅正确日期句内） | — | — | 2 | 2 | 2 |

  - `36 37` 剩余两处均在正确 Téléthon 日期句内（P2 正文“Pour donner, on appelle le 36 37.”与“LA SEMAINE EN CHIFFRES”栏“un numéro à retenir, le 36 37”，均指 12 月 4–5 日募捐），无残留问题。
  - Q125–129 键 A/B/A/A/A 三层一致；范文词数：本轮字母词元口径 90 词，核心 FIX5-LOG 口径 96 词（省音词按两词计），两种口径均在 80–100 内。
  - freeze diff 拉丁新增串由 round3 的 268 回到 257（与 Q117 期同值），p8 的 +11 旧句片段已消失；CJK 新增 2628 与 fix4 态同值。
- **B4 层面**：核心新句恰好改写了 B4 所涉的两处（12 月 12 日场景中向 Téléthon 捐款）——C 节阅读文下午句现为圣诞市场买灯笼、范文晨句现为看电视介绍法国小姐候选人与德比球队，B4 在范文/阅读文层面的抵触已消除。P7 读者来信编者示例一处未动（看电视灯光、跟德比、看法国小姐，无 Téléthon 捐款情节），B4 仍记为已知接受项、非阻塞（见裁决项）。

## fix4（F7/F8）+ Q117 五层逐项核验（本轮重跑，全部在位）

复用 round3 的 `verify_fix.py` 本轮重跑（日志 `verify-fix4.log`）：Q117 旧 `mercredi 26` 五层全 0、新 `jeudi 26` 各 4、`C. jeudi 26` 各 2；F7 旧 `rétablie par le Sénat` / `refusée par les députés` 全 0、新 `annulée par le Sénat` / `défendue par les députés` 各 1（print/web 整串计 0 系折行所致，片段 `défendue`、`par les députés` 各 1，与 round3 同结论）；F8 旧 `471,60`（含裸 `471`）全 0、新 `340 euros` / `Cofidis / CSA de novembre 2026` 各 1；Q119 A `mercredi 18` 未动 1 处。附录 distinct Q 号 149（缺 150 开放题，预期内）；TO-FILL 0；VOL.8 ×16。

## 150 题逐题重推（独立重推，非机械比对）

方法与 round3 同：每题从题干 + 正文/图表独立推导答案，再与 P8 答案键比对；配对题逐对核对字母键与定义顺序；改写/改错题逐句重写。**150 题答案键全部重推一致**；题号 1–150 连续，无缺号、无重号。

- **P1（1–10）**：1. 40（40-34）✓；2. Attissogbe ✓；3. treize ✓；4. 26 ✓；5. 201 ✓；6. 33（九场比分 1+7+4+3+5+2+2+5+4=33，本轮重加）✓；7. B ✓；8. B ✓；9. C（5 buts）✓；10. B（13e journée 4–6 déc.）✓。
- **P2（11–25）**：11. lundi / 12. mardi / 13. mercredi / 14. dimanche ✓；15. Le Smic va augmenter ✓；16. Nous allons fêter Noël ✓；17. Tu vas prendre le train ✓；18. Vous allez visiter Lyon ✓；19. B（1 501,94 €）✓；20. A ✓；21. C ✓；22–25 配对 a/b/c/d 与定义一一对应 ✓。
- **P3（26–43）**：26. Vrai / 27. Faux（5 日开幕非 4 日）/ 28. Vrai / 29. Faux（烛光上山 8 日非 5 日）/ 30. Vrai ✓；31. 27 / 32. 19 / 33. 12 / 34. 9 ✓；35. La fête ne commence jamais avant le 5 décembre ✓；36. Le cinéma ne sort jamais de films le lundi ✓；37. La Fête des Lumières n'est pas une fête d'été ✓；38. Lyon / 39. 8 / 40. 2 h 12 / 41. gratuite / 42. 2 / 43. 38 ans ✓。
- **P4（44–61）**：44. A / 45. B / 46. A / 47. B（12 日星期六）/ 48. A ✓；49–52 配对 a/b/c/d ✓；53. plus vite / 54. plus grand / 55. moins longue ✓；56. 29 / 57. Lens / 58. Le Mans（J12 Le Mans–Lille 2-1；题干「Lille a perdu contre ___, le promu.」卡面在位，与 Q58 fix2 同步后一致）/ 59. Paris FC / 60. 14e / 61. Katowice ✓。
- **P5（62–78）**：62. B / 63. B（学员投票淘汰 Ydriss，4 票对 2 票）/ 64. B（3%）/ 65. A / 66. C（11 日星期五）✓；67. samedi / 68. comédie musicale / 69. Soprano / 70. 10 / 71. comparer / 72. aller ✓；73–76 配对 a/b/c/d ✓；77. le prime / 78. 21 h 10 ✓。
- **P6（79–96）**：79. B / 80. B（458–0）/ 81. B（18 nov.）/ 82. B（9 déc.）/ 83. B（26 nov.）/ 84. C（18 avr. 2027）✓；85–88 配对 a/b/c/d ✓；89. plus long / 90. moins simple / 91. aussi important ✓；92. a échoué / 93. ont adopté / 94. va / 95. peut / 96. 18 avril 2027 ✓。
- **P7（97–108）**：97. a gagné / 98. s'illumine / 99. choisir / 100. seront / 101. plus âgée / 102. vote（虚拟式）/ 103. échouait（si + 未完成过去时）/ 104. met ✓；105. La France a gagné le titre. / 106. Le Sénat vote mercredi. / 107. Il est prévu que le Sénat vote le budget. / 108. La Fête des Lumières commence samedi 5 décembre. ✓。
- **P8（109–150）**：109. lundi / 110. Lyon / 111. résultats / 112. goûté / 113. propose（Le cinéma 单数）/ 114. aimé（avoir + 无前置宾语不配合）/ 115. jouent / 116. écrit ✓；117. B / 118. A / 119. C / 120. B（irais）/ 121. A（semble）/ 122. B（jouent）/ 123. A / 124. B（5 déc.）✓；125. A（短文晨句“ils lisent le journal”）/ 126. B（新句“ils vont voir les lumières de Lyon”）/ 127. A（“ils préparent les cadeaux de Noël”）/ 128. A（“lundi, c'est l'école”）/ 129. A（星期一回学校）✓——Q125–129 均可由新短文直接推出，键未动且仍成立；130. Le texte va revenir à l'Assemblée lundi. / 131. Si tu venais samedi, tu verrais les lumières. / 132. Elle a goûté le vin chaud à Lyon. / 133. Selon moi, la semaine est bien remplie. / 134. Il est prévu que le Sénat vote le budget. ✓；135. Regarder une finale, c'est déjà apprendre le français. / 136. Il court plus vite que son frère. / 137. Nous suivons la commission mixte depuis lundi. / 138. Ce soir, nous allons préparer nos affaires. / 139. On ne connaît pas encore les résultats. ✓；140–144 配对 a/b/c/d/e ✓；145. quelle heure / 146. 21 h 10 / 147. un téléphone / 148. devant la / 149. prime ✓；150. 开放式，范文 90/96 词（两种口径均在 80–100 内），内容含灯光、德比、法国小姐三要点 ✓。
- **Q145–149 对话复核**：「Tu regardes le prime samedi ? — Oui, la Star Academy. — Il commence à quelle heure ? — À 21 h 10. — Tu as un téléphone ? — Oui, pour voter. — On se retrouve devant la télévision ? — Oui, à 21 heures. Bon prime !」——「Oui」答是非提议、时间作补充信息，口语自然；21h 碰头、21h10 开场合理。**不列为问题**（与 round2/round3 同结论）。
- **新范文逐句语法核查**：「Samedi 12 décembre, je me suis levé tard」复合过去时 être 配合默认阳性（叙述人性别未指定）✓；「on présentait les candidates de Miss France et les équipes du derby」未完成过去时、复数配合 ✓；「nous avons marché jusqu'à la place Bellecour」「J'ai vu les lumières, les lumignons, les étoiles」「nous avons regardé Miss France」「J'ai noté les mots nouveaux」「je suis retourné à l'école」变位与配合全对 ✓；末句套用 P1 金句「gagner, voter, s'illuminer, choisir」✓。
- **新阅读短文逐句语法核查**：「ils lisent le journal」「ils vont voir les lumières de Lyon et achètent des lumignons au marché de Noël」「ils préparent les cadeaux de Noël」「les enfants dorment tôt」现在时变位与复数配合全对 ✓；“le matin”两句连用为文体重复，非错误。

## 事实与日期星期核验

- **日期星期**：`date -d`（Europe/Paris）逐项核对——2026-11-16 星期一、11-18 星期三、11-20 星期五、11-22 星期日、11-26 星期四、11-28 星期六、11-29 星期日、12-01 星期二、12-03 星期四、12-04 星期五、12-05 星期六、12-06 星期日、12-07 星期一、12-08 星期二、12-09 星期三、12-10 星期四、12-11 星期五、12-12 星期六、12-13 星期日、12-17 星期四、12-18 星期五、12-19 星期六、12-20 星期日、2027-01-03 星期日、2027-01-04 星期一、2027-02-06 星期六、2027-04-18 星期日、2027-05-02 星期日——与版内标注全部一致；另 `.text.md`「星期 + 日 + 月份」三元组机械扫查 47 组，0 错配。Q117 A（dimanche 22）、B（dimanche 29）、C（jeudi 26）与 Q119（lundi 16 / mercredi 18 / jeudi 26）星期全对。
- **数字自洽**：法甲 J12 九场比分逐场加总 33 球（1+7+4+3+5+2+2+5+4）；Smic 1 501,94 − 1 477,93 = 24,01；natalophobie 3 600/110 ≈ +3 200%，67 表述 350→12 300 ≈ +3 400%；日程表 9 行（23 oct. 115–1 / 4 nov. 458–0 / 18 nov. 201–124 / 26 nov. CMP 失败 / 29 nov. 194–119 / 7 déc. / 9 déc. / 17 déc. / 18 avr. 2027）与 Q79–84 全对；201–124、115–1、458–0、194–119、29/23/21/21 积分、27 件作品、31 名候选人、16.5/20 版内自洽。
- **目录与跨版引用**：P1 目录 p.2–p.8 与实际版面一致；「见第4版/第6版/第8版」等跨版引用均对；下期预告（Téléthon 总额、13/14 轮赛果、法国小姐得主、12 月 9 日参院投票、灯光节总结）与 VOL.8 待兑现事项一致；P1「第13轮赛果见 VOL.8」与 P4 一致。
- **级别徽章**：P1 A2、P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2/B1/B2 分栏、P8 综合，与 SOP §4 一致；题号旁徽章与题面难度无错配。
- **P7 金句**：八句逐字核对原文一致（本轮以 `.text.md` 全文计数复核，每句在全文中出现 ≥2 次：文章原句 + P7 金句栏/工具箱）——P1 橄榄球首句、P3 灯光节首句、P1「Une semaine en quatre temps」、P4「Les résultats seront dans le VOL.8.」、P5 Mandy Goudal 句、P6「Il est prévu que…」、P6「Si la commission…」、P3「Depuis, chaque 8 décembre…」——全部逐字出自本期文章。

## 中文讲解层对照（Nota 词全核）

- 全部译注、词表、题干说明、答案简析逐项对照法语正文：释义准确，无错译、无张冠李戴（B1、B2、O-1 已修项在位）。
- 词表逐项核对：节日词汇、足球单词、电视词汇、P6 单词——中法对应无误，唯 `une bougie — 小火苗` 释义欠准，见观察项（非问题）。
- 译注中的主题相关标准术语（如 P2「une revalorisation 上调」「un coup de pouce 额外补助」、P4「un quintuplé 一人独进五球」、P5「nommé 被提名离开」）释义准确，与正文主题直接相关。
- 讲解层数字与正文一致：1 501,94 €、24,01 €、340 €、2 h 12、38 岁等均与法文一致；Q126 答案注记「下午出门去看灯光」与新短文一致。
- 读者来信框已明确标明编辑部示例（「付印时未收到读者来稿，因此本文为编辑部示例，已明确标明—不是读者来信」），无冒充读者来信问题。
- ABSTRACT.txt 在版，读者母语单行摘要，含刊名、目标语名、A2–B2、150 题与本期真实主题（橄榄球 40-34、预算、灯光节、法国小姐、第 40 届 Téléthon），无模板套话。

## 裁决项（本轮重申，不列为问题）

- **Q58 通过**：题干现为「Lille a perdu contre ___, le promu.」，答案键 Le Mans；J12（Le Mans–Lille 2-1）与 P4 辩论句「Le Mans peut-il rester en Ligue 1 après sa victoire contre Lille ?」一致，无矛盾。
- **Q99 设计**：Q99 不在 PRINT_NOTES，P8 只印「99. choisir」，属设计，不得列为问题（本轮确认 P8 卡面如此）。
- **B4 已知接受、非阻塞**：P7 编者示例一处 12 月 12 日场景（电视看灯光、跟德比、看法国小姐）与灯光节（12 月 5–8 日）的时间关系仍为低严重度创意文本内部一致性问题，不在事实框与答案键内；核心 round4 已对同一文本 0 问题定稿，fr-en/fr-de/fr-es/fr-it 四版 round2 同样通过。**B4 记为已知接受项，仅填数轮因其他原因重渲染 core-fr 时方可顺带改写；本轮不以 B4 阻定稿。**（fix5 已消除 B4 在 P8 阅读文与范文两处的抵触，见上节。）

## 机械门禁（本轮独立重跑，日志见 scratch-fr-zh-cn-round4）

| 门禁 | 结果 |
|---|---|
| freeze baseline（8/8 SVG 字节一致） | ✅ 8/8 OK（重跑构建逐字节一致；shipped core SVG 未被改动；p1 `d575736207300191`、p2 `98afe135622f0096`、p3 `ff04f1ef2405ccf0`、p4 `4685c84dc455e22f`、p5 `90c8aae5bfac2ee8`、p6 `0b0bc5fce6084182`、p7 `35ae48678a7a8b82`、p8 `3c7977deeb074df7`） |
| freeze diff（核心 vs 本版） | ✅ 通过；新增 CJK 2628（与 fix4 态同值）；新增拉丁串 257（round3 的 268 回落，p8 旧句片段已消失） |
| p8 extract | ✅ 121/150（joined 解析），与核心同一集合 |
| p8 compare | ✅ CLEAN（missing=[]，extra_count=0，keydiff=[150]——150 为开放式写作题，属预期） |
| occlusion_audit | ✅ 0 flags（自测通过，6 类 planted 均触发，干净对照静默） |
| boxtitle_check | ✅ 40 标题、384 正文行，0 DEFECT、0 OBSERVE、0 marginal |
| spill_sweep | ✅ 33 boxes、128 candidates，0 SPILL、128 OBSERVE（首条仍为 `[observe] 'que lui.'`，与旧版同） |
| sweep（right>1890 或 y>2690） | ✅ 0 flags |
| audit_freeze_diff v2 | ✅ **PASS**（326 条冻结字面，changed 0；new digit tokens []；round3 P1 已消除） |
| print/web 文字层 | ✅ pdftotext plain 各 50,008 字节、-layout 各 105,429 字节，逐字节一致（plain 字符 43,173） |
| P8 最小字号 | ✅ print 与 web 均为 11.25pt（898 spans；低于 11.25 者 0，低于 9.75 者 0），= SOP §1.1 目标 |
| .text.md 附录 | ✅ distinct 149/150（缺 150 开放题，预期内）；TO-FILL 0；VOL.8 ×16 |
| 刊期/期号 | ✅ `tables.py vol 2026-w50` = vol 7；8 页；ABSTRACT.txt 在版 |

## 卡面目检（8 张 PNG 逐张看过）

- **P1**：干净。刊头、头条、译注框、LES DATES、目录、QUIZ ÉCLAIR 均无溢出、无遮挡、无页脚侵入；橄榄球队 1920 照片 + 图注完整。
- **P2**：干净。F8 新句「Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.」完整无溢出；Bruegel 图 + 图注完整；DIRE LA DATE 表 7 行星期–日期–中文全对；练习区无溢出。
- **P3**：干净。Méliès 图 + 图注完整；LES MOTS DE LA FÊTE、ZOOM、DATES À RETENIR 均无溢出。
- **P4**：干净。Q58「Lille a perdu contre ___, le promu.」印出无误；LE DÉBAT 辩论句与 Q58 一致。
- **P5**：干净。OÙ SORTIR 框末句「电影、灯光、足球：同周三场出游。」无孤字标点；Chéret 图 + 图注完整。
- **P6**：干净。F7 新句「…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.」完整无重叠；注记「注｜prévu 预定，未实现　décidé 已定，结果已知。」无孤字标点；日程表 9 行齐全。
- **P7**：干净。「语法｜四个不定式」标签在卡面确认；Q99 题干只印填空无注记；读者来信框末句无孤字标点；下期预告框完整。
- **P8**：干净。C 节阅读短文新句「…ils vont voir les lumières de Lyon et achètent des lumignons au marché de Noël.」与范文新句「…on présentait les candidates de Miss France et les équipes du derby.」在卡面完整、无溢出、无重叠；Q117 三个选项印出清晰（A. dimanche 22 / B. dimanche 29 / C. jeudi 26）；Q119 三项在位；答案区 Q72、Q126 注记在卡面确认；范文框与 Atget 图完整；页脚无侵入。

## 观察项（非问题，不阻定稿）

- **O-1**（沿用 round3）：P3 词表 `une bougie — 小火苗`——bougie 本义为蜡烛，释义“小火苗”不够准（小火苗是 la flamme）。三轮前已通过、释义风格一贯为意译，故不列为问题；建议下次核心修订时改为“蜡烛”。
- **O-2**（沿用 round3）：P8 答案区 Q103 注记“（条件式动词变位：reprendrait）”易误读——键 échouait 是 si 从句的未完成过去时，reprendrait 才是主句条件式；键本身正确，建议下次改为“（si + 未完成过去时：échouait；主句条件式：reprendrait）”。
- **O-3**：范文词数口径说明——本轮字母词元口径 90 词，核心 FIX5-LOG 口径 96 词（省音词按两词计），两种口径均在 80–100 要求内，非差异。

## 工作日志

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-zh-cn-round4/`（`work-log.md`、`run_gates.sh`、`verify_fix5.py`、`verify_fix4.py` 及各门禁日志：freeze.log、freeze-diff.log、freeze-diff-strict.log、p8-extract.log、p8-compare.log、occlusion.log、boxtitle.log、spill.log、sweep.log、audit-freeze.log、textlayer.log、p8-fontsize.log、verify-fix5.log、verify-fix4.log、gates-run.log）。freeze-out 构建副本（28M，可复现）门禁通过后已删除。
