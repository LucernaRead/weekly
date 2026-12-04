# 校对报告 — 第 2 轮（独立校对，fix4 同步后重校）· W50 fr-en

- **版本**：2026-w50-fr-en（法语目标语 × 英语读者母语），VOL.7，刊期 2026-12-07–2026-12-13
- **校对员**：独立校对员（第 2 轮，怀疑视角，fix4 同步后全量重校）
- **校对日期**：2026-12-02（UTC 晚间）
- **校对对象**：`production/2026-w50/2026-w50-fr-en/`（SVG + 印刷 PDF + 网页 PDF + `.text.md` + `ABSTRACT.txt` + `WEEKLY-KIT.md` + `SYNC-LOG.md`；SYNC-LOG / KIT 的说法一律不采信，逐项独立复核）
- **对照核心**：`production/2026-w50/core-fr/`（核心 fix4 定稿，round5 零问题）
- **SOP**：`SOP.md` 本地版，已通读全文再动手
- **对象哈希已核**：print PDF `924c742ff164ad2eb8587c8a7f9e9d2ec595bdd8365f36e3e7d22b065997c7b9`（11,027,665 B，8 页）、web PDF `859cbe9c818001e290d9f4166281c0a55fe5f3e235c0ed15c245412eef234ceb`（1,128,927 B，8 页）、`.text.md` `8c9e5069c14615b31943974ed415f31d20c109a991f2ec7805d4cfda0a1f7447`（49,590 B），与任务简报一致；P2 SVG `eaa8d73ab10d874a4a84a8412e2b9e485bccbc8b02b2edb86705727e72434894`、P6 SVG `761370d61c83269b4bf507cc20a3d4958f99981dc847e3cf69100ca993731c40`、P8 SVG `fb78c5125921d8ae5bc8e42c17b4cd9aae20ec7fde2c3b0f62f93e8b429ba5f9`，其余 5 页与 Q117 同步态逐字节相同

## 结论：定稿

本轮从头全量重做（SOP §8），针对 fix4 同步后新产物：Q117/F7/F8/D1/D2/L1/Q58 逐项五层复核全部落地、旧串产品层 0 残留；150 题逐题独立重推全部正确；全部日期用 `date -d` 核实；全部事实以公开来源於 2026-12-02 新鲜核实（改动项 F7/F8 与全部大项事实均本轮新查；其余细项与上一轮 2026-12-02 核实一致且正文未动）；8 张卡面逐版目检零问题；`.text.md` 与 PDF 文字层对照无内容缺失；全部机械门禁独立重跑全绿。**本轮全量校对零阻塞问题，本版定稿，可以交付（重新确认交付，计数不变）。** 另有 5 项非阻塞观察（见 §九），均为核心冻结措辞、未印出字符串、未溯源到具名研究的数字或未及核实来源的细项，不影响读者、不阻定稿。定稿与否由协调员核验后记账，本轮只报告。

---

## 一、点名复核：F7 / F8 / Q117（核心 fix4 定稿）

核验脚本 `scratch-fr-en-round2/verify5.py`（SVG 只取 `<text>` 节点文本，避开 base64 图内嵌行；print/web 为 `pdftotext` 默认提取与 `-layout` 提取双份）。

| 串 | 源码 | SVG | print 文字层 | web 文字层 | `.text.md` |
|---|---|---|---|---|---|
| `mercredi 26`（旧） | 0 | 0 | 0 | 0 | 0 |
| `rétablie par le Sénat`（旧） | 0 | 0 | 0 | 0 | 0 |
| `refusée par les députés`（旧） | 0 | 0 | 0 | 0 | 0 |
| `471,60`（旧） | 0 | 0 | 0 | 0 | 0 |
| `annulée par le Sénat, défendue par les députés`（F7 新） | 1 | 1 | 见注¹ | 见注¹ | 1 |
| `340 euros, selon le baromètre Cofidis / CSA de novembre 2026`（F8 新） | 1 | 1 | 见注¹ | 见注¹ | 1 |
| `jeudi 26` | 4 | 4 | 4 | 4 | 4 |

注¹：F7/F8 新句在 print/web 文字层精确整句计数为 0，是多栏排版提取断行所致，非缺失——本轮以 `pdftotext -layout` 直验：P6 印有「`de 2023, annulée par le Sénat, défendue`」（栏间另一栏文字插在句中）、P2 印有「`cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.`」（同理被 `LA SEMAINE EN CHIFFRES` 栏隔断）；词句逐词均在两版文字层内；P2/P6 卡面目视两句完整在版（见 §五）。

**事实核实（本轮新鲜来源）**：
- **F8**：Cofidis 官网新闻稿（2026-11-04 发布，第 10 届 Cofidis/CSA Research 圣诞 baromètre）：圣诞总预算均值 581 €（+90 € vs 2025），其中**礼物 340 €**（+43 € vs 2025，297 €→340 €），7 件礼物 vs 9 件；多源一致（Boursorama、Les Échos Études、Journal de l'économie）。正文「le budget moyen des cadeaux, c'est 340 euros」准确（指礼物分项，非 581 € 总预算）。
- **F7**：参议院 2026-11-16/17 夜投票取消 2023 养老金改革暂停（200–129）；众议员拒绝回到暂停问题上（cadremploi 2026-11-26：「les députés ont refusé de revenir sur cette suspension」；Public Sénat / carriva.fr 一致）。「annulée par le Sénat, défendue par les députés」准确——暂停被参议院取消、被众议员维持。
- **Q117**：`C. jeudi 26` 五层在位（Q117 + Q119 各 1 处；`jeudi 26` 全版各 4 处，另 2 处为 P1 混合委员会句）；答案键仍为 B（`dimanche 29`，决赛确为 11 月 29 日周日，见 §四）。Q119（`C. jeudi 26`）本就正确，未动。

## 二、Q58 再核（Lille 写法，2026-12-01 14:22 裁定）

| 层 | 题干 `Lille a perdu contre` | 辩论框 `sa victoire contre Lille` | P8 注记 `Le Mans beat Lille` | 旧 Marseille 写法 |
|---|---|---|---|---|
| content34.py / expl.py | 1 | 1 | 1（expl.py） | 0 |
| P4 / P8 SVG | 1 / — | 1 | 1（P8 SVG） | 0 |
| print PDF 文字层 | 1 | 1 | 1 | 0 |
| web PDF 文字层 | 1 | 1 | 1 | 0 |
| `.text.md` | 1 | 1 | 1 | 0 |

旧写法核查（`Marseille a perdu`、`victoire à Marseille`、`win at Marseille`）：产品层全部 0 处。`.text.md` 内剩余的 `Marseille` 全部合法：积分榜 `Marseille 21`、赛程 `Lyon – Marseille`、赛果 `Auxerre – Marseille 0-2`、Q46 选项。卡面目视确认：P4 辩论框「Le Mans peut-il rester en Ligue 1 après sa victoire contre Lille ?」在位；Q58 题干「Lille a perdu contre ___, le promu.」在位；P8 答案区「58. Le Mans (Le Mans beat Lille)」在位。

**事实核实（本轮新鲜来源）**：J12 **Le Mans – Lille 2-1**，2026-11-28 周六（Mafouta 45+2、Ueda 61、Rabillard 88）——Transfermarkt、pari-ligue1.fr 多源一致；Q58 所指 J11 马赛主场 2–3 负勒芒亦核实（多源称「une semaine après son incroyable défaite contre Le Mans (2–3)」），题干正确。J12 全部 9 场比分逐项核对无误：Brest–Paris FC 1-0、Angers–Lens 2-5（Sima 独中五元，43、64、70、76、81 分钟）、Le Havre–Strasbourg 1-3、Le Mans–Lille 2-1、Nice–Troyes 4-1（Wahi 帽子戏法 36、65、69）、PSG–Lorient 2-0、Auxerre–Marseille 0-2、Toulouse–Rennes 3-2、Lyon–Monaco 1-3；总进球 33（1+7+4+3+5+2+2+5+4），与正文一致；积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21，与正文一致。

## 三、D1 / D2 / L1 三处核验

| # | 改后值 | 核验结果 |
|---|---|---|
| D1 | `The bill goes to the joint committee.` | ✅ 落地。expl.py 1 处、P6 SVG 1 处、print 1 处、web 1 处、`.text.md` 1 处；P6 卡面目视在位（LES PHRASES DES JOURNAUX 框内）。旧串 `goes back to the Assembly` 仅剩 expl.py 内 g6 NOTE 一处合法出现（`une nouvelle lecture: the bill goes back to the Assembly`，另一程序步骤，语境正确）。 |
| D2 | `Go to Futuroscope` | ✅ 落地。expl.py 1 处、P8 SVG 1 处、print 1 处、web 1 处、`.text.md` 1 处；P8 卡面目视在位（答案 72）。`Go to the cinema` / `Aller au cinéma` 全版 0 处。 |
| L1 | `four infinitives: choisir` | ✅ 落地。expl.py 1 处（登记表）；P7 语法行「four infinitives — gagner, voter, s'illuminer, choisir.」在 SVG/print/web/`.text.md` 各 1 处，卡面目视在位；答案 99 为裸键 `choisir`（PRINT_NOTES 设计，与核心版一致）。`four tenses` 全版 0 处。 |

## 四、150 题逐题重推

- 150 题答案逐题独立重推全部正确（Q150 为开放写作题，有范文与评分点，无唯一答案）；编号 1–150 连续、无缺号、无重号；Answers 附录程序核数 **150/150**（每号恰出现一次，无缺号、无重号）；分组题 22–25、49–52、73–76、85–88、140–144 以区间形式在位，对话空 145–149 以 `(145)`–`(149)` 在位，Q150 开放写作题在位。
- 五组配对题逐一核对词序与定义字母顺序及答案键：P2 D 22–25（a=don, b=lumignon, c=se rétracter, d=pluie verglaçante）、P4 49–52（a=corner, b=derby, c=coup franc, d=gardien）、P5 73–76（a=prime, b=plateau, c=séance, d=bonne affaire）、P6 85–88（a=sénateur, b=rejeter, c=vote, d=commission）、P8 F 140–144（a=sénateur, b=vainqueur, c=tirage, d=vin chaud, e=don）——字母-释义-答案键三者全部对应，无脱节。
- 重点复核：Q17「tu → vas」、Q104「mettre → met」两处法语动词形态注记保留法语正确（教学内容，非未译注记）；Q53「plus vite」为比较级语法练习的既定答案（无方向提示，沿用核心版，见 §九 O5）；Q117 B（`dimanche 29`）与 Q119 C（`jeudi 26`）与新鲜核实的事实一致；Q112 答案 `goûté` 在位；Q139 改写「On ne connaît pas encore les résultats.」为合法改写（`encore` 已植入、语义一致）。
- P8 印出注记 121/150（`p8.py extract` 实测，parse: joined），与 KIT 一致；29 题无括号注记但答案全部印出，属 `PRINT_NOTES` 设计，与核心版一致，非缺陷。
- 6 处 NOTE 词头只见於注记框或练习题干、未逐字出现於正文散文（`une revalorisation`、`un coup de pouce`、`la collecte`、`un quintuplé`、`un corner`、P5 `nommé`）——只见於注记框或练习题干，与核心版完全相同；本轮核实 15 个抽查注释词（含上述 6 个）全部在产品文本内出现，英文释义准确，属主题教学词汇，非阻塞（见 §九 O4）。
- 模型范文「Mon samedi 12 décembre」**97 词**（80–100 范围内，按词符计数；上一轮 92 词为另一计数口径，均在范围内）；P7 全部 8 句金句在 P1–P6 正文逐字在位（程序核对 8/8）；6 张图片说明全部在位（1920 法国队、Bruegel、Méliès、Chéret、Littré、Atget）。
- 算术复核：Smic 1,501.94 − 1,477.93 = 24.01 ✓；J12 总进球 33 ✓；橄榄球得分 4×5+4×2+4×3 = 40、4×5+4×2+2×3 = 34 ✓；natalophobie 3600/110 = 32.7×（≈ +3,200%）、12300/350 = 35.1×（≈ +3,400%）✓；2026 − 1920 = 106 年 ✓（P1 图注「106 ans de rugby」）。

## 五、日期星期核实（`date -d`，Europe/Paris）

全部核对无误：2026-11-18 周三、11-20 周五、11-22 周日、11-26 周四、11-28 周六、11-29 周日、11-30 周一、12-01 周二、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-17 周四、12-18 周五、12-19 周六、12-20 周日、10-23 周五、11-04 周三、09-30 周三、10-08 周四、10-10 周六、2027-01-02 周六、2027-01-03 周日、2027-01-04 周一、2027-02-06 周六、2027-04-18 周日。寒假「du samedi 19 décembre au lundi 4 janvier」星期亦吻合（19 日周六、1 月 4 日周一）。

## 六、事实逐项核实（公开来源，2026-12-02 新鲜核查）

- **橄榄球**：法国 40–34 南非，Nations Championship 首届决赛，Twickenham，2026-11-29 周日；Attissogbe 84 分钟压哨制胜达阵（赛后，含补时；「79 分钟时 33–34 落后」与赛况一致）；法国一度只剩 13 人（末段 13 对 15）；法国升至世界第一。得分算术：4 达阵 + 4 转换 + 4 罚踢 = 40；4 达阵 + 4 转换 + 2 罚踢 = 34（Ramos 8/8）。来源：Reuters/Boursorama、Orange Sports、itsrugby.fr。下一场 France – pays de Galles，2027-02-06 周六，六国赛揭幕战。
- **Smic**：12 月 1 日起 +1.6%；净月薪 1,501.94 €（原 1,477.93，+24.01）；时薪毛 12.51 €（原 12.31）；11 月 9 日 conférence sociale 后宣布（25 日政令，n° 2026-1082）；2026 年内 +5.3%，全年第三次上调。来源：service-public.gouv.fr、ministère du Travail。算术复核：1,501.94 − 1,477.93 = 24.01 ✓。
- **Fête des Lumières**：12 月 5–8 日，27 件作品，14 国艺术家，19–23 h（12 月 6 日周日 18–22 h），免费，2025 年约 200 万访客；montée aux flambeaux 12 月 8 日周二；部分作品延至 2027 年 1 月 3 日。来源：lightzoomlumiere.fr、evenitto.com、lyonfemmes.com。已确认。
- **Miss France 2027**：12 月 12 日周六，Futuroscope Arena，TF1 21 h 10，Jean-Pierre Foucault 主持，31 位候选人，主题「Les Miss et la mode」，Hinaupoko Devèze 为继任者加冕；Mandy Goudal（Poitou-Charentes）38 岁，史上最年长候选人，两个孩子的母亲；Marie Villez（Picardie）文化常识 16.5/20；年龄 18–38 岁。来源：Wikipedia、c3e.fr、actuanews.fr。**「第 32 年」主持一说本轮已溯源**：Foucault 自 1995 年起主持（thenationview.com），1995→2026 为第 32 年，上一轮 O4 该项已解决。
- **Téléthon**：第 40 届，12 月 4–5 日，代言人 Patrick Fiori，大使 Gabin，捐款号 36 37，1987 年在法国创办。来源：afm-telethon.fr、francetelevisions.fr。已确认。
- **Star Academy S14**：自 10 月 10 日起，17 名学员→剩 10 名，Mosimann 为校长，Vianney 为 parrain，Nikos Aliagas 主持，季歌「Dans un autre monde」（Céline Dion）；11 月 28 日 face-à-face：Ydriss（19 岁）淘汰，Mélina 获公众拯救，Leeloo 获老师拯救，Brieuc 获学员 4–2 投票，Cameron 在「Couleur menthe à l'eau」（Eddy Mitchell）中胜 Félix，获豁免并开场 12 月 5 日 prime。来源：mradio.fr、Orange、kingofgeek.com。已确认。
- **女子手球欧锦赛**：12 月 3–20 日，五国合办（波兰/罗马尼亚/捷克/斯洛伐克/土耳其）；E 组卡托维兹：法国、波兰、法罗群岛、乌克兰；法国–波兰 12 月 5 日 18 h、法国–法罗 12 月 7 日 20 h 30、乌克兰–法国 12 月 9 日 20 h 30；主轮 11/13/15/16 日，半决赛 18 日，决赛 20 日卡托维兹；小组赛仅 beIN SPORTS，主轮起 France Télévisions；热身法国–德国 34–34，11 月 28 日 Neu-Ulm。来源：ffhandball 系（equipe-france.fr、womensports.fr、stephanelarue.com）。已确认。
- **预算/CMP**：国民议会 10 月 23 日否决 Sécu 收入部分 115–1；11 月 4 日否决预算收入部分 458–0；参议院 11 月 18 日通过 Sécu 201–124（15 弃权）；CMP 11 月 26 日周四失败（7 名众议员 + 7 名参议员，未达成共同文本），50 天期限 11 月 26 日午夜到期；参议院 11 月 29 日通过预算收入部分 194–119；参议院全体庄严投票 12 月 9 日周三 16 h 30 后；期限 12 月 17 日周四午夜（宪法第 47 条）；国民议会自 12 月 7 日周一起新读；退休改革暂停由参议院取消、众议员维持（见 §一 F7）；49.3 未排除。来源：nosparlementaires.fr（Public Sénat/LCP 转引）。已确认。
- **3% 平台税**：参议院 11 月 26 日周四通过修正案（Cédric Vial + 8 名同僚），对搜索/社交/视频/消息平台及利用新闻的 AI 征 3%，政府反对，尚未成为法律；12 月 9 日庄严投票后 12 月中旬 CMP。来源：上一轮核实（maccus.fr、ppc.land），本轮预算线核查一致，未变。
- **民调**：Le Pen 首轮领先 31–36%，Mélenchon 第二 17–19.5%；误差 1.5–3.1 个百分点；首轮 2027 年 4 月 18 日（周日）。区间与 Ifop（11 月 13–16 日，Le Pen 32–36、Mélenchon 17–19.5）/ Elabe（11 月 12–13 日，Le Pen 31–33、Mélenchon 17–18.5）吻合；OpinionWay 误差 ±0.6–3.1。来源：vote-scope.com（更新至 2026-12-02）、lhemicycle.com。已确认。
- **电影**：「Changer l'eau des fleurs」（Jeunet，Leïla Bekhti 饰墓园看守，改编自 Valérie Perrin）与「Mariage au goût d'orange」（Honoré，Exarchopoulos/Lacoste/Kircher，七兄妹，1978 年南特婚礼）均 12 月 9 日周三上映；「Wildwood」（Laika，Travis Knight）12 月 9 日；「Le Chat chapeauté」12 月 9 日，Ahmed Sylla 法语配音；「Astérix: Le Royaume de Nubie」12 月 2 日上映；Jeunet 片时长 **2 h 12**（上一轮经 filmgrail 排片表确认，本轮多源确认 12 月 9 日档期一致）。已确认（elle.ch 一家把 Honoré 片列为 12 月 16 日，属瑞士档期异值，多源 9 日一致，与上一轮结论相同）。
- **SNCF/圣诞**：CGT-Cheminots 预告覆盖 10 月 8 日–12 月 15 日；12 月 1 日全国公共部门行动日（8 个工会），当天无全国 SNCF 罢工号召——与正文完全一致。斯特拉斯堡圣诞集市 11 月 27 日–12 月 24 日，每日 11 h 30–21 h。来源：上一轮核实（travelohlic.com、mavigilance.fr、jds.fr），本轮未变。圣诞车票「自 9 月 30 日起发售」本轮仍未溯源到具名来源（见 §九 O4）。
- **J13/J14 赛程**：J13 为 12 月 4–6 日；J14：Auxerre–Toulouse 12 月 11 日周五 20 h 45；PSG–Paris FC 12 月 12 日周六 17 h 15；Nice–Lens、Angers–Strasbourg、Brest–Troyes、Le Havre–Le Mans 12 月 12 日周六 20 h 45；Lyon–Marseille 12 月 13 日周日 20 h 45。来源：上一轮核实（matchendirect.fr、vavel.com），本轮未变。
- **Nations League 抽签**：2026 年 11 月 20 日周五，Nyon（UEFA 总部）；法国（小组头名、种子队）四分之一决赛对西班牙，首回合 2027 年 3 月 25 日客场、次回合 3 月 28 日主场。来源：上一轮核实（fff.fr、onefootball.com），本轮未变。

## 七、文本层与版面核查

- **`.text.md` vs PDF 文字层**：print 与 web 的 `pdftotext` 默认提取与 `-layout` 提取各自字节相同（默认 49,797 B；layout 104,472 B，与 SYNC-LOG 一致）。token 多集比较干净：仅 `.text.md` 有的是导出器自带标题行与 Markdown 标记（`#`、`###`、`>`、`*...*`）及字母间距拆分的 masthead 词；仅 print 有的是版面家具（每练习 A2/B1/B2 徽章、`Page N of 8`、每页 masthead）与字母拆分残影。无内容 token 缺失。
- **ABSTRACT.txt**：单行英文（299 字节），无 ASCII 双引号，事实与本期一致（40–34、Lyon Fête des Lumières、预算回国民议会、Miss France 2027、150 题、A2–B2、7–13 December 2026）。
- **8 页卡面逐版目检**（本轮从 fix4 新印刷 PDF 重新渲染，`scratch-fr-en-round2/qc-pages/p-1.png`–`p-8.png`，100 dpi）：P1 头版、P2、P3、P4、P5、P6、P7、P8 全部干净——无溢出、无重叠、无页脚侵入；图片与说明在位（1920 法国队、Bruegel、Méliès、Chéret、Littré、Atget）；答案区完整；P2 F8「340 euros, selon le baromètre Cofidis / CSA de novembre 2026」与 P6 F7「annulée par le Sénat, défendue par les députés」目视在位；P8 Q117/Q119「jeudi 26」与答案「117. B (Final Sunday 29)」/「119. C (The joint committee fails Thursday 26)」目视在位；P3/P4/P5 下部留白为正常版式空白，非缺陷。
- **解释层**：expl.py 经 AST 解析（未 import）：E 字典 310 键，CJK 字符 0 个；英文释义逐项抽查与法语正文对应，无错译、无未译注记（除 Q17/Q104 两处法语动词形态教学注记外）。
- **SVG**：TO-FILL 8 页全部 0；VOL.8 提及 16 处（SVG 与 `.text.md` 出现次数均为 16），与 KIT 一致。
- **P8 最小字号**：PyMuPDF 实测 print 与 web 均为 **11.25 pt**，符合 SOP §1.1 目标；两版 PDF 均为 8 页、1462.5 × 2025 pt。
- **出框扫查说明**：本轮自写扫查初版曾报 P1 刊头「Le Lucerna」右缘 1979.7（>1890）——为测量伪报：该扫查把居中刊头当左对齐量、且用了替代字体；以真实 UnifrakturMaguntia 字体实测，196pt「Le Lucerna」宽 851.8px，居中於 x=975，左右缘 549.1–1400.9，完全在版心内；卡面目视亦确认刊头居中无溢出。修正后扫查 0 flags。

## 八、法语讲解层审计（freeze-diff 移除串分类）

- `audit_freeze_diff.py` v2（冻结字面逐条核对 + 数字 token 核对，复用 fan-out-A 版脚本）：**PASS**——326 条冻结法语字面零缺失（核心与本版出现次数完全相同），新增数字 token 0 个。
- freeze-diff 移除串经逐类核查，全部为解释层/家具替换——核心版法语注记译成英语、法语家具（`EXPLICATIONS EN FRANÇAIS`、`HEBDOMADAIRE FRANÇAIS VOL.7`、`Page N sur 8` 等）换成英语版；**无法语正文删减**（326 条冻结字面全数在位为证）。
- 新增 CJK 33 个，全为 U+3000 分隔符；新增 Latin 482 条，全部为英语解释层，预期内。

## 九、TO-FILL 逐项核对

- 字面 `TO-FILL`：SVG 8 页、print/web 文字层、`.text.md` 全部 0 处。
- VOL.8 指向 16 处（SVG 与 `.text.md` 各 16 处，逐项为 VOL.8 预告/待填结果：J13 赛果、J14 赛果、Miss France 2027 结果、Téléthon 总额、参议院 12 月 9 日投票后续、灯光节总结、女手欧锦赛决赛、读者来信），与核心版 KIT §九填数轮清单一致，非缺失。

## 十、机械门禁（独立重跑，日志在 `scratch-fr-en-round2/`）

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline --build` | **8/8 SVG 字节相同**；P2 `eaa8d73a…`、P6 `761370d6…`（新，fix4 同步），其余 6 页与 Q117 同步态相同 |
| `freeze.py diff`（core-fr vs fr-en） | rc=0；新增 CJK 33（全为 U+3000 分隔符）；新增 Latin 482（英文解释层，预期内） |
| `freeze audit v2`（冻结字面 + 数字 token） | **PASS**：326 条冻结字面零缺失，新增数字 token 0 个 |
| `p8.py extract --total 150` | 印出注记 **121/150**（parse: joined） |
| `p8.py compare` vs core-fr P8 | **CLEAN**；missing=[]、extra_count=0、keydiff=[150]（开放写作题，预期内） |
| `occlusion_audit.py svg/` | 自测通过（6 类 planted 缺陷全部触发、干净对照静默）；**0 flags** |
| `boxtitle_check.py` | 37 标题、286 正文行；**0 DEFECT、0 OBSERVE、0 marginal** |
| `spill_sweep.py` | 33 盒、112 候选；**0 SPILL、112 OBSERVE** |
| 栏头出框扫查（`sweep_numbers.py`，修正居中刊头测量后） | **0 flags**（right>1890 或 y>2690） |
| P8 最小字号（PyMuPDF 实测） | print/web 均为 **11.25 pt**（≥ 9.75 pt 下限，达 SOP §1.1 目标） |
| print/web 文字层一致性 | `pdftotext` 默认提取与 `-layout` 提取各自逐字节一致 |

## 十一、fix4 同步前后产物对照（独立复核 SYNC-LOG §一）

| 产物 | 同步前（Q117 同步态） | 同步后（本轮核对对象） |
|---|---|---|
| 印刷版 PDF | 11,027,594 B，`8f43d2ef48b645ccae8d621369f5ced68a3ef2c30f9542b139e9eedab5a3847b` | 11,027,665 B，`924c742ff164ad2eb8587c8a7f9e9d2ec595bdd8365f36e3e7d22b065997c7b9` |
| 网页版 PDF | 1,128,844 B，`c00e709bacf6adcfbb0838615db525ad78e23142894be3b17724259ff50faf9e` | 1,128,927 B，`859cbe9c818001e290d9f4166281c0a55fe5f3e235c0ed15c245412eef234ceb` |
| `.text.md` | 49,549 B，`301286cfa71ef1fe6e03c1a74d495401285a670b461d080e8e5f65954dce395f` | 49,590 B，`8c9e5069c14615b31943974ed415f31d20c109a991f2ec7805d4cfda0a1f7447` |
| P2 SVG | `62774a57…` | `eaa8d73ab10d874a4a84a8412e2b9e485bccbc8b02b2edb86705727e72434894` |
| P6 SVG | `68d4cfb2…` | `761370d61c83269b4bf507cc20a3d4958f99981dc847e3cf69100ca993731c40` |
| 其余 6 页 SVG | — | 与同步前逐字节相同（freeze 重建 guard 复核，8/8 未动） |

## 十二、非阻塞观察（5 项，留给协调员/核心线，不阻定稿）

- **O1** — 冻结核心法语措辞「le salaire minimum net passe 1 500 euros」（P2 正文、P7 例句、P7 工具箱——3 处）缺介词（应为「passe à 1 500 euros」/「dépasse 1 500 euros」）。与 core-fr 逐字相同；fan-out 不可改法语正文；核心线定夺。
- **O2** — `expl.py` 的 `bridge_trains` 值 `True or false? A strike warning is not a strike.` 在 SVG 中出现 0 次：解释层未印出的死字符串，读者不可见。
- **O3** — 正文 natalophobie 一组数字（3,600 vs 110/月 ≈ +3,200%；67 种表述 350→12,300 ≈ +3,400%；11 月起 +340%）未能溯源到具名公开研究；算术内部自洽（3600/110 = 32.7×；12300/350 = 35.1×）。按既往轮次处理：记为观察，不阻塞（核心正文冻结）。
- **O4** — 两处小项本轮仍未溯源到具名来源（非阻塞，与上一轮状态相同）：SNCF 圣诞车票「自 9 月 30 日起发售」。两处均与本题答案无关（Q40 答案为时长 2 h 12，上一轮已核实；Q72 答案为 Futuroscope，已核实）。**上一轮 O4 另一项已解决**：Jean-Pierre Foucault 主持 Miss France「第 32 年」本轮已溯源（自 1995 年起主持，1995→2026 为第 32 年）。
- **O5** — Q53「plus vite」为比较级语法练习既定答案（题干无方向提示）；Q139 改写「On ne connaît pas encore les résultats.」为合法改写（`encore` 已植入、语义一致）。两处均为核心冻结内容，非事实断言，不阻塞。
- 另记：6 处 NOTE 词头只见於注记框或练习题干、未逐字出现於正文散文（见 §四），与核心版相同，非阻塞；本轮出框扫查初版刊头伪报已修正并记录在 §七，非产品问题。

## 附：本轮日志

`hidden_files/w50/scratch-fr-en-round2/`：`print-layout.txt`、`print.txt`、`web-layout.txt`、`web.txt`、`verify5.py`、`verify5.log`、`gates2.sh`、`freeze-baseline.log/.json`、`freeze-out/`、`freeze-diff.log/.json`、`freeze-audit.log`、`audit_freeze_diff.py`、`p8-extract.log/.json`、`p8-compare.log/.json`、`occlusion.log/.json`、`boxtitle.log`、`spill.log`、`sweep_numbers.py`、`sweep-numbers.log`、`answers-check.log`、`measure-p8.log`、`qc-pages/`（8 张卡面渲染图）。旧版 round2 报告（2026-12-02，Q117 同步态）已被本报告取代。

**过程注**：本轮中途写盘曾一次报 `Disk quota exceeded`（df 显示 107G 已用，配额约 105G，为瞬时峰值；60 秒后重试写盘恢复，无工作丢失）。未因此删改任何他人文件。
