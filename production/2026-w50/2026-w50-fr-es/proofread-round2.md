# 校对报告 — W50 fr-es（西班牙语讲解版）第 2 轮独立校对（fix4 同步后重新确认）

- 校对员：独立校对员（round 2，fix4 同步后全量重校）
- 校对对象：`production/2026-w50/2026-w50-fr-es/`（目标语法语，读者母语西班牙语）
- 刊期：2026 年 12 月 7 日（周一）–12 月 13 日（周日），VOL.7，8 版
- 校对日期：2026-12-02
- 同步成品（本轮校对对象，写报告时重新核实 SHA，与任务给定一致）：
  - print PDF `La-Lucerna-VOL7-fr-es.pdf`：11,028,168 B，SHA-256 `98dfda19d8c594169d497379b474167456af05c0805d17ba440085d35d3edfd8`，8 页
  - web PDF `La-Lucerna-VOL7-fr-es-web.pdf`：1,129,462 B，SHA-256 `ed542078aa082b89e53d72506fa0c06419b8fbe9759115d16064e7978c879db7`，8 页
  - `.text.md` `2026-w50-fr-es.text.md`：50,396 B，SHA-256 `ec6a1d3ec22be1d757457976f95e58b2d4b6cddc0463a14feaee88211a38b020`
- 注意：本目录下此前已有一份同名 `proofread-round2.md`（2026-12-02 10:47，fix4 前旧版，print SHA `700c9e80…`）。本文件为 fix4 同步后成品的全新第 2 轮报告，覆盖旧文件；旧版全文保留在文末「历史归档」段，另备份于本轮 scratch `proofread-round2-pre-fix4.md`。
- SOP 依据：`/home/hatch/workspace/weekly-git/SOP.md` 全文（开工已读）；另读 `weekly-git/AGENTS.md`、`SYNC-LOG.md`（fix4 + Q117 两节，仅作待核线索，不采信）。
- 本轮 scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-es-round2/`（`five_layer.py`、`five-layer-round2.txt`、`freeze-diff-round2.json`、`freeze-baseline-round2.json`、`p8-extract-round2.json`、`p8-compare-round2.json`、`occlusion-round2.json`、`check_notes.py`、`print-default.txt`、`web-default.txt`、`print.txt`、`web.txt`；另有本轮开工前一次同名 scratch 的旧门禁运行 `run_gates_round2.py` / `gates-round2.json`，其基线针对 fix4 前 SVG，本轮结论以本次独立重跑为准）

## 结论：定稿（重新确认）— 0 缺陷，1 观察（非阻塞）

本轮对 fix4 同步成品做 SOP §8 全量校对：Q117/F7/F8/D1/D2/L1/Q58 五层复核、150 题逐题重推、全部日期星期 `date -d` 核实、事实逐项以 2026-12-02 公开来源新鲜核实、法语正文与 core-fr 逐项比对、西班牙语讲解层系统核查、8 页逐版看图、机械门禁独立重跑。**未发现缺陷（阻塞 0）。** 仅 1 项非阻塞观察（§9.1，里昂灯光节历史句的通俗压缩，core 已定稿内容，建议供未来 core 修订参考）。本版此前已定稿交付（计入 40/130），本次为同步后重新确认，计数不变。定稿与否由上级核验后记账，本轮只报告。

## 1. 点名复核：fix4 同步（五层核验）

五层 = 源码 / SVG / print 文字层 / web 文字层 / `.text.md`（白空格归一化计数；脚本 `five_layer.py`，结果 `five-layer-round2.txt`）。

| 串 | 源码 | SVG | print | web | .text.md |
|---|---|---|---|---|---|
| `jeudi 26`（Q117 C + Q119 C + P1 两处） | 2（Q117 C + Q119 C） | 4 | 4 | 4 | 4 |
| `mercredi 26`（旧措辞，应为 0） | 0 | 0 | 0 | 0 | 0 |
| `rétablie par le Sénat` / `refusée par les députés`（F7 旧措辞，应为 0） | 0 | 0 | 0 | 0 | 0 |
| `471,60`（F8 旧数字，应为 0） | 0 | 0 | 0 | 0 | 0 |
| `annulée par le Sénat, défendue par les députés`（F7 新） | 1 | 1 | 见注 | 见注 | 1 |
| `340 euros, selon le baromètre Cofidis / CSA de novembre 2026`（F8 新） | 1 | 1 | 见注 | 见注 | 1 |
| `mercredi 18`（Q119 A，未动） | 1 | 1 | 1 | 1 | 1 |
| `dimanche 29`（Q117 B） | 1 | 1 | 1 | 1 | 1 |
| 答案键 `117. B (Final domingo 29)` / `119. C (La CMP fracasa el jueves 26)` | 0（注记在 `expl.py` 西班牙语，:282/:284/:335/:337） | 1 | 1 | 1 | 1 |

- 注：F7/F8 新串在 print/web 文字层整串计数为 0，系多栏提取断行所致，非缺失。已用 `pdftotext` 直接证实在位：P6 印有 `annulée par le Sénat, défendue`，P2 印有 `340 euros, selon le / baromètre Cofidis / CSA de novembre`，两版 PDF 相同。
- 事实依据：`date -d`（Europe/Paris）— 2026-11-26 星期四、2026-11-18 星期三、2026-11-29 星期日。决赛确为 29 日，答案键 B 正确；干扰项 C「jeudi 26」星期正确、日期错误，仍为有效干扰项。
- P8 卡面目检：Q117 题干 `La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26` 完整、无溢出；Q119 未动；答案区 `117. B (Final domingo 29)`、`119. C (La CMP fracasa el jueves 26)` 在位。
- 同步前后变化核对：相对 fix4 前，SVG 仅 p2/p6/p8 变化（p2 `1592eb13…` → `b0948fa3…`、p6 `78237ecf…` → `dadee18b…`、p8 `fd296578…` → `612cee1b…`，与 SYNC-LOG 一致）；p1/p3/p4/p5/p7 SVG 逐字节未变；`.text.md` 相对 fix4 前 +41 字节（F7/F8 两句改写 + Q117 一词）。

## 2. 点名复核：Q58 / D1 / D2 / L1 / agenda_note「Jornada 13」

| 项 | 新写法（应有） | 各层计数 | 旧写法（应为 0） | 各层计数 |
|---|---|---|---|---|
| Q58 题干 | Lille a perdu contre ___ | 1/1/1/1/1 | Marseille a perdu contre ___ | 0/0/0/0/0 |
| P4 辩论框 | sa victoire contre Lille | 1/1/1/1/1 | victoire à Marseille | 0/0/0/0/0 |
| P8 注记 58 | Le Mans gana contra Lille | 1/1/1/1/1 | Le Mans gana en Marsella | 0/0/0/0/0 |
| D1 | El texto va a la comisión mixta. | 1/1/1/1/1 | El texto vuelve a la Asamblea.（句首大写句式） | 0/0/0/0/0 |
| D2 | Ir al Futuroscope | 1/1/1/1/1 | Ir al cine | 0/0/0/0/0 |
| L1 | cuatro infinitivos | 源码 2（n_gp3 + P7 语法点注记），SVG/print/web/textmd 各 1 | cuatro tiempos | 0/0/0/0/0 |
| agenda_note | Jornada 13 | 每层 2 处（P1 agenda + Q10 注记） | — | — |

- Q58 事实依据：Ligue 1 第 12 轮（2026-11-27–29）Le Mans–Lille 2-1（Mafouta 45+2、Ueda 61、Rabillard 88；9 场比分全部核实，见 §4）；旧题干前提 Marseille 输球实为第 11 轮（11-22，Le Mans 3-2 Marseille），新题干以第 12 轮 Lille 为准，正确。
- 正确语境下的残留已确认非缺陷：P6 小写释义 "une nouvelle lecture: el texto vuelve a la Asamblea"；P2 date_7 "la Sécu vuelve a la Asamblea"。

## 3. 150 题逐题重推

全文 `.text.md` 通读，答案逐题对照正文、表格与 P8 答案键；print 文字层 RÉPONSES 区逐条对照，答案号 1–150 全部在场、无缺重。全部通过：

- 编号连续 1–150；分版 10/15/18/18/17/18/12/42；级别 A2 52 / B1 75 / B2 23。
- P1（1–10）：40 / Attissogbe / treize / 26 / 201 / 33 / B / B / C / B。40–34 计分自洽：双方各 4 个 essai（20 分）+ 法国 4 转换 + 4 罚踢（20 分）对南非 4 转换 + 2 罚踢（14 分）= 40–34。Q10 B（Jornada 13 = 12 月 4–6 日）。
- P2（11–25）：星期全对（7 日周一、8 日周二、9 日周三、13 日周日）；15–18 futur proche 全对（va augmenter / allons fêter / vas prendre / allez visiter）；19 B（1 501,94 €）、20 A、21 C；配对 22–25（a don / b lumignon / c se rétracter / d pluie verglaçante）与印刷版 a–d 定义逐字相符（源码 `content12.py` 定义顺序已核）。
- P3（26–43）：Vrai/Faux（26 真、27 假、28 真、29 假、30 真）；填数 27 / 19 / 12 / 9；35–37 ne...jamais / ne...pas 改写正确；38 Lyon、39 8、40 2 h 12、41 gratuite、42 2、43 38 ans。
- P4（44–61）：44 A、45 B（Sima 5 球）、46 A（PSG 29 分居首）、47 B（德比周六）、48 A（对波兰）；配对 49–52（a corner / b derby / c coup franc / d gardien）与印刷版定义逐字相符（源码 `content34.py` 已核）；53 plus vite、54 plus grand、55 moins longue；56 29、57 Lens、58 Le Mans、59 Paris FC、60 14e、61 Katowice；词库 6 词各用一次，无剩余、无重复。
- P5（62–78）：62 B（周六）、63 B（被学员投票淘汰）、64 B（3%）、65 A（Soprano 与 Angèle）、66 C（周五 11 日）；67 samedi、68 comédie musicale、69 Soprano、70 10、71 comparer、72 aller（不定式一致，注记已为 Ir al Futuroscope）；配对 73–76（a prime / b plateau / c séance / d bonne affaire）与印刷版定义逐字相符（源码 `content56.py` 已核）；77 le prime、78 21 h 10。
- P6（79–96）：79 B、80 B（458–0）、81 B（18 nov.）、82 B（9 déc.）、83 B（26 nov.）、84 C（18 avr. 2027），与日程表逐项一致；配对 85–88（a sénateur / b rejeter / c vote / d commission）逐字相符（源码 `content56.py` 已核）；89 plus long、90 moins simple、91 aussi important；92 a échoué、93 ont adopté、94 va、95 peut、96 18 avril 2027。
- P7（97–108）：97 a gagné、98 s'illumine、99 choisir、100 seront、101 plus âgée、102 vote、103 échouait、104 met；105–108 改错句修正全对。
- P8（109–150）：109 lundi、110 Lyon、111 résultats、112 goûté、113 propose、114 aimé、115 jouent、116 écrit；117 B、118 A、119 C、120 B（irais）、121 A（semble）、122 B、123 A、124 B（5 déc）；125–129 A/B/A/A/A 与阅读短文一致；130–139 改写全对（futur proche、si + 未完成过去时、passé composé、Selon moi、subjonctif、déjà / plus vite / depuis / futur proche / encore）；配对 140–144（a sénateur / b vainqueur / c tirage / d vin chaud / e don）与印刷版 P8 的 a–e 定义逐字相符（源码 `content8.py` 已核）；对话 145 quelle heure、146 21 h 10、147 un téléphone、148 devant la、149 prime；150 开放题。
- P7 金句（LES PHRASES，8 句）全部逐字出自本期 P1–P6 正文（11 月 29 日橄榄球句 P1、12 月 5 日灯光节句 P3、四动词句 P1、VOL.8 句 P4、Mandy Goudal 句 P5、il est prévu 句 P6、si + 条件式句 P6、lumignons 句 P3）；另 2 句例句（Smic 句 P2、La France a gagné 句）亦逐字出自正文，程序核验 10/10 通过。
- 范文《Mon samedi 12 décembre》：按空白切分 97 个 token，按词计 89 词，两种口径均在 80–100 词要求内。
- 算术重验：Smic 1501.94−1477.93=24.01；参议院 201+124+15=340；Ligue 1 J12 九场进球 1+7+4+3+5+2+2+5+4=33；natalophobie (3600−110)/110≈+3200%、(12300−350)/350≈+3400%；Téléthon 1987→2026 为第 40 届；1920 年法国队照片距 2026 年 106 年。Q53（橄榄球球速比较）为语言练习非事实主张；Q133 `Selon moi` 与 `À mon avis` 均可，答案键为前者。

## 4. 日期星期核实（`date -d`，TZ Europe/Paris）

全部吻合：2026-11-26 星期四、11-18 星期三、11-29 星期日、11-22 星期日、11-28 星期六、11-27 星期五、11-30 星期一、11-20 星期五、11-25 星期三、11-16 星期一、11-09 星期一、12-01 星期二、12-02 星期三、12-03 星期四、12-04 星期五、12-05 星期六、12-06 星期日、12-07 星期一、12-08 星期二、12-09 星期三、12-10 星期四、12-11 星期五、12-12 星期六、12-13 星期日、12-15 星期二、12-17 星期四、12-19 星期六、2027-01-03 星期日、2027-01-04 星期一、2027-02-06 星期六、2027-04-18 星期日。

## 5. 事实逐项核实（2026-12-02 公开来源新鲜核实）

- **橄榄球**：法国 40–34 南非，Twickenham，11 月 29 日周日，首届 Championnat des nations 决赛，首个世界冠军；Attissogbe 终场哨后达阵；法国 13 人应战；33–34 约第 78 分钟（Libbok 罚踢）；法国升世界第一；Ramos 4 罚踢 + 4 附加射门。全部吻合（Boursorama/AFP、Orange、TSN、Sportradar）。
- **法甲第 12 轮（11 月 27–29 日）**：9 场比分全部准确（Brest–Paris FC 1-0、Angers–Lens 2-5、Le Havre–Strasbourg 1-3、Le Mans–Lille 2-1、Nice–Troyes 4-1、PSG–Lorient 2-0、Auxerre–Marseille 0-2、Toulouse–Rennes 3-2、Lyon–Monaco 1-3）；总进球 33；Sima 5 球；Wahi 帽子戏法；PSG 29 分。第 14 轮（12 月 11–13 日）赛程准确；冬歇后 2027 年 1 月 2–3 日恢复。
- **Smic**：service-public.gouv.fr — 2026 年 12 月 1 日 +1.6%，净月薪 1 501,94 €（原 1 477,93 €，+24,01 €），时薪毛 12,51 €（原 12,31 €），11 月 9 日社会会议后宣布，法令 2026-1082（11 月 25 日），全年 +5.3%，年内第三次上调。全部准确。
- **F8 礼物预算**：Cofidis/CSA 第 10 届，2026-11-04 发布，礼物均价 340 €（2025 年 297 €），总额 581 €。吻合（cofidis.fr、Boursorama）。旧值 471,60 € 已全层清零（§1）。
- **里昂灯光节 2026**：12 月 5–8 日，27 件作品，14 国艺术家，约 20 个地点，免费；周六 19–23h、周日 18–22h、周一/周二 19–23h；火炬游行 12 月 8 日周二自圣让大教堂至富维耶；2025 年逾 200 万游客；部分作品展至 2027 年 1 月 3 日。历史句见观察 §9.1。
- **法国小姐 2027**：12 月 12 日周六，Futuroscope 竞技场，TF1 21h10，31 位候选人 18–38 岁，主题 "Les Miss et la mode"；Foucault 第 32 次主持，搭档 Thierry Baumann；Hinaupoko Devèze（2026 年法国小姐）加冕继任者；Mandy Goudal（普瓦图-夏朗德）38 岁，史上最年长，两个孩子的母亲；Marie Villez（皮卡第）文化常识测试 16.5/20 最高分。
- **预算/参议院**：社保预算国民议会 10 月 23 日否决 115–1；参议院 11 月 18 日通过 201–124（15 票弃权）；混合委员会 11 月 26 日周四失败（7+7，开会 1 小时 15 分），50 天期限 11 月 26 日午夜到期（宪法 47-1 条）；新读自 12 月 7 日周一；预算收入部分 11 月 29 日周日通过 194–119；国家预算国民议会 11 月 4 日否决 458–0（2 票弃权，表决 n° 9759）；参议院全体表决 12 月 9 日周三 16h30 后；截止 12 月 17 日周四午夜（宪法第 47 条）；49.3/法令未排除。F7 实质（参议院文本恢复 2023 年养老金改革时间表、即取消暂停；众议员捍卫暂停）吻合。全部准确。
- **2027 大选民调**：Ifop/Fiducial 11 月 18 日（n=1690，11 月 13–16 日）勒庞 32–36%、梅朗雄 17–19.5%、误差 1.5–2.5；Elabe 11 月 14 日（n=1500，11 月 12–13 日）勒庞 31–33%、梅朗雄 ≥17% 至 18.5%、误差 1.1–3.5；首轮 2027-04-18。版内"误差 1.5 至 3.1 个百分点"落在 Elabe 区间内，作为通用范围可接受（见观察 §9.2）。
- **参议院 3% 税**：11 月 26 日周四通过，Cédric Vial 修正案（I-3054 rect. bis），政府持反对意见，财政委员会"交由参议院裁量"，尚未成法；全体投票 12 月 9 日，之后混合委员会。全部准确。
- **Star Academy 第 14 季**：11 月 28 日周六面对面 prime；Ydriss（19 岁）淘汰（学员投票 4–2 选 Brieuc：Zoé、Noémie、Cameron、Maud 投 Brieuc；Félix、Kylian 投 Ydriss）；公众救 Mélina，老师一致救 Leeloo；Cameron 凭 "Couleur menthe à l'eau"（Eddy Mitchell）战胜 Félix 获豁免并开启 12 月 5 日 prime；剩 10 人；Soprano 与 Angèle 为 12 月 5 日 prime 嘉宾；下场 prime 12 月 11 日周五（因 12 月 12 日周六播法国小姐而提前，Mosimann 11 月 30 日宣布，actuanews/serie-news/Puremédias 均确认）。另核实：Vianney 为本季教父、Mosimann 为主任、Nikos Aliagas 主持、季歌 Céline Dion "Dans un autre monde"、自 10 月 10 日开播。
- **女子手球欧锦赛 2026**：12 月 3–20 日，5 国合办；法国在卡托维兹 — 波兰 12 月 5 日周六 18h、法罗群岛 12 月 7 日周一 20h30、乌克兰 12 月 9 日周三 20h30；主轮 12 月 11/13/15/16 日；半决赛 12 月 18 日周五；决赛 12 月 20 日周日；小组赛仅 beIN，法国电视台自主要轮次起转播。热身 34–34 德国（11 月 28 日，Neu-Ulm）。
- **Téléthon**：第 40 届，12 月 4 日周五–5 日周六，教父 Patrick Fiori，Gabin 为大使家庭之一，捐款 36 37，自 1987 年起。
- **12 月 9 日周三电影**：Jeunet "Changer l'eau des fleurs"（Bekhti 饰墓园看守，改编 Valérie Perrin；片长 2h12，多家影院排片与 Orange/Captain Watch 一致）；Honoré "Mariage au goût d'orange"（Exarchopoulos、Lacoste、Kircher；七孩家庭，1978 年南特婚礼）；"Wildwood"（Laika，Travis Knight）；"Le Chat chapeauté"（法语配音 Ahmed Sylla，法国 12 月 9 日上映）；"Astérix : Le Royaume de Nubie" 12 月 2 日上映，11 月 22 日周日预映逾 80 000 人次（AFP，antreducinephile/france-jeunes/Livres Hebdo 11 月 27 日）。
- **Nations League 抽签**：11 月 20 日周五，尼翁：法国（A1 组头名、头号种子）四分之一决赛对西班牙，客场 3 月 25 日、主场 3 月 28 日（2027 年）。正文只写 "les Bleus, têtes de série, recevront au match retour, en mars 2027"，未写具体日期，无误。
- **圣诞市场/火车/假期**：斯特拉斯堡圣诞市场 11 月 27 日周五–12 月 24 日周四（见观察 §9.2）；CGT 预告 10 月 8 日–12 月 15 日，截至 11 月 25 日未见全国 SNCF 罢工号召；12 月 1 日公共部门行动日；学校假期 12 月 19 日周六–1 月 4 日周一；5 天预告规则下 12 月 18 日周五罢工须最迟 12 月 12 日周六提交预告。

## 6. 核心比对（法语正文 vs core-fr）

- `tools/freeze.py diff`（core-fr vs fr-es，`freeze-diff-round2.json`）：新增 CJK 共 26 个，全为 U+3000 分隔符；新增拉丁字符串 473（与同步记录同值）。逐项分析 JSON：
  - P1–P7 无任何新增纯法语长句；P8 的 3 条命中是答案键引用法语答案 + 西班牙语语法注（如 `15. Le Smic va augmenter. (aller + infinitivo)`，属设计格式）。
  - 被删长串全为法语讲解层（P2 日历说明、P6 `Programme prévu…` 与 CMP/Téléthon 注、P7 读者来信编者按、P8 写作题法语指令），均有西班牙语对应项。
  - **结论：法语核心正文零漂移，全部差异为讲解层翻译。** DIRE LA DATE 一节：法语日期行保留，事件说明译成西班牙语，属设计。
- core-fr 本身 fix4 已 round5 零问题定稿；本版为其西班牙语讲解版。

## 7. 西班牙语讲解层

- Nota 词表系统核查（`check_notes.py`）：从 `.text.md` Nota 行、词表行与 `expl.py` 注记提取 99 个法语词头，与 core-fr 全文对照，**真实缺失 0 个**。19 个"未命中"均为脚本误报——西班牙语词（`Antes de comprar`、`Atención`、`Comisión mixta`、`La semana que viene`、`Nota de la redacción`、`Punto de gramática`、`Primera vuelta`、`Subjuntivo`、`Voto Sécu`、`Ingresos`、`Miniejercicios`、`FÚTBOL`）与西班牙语语法标签（`comparativo`、`condicional`、`futuro`、`subjuntivo`、`cuatro infinitivos`），非引用法语词。
- P7 全部 10 句引用金句/例句逐字出自本期正文（程序核验 10/10，见 §3）。
- 五组配对题（22–25、49–52、73–76、85–88、140–144）的 a–e 定义顺序已对源码（`content12.py`、`content34.py`、`content56.py`、`content8.py`）逐项核实，与答案键逐字相符。
- 全部 Nota 释义、词表、指令、版式家具与 P8 注记均为西班牙语且准确；法语讲解指令残留 grep 0 处（Point de grammaire / Complétez / Réécrivez / Reliez 等）；TO-FILL 0 处；内部标记（TODO / FIXME / core-fr / fan-out / SOP / lint 字样）0 处。Q17 注记 "tu → vas" 与 Q104 "mettre → met" 为法语动词形态教学内容，按 KIT 保留法语（正确）。ABSTRACT.txt 一行西班牙语、无 ASCII 双引号、320 字节。

## 8. 8 页逐版看图（cards/p1-une.png 至 p8-exercices.png）

全部干净：刊头、配图（法语图注 + 公共领域来源）、练习与答案区在位，无溢出、无重叠、无压页脚、无细线穿字、无空白页。P1 可见 Q7–Q10 与 1920 年法国队合影；P2 Bruegel 图 + DIRE LA DATE 表完整，F8 句 `340 euros, selon le baromètre Cofidis / CSA de novembre 2026` 在位；P3 Méliès 图 + LES MOTS DE LA FÊTE 框完整；P4 可见 Q58、LE DÉBAT、结果表与 LES MOTS DU FOOT 框；P5 Chéret 海报 + Q72「au Futuroscope」+ MOTS DE LA TÉLÉ 框；P6 LE CALENDRIER 整表 + F7 句 `annulée par le Sénat, défendue par les députés` 完整在位；P7 Littré 图 + 8 金句 + L1「cuatro infinitivos」；P8 Q117/Q119、答案区 117. B / 119. C / 72. aller、Atget 图与页脚「Página 8 de 8」。

### 词框/列表是否跨栏断裂（单列检查）

- P2 D 组 22–25 + a–d 定义：同在第 4 栏，完整。
- P3 LES MOTS DE LA FÊTE 词表：整框在第 4 栏，完整。
- P4 LES MOTS DU FOOT 词表：整框在第 4 栏，完整；49–52 配对 + a–d 定义同在第 2 栏，完整。
- P5 MOTS DE LA TÉLÉ 词表：整框在第 4 栏，完整；73–76 配对 + a–d 定义同在第 2 栏，完整。
- P6 LES MOTS 85–88 + a–d 定义同在第 2 栏，完整；LE CALENDRIER 整表在位，未断裂。
- P7：无词表框；金句栏按设计跨栏流水，每句引用与对应练习均可读。
- P8 F 组 140–144 + a–e 定义同在第 4 栏，完整。
- **结论：无任何词框/列表跨栏断裂。**

## 9. 机械门禁（独立重跑，日志见本轮 scratch）

| 门禁 | 结果 |
|---|---|
| freeze 基线（本版独立重建，`freeze-baseline-round2.json`） | 8/8 SVG 逐字节相同（p1 `cf376f06…`、p2 `b0948fa3…`、p3 `d88b04f2…`、p4 `5eae78a3…`、p5 `4b6131b0…`、p6 `dadee18b…`、p7 `c239107c…`、p8 `612cee1b…`）；核心完整性 OK；重建用 build-copy 已删（省磁盘） |
| freeze diff（vs core-fr） | 新增 CJK 26 个，全部为 U+3000；新增拉丁字符串 473 个（西班牙语讲解层）；法语正文零漂移（见 §6） |
| tools/p8.py extract | 印出注记集 121/150（parse: joined） |
| tools/p8.py compare | CLEAN：missing=[]、extra_count=0、keydiff=[150]（Q150 开放题，仅注记措辞） |
| tools/occlusion_audit.py | 0 flags（自测 OK，6 类植入全部触发，干净对照静默） |
| tools/boxtitle_check.py | 39 标题、282 正文行，0 DEFECT / 0 OBSERVE / 0 边缘 |
| tools/spill_sweep.py | 33 框、112 候选，0 SPILL、112 OBSERVE（均为盒标题上下 20–60px 邻近候选，卡面目检无一实覆） |
| 栏头出框扫查（PIL 实测字宽，right>1890 或 y>2690） | 0 flags（`sweep_fr_es_q117.py` 工具重跑；注：本轮初版粗估脚本曾报 76 旗标，系未处理 text-anchor 居中与字宽高估所致，已弃用，不作数） |
| print/web 文字层 | 逐字节一致（默认提取各 50,676 B；`-layout` 版各 105,435 B；逐页字符数亦一致） |
| P8 答案区最小字号 | print 与 web 均为 11.25pt（PyMuPDF 实测，P8 482 个 span；全版最小亦 11.25pt；≥9.75pt 下限，达 SOP §1.1 目标 11.25pt） |
| SVG 计数 | TO-FILL 0；VOL.8 16（均为下期预告，见旧版 §7） |
| 产物 SHA | 写报告时重新核实，与任务给定一致（见文首） |

## 10. 观察（非阻塞）

### 10.1 新增：P3 里昂灯光节历史句的通俗压缩（mineure，非阻塞）

- 位置：P3 正文 "Pourquoi le 8 décembre ? L'histoire commence au XVIIe siècle : les Lyonnais ont promis à la Vierge Marie de la remercier si la peste s'arrêtait. Depuis, chaque 8 décembre, on met des lumignons aux fenêtres."
- 证据：官方历史（fetedeslumieres.lyon.fr）说明 1643 年市政官许愿在 9 月 8 日还愿，12 月 8 日点烛习俗源于 1852 年圣母像落成；官网并指出两者混淆是"une confusion fréquente"。版内 "Depuis"（自 17 世纪起每年 12 月 8 日）把两事压缩，严格说 12 月 8 日习俗始于 1852 年而非 17 世纪。
- 为什么不阻塞：两项底层事实（1643 瘟疫许愿；每年 12 月 8 日点 lumignons）均为真；该压缩是通行的通俗讲法，英文 Wikipedia 亦称 12 月 8 日游行纪念该许愿；A2 级文化小注，非新闻事实；core-fr round5 已零问题通过此句。建议供未来 core 修订参考（一行改法：把 "Depuis" 改为 "Et depuis 1852" 或补半句说明 1852 年圣母像落成），fan-out 不改动。
- 其余 P3 灯光节事实（27 件作品、14 国、2025 年逾 200 万游客、时间表、火炬游行）全部核实无误。

### 10.2 沿用旧版观察（core 冻结内容或既往已接受；记录在案，不计为问题）

1. P6 民调数字引 "Deux instituts" 未具名（Ifop/Fiducial 11 月 18 日 Le Pen 32–36% / Mélenchon 17–19.5% + Elabe 31–33%；正文 "31–36%" 为两家区间并集）。SOP §2.6 要求可核实来源；core 冻结，fan-out 无法改动。
2. 斯特拉斯堡圣诞市场营业时间写为每日 11h30–21h（自 11 月 27 日起）；开幕日 11 月 27 日实际 14h 开门，12 月 11/12/18/19 日延至 22h，12 月 24 日至 18h。属通用时间简化；无练习依赖该时间。
3. P5 右下角 LE DÉBAT 框内下部留白较大（与 core 相同）；P3 标题 "LYON QUIZ DE LYON" 略重复（与 core 相同）。
4. 个别 Nota/词表词未逐字出现在当页正文（如 P2 `revalorisation`、`coup de pouce`，P3 `couronne` 仅出现动词 `couronnera`，P4 `quintuplé`，P5 `nommé`，P3 词表 `défilé`、`écharpe`，P2 配对词 `se rétracter`、`la pluie verglaçante`）。此为核心层词表教学做法（教相关词不限于正文原词），core 已接受；fan-out 未新增、未改动任何法语词。
5. Q53 "Au rugby, le ballon va plus vite qu'au football" 为比较级语法操练句，非事实断言；Q94 "le texte va en nouvelle lecture" 为简化法语表达，词库内唯一可填动词；均按 core 接受。
6. 11 月 28 日 Star Academy prime 的场次序号：个别来源称第 8 场、个别称第 9 场；正文未写序号，无此问题。

### 10.3 旧版观察已解决（本轮确认，不再列为观察）

- 旧观察 3（Jeunet 片长 2h12 与个别来源 2h18 之争）：本轮补查，多家影院排片与 Orange/Captain Watch 一致为 2h12，Q40 答案正确。
- 旧观察 4（natalophobie 礼物预算 471,60 € 来源较弱）：fix4 已把该数字改为 Cofidis/CSA 340 €（2026-11-04 发布，2025 年 297 €），五层清零旧值、新值在位。
- 旧版待决"未独立证实"三项：Astérix 11 月 22 日预映逾 80 000 人次（AFP）与 Star Academy 12 月 11 日周五 prime（Mosimann 宣布，因法国小姐改期）本轮均已证实。

## 11. 禁令遵守

未 import 任何 `content*.py`（源码仅作纯文本读取）；未修改版文件（SVG SHA 与 SYNC-LOG 逐字节一致，三产物 SHA 开工前后一致）；未 commit/push，未跑 `lint --write`、`insert.py`，未取渲染锁，未渲染。工作范围限 production/2026-w50 与 hidden_files/w50，未碰其他周。磁盘配额说明：本轮写盘两次短暂报 `Disk quota exceeded`（df 107G/150G，配额约 105G），后自行恢复，属已知瞬时峰值现象；freeze 基线重建用 build-copy 已删，未留大文件。

---

# 历史归档：旧版 proofread-round2.md（2026-12-02 10:47，fix4 前）

以下为被本报告覆盖的旧版全文，原样保留，不删除。其所述成品为 fix4 前旧版（print SHA `700c9e80…`，11,028,103 B；web SHA `f0031897…`；.text.md SHA `28899ccf…`），结论为定稿 0 问题；fix4 后的重新确认见上文。

# 校对报告 — W50 fr-es（西班牙语讲解版）第 2 轮独立校对（Q117 同步后）

- 校对员：独立校对员（round 2，Q117 同步后全量重校）
- 校对对象：`production/2026-w50/2026-w50-fr-es/`（目标语法语，读者母语西班牙语）
- 刊期：2026 年 12 月 7 日（周一）–12 月 13 日（周日），VOL.7，8 版
- 校对日期：2026-12-02
- 同步成品（本轮校对对象，以 SHA-256 核实，与任务给定一致）：
  - print PDF `La-Lucerna-VOL7-fr-es.pdf`：11,028,103 B，SHA-256 `700c9e80d62be8aa5a2194fb5af8613fa64f70439daa35694b2e3941c74b3251`，8 页
  - web PDF `La-Lucerna-VOL7-fr-es-web.pdf`：1,129,402 B，SHA-256 `f003189717ce7bcc80d99fd9d77ba2f3ef909748f8e684e864bac257125e3b0e`，8 页
  - `.text.md` `2026-w50-fr-es.text.md`：50,355 B，SHA-256 `28899ccf5d3dca25d9cec8b1835b3a47a61219e8d2a0af1c41b628011cfe53ba`
- 注意：本目录下此前已有一份同名 `proofread-round2.md`（2026-12-01），其所述成品为 Q117 同步前旧版（print SHA `0f1202a8…`，11,028,103 B；web SHA `2bd1d96d…`；`.text.md` SHA `9e1b445a…`）。本文件为 Q117 同步后成品的全新第 2 轮报告，覆盖旧文件。
- SOP 依据：`/home/hatch/workspace/weekly-git/SOP.md` 全文（本地版 commit 1462daca）；另读 `weekly-git/AGENTS.md`、`WEEKLY-KIT.md`、round 1 报告、`FIX1-LOG.md`、`SYNC-LOG.md`（仅作待核线索，不采信）。
- 本轮 scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-es-round2-q117/`（`run_gates_round2_q117.py`、`gates-round2-q117.log`、`gates-round2-q117.json`、`freeze-diff-es.json`、`freeze-baseline-es.json`、`p8-extract-es.json`、`p8-compare-es.json`、`occlusion-es.json`、`2026-w50-fr-es.json`、`print.txt`、`web.txt`、`print-nl.txt`、`web-nl.txt`、`sweep_fr_es_q117.py`、`work-log.md`）

## 结论：定稿 — 0 个问题

本轮对 Q117 同步成品做 SOP §8 全量校对：150 题逐题重推、全部日期星期 `date -d` 核实、事实逐项以 2026-12-02 公开来源新鲜核实、Q117 同步五层核验、西班牙语讲解层审计、8 页逐版看图（含词框/列表跨栏断裂单列检查）、`.text.md` 与 PDF 文字层逐行对照、机械门禁独立重跑。**未发现任何问题（阻塞 0 / 轻微 0）。** 点名复核项 Q117、Q58、D1/D2/L1、agenda_note「Jornada 13」五层全部通过。定稿与否由上级核验后记账，本轮只报告。

## 1. 点名复核：Q117 同步（五层核验）

| 串 | 源码 | SVG | print 文字层 | web 文字层 | .text.md |
|---|---|---|---|---|---|
| `jeudi 26`（Q117 C + Q119 C + P1 两处） | 2（Q117 C + Q119 C） | 4（p8 2 + p1 2） | 4 | 4 | 4 |
| `mercredi 26`（旧措辞，应为 0） | 0 | 0 | 0 | 0 | 0 |
| `mercredi 18`（Q119 A，未动） | 1 | 1 | 1 | 1 | 1 |
| `dimanche 29`（Q117 B） | 1 | 1 | 1 | 1 | 1 |
| 答案键 `117. B (Final domingo 29)` | 注记在 expl.py | 1 | 1 | 1 | 1 |

- 事实依据：`date -d`（Europe/Paris）— 2026-11-26 星期四、2026-11-18 星期三、2026-11-29 星期日。决赛确为 29 日，答案键 B 正确；干扰项 C「jeudi 26」星期正确、日期错误，仍为有效干扰项。
- P8 卡面目检：Q117 题干 `La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26` 完整、无溢出、无重叠；Q119 `... A. lundi 16　B. mercredi 18　C. jeudi 26` 未动；答案区 `117. B (Final domingo 29)`、`119. C (La CMP fracasa el jueves 26)` 在位。
- 同步前后变化核对：相对同步前，SVG 仅 p8 变化（`fd296578…` → `612cee1b…`，与 SYNC-LOG 一致）；p1–p7 SVG 逐字节未变；`.text.md` 相对同步前 −3 字节，恰为 `mercredi` → `jeudi` 一处。

## 2. 点名复核：Q58 / D1 / D2 / L1 / agenda_note「Jornada 13」

| 项 | 新写法（应有） | 各层计数 | 旧写法（应为 0） | 各层计数 |
|---|---|---|---|---|
| Q58 题干 | Lille a perdu contre ___ | 1/1/1/1/1 | Marseille a perdu contre ___ | 0/0/0/0/0 |
| P4 辩论框 | sa victoire contre Lille | 1/1/1/1/1 | victoire à Marseille | 0/0/0/0/0 |
| P8 注记 58 | Le Mans gana contra Lille | 1/1/1/1/1 | Le Mans gana en Marsella | 0/0/0/0/0 |
| D1 | El texto va a la comisión mixta. | 1/1/1/1/1 | El texto vuelve a la Asamblea.（句首大写句式） | 0/0/0/0/0 |
| D2 | Ir al Futuroscope | 1/1/1/1/1 | Ir al cine | 0/0/0/0/0 |
| L1 | cuatro infinitivos | 源码 2（n_gp3 + P7 语法点注记），SVG/print/web/textmd 各 1 | cuatro tiempos | 0/0/0/0/0 |
| agenda_note | Jornada 13 | 每层 2 处（P1 agenda + Q10 注记） | — | — |

- Q58 事实依据：Ligue 1 第 12 轮（2026-11-27–29）Le Mans–Lille 2-1（9 场比分全部核实，见 §5）；旧题干前提 Marseille 输球实为第 11 轮（11-22，Le Mans 3-2 Marseille，来源确认），新题干以第 12 轮 Lille 为准，正确。
- 正确语境下的残留已确认非缺陷：P6 小写释义 "une nouvelle lecture: el texto vuelve a la Asamblea"；P2 date_7 "la Sécu vuelve a la Asamblea"。

## 3. 150 题逐题重推

全文 `.text.md` 通读，答案逐题对照正文、表格与 P8 答案键；print 文字层 RÉPONSES 区逐条对照，答案号 1–150 全部在场、无缺重。全部通过：

- 编号连续 1–150；分版 10/15/18/18/17/18/12/42；级别 A2 52 / B1 75 / B2 23。
- P1（1–10）：40 / Attissogbe / treize / 26 / 201 / 33 / B / B / C / B。40–34 计分自洽：双方各 4 个 essai（20 分）+ 法国 4 转换 + 4 罚踢（20 分）对南非 4 转换 + 2 罚踢（14 分）= 40–34。Q10 B（Jornada 13 = 12 月 4–6 日）。
- P2（11–25）：星期全对（7 日周一、8 日周二、9 日周三、13 日周日）；15–18 futur proche 全对（va augmenter / allons fêter / vas prendre / allez visiter）；19 B（1 501,94 €）、20 A、21 C；配对 22–25（a don / b lumignon / c se rétracter / d pluie verglaçante）与印刷版 a–d 定义逐字相符。
- P3（26–43）：Vrai/Faux（26 真、27 假、28 真、29 假、30 真）；填数 27 / 19 / 12 / 9；35–37 ne...jamais / ne...pas 改写正确；38 Lyon、39 8、40 2 h 12、41 gratuite、42 2、43 38 ans。
- P4（44–61）：44 A、45 B（Sima 5 球）、46 A（PSG 29 分居首）、47 B（德比周六）、48 A（对波兰）；配对 49–52（a corner / b derby / c coup franc / d gardien）与印刷版定义逐字相符；53 plus vite、54 plus grand、55 moins longue；56 29、57 Lens、58 Le Mans、59 Paris FC、60 14e、61 Katowice；词库 6 词各用一次，无剩余、无重复。
- P5（62–78）：62 B（周六）、63 B（被学员投票淘汰）、64 B（3%）、65 A（Soprano 与 Angèle）、66 C（周五 11 日）；67 samedi、68 comédie musicale、69 Soprano、70 10、71 comparer、72 aller（不定式一致，注记已为 Ir al Futuroscope）；配对 73–76（a prime / b plateau / c séance / d bonne affaire）与印刷版定义逐字相符；77 le prime、78 21 h 10。
- P6（79–96）：79 B、80 B（458–0）、81 B（18 nov.）、82 B（9 déc.）、83 B（26 nov.）、84 C（18 avr. 2027），与日程表逐项一致；配对 85–88（a sénateur / b rejeter / c vote / d commission）逐字相符；89 plus long、90 moins simple、91 aussi important；92 a échoué、93 ont adopté、94 va、95 peut、96 18 avril 2027。
- P7（97–108）：97 a gagné、98 s'illumine、99 choisir、100 seront、101 plus âgée、102 vote、103 échouait、104 met；105–108 改错句修正全对。
- P8（109–150）：109 lundi、110 Lyon、111 résultats、112 goûté、113 propose、114 aimé、115 jouent、116 écrit；117 B、118 A、119 C、120 B（irais）、121 A（semble）、122 B、123 A、124 B（5 déc）；125–129 A/B/A/A/A 与阅读短文一致；130–139 改写全对（futur proche、si + 未完成过去时、passé composé、Selon moi、subjonctif、déjà / plus vite / depuis / futur proche / encore）；配对 140–144（a sénateur / b vainqueur / c tirage / d vin chaud / e don）与印刷版 P8 的 a–e 定义逐字相符；对话 145 quelle heure、146 21 h 10、147 un téléphone、148 devant la、149 prime；150 开放题。
- P7 金句（LES PHRASES，8 句）全部逐字出自本期 P1–P6 正文（11 月 29 日橄榄球句 P1、12 月 5 日灯光节句 P3、四动词句 P1、VOL.8 句 P4、Mandy Goudal 句 P5、il est prévu 句 P6、si + 条件式句 P6、lumignons 句 P3）。
- 范文《Mon samedi 12 décembre》：按空白切分 97 个 token，按词计 89 词，两种口径均在 80–100 词要求内。

## 4. 日期星期核实（`date -d`，TZ Europe/Paris）

全部吻合：12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日；11-29 周日、11-26 周四、12-01 周二、11-22 周日、11-20 周五、11-28 周六、12-18 周五、12-20 周日、12-19 周六、12-24 周四、12-04 周五、12-06 周日、12-17 周四、12-03 周四、2027-01-02 周六、2027-01-03 周日、2027-01-04 周一、2027-02-06 周六、2027-04-18 周日、10-23 周五、11-04 周三、11-18 周三、12-02 周三、10-10 周六、11-30 周一、11-27 周五、12-05 周六、11-05 周四、09-30 周三、12-14 周一、11-13 周五、12-15 周二、12-16 周三、11-16 周一。

## 5. 事实逐项核实（2026-12-02 公开来源新鲜核实）

- **橄榄球**：法国 40–34 南非，Twickenham，11 月 29 日周日，首届 Nations Championship 冠军；Attissogbe 终场哨后制胜达阵（第 84/85 分钟）；法国 13 人应战；11 月 30 日法国升世界第一（90.58 分）。比分算术自洽（双方各 4 达阵；法国 4 转换 + 4 罚踢 = 40；南非 4 转换 + 2 罚踢 = 34）。下场法国–威尔士 2027 年 2 月 6 日周六 17h40，法兰西体育场。
- **法甲第 12 轮（11 月 27–29 日）**：9 场比分全部准确（Brest–Paris FC 1-0、Angers–Lens 2-5、Le Havre–Strasbourg 1-3、Le Mans–Lille 2-1、Nice–Troyes 4-1、PSG–Lorient 2-0、Auxerre–Marseille 0-2、Toulouse–Rennes 3-2、Lyon–Monaco 1-3）；总进球 33；Sima 5 球；Wahi 帽子戏法；PSG 29 分。第 14 轮（12 月 11–13 日）赛程准确；冬歇后 2027 年 1 月 2–3 日恢复。
- **Smic**：service-public.gouv.fr — 2026 年 12 月 1 日 +1.6%，净月薪 1 501,94 €（原 1 477,93 €，+24,01 €），时薪毛 12,51 €（原 12,31 €），11 月 9 日社会会议后宣布，全年 +5.3%，年内第三次上调。全部准确。
- **里昂灯光节 2026**：12 月 5–8 日，27 件作品，14 国，免费；周六 19–23h、周日 18–22h、周一/周二 19–23h；火炬游行 12 月 8 日周二自圣让大教堂至富维耶；2025 年逾 200 万游客（按 "plus de deux millions par édition" 口径）；部分作品展至 2027 年 1 月 3 日。
- **法国小姐 2027**：12 月 12 日周六，Futuroscope 竞技场，TF1 21h10，31 位候选人 18–38 岁，主题 "Les Miss et la mode"；Foucault 第 32 次主持，搭档 Thierry Baumann；Hinaupoko Devèze（2026 年法国小姐）加冕继任者；Mandy Goudal（普瓦图-夏朗德）38 岁，史上最年长，两个孩子的母亲；Marie Villez（皮卡第）文化常识测试 16.5/20 最高分。
- **预算/参议院**：社保预算国民议会 10 月 23 日否决 115–1；参议院 11 月 18 日通过 201–124（15 票弃权）；混合委员会 11 月 26 日周四失败（50 天期限当日到期）；新读自 12 月 7 日周一（委员会 11 月 30 日起，全体会议 12 月 7 日起）；预算收入部分 11 月 29 日周日通过 194–119；国家预算国民议会 11 月 4 日否决 458–0；参议院全体表决 12 月 9 日周三 16h30 后；截止 12 月 17 日周四午夜（宪法第 47 条）；49.3/法令未排除。全部准确。
- **2027 大选民调**：Ifop/Fiducial 11 月 18 日 — Le Pen 32–36%，Mélenchon 17–19.5%（多情形）；Elabe 31–33%。正文 "31–36%" 为两家区间并集（见观察 1）。
- **参议院 3% 税**：11 月 26 日周四通过，Cédric Vial 修正案（I-3054 rect. bis），针对搜索引擎、社交网络、视频平台、即时通讯与利用新闻的 AI，政府持反对意见；全体投票 12 月 9 日，之后混合委员会。全部准确。
- **Star Academy 第 14 季**：11 月 28 日周六面对面 prime；Ydriss（19 岁）淘汰（学员投票 4–2 选 Brieuc）；公众救 Mélina，老师救 Leeloo；Cameron 凭 "Couleur menthe à l'eau"（Eddy Mitchell）战胜 Félix 获豁免并开启 12 月 5 日 prime；剩 10 人；Soprano 与 Angèle 为音乐周嘉宾；下场 prime 12 月 11 日周五（因 12 月 12 日周六播法国小姐而提前）。另核实：Vianney 为本季教父、Mosimann 为主任、Nikos Aliagas 主持、季歌 Céline Dion "Dans un autre monde"、自 10 月 10 日开播。
- **女子手球欧锦赛 2026**：12 月 3–20 日，5 国合办；法国在卡托维兹 — 波兰 12 月 5 日周六 18h、法罗群岛 12 月 7 日周一 20h30、乌克兰 12 月 9 日周三 20h30；主轮 12 月 11/13/15/16 日；半决赛 12 月 18 日周五；决赛 12 月 20 日周日 18h；小组赛仅 beIN，法国电视台自主要轮次起转播。热身 34–34 德国（11 月 28 日，Neu-Ulm）。
- **Téléthon**：第 40 届，12 月 4 日周五–5 日周六，教父 Patrick Fiori，Gabin 为大使家庭之一，捐款 36 37，自 1987 年起。
- **12 月 9 日周三电影**：Jeunet "Changer l'eau des fleurs"（Bekhti 饰墓园看守，改编 Valérie Perrin；片长见观察 3）；Honoré "Mariage au goût d'orange"（Exarchopoulos、Lacoste、Kircher；七孩家庭，1978 年南特婚礼）；"Wildwood"（Laika，Travis Knight）；"Le Chat chapeauté"（法语配音 Ahmed Sylla，法国 12 月 9 日上映）；"Astérix : Le Royaume de Nubie" 12 月 2 日上映。
- **Nations League 抽签**：11 月 20 日周五，欧足联总部尼翁：法国（A1 组头名、头号种子）四分之一决赛对西班牙，客场 3 月 25 日、主场 3 月 28 日（2027 年）。正文只写 "les Bleus, têtes de série, recevront au match retour, en mars 2027"，未写具体日期，无误。
- **圣诞市场/火车/假期**：斯特拉斯堡圣诞市场 11 月 27 日周五–12 月 24 日周四（见观察 2）；CGT 预告 10 月 8 日–12 月 15 日，截至 11 月 25 日未见全国 SNCF 罢工号召；12 月 1 日公共部门行动日；学校假期 12 月 19 日周六–1 月 4 日周一。

## 6. 8 页逐版看图（cards/p1-une.png 至 p8-exercices.png）

全部干净：刊头、配图（法语图注 + 公共领域来源）、练习与答案区在位，无溢出、无重叠、无压页脚、无细线穿字、无空白页。P1 可见 Q7–Q10 与 1920 年法国队合影；P2 Bruegel 图 + DIRE LA DATE 表完整；P3 Méliès 图 + LES MOTS DE LA FÊTE 框完整；P4 可见 Q58、LE DÉBAT、结果表与 LES MOTS DU FOOT 框；P5 Chéret 海报 + Q72「au Futuroscope」+ MOTS DE LA TÉLÉ 框；P6 LE CALENDRIER 整表 + D1「El texto va a la comisión mixta.」；P7 Littré 图 + 8 金句 + L1「cuatro infinitivos」；P8 Q117/Q119、答案区 117. B / 119. C / 72. aller、Atget 图与页脚「Página 8 de 8」。

### 词框/列表是否跨栏断裂（单列检查）

- P2 D 组 22–25 + a–d 定义：同在第 4 栏，完整。
- P3 LES MOTS DE LA FÊTE 词表：整框在第 4 栏，完整。
- P4 LES MOTS DU FOOT 词表：整框在第 4 栏，完整；49–52 配对 + a–d 定义同在第 2 栏，完整。
- P5 MOTS DE LA TÉLÉ 词表：整框在第 4 栏，完整；73–76 配对 + a–d 定义同在第 2 栏，完整。
- P6 LES MOTS 85–88 + a–d 定义同在第 2 栏，完整；LE CALENDRIER 整表在位，未断裂。
- P7：无词表框；金句栏按设计跨栏流水，每句引用与对应练习均可读。
- P8 F 组 140–144 + a–e 定义同在第 4 栏，完整。
- **结论：无任何词框/列表跨栏断裂。**

## 7. `.text.md` 与 PDF 文字层对照

- `pdftotext -layout`：print 与 web 逐字节相同，各 105,217 B（`cmp` 通过）；`pdftotext`（无 layout）print = web = 50,633 B；PyMuPDF 逐页文本相同，8 页。
- print 文字层 vs `.text.md` 的 token 多重集差：仅版式家具（页脚 "Le Lucerna SEMANARIO FRANCÉS VOL.7…"、"Página N de 8"、级别徽章 A2/B1/B2）与 "# Page N" 标记 — 无正文 token 缺失。答案编号 1–150 在 `.text.md` 与 print 文本中全部在场（两边各 150 个，无缺失）。
- 文字层 "VOL.8" 16 处均为下期预告（"les résultats seront dans le VOL.8" 等），属合法内容，非卷号错误。
- 方法说明：print 无 layout 文本为多栏交错提取，直接用正则逐号比对答案键会在 Q99/Q117/Q118 等处抓到相邻栏的干扰 token；本轮答案键以 RÉPONSES 区目读 + 五层 spot check 为准（117. B、119. C、58. Le Mans、72. aller 各层计数均为 1），结论不受影响。

## 8. 西班牙语讲解层

全部 Nota 释义、词表、指令、版式家具与 P8 注记均为西班牙语且准确；法语讲解指令残留 grep 0 处（Point de grammaire / Complétez / Réécrivez / Reliez 等）；TO-FILL 0 处；内部标记（TODO / FIXME / core-fr / fan-out / SOP / lint 字样）0 处。Q17 注记 "tu → vas" 与 Q104 "mettre → met" 为法语动词形态教学内容，按 KIT 保留法语（正确）。徽章/页脚与 `tables.py furniture es --target fr` 输出一致。ABSTRACT.txt 一行西班牙语、无 ASCII 双引号、320 字节。

## 9. 机械门禁（独立重跑，日志见本轮 scratch）

| 门禁 | 结果 |
|---|---|
| freeze 基线（`--build ED` 本版独立重建） | 8/8 SVG 逐字节相同（p1 `cf376f06…`、p2 `1592eb13…`、p3 `d88b04f2…`、p4 `5eae78a3…`、p5 `4b6131b0…`、p6 `78237ecf…`、p7 `c239107c…`、p8 `612cee1b…`，与 KIT §四一致）；核心完整性 OK |
| freeze diff（vs core-fr） | 新增 CJK 26 个，全部为 U+3000（全角空格）；新增拉丁字符串 473 个（西班牙语讲解层）；删除 443 条，≥40 字符长串 0 条（SVG 文本节点本为短 span；长串审计沿用 12-01 round2 结论：49 条 core 长行未逐字出现在本版，全部为讲解/家具/法语答案注记，法语正文零缺失；本轮唯一内容变化为 Q117 一词，已五层直验） |
| tools/p8.py extract | 印出注记集 121/150（parse: joined） |
| tools/p8.py compare | CLEAN：missing=[]、extra_count=0、keydiff=[150]（Q150 开放题，仅注记措辞） |
| tools/occlusion_audit.py | 0 flags（自测 OK，6 类植入全部触发，干净对照静默） |
| tools/boxtitle_check.py | 39 标题、282 正文行，0 DEFECT / 0 OBSERVE / 0 边缘 |
| tools/spill_sweep.py | 33 框、110 候选，0 SPILL、110 OBSERVE（均为 SIDE/ABOVE/BELOW 20–60px 邻近候选，卡面目检无一实覆） |
| 栏头出框扫查（right>1890 或 y>2690） | 0 flags |
| print/web 文字层 | 逐字节一致（各 50,633 B；layout 版各 105,217 B） |
| P8 答案区最小字号 | print 与 web 均为 11.25pt（≥9.75pt 下限，达 SOP §1.1 目标 11.25pt） |
| SVG 计数 | TO-FILL 0；VOL.8 16（均为下期预告，见 §7） |

## 10. 观察（非阻塞，core 冻结内容或既往已接受；记录在案，不计为问题）

1. P6 民调数字引 "Deux instituts" 未具名（Ifop/Fiducial 11 月 18 日 Le Pen 32–36% / Mélenchon 17–19.5% + Elabe 31–33%；正文 "31–36%" 为两家区间并集）。SOP §2.6 要求可核实来源；core 冻结，fan-out 无法改动。
2. 斯特拉斯堡圣诞市场营业时间写为每日 11h30–21h（自 11 月 27 日起）；开幕日 11 月 27 日实际 14h 开门，12 月 11/12/18/19 日延至 22h，12 月 24 日至 18h。属通用时间简化；无练习依赖该时间。
3. "Changer l'eau des fleurs" 片长：多数来源（含 Wikipedia，132 分钟）与影院排片写 2h12，正文从多数；个别来源（Arras 电影节场刊、个别售票站、quodat）写 2h18。Q40 答案 2 h 12 按多数口径正确。
4. "natalophobie" 谷歌搜索研究数字（3 600 对 110/月，+3 200%；67 种表述 350→12 300，+3 400%；11 月 +340%；礼物预算约 471,60 €）— 内部算术自洽（3600/110 ≈ 32.7×；12300/350 ≈ 35×）；礼物预算 471,60 € 在公开来源中有逐字对应，但该来源较弱，另有 Ankorstore（478 € 全包）与 Cofidis/CSA（581 €，其中礼物 340 €）口径不同；本轮未再找到该研究的独立外部来源；core 冻结。
5. P5 右下角 LE DÉBAT 框内下部留白较大（与 core 相同）；P3 标题 "LYON QUIZ DE LYON" 略重复（与 core 相同）。
6. 个别 Nota/词表词未逐字出现在当页正文（如 P2 `revalorisation`、`coup de pouce`，P3 `couronne` 仅出现动词 `couronnera`，P4 `quintuplé`，P5 `nommé`，P3 词表 `défilé`、`écharpe`，P2 配对词 `se rétracter`、`la pluie verglaçante`）。此为核心层词表教学做法（教相关词不限于正文原词），core 已接受；fan-out 未新增、未改动任何法语词。
7. Q53 "Au rugby, le ballon va plus vite qu'au football" 为比较级语法操练句，非事实断言；Q94 "le texte va en nouvelle lecture" 为简化法语表达，词库内唯一可填动词；均按 core 接受。
8. 11 月 28 日 Star Academy prime 的场次序号：个别来源称第 8 场、个别称第 9 场；正文未写序号，无此问题。

## 11. 禁令遵守

未 import 任何 `content*.py`；未修改版文件（SVG SHA 与 KIT §四逐字节一致，三产物 SHA 开工前后一致）；未 commit/push，未跑 `lint --write`、`insert.py`，未取渲染锁，未渲染。工作范围限 production/2026-w50、issues/2026-w50、covers/2026-w50 与 hidden_files/w50，未碰其他周。
