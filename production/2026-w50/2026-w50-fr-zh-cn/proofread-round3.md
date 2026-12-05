# W50 fr-zh-cn 第三轮校对报告（round3）

- **结论：未定稿（1 项问题）**
- **实际轮次：round3**——盘上已存在 `proofread-round2.md`（2026-12-01，Q117 轮），按任务“最新+1”规则本轮为 round3，未覆盖 round2；scratch 目录随之为 `scratch-fr-zh-cn-round3/`。
- **版别**：fr-zh-cn（法语核心 + 简体中文讲解层）
- **刊期**：2026-12-07 – 2026-12-13，VOL 7（`tables.py vol 2026-w50` 核实：vol 7；round2 已核）
- **校对**：第三轮完整校对（round3，全量重做；fix4 同步后产物）
- **校对日期**：2026-12-05
- **校对范围**：`2026-w50-fr-zh-cn.text.md` 全文（1097 行，150 题）、8 张 SVG、cards/*.png 8 张、print/web 双 PDF
- **核验对象指纹**（已逐一复核，与 SYNC-LOG.md fix4 节一致）：
  - print：`La-Lucerna-VOL7-fr-zh-cn.pdf`，12,487,254 字节，SHA-256 `361327b29f38db05a0c201f6d7368eeb8c81bb2509c6177870faf144b5c7b035`
  - web：`La-Lucerna-VOL7-fr-zh-cn-web.pdf`，1,500,712 字节（< 7 MB），SHA-256 `b6b0b1f6dc632398e74b3c0eebf105baa31cdd2ab4163316526f92527fd71f43`
  - .text.md：`2026-w50-fr-zh-cn.text.md`，49,766 字节，1097 行，SHA-256 `49d688a8ba7a7c9dedcd51377fcb24c9f4770721f470549e61306d1a6d332a22`
- 本轮只读核验，未改动任何版文件（`find -newermt 2026-12-05 04:17` 仅见 SYNC-LOG.md / WEEKLY-KIT.md 04:19，系同步员本人更新）。未 import 任何 content*.py，未运行 dump_reg.py，未取锁，未跑 lint --write，未碰 rebase 状态。按 SOP §8.4，1 个问题须裁决/修构建源 → 整期重渲染 → 再做一轮全量校对后方可定稿。

## 问题清单（1 项）

### P1（中严重度 · 阻定稿 · 本版内容本身无误）—— audit-freeze-diff v2 FAIL：核心 :115/:193 两句已改，本版未同步

- **位置**：核心层 `content8.py:115`（P8 C 节阅读短文）与 `:193`（P8 范文），与本版 `content8.py` 同行不同文；本版 SVG / print / web / `.text.md` 均为旧句。
- **证据**：
  - 本轮独立重跑 `audit_freeze_diff.py zh-cn`：`326 frozen literals，changed 2，new digit tokens []，AUDIT: FAIL`（日志 `audit-freeze.log`）。两处均为 `('content8.py', 1, 0, …)`——核心 1 处、本版 0 处：
    - :115 阅读短文下午句：核心现为 `…ils vont voir les lumières de Lyon et achètent des lumignons au marché de Noël.`，本版仍为 `…ils vont voir les lumières de Lyon et donnent au Téléthon.`；
    - :193 范文晨句：核心现为 `Le matin, j'ai regardé la télévision : on présentait les candidates de Miss France et les équipes du derby.`，本版仍为 `Le matin, j'ai regardé la télévision : des bénévoles vendaient des gâteaux pour la recherche. J'ai donné au 36 37.`。
  - `diff content8.py`（本版 vs 核心）恰好只差 :115/:193 两行；`content12.py` 与 `content56.py` 与核心逐字节相同（SHA `46ce5357…97221` / `32439c8f…611e`）。
  - 时间线（均已实测）：核心 `content8.py` mtime 2026-12-05 01:21 UTC（改两句）；fix4 同步 04:07–04:17 UTC 时核心 SVG 仍是旧句，故同步员 04:15 的 audit 为 PASS；核心 `svg/*.svg` 于 04:35:53–04:36:02 UTC 被他人重渲染（本轮任务派发 04:36:11 UTC，基本同时），此后 audit 即 FAIL。SYNC-LOG.md fix4 §一已预见此事，写明两句“不属 fix4 范围，本轮未动，留待父线另行裁决同步”。
  - 旁证：freeze diff 拉丁新增串由 Q117 期的 257 变为 268，+11 全在 p8，逐串比对确认为两旧句的 SVG 文本片段；p1–p7 各页数值与 Q117 期完全相同。
- **定性**：core-vs-edition 漂移，非本版内容错误——本版旧句与本版答案键完全自洽（Q125–129 均可由本版短文推出；范文 92 词在 80–100 内）。但 audit v2 是 SOP §8.6 出厂门禁的既有组成部分（round1 曾因其 FAIL 阻定稿，round2 以 PASS 通过），现为 FAIL，不能在门禁失败的状态下宣布定稿。
- **修复指向（二选一，须父线裁决，本轮不代定）**：(a) 同步核心 :115/:193 两句进本版 → 整期重渲染 → 再一轮全量校对；或 (b) 父线裁决接受漂移（本版旧句自洽、答案键无误），另行记录接受项。注意：核心新句恰好改写了 B4 已知接受项所涉的两处（12 月 12 日场景中向 Téléthon 捐款），同步后 B4 在范文/阅读文层面的抵触即消除，但 B4 原裁决仍以父线为准。
- **核查方法**：`audit_freeze_diff.py zh-cn` + `diff` 本版/核心 `content8.py` + core SVG mtime；`freeze-diff.json` p8 增减串逐串比对。

## fix4（F7/F8）+ Q117 五层逐项核验（全部落地）

核验脚本 `verify_fix.py`（源码按文本读，未 import），五层：源码 .py / SVG（归一化）/ print 文字层 / web 文字层 / `.text.md`。

| 检查 | 源码 | SVG | print | web | .text.md |
|---|---|---|---|---|---|
| Q117 旧 `mercredi 26` | 0 | 0 | 0 | 0 | 0 |
| Q117 新 `jeudi 26` | 4 | 4 | 4 | 4 | 4 |
| Q117 新 `C. jeudi 26` | 2 | 2 | 2 | 2 | 2 |
| Q117 旧 `C. mercredi 26` | 0 | 0 | 0 | 0 | 0 |
| F7 旧 `rétablie par le Sénat` | 0 | 0 | 0 | 0 | 0 |
| F7 新 `annulée par le Sénat` | 1 | 1 | 1 | 1 | 1 |
| F7 新 `défendue par les députés` | 1 | 1 | 0† | 0† | 1 |
| F7 旧 `refusée par les députés` | 0 | 0 | 0 | 0 | 0 |
| F8 旧 `471,60`（含裸 `471`） | 0 | 0 | 0 | 0 | 0 |
| F8 新 `340 euros` | 1 | 1 | 1 | 1 | 1 |
| F8 新 `Cofidis / CSA de novembre 2026` | 1 | 1 | 1 | 1 | 1 |
| Q119 A `mercredi 18`（未动） | 1 | 1 | 1 | 1 | 1 |

- † print/web 层 `défendue par les députés` 整串计 0 系折行所致，非缺失：片段 `défendue`、`par les députés` 在 print/web 各 1；F7 句在 print/web 中为 `…annulée par le Sénat, défendue` + 次行 `par les députés.`。F8 同理已逐片段核对在位（`340 euros, selon le`、`baromètre Cofidis` 各 1）。
- `.text.md` 行位：F8 L211（`…c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.`）、F7 L683（`…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.`）。diff 恰 2 行，与 SYNC-LOG 一致；freeze pre→post 仅 p2/p6 变化（p1–p7 拉丁新增串与 Q117 期同值，见门禁表）。
- 旧串在版目录 `.py`/`.svg`/`.md` 现行内容层 0 残留；仅历史记录文件（本 SYNC-LOG、proofread-round1/round2.md）提及旧串，系校对记录，非产品层残留。
- D1/D2/L1 在位未动（`expl.py:135` box_senat、`:270` n_fill5f、`:289` n_gp3；round2 已核，本轮 freeze p6/p8 无增减复核一致）。

## 150 题逐题重推（独立重推，非机械比对）

方法：每题从题干 + 正文/图表独立推导答案，再与 P8 答案键比对；配对题逐对核对字母键与定义顺序；改写/改错题逐句重写。**150 题答案键全部重推一致**；题号 1–150 连续，无缺号、无重号。

- **P1（1–10）**：1. 40（40-34）✓；2. Attissogbe ✓；3. treize ✓；4. 26 ✓；5. 201 ✓；6. 33 ✓；7. B ✓；8. B ✓；9. C（5 buts）✓；10. B（13e journée 4–6 déc.）✓。
- **P2（11–25）**：11. lundi / 12. mardi / 13. mercredi / 14. dimanche（7–13 日星期逐一核对）✓；15. Le Smic va augmenter ✓；16. Nous allons fêter Noël ✓；17. Tu vas prendre le train ✓；18. Vous allez visiter Lyon ✓；19. B（1 501,94 €）✓；20. A ✓；21. C ✓；22–25 配对 a/b/c/d 与定义一一对应 ✓（don—捐款；lumignon—小烛灯；se rétracter—购买后改变主意；la pluie verglaçante—结冰雨）。
- **P3（26–43）**：26. Vrai / 27. Faux（5 日开幕非 4 日）/ 28. Vrai / 29. Faux（烛光上山 8 日非 5 日）/ 30. Vrai ✓；31. 27 / 32. 19 / 33. 12 / 34. 9 ✓；35. La fête ne commence jamais avant le 5 décembre ✓；36. Le cinéma ne sort jamais de films le lundi ✓；37. La Fête des Lumières n'est pas une fête d'été ✓；38. Lyon / 39. 8 / 40. 2 h 12 / 41. gratuite / 42. 2 / 43. 38 ans ✓。
- **P4（44–61）**：44. A / 45. B / 46. A / 47. B（12 日星期六）/ 48. A ✓；49–52 配对 a/b/c/d ✓；53. plus vite / 54. plus grand / 55. moins longue ✓；56. 29 / 57. Lens / 58. Le Mans（J12 Le Mans–Lille 2-1；题干现为「Lille a perdu contre ___, le promu.」，与 Q58 fix2 同步后一致，round2 报告所引旧题干「Marseille…」已被 fix2 改写）/ 59. Paris FC / 60. 14e / 61. Katowice ✓。
- **P5（62–78）**：62. B / 63. B（学员投票淘汰 Ydriss，4 票对 2 票）/ 64. B（3%）/ 65. A / 66. C（11 日星期五）✓；67. samedi / 68. comédie musicale / 69. Soprano / 70. 10 / 71. comparer / 72. aller ✓；73–76 配对 a/b/c/d ✓；77. le prime / 78. 21 h 10 ✓。
- **P6（79–96）**：79. B / 80. B（458–0）/ 81. B（18 nov.）/ 82. B（9 déc.）/ 83. B（26 nov.）/ 84. C（18 avr. 2027）✓；85–88 配对 a/b/c/d ✓；89. plus long / 90. moins simple / 91. aussi important ✓；92. a échoué / 93. ont adopté / 94. va / 95. peut / 96. 18 avril 2027 ✓。
- **P7（97–108）**：97. a gagné / 98. s'illumine / 99. choisir / 100. seront / 101. plus âgée / 102. vote（虚拟式）/ 103. échouait（si + 未完成过去时）/ 104. met ✓；105. La France a gagné le titre. / 106. Le Sénat vote mercredi. / 107. Il est prévu que le Sénat vote le budget. / 108. La Fête des Lumières commence samedi 5 décembre. ✓。
- **P8（109–150）**：109. lundi / 110. Lyon / 111. résultats / 112. goûté / 113. propose（Le cinéma 单数）/ 114. aimé（avoir + 无前置宾语不配合）/ 115. jouent / 116. écrit ✓；117. B / 118. A / 119. C / 120. B（irais）/ 121. A（semble）/ 122. B（jouent）/ 123. A / 124. B（5 déc.）✓；125. A / 126. B（本版短文下午确为“去看灯光”）/ 127. A / 128. A / 129. A ✓；130. Le texte va revenir à l'Assemblée lundi. / 131. Si tu venais samedi, tu verrais les lumières. / 132. Elle a goûté le vin chaud à Lyon. / 133. Selon moi, la semaine est bien remplie. / 134. Il est prévu que le Sénat vote le budget. ✓；135. Regarder une finale, c'est déjà apprendre le français. / 136. Il court plus vite que son frère. / 137. Nous suivons la commission mixte depuis lundi. / 138. Ce soir, nous allons préparer nos affaires. / 139. On ne connaît pas encore les résultats. ✓；140–144 配对 a/b/c/d/e ✓；145. quelle heure / 146. 21 h 10 / 147. un téléphone / 148. devant la / 149. prime ✓；150. 开放式，范文实测 92 词（本轮分词口径；round2 计 97，两种口径均在 80–100 要求内）✓。
- **Q145–149 对话复核**：「Tu regardes le prime samedi ? — Oui, la Star Academy. — Il commence à quelle heure ? — À 21 h 10. — Tu as un téléphone ? — Oui, pour voter. — On se retrouve devant la télévision ? — Oui, à 21 heures. Bon prime !」——「Oui」答是非提议、时间作补充信息，口语自然；21h 碰头、21h10 开场合理。**不列为问题**（与 round2 同结论）。

## 事实与日期星期核验

- **日期星期**：`date -d`（Europe/Paris）逐项核对——2026-11-16 星期一、11-18 星期三、11-22 星期日、11-26 星期四、11-28 星期六、11-29 星期日、12-01 星期二、12-03 星期四、12-04 星期五、12-05 星期六、12-06 星期日、12-07 星期一、12-08 星期二、12-09 星期三、12-10 星期四、12-11 星期五、12-12 星期六、12-13 星期日、12-17 星期四、12-18 星期五、12-19 星期六、12-20 星期日、2027-01-03 星期日、2027-01-04 星期一、2027-02-06 星期六、2027-04-18 星期日、2027-05-02 星期日——与版内标注全部一致；另 `.text.md`「星期 + 日 + 月份」三元组机械扫查 27 组，0 错配。Q117 A（dimanche 22）、B（dimanche 29）、C（jeudi 26）与 Q119（lundi 16 / mercredi 18 / jeudi 26）星期全对。
- **数字自洽**：法甲 J12 九场比分逐场加总 33 球（1+7+4+3+5+2+2+5+4）；Smic 1 501,94 − 1 477,93 = 24,01；natalophobie 3 600/110 ≈ +3 200%，67 表述 350→12 300 ≈ +3 400%；日程表 9 行（23 oct. 115–1 / 4 nov. 458–0 / 18 nov. 201–124 / 26 nov. CMP 失败 / 29 nov. 194–119 / 7 déc. / 9 déc. / 17 déc. / 18 avr. 2027）与 Q79–84 全对；201–124、115–1、458–0、194–119、29/23/21/21 积分、27 件作品、31 名候选人、16.5/20 版内自洽。
- **目录与跨版引用**：P1 目录 p.2–p.8 与实际版面一致；「见第4版/第6版/第8版」等跨版引用均对；下期预告（Téléthon 总额、13/14 轮赛果、法国小姐得主、12 月 9 日参院投票、灯光节总结）与 VOL.8 待兑现事项一致；P1「第13轮赛果见 VOL.8」与 P4 一致。
- **级别徽章**：P1 A2、P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2/B1/B2 分栏、P8 综合，与 SOP §4 一致；题号旁徽章与题面难度无错配。
- **P7 金句**：八句逐字核对原文一致——P1 橄榄球首句、P3 灯光节首句、P1「Une semaine en quatre temps」、P4「Les résultats seront dans le VOL.8.」、P5 Mandy Goudal 句、P6「Il est prévu que…」、P6「Si la commission…」、P3「Depuis, chaque 8 décembre…」——全部逐字出自本期文章。

## 中文讲解层对照（Nota 词全核）

- 全部译注、词表、题干说明、答案简析逐项对照法语正文：释义准确，无错译、无张冠李戴（B1、B2、O-1 已修项在位，见上）。
- 词表逐项核对：节日词汇（une lumière 发光的东西 / un lumignon 小烛灯 / une bougie 小火苗 / un défilé 游行队伍 / une œuvre 艺术作品 / une candidate 参赛者 / une couronne 冠军奖品 / une écharpe 绶带 / une étoile 闪亮的星 / s'illuminer 被灯光点亮）、足球单词（le foot 足球 / un but 进球得分 / un penalty 点球 / un match 比赛 / un point 积分 / la finale 决赛 / un adversaire 对手 / un gardien 守门员）、电视词汇（une émission 电视节目 / un prime 周六直播 / un élève 学校学员 / un jury 评委 / un plateau 录制现场 / le public 观众 / une chanson 可以唱的歌 / une danse 配乐舞蹈）、P6 单词（sénateur / rejeter / vote / commission）——中法对应无误，唯 `une bougie — 小火苗` 释义欠准，见观察项（非问题）。
- 译注中的主题相关标准术语（如 P2「une revalorisation 上调」「un coup de pouce 额外补助」、P4「un quintuplé 一人独进五球」、P5「nommé 被提名离开」）释义准确，与正文主题直接相关。
- 讲解层数字与正文一致：1 501,94 €、24,01 €、340 €、2 h 12、38 岁等均与法文一致。
- 读者来信框已明确标明编辑部示例（「付印时未收到读者来稿，因此本文为编辑部示例，已明确标明—不是读者来信」），无冒充读者来信问题。

## 裁决项（本轮重申，不列为问题）

- **Q58 通过**：题干现为「Lille a perdu contre ___, le promu.」，答案键 Le Mans；J12（Le Mans–Lille 2-1）与 P4 辩论句「Le Mans peut-il rester en Ligue 1 après sa victoire contre Lille ?」一致，无矛盾。
- **Q99 设计**：Q99 不在 PRINT_NOTES，P8 只印「99. choisir」，属设计，不得列为问题（本轮确认 P8 卡面如此）。
- **B4 已知接受、非阻塞**：P8 阅读文、P8 范文 Q150、P7 编者示例三处 12 月 12 日场景与 Téléthon（12 月 4–5 日）/灯光节（12 月 5–8 日）抵触属实，但为低严重度创意文本内部一致性问题，不在事实框与答案键内；核心 round4 已对同一文本 0 问题定稿，fr-en/fr-de/fr-es/fr-it 四版 round2 同样通过。**B4 记为已知接受项，仅填数轮因其他原因重渲染 core-fr 时方可顺带改写；本轮不以 B4 阻定稿。**（另见 P1：核心 :115/:193 新句恰好改写了其中两处，同步后该层面抵触即消除。）

## 机械门禁（本轮独立重跑，日志见 scratch-fr-zh-cn-round3）

| 门禁 | 结果 |
|---|---|
| freeze baseline（8/8 SVG 字节一致） | ✅ 8/8 OK（重跑构建逐字节一致；shipped core SVG 未被改动；p1 `d575736207300191`、p2 `98afe135622f0096`、p3 `ff04f1ef2405ccf0`、p4 `4685c84dc455e22f`、p5 `90c8aae5bfac2ee8`、p6 `0b0bc5fce6084182`、p7 `35ae48678a7a8b82`、p8 `515a5b761f0615b2`） |
| freeze diff（核心 vs 本版） | ✅ 通过；新增 CJK 2628（与 fix4 log 一致；`--strict-cjk` rc=1 属预期，系讲解层中文）；新增拉丁串 268（Q117 期为 257，+11 全在 p8，系 P1 所述两旧句片段，见 P1 旁证） |
| p8 extract | ✅ 121/150（joined 解析），与核心同一集合 |
| p8 compare | ✅ CLEAN（missing=[]，extra_count=0，keydiff=[150]——150 为开放式写作题，属预期） |
| occlusion_audit | ✅ 0 flags（自测通过，6 类 planted 均触发，干净对照静默） |
| boxtitle_check | ✅ 40 标题、384 正文行，0 DEFECT、0 OBSERVE、0 marginal |
| spill_sweep | ✅ 33 boxes、128 candidates，0 SPILL、128 OBSERVE（首条仍为 `[observe] 'que lui.'`，与旧版同） |
| sweep（right>1890 或 y>2690） | ✅ 0 flags |
| audit_freeze_diff v2 | ❌ **FAIL**（326 条冻结字面，changed 2——`content8.py:115` 与 `:193`；new digit tokens []；见 P1） |
| print/web 文字层 | ✅ pdftotext plain 各 50,001 字节、-layout 各 105,337 字节，逐字节一致（与 SYNC-LOG 一致；plain 字符 43,165） |
| P8 最小字号 | ✅ print 与 web 均为 11.25pt（897 spans；低于 11.25 者 0，低于 9.75 者 0），≥ 9.75pt 下限，= SOP §1.1 目标 |
| .text.md 附录 | ✅ distinct 150/150，无缺号；TO-FILL 0；VOL.8 ×16 |
| 刊期/期号 | ✅ `tables.py vol 2026-w50` = vol 7；8 页；ABSTRACT.txt 在版 |

## 卡面目检（8 张 PNG 逐张看过）

- **P1**：干净。刊头、头条、译注框、LES DATES、目录、QUIZ ÉCLAIR 均无溢出、无遮挡、无页脚侵入。
- **P2**：干净。F8 新句「Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.」完整无溢出；DIRE LA DATE 表 7 行星期–日期–中文全对；练习区无溢出。
- **P3**：干净。Méliès 图 + 图注完整；LES MOTS DE LA FÊTE、ZOOM、DATES À RETENIR 均无溢出。
- **P4**：干净。Q58「Lille a perdu contre ___, le promu.」印出无误；LE DÉBAT 辩论句与 Q58 一致。
- **P5**：干净。OÙ SORTIR 框末句「电影、灯光、足球：同周三场出游。」无孤字标点；Chéret 图 + 图注完整。
- **P6**：干净。F7 新句「…la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.」完整无重叠；注记「注｜prévu 预定，未实现　décidé 已定，结果已知。」无孤字标点；日程表 9 行齐全。
- **P7**：干净。「语法｜四个不定式」标签在卡面确认；Q99 题干只印填空无注记；读者来信框末句无孤字标点；下期预告框完整。
- **P8**：干净。Q117 三个选项印出清晰（A. dimanche 22 / B. dimanche 29 / C. jeudi 26）；Q119 三项在位；阅读短文为本版旧句（见 P1）；答案区 Q72、Q126 注记在卡面确认；范文框与 Atget 图完整；页脚无侵入。

## 观察项（非问题，不阻定稿）

- **O-1**：P3 词表 `une bougie — 小火苗`——bougie 本义为蜡烛，释义“小火苗”不够准（小火苗是 la flamme）。两轮前已通过、释义风格一贯为意译，故不列为问题；建议下次核心修订时改为“蜡烛”。
- **O-2**：P8 答案区 Q103 注记“（条件式动词变位：reprendrait）”易误读——键 échouait 是 si 从句的未完成过去时，reprendrait 才是主句条件式；键本身正确，建议下次改为“（si + 未完成过去时：échouait；主句条件式：reprendrait）”。
- **O-3**：文字层字符数 43,165 vs round2 的 43,130（+35）：字节数与 SYNC-LOG 完全一致（plain 50,001 / layout 105,337），字符差系 pdftotext 对改写后 F8 长句换行/空格的归一化差异，非内容差异。

## 工作日志

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-zh-cn-round3/`（`work-log.md`、`run_gates.sh`、`verify_fix.py` 及各门禁日志：freeze.log、freeze-diff.log、freeze-diff-strict.log、p8-extract.log、p8-compare.log、occlusion.log、boxtitle.log、spill.log、sweep.log、audit-freeze.log、textlayer.log、p8-fontsize.log、verify-fix.log、appendix-check.log、weekday-sweep.log）。
