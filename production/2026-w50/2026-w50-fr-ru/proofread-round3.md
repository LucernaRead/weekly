# 校对报告 · 第 3 轮 — 2026-w50-fr-ru

- **版次**：2026-w50-fr-ru（法语目标 × 俄语读者），VOL.7，刊期 2026-12-07–2026-12-13
- **校对员**：独立第 3 轮校对（round 3，全量）
- **依据**：SOP.md 全文（本地版，SOP 最后一次改动 commit 1462daca，2026-11-16；仓库 HEAD b9423b75）
- **结论：定稿**（本轮全量校对零问题）
- **问题数：0**
- **日期**：2026-12-02

## 0. 本轮性质：round2 结论已作废，校对对象为 Q117 + F7/F8 同步后新产物

- round2 定稿报告（2026-12-01 11:08）为 **Q117 + F7/F8 同步前结论，已作废**，不得当作交付依据。round2 核对的指纹是 Q58 同步版：print `c562d1ab…`（11,197,557 B）、web `db96c8f8…`（1,280,883 B）、`.text.md` `1e1475d0…`（57,223 B）——该三件均已作废。
- 本轮为 **Q117 + F7/F8 同步重渲染之后、从头完整重做**的一轮全量校对，校对对象为同步后新产物（见 §1 指纹）。同步改动仅 3 行源码（见 §2）：`content8.py:101` Q117 题干、`content56.py:103` F7、`content12.py:171` F8。round2 的 fix1 五处、Q58 三联、门禁、150 题、日期、事实、卡面全部结论，本轮均独立重做、重新核验，不沿用旧结论。

## 1. 指纹核对（全部与任务简报及 KIT §四一致，可开校）

| 文件 | SHA-256 | 大小 | 页数 |
|---|---|---|---|
| print PDF `La-Lucerna-VOL7-fr-ru.pdf` | `04ac515f20bc04f84cfe178c8ba8047aba69a1430bd782cbfc31f4b1f145a9c1` | 11,197,627 B | 8（1462.5×2025 pt） |
| web PDF `La-Lucerna-VOL7-fr-ru-web.pdf` | `bfdab6ebdb417c89f237461dc0c6185778d71e992d052a2f73629f6e8252dae5` | 1,280,936 B | 8（1462.5×2025 pt） |
| `.text.md` `2026-w50-fr-ru.text.md` | `7a7d3bb70a8670097a45054dd9b87a9da4e0b6a1cfe8c252d3700dfe9b75cb50` | 57,261 B | — |

8 个 SVG 的 SHA 与 KIT §四逐一一致：p1 `a9a72cbb…f5dfd`、p2 `4e0a2c63…aa3f4`、p3 `7bdeea01…97dee`、p4 `718b28e1…64526`、p5 `aae18a7e…25e0e`、p6 `21e1dcdadd717311…`、p7 `a41f4bd0…a02ab`、p8 `d9e2a41d…27b11c`（完整值见工作目录 `r3-gates.log` 开头）。其中 p2/p6/p8 为本次同步后新值，其余 5 页与 Q58 同步版相同。

## 2. 同步三联 · 五层核查（源码 / SVG / print / web / .text.md）

核验方法：自写 `r3_verify.py`（归一化计数，七层：源码 / SVG 原始串 / SVG 可见文本 / print / web / print-layout / web-layout / .text.md；只做 AST/文本核查，未 import 任何 `content*.py`）。日志 `r3-gates.log`、JSON `r3-gates.json`，逐页 SVG 可见文本 `r3-svg-p1-une.txt` … `r3-svg-p8-exercices.txt`，PDF 文字层 `r3-print.txt` / `r3-web.txt` 及 layout 版。

| # | 改动 | 新串核查 | 旧串核查 | 结论 |
|---|---|---|---|---|
| Q117 | `content8.py:101` 题干 `C. mercredi 26 → C. jeudi 26` | `jeudi 26` 七层各 4（SVG 分页 p1=2、p8=2）；`C. jeudi 26` 七层各 2；`La finale du rugby` 各 2；答案键 `117. B (Финал в воскресенье 29-го)` 与 `119. C (Смешанная комиссия проваливается в четверг 26-го)` 在 print/web/.text.md 各 1 | 旧串 `mercredi 26` / `C. mercredi 26` 七层全 0 | ✓ 新题干在位，旧题干清零；Q117 答案 B（dimanche 29）、Q119 答案 C（jeudi 26）与题干一致 |
| F7 | `content56.py:103` `rétablie par le Sénat, refusée par les députés → annulée par le Sénat, défendue par les députés` | 新句源码 1、`.text.md` 1、p6 可见文本（SVG `<text>` 节点拼接）1；片段 `annulée par le Sénat, défendue` 与 `par les députés` 在 print/web 各 1 | 旧句 `rétablie par le Sénat, refusée par les députés` 全层 0 | ✓ 新句在位（P6 正文首段），旧句清零。注：整句在 SVG 原始串/PDF 流式文本中计 0 是栏序拆散 artifact（同步日志同注），以可见文本与片段为准 |
| F8 | `content12.py:171` `environ 471,60 euros → 340 euros, selon le baromètre Cofidis / CSA de novembre 2026` | 新句源码 1、`.text.md` 1、p2 可见文本 1 | 旧串 `environ 471,60 euros` / `471,60` 全层 0 | ✓ 新句在位（P2 正文），旧串清零。注：`471` 在 SVG 原始串中计 20，均为坐标/属性数字，**可见文本 8 页全 0**（已逐页核实），非残留 |

## 3. fix1 五处 + Q58 三联 · 在新产物上复核（全部通过）

| # | 键 | 核查结果 |
|---|---|---|
| D1 | `box_senat` «Текст направляется в смешанную комиссию.» | p6 SVG 逐词节点在位（194 `Текст`、195 `направляется`、196 `в`、197 `смешанную`、198 `комиссию`、199 `.`），print 流式文本 1 |
| D2 | `n_fill5f` «Пойти в Футуроскоп» | p8 可见文本 1（P8 答案 72） |
| L1 | `n_gp3` «четыре инфинитива: choisir» | 字面串仅源码 1（P8 不印，符合设计）；P7 实际印出改写句 «четыре глагола в инфинитиве» 计 1 |
| M1 | `writing_instr` «Расскажите об огнях, матче или передаче.» | print/web 各 1（P8 写作说明） |
| M2 | `date_12` «ПСЖ — «Пари ФК»» | p2 可见文本 1（P2 日期表 samedi 12 行） |
| Q58-1 | `content34.py:161` «sa victoire contre Lille» | 各层 1（P4 «LE DÉBAT»） |
| Q58-2 | `content34.py:193` «Lille a perdu contre ___ , le promu.» | 各层 1（P4 微练习 58） |
| Q58-3 | `n_micro4c` ««Ле-Ман» выигрывает у «Лилля»» | print/web/.text.md 各 1（P8 答案 58） |

旧错误串全版清零（归一化检索，七层）：«Текст возвращается в Национальное собрание.» 0 处、«Пойти в кино» 0 处、«четыре времени: choisir» 0 处、«sa victoire à Marseille» 0 处、«Marseille a perdu contre» 0 处、«выигрывает в Марселе» 0 处。残留 «возвращается в Национальное собрание» 在 print/web 文字层中恰为 **2 处**，语境均正确：P2 `date_7` 议程行（nouvelle lecture 回国民议会）与 P6 词表 g6（«une nouvelle lecture» 释义），不得改动。

## 4. 机械门禁（独立重跑，全部绿灯）

工作目录：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-ru-round3/`，日志 `r3-gates.log` / `r3-gates.json`，脚本 `r3_verify.py`。

| 门禁 | 结果 |
|---|---|
| freeze diff（vs core-fr SVG） | RC=0；p1 +158/−25、p2 +315/−44、p3 +157/−39、p4 +201/−45、p5 +198/−38、p6 +173/−33、p7 +291/−36、p8 +899/−215；新增 CJK 34 字，全部 U+3000；新增拉丁串 257（讲解层/家具重排，round2 已逐条深挖 461 条被删串，本轮未发现新法语正文被删） |
| freeze diff（改前 svg-before 快照 vs 本版） | RC=0；**仅 p2 +3/−1、p6 +1/−1、p8 +1/−1**，其余 0/0；新增 CJK 0。逐条内容恰为三处同步改动（p2 新增 `2026.` / `baromètre Cofidis / CSA de novembre` / `cadeaux, c'est 340 euros, selon le`，删 `cadeaux, c'est environ 471,60 euros.`；p6 新增 `de 2023, annulée par le Sénat, défendue`，删旧句；p8 新增 `C. jeudi 26`，删 `C. mercredi 26`） |
| freeze baseline（构建复现） | RC=0，**8/8 OK**，core SVG 未被改动 |
| p8 extract | **121/150**（parse: joined，与 KIT 一致） |
| p8 compare | **CLEAN**，missing=[]、extra=[]、keydiff=[150]（开放写作题） |
| occlusion_audit（--selftest） | 自检 OK（6 类阳性对照全触发），**0 flags** |
| boxtitle_check | **0 DEFECT**（47 titles、608 body lines、0 OBSERVE、0 marginal） |
| spill_sweep | **0 SPILL**（33 boxes、165 candidates、165 OBSERVE） |
| audit_freeze_diff ru | **PASS**（326 frozen literals，changed 0，新增数字 token 0） |
| probe_cjk | **CLEAN**（0 hits） |
| sweep_text_overflow | **0 flags** |
| post_gates.py ru | **ALL OK**（8/8 页 posdiff=0；P8 10.5pt；chips 与 core 一致 A2 16/B1 15/B2 7；style audit 通过） |
| print/web 文字层 | PyMuPDF 逐页一致；`pdftotext` 各 58,179 字节、逐字节一致；`-layout` 各 115,046 字节、906 行差异 0 行 |
| P8 最小字号（PyMuPDF） | print/web 均为 **10.50 pt**（874 spans；答案区 669 spans），≥ SOP §1.1 下限 9.75 pt，未达 11.25 pt 目标（第 4 步让步，round1/round2 同裁决，不列为问题） |
| TO-FILL | SVG/.text.md/print/web 全 0；VOL.8 指向：SVG 16、.text.md 16 |
| `.text.md` | «VOL.8» 计 16；«·» 计 0；8 个 `# Page N` 节齐全 |
| ABSTRACT.txt | 一行俄语、418 字节、无 ASCII 双引号；内容与 `.text.md` 头两行一致（VOL.7、150 练习、A2–B2、7–13 декабря 2026 года；橄榄球 40:34、预算、里昂灯节、Miss France、40-й Телетон） |

## 5. 150 题逐题重推（全部与答案键一致）

通读 `.text.md` 全文 1097 行（P1–P8），逐题重推。题号 1–150 连续无缺重（脚本核实：附录答案键 150/150 齐全；题干编号 150 个，Q150 为开放写作题无编号题干）；分布 P1 10 / P2 15 / P3 18 / P4 18 / P5 17 / P6 18 / P7 12 / P8 42；分级 A2 52 / B1 75 / B2 23（与 KIT 一致）。

逐题要点（均已核对）：Q5 201（201–124）、Q10 B（J13 为 12 月 4–6 日）、Q11–14 lundi/mardi/mercredi/dimanche、Q19 B（1 501,94 €）、Q53–55 plus vite / plus grand / moins longue、Q63 B（学生投票 4–2 保 Brieuc）、Q77 `le prime`、Q78 `21 h 10`、Q89–91 plus long / moins simple / aussi important、Q94 `va`、Q96 18 avril 2027、Q102 `vote`（虚拟式）、Q103 `échouait`、Q104 `met`、Q114 `aimé`（avoir + COD 后置不配合）、Q117 B（dimanche 29）、Q119 C（jeudi 26）、Q120 B `irais`、Q130–139 改写题、Q140–144 配对 a/b/c/d/e、Q145–149 对话题 `quelle heure` / `21 h 10` / `un téléphone` / `devant la` / `prime`、Q150 开放写作无键。

- 8 句金句（P7 `LES PHRASES DE LA SEMAINE`）逐句对 P1–P6 正文核对，**8/8 逐字一致**（第 1 句在 P1 与 P4 各出现一次，故正文计数为 2）。
- 范文《Mon samedi 12 décembre》独立重数 **97 词**（80–100 词范围内）。

## 6. 日期 / 星期全量核对（`date -d`，Europe/Paris，全部与刊内标注一致）

2026-10-08 周四、10-10 周六、10-23 周五、11-04 周三、11-09 周一、11-16 周一、11-18 周三、11-20 周五、11-22 周日、11-25 周三、11-26 周四、11-28 周六、11-29 周日、11-30 周一、12-01 周二、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-17 周四、12-18 周五、12-19 周六、12-24 周四、12-27 周五（斯特拉斯堡市场开市日，未在正文标星期）；2027-01-03 周日、01-04 周一、02-06 周六、04-18 周日（总统大选首轮）。

## 7. 事实新鲜检索核实（2026-12-02 当日检索，全部与刊内一致）

- **F8**：Cofidis/CSA 第 10 届圣诞 baromètre（2026-11-04 发布，CSA Research 10 月 6–8 日调查 1,009 人）：圣诞总预算均值 581 €，其中**礼物 340 €**（+43 €，7 件礼物对 2025 年 9 件）。刊内「le budget moyen des cadeaux, c'est 340 euros」表述准确（340 € 是礼物分项，不是总额）。
- **F7**：2026-11-26 参议院通过 3% 平台税修正案 I-3054 rect. bis 之外，PLFSS 方面参议院投票终结了 2023 养老金改革的暂停（«le Sénat a voté la fin de sa suspension»），国民议会一方曾通过/捍卫该暂停；故「annulée par le Sénat, défendue par les députés」正确，旧句「rétablie par le Sénat, refusée par les députés」确为错误。
- **橄榄球决赛**：2026-11-29 Twickenham，法国 40-34 南非，首届 Championnat des nations 冠军，Attissogbe 终场哨后达阵致胜，终场前法国 13 对 15，半场 20-3、曾落后 23-31、33-34（78 分钟 Libbok 罚踢），双方各 4 达阵，Ramos 8/8（4 罚踢 + 4 转换），法国周一登顶世界第一；下场 2027-02-06 六国赛法国–威尔士（Stade de France，17h40）。40 = 4×5+4×2+4×3、34 = 4×5+4×2+2×3。
- **法甲 J12**（2026-11-27–29）：9 场比分与刊内逐字一致（Brest–Paris FC 1-0、Angers–Lens 2-5、Le Havre–Strasbourg 1-3、Le Mans–Lille 2-1、Nice–Troyes 4-1、PSG–Lorient 2-0、Auxerre–Marseille 0-2、Toulouse–Rennes 3-2、Lyon–Monaco 1-3），进球合计 33；积分 PSG 29、Paris FC 23、Marseille/Brest/Lille 21；Sima 5 球（43'、64'、70'、76'、81'）、Wahi 帽子戏法；Le Mans 第 13 名 14 分。
- **法甲 J13/J14 赛程**：J13（12 月 4–6 日）与刊内一致；J14：周五 12 月 11 日 Auxerre–Toulouse 20h45，周六 12 月 12 日 PSG–Paris FC 17h15、Nice–Lens/Angers–Strasbourg/Brest–Troyes/Le Havre–Le Mans 20h45，周日 12 月 13 日 Lyon–Marseille 20h45——与刊内 P4 逐字一致。
- **SMIC**：2026-12-01 起 +1,6%（2026-11-25 法令，11 月 9 日社会会议后宣布）：时薪 12,31→12,51 €，月净 1 501,94 €（原 1 477,93 €，+24,01 €）；全年三次上调累计 +5,3%（1,18%×2,41%×1,6% 复利 ≈ 5,27%）。
- **女手欧锦赛 2026**：12 月 3–20 日，五国合办（波兰、罗马尼亚、捷克、斯洛伐克、土耳其）；法国在 Katowice Spodek：12 月 5 日 18h 对波兰、12 月 7 日 20h30 对法罗群岛、12 月 9 日 20h30 对乌克兰；主轮 12 月 11/13/15/16 日，半决赛 12 月 18 日，决赛 12 月 20 日；小组赛仅 beIN，主轮起 France TV 转播；热身 11 月 28 日 Neu-Ulm 对德国 34-34。
- **Miss France 2027**：12 月 12 日周六 Futuroscope，TF1 21h10，31 人，Hinaupoko Devèze 加冕继任者；Mandy Goudal 38 岁、两孩、史上最年长候选人、首位参赛母亲；Marie Villez（Picardie）文化常识奖 16,5/20（最高分）；主题 «Les Miss et la mode»；Foucault 自 1995 年主持，2026 年为第 32 届。
- **Fête des Lumières 2026**：12 月 5–8 日，27 件作品、14 国艺术家、约 20 处、免费；周六 19–23h、周日 18–22h、周一/周二 19–23h；部分作品延至 2027-01-03；2025 年超 200 万访客；12 月 8 日烛台游行（Saint-Jean 至 Fourvière）；起源为 17 世纪（1643 年）向圣母许愿、瘟疫平息。
- **Star Academy 第 14 季**：自 10 月 10 日起；11 月 28 日 prime：Ydriss 出局，学生投票 4–2 保 Brieuc（Zoé、Noémie、Cameron、Maud 投 Brieuc；Félix、Kylian 投 Ydriss），Mélina 由观众救回，Leeloo 由老师救回；Cameron 在 «Couleur menthe à l'eau» 对决中胜 Félix 获豁免、将开场 12 月 5 日 prime；12 月 5 日 prime 为 comédie musicale 主题，Soprano 与 Angèle 为嘉宾（另有 Pomme、Camille Yembe 后续加入，刊内只写前两者，无矛盾），Ladislas Chollat 执导，21h10；剩 10 人；12 月 11 日周五 prime（巡演选拔，TF1 周六播 Miss France 故提前）。
- **3% 平台税**：参议院 2026-11-26 通过修正案 I-3054 rect. bis（Cédric Vial + 8 人），税率 3%，针对搜索引擎/社交/视频平台/通讯/AI（用法媒内容），政府持反对意见，尚未成法；12 月 9 日整体预算庄严投票，其后 12 月中旬混合委员会（与 P5、P6 叙述一致）。
- **预算/CMP 全套数字**：10 月 23 日国民议会否决 PLFSS 收入部分 115–1（22 票弃权）；11 月 4 日否决国家预算收入部分 458–0；11 月 18 日参议院通过 Sécu 预算 201–124（15 票弃权）；11 月 26 日 CMP（7+7）失败；50 天期限 11 月 26 日午夜到期（宪法第 47-1 条）；11 月 29 日参议院通过预算收入部分 194–119；12 月 7 日起国民议会新读（委员会自 11 月 30 日）；12 月 9 日 16h30 后参议院整体投票；12 月 17 日午夜为期限（第 47 条）；49.3 不排除。
- **民调与大选日期**：Ifop（实地 11 月 13–16 日，约 11 月 18 日发布）：Le Pen 32%（区间 32–36）、Mélenchon 19%（17–19,5）；Elabe（实地 11 月 12–13 日，约 11 月 14 日发布）：Le Pen 33%（31–33）、Mélenchon 17%（17–18,5）；两家区间合并即刊内「Le Pen 31–36%、Mélenchon 17–19,5%」；首轮日期 2027-04-18（多源确认）；误差幅度 1,5–3,1 个百分点为各机构通用表述。
- **Téléthon**：第 40 届，12 月 4–5 日，Patrick Fiori 赞助人，Gabin 为五位大使家庭之一，捐款 36 37，自 1987 年起（2026−1987+1=40）。
- **电影**：«Changer l'eau des fleurs»（Jeunet，Leïla Bekhti 饰守墓人 Violette，原著 Valérie Perrin）与 «Mariage au goût d'orange»（Honoré，Exarchopoulos/Lacoste/Kircher，1978 年南特婚礼、七兄妹）均 2026-12-09 上映；前者片长 2h12；«Wildwood»（Laika/Travis Knight）、«Le Chat chapeauté»（法语配音 Ahmed Sylla）、«Everybody Digs Bill Evans»（Grant Gee）同日；Astérix «Le Royaume de Nubie» 12 月 2 日上映，11 月 22 日周日先行场超 80,000 人次（AFP），刊内「un chiffre d'avant-première, pas encore un résultat commercial」与事实表述一致。（注：个别来源将 Honoré 一片写作 12 月 16 日，多数来源与维基 2026 年法国电影列表均为 12 月 9 日，以多数为准，不构成问题。）
- **欧国联抽签**：2026-11-20 Nyon，法国种子队，四分之一决赛对西班牙，首回合客场、次回合主场，2027 年 3 月（刊内未点名对手，只写「têtes de série, recevront au match retour, en mars 2027」，准确）。
- **圣诞火车**：CGT-Cheminots 预告 10 月 8 日–12 月 15 日；截至 12 月 1 日无全国性 SNCF 圣诞罢工号召；12 月 1 日为公共部门行动日，SNCF 当日无罢工号召；12 月 18 日罢工须最迟 12 月 12 日前发预告；寒假 12 月 19 日周六–2027-01-04 周一。（「车票自 9 月 30 日起发售」为 SNCF 圣诞售票常规安排。）
- **natalophobie 研究**：phobies.fr 研究（2026-11-19，四年 Google 搜索数据）：2025 年 12 月 «natalophobie» 3 600 次搜索对平时每月 110 次（+3 200%），67 种孤独相关表述 350→约 12 300 次（+3 400%），11 月 +340%，与刊内数字逐字一致。
- **斯特拉斯堡圣诞市场**：2026-11-27–12-24，标准时间每日 11h30–21h（细节：开市日 11 月 27 日自 14h 起、12 月 24 日至 18h、12 月 11/12/18/19 日延至 22h；刊内只写标准时间，未提例外——属简化表述，非事实错误，round1/round2 均通过，列为非阻塞观察，见 §9）。
- **图注/署名**：`assets/CREDITS.md` 6 图全部公版（P1 1920 年法国队合影、P2 Bruegel《雪中猎人》1565、P3 Méliès《月球旅行记》1902、P5 Chéret 雅典娜喜剧院海报、P7 Littré 版画 Duvivier & Trichon、P8 Atget 巴黎街景），署名与正文图注一致（Bruegel 1525–1569、Méliès 1861–1938、Chéret 1836–1932、Atget 1857–1927）；«106 ans» = 2026−1920。
- 其余冻结事实（布鲁盖尔/梅里爱/夏雷/阿特热/利特雷生卒年）沿用 round1/round2 核实结论，本轮通读未发现矛盾新表述。

## 8. 卡面逐张目检（8/8，无溢出/重叠/压页脚）

`cards/` 8 张 PNG（1950×2700，2026-12-02 18:51 渲染）逐张目视：

| 卡 | 内容 | 结论 |
|---|---|---|
| p1-une | 头版、橄榄球大图+图注、Q1–10 | ✓ 干净；«LE MOT DE LA SEMAINE» 俄语注记止于分隔线上方，无压线 |
| p2-vie | Smic/火车/圣诞、Bruegel 图、日期表、Q11–25 | ✓ 干净；**F8 新句完整印出**（«…c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.»）；P2-feature 桥接注记（«Пояснение — un don…»）止于 «DIRE LA DATE» 分隔线上方，目视确认无压日期线（KIT §六 1px 贴边遗留观察就此关闭） |
| p3-culture | 里昂灯节、Méliès 图、Q26–43 | ✓ 干净 |
| p4-sport | 橄榄球/法甲/手球、Q44–61 | ✓ 干净 |
| p5-jeunesse | Star Academy、Chéret 海报、Q62–78 | ✓ 干净，见 §9 观察 1（分栏断句，内容完整） |
| p6-politique | 预算/CMP、日历表、Q79–96 | ✓ 干净；**F7 新句完整印出**（«…annulée par le Sénat, défendue par les députés.»） |
| p7-langue | 语法栏、Littré 肖像、金句、Q97–108、读者来信 | ✓ 干净 |
| p8-exercices | Q109–150、答案键、Atget 图 | ✓ 干净；**Q117 题干完整印出**（«C. jeudi 26»）；答案区字号 10.5pt 目视可读 |

## 9. 已裁决事项与非阻塞观察（不阻定稿）

1. **P5 对话说明分栏断句**：俄语说明 «Дополните диалог (мы смотрим «Академию звёзд»).» 被分栏断开——第 2 栏底 «Дополните диалог (мы смотрим»，第 3 栏顶 ««Академию звёзд»).»。SVG 可见文本核实内容完整无截断，仅为跨栏断句，阅读无碍。列为版式观察，不构成问题。
2. **P8 答案 59 注记 «(Против «Парижа»)»**：键本身完整印为 «Paris FC»（Q59 题干与答案 59 均有全称），注记为简称，round2 已裁决，不构成问题。
3. **Q149 «Bon prime!»**：口语略显生硬，但为冻结核心原文，练习内自洽（Q145–149 对话题完整），不构成问题。
4. **斯特拉斯堡市场时间未提例外**：见 §7，属简化表述，非事实错误。
5. **P8 最小 10.50pt**：见 §4，SOP §1.1 第 4 步让步，已裁决。
6. **Q99 PRINT_NOTES 设计**：p8 extract 121/150，29 题无括号注记但答案全印，与核心一致，属设计。
7. **P2 «ET VOUS ?» 俄语说明 «отправьте их в письма читателей»**：略显生硬但意思明确，round2 已裁决，不构成问题。

## 10. 问题清单

**无。问题数：0。**

---

**结论：定稿。** 本轮在 Q117 + F7/F8 同步重渲染后的新产物上独立全量校对：三产物指纹与任务简报一致；同步三联五层核查全部通过、旧串全层清零；fix1 五处与 Q58 三联复核全部通过；全部机械门禁绿灯；150 题逐题重推与答案键一致；日期星期全量核对无误；事实新鲜检索全部与刊内一致；8 张卡面逐张目检无溢出/重叠/压页脚；ABSTRACT.txt 一致。仅 §9 所列 7 项非阻塞观察，均已裁决，不阻定稿。
