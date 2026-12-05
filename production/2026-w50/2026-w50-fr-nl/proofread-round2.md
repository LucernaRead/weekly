# 独立校对报告 · 第 2 轮 — Le Lucerna 法语周报 VOL.7 荷兰语版（2026-w50-fr-nl）

- **刊期**：2026-12-07–2026-12-13；VOL.7；8 版；150 题。
- **校对员**：独立校对员（第 2 轮，全量重做；未复用第 1 轮结论，全部结论独立重推重跑）。
- **结论：定稿**——本轮全量校对零问题（fix1 六项全部落地；150 题逐题独立重推 149 题正确、Q150 为开放写作题、0 题错误；机械门禁全部通过；8 张卡逐版目检干净；事实外网复核无错）。
- **校对时间**：2026-12-01（UTC）。
- **校对范围**：SOP 全文已读（仓内 `SOP.md`，本地 commit 1462daca；git fetch 已失败，以本地 SOP 为准）；print PDF + web PDF + 8 SVG + 8 PNG 卡 + `2026-w50-fr-nl.text.md` 逐版精读；`expl.py` 全量逐项与核心版对照（310 键）；150 题逐题从题干 + 正文/图表独立重推再与 P8 答案键比对；事实逐项外网复核（见 §四）；机械门禁独立复跑（见 §六）。
- **工作目录**：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-fr-nl/`；scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-nl-round2/`（`gates-round2.log`、`freeze-diff-r6.json`、`p8-extract-r6.json`、`p8-compare-r6.json`、`occlusion-r6.json`、`print-r6.txt`、`web-r6.txt`、`print-layout-r6.txt`、`web-layout-r6.txt`、`p8-fontsize-r6.txt`、`crop-p4-mots-r6c.png`、`crop-p5-mots-r6.png`、`crop-p6-phrases-r6c.png`、`crop-p8-band-r6.png`）。
- **说明**：未改任何版文件，未重渲染，未跑 insert.py，未 commit，未 push，未发 Discord，未跑 lint --write，未手改 index.json，未取渲染锁；未直接 import content*.py（只用 diff 与文本提取核验）。门禁脚本只读重跑。fix1 前的第 1 轮报告（`proofread-round1.md`）与收尾核验（`FIX1-LOG.md` + `verify-r5/`）仅作问题清单来源，本轮全部结论独立重做。

## 一、产物核对（第 0 步，先于校对）

| 产物 | 实测 | FIX1-LOG 记录 |
|---|---|---|
| print PDF `La-Lucerna-VOL7-fr-nl.pdf` | 8 页，11,028,117 B，SHA-256 `71da053082e13627d20fab9b33a3e8665aa3d64a032ee225216112f25292f5c7` | 一致 |
| web PDF `La-Lucerna-VOL7-fr-nl-web.pdf` | 8 页，1,129,402 B（< 7 MB），SHA-256 `35b57153ad9fa89dcf30955fbacae38581445941bc985cc6e9d7d97f4058ade0` | 一致 |
| `.text.md` `2026-w50-fr-nl.text.md` | 50,600 B，SHA-256 `78ce00fed0c7e67170476249c90cc8e7e482c92d83ba7eeb410a3d79aa7d8397` | 一致 |
| 8 SVG SHA | 与 FIX1-LOG 所列 8 个 SHA 全量一致（p1 `b19b4222…`、p2 `004bde75…`、p3 `6f6e78fb…`、p4 `3fea5ffd…`、p5 `d49ce813…`、p6 `fc65fe30…`、p7 `b4709cdb…`、p8 `25c505c7…`） | 全部一致 |

- 法语核心层与核心版一致：`content12.py`、`content34.py`、`bslib4.py`、`run.py` 与核心版逐字节相同；`content56.py`、`content7.py`、`content8.py` 与核心版的差异仅为 KIT §五记录的三处字号补丁（`head_lire` 25→23、`head_outils` 27→22、`head_clinic` 23→21、P8 keys 15→14.5pt）；`svglib.py` 仅 `_D5_READER` 一行不同（`"cjk"`→`"latin"`）；`render.py` 仅 BASE 路径与印刷 PDF 名两处不同。
- `expl.py` 键集合与核心版完全相同（310 键，无缺键、无多键）。
- `stem_e1`–`stem_e5`（P8 E 节法语改写句）与核心版逐字相同（冻结）。
- 核心版（`core-fr`）第 4 轮校对结论为定稿（填数前核心）；本版法语层与该定稿核心逐字节一致（除上述字号补丁），故法语正文事实以核心定稿为准，本轮另对荷兰语讲解层与全部答案做独立全量核查，事实另做独立外网抽验（见 §四）。

## 二、fix1 六项逐项核验（全部落地）

### D1 — `box_senat`（P6「LES PHRASES DES JOURNAUX」第一则）✓ 落地
- 源码：`expl.py:133`「De tekst gaat naar de gemengde commissie.」
- 印出：P6 SVG 含「— De tekst gaat naar de gemengde / commissie.」；print 文字层第 1508 行「— De tekst gaat naar de gemengde」；`.text.md` 含全句 1 处；裁图 `crop-p6-phrases-r6c.png` 目视确认，方向正确（去往混合委员会）。
- 未改动项核实：`expl.py:47` 的 `g6`「une nouvelle lecture : de tekst gaat terug naar de Kamer」仍在（新读回议会，语境正确，未动）。

### D2 — `n_fill5f`（P8 答案 72 简析）✓ 落地
- 源码：`expl.py:297`「Naar het Futuroscope gaan」。
- 印出：P8 SVG「72. aller (Naar het / Futuroscope gaan)」；print 文字层第 2399–2400 行「72. aller (Naar het Futuroscope gaan)」；`.text.md` 附录含全句 1 处。

### R1-3 — P8 栏头与刊名粘连 ✓ 落地
- 源码：`expl.py:39` `band_p8`「EXERCICES & RÉPONSES　OEFENINGEN & ANTWOORDEN」。
- 实测：Newsreader SemiBold 46pt 下「OEFENINGEN & ANTWOORDEN」宽 770.2px，自 x=774.5 起至 1544.7；刊名「Le Lucerna」始于 x=1581.0——advance 间隙 36.3px，墨迹间隙约 39.5px（原 806.9px，advance 重叠 0.4px）。裁图 `crop-p8-band-r6.png` 目视确认栏头与刊名之间留出明显间距。

### R1-4 — P4 词表行出框 ✓ 落地
- 源码：`expl.py:158`「un point — een eenheid in de stand」。
- 印出：P4 SVG 词表行「un point — een eenheid in de stand」；`boxtitle_check.py` 0 DEFECT（见 §六）；裁图 `crop-p4-mots-r6c.png` 目视确认行在浅底框内；8 个 SVG 全版「klassement」0 处。
- 另核：词表标题「LES MOTS DU FOOT　VOETBAL」墨迹止于 x≈1850.0，框右缘 1862，余 12px。

### R1-5 — P5 词表行出框 ✓ 落地
- 源码：`expl.py:165`「un prime — de zaterdagavondshow」。
- 印出：P5 SVG 词表行「un prime — de zaterdagavondshow」；`boxtitle_check.py` 0 DEFECT；裁图 `crop-p5-mots-r6.png` 目视确认行在浅底框内；8 个 SVG 与 print/web 文字层「live-uitzending」均为 0 处（`expl.py:182` 的 `m_prime`「prime : de live-uitzending op zaterdag (a)」为另一条未印出的词汇注释，不在词表行内，与 FIX1-LOG 一致）。

### L1 — `n_gp3`（源码级）✓ 落地
- 源码：`expl.py:316`「vier infinitieven: choisir」。
- 未印出核实：「vier tijden」在 `expl.py`、8 个 SVG、`.text.md`、print/web 文字层中均为 0 处；Q99 不在 P8 印出注记集内（`p8.py extract` noted set 121/150 不含 99，与核心版一致）；P7 本页 gp3 译注「vier werkwoorden in de infinitief — gagner, voter, s'illuminer, choisir.」印出正确。

## 三、重点核查结论（任务指定的四项）

| 项 | 结论 |
|---|---|
| Q58 | **通过，不列为问题。**题干「Marseille a perdu contre ___ , le promu.」与核心版逐字一致；答案 Le Mans 独立核实正确：J11，2026-11-22（周日），Vélodrome，Marseille 2–3 Le Mans，多源一致（Orange、Flashscore/Soccerway、OneFootball、Sportradar；见 §四）。与 P4 正文 J12「Auxerre – Marseille 0-2」无矛盾（J11 负于 Le Mans，J12 客胜 Auxerre）；P4 辩论句「après sa victoire à Marseille」指的也是 J11 此役。 |
| D1 box_senat | **对，见 §二。**「De tekst gaat naar de gemengde commissie.」方向正确，已印出。 |
| D2 n_fill5f | **对，见 §二。**「Naar het Futuroscope gaan」地点正确，已印出。 |
| L1 n_gp3 | **对，见 §二。**「vier infinitieven: choisir」概念正确；未印出，源码级已修。 |

## 四、150 题逐题重推（独立重推，结论：149 题正确 + Q150 开放写作题，0 题答案错误）

方法：以 `.text.md` 全文 + 卡片为据，逐题从题干与正文/图表重推，再与 P8 答案键逐号比对；法语题干/答案键与核心版一致（§一 diff 结论 + freeze 差分无冻结法语串被移除，见 §六），荷兰语简析逐条与核心版对照（§九）。印出答案键与 `.text.md` 附录键逐号比对 0 不符（见 §六）。

- P1 Q1–10：1. 40（40-34）✓；2. Attissogbe（制胜 try）✓；3. treize（13 打 15）✓；4. 26（CMP 11 月 26 日失败）✓；5. 201（参议院 201–124）✓；6. 33（J12 九场 33 球）✓；7. B（胜南非）✓；8. B（CMP 失败）✓；9. C（Sima 5 球）✓；10. B（J13 为 12 月 4–6 日）✓。
- P2 Q11–25：11. lundi / 12. mardi / 13. mercredi / 14. dimanche（日期与星期逐项经 `date` 核验，见 §七）✓；15–18 futur proche（va augmenter / allons fêter / vas prendre / allez visiter）✓；19. B（Smic 净 1 501,94 €）✓；20. A（圣诞无 SNCF 罢工公告）✓；21. C（« natalophobie » 搜索 12 月暴涨）✓；22–25 配对 a/b/c/d ✓。
- P3 Q26–43：26. Vrai（27 件作品）/ 27. Faux（5 日开幕非 4 日）/ 28. Vrai（Miss France 12 月 12 日）/ 29. Faux（火炬游行 8 日非 5 日）/ 30. Vrai（Jeunet）✓；31. 27 / 32. 19 / 33. 12 / 34. 9 ✓；35–37 否定改写（ne…jamais / ne…pas）✓；38. Lyon / 39. 8 / 40. 2 h 12 / 41. gratuite / 42. 2（2025 年两百万访客）/ 43. 38 ans ✓。
- P4 Q44–61：44. A（40–34）/ 45. B（Sima 5 球）/ 46. A（PSG 榜首 29 分）/ 47. B（德比周六）/ 48. A（首战波兰）✓；49–52 配对 a/b/c/d ✓；53. plus vite / 54. plus grand / 55. moins longue ✓；56. 29 / 57. Lens / **58. Le Mans（见 §三，通过）** / 59. Paris FC / 60. 14e / 61. Katowice ✓。
- P5 Q62–78：62. B（周六）/ 63. B（学员投票淘汰 Ydriss）/ 64. B（3% 税）/ 65. A（Soprano 与 Angèle）/ 66. C（12 月 11 日周五）✓；67. samedi / 68. comédie musicale / 69. Soprano / 70. 10 / 71. comparer / 72. aller ✓；73–76 配对 a/b/c/d ✓；77. le prime / 78. 21 h 10 ✓。
- P6 Q79–96：79. B（10 月 23 日否决）/ 80. B（11 月 4 日 458–0）/ 81. B（Sécu 表决 11 月 18 日）/ 82. B（预算整体表决 12 月 9 日）/ 83. B（CMP 11 月 26 日失败）/ 84. C（总统大选首轮 2027 年 4 月 18 日）✓；85–88 配对 a/b/c/d ✓；89. plus long / 90. moins simple / 91. aussi important ✓；92. a échoué / 93. ont adopté / 94. va / 95. peut / 96. 18 avril 2027 ✓。
- P7 Q97–108：97. a gagné / 98. s'illumine / 99. choisir / 100. seront / 101. plus âgée / 102. vote / 103. échouait / 104. met ✓；105. La France a gagné le titre. / 106. Le Sénat vote mercredi. / 107. Il est prévu que le Sénat vote le budget. / 108. La Fête des Lumières commence samedi 5 décembre. ✓。
- P8 Q109–150：109. lundi / 110. Lyon / 111. résultats / 112. goûté / 113. propose（单数主语 le cinéma → propose，非 proposent）/ 114. aimé（avoir + 过去分词，宾语在后无配合）/ 115. jouent / 116. écrit ✓；117. B / 118. A / 119. C / 120. B（si + 未完成过去时 → 条件式 irais）/ 121. A（semble）/ 122. B（jouent）/ 123. A / 124. B ✓；125. A / 126. B / 127. A / 128. A / 129. A ✓；130. Le texte va revenir à l'Assemblée lundi. / 131. Si tu venais samedi, tu verrais les lumières. / 132. Elle a goûté le vin chaud à Lyon. / 133. Selon moi / 134. Il est prévu que le Sénat vote le budget. ✓；135–139 改写（déjà / plus vite / depuis / futur proche / pas encore）✓；140–144 配对 a/b/c/d/e ✓；145. quelle heure / 146. 21 h 10 / 147. un téléphone / 148. devant la / 149. prime ✓；150. 开放写作题，无键（答案区印 « Open vraag — … »，与核心版一致）✓。
- 编号：P8 答案区 1–150 号全部在场（print 文字层答案区脚本核对 150 号 0 缺失；`.text.md` 附录 150 键与印出键逐号比对 0 不符）；`.text.md` 题干 22–25、49–52、73–76、85–88、140–144 为区间合印，145–149 印在对话行内（第 1049 行），全文精读已确认均在；Q150 为写作题，题干见 P8 H 节。
- 级别分布：A2 52 · B1 75 · B2 23（与 KIT 一致；法语内容与核心版相同，核心版第 4 轮已核对无误）。

## 五、事实外网复核（本轮独立再验，法语/法语生态信源）

本轮新验（公开来源，多源一致）：
- 橄榄球：法国 40-34 南非，2026-11-29（周日）Twickenham，首届 Championnat des nations 决赛；Attissogbe 终场哨后制胜 try，法国 13 打 15（79 分钟时 33-34 落后），四 try 对四 try，法国升世界第一（Reuters/Boursorama、Orange Sports、Sportradar、fr.wikipedia 一致）。
- Q58：见 §三（Marseille 2–3 Le Mans，J11，2026-11-22，Vélodrome）。
- Smic：2026-12-01 起 +1,6%，净月薪 1 501,94 €（原 1 477,93 €，+24,01 €），时薪毛 12,31→12,51 €；11 月 9 日社会会议后宣布，2026-11-25 法令（décret n° 2026-1082）；2026 年内第三次上调，全年 +5,3%（service-public.gouv.fr、Légifrance，多家一致）。
- 预算/CMP：2026-11-26 CMP（7 议员 + 7 参议员）失败、无共同文本；参议院 11 月 18 日以 201–124 通过 Sécu 预算；国民议会 11 月 4 日以 458–0 否决预算收入部分；参议院 11 月 26 日通过 3% 税修正案 I-3054（Cédric Vial 等九名参议员，违政府意见），预算整体庄严表决 12 月 9 日，之后 12 月中旬混合委员会（ppc.land、maccus.fr、Pivot News 一致；此亦核实 P6 « 9 décembre » 日期无误）。
- 灯光节：2026 年 27 件作品、14 国艺术家、12 月 5–8 日四晚（周六 19–23、周日 18–22、周一/周二 19–23），火炬游行 12 月 8 日 Saint-Jean→Fourvière，免费（france.fr、visiterlyon.com、visiteenfamille.fr 一致）。
- 法国小姐 2027：2026-12-12（周六）Arena Futuroscope，31 名候选人（18–38 岁），TF1 21 h 10，主题 « Les Miss et la mode »，Hinaupoko Devèze（Miss France 2026）加冕继任者；Mandy Goudal（Poitou-Charentes）38 岁、两孩，史上最年长候选人、首位妈妈候选人（en.wikipedia、ouistarstravel、coulisses-tv.fr、ffeminin.com 一致；Foucault 第 32 年主持沿用第 1 轮已核实结论）。
- Téléthon：第 40 届，2026-12-04–05，Patrick Fiori 为 parrain，Gabin 为大使之一，自 1987 年起，捐款号 36 37（France Télévisions、AFM-Téléthon、fr.wikipedia 一致）。
- 其余事实（法甲 J12 九场比分与积分榜、女手欧锦赛赛程、Ifop 11 月 18 日 / Elabe 11 月 14 日民调、预算日程票数 115–1 / 458–0 / 194–119、斯特拉斯堡圣诞市场 11 月 27 日–12 月 24 日、学校假期 12 月 19 日–1 月 4 日、J14 赛程、Jeunet/Honoré 12 月 9 日上映、阿斯泰利克斯预映、六张公版图出处）沿用法语核心第 4 轮（定稿）已核实结论：本版法语正文与核心版逐字节相同（§一），freeze 差分证实无冻结法语串被移除（§六），本轮通读未发现与之矛盾的新表述。
- 说明：星学院 S14（Ydriss 11 月 28 日淘汰、Cameron 免疫、12 月 5/11 日黄金档）本轮一次外网检索工具失败，未重复请求；该组事实沿用第 1 轮独立核实（mradio.fr、stars-actu.fr、Le Parisien 转述一致）与核心版第 4 轮定稿结论；法语正文与定稿核心逐字节相同，本轮通读亦无矛盾表述。
- 红线：无国际政治；法国国内政治（预算、总统民调）合规。

## 六、机械门禁（本轮独立复跑，全部只读，rc 均为 0）

| 门禁 | 实测结果 |
|---|---|
| `tools/freeze.py baseline`（核心重跑） | **8/8 SVG byte-identical**，rc=0 |
| `tools/freeze.py diff`（核心 vs 本版） | 新增 CJK 37 个，全为 U+3000（全角空格分隔符）；新增 Latin 串 498（p1 +34/−25，p2 +53/−42，p3 +41/−37，p4 +59/−44，p5 +46/−35，p6 +38/−32，p7 +52/−36，p8 +221/−213），rc=0；19 条 >60 字符的移除串逐条核对，全为讲解层/家具法语串（家具标语、日程栏注记、P7 编者注、P8 写作说明），每条均有对应荷兰语新增串；P2 含数字的移除串 14 条全为日程栏/家具法语行，无数字 figure 串被移除；无冻结法语正文被移除 |
| `tools/p8.py extract --total 150` | 印出注记 **121/150**（parse: joined），rc=0 |
| `tools/p8.py compare`（核心 vs 本版） | **CLEAN**，noted=121，missing=[]、extra_count=0、keydiff=[150]（Q150 开放写作题），rc=0 |
| `tools/occlusion_audit.py svg/` | **0 flags**；自检 OK（6 类阳性对照全部触发，干净对照静默），rc=0 |
| `tools/boxtitle_check.py`（本版目录） | **0 DEFECT，0 OBSERVE，0 marginal**（40 标题、284 正文行），rc=0 |
| `tools/spill_sweep.py`（本版目录） | **0 SPILL**（33 boxes，117 candidates，117 OBSERVE 均为框外正常邻接文本），rc=0 |
| print/web 文字层 | 逐字节一致（plain 各 50,891 B；`-layout` 各 104,899 B），rc=0 |
| P8 最小字号（PyMuPDF，print/web p.8，505 spans） | 最小 **10.875pt**；< 9.75pt 为 0，达 SOP §1.1 下限；< 11.25pt 为 247 spans，未达目标值，属 SOP §1.1 第 4 步让步（与 KIT 一致） |
| 编号 | P8 RÉPONSES 区 1–150 号全部在场；`.text.md` 附录 150 键与印出键逐号比对 0 不符 |
| 金句 | 8 句，P7 印文与 P1–P6 正文逐字对应（核心版已校验 8/8）；P7 gp3 译注「vier werkwoorden in de infinitief」印出正确 |
| 范文 | 《Mon samedi 12 décembre》97 词，在 80–100 词要求内 |
| VOL.8 提及 | 16 处（`.text.md` 与 print 文字层一致），均为预告/指向（Téléthon 总额、J13/J14 赛果、法国小姐结果、12 月 9 日参议院投票、灯光节总结、读者来信），无预写结果 |
| 内部标签扫描 | `.text.md` 中 « · » 0 处；github / SOP / proofread / lint 检索无命中；VOL.7 提及 3 处（1× « VOL. 7 » + 2× « VOL.7 »） |
| ABSTRACT.txt | 一行荷兰语，无 ASCII 双引号，事实取自本期（Les Bleus 40-34、预算、灯光节、Miss France、第 40 届 Téléthon；150 题、A2–B2、7–13 december 2026） |
| PDF 页数 | print/web 各 8 页 |

## 七、日期核验（`date -d`，Europe/Paris）

2026-10-08 周四、10-10 周六、10-23 周五、11-04 周三、11-09 周一、11-18 周三、11-20 周五、11-22 周日、11-26 周四、11-27 周五、11-28 周六、11-29 周日、12-01 周二、12-02 周三、12-03 周四、12-04 周五、12-05 周六、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-17 周四、12-18 周五、12-19 周六、12-20 周日、12-24 周四、2027-01-02 周六、2027-01-03 周日、2027-01-04 周一、2027-02-06 周六、2027-04-18 周日——与本版全部星期标注一致（P1/P2 日程、P3 灯光节、P4 J14、P6 日历、P7 金句、Q11–14/Q109；另核：2026−1920=106 年与 P1 图注 « 106 ans » 一致）。

## 八、8 张卡面目检

- P1：干净。刊头、头条、图注（1920 年法国队合影，« 106 ans » 已核）、« À VOUS ! » Q1–6、QUIZ Q7–10、页脚均无溢出/遮挡。
- P2：干净。Bruegel 图及图注、« DIRE LA DATE » 七日行、练习 A–D 均无溢出/遮挡。
- P3：干净。Méliès 图及图注、« LES MOTS DE LA FÊTE »、« ZOOM »、« DATES À RETENIR »（dim. 3 jan. 为周日，已核验）均无溢出/遮挡。
- P4：干净。« LES MOTS DU FOOT » 词表「un point — een eenheid in de stand」在框内（裁图 `crop-p4-mots-r6c.png` 目视确认；标题墨迹止于 x≈1850，框右缘 1862）；其余干净。
- P5：干净。« MOTS DE LA TÉLÉ » 词表「un prime — de zaterdagavondshow」在框内（裁图 `crop-p5-mots-r6.png` 目视确认）；Chéret 图及图注无遮挡。
- P6：干净。「LES PHRASES DES JOURNAUX」第一则译注方向正确（裁图 `crop-p6-phrases-r6c.png` 目视确认）；日历表、练习区无溢出/遮挡。
- P7：干净。Littré 图及图注、三级精讲、金句 8 句、诊所 Q105–108、读者园地（已标明为编辑部示例）、VOL.8 预告均无溢出/遮挡。
- P8：干净。顶栏「EXERCICES & RÉPONSES　OEFENINGEN & ANTWOORDEN　Le Lucerna」间距明显（裁图 `crop-p8-band-r6.png` 目视确认）；答案区 1–150 完整，答案 72 简析「Naar het Futuroscope gaan」印出正确；Atget 图及图注无遮挡。

## 九、荷兰语讲解层对照小结

- `expl.py` 全部 310 个键与核心版逐项对照：键集合完全相同，无缺键、无多键；注记/词表/框注、家具/桥接/标题/侧栏逐项读过。
- 除 fix1 六项（均已落地，见 §二）外，其余荷兰语译注均忠实：g1–g6 词条、m_*/n_* 简析、gp1–gp8 语法点、桥接指令、家具串、日程栏、读者园地、VOL.8 预告均与法语原文/核心版对应，无新增事实、无漏译；与核心版完全相同的印出注记仅 #17 `(tu → vas)`、#104 `(mettre → met)`、#146 `(21 h 10)` 三条，均为语言中立内容（法语变位/时间值）；`stem_e1`–`stem_e5` 为冻结法语原文照用。
- 宽松释义逐项核对，均忠实于核心版法语原释，非本版新增：« une couronne — de prijs » 对核心 « une couronne — le prix »（g3 原释 « la couronne : le prix de la gagnante »）；« une étoile — een ster die schittert » 对核心 « un astre qui brille »；« une danse — passen op muziek » 对核心 « des pas en musique »；« un élève — een kandidaat van de school » 对核心 « un candidat de l'école »；« une œuvre — een schepping » 对核心 « une création »。
- 裁决项重申（不列为问题）：Q58 正确（见 §三）；`n_gp3` 注记按 PRINT_NOTES 设计未印入 P8（99 不在 121 印出集内，与核心版一致）；P8 顶栏粘连已修（见 §二）。

## 十、结论

**定稿。** 本轮全量校对零问题：第 1 轮 6 项问题（D1/D2/R1-3/R1-4/R1-5/L1）经 fix1 全部修复并逐项落地核验（源码 → SVG → print 文字层 → 卡面目视）；150 题答案键本身 0 错（Q150 为开放写作题）；Q58 通过（J11 2026-11-22 Marseille 2–3 Le Mans，多源核实）；其余事实、日期、编号、文字层、字号、冻结差分均通过；occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL；8 张卡逐版目检干净。

按 SOP §8.4，本轮为一整轮全量校对零问题，本版达到定稿标准，可交付。
