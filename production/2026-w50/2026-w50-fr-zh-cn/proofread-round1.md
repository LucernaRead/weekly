# W50 fr-zh-cn 校对报告（Q117 同步后全量重校 · round1）

- **结论：定稿（零问题）**
- **版别**：fr-zh-cn（法语核心 + 简体中文讲解层）
- **刊期**：2026-12-07 – 2026-12-13，VOL 7（`tables.py vol 2026-w50` 核实：vol 7）
- **校对**：Q117 同步后首轮全量校对（本文件沿用 proofread-round1.md；此前 2026-12-01 的 round1/round2 针对已作废的旧产物——fix1 前产物与 Q117 同步前产物，其结论已被本次同步取代）
- **校对日期**：2026-12-02
- **校对范围**：`2026-w50-fr-zh-cn.text.md` 全文（1,097 行，150 题）、8 张 SVG、print/web 双 PDF、cards 8 张卡面（由已核 SHA 的 print PDF 新渲染复核）
- **核验对象指纹**（开工前逐一复核，与任务简报一致）：
  - print：`La-Lucerna-VOL7-fr-zh-cn.pdf`，12,487,184 字节，8 页，SHA-256 `26baf4c73e2221c9212611096d2ec24cc987839e5b6414d69104ba713ed0ea80`
  - web：`La-Lucerna-VOL7-fr-zh-cn-web.pdf`，1,500,650 字节，8 页（< 7 MB），SHA-256 `debcb40543dd0c6d34262d647013ba4de0a2306152a5856e761326936c4db6f7`
  - .text.md：`2026-w50-fr-zh-cn.text.md`，49,725 字节，1,097 行，SHA-256 `75cc9369e271414948180f5782af70fcf305e20fd4c996e07078188ac3e898eb`
- 本轮只读核验，未改动任何版文件，未 commit、未 push、未跑 `lint --write`、未 import content*.py、未取锁、未改核心、未碰其他周。

## 问题清单

**无。零问题，定稿。**

## Q117 同步逐项核验（全部落地）

| 核验项 | 源码（全部 .py） | SVG | print 文字层 | web 文字层 | `.text.md` |
|---|---|---|---|---|---|
| `mercredi 26`（旧） | 0 | 0 | 0 | 0 | 0 |
| `jeudi 26`（新） | 4 | 4 | 4 | 4 | 4 |
| `C. jeudi 26` | 2（Q117 C + Q119 C） | 2 | 2 | 2 | 2 |
| `C. mercredi 26`（旧） | 0 | 0 | 0 | 0 | 0 |
| 答案键 `117. B (决赛在 29 日星期日)` | — | — | 1 | 1 | 1 |
| 答案键 `119. C (混合委员会在 26 日星期四失败)` | — | — | 1 | 1 | 1 |

- Q117 题面现为「La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26」，答案键 B 不动；Q119「A. lundi 16　B. mercredi 18　C. jeudi 26」未动，三项星期全对（11 月 16 日星期一、18 日星期三、26 日星期四，均以 `date -d` Europe/Paris 核实）。
- P8 卡面目检：Q117/Q119 题干完整印出，无溢出、无重叠；答案区 117. B、119. C 在位。
- 唯一残留「mercredi 26」在旧版 `proofread-round2.md`（历史校对记录引述修前提干，非产品层，不动）。

## 150 题逐题重推（独立重推，非机械比对）

方法：每题从题干 + 正文/图表独立推导答案，再与 P8 答案键比对；配对题逐对核对字母键与定义顺序；改写/改错题逐句重写。**150 题答案键全部重推一致**；题号 1–150 连续，无缺号、无重号。

- **P1（1–10）**：1. 40（40-34）✓；2. Attissogbe ✓；3. treize ✓；4. 26 ✓；5. 201 ✓；6. 33 ✓；7. B ✓；8. B ✓；9. C（5 buts）✓；10. B（13e journée 4–6 déc.）✓。
- **P2（11–25）**：11. lundi / 12. mardi / 13. mercredi / 14. dimanche（7–13 日星期逐一核对）✓；15. Le Smic va augmenter ✓；16. Nous allons fêter Noël ✓；17. Tu vas prendre le train ✓；18. Vous allez visiter Lyon ✓；19. B（1 501,94 €）✓；20. A ✓；21. C ✓；22–25 配对 a/b/c/d 与定义一一对应 ✓（don—捐款；lumignon—小烛灯；se rétracter—购买后改变主意；la pluie verglaçante—结冰雨）。
- **P3（26–43）**：26. Vrai / 27. Faux（5 日开幕非 4 日）/ 28. Vrai / 29. Faux（烛光上山 8 日非 5 日）/ 30. Vrai ✓；31. 27 / 32. 19 / 33. 12 / 34. 9 ✓；35. La fête ne commence jamais avant le 5 décembre ✓；36. Le cinéma ne sort jamais de films le lundi ✓；37. La Fête des Lumières n'est pas une fête d'été ✓；38. Lyon / 39. 8 / 40. 2 h 12 / 41. gratuite / 42. 2 / 43. 38 ans ✓。
- **P4（44–61）**：44. A / 45. B / 46. A / 47. B（12 日星期六）/ 48. A ✓；49–52 配对 a/b/c/d ✓；53. plus vite / 54. plus grand / 55. moins longue ✓；56. 29 / 57. Lens / 58. Le Mans / 59. Paris FC / 60. 14e / 61. Katowice ✓。
- **P5（62–78）**：62. B / 63. B（学员投票淘汰 Ydriss）/ 64. B（3%）/ 65. A / 66. C（11 日星期五）✓；67. samedi / 68. comédie musicale / 69. Soprano / 70. 10 / 71. comparer / 72. aller ✓；73–76 配对 a/b/c/d ✓；77. le prime / 78. 21 h 10 ✓。
- **P6（79–96）**：79. B / 80. B（458–0）/ 81. B（18 nov.）/ 82. B（9 déc.）/ 83. B（26 nov.）/ 84. C（18 avr. 2027）✓；85–88 配对 a/b/c/d ✓；89. plus long / 90. moins simple / 91. aussi important ✓；92. a échoué / 93. ont adopté / 94. va / 95. peut / 96. 18 avril 2027 ✓。
- **P7（97–108）**：97. a gagné / 98. s'illumine / 99. choisir / 100. seront / 101. plus âgée / 102. vote（虚拟式）/ 103. échouait（未完成过去时）/ 104. met ✓；105. La France a gagné le titre. / 106. Le Sénat vote mercredi. / 107. Il est prévu que le Sénat vote le budget. / 108. La Fête des Lumières commence samedi 5 décembre. ✓。
- **P8（109–150）**：109. lundi / 110. Lyon / 111. résultats / 112. goûté / 113. propose（Le cinéma 单数）/ 114. aimé（avoir + 无前置宾语不配合）/ 115. jouent / 116. écrit ✓；117. B / 118. A / 119. C / 120. B（irais）/ 121. A（semble）/ 122. B（jouent）/ 123. A / 124. B（5 déc.）✓；125. A / 126. B / 127. A / 128. A / 129. A ✓；130. Le texte va revenir à l'Assemblée lundi. / 131. Si tu venais samedi, tu verrais les lumières. / 132. Elle a goûté le vin chaud à Lyon. / 133. Selon moi, la semaine est bien remplie. / 134. Il est prévu que le Sénat vote le budget. ✓；135. Regarder une finale, c'est déjà apprendre le français. / 136. Il court plus vite que son frère. / 137. Nous suivons la commission mixte depuis lundi. / 138. Ce soir, nous allons préparer nos affaires. / 139. On ne connaît pas encore les résultats. ✓；140–144 配对 a/b/c/d/e ✓；145. quelle heure / 146. 21 h 10 / 147. un téléphone / 148. devant la / 149. prime ✓；150. 开放式，范文实测 97 词（80–100 要求内，逐词数过）✓。
- **Q145–149 对话复核**：「Tu regardes le prime samedi ? — Oui, la Star Academy. — Il commence à quelle heure ? — À 21 h 10. — Tu as un téléphone ? — Oui, pour voter. — On se retrouve devant la télévision ? — Oui, à 21 heures. Bon prime !」——「Oui」答是非提议、时间作补充信息，口语自然；21h 碰头、21h10 开场合理。**不列为问题**。

## 事实与日期星期核验（2026-12-02 当日公开来源新鲜核实）

- **日期星期**：`date -d`（Europe/Paris）逐项核对 29 个日期——2026-11-16 星期一、11-18 星期三、11-20 星期五、11-22 星期日、11-26 星期四、11-28 星期六、11-29 星期日、12-01 星期二、12-03 星期四、12-04 星期五、12-05 星期六、12-06 星期日、12-07 星期一、12-08 星期二、12-09 星期三、12-10 星期四、12-11 星期五、12-12 星期六、12-13 星期日、12-17 星期四、12-18 星期五、12-19 星期六、12-20 星期日、2027-01-02 星期六、2027-01-03 星期日、2027-01-04 星期一、2027-02-06 星期六、2027-04-18 星期日、2027-05-02 星期日——与版内标注全部一致；「星期 + 日 + 月份」机械扫查 101 组全对；8 组缩写「lun./mar./… + 日 + 月」全对（「dim. 3 jan.」按 2027 年核为星期日，与正文「jusqu'au 3 janvier 2027」一致）。
- **橄榄球决赛**：France 40–34 Afrique du Sud，Twickenham，2026-11-29 周日，首届 Nations Championship；Attissogbe 鸣哨后制胜达阵（79e 分钟前后，33-34 落后时）；法国一度 13 人；各 4 达阵，Ramos 4 罚 + 4 转换（8/8）；法国登顶世界第一（Reuters / AFP / Boursorama / Orange / itsrugby / Sportradar）。
- **法甲 J12**（11-27–29）：9 场比分全对（Brest–Paris FC 1-0、Angers–Lens 2-5、Le Havre–Strasbourg 1-3、Le Mans–Lille 2-1、Nice–Troyes 4-1、PSG–Lorient 2-0、Auxerre–Marseille 0-2、Toulouse–Rennes 3-2、Lyon–Monaco 1-3）；总 33 球；积分 PSG 29、Paris FC 23、Marseille 21、Brest 21；Sima 五球、Wahi 帽子戏法。J14 赛程与官方一致（Auxerre–Toulouse 12-11 20h45；PSG–Paris FC 12-12 17h15；Nice–Lens、Angers–Strasbourg、Brest–Troyes、Le Havre–Le Mans 12-12 20h45；Lyon–Marseille 12-13 20h45；周日下午 Lorient–Lille、Rennes–Monaco 两场未列出，但版面未声称完整赛程，不列为问题）。
- **Smic**：+1.6% 自 2026-12-01；净 €1,501.94（原 €1,477.93，+€24.01）；时薪毛 €12.31→€12.51；2026-11-09 conférence sociale 后宣布；法令 2026-11-25（n° 2026-1082）；2026 年内 +5.3%，第三次上调（Service-Public / Ministère du Travail）。
- **预算/CMP**：CMP 2026-11-26 周四失败（7 众议员 + 7 参议员，约 1h15）；参院 2026-11-18 通过社保预算 201–124、15 弃权；众院 2026-10-23 否决社保收入部分 115–1；众院 2026-11-04 否决预算收入部分 458–0；参院 2026-11-29 通过预算收入部分 194–119；整体庄严表决 2026-12-09 周三 16h30 后；12-17 午夜为宪法第 47 条期限；50 天期限 2026-11-26 到期（art. 47-1）；新读自 12-07 周一，社事委员会自 11-30 周一；养老金改革暂停被参院恢复为梗阻点（Public Sénat / nosparlementaires / retraiteenfrance）。
- **Star Academy S14**：11-28 prime 面对面——Ydriss（19 岁）淘汰，学员 4–2 投票保 Brieuc，Mélina 公众票保下，Leeloo 教师全票保下，Cameron 凭 "Couleur menthe à l'eau" 战胜 Félix 获豁免并开场 12-05 prime；剩 10 人；12-05 prime 为音乐剧主题，Soprano 与 Angèle 嘉宾（后补 Pomme、Camille Yembe）；下场 prime 12-11 周五（巡演场）；赛季 10-10 开播，Vianney 赞助人、Mosimann 主任、Nikos 主持、会歌 « Dans un autre monde »（Céline Dion）。
- **参院 3% 税**：2026-11-26 周四，Cédric Vial 参议员修正案 I-3054 rect. bis（+8 联署），政府反对；覆盖搜索引擎、社交网络、视频平台、即时通讯、用新闻的 AI；2027-01-01 起；年收入 >€25M 门槛；庄严表决 12-09，CMP 12 月中（ppc.land / maccus / Sénat）。
- **Miss France 2027**：2026-12-12 周六，Arena Futuroscope；31 名候选人（18–38 岁）；主题 « Les Miss et la mode »；Mandy Goudal（Poitou-Charentes）38 岁、两孩，史上最年长候选人；Marie Villez（Picardie）通识 16.5/20；Hinaupoko Devèze 为 Miss France 2026；Jean-Pierre Foucault 第 32 年主持，Thierry Baumann 搭档。
- **Fête des Lumières**：12-05–08；27 件作品、20 个地点、14 国、10 支里昂团队；开放时间周六 19h–23h、周日 18h–22h、周一/二 19h–23h；免费；2026 年预计约 200 万游客。
- **电影**（12-09 周三）：« Changer l'eau des fleurs »（Jeunet，Leïla Bekhti 饰守墓人 Violette，原著 Valérie Perrin）与 « Mariage au goût d'orange »（Honoré；Adèle Exarchopoulos、Vincent Lacoste、Paul Kircher；七兄妹、1978 年南特婚礼）；同日 « Wildwood »（Laika，Travis Knight）、« Le Chat chapeauté »（法语配音 Ahmed Sylla）、« Everybody Digs Bill Evans »。片长 2h12：主流院线排片 7 源一致（Grand Écran、Pathé 系影院、SensCritique 等），2h18 仅见于影展/技术资料 3 源——版内取主流商业上映片长，通过。
- **Astérix « Le Royaume de Nubie »**：2026-12-02 上映；11-22 周日预映 80,000+ 观众（AFP 多家转载）；版内"un chiffre d'avant-première, pas encore un résultat commercial"与报道口径一致。
- **女手欧锦赛**：12-03–20，五国合办（波兰、罗马尼亚、捷克、斯洛伐克、土耳其）；法国在卡托维兹 Spodek：12-05 18h 对波兰、12-07 20h30 对法罗群岛、12-09 20h30 对乌克兰；主轮 12-11/13/15/16；半决赛 12-18，决赛 12-20 周日卡托维兹 18h；小组赛仅 beIN，法国电视台自主轮起转播；热身 11-28 周六 34–34 平德国于 Neu-Ulm（FFHandball 官方）。
- **Téléthon**：12-04–05，第 40 届，赞助人 Patrick Fiori，大使 Gabin（五组大使家庭之一），捐款 36 37（至 12-11）；1987 年在法创办（France Télévisions / AFM-Téléthon）。
- **总统大选 2027**：首轮 2027-04-18 周日，次轮 2027-05-02；民调 Le Pen 31–36%、Mélenchon 17–19.5%（Ifop 11-13–16：Le Pen 32–35、Mélenchon 17–19.5；Elabe 11-12–13：Le Pen 31–33、Mélenchon 17–18.5；版内区间为两家合并且未印民调日期，不列为问题）；误差幅度 1.5–3.1 点与 Ifop 最大 2.9 点口径一致。
- **沿用 12-01 round1 已核实项**（本轮复核版内数字与 round1 结论一致，未发现新增出入）：斯特拉斯堡圣诞市场 11-27–12-24（标准开放 11h30–21h）、"natalophobie" 研究（phobies.fr，2026-11-19：2025 年 12 月 +3,200%、3,600 次 vs 110/月；67 个孤独相关表述约 350→约 12,300；11 月 +340%）、圣诞礼物预算 €471.60、12-01 公共部门行动日（八大工会联合号召；CGT-Cheminots 预告 10-08–12-15；SNCF 当日未号召罢工；SNCF 圣诞票自 2026-09-30 开售；学校假期 12-19 周六–2027-01-04 周一）、France–Galles 2027-02-06、欧国联抽签 2026-11-20 周五 Nyon（法国头号种子，首回合客场对西班牙，次回合主场，2027 年 3 月下旬）。
- **目录与跨版引用**：P1 目录 p.2–p.8 与实际版面一致；「见第4版/第6版/第8版」等跨版引用均对；下期预告（Téléthon 总额、13/14 轮赛果、法国小姐得主、12 月 9 日参院投票、灯光节总结）与 VOL.8 待兑现事项一致；P1「第13轮赛果见 VOL.8」与 P4 一致。
- **级别徽章**：P1 A2、P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2/B1/B2 分栏、P8 综合，与 SOP §4 一致；题号旁徽章与题面难度无错配。
- **P7 金句**：八句逐字核对原文一致——P1 橄榄球首句、P3 灯光节首句、P1「Une semaine en quatre temps」、P4「Les résultats seront dans le VOL.8.」、P5 Mandy Goudal 句、P6「Il est prévu que…」、P6「Si la commission…」、P3「Depuis, chaque 8 décembre…」——全部逐字出自本期文章。另 P7 三句工具箱例句与 P2/P1/P6 原文逐字一致。
- **Q58 通过**：题干「Lille a perdu contre ___, le promu.」答案键 Le Mans；J11（2026-11-22，Marseille 2–3 Le Mans）与 J12 表（Le Mans–Lille 2–1）为不同轮次，无矛盾。
- **fix1 五处逐项核验（全部落地，本轮复核）**：B1 box_senat「法案送交混合委员会。」（P6 卡面确认）；B2 n_fill5f「去 Futuroscope 看法国小姐晚会」（P8 答案区 Q72 卡面确认）；B3 n_gp3「四个不定式：choisir」（P7 语法标签卡面确认；P8 仍只印「99. choisir」，无注记，属设计）；O-1 n_read2「下午出门去看灯光」（P8 Q126 卡面确认）；O-2 五处孤字标点 0 处（本轮 SVG 文本节点扫查与卡面目检均无独占一行标点）。

## 中文讲解层审计

- 全部译注、词表、题干说明、答案简析逐项对照法语正文：释义准确，无错译、无张冠李戴；讲解层数字与正文一致：1 501,94 €、24,01 €、3 200%、471,60 €、2 h 12、38 岁等均与法文一致。
- 机械扫查：繁体独有字 0 处（「道」为简繁同形，假报）；内部标记 TO-FILL/TODO/XXX/占位/proofread/lint/fr-zh-cn/zh-tw/SOP.md/cover.json/insert.py 全 0；VOL.8 16 处（与 KIT 一致，均为指向下期的正文内容）；中文主导行拉丁词逐行过目，均为设计内项目（译注法语词 + 中文释义、栏目标题、专名 Futuroscope/Téléthon/PSG/Lyon、答案键），无应译未译的法语残留；未与繁体版互比互译。
- 读者来信框已明确标明编辑部示例（「付印时未收到读者来稿，因此本文为编辑部示例，已明确标明——不是读者来信」），无冒充读者来信问题。
- 译注中的主题相关标准术语（如 P2「une revalorisation 上调」「un coup de pouce 额外补助」、P4「un quintuplé 一人独进五球」、P5「nommé 被提名离开」）释义准确，与正文主题直接相关；词表（节日词汇、足球单词、电视词汇）中法对应无误。个别宽松释义（「une lumière — 发光的东西」「une chanson — 可以唱的歌」「une danse — 配乐舞蹈」）属学习者词表口径，不构成错误，不列为问题。

## 机械门禁（本轮独立重跑，日志见 scratch-fr-zh-cn-round1）

| 门禁 | 结果 |
|---|---|
| freeze baseline（`--build ED` 独立重跑本版构建，8/8 SVG 字节一致） | ✅ 8/8 OK（p1 `d5757362…`、p2 `e13e91ba…`、p3 `ff04f1ef…`、p4 `4685c84d…`、p5 `90c8aae5…`、p6 `76683c78…`、p7 `35ae4867…`、p8 `515a5b76…`；core integrity OK，未改动核心 SVG） |
| freeze diff（核心 vs 本版） | ✅ 通过；新增 CJK 2628（与 KIT 一致）；新增拉丁字符串 257（中文讲解层 fan-out 设计）；`--strict-cjk` rc=1 属预期 |
| p8 extract | ✅ 121/150（joined 解析），与核心同一集合 |
| p8 compare | ✅ CLEAN（missing=[]，extra_count=0，keydiff=[150]——150 为开放式写作题，属预期） |
| occlusion_audit | ✅ 0 flags（自测通过，6 类 planted 均触发，干净对照静默） |
| boxtitle_check | ✅ 40 标题、384 正文行，0 DEFECT、0 OBSERVE、0 marginal |
| spill_sweep | ✅ 33 boxes，127 candidates，0 SPILL（127 OBSERVE） |
| sweep_text_overflow | ✅ 0 flags |
| audit_freeze_diff v2 | ✅ PASS（326 条冻结字面零缺失，新增数字 token 0 个） |
| print/web 文字层 | ✅ pdftotext 逐字节一致，各 49,956 字节；`-layout` 各 105,377 字节亦逐字节一致 |
| P8 最小字号 | ✅ print 与 web 均为 11.25pt（897 spans），≥ 9.75pt 下限，= SOP §1.1 目标 |
| 刊期/期号 | ✅ `tables.py vol 2026-w50` = vol 7；8 页；ABSTRACT.txt 在版（单行简体中文，无 ASCII 双引号） |

## 卡面目检（8 张 PNG 逐张看过，由已核 SHA 的 print PDF 渲染）

- **P1**：干净。刊头、头条、译注框、LES DATES、目录、QUIZ ÉCLAIR 均无溢出、无遮挡、无页脚侵入。
- **P2**：干净。DIRE LA DATE 表 7 行星期–日期–中文全对；练习区无溢出；Bruegel 图 + 图注完整。
- **P3**：干净。Méliès 图 + 图注完整；LES MOTS DE LA FÊTE、ZOOM、DATES À RETENIR 均无溢出。
- **P4**：干净。Q58「Lille a perdu contre ___, le promu.」印出无误；LE DÉBAT 辩论句与 Q58 一致。
- **P5**：干净。OÙ SORTIR 框末句「电影、灯光、足球：同周三场出游。」无孤字标点；Chéret 图 + 图注完整。
- **P6**：干净。B1 新译注「法案送交混合委员会。」在卡面确认；注记「注｜prévu 预定，未实现　décidé 已定，结果已知。」无孤字标点；日程表 9 行齐全。
- **P7**：干净。「语法｜四个不定式」标签在卡面确认；Q99 题干只印填空无注记；读者来信框末句无孤字标点；下期预告框完整。
- **P8**：干净。Q117「A. dimanche 22　B. dimanche 29　C. jeudi 26」与 Q119「A. lundi 16　B. mercredi 18　C. jeudi 26」印出清晰；答案区 Q72、Q126 新注记在卡面确认；范文框与 Atget 图完整；页脚无侵入。答案区另 150 dpi 裁图复核：1–150 号答案全部在位，字迹清晰，无截断。

## 词框/列表跨栏断裂专项（单列）

- P2 DIRE LA DATE 表（7 行）：单框完整，无断裂。
- P3 LES MOTS DE LA FÊTE（10 项）、P4 LES MOTS DU FOOT（8 项）、P5 MOTS DE LA TÉLÉ（8 项）：均为单栏词框，逐项完整，无跨栏断裂。
- P6 LE CALENDRIER 日程表（9 行）、P6 LES MOTS 配对表（4+4）：单框完整，无断裂。
- P8 答案区为多栏流排：46. A 注记跨栏流转（「46. A」在栏 1 末、注记「(大巴黎目前积 29 分）」在栏 2 首）属正常排版流转，文字完整可读，不列为问题。

## 裁决项（本轮重申，不列为问题）

- **B4 已知接受、非阻塞**：P8 阅读文、P8 范文 Q150、P7 编者示例三处 12 月 12 日场景与 Téléthon（12 月 4–5 日）/灯光节（12 月 5–8 日）抵触属实，但为低严重度创意文本内部一致性问题，不在事实框与答案键内；核心 round4 已对同一文本 0 问题定稿，fr-en/fr-de/fr-es/fr-it 四版 round2 同样通过。**B4 记为已知接受项，仅填数轮因其他原因重渲染 core-fr 时方可顺带改写；本轮不以 B4 阻定稿。**

## 工作日志

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-zh-cn-round1/`（`work-log.md`、`run_gates.sh` 及各门禁日志：freeze.log、freeze-diff.log、p8-extract.log、p8-compare.log、occlusion.log、boxtitle.log、spill.log、sweep.log、audit-freeze.log、textlayer.log、p8-fontsize.log；卡面图 page-1.png–page-8.png、p8-answers.png、p8-mid.png；print/web 文字层 print.txt、web.txt）。
