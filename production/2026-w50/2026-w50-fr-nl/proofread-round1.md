# 独立校对报告 · 第 1 轮 — Le Lucerna 法语周报 VOL.7 荷兰语版（2026-w50-fr-nl）

- **刊期**：2026-12-07–2026-12-13；VOL.7；8 版；150 题。
- **校对员**：独立校对员（第 1 轮，重派；前任 scratch 为空，本轮从头完整做）。
- **结论：未定稿**——6 项问题（5 项印出 major + 1 项源码级 minor），须按 SOP §8.4 修构建源码 → 整期重渲染 → 从头再做一轮全量校对。
- **校对时间**：2026-12-01（UTC）。
- **校对范围**：SOP 全文已读（仓内 `SOP.md`）；print PDF + web PDF + 8 SVG + 8 PNG 卡 + `2026-w50-fr-nl.text.md` 逐版精读；`expl.py` 全量逐项与核心版对照（171 条 note/gloss/box + 136 条家具/桥接/标题）；150 题逐题从题干 + 正文/图表独立重推再与 P8 答案键比对；事实逐项外网复核（见 §四）；机械门禁独立复跑（见 §五）。
- **工作目录**：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-fr-nl/`；scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-nl-proof1/`（`notes-sidebyside.txt`、`other-sidebyside.txt`、`p8-extract.{json,log}`、`p8-compare.{json,log}`、`freeze-nl.{json,log}`、`occlusion-nl.{json,log}`、`boxtitle.log`、`sweep.log`、`sweep_fr.py`、`print.txt`、`web.txt`、`print-layout.txt`、`web-layout.txt`、`p8-fontsize.log`、`crop-p4-mots.png`、`crop-p5-mots.png`、`crop-p8-band.png`）。
- **说明**：未改任何版文件，未重渲染，未跑 insert.py，未 commit，未 push，未发 Discord，未跑 lint --write，未手改 index.json，未取渲染锁；未直接 import content*.py（只用 diff 与文本提取核验）。门禁脚本只读重跑。

## 一、产物核对（第 0 步，先于校对）

| 产物 | 实测 | KIT 记录 |
|---|---|---|
| print PDF `La-Lucerna-VOL7-fr-nl.pdf` | 8 页，11,028,105 B，SHA-256 `9853863dcac6a6261b589440bb34d6043ea97a3792f45461e1ab40ac6dbe6d00` | 一致 |
| web PDF `La-Lucerna-VOL7-fr-nl-web.pdf` | 8 页，1,129,399 B（< 7 MB），SHA-256 `f8b7b7a2ef5f66ff062986a256437c4715feac27c10881adcdd67c3b0c6417d8` | 一致 |
| `.text.md` `2026-w50-fr-nl.text.md` | 50,602 B，SHA-256 `24a9db546c659b434a6642ecac287c3d3ab08db1323803a8ae85292812a4e4ea` | 一致 |
| 8 SVG SHA | p1 `b19b4222…`、p2 `004bde75…`、p3 `6f6e78fb…`、p4 `95500968…`、p5 `a50f3506…`、p6 `523e2533…`、p7 `b4709cdb…`、p8 `19eabee9…` | 全部一致 |

- 法语核心层与核心版一致：`content12.py`、`content34.py` 与核心版逐字节相同；`content56.py`、`content7.py`、`content8.py` 与核心版的差异仅为 KIT §五记录的三处字号补丁（`head_lire` 25→23、`head_outils` 27→22、`head_clinic` 23→21、P8 keys 15→14.5pt）；`svglib.py` 仅 `_D5_READER` 一行不同；`expl.py` 键集合与核心版完全相同（无缺键、无多键）。
- `stem_e1`–`stem_e5`（P8 E 节法语改写句）与核心版逐字相同（冻结）。

## 二、问题清单（6 项，全部须修）

### 主要（必须修，否则不得定稿）

**R1-1 — P6「LES PHRASES DES JOURNAUX」荷兰语译注方向写反（D1）**
- 位置：P6 右栏 `LES PHRASES DES JOURNAUX` 第一则；`expl.py` 的 `box_senat`。
- 现状（印出）：法语引文 « Le texte part en commission mixte. » 下的荷兰语译注为 « De tekst gaat terug naar de Kamer. »（“文本回到议会”）。
- 证据：法语说的是文本**去往混合委员会**（commission mixte），荷兰语却说文本**回到议会**（Assemblée）——方向正好相反。同一版 P6 正文与 g6 词条都写对了方向（« Le texte repart en nouvelle lecture »、« une nouvelle lecture : de tekst gaat terug naar de Kamer »，新读才是回议会），唯独此处译注把“去混合委员会”译成了“回议会”。SVG p6 文字层实测含该句；卡片 p6 目视确认。
- 定性：印出的内容错误（事实方向错），会直接教错读者。
- 修复指向：`expl.py` 的 `box_senat` 改为 « De tekst gaat naar de gemengde commissie. »（或 « naar de paritaire commissie »），与法语引文方向一致。

**R1-2 — P8 答案 72 简析写错地点（D2）**
- 位置：P8 `RÉPONSES — Pagina 5 —` 第 72 条；`expl.py` 的 `n_fill5f`。
- 现状（印出）：`72. aller (Naar de film gaan)`（“去看电影”）。
- 证据：Q72 题干是 « Pour voir la soirée, on peut ___ au Futuroscope. »（去 Futuroscope 看晚会），答案 `aller` 正确，但简析却写“去看电影”——Miss France 晚会在 Futuroscope，不在电影院；核心版对应简析为 « Aller au Futuroscope »。SVG p8 文字层实测含 « 72. aller (Naar de film »（跨行断为两行）；卡片 p8 目视确认。
- 定性：印出的内容错误（答案简析与题干地点矛盾）。
- 修复指向：`expl.py` 的 `n_fill5f` 改为 « Naar het Futuroscope gaan »。

**R1-3 — P8 栏头荷兰语标题撞上刊名（版头碰撞）**
- 位置：P8 顶栏（深绿带）：« EXERCICES & RÉPONSES　OEFENINGEN EN ANTWOORDEN » + 右侧 « Le Lucerna »。
- 现状（印出）：印为 « …OEFENINGEN EN ANTWOORDENLe Lucerna »——标题与刊名之间零间距，读成一个串。卡片 p8 目视确认（放大裁图 `crop-p8-band.png`）；字体实测：Newsreader SemiBold 46pt 下 « OEFENINGEN EN ANTWOORDEN » 宽 806.9px，自 x=774.5 起至 1581.4，而刊名 « Le Lucerna » 始于 x=1581.0（advance 重叠 0.4px，墨迹零间距）。核心版法语标题宽仅 610.5px，无此问题。
- 定性：版式缺陷（栏头与刊名粘连，P8 独有；其余 7 版栏头与刊名间距均正常）。
- 修复指向：缩短荷兰语栏头（如 « OEFENINGEN & ANTWOORDEN »）或降字号，修后目视复核栏头与刊名之间留出明显间距。

**R1-4 — P4 词表行超出浅底框右缘（+8.5px）**
- 位置：P4 右栏 `LES MOTS DU FOOT　VOETBAL` 词表第 5 行；`expl.py` 的 `mots_tennis` 之 « un point — een eenheid in het klassement »。
- 现状（印出）：`tools/boxtitle_check.py` 报 `[BODY] DEFECT over=+8.5px (right)`（核心版同一行 −22.0px）；放大裁图 `crop-p4-mots.png` 目视确认 « klassement » 的墨迹明显越出浅底框右缘、落在白底上。
- 定性：几何缺陷（文字出框，boxtitle 门禁红项）。
- 修复指向：缩短该条荷兰语释义（如 « een eenheid in de stand »），修后 boxtitle 重跑至 0 DEFECT 并目视复核。

**R1-5 — P5 词表行超出浅底框右缘（+15.5px）**
- 位置：P5 右栏 `MOTS DE LA TÉLÉ　TV` 词表第 2 行；`expl.py` 的 `mots_photo` 之 « un prime — de live-uitzending op zaterdag »。
- 现状（印出）：`tools/boxtitle_check.py` 报 `[BODY] DEFECT over=+15.5px (right)`（核心版同一行 −22.0px）；放大裁图 `crop-p5-mots.png` 目视确认 « zaterdag » 的墨迹明显越出浅底框右缘、落在白底上。
- 定性：几何缺陷（文字出框，boxtitle 门禁红项）。
- 修复指向：缩短该条荷兰语释义（如 « de zaterdagavondshow » 或 « de live-show op zaterdag »），修后 boxtitle 重跑至 0 DEFECT 并目视复核。

### 轻微（源码级，须随本次一并修）

**R1-6 — `n_gp3` 荷兰语写错语法概念（L1）**
- 位置：`expl.py` 的 `n_gp3`（P8 答案 99 的简析串）。
- 现状：`n_gp3` 为 « vier tijden: choisir »（“四个时态”）；核心版对应串为 « quatre infinitifs : choisir »（“四个不定式”）。Q99 的语法点是 « Une semaine en quatre temps : gagner, voter, s'illuminer, choisir »——四个**不定式**，不是四个时态；P7 本页的 gp3 译注本身写对了（« vier werkwoorden in de infinitief »）。
- 状态说明（已核实，非印出错误）：该串**未印出**——Q99 不在 `PRINT_NOTES` 集合内；« vier tijden » 在 8 个 SVG 与 `.text.md` 中均为 0 处（核心版的 « quatre infinitifs » 同样未印出）。故不影响本期印品，但源码串是错的，须修，否则一旦注记集合扩大即印错。
- 定性：源码级轻微错误。
- 修复指向：`expl.py` 的 `n_gp3` 改为 « vier infinitieven: choisir »。

## 三、重点核查结论（任务指定的四项）

| 项 | 结论 |
|---|---|
| Q58 | **通过，不列为问题。**题干 « Marseille a perdu contre ___ , le promu. » 与核心版逐字一致；答案 Le Mans 独立核实正确：J11，2026-11-22（周日），Vélodrome，Marseille 2–3 Le Mans，多源一致（Orange、Flashscore、OneFootball、Sportradar）。与 P4 正文 J12 « Auxerre – Marseille 0-2 » 无矛盾（J11 负于 Le Mans，J12 客胜 Auxerre）；P4 辩论句 « après sa victoire à Marseille » 指的也是 J11 此役。 |
| D1 box_senat | **错，见 R1-1。**本版荷兰语译注 « De tekst gaat terug naar de Kamer. » 方向错，应为去往混合委员会方向。 |
| D2 n_fill5f | **错，见 R1-2。**本版 « Naar de film gaan » 错，应为 « Naar het Futuroscope gaan »（核心版 « Aller au Futuroscope »）。 |
| L1 n_gp3 | **错，见 R1-6。**本版 « vier tijden: choisir » 错，应为 « vier infinitieven: choisir »（核心版 « quatre infinitifs : choisir »）；未印出，源码级。 |

## 四、150 题逐题重推（独立重推，结论：149 题正确 + Q150 开放写作题，0 题答案错误）

方法：以 `.text.md` 全文 + 卡片为据，逐题从题干与正文/图表重推，再与 P8 答案键逐号比对；法语题干/答案键与核心版一致（§一 diff 结论 + freeze 差分无冻结法语串被移除），荷兰语简析逐条与核心版对照（§六）。

- P1 Q1–10：1. 40（40-34）✓；2. Attissogbe（制胜 try）✓；3. treize（13 打 15）✓；4. 26（CMP 11 月 26 日失败）✓；5. 201（参议院 201–124）✓；6. 33（J12 九场 33 球）✓；7. B（胜南非）✓；8. B（CMP 失败）✓；9. C（Sima 5 球）✓；10. B（J13 为 12 月 4–6 日）✓。
- P2 Q11–25：11. lundi / 12. mardi / 13. mercredi / 14. dimanche（日期与星期逐项经 `date` 核验，见 §七）✓；15–18  futur proche（va augmenter / allons fêter / vas prendre / allez visiter）✓；19. B（Smic 净 1 501,94 €）✓；20. A（圣诞无 SNCF 罢工公告）✓；21. C（« natalophobie » 搜索 12 月暴涨）✓；22–25 配对 a/b/c/d ✓。
- P3 Q26–43：26. Vrai（27 件作品）/ 27. Faux（5 日开幕非 4 日）/ 28. Vrai（Miss France 12 月 12 日）/ 29. Faux（火炬游行 8 日非 5 日）/ 30. Vrai（Jeunet）✓；31. 27 / 32. 19 / 33. 12 / 34. 9 ✓；35–37 否定改写（ne…jamais / ne…pas）✓；38. Lyon / 39. 8 / 40. 2 h 12 / 41. gratuite / 42. 2（2025 年两百万访客）/ 43. 38 ans ✓。
- P4 Q44–61：44. A（40–34）/ 45. B（Sima 5 球）/ 46. A（PSG 榜首 29 分）/ 47. B（德比周六）/ 48. A（首战波兰）✓；49–52 配对 a/b/c/d ✓；53. plus vite / 54. plus grand / 55. moins longue ✓；56. 29 / 57. Lens / **58. Le Mans（见 §三，通过）** / 59. Paris FC / 60. 14e / 61. Katowice ✓。
- P5 Q62–78：62. B（周六）/ 63. B（学员投票淘汰 Ydriss）/ 64. B（3% 税）/ 65. A（Soprano 与 Angèle）/ 66. C（12 月 11 日周五）✓；67. samedi / 68. comédie musicale / 69. Soprano / 70. 10 / 71. comparer / 72. aller ✓（题干正确，唯简析错，见 R1-2）；73–76 配对 a/b/c/d ✓；77. le prime / 78. 21 h 10 ✓。
- P6 Q79–96：79. B（10 月 23 日否决）/ 80. B（11 月 4 日 458–0）/ 81. B（Sécu 表决 11 月 18 日）/ 82. B（预算整体表决 12 月 9 日）/ 83. B（CMP 11 月 26 日失败）/ 84. C（总统大选首轮 2027 年 4 月 18 日）✓；85–88 配对 a/b/c/d ✓；89. plus long / 90. moins simple / 91. aussi important ✓；92. a échoué / 93. ont adopté / 94. va / 95. peut / 96. 18 avril 2027 ✓。
- P7 Q97–108：97. a gagné / 98. s'illumine / 99. choisir / 100. seront / 101. plus âgée / 102. vote / 103. échouait / 104. met ✓；105. La France a gagné le titre. / 106. Le Sénat vote mercredi. / 107. Il est prévu que le Sénat vote le budget. / 108. La Fête des Lumières commence samedi 5 décembre. ✓。
- P8 Q109–150：109. lundi / 110. Lyon / 111. résultats / 112. goûté / 113. propose（单数主语 le cinéma → propose，非 proposent）/ 114. aimé（avoir + 过去分词，宾语在后无配合）/ 115. jouent / 116. écrit ✓；117. B / 118. A / 119. C / 120. B（si + 未完成过去时 → 条件式 irais）/ 121. A（semble）/ 122. B（jouent）/ 123. A / 124. B ✓；125. A / 126. B / 127. A / 128. A / 129. A ✓；130. Le texte va revenir à l'Assemblée lundi. / 131. Si tu venais samedi, tu verrais les lumières. / 132. Elle a goûté le vin chaud à Lyon. / 133. Selon moi / 134. Il est prévu que le Sénat vote le budget. ✓；135–139 改写（déjà / plus vite / depuis / futur proche / pas encore）✓；140–144 配对 a/b/c/d/e ✓；145. quelle heure / 146. 21 h 10 / 147. un téléphone / 148. devant la / 149. prime ✓；150. 开放写作题，无键（答案区印 « Open vraag — … »，与核心版一致）✓。
- 编号：P8 答案区 1–150 号全部在场（脚本核对 149 号 + 直查 « 150. Open vraag » 在场）；`.text.md` 题干 22–25、49–52、73–76、85–88、140–144 为区间合印，145–149 印在对话行内，全文精读已确认均在。
- 级别分布：A2 52 · B1 75 · B2 23（与 KIT 一致；法语内容与核心版相同，核心版第 3 轮已核对无误）。

## 五、事实外网复核（本轮独立再验，法语/法语生态信源）

本轮新验（公开来源，多源一致）：
- 橄榄球：法国 40-34 南非，2026-11-29（周日）Twickenham，首届 Championnat des nations 决赛；Attissogbe 终场哨后制胜 try（第 84/85 分钟），法国 13 打 15，四 try 对四 try、罚踢 4 对 2，法国升世界第一（FFR、Reuters/Boursorama、Orange Sports、Sportradar 一致）。
- Q58：见 §三（Marseille 2–3 Le Mans，J11，2026-11-22，Vélodrome）。
- Smic：2026-12-01 起 +1,6%，净月薪 1 501,94 €（原 1 477,93 €，+24,01 €），时薪毛 12,31→12,51 €；11 月 9 日社会会议后宣布，2026-11-25 法令（service-public.gouv.fr、Légifrance  decree n° 2026-1082，多家一致）。
- 预算/CMP：2026-11-26 CMP（7 议员 + 7 参议员）失败、无共同文本；文本回国民议会新读，社会事务委员会 11 月 30 日当周、全体会议 12 月 7 日起；50 天期限 11 月 26 日午夜到期；参议院 11 月 18 日以 201–124（15 弃权）通过 Sécu 预算；症结为 2023 退休改革暂停问题（AFP/Fortuneo、Cadremploi、LégiSocial、retraiteenfrance 一致）。
- 法甲 J12：九场比分与积分榜与本版逐字一致——Brest–Paris FC 1-0、Angers–Lens 2-5（Sima 五球）、Le Havre–Strasbourg 1-3、Le Mans–Lille 2-1、Nice–Troyes 4-1（Wahi 36'、65'、69'）、PSG–Lorient 2-0、Auxerre–Marseille 0-2、Toulouse–Rennes 3-2、Lyon–Monaco 1-3；共 33 球；PSG 29、Paris FC 23、Marseille 21、Brest 21（ligue1.com、universdusport.fr 等一致）。
- 灯光节：2026 年 27 件作品、14 国艺术家、12 月 5–8 日四晚（周六 19–23、周日 18–22、周一/周二 19–23），火炬游行 12 月 8 日 Saint-Jean→Fourvière，部分作品延至 2027-01-03，免费（france.fr、lightzoomlumiere.fr、jds.fr 一致）。
- 法国小姐 2027：2026-12-12（周六）Arena Futuroscope，31 名候选人，TF1 21 h 10，Jean-Pierre Foucault 第 32 年主持、Thierry Baumann 搭档，Hinaupoko Devèze（Miss France 2026）加冕继任者；Mandy Goudal（Poitou-Charentes）38 岁、两孩，史上最年长候选人、首位妈妈候选人（fr/en.wikipedia、actuanews.fr、Purepeople 一致）。
- 参议院 3% 税：2026-11-26 通过修正案 I-3054（Cédric Vial 等九名参议员），针对搜索引擎/社交/视频/通讯/AI 平台，违政府意见；预算整体庄严表决 12 月 9 日，之后 12 月中旬混合委员会（ppc.land、maccus.fr 一致；此亦核实 P6 « 9 décembre » 日期无误）。
- 星学院 S14：Ydriss 于 11 月 28 日 face-à-face 之夜淘汰（学员 4–2 挺 Brieuc；Mélina 公众救回、Leeloo 老师救回），剩 10 名学员；Cameron 战胜 Félix（« Couleur menthe à l'eau »）获免疫、将开场 12 月 5 日黄金档；本周为 comédie musicale，Soprano 与 Angèle 为嘉宾；12 月 5 日 21 h 10（mradio.fr、stars-actu.fr、Le Parisien 转述一致）。
- Téléthon：第 40 届，2026-12-04–05，Patrick Fiori 为 parrain，Gabin 为大使家庭之一，自 1987 年起，捐款号 36 37（France Télévisions、AFM-Téléthon、维基一致）。
- 其余事实（女手欧锦赛赛程、Ifop 11 月 18 日 / Elabe 11 月 14 日民调、预算日程票数 115–1 / 458–0 / 194–119、斯特拉斯堡圣诞市场 11 月 27 日–12 月 24 日、学校假期 12 月 19 日–1 月 4 日、J14 赛程、Jeunet/Honoré 12 月 9 日上映、阿斯泰利克斯预映、六张公版图出处）沿用核心版第 3 轮（定稿）已核实结论：本版法语正文与核心版逐字节相同（§一），freeze 差分证实无冻结法语串被移除（§六），本轮通读未发现与之矛盾的新表述。
- 红线：无国际政治；法国国内政治（预算、总统民调）合规。

## 六、机械门禁（本轮独立复跑）

| 门禁 | 实测结果 |
|---|---|
| `tools/p8.py extract --total 150` | 印出注记 121/150（parse: joined），与核心版同一集合（W49 PRINT_NOTES 设计） |
| `tools/p8.py compare`（核心 vs 本版） | **CLEAN**，noted=121，missing=[]、extra_count=0、keydiff=[150]（Q150 开放写作题） |
| `tools/occlusion_audit.py svg/` | **0 flags**；自检 OK（6 类阳性对照全部触发，干净对照静默） |
| `tools/boxtitle_check.py`（本版目录） | **2 DEFECT，0 OBSERVE，0 marginal**（40 标题、283 正文行）：P4 +8.5px、P5 +15.5px（见 R1-4、R1-5）——**红项** |
| `tools/freeze.py diff`（核心 vs 本版） | 新增 CJK 37 个，全为 U+3000（全角空格分隔符）；新增 546 条 / 移除 466 条（KIT §四所记 450/501 系槽位修复前旧版重跑数；本轮在现行 SVG 上重跑，实质结论不变）；19 条 >60 字符的移除串逐条核对，全为讲解层/家具法语串（家具标语、日程栏注记、P7 编者注、P8 写作说明），每条均有对应荷兰语新增串；P2 含数字的移除串 14 条全为日程栏/家具法语行，无数字 figure 串被移除；无冻结法语正文被移除 |
| 文字溢出扫描（`sweep_fr.py`，right>1890 或 y>2690） | **0 flags** |
| print/web 文字层 | 逐字节一致，各 50,889 B；`-layout` 亦一致，各 104,928 B |
| P8 最小字号（PyMuPDF，print PDF p.8，502 spans） | 最小 **10.88pt**；< 9.75pt 为 0，达 SOP §1.1 下限；< 11.25pt 为 246 spans，未达目标值，属 SOP §1.1 第 4 步让步（与 KIT 一致） |
| 编号 | P8 RÉPONSES 区 1–150 号全部在场 |
| 金句 | 8 句，P7 印文与 P1–P6 正文逐字对应（gp3 除外见 R1-6，该串未印出）；核心版已校验 8/8 |
| 范文 | 《Mon samedi 12 décembre》97 词，在 80–100 词要求内 |
| VOL.8 提及 | 16 处，均为预告/指向（Téléthon 总额、J13/J14 赛果、法国小姐结果、12 月 9 日参议院投票、灯光节总结、读者来信），无预写结果 |
| 内部标签扫描 | `.text.md` 中 « · » 0 处；github / SOP / proofread / lint 检索仅命中 « Soprano »（含 « sop » 子串），正文无内部标签；VOL.7 提及 3 处（1× « VOL. 7 » + 2× « VOL.7 »） |
| ABSTRACT.txt | 一行荷兰语，无 ASCII 双引号，事实取自本期（Les Bleus 40-34、预算、灯光节、Miss France、第 40 届 Téléthon；150 题、A2–B2、7–13 december 2026） |

## 七、日期核验（`date -d`，Europe/Paris）

2026-11-22 周日、11-26 周四、11-28 周六、11-29 周日、12-01 周二、12-03 周四、12-04 周五、12-05 周六、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-17 周四、12-18 周五、12-19 周六、12-20 周日、2027-01-03 周日、2027-02-06 周六、2027-04-18 周日——与本版全部星期标注一致（P1/P2 日程、P3 灯光节、P4 J14、P6 日历、P7 金句、Q11–14/Q109）。

## 八、8 张卡面目检

- P1：干净。刊头、头条、图注（1920 年法国队合影，« 106 ans »=2026−1920）、« À VOUS ! » Q1–6、QUIZ Q7–10、页脚均无溢出/遮挡。
- P2：干净。Bruegel 图及图注、« DIRE LA DATE » 七日行、练习 A–D 均无溢出/遮挡。
- P3：干净。Méliès 图及图注、« LES MOTS DE LA FÊTE »、« ZOOM »、« DATES À RETENIR »（dim. 3 jan. 为周日，已核验）均无溢出/遮挡。
- P4：**有缺陷**——« LES MOTS DU FOOT » 词表 « un point — een eenheid in het klassement » 越出浅底框右缘（见 R1-4）；其余干净。
- P5：**有缺陷**——« MOTS DE LA TÉLÉ » 词表 « un prime — de live-uitzending op zaterdag » 越出浅底框右缘（见 R1-5）；其余干净（Chéret 图及图注无遮挡）。
- P6：版面干净，但 « LES PHRASES DES JOURNAUX » 第一则译注方向写反（见 R1-1，目视确认）；日历表、练习区无溢出/遮挡。
- P7：干净。Littré 图及图注、三级精讲、金句 8 句、诊所 Q105–108、读者园地（已标明为编辑部示例）、VOL.8 预告均无溢出/遮挡。
- P8：**有缺陷**——顶栏 « OEFENINGEN EN ANTWOORDENLe Lucerna » 粘连（见 R1-3）；答案区 1–150 完整、Atget 图及图注无遮挡；答案 72 简析写错地点（见 R1-2）。

## 九、荷兰语讲解层对照小结

- `expl.py` 全部 307 个键与核心版逐项对照：注记/词表/框注 171 条、家具/桥接/标题/侧栏 136 条。
- 除 R1-1、R1-2、R1-6 三处外，其余荷兰语译注均忠实：g1–g6 词条、m_*/n_* 简析、gp1–gp8 语法点、桥接指令、家具串、日程栏、读者园地、VOL.8 预告均与法语原文/核心版对应，无新增事实、无漏译；与核心版完全相同的印出注记仅 #17 `(tu → vas)`、#104 `(mettre → met)`、#146 `(21 h 10)` 三条，均为语言中立内容（法语变位/时间值）；`stem_e1`–`stem_e5` 为冻结法语原文照用。
- 其余荷兰语措辞均可接受（例：« een klein vlammetje » 对应核心 « une petite flamme »；« een ster die schittert » 对应 « un astre qui brille »；« schitteren » 对应核心 « briller »）。

## 十、结论

**未定稿。** 本轮全量校对查出 6 项问题：R1-1（P6 译注方向反）、R1-2（P8 答案 72 简析地点错）、R1-3（P8 栏头撞刊名）、R1-4（P4 词表出框 +8.5px）、R1-5（P5 词表出框 +15.5px）为印出的主要问题，R1-6（`n_gp3` « vier tijden »）为源码级轻微问题。150 题答案键本身 0 错（Q150 为开放写作题）；Q58 通过（J11 2026-11-22 Marseille 2–3 Le Mans，多源核实）；其余事实、日期、编号、文字层、字号、冻结差分均通过；occlusion 0 flags、sweep 0 flags；唯 boxtitle 2 DEFECT 为红项。

修复后须按 SOP §8.4：改构建源码 → 整期重渲染 → 从头再做一轮全量校对，直至一整轮零问题方可定稿。
