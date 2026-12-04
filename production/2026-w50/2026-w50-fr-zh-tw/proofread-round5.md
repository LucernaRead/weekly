# W50 fr-zh-tw round5 独立校对报告

- **版**：2026-w50-fr-zh-tw（法语 × 繁體中文），VOL.7，刊期 2026-12-07–2026-12-13
- **校对员**：round5 独立校对（subagent）
- **时间**：2026-12-02（EST 16:41 派单；报告完成当日）
- **结论：定稿**（本轮零问题，符合 SOP §8.4「定稿仅当一整轮零问题」）
- **问题数：0**

## 产物 SHA（已逐字节核对，与派单所述一致）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print `La-Lucerna-VOL7-fr-zh-tw.pdf` | 12,563,277 B | `f91bb85b818190086b8f8b6bdc66075272fc9c8c2f71b9dc08d097518ba70542` |
| web `La-Lucerna-VOL7-fr-zh-tw-web.pdf` | 1,623,374 B | `a67d57cd15342ca1adc8922c8c4cfb6082b27cc13fce129b85868b6e96a78146` |
| `2026-w50-fr-zh-tw.text.md` | 49,775 B | `83f759fb01dbfb58a1ec85846f9e74a7967a1ccb852fde150e0a992ac3c93a3c` |

## 问题清单

无。本轮发现问题 **0 项**。

## 核实通过项

### 1. 五层复核（F7 / F8 / Q117 / Q63 / Q58）——全部通过

脚本 `verify_round5.py`（scratch 目录），输出 `verify-round5.log`。计数口径说明：跨文件拼接源码后用 `<[^>]+>` 去标签会误删文本（拼接后源码含 4 个 `<` 仅 2 个 `>`），导致源码计数误报 0；已改用逐文件计数 + PyMuPDF 按栏排序的块文本重算，以下数字为修正后结果。

- **F7** 新句 `annulée par le Sénat, défendue par les députés`：源码 / SVG / print / web / `.text.md` 各 **1**；旧串 `rétablie par le Sénat`、`refusée par les députés` 各层 **0**；与 core-fr 逐字一致。print P6 左栏块文本连续可读。
- **F8** 新句 `340 euros, selon le baromètre Cofidis / CSA de novembre 2026`：五层各 **1**；`471,60` 各层 **0**。print P2 中栏块文本连续可读。
- **Q63**：注记「學員投票淘汰」源码 1、渲染层 0（设计如此，63 ∉ PRINT_NOTES）；「是熱內的電影」五层各 2（仅 Q30 / Q123 合法）；裸答案 `63. B` 各渲染层 1。
- **Q117**：`jeudi 26` 本版五层各 **4**；`mercredi 26` 各层 0；核心为 5 处（多 1 处是核心法语注记 `n_mcq_b3`，属 fan-out 正常差异）。
- **Q58**：`sa victoire contre Lille`、`Lille a perdu contre` 五层各 1；`sa victoire à Marseille`、`Marseille a perdu contre` 各层 0；注记「勒芒主場 2-1 擊敗里爾」五层各 1；旧串「勒芒在客場擊敗了馬賽」各层 0。
- `content*.py` 与 core-fr 逐字节一致：content12.py、content34.py、content56.py、content7.py、content8.py、bslib4.py、run.py 全部 identical（F7 在 content56.py:103，F8 在 content12.py:171，与核心逐行相同）。
- `expl.py` 键集：本版 310 = 核心 310，无缺失、无多余；`n_` 键 128/128。**128 个 n_ 键已逐项语义对照核心，全部忠实**（无错位）。`n_photo2`：本版「學員投票淘汰」对核心 "Les élèves ont voté"；「是熱內的電影」在本版 expl 值中仅 2 处（n_vf5、n_mcq_b7），核心 "C'est Jeunet" 亦 2 处。PRINT_NOTES 共 121 项，63 不在其中，62 / 64 在列。

### 2. 日期星期核验——通过，零例外

`TZ='Europe/Paris' date -d` 核验 28 个日期：2026-11-18 周三、11-20 周五、11-22 周日、11-26 周四、11-27 周五、11-28 周六、11-29 周日；12-01 周二、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-17 周四、12-18 周五、12-19 周六、12-20 周日；2027-01-02 周六、01-03 周日、01-04 周一、02-06 周六、04-18 周日。全部与文中星期一致。

### 3. 150 题逐题重推——全部通过（Q150 开放题除外）

已通读 `.text.md` 全文 1098 行。登记表核验（`registry_check.py`）：注册 150 题（content12 25 + content34 36 + content56 35 + content7 12 + content8 42），编号连续 1–150，印出答案 150，key 0 差异、印出注记 0 差异。

- 按版：P1 Q1–10 ✓；P2 Q11–25 ✓；P3 Q26–43 ✓；P4 Q44–61 ✓（含 Q58）；P5 Q62–78 ✓；P6 Q79–96 ✓；P7 Q97–108 ✓；P8 Q109–150 ✓（含 Q117 B、Q119 C）。
- 算术重算全部正确：Smic 1 501,94 − 1 477,93 = 24,01；12,31 × 1,016 ≈ 12,51；三次上调累计约 +5,28% ≈ 文中 +5,3%；法甲第 12 轮 9 场进球 1+7+4+3+5+2+2+5+4 = 33；橄榄球 40 = 4 达阵 20 + 4 转换 8 + 4 罚踢 12，南非 34 = 20 + 8 + 6；natalophobie 3 600/110 − 1 ≈ +31,7 倍 ≈ +3 200%、12 300/350 − 1 ≈ +34,1 倍 ≈ +3 400%。
- 金句 8 句逐字出自本期正文，页码全部正确（P1、P3、P1、P4、P5、P6、P6、P3）；P7 工具箱三句（A2 Smic 句 P2、B1 四时态句 P1、B2 CMP 句 P6）均出自正文。
- 配对题 5 组（Q22–25、49–52、73–76、85–88、140–144）与登记表一致；Q105–108 改正句全部正确；Q113 `propose`、Q114 `aimé`（avoir + 过去分词、宾语在后、无配合）、Q120 `irais`、Q121 `semble`、Q136 比较级倒置、Q139 `pas encore` 改写均正确；Q103 注记「條件式動詞變位：reprendrait」指句中另一动词，与核心法语注记逐字对应（沿用 round3 裁定，非问题）。
- Q10 答案 B（第 13 轮 12 月 4–6 日）与 P4 正文一致；Q108 答案「La Fête des Lumières commence samedi 5 décembre」（12 月 5 日确为星期六）。
- P8 徽章计数与登记表一致：A2 16、B1 15、B2 7（Q140–144 共用一徽章、Q145–149 各一徽章，合计 38 枚）。
- 范文《Mon samedi 12 décembre》重数 **89 词**（字母词 89，计入数字 12 / 36 / 37 为 92；round4 称 97 词为另一种计数口径），在 80–100 词要求内。

### 4. 外部事实新鲜核实（2026-12-02 当天搜索）——全部通过

- **橄榄球决赛**：法国 40-34 南非，11 月 29 日周日 Twickenham，首届 Championnat des nations 决赛，Attissogbe 终场哨后达阵（84/85 分钟，第二个达阵）、法国一度 13 人、Ramos 20 分（4 罚踢 + 4 转换）、法国升至世界第一；「79 分钟时 33-34 落后」与 Libbok 78 分钟罚踢反超一致（AFP / Boursorama、Orange、itsrugby、Sportradar 一致）。
- **法甲第 12 轮**：9 场比分与报纸逐场一致（Brest–Paris FC 1-0；Angers–Lens 2-5；Le Havre–Strasbourg 1-3；Le Mans–Lille 2-1；Nice–Troyes 4-1；PSG–Lorient 2-0；Auxerre–Marseille 0-2；Toulouse–Rennes 3-2；Lyon–Monaco 1-3）；Sima 11 月 28 日客战昂热独进 5 球（43'、64'、70'、76'、81'），12 年来首个法甲单场 5 球（Carlos Eduardo 2014 年 10 月以来首人）；积分榜 PSG 29、Paris FC 23、Marseille / Brest / Lille 21；Le Mans 为升班马（"le promu" 正确），2-1 胜里尔（Mafouta 45+2'、Ueda 61'、Rabillard 88'）。
- **Smic**：12 月 1 日上调 1,6%，净 1 501,94（原 1 477,93，+24,01）、时薪 12,31 → 12,51、11 月 9 日社会会议后宣布、2026 年 11 月 25 日第 2026-1082 号法令（service-public.gouv.fr、Légifrance 一致）；2026 年 6 月上调 +2,41%。
- **星学院第 14 季**：自 10 月 10 日，Vianney 任 parrain、Mosimann 任 directeur、Nikos Aliagas 主持、季歌 Céline Dion《Dans un autre monde》；11 月 28 日 face-à-face 专场 Ydriss 被学员 4-2 淘汰（Zoé、Noémie、Cameron、Maud 投 Brieuc；Félix、Kylian 投 Ydriss）、Mélina 观众救回、Leeloo 教师一致救回、Cameron 击败 Félix（《Couleur menthe à l'eau》）获豁免并开场 12 月 5 日专场、剩 10 名学员（Orange / Puremédias / Stéphane Larue / Wikipedia 一致）。附注：一来源称 11 月 28 日为「第 9 个 prime」，与 kingofgeek / Larue（第 8 个 prime，12 月 5 日为第 9 个）不一致；报纸未给 prime 编号，不构成问题。
- **法国小姐 2027**：12 月 12 日周六 Futuroscope Arena、31 位候选人、主题 « Les Miss et la mode »、Mandy Goudal（Poitou-Charentes）38 岁两孩史上最年长、Marie Villez（Picardie）常识测试 16,5/20、年龄跨度 18–38 岁、TF1 21 h 10、Hinaupoko Devèze（Miss France 2026）传冠、Jean-Pierre Foucault 第 32 次连续主持、Thierry Baumann 联合主持（Wikipedia、TF1 Pro 档案、OUISTARS 一致；一篇旧报道称 Goudal「37 岁」为其当选地区小姐时的年龄，现行官方档案为 38 岁，报纸正确）。
- **参议院 3% 税**：11 月 26 日周四通过修正案 I-3054 rect. bis，Cédric Vial（LR）等 9 名参议员提出，针对搜索引擎 / 社交网络 / 视频平台 / 即时通讯与利用新闻的 AI 服务，超 2500 万欧元营收起征、自 2027 年 1 月 1 日起，政府持反对意见、尚未成法；庄严投票 12 月 9 日（Sénat 官网、CB News、多家报道一致）。
- **预算票数**：社保法案 recettes 10 月 23 日被国民议会 115–1 否决；国家预算 recettes 11 月 4 日被 458–0 否决（另 2 票弃权）；参议院 11 月 18 日以 201–124 通过社保预算（另 15 票弃权）；11 月 29 日以 194–119 通过国家预算 recettes；CMP 11 月 26 日失败（7 名议员 + 7 名参议员），50 天期限 11 月 26 日午夜到期；新读委员会 11 月 30 日起、全会 12 月 7 日起；参议院 11 月 17 日以 200–129 投票恢复 2023 养老金改革日程——与 F7 新句一致。
- **总统民调**：Le Pen 首轮 31–36%（Ifop-Fiducial 11 月 18 日：32–36%）、Mélenchon 第二 17–19,5%（Ifop 11 月 13–16 日：19,5%；Elabe 11 月 12–13 日：17–18,5%）；误差幅度 1,5–3,1 个点与各机构公布的误差区间一致；首轮定于 2027 年 4 月 18 日。
- **Cofidis / CSA**：第 10 届圣诞晴雨表 2026 年 11 月 4 日发布，礼物均价 **340 欧元**（+43 欧元，2025 年为 297 欧元）、圣诞总预算均值 581 欧元、中位数 400 欧元。报纸写「礼物均价 340 欧元」准确（340 是礼物分项，不是总预算）。
- **女手欧锦赛**：12 月 3–20 日、五国合办；法国–波兰 12 月 5 日周六 18 h、法国–法罗群岛 12 月 7 日周一 20 h 30、乌克兰–法国 12 月 9 日周三 20 h 30，均在卡托维兹 Spodek；主轮 12 月 11–16 日、半决赛 12 月 18 日、决赛 12 月 20 日；小组赛仅 beIN SPORTS，主轮起 France TV 转播。热身赛法国–德国 34-34，11 月 28 日 Neu-Ulm（Ratiopharm Arena）。
- **六国赛 2027**：法国–威尔士 2027 年 2 月 6 日周六 17 h 40，Stade de France。
- **Téléthon**：第 40 届，12 月 4–5 日，Patrick Fiori 任 parrain、Gabin 为大使之一（五组大使家庭之一）、捐款号码 36 37、自 1987 年起（France Télévisions / AFM-Téléthon 一致）。
- **电影**：Jeunet《Changer l'eau des fleurs》12 月 9 日上映、2 h 12、Leïla Bekhti 饰墓园看守、改编自 Valérie Perrin；Honoré《Mariage au goût d'orange》12 月 9 日（Adèle Exarchopoulos、Vincent Lacoste、Paul Kircher，七兄妹、1978 年南特婚礼）——一处 elle.ch 摘要误写 12 月 16 日，但 Wikipedia 2026 年法国电影列表及另外五家来源均为 12 月 9 日；《Wildwood》（Laika、Travis Knight）、《Le Chat chapeauté》、《Everybody Digs Bill Evans》均为 12 月 9 日。
- **Astérix**：《Le Royaume de Nubie》12 月 2 日周三上映，11 月 22 日周日单日 avant-première 逾 80 000 人（AFP 口径）；报纸「un chiffre d'avant-première, pas encore un résultat commercial」定性准确。
- **里昂灯光节**：12 月 5 日周六至 12 月 8 日周二，27 件作品、20 个地点、14 国艺术家；开放时间 12 月 5 / 7 / 8 日 19–23 h、12 月 6 日 18–22 h；免费；预计近 200 万游客（2025 年亦约 200 万+）；烛光上山 12 月 8 日周二；部分作品延至 2027 年 1 月 3 日。
- **国联抽签**：11 月 20 日周五尼翁，八强抽签，法国–西班牙，法国小组第一为种子队、3 月回合法国主场（ohmyfootball、footactualite、sport-minute 一致；报纸未写对手名，只写抽签事实与种子队身份，均正确）。
- **SNCF / 罢工**：圣诞车票自 9 月 30 日发售（TGV INOUI / Intercités 12 月 13 日–1 月 6 日行程）；CGT-Cheminots 预告 10 月 8 日–12 月 15 日；截至 11 月 25 日无全国性圣诞罢工宣布；12 月 1 日周二公共部门行动日（八大工会）；圣诞假期 12 月 19 日周六–1 月 4 日周一；针对 12 月 18 日周五罢工的预告最晚 12 月 12 日周六送达（SNCF Connect、actu-alt-plus、dimensionsfrance 一致）。

### 5. 繁體中文讲解层核查——通过，无简体渗漏

- 简体字探针 `probe_cjk.py`：**CLEAN，0 hits**（round4 曾报「冠」1 命中，为已知探针假报；本轮 0 命中）。
- `.text.md` 与核心 `.text.md` 逐行 diff：均为 1098 行；core-only 198 行、ed-only 198 行；**198 个差异 hunk 全部是讲解层 / 家具**（译注、标签、答案简析、刊头），法语正文句子逐字相同。
- 显示假象已查实、不是缺陷：`verify-round5.log` 里 `n_read4` 显示为「星期一早上要去��學」、某 hunk 里「要用現��時」——AST 直接读取确认原值确为「星期一早上要去上學」「動詞 proposer 要用現在時」；`.text.md` 中两串各计 1；文件含 U+FFFD 0 个、代理对（surrogates）0 个。这是工具输出渲染假象。
- `.text.md` 内「·」计数 **0**；8 个 SVG 内「·」计数 **0**。
- ABSTRACT.txt：单行、113 字、无 ASCII 双引号，内容与本期主题一致（「法國隊40-34首奪橄欖球冠軍、預算未達成協議、里昂燈光節、法國小姐與第40屆Téléthon慈善募捐——給中文讀者以閱讀學法語的150道練習題，A2–B2，2026年12月7日至12月13日。」）。

### 6. 8 版逐版看图——全部干净

`cards/` 内 8 张 PNG 逐版目检：无溢出、无重叠、无压页脚、图片与出处齐全。

- **P1**：刊头、徽章、议程表、预算框、1920 年法国队图（Le Miroir des Sports, 1920, domaine public）与图注、QUIZ ÉCLAIR Q7–10、À VOUS Q1–6、目录、每周一词均在位；页脚「第1版／共8版」。
- **P2**：F8 新句在中栏完整印出；勃鲁盖尔《雪中猎人》图与出处（Pieter Bruegel l'Ancien 1525–1569, domaine public）；DIRE LA DATE 表、练习 A–D 均在位；页脚「第2版／共8版」。
- **P3**：梅里爱《月球旅行记》图与出处（Georges Méliès 1861–1938, domaine public）；Q30 题干在位；ZOOM 栏、DATES À RETENIR、词表均在位；页脚「第3版／共8版」。
- **P4**：Q58 题干「Lille a perdu contre ___ , le promu」与辩论框「après sa victoire contre Lille」在位；配对 49–52 在位；页脚「第4版／共8版」。
- **P5**：Q63 题干在位；夏雷海报图与出处（Jules Chéret 1836–1932, domaine public）；配对 73–76 在位；页脚「第5版／共8版」。
- **P6**：F7 新句在正文完整印出；预算日程表数字与核实一致（115–1、458–0、201–124、194–119、17 déc. art. 47、18 avr. 2027）；Q79–96 在位；页脚「第6版／共8版」。
- **P7**：利特雷版画与出处（Duvivier & Trichon, domaine public）；8 句金句与页码、Q97–108、诊所 Q105–108、读者园地范文与「非读者来信」说明、VOL.8 预告框均在位；页脚「第7版／共8版」。
- **P8**：Q109–150 在位，Q117「C. jeudi 26」与 Q119「C. jeudi 26」印出；范文框、全部答案附简析、阿特热图与出处（Eugène Atget 1857–1927, domaine public）均在位；页脚「第8版／共8版」。
- 6 张公版图均以 base64 内嵌于 SVG；`assets/` 内源文件与 `CREDITS.md`（14 行）齐全。

### 7. TO-FILL 占位——完好，未预写赛果

SVG / `.text.md` / print / web 均为 **0** 处 TO-FILL；VOL.8 指向 SVG **16 处**（Téléthon 总额、第 13 / 14 轮赛果、法国小姐结果、参议院 12 月 9 日投票后续、灯光节总结、女手欧锦赛决赛、星学院 12 月 5 / 11 日黄金档、读者来信、新民调），只核占位完好，不预写赛果。

### 8. 沿用观察（round2 / round3 / round4 已裁定为非问题，本轮未再列为问题）

- P2 DIRE LA DATE「12月10日星期四 — 本週繼續，燈光仍在」：灯光节正期 12 月 5–8 日，但部分作品延至 2027 年 1 月 3 日仍可见，字面可成立，表述略宽松。
- 词表几处意译式释义（P3 `une bougie — 小火苗`、`la couronne — 冠軍獎品`；P5 `une chanson — 可以唱的歌`、`un élève — 學校學員`），各自语境下可理解。
- P7 语法栏例句「Le derby PSG – Paris FC se jouera samedi 12 décembre」为栏内造句（非 8 句金句之一），事实正确。
- 「法案回國民議會」各层仍有 1 处，系 P2 议程表另一事实（社保法案 12 月 7 日回国民议会），非 D1 残留。

## 机械门禁结果（独立重跑，全部绿，EXIT=0）

脚本 `run_gates_round5.py`，输出 `gates-round5.log` / `gates-round5.json`（scratch 目录）。

| 门禁 | 结果 |
|---|---|
| `freeze.py diff` 对 core-fr | 新增 CJK 2631、新增 Latin 字串 257 |
| `freeze.py diff` pre/post（fix4 的 `svg-before` 快照对现版） | 仅 p2 +3/−1、p6 +1/−1；CJK 0、Latin +3（恰为 F7 / F8 两句） |
| `freeze.py baseline`（--build 本版） | **8/8** SVG 字节一致 |
| `p8.py extract --total 150` | 印出注记 **121/150**（parse: joined） |
| `p8.py compare` 对核心 P8 | **CLEAN**，missing=[]，extra_count=0，keydiff=[150] |
| `occlusion_audit.py` | 自检 OK（6 类阳性对照全触发），**0 flags** |
| print / web 文字层 | 8/8 页逐字一致；pdftotext 各 **50015 B** 逐字节等；layout 各 **105269 B** 逐字节等 |
| P8 最小字号 | print **11.25pt**、web **11.25pt**（≥ 9.75pt 下限，达 SOP §1.1 目标值） |
| `boxtitle_check.py` | 40 titles、388 body lines、**0 DEFECT、0 OBSERVE、0 marginal** |
| `spill_sweep.py` | 33 boxes、128 candidates、**0 SPILL**（128 OBSERVE） |
| 栏头溢出扫查（`sweep_round5.py`） | **0 flags** |
| `audit_freeze_diff.py` v2 | **PASS**（326 条冻结字面变化 0 条、新增数字 token 0 个） |
| §1.1 SVG 审计 | 纸色 `#fbfaf6`（每页 1 处，共 8 处）；无金色 fill；无近黑 fill；stroked_rects = **0** |

## 工作产物（校对员 scratch）

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-zh-tw-round5/`：`run_gates_round5.py`、`gates-round5.log`、`gates-round5.json`、`verify_round5.py`、`verify-round5.log`、`print-round5.txt`、`web-round5.txt`、`print-round5-layout.txt`、`web-round5-layout.txt`、`freeze-diff-round5.json`、`freeze-diff-pre-post-round5.json`、`freeze-baseline-round5.json`、`p8-extract-round5.json`、`p8-compare-round5.json`、`occlusion-round5.json`、`freeze-baseline/`、`audit_freeze_diff.py`、`probe_cjk.py`、`registry_check.py`、`sweep_round5.py`、`final_checks_round5.py`、`final-checks-round5.json`。
