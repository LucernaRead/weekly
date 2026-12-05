# W50 fr-zh-cn 第二轮校对报告（round2）

- **结论：未定稿 + 1 问题**
- **版别**：fr-zh-cn（法语核心 + 简体中文讲解层）
- **刊期**：2026-12-07 – 2026-12-13，VOL 7（`tables.py vol 2026-w50` 核实：vol 7）
- **校对**：第二轮完整校对（round2，全量重做；fix1 后产物）
- **校对日期**：2026-12-01
- **校对范围**：`2026-w50-fr-zh-cn.text.md` 全文（1097 行，150 题）、8 张 SVG、cards/*.png 8 张、print/web 双 PDF
- **核验对象指纹**（已逐一复核，与任务简报一致）：
  - print：`La-Lucerna-VOL7-fr-zh-cn.pdf`，12,487,019 字节，SHA-256 `f3e8db025df957be2fc29c9c3ecd943ca0cf273a5a91f38d6dcecef4005b0f2d`
  - web：`La-Lucerna-VOL7-fr-zh-cn-web.pdf`，1,500,486 字节（< 7 MB），SHA-256 `1d19e87de83063dcc59a4a5a7bcf34b645da36193ce7f956b9ca609b5656a40c`
  - .text.md：`2026-w50-fr-zh-cn.text.md`，49,741 字节，1097 行，SHA-256 `efa347abe2e8dd6d760c743f7abe6c1e3360f9550e38f78fdb860d83ea903d1f`
- 本轮只读核验，未改动任何版文件。按 SOP §8.4，1 个问题须修构建源 → 整期重渲染 → 再做一轮全量校对后方可定稿。

## 问题清单（1 项）

### P1（低严重度 · 已印出）—— Q117 干扰项 C 星期错误

- **位置**：P8 选择题 Q117（`.text.md:989`、p8 SVG 与 print/web 双 PDF 均已印出，P8 卡面可见）。
- **题面**：「117. La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. mercredi 26」；答案键 B（dimanche 29）正确，无误。
- **证据**：2026 年 11 月 26 日是**星期四**（`date -d`，Europe/Paris 核实；本版自身在 P1、P5、P6 共 5 处正确写作「jeudi 26 novembre」/「Jeudi 26 novembre」，print PDF 全文检索：小写 2 处、大写 3 处）。干扰项 C 写「mercredi 26」与本版自身日期标注直接矛盾。
- **定性**：干扰项星期错配；答案键与正文事实均无误，不影响作答与评分。属 SOP §8.2「日期星期」核验项下的真实错误，故列为问题；严重度低，修复极小。
- **修复指向**：核心层 Q117 选项 C 由「mercredi 26」改为「jeudi 26」（仍为错误答案——决赛是 29 日——但星期正确；与 Q119 干扰项「lundi 16 / mercredi 18 / jeudi 26」三项星期全对的写法一致）。此题在核心层，须核心改 + 各 fan-out 版重渲染。
- **核查方法**：全版星期–日期机械扫查——101 组「星期 + 日 + 月份」全对；8 组缩写「lun./mar./… + 日 + 月」全对（「dim. 3 jan.」按 2027 年核为星期日，与正文「jusqu'au 3 janvier 2027」一致）；裸「星期 + 日」选项逐项核对，Q117 A（dimanche 22，11 月 22 日星期日 ✓）、B（dimanche 29，11 月 29 日星期日 ✓）正确，仅 C 错误。Q119 三项（lundi 16 / mercredi 18 / jeudi 26）星期全对。

## fix1 五处逐项核验（全部落地）

| 项 | 核验结果 |
|---|---|
| B1（expl.py:135 box_senat） | ✅ 已落地。P6 SVG 与 P6 卡面：「« Le texte part en commission mixte. » — 法案送交混合委员会。」；.text.md:765 同文。P2「12月7日星期一 — 社保法案回国民议会」正确用法未动（P2 SVG 仍为「法案回国民议会；法国—法罗群岛（手球）」，卡面确认）。 |
| B2（expl.py:270 n_fill5f） | ✅ 已落地。P8 答案区 Q72 注记为「去 Futuroscope 看法国小姐晚会」（.text.md:1078；P8 SVG 分段排版「72. aller (去 / Futuroscope / 看法国小姐晚会）」，P8 卡面确认；「去电影院看场电影」全 SVG 0 处）。 |
| B3（expl.py:289 n_gp3） | ✅ 已落地。源码「四个不定式：choisir」；全 SVG「四个时态」0 处；P7 语法标签「语法｜四个不定式 — gagner, voter, s'illuminer, choisir.」卡面确认；P8 仍只印「99. choisir」，无注记（设计，见下）。 |
| O-1（expl.py:316 n_read2） | ✅ 已落地。P8 Q126 注记「下午出门去看灯光」（.text.md:1093、P8 SVG 1 处、P8 卡面确认；「晚上出门去看灯光」0 处）。 |
| O-2（五处孤字标点） | ✅ 已落地，0 处。SVG 文本节点扫查：仅存的两处单字标点节点均非独占一行——P1「。」紧跟同行「第13轮赛果见 VOL.8」句末、P8「：」夹在同行「97. a gagné (passé composé：a gagné)」句中，均为字体分段所致，卡面目检无孤字标点。五处原位复核：P4 译注框、P5「OÙ SORTIR」框（「电影、灯光、足球：同周三场出游。」）、P6 注记（「注｜prévu 预定，未实现　décidé 已定，结果已知。」）、P7 读者来信框（「编辑部说明：付印时未收到读者来稿，因此本文为编辑部示例，已明确标明—不是读者来信。」）卡面均干净。 |

## 裁决项（本轮重申，不列为问题）

- **Q58 通过**：题干「Marseille a perdu contre ___, le promu.」答案键 Le Mans；J11（2026-11-22，Marseille 2–3 Le Mans）与 J12 表（Le Mans–Lille 2–1）为不同轮次，无矛盾。`audit_freeze_diff v2` 本轮 PASS（见门禁表），round1 所述核心 SVG 陈旧问题已不存在。
- **Q99 设计**：Q99 不在 PRINT_NOTES，P8 只印「99. choisir」，属设计，不得列为问题（本轮确认 P8 卡面如此）。
- **B4 已知接受、非阻塞**：P8 阅读文、P8 范文 Q150、P7 编者示例三处 12 月 12 日场景与 Téléthon（12 月 4–5 日）/灯光节（12 月 5–8 日）抵触属实，但为低严重度创意文本内部一致性问题，不在事实框与答案键内；核心 round4 已对同一文本 0 问题定稿，fr-en/fr-de/fr-es/fr-it 四版 round2 同样通过。**B4 记为已知接受项，仅填数轮因其他原因重渲染 core-fr 时方可顺带改写；本轮不以 B4 阻定稿。**（本轮唯一阻定稿项是上文 P1。）

## 150 题逐题重推（独立重推，非机械比对）

方法：每题从题干 + 正文/图表独立推导答案，再与 P8 答案键比对；配对题逐对核对字母键与定义顺序；改写/改错题逐句重写。**除 Q117 干扰项 C（见 P1，答案键 B 正确）外，150 题答案键全部重推一致**；题号 1–150 连续，无缺号、无重号。

- **P1（1–10）**：1. 40（40-34）✓；2. Attissogbe ✓；3. treize ✓；4. 26 ✓；5. 201 ✓；6. 33 ✓；7. B ✓；8. B ✓；9. C（5 buts）✓；10. B（13e journée 4–6 déc.）✓。
- **P2（11–25）**：11. lundi / 12. mardi / 13. mercredi / 14. dimanche（7–13 日星期逐一核对）✓；15. Le Smic va augmenter ✓；16. Nous allons fêter Noël ✓；17. Tu vas prendre le train ✓；18. Vous allez visiter Lyon ✓；19. B（1 501,94 €）✓；20. A ✓；21. C ✓；22–25 配对 a/b/c/d 与定义一一对应 ✓（don—捐款；lumignon—小烛灯；se rétracter—购买后改变主意；la pluie verglaçante—结冰雨）。
- **P3（26–43）**：26. Vrai / 27. Faux（5 日开幕非 4 日）/ 28. Vrai / 29. Faux（烛光上山 8 日非 5 日）/ 30. Vrai ✓；31. 27 / 32. 19 / 33. 12 / 34. 9 ✓；35. La fête ne commence jamais avant le 5 décembre ✓；36. Le cinéma ne sort jamais de films le lundi ✓；37. La Fête des Lumières n'est pas une fête d'été ✓；38. Lyon / 39. 8 / 40. 2 h 12 / 41. gratuite / 42. 2 / 43. 38 ans ✓。
- **P4（44–61）**：44. A / 45. B / 46. A / 47. B（12 日星期六）/ 48. A ✓；49–52 配对 a/b/c/d ✓；53. plus vite / 54. plus grand / 55. moins longue ✓；56. 29 / 57. Lens / 58. Le Mans / 59. Paris FC / 60. 14e / 61. Katowice ✓。
- **P5（62–78）**：62. B / 63. B（学员投票淘汰 Ydriss）/ 64. B（3%）/ 65. A / 66. C（11 日星期五）✓；67. samedi / 68. comédie musicale / 69. Soprano / 70. 10 / 71. comparer / 72. aller ✓；73–76 配对 a/b/c/d ✓；77. le prime / 78. 21 h 10 ✓。
- **P6（79–96）**：79. B / 80. B（458–0）/ 81. B（18 nov.）/ 82. B（9 déc.）/ 83. B（26 nov.）/ 84. C（18 avr. 2027）✓；85–88 配对 a/b/c/d ✓；89. plus long / 90. moins simple / 91. aussi important ✓；92. a échoué / 93. ont adopté / 94. va / 95. peut / 96. 18 avril 2027 ✓。
- **P7（97–108）**：97. a gagné / 98. s'illumine / 99. choisir / 100. seront / 101. plus âgée / 102. vote（虚拟式）/ 103. échouait（未完成过去时）/ 104. met ✓；105. La France a gagné le titre. / 106. Le Sénat vote mercredi. / 107. Il est prévu que le Sénat vote le budget. / 108. La Fête des Lumières commence samedi 5 décembre. ✓。
- **P8（109–150）**：109. lundi / 110. Lyon / 111. résultats / 112. goûté / 113. propose（Le cinéma 单数）/ 114. aimé（avoir + 无前置宾语不配合）/ 115. jouent / 116. écrit ✓；117. B / 118. A / 119. C / 120. B（irais）/ 121. A（semble）/ 122. B（jouent）/ 123. A / 124. B（5 déc.）✓；125. A / 126. B / 127. A / 128. A / 129. A ✓；130. Le texte va revenir à l'Assemblée lundi. / 131. Si tu venais samedi, tu verrais les lumières. / 132. Elle a goûté le vin chaud à Lyon. / 133. Selon moi, la semaine est bien remplie. / 134. Il est prévu que le Sénat vote le budget. ✓；135. Regarder une finale, c'est déjà apprendre le français. / 136. Il court plus vite que son frère. / 137. Nous suivons la commission mixte depuis lundi. / 138. Ce soir, nous allons préparer nos affaires. / 139. On ne connaît pas encore les résultats. ✓；140–144 配对 a/b/c/d/e ✓；145. quelle heure / 146. 21 h 10 / 147. un téléphone / 148. devant la / 149. prime ✓；150. 开放式，范文实测 97 词（80–100 要求内，逐词数过）✓。
- **Q145–149 对话复核**：「Tu regardes le prime samedi ? — Oui, la Star Academy. — Il commence à quelle heure ? — À 21 h 10. — Tu as un téléphone ? — Oui, pour voter. — On se retrouve devant la télévision ? — Oui, à 21 heures. Bon prime !」——「Oui」答是非提议、时间作补充信息，口语自然；21h 碰头、21h10 开场合理。**不列为问题**。

## 事实与日期星期核验

- **日期星期**：`date -d`（Europe/Paris）逐项核对——2026-11-18 星期三、11-22 星期日、11-26 星期四、11-28 星期六、11-29 星期日、12-01 星期二、12-03 星期四、12-04 星期五、12-05 星期六、12-06 星期日、12-07 星期一、12-08 星期二、12-09 星期三、12-10 星期四、12-11 星期五、12-12 星期六、12-13 星期日、12-17 星期四、12-18 星期五、12-19 星期六、12-20 星期日、2027-01-03 星期日、2027-01-04 星期一、2027-02-06 星期六、2027-04-18 星期日、2027-05-02 星期日——与版内标注全部一致，**除 Q117 干扰项 C 一处**（见 P1）。
- **事实**：round1 已逐项以公开来源核实的关键事实（橄榄球决赛 40-34、法甲 J12 九场比分与 33 球、Smic +1.6% 至净 1 501,94 €、预算/CMP 时间线、Star Academy S14、参院 3% 税、Miss France 2027、灯光节 12-05–08、12-09 电影、Astérix 预映、女手欧锦赛、Téléthon 12-04–05 第 40 届、大选民调区间、圣诞市场、natalophobie 研究、礼物预算 €471.60、France–Galles 2027-02-06、欧国联抽签、12-01 行动日）本轮复核版内数字与 round1 结论一致，未发现新增出入；版内数字自洽（201–124、115–1、458–0、194–119、33 球、29/23/21/21 积分、27 件作品、31 名候选人、16.5/20）。
- **目录与跨版引用**：P1 目录 p.2–p.8 与实际版面一致；「见第4版/第6版/第8版」等跨版引用均对；下期预告（Téléthon 总额、13/14 轮赛果、法国小姐得主、12 月 9 日参院投票、灯光节总结）与 VOL.8 待兑现事项一致；P1「第13轮赛果见 VOL.8」与 P4 一致。
- **级别徽章**：P1 A2、P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2/B1/B2 分栏、P8 综合，与 SOP §4 一致；题号旁徽章与题面难度无错配。
- **P7 金句**：八句逐字核对原文一致——P1 橄榄球首句、P3 灯光节首句、P1「Une semaine en quatre temps」、P4「Les résultats seront dans le VOL.8.」、P5 Mandy Goudal 句、P6「Il est prévu que…」、P6「Si la commission…」、P3「Depuis, chaque 8 décembre…」——全部逐字出自本期文章。

## 中文讲解层对照

- 全部译注、词表、题干说明、答案简析逐项对照法语正文：释义准确，无错译、无张冠李戴（B1、B2、O-1 已修项见上）。
- 译注中的主题相关标准术语（如 P2「une revalorisation 上调」「un coup de pouce 额外补助」、P4「un quintuplé 一人独进五球」、P5「nommé 被提名离开」）释义准确，与正文主题直接相关；词表（节日词汇、足球单词、电视词汇）中法对应无误。逐项核对无误，不列为问题。
- 讲解层数字与正文一致：1 501,94 €、24,01 €、3 200%、471,60 €、2 h 12、38 岁等均与法文一致。
- 读者来信框已明确标明编辑部示例（「付印时未收到读者来稿，因此本文为编辑部示例，已明确标明—不是读者来信」），无冒充读者来信问题。

## 机械门禁（本轮独立重跑，日志见 scratch-fr-zh-cn-proof2）

| 门禁 | 结果 |
|---|---|
| freeze baseline（8/8 SVG 字节一致） | ✅ 8/8 OK（重跑构建逐字节一致；shipped core SVG 未被改动） |
| freeze diff（核心 vs 本版） | ✅ 通过；新增 CJK 2631（与 fix1  log 一致；`--strict-cjk` rc=1 属预期，系讲解层中文） |
| p8 extract | ✅ 121/150（joined 解析），与核心同一集合 |
| p8 compare | ✅ CLEAN（missing=[]，extra_count=0，keydiff=[150]——150 为开放式写作题，属预期） |
| occlusion_audit | ✅ 0 flags（自测通过，6 类 planted 均触发，干净对照静默） |
| boxtitle_check | ✅ 40 标题、384 正文行，0 DEFECT、0 OBSERVE、0 marginal |
| sweep_text_overflow | ✅ 0 flags |
| audit_freeze_diff v2 | ✅ PASS（326 条冻结字面零缺失，新增数字 token 0 个；round1 的 FAIL 已消除，核心 SVG 现与源码一致） |
| print/web 文字层 | ✅ pdftotext 逐字节一致，各 43,130 字符 |
| P8 最小字号 | ✅ print 与 web 均为 11.25pt（896 spans），≥ 9.75pt 下限，= SOP §1.1 目标 |
| 孤字标点扫查 | ✅ 0 处独占一行（见 O-2 一节） |
| 刊期/期号 | ✅ `tables.py vol 2026-w50` = vol 7；8 页；ABSTRACT.txt 在版 |

## 卡面目检（8 张 PNG 逐张看过）

- **P1**：干净。刊头、头条、译注框、LES DATES、目录、QUIZ ÉCLAIR 均无溢出、无遮挡、无页脚侵入。
- **P2**：干净。DIRE LA DATE 表 7 行星期–日期–中文全对；练习区无溢出。
- **P3**：干净。Méliès 图 + 图注完整；LES MOTS DE LA FÊTE、ZOOM、DATES À RETENIR 均无溢出。
- **P4**：干净。Q58「Marseille a perdu contre ___, le promu.」印出无误；LE DÉBAT 辩论句与 Q58 一致。
- **P5**：干净。OÙ SORTIR 框末句「电影、灯光、足球：同周三场出游。」无孤字标点；Chéret 图 + 图注完整。
- **P6**：干净。B1 新译注「法案送交混合委员会。」在卡面确认；注记「注｜prévu 预定，未实现　décidé 已定，结果已知。」无孤字标点；日程表 9 行齐全。
- **P7**：干净。「语法｜四个不定式」标签在卡面确认；Q99 题干只印填空无注记；读者来信框末句无孤字标点；下期预告框完整。
- **P8**：干净。Q117 三个选项印出清晰（A. dimanche 22 / B. dimanche 29 / C. mercredi 26——C 项即本轮唯一问题）；答案区 Q72、Q126 新注记在卡面确认；范文框与 Atget 图完整；页脚无侵入。

## 工作日志

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-zh-cn-proof2/`（`work-log.md`、`run_gates.sh` 及各门禁日志：freeze.log、freeze-diff.log、p8-extract.log、p8-compare.log、occlusion.log、boxtitle.log、sweep.log、audit-freeze.log、textlayer.log、p8-fontsize.log）。
