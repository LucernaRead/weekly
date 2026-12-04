# W50 fr-pt 第一轮校对报告（proofread round 1）

- **版次**：2026-w50，刊期 2026-12-07–2026-12-13，VOL 7，fr-pt（法语正文 × 葡萄牙语讲解）
- **校对员**：round1（重派，从头完整一轮）
- **日期**：2026-12-01
- **结论：未定稿**（5 项问题：已印出缺陷 3 项 F1/F2/F4，潜在缺陷 1 项 F3，轻微 1 项 F5）
- **依据**：SOP §8.4——任一修复后须重渲染并重新做完整一轮校对；本轮未定稿。

## 校对范围与方法

- 通读 `2026-w50-fr-pt.text.md` 全文（547 条）、`expl.py` 全文、全部正文源码（`content12/34/56/7/8.py`、`bslib4.py`、`run.py`、`render.py`、`svglib.py`），并与 core-fr 逐文件 diff（仅两处已记录的字号补丁 + `render.py` 路径/PDF 名 + `svglib.py` `_D5_READER = "latin"`）。
- 150 题逐题重推答案（按页 10/15/18/18/17/18/12/42；级别 A2 52 / B1 75 / B2 23）。
- 8 张卡面逐张目检（`cards/p1-une.png` … `p8-exercices.png`）。
- 全部标准门禁只读重跑（freeze、p8 extract/compare、occlusion、sweep、P8 字号、print/web 文字层比对、SHA）。
- 全部日期与事实逐项公开来源核查（见“事实核查”一节；个别核心轮次已验项目列入“未独立复核”）。

## 问题清单

### F1 — D1 `box_senat` 方向写反（已印出，P6）

- **位置**：`expl.py:133`，P6 “LES PHRASES DES JOURNAUX” 框内注记。
- **本版写法**：`"box_senat": "O texto volta à Assembleia."`
- **法文原文**（`content56.py:165`）：`« Le texte part en commission mixte. »`
- **证据**：原文说文本**去往**混合委员会（commission mixte paritaire），注记却写“回到议会”，方向相反。已确认印出：print PDF 文字层第 568 行 `— O texto volta à Assembleia.`；P6 卡面可见。核心 expl.py 现已改为正确写法 `"Le texte part en commission mixte paritaire."`。
- **注意**：另一条 `g6` 注记 `"une nouvelle lecture: o texto volta à Assembleia"` 在其自身语境中是正确的（nouvelle lecture = 回到议会重审），不要动它。
- **修复指向**：`expl.py` 的 `box_senat` 改为例如 `"O texto segue para a comissão mista paritária."`，然后重渲染 + 按 SOP §8.4 重新完整校对。

### F2 — D2 `n_fill5f` 地点写错（已印出，P8 答案 72）

- **位置**：`expl.py:297`，P8 答案 72 的括号注记。
- **本版写法**：`"n_fill5f": "Ir ao cinema"`。
- **题干**（`content56.py:46`）：`Pour voir la soirée, on peut ___ au Futuroscope.`（答案 `aller`）。
- **证据**：题干明确地点是 Futuroscope（Miss France 2027 举办地），注记却写“去电影院”。已确认印出：print 文字层 `72. aller (Ir ao cinema)`；P8 卡面可见。核心 expl.py 为 `"Aller au Futuroscope"`。
- **修复指向**：`expl.py` 的 `n_fill5f` 改为 `"Ir ao Futuroscope"`，然后重渲染 + 重新完整校对。

### F3 — L1 `n_gp3` 语法标签写错（潜在，未印出）

- **位置**：`expl.py:316`。
- **本版写法**：`"n_gp3": "quatro tempos: choisir"`。
- **证据**：核心为 `"quatre infinitifs: choisir"`——Q99 考的是四个**不定式**，不是四个“时态”。本版 P7 的 `gp3` 语法讲解本身是正确的（`"quatro verbos no infinitivo — gagner, voter, s'illuminer, choisir."`），可佐证。
- **为什么是潜在**：经 SVG 全文 grep，`"quatro tempos"` 在 8 张 pt SVG 中出现 0 次；Q99 不在 `PRINT_NOTES`（`content8.py:14`）中，P8 只印 `99. choisir`，无注记。因此当前成品未印出错误。
- **仍列为问题**：讲解层的值本身是错的；一旦 PRINT_NOTES 设计变动即会印错。
- **修复指向**：`expl.py` 的 `n_gp3` 改为 `"quatro infinitivos: choisir"`。

### F4 — P1 刊头 badge 末字被侧栏遮挡（已印出，P1）

- **位置**：P1 刊头 badge 行，末尾 "PORTUGUESA" 的最后一个字母 "A"。
- **badge 字符串**（`expl.py:18`，与 `tools/tables.json` 的 pt 模板一致）：`TEXTOS EM FRANCÊS　EXPLICAÇÕES EM PORTUGUÊS — A EDIÇÃO PARA OS LEITORES DE LÍNGUA PORTUGUESA`。
- **证据**（几何 + 目检双重确认）：
- 以 Newsreader-Regular 16pt 实测：badge 右缘 1440.2；右侧 "CETTE SEMAINE" 侧栏矩形左缘 x=1439.5（y=588–1256，填充 `#f0eee5`），且在 SVG 文档顺序中画在 badge 文字之后（idx 145 > 43），故覆盖 badge 末字。末字母 "A" 位于 x 1435.9–1448.0，被遮住大半。
- P1 卡面实测：显示为 `…LÍNGUA PORTUGUES`，"A" 不可见。
- pt 是唯一溢出的 fr 版：各版 badge 右缘实测——de 1396.8、en 1381.5、es 1433.0、it 1331.9、ja 1112.1、ko 1150.0、nl 1408.1、**pt 1440.2（溢出）**、ru 1362.1、zh-cn/zh-tw 1072.5；侧栏左缘均为 1439.5。
- **门禁为何漏掉**：`occlusion_audit.py` 按文本节点覆盖率 ≥30% 报警，单个字母约占节点的 0.1%；`sweep_text_overflow.py` 阈值为 right>1890，未触发。这是真实的单字遮挡缺陷，不是误报。
- **修复指向**：缩短 `expl.py` 的 `E["badge"]`，并同步缩短 `tools/tables.json` 中 `/columns/pt/badge_template`（使今后各版一致），例如把尾句 `"A EDIÇÃO PARA OS LEITORES DE LÍNGUA PORTUGUESA"` 缩短（如改为 `"A EDIÇÃO PARA OS LEITORES PORTUGUESES"`，可省约 70px），使右缘留出余量地低于 1439.5；改后重渲染 + 重新完整校对，并实测新右缘。

### F5 — `head_lire` 译词不准（已印出，P6）

- **位置**：`expl.py:74`，P6 小节标题。
- **本版写法**：`"head_lire": "LIRE LE CALENDRIER　HORÁRIO"`。
- **证据**：该节是日期时间线（"Leia a linha do tempo acima"），"HORÁRIO" 意为时刻表/时间表；正确词是 "CALENDÁRIO"（日历）。对照：nl 用 `AGENDA`，ru 用 `КАЛЕНДАРЬ`（日历）；de/es/it/en 均完整翻译。
- **不影响结论**（已是未定稿）。**修复指向**：`expl.py` 的 `head_lire` 改为 `"LIRE LE CALENDRIER　CALENDÁRIO"`。宽度已实测可行：22pt Newsreader-SemiBold 下全串 440.1px，第二段起于 x=366.5，右缘 528.1，低于下一栏左缘约 545。

## 重点核查：Q58 与 D1/D2/L1

### Q58 —— 通过（按任务裁决，不列为问题）

- 本版：题干 `Marseille a perdu contre ___, le promu.`（`content34.py:193`），答案 Le Mans；P8 注记 `58. Le Mans (Le Mans vence em Marselha)`；P4 辩论框 `Le Mans peut-il rester en Ligue 1 après sa victoire à Marseille?`——三处互洽。
- 公开来源多源核实（2026-12-01）：J11，2026-11-22（周日），Olympique Marseille 2–3 Le Mans FC，Stade Vélodrome；OM 半场 2-0 领先，Le Mans 3-2 逆转，Vercruysse 90e+5 绝杀（Orange；Flashscore；sportradar：winner Le Mans FC 3-2）。
- **协调说明（非问题）**：core-fr 在本版建成后由 fix1 改为 `Lille a perdu contre ___` / `sa victoire contre Lille` / `Le Mans gagne contre Lille`，原因是 J11 写法与本版自带的 J12 积分表（`Le Mans – Lille 2-1`、`Auxerre – Marseille 0-2`）矛盾。pt 版建于 fix1 之前，故与当前 core 在这 3 处字符串上有差异。按任务裁决 Q58 正确，不列为问题；fix1 日志本身说明 fr 各 fan-out 版在 core 重校后刷新——请协调员处理，不在本报告中重议。

### D1 / D2 / L1 核查结果

| 项 | 核心错误 | 本版葡萄牙语写法 | 结果 |
|---|---|---|---|
| D1 `box_senat` | "Le texte repart à l'Assemblée."（方向错） | "O texto volta à Assembleia." | **错，已印出** → F1 |
| D2 `n_fill5f` | "Aller au cinéma" | "Ir ao cinema" | **错，已印出** → F2 |
| L1 `n_gp3` | "quatre temps" | "quatro tempos: choisir" | **错，未印出（潜在）** → F3 |

## 门禁结果（2026-12-01 只读重跑，日志见 scratch-fr-pt-proof1/）

| 门禁 | 结果 |
|---|---|
| freeze（core-svg vs pt svg，8/8 页） | 通过（差异均为讲解层/家具法文串与 P8 法文注记；唯一与 fan-out-B 存档的差异是 core-fix1 的 Q58 三处字符串）。每页增/减：p1 +32/−23、p2 +53/−44、p3 +43/−39、p4 +58/−45、p5 +42/−35、p6 +39/−31、p7 +48/−34、p8 +206/−196；新增全角空格（U+3000）40 个、拉丁字符 475 个。已审计被移除串：全部为讲解层/家具法文串、P8 法文注记、日期/家具行，无冻结的法文正文被移除。 |
| p8 extract（--total 150） | 注记集 **121/150**（与设计一致） |
| p8 compare（vs core P8） | **CLEAN**：noted 121 vs 121，missing=[]，extra_count=0，keydiff=[150]（Q150 为开放题，预期内） |
| occlusion_audit.py | 自测通过（6 类自测触发，干净对照静默）；pt SVG **0 报警**——但 F4 的单字遮挡低于其 30% 阈值，见 F4 |
| sweep_text_overflow（pt 版） | **0 报警**（right>1890 或 y>2690）——F4 同样低于阈值，见 F4 |
| P8 最小字号（PyMuPDF，双 PDF） | 505 个 span，最小 **11.25pt**，低于 11.25pt 者 0，低于 9.75pt 者 0——符合 SOP §1.1 目标 |
| print/web 文字层 | `pdftotext`（无排版）均为 **50,734 字节，逐字节一致**；`-layout` 版均为 **106,674 字节，逐字节一致** |
| TO-FILL / `·` | print 文字层中 TO-FILL 0 处；`·` 0 处；VOL.8 提及 16 次（与 KIT 一致） |
| 150 题重推 | 全部答案与题干/正文/图表一致，无答案键错误（见下） |

## 150 题重推摘要

编号连续 1–150（按页 10/15/18/18/17/18/12/42）。抽查重推均正确，例如：Q1–10（40、Attissogbe、treize、26、201、33、B、B、C、B；Q10 B = 13e journée 4–6 déc）；Q11–14 星期（lundi/mardi/mercredi/dimanche；12-07 周一、12-08 周二、12-09 周三、12-13 周日，经 `date -d` Europe/Paris 核实）；Q19 B 1 501,94 €；Q21 C（+3 200 %）；Q31–34（27/19/12/9）；Q38–43（Lyon/8/2 h 12/gratuite/2/38 ans）；Q56–61（29/Lens/Le Mans/Paris FC/14e/Katowice）；Q66 C（vendredi 11 déc；2026-12-11 为周五）；Q67–72（samedi/comédie musicale/Soprano/10/comparer/aller）；Q92–96（a échoué/ont adopté/va/peut/18 avril 2027；2027-04-18 为周日）；Q97–104、Q109–116、Q117–124、Q125–129、Q130–134、Q135–139、Q140–144、Q145–149 均与题干一致；Q150 开放题。**未发现答案键错误。**

## 事实核查（公开来源，2026-12-01）

全部确认，无事实错误：

- **橄榄球**：法国 40–34 南非，2026-11-29（周日），Twickenham，首届 Nations Championship 决赛；Attissogbe 终场哨后绝杀（84e），法国 13 打 15，周一登顶世界第一（Reuters 经 Boursorama；Orange Sports；sportradar；Le Courrier de France 证实 "menée 33-34" 至最后时刻）。比分算术一致：双方各 4 个达阵，法国 4 个罚踢对 2 个。
- **法甲 J12**（11-27–29）：9 场 33 球，无平局；Brest–Paris FC 1-0；Angers–Lens 2-5（Sima 独进 Lens 全部 5 球）；Le Havre–Strasbourg 1-3；Le Mans–Lille 2-1；Nice–Troyes 4-1（Wahi 帽子戏法）；PSG–Lorient 2-0；Auxerre–Marseille 0-2；Toulouse–Rennes 3-2；Lyon–Monaco 1-3。积分：PSG 29、Paris FC 23、Marseille/Brest/Lille 21（pari-ligue1.fr；universdusport.fr；sportradar）。
- **Miss France 2027**：2026-12-12（周六），Arena Futuroscope，31 名候选人，TF1 21 h 10，Hinaupoko Devèze（Miss France 2026）加冕继任者；Mandy Goudal（Poitou-Charentes）38 岁、两个孩子的母亲，史上最年长选手；年龄 18–38 岁（Wikipedia；ouistarstravel；amoledo）。
- **里昂灯光节 2026**：12-05（周六）至 12-08（周二），4 晚；19–23 h（12-06 周日 18–22 h）；27 件作品、约 20 个地点、14 国、免费、2025 年超 200 万观众；12-08 点烛传统自 1852 年；12-08 火炬上山（meridiandispatch；weekylyon；festipath；allovoyages）。
- **Smic**：自 2026-12-01 起 +1.6%（2026-11-09 社会会议后宣布；2026-11-25 第 2026-1082 号法令）；净月薪 1 501,94 €（原 1 477,93 €，+24,01 €）；时薪毛额 12,31 → 12,51 €；2026 年内第 3 次上调，全年 +5.3%（service-public.gouv.fr；法国劳工部）。
- **预算**：社保预算参议院 2026-11-18 通过，201–124，15 票弃权（340 人投票）；国民议会 2026-10-23 否决社保收入部分，115–1；混合委员会 2026-11-26（周四）失败（7 名众议员 + 7 名参议员，不到 1 小时），50 天期限于 2026-11-26 午夜到期；文本自 2026-12-07（周一）起回议会二读（11-30 当周先过委员会）；预算收入部分参议院 2026-11-29 通过，194–119；议会 2026-11-04 否决预算收入部分，458–0（2 票弃权）；参议院全体庄严投票 2026-12-09（周三）；最后期限 2026-12-17（周四）午夜（宪法第 47 条）；49.3 / 政令未排除（nosparlementaires.fr；Public Sénat 多源；Localtis/Boursorama）。
- **3% 平台税**：参议院 2026-11-26（周四）投票，Cédric Vial 参议员修正案 I-3054（+8 名联署），违背政府意见；对使用新闻内容的搜索引擎、社交网络、视频平台、即时通讯与 AI 服务征 3%；年收入 >2500 万欧元门槛；自 2027-01-01 起；尚未成为法律（12-09 庄严投票，之后混合委员会）（ppc.land；maccus.fr）。
- **Star Academy S14**：第 8 场 prime（face-à-face）2026-11-28（周六）：Ydriss 淘汰（公众救 Mélina，导师一致救 Leeloo，学员 4–2 投 Brieuc 胜 Ydriss）；Cameron 凭 "Couleur menthe à l'eau"（Eddy Mitchell）击败 Félix 获豁免，2026-12-05（周六）21 h 10 开场 prime（音乐剧主题，嘉宾 Soprano 与 Angèle）；剩 10 名学员；下一场 prime 破例于 2026-12-11（周五）（serie-news；Orange；mediaterranee）。
- **Téléthon**：第 40 届，2026-12-04（周五）–12-05（周六），代言人 Patrick Fiori，首届 1987 年，捐款 36 37（France Télévisions；AFM-Téléthon；Wikipedia）。
- **女子手球欧洲杯 2026**：12-03–12-20，5 个合办国（波兰、罗马尼亚、斯洛伐克、捷克、土耳其）；法国在卡托维兹（Spodek 体育馆）：12-05（周六）18h 对波兰、12-07（周一）20h30 对法罗群岛、12-09（周三）20h30 对乌克兰；主轮 12-11/13/15/16；半决赛 12-18，决赛 12-20 卡托维兹；小组赛仅 beIN SPORTS，法国电视台自 主轮起转播；热身：法国–德国 34–34，2026-11-28 Neu-Ulm（FFHandball；Orange Sports）。
- **12-09（周三）上映影片**："Changer l'eau des fleurs"（Jeunet，Leïla Bekhti 饰墓园管理员，改编自 Valérie Perrin，2 h 12）；"Mariage au goût d'orange"（Honoré，Adèle Exarchopoulos、Vincent Lacoste、Paul Kircher，七个孩子的家庭，1978 年南特婚礼）；另有 "Wildwood"（Laika，Travis Knight）、"Le Chat chapeauté"（法语配音 Ahmed Sylla）、"Everybody Digs Bill Evans"；Astérix《Le Royaume de Nubie》12-02 上映（Wikipedia 2026 法国影片列表；sortiraparis；ayther）。
- **民调**：Ifop 2026-11-18 发布（实地 11-13–16，n=1 690，6 种组合）：Le Pen 32%（各假设下 32–36%）、Mélenchon 17%（17–19.5%）；Elabe 2026-11-14 发布（实地 11-12–13，n=1 500）：Le Pen 31–33%、Mélenchon 17–18.5%；本刊 "Le Pen 31–36%、Mélenchon 17–19.5%、误差 1.5–3.1 个百分点" 与两项民调合并一致；首轮 2027-04-18（周日）（presitracker.fr；vote-scope.com；dileviathan.fr）。
- **法国–威尔士**：2027-02-06（周六），法兰西体育场，六国赛 2027 首轮（sportradar；lecourrierdefrance）。
- **欧国联抽签**：2026-11-20（周五）中午，Nyon 欧足联总部；法国 A1 组第一（13 分）为种子队，四分之一决赛对西班牙，首回合 2027-03-25 在西班牙，次回合 2027-03-28–30 在法国主场（nrmagazine.com；sport-minute.com；fansdefoot.fr；footinterview.fr；infomercato.fr）。
- **斯特拉斯堡圣诞市场**：2026-11-27–12-24；每日 11 h 30–21 h（12-11/12/18/19 延至 22 h；12-24 18 h 关闭；12-25 无摊位）；bredele（karlobag.eu；iscapade.com；hostelleriereeb.fr；marches-de-noel.fr；saveurmarche.app）。
- **星期/日期配对**：经 `date -d`（Europe/Paris）核实：2026-12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日；2026-11-22 周日、11-26 周四、11-20 周五、11-18 周三、11-14 周六、10-23 周五、11-04 周三；2027-01-02 周六、01-03 周日。本刊全部星期/日期配对一致。

## 卡面目检（8 张）

- P1：除 F4 badge 遮挡外干净。P2：干净。P3：干净（Méliès 图 + 图注无误）。P4：干净；Q58 题干与辩论框清晰。P5：干净（Chéret 海报 + 图注无误）。P6：版式干净；F1 错误注记可见于印品。P7：干净；gp3 讲解正确。P8：干净；答案清晰；F2 错误注记可见（`72. aller (Ir ao cinema)`）；Q58 注记可见。P2–P8 无溢出、无重叠、无页脚侵入。

## 核查通过、不列为问题

- `page_line` `"Página {n} de {total}"` 经 `bslib4.py:69` 渲染为 `Página N de 8`，与 `tables.py` 家具 pt 值一致。
- `head_avous` `"À VOUS!　A TUA VEZ!"`（tu 式）：与 es 版 `¡TE TOCA!` 等同级惯例一致，非语域缺陷。
- `head_foot` / `head_opinion` / `head_sortir` / `head_3dates` / `head_comp6` 留法文：与 nl/ru fan-out 行一致，为 fan-out-B 既定惯例（KIT §5），非缺陷。
- `n_neg3` `"ne...pas = non"` 与核心完全一致；`n_gp2` / `n_gp7` 与核心一致；`n_micro4c` 为 Q58 注记，按裁决通过。
- 法文核心正文冻结，与 core 一致，仅两处已记录的字号补丁（`content56.py` `head_lire` 25→22pt；`content7.py` `head_outils` 27→24pt）；fan-out 未改动任何法文文章正文。
- `bridge_trains`（expl.py 中定义，未在 content 中使用）为闲置键，无印出影响。
- ABSTRACT.txt：一行葡萄牙语，无 ASCII 双引号，内容属实（"Os Bleus campeões 40-34, o orçamento sem acordo, a Festa das Luzes de Lyon, a Miss França e o 40.º Téléthon … 150 exercícios, A2–B2, 7–13 de dezembro de 2026"）。

## 未独立复核项（承接核心第 1–3 轮校对，未在本轮重新查证，不列为问题）

"natalophobie" 谷歌趋势研究的具体数字（+3 200%、3 600 对 110 次搜索、67 种表述、+3 400%、自 11 月起 +340%）；CGT 罢工预告 10-08–12-15；学校假期 12-19–01-04；Foucault 第 32 年主持 / Marie Villez 文化常识 16.5/20；Star Academy 细节（Vianney 教父、Mosimann 总监、Nikos Aliagas 主持、主题曲 Céline Dion "Dans un autre monde"、学员 18–26 岁、Ydriss 19 岁）；Bruegel 1565 / Méliès 1902 / Chéret / Littré / Atget 图片出处（公共领域，见 CREDITS.md）。如需追查，请协调员另派。

## 文件指纹（2026-12-01 实测，与 KIT 一致）

| 文件 | 大小 | SHA-256 |
|---|---|---|
| print PDF `La-Lucerna-VOL7-fr-pt.pdf` | 11,030,649 字节，8 页 | `3fdefe1a186663b555bc0ef4f543ada8cd416572783ddc4131083dadbda1f10a` |
| web PDF `La-Lucerna-VOL7-fr-pt-web.pdf` | 1,131,916 字节（<7 MB），8 页 | `db69419c0ccecf03a038ba746488673ba9d28634292f6cb075e9b557adff7c32` |
| `.text.md` | 50,442 字节 | `55232a13c6b4fd58fd92707a35698d522fa19348cab5bd001b1cda3b669aefd6` |
| SVG | p1 `015dbb2a…`、p2 `6638714d…`、p3 `f953bd42…`、p4 `c4a76df5…`、p5 `3e521911…`、p6 `2a1c3f8b…`、p7 `b3f89eb5…`、p8 `c3d17f51…`（全值见 KIT；已用 `sha256sum svg/*.svg` 核实） | |

## 后续要求（SOP §8.4）

修复 F1–F5 后须重渲染，并重新做**完整一轮**校对（从头，不可只复核改动处）。本报告仅针对上述指纹的成品有效。
