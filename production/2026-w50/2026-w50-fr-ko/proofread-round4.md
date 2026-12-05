# 2026-w50-fr-ko 第 4 轮独立校对报告

**结论：未定稿（1 个问题，源码层潜伏缺陷，读者面零影响）**

- 版：2026-w50-fr-ko（法语目标 × 韩语读者，VOL.7，刊期 2026-12-07–2026-12-13）
- 校对：round 4 独立全量校对（SOP §8），2026-12-02 13:20–约 15:00 UTC（多伦多时间 08:20–约 10:00）
- 校对对象：Q117 同步后新产物（协调员已实测），本轮第 0 步逐项核实一致，见 §零。
- 方法：怀疑视角独立重推——150 题逐题从正文重推（不抄 P8 答案），与 P8 机械提取键逐一比对；全部日期 `TZ=Europe/Paris date -d` 核实；事实逐项以 2026-12-02 当日公开来源多源新鲜核实；8 张卡片逐版目视；`.text.md` 与 PDF 文字层逐项对照；机械门禁全部独立重跑（脚本与日志见 `hidden_files/w50/scratch-fr-ko-round4/`）。
- 红线遵守：未改任何版文件（本报告除外）、未 commit、未 push、未跑 `lint --write`、未取渲染锁、未直接 import 本版 `content*.py`、未写 `/tmp`。

## 零、产物核对（先于校对，与任务简报逐项一致）

| 产物 | 实测 | 简报 |
|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-fr-ko.pdf` | 13,391,644 B，8 页，SHA-256 `ea8678b8bde7f455ad87015868058981d2a0fa454f0fe55915603e7231f62b37` | 一致 |
| 网页 PDF `La-Lucerna-VOL7-fr-ko-web.pdf` | 1,438,334 B，8 页（< 7 MB），SHA-256 `658bb3704635b35acc31f8c63aa194e7bea8160dca013b80c410cf515697a1fb` | 一致 |
| `.text.md` `2026-w50-fr-ko.text.md` | 51,120 B，SHA-256 `de2e7f84146ad7906cf3517eb722bd78bffc76f232c65fd9944635af232831ec` | 一致 |

SVG 8 枚 SHA（`freeze baseline` 实测）：p1 `673e641d…`、p2 `a1b6171d…`、p3 `028600eb…`、p4 `32e860ff…`、p5 `81926183…`、p6 `dbe055a3…`、p7 `a79dda72…`、p8 `6f389dbe…`；仅 p8 与 Q58 同步态不同（Q117 一词之换），其余 7 枚与同步前逐字节相同。`content8.py` 与核心版逐字节相同（SHA `9c32961c…`）。

## 一、问题清单（1 项）

### 问题 1 — `expl.py:261` `n_photo2` 韩语注记错置：Jeunet 电影注记进了 Q63 的槽位（讲解层源码缺陷）

- **位置**：本版 `expl.py:261`，键 `n_photo2`，当前值 `죄네 감독의 영화 « Changer l'eau des fleurs »`（=「Jeunet 导演的电影《Changer l'eau des fleurs》」）。
- **归属核实**：`n_photo2` 由 `content56.py:27` 用于 Q63（P5 练习，`f.ex("B1", "单选", "B", E["n_photo2"], "Ydriss a été éliminé... A. par le public　B. par les élèves　C. par les professeurs")`），答案键 B「par les élèves」。核心版 `core-fr/expl.py:275` 的 `n_photo2` 为 `Les élèves ont voté`（「学生们投票了」）——与 Q63 题面（正文 P5：「les élèves ont voté, quatre voix contre deux, en faveur de Brieuc」）一致，是正确注记。本版韩语值应为其翻译（如「학생들이 투표했다」），现值却是 Jeunet 电影注记，与 Q63 毫无关系。
- **错置来源**：现值与本版 `n_vf5`（`expl.py:232`，Q30 Vrai/Faux 注记，核心 `C'est Jeunet`）及 `n_mcq_b7`（Q123 注记，核心 `C'est Jeunet`）逐字相同——系复制粘贴时把 Jeunet 注记重复填进了 `n_photo2` 的槽位。Q30 与 Q123 两处用该注记均正确（两处均已印出，见 §六），错的只是 `n_photo2` 这一处。
- **读者面影响：零（已实测）**：Q63 的注记不在 P8 印刷注记集内——`p8.py extract` 实测印出注记 121/150，63 ∉ 注记集（与核心版同一集合）；P8 答案区核心与本版均只印裸键 `63. B`。全卷 `죄네` 出现恰为 3 次（SVG 文本去标签计数：p2 1 次 = P2 日历 `date_9`「영화(죄네, 오노레)」；p8 2 次 = Q30 注记 + Q123 注记），无第 4 次——即错置值未进入任何一层印刷品。`.text.md` 中该串亦仅 2 次（Q30、Q123 答案行）；正确韩语「학생들이 투표했다」全卷 0 处。也就是说：**缺陷只活在 `expl.py` 源码里，SVG/印刷/网页/`.text.md` 四层均无其痕迹**。
- **仍列为问题的原因**：讲解层源码是版的交付物之一（入仓的生产源）；该键一旦进入印刷集（如将来改版扩印注记），错文即直接见报。按 SOP §8 循环规则，发现问题即须修源码、重验——不能因「这次没印出来」而算零问题。
- **修法（协调员另派，本轮只报告、不修复）**：`expl.py:261` `n_photo2` 改为核心注记的韩语翻译「학생들이 투표했다」（或协调员定稿的同义表述）。**重验预期**：Q63 注记仍不在印刷集内，渲染产物（SVG/PDF/`.text.md`）应逐字节不变——修后重跑 `p8.py extract`（仍 121/150、键不变）、`p8.py compare`（仍 CLEAN）与 `freeze.py diff`（仍新增 CJK 2866、拉丁串 266）即可确认；三产物 SHA 应与本轮核实值相同。
- **简报前提勘误**：任务简报称「core-fr expl.py:275 的 "C'est Jeunet" 是已证实的核心层错误」——本轮实测核心版现态并非如此：`core-fr/expl.py:275` `n_photo2` = `Les élèves ont voté`（正确）；`C'est Jeunet` 位于 `n_vf5`（:246，Q30）与 `n_mcq_b7`（:327，Q123），两处归属均正确。核心层当前无此错；**只有 fr-ko 讲解层的译文错置是实锤**。简报的行号/定性可能来自旧版核心或口径混淆，不影响本问题的成立。

## 二、Q117 同步逐项复核（五层全对）

| 串 | 源码 | SVG | print 文字层 | web 文字层 | .text.md |
|---|---|---|---|---|---|
| `jeudi 26` | 4 | 4 | 4 | 4 | 4 |
| `C. jeudi 26` | 2 | 2 | 2 | 2 | 2 |
| `mercredi 26` | 0 | 0 | 0 | 0 | 0 |
| `C. mercredi 26` | 0 | 0 | 0 | 0 | 0 |
| `dimanche 29`（Q117 B 题干） | 1 | 1 | 1 | 1 | 1 |
| `mercredi 18`（Q119 A，未动） | 1 | 1 | 1 | 1 | 1 |
| `117. B`（答案键） | —* | 1 | 1 | 1 | 1 |

\* 源码层键以独立字段 `"B"` 存放，故整串计 0，属口径问题，非缺失。`jeudi 26` ×4 构成：Q117C + Q119C + P1 + P6（P1/P6 为正文日期提及，未动）。`content8.py:101` Q117 题干现为 `C. jeudi 26`，:103 Q119 未动（`A. lundi 16　B. mercredi 18　C. jeudi 26`）。答案键仍为 B（`dimanche 29`），P8 答案 `117. B (럭비 결승은 29일 일요일)`、`119. C (혼합위원회는 11월 26일 목요일 결렬)` 在位；P8 卡面目视确认 Q117/Q119 题干已印出。`date -d`：2026-11-26 确为周四，11-18 周三、11-29 周日。

## 三、150 题独立重推：150/150 与 P8 答案一致

从各篇正文独立重推（不抄 P8），再与 `p8.py extract` 机械提取的 150 个键逐一比对，**全部一致**；Q150 为开放自由写作，无固定答案。抽查重推要点：

- Q1 40、Q5 201、Q6 33（9 场比分之和 1+7+4+3+5+2+2+5+4=33）、Q10 B（13e journée 4–6 déc.）、Q19 B 1 501,94 €、Q21 C（110→3 600 ≈ +3 200 %；350→12 300 ≈ +3 400 %）、Q24 c、Q40 2 h 12、Q58 Le Mans（与 J12 赛果表一致）、Q63 B（学生 4–2 投票淘汰 Ydriss，见 §一）、Q66 C（11 décembre 是周五）、Q72 aller、Q94 "va" 是词库唯一可填词、Q99 choisir（四不定式）、Q102 vote（subjonctif）、Q103 échouait（si + imparfait）、Q109 lundi、Q113 propose（cinéma 单数）、Q114 aimé（avoir，无性数配合）、Q117 B dimanche 29、Q119 C jeudi 26、Q120 B irais（si + imparfait → conditionnel）、Q130 va revenir、Q131 venais、Q135–139 改写题（déjà / plus vite / depuis / futur proche / encore）逐题核对、Q145–149 对话（quelle heure / 21 h 10 / un téléphone / devant la / prime）。
- 词库双射：5 组 « Complétez avec »（P3 Q31–34 {27, 19, 9, 12}、P4 Q56–61 {29, Lens, Le Mans, Paris FC, 14e, Katowice}、P5 Q67–72 {samedi, comédie musicale, Soprano, 10, comparer, aller}、P6 Q92–96 {a échoué, ont adopté, va, peut, 18 avril 2027}）与配对题（Q22–25、Q49–52、Q73–76、Q85–88、Q140–144）逐组核对无误。
- 题量分布：P1 10（1–10）、P2 15（11–25）、P3 18（26–43）、P4 18（44–61）、P5 17（62–78）、P6 18（79–96）、P7 12（97–108）、P8 42（109–150），合计 150，编号连续无缺重；P8 RÉPONSES 区 1–150 号全部在场。
- 模范文 « Mon samedi 12 décembre » 97 词（要求 80–100），空白符切分实测。

## 四、日期：全部核实正确

2026-10-08 至 2027-04-18 间文中全部日期–星期配对均以 `TZ=Europe/Paris date -d` 核实，无错（2026-11-26 周四为本次重点，其余沿用 round 2 已验结论并逐项复核）：10-08 周四、10-23 周五、11-04 周三、11-18 周三、11-20 周五、11-22 周日、11-25 周三、11-26 周四、11-28 周六、11-29 周日、11-30 周一、12-01 周二、12-02 周三、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-17 周四、12-18 周五、12-19 周六、12-20 周日、12-24 周四、2027-01-02 周六、01-03 周日、01-04 周一、02-06 周六、04-18 周日。

## 五、事实：逐项以 2026-12-02 公开来源多源新鲜核实，全部属实

- **橄榄球决赛**：法国 40-34 南非，Twickenham，2026-11-29 周日，首届 Nations Championship 冠军；Attissogbe 鸣哨后制胜达阵（80e+5），法国末段 13 打 15；法国升世界第一。（Reuters / Boursorama / Sky Sports，2026-12-02 新鲜检索）
- **SMIC**：2026-12-01 起 +1.6%，净 1,501.94 €（+24.01 €/月），时薪毛 12.31→12.51 €，法令 2026-1082（11-25 颁布）；2026 年内累计 +5.3%。（service-public.gouv.fr 官方 + LégiSocial / 多源，2026-12-02 新鲜检索）
- **Star Academy S14**：11-28 面对面 prime：Ydriss 淘汰，学员 4–2 挺 Brieuc（Zoé、Noémie、Cameron、Maud 投 Brieuc；Félix、Kylian 投 Ydriss），Mélina 公众救回，Leeloo 老师救回，Cameron 凭 « Couleur menthe à l'eau » 胜 Félix 获豁免并开场 12-05 prime；剩 10 人；12-05 音乐剧 prime 21h10。（kingofgeek / Orange / mradio / stephanelarue，2026-12-02 新鲜检索）——此项同时证实核心 `n_photo2`「Les élèves ont voté」为正确注记。
- **CMP/预算**：7+7 混合委员会 2026-11-26 周四上午失败、无共同文本；50 天期限 11-26 午夜到期；文本回国民议会新读自 12-07；参议院 Sécu 投票 11-18 通过 201–124；国家预算收入参议院 11-29 通过 194–119；截止 12-17 午夜（宪法第 47 条）。（AFP / Public Sénat / LCP，2026-12-02 新鲜检索）
- **法甲 MD12**：9 场比分全如所印（Brest–Paris FC 1-0、Angers–Lens 2-5、Le Havre–Strasbourg 1-3、Le Mans–Lille 2-1、Nice–Troyes 4-1、PSG–Lorient 2-0、Auxerre–Marseille 0-2、Toulouse–Rennes 3-2、Lyon–Monaco 1-3）；共 33 球；积分 PSG 29 / Paris FC 23 / Marseille 21 / Brest 21；Sima 单场 5 球、Wahi 三球。（universdusport / pari-ligue1 / 多源，2026-12-02 新鲜检索）
- **其余事实（沿用 round 2 已验结论，本轮重读正文未见与之抵触的新表述）**：Fête des Lumières（12-05–08，27 件作品，14 国，免费，19h–23h、周日 18h–22h）；Miss France 2027（12-12 周六，Futuroscope，31 名候选人，第 97 届；Foucault 第 32 年主持；Mandy Goudal 38 岁、两孩、史上最年长；Marie Villez 文化测试 16.5/20；主题 "Les Miss et la mode"）；参议院 3% 平台/AI 税（2026-11-26，修正案 I-3054 rect. bis，Cédric Vial，逆政府意愿，尚未成法；庄严投票 2026-12-09）；女子手球欧锦赛（2026-12-03–20，法国 E 组卡托维兹；热身 34-34 平德国，2026-11-28）；电影 2026-12-09（Jeunet《Changer l'eau des fleurs》2h12、Honoré《Mariage au goût d'orange》）；Astérix《Le Royaume de Nubie》（2026-12-02 上映，2026-11-22 预映 80,000+ 人次）；Téléthon（第 40 届，2026-12-04–05，Patrick Fiori 任教父，Gabin 任大使，36 37）；民调（Ifop 2026-11-13–16、Elabe 2026-11-12–13；总统首轮 2027-04-18 周日）；欧国联抽签（2026-11-20 周五，尼翁，法国–西班牙）；natalophobie 研究；斯特拉斯堡圣诞市场（2026-11-27–12-24，每日 11h30–21h）；罢工/交通（CGT 预告 2026-10-08–12-15；12-18 罢工须最迟 12-12 周六前提交预告；寒假 12-19 周六至 2027-01-04 周一）；人物生卒（Bruegel 1525–1569、Méliès 1861–1938、Chéret 1836–1932、Atget 1857–1927）。

## 六、韩语讲解层：通读 `expl.py` 310 键，仅 §一 1 处错置

- D1/D2/L1 仍在位：`법안은 혼합위원회로 넘어갑니다.`（P6 参议院引言框）、`퓌튀스코프에 가기`（P8 答案 72，行尾 "퓌"、次行 "튀스코프에 가기"——正常音节块断行，字全）、`네 개의 부정사`（P7 Q99 注记）；旧串「국회로 돌아갑니다」/「수요일에 영화관에 가기」/「네 가지 시제」五层均为 0。
- `.text.md` 中全部 529 个韩文连续串（≥2 字）在印刷 PDF 文字层中逐一核对，全部在位（空白剔除比对）；150 个答案键全部在位；P7 八句金句逐字在位；P8 31 条题干（109–150）逐项在位；20 条带标注题干（11–18、26–30、35–37、105–108）去标注后逐项在位。
- Q58 簇仍在位：`victoire contre Lille` / `Lille a perdu contre ___` / `르망이 릴을 2-1로 이겼다` 源码/print/web/`.text.md` 各 1（韩语串 SVG 层计 0 系 tspan 按音节块拆分口径）；旧串 `victoire à Marseille` 等五层全 0。
- `n_photo2` 之外无其他错置：`n_vf5` 与 `n_mcq_b7` 的 Jeunet 注记归属正确；`n_mcq_b3` / `n_chart5`「혼합위원회는 11월 26일 목요일 결렬」、Q117/Q119 答案注记均正确。
- 「une bougie — 작은 불꽃」「une couronne — 우승 상품」沿用 round 2 裁定：忠实翻译核心释义（「une petite flamme」「le prix」），不计缺陷。另见 §九观察第 4 条（`g3` 与词表对 `la couronne` 的两种韩语写法）。

## 七、8 张卡片逐版目视：全部干净

P1（徽章、页脚「제 1 면 / 총 8 면」、橄榄球照片说明、Q7–10）、P2（DIRE LA DATE 表、练习 11–25、Bruegel 图）、P3（Méliès 图、词表、Q26–43）、P4（LE DÉBAT「sa victoire contre Lille」、Q58「Lille a perdu contre ___」、积分表「Le Mans – Lille 2-1」/「Auxerre – Marseille 0-2」）、P5（Star Academy、Q63「B. par les élèves」、Chéret 图、Q62–78）、P6（D1 修复句、预算日历、练习 79–96）、P7（Q99 注记、Littré 图注、读者来信框、VOL.8 预告）、P8（练习 109–150、H 写作、MODÈLE、RÉPONSES 全区、Q117「C. jeudi 26」+ Q119、答案区 `117. B` / `119. C` / `63. B` 裸键、Atget 图注）——均无溢出、重叠、页脚侵入、韩文缺字（豆腐块）。ABSTRACT.txt 一行韩文、无 ASCII 引号、事实正确。

## 八、已知项（不计新问题）

本版无独立的 proofread round 3 报告（KIT/ledger 中的「round 3」指 fanout 渲染轮次、锁重试，非校对轮次）；以下按 round 2 §七 + core-fr round 4 §三的已知项逐项复核，均仍在位：

1. **Q117C 已修复，不再是已知项**：见 §二，五层全对。
2. **B4（12 月 12 日场景文本）**：P7 读者园地示例与 P8 写作范文以 passé composé 叙述 « Mon samedi 12 décembre »，均已明确标注为编辑部示例/范文（「Exemple de la rédaction (ce texte n'est pas une lettre de lecteur)」），且未写任何赛果（无比分、无冠军名），为已接受项，不阻定稿。
3. **TO-FILL 原样保留**：仅 2 处，均在 `.py` 源码注释（content12.py:5、expl.py:6，VOL.8 占位注记）；SVG/印刷/网页/.text.md 中为 0。
4. **Q58 以 2026-12-01 14:22 协调员裁决为准**：三处 + 赛果表五层一致（§六）；J12 赛果本轮外网新鲜证实（§五）。
5. **Q99「quatre infinitifs」注记不进 PRINT_NOTES 是设计**：`p8.py extract` 印出注记 121/150，99 ∉、98 ∉、58 ∈、72 ∈，与 W49 设计同一集合；P8 只印裸键 `99. choisir`。注记内容已在 P7 语法点全文印出（`quatre verbes à l'infinitif — gagner, voter, s'illuminer, choisir`）。

## 九、观察项（非阻塞，不影响定稿结论之外的判定）

1. **圣诞礼物预算 471.60 €（P5，core 冻结文本 content12.py:171）**：沿用 round 2 观察——该数字确有公开流传出处，但各页年份口径不一，且为趋势聚合页、非具名调查；正文以 "environ" 缓和、无出处标注，属次要旁述；fan-out 无权改动核心冻结文本。建议核心组下次复用前重核出处与年份。
2. **50 天期限到期日**：本轮新鲜检索多源（AFP、Public Sénat、LCP）一致称 2026-11-26 午夜到期；正文从此说，正确。round 2 提到的一源「11-27」之说未再出现。
3. **民调误差范围**：通用教学表述，round 1 已裁定可接受（Elabe 误差 1.1–3.1 已确认，正文「1,5 à 3,1」成立）。
4. **`la couronne` 的两种韩语写法（讲解层内部不一致，round 1 通读时未单列）**：`g3` 解说框作「우승자의 왕관」（优胜者的王冠），词表 `mots_fetes` 作「우승 상품」（优胜奖品）；核心同一词两处释义分别为「le prix de la gagnante」与「le prix」，韩语两处各取一义，均可解，未造成事实错误，亦未被 round 1/2 列为问题。本轮仅作记录，不列入问题清单；如下次统稿可由讲解层统一为一义。
5. **Q22–25 配对词「se rétracter」「la pluie verglaçante」只出现在练习本身**：核心级设计，定义本身正确，沿用 round 1 观察。

## 十、机械门禁（全部独立重跑，日志见 scratch-fr-ko-round4/gates-round4.log，JSON gates-round4.json）

| 门禁 | 结果 |
|---|---|
| freeze diff vs core-fr SVG | rc=0；新增 CJK 2,866（韩语讲解层，与 round 2 / Q117 同步态相同）；新增拉丁串 266（韩语注记内法语词头、冻结 P8 答案键、练习词库、版式件） |
| freeze baseline | **8/8**（重建后各页字节一致；核心 SVG 未动，核心完整性 OK） |
| p8 extract | 注记集 **121/150**（解析：joined）；63 ∉ 注记集（§一），30 ∈、123 ∈ |
| p8 compare vs core P8 | **CLEAN**；missing=[]，extra_count=0，keydiff=[150] 仅（Q150 自由写作，工具文档注明为信息项） |
| occlusion_audit.py | 自检 OK（6 类植入全部触发、干净对照静默）；**0 flags** |
| 印刷/网页文字层 | 逐页一致；pdftotext 各 51,484 B，字节相等；`-layout` 各 105,919 B，字节相等 |
| P8 最小字号 | **11.25 pt**（答案区与全页最小值），达 SOP §1.1 目标 |
| TO-FILL | 0/0/0/0（SVG/印刷/网页/.text.md）；VOL.8 在 SVG 中 16 处（与 KIT 一致） |
| boxtitle_check.py | 48 标题 / 567 正文行，**0 DEFECT / 0 OBSERVE / 0 marginal** |
| spill_sweep.py | 33 框 / 152 候选，**0 SPILL**（152 OBSERVE 均为工具判定的非溢出） |
| .text.md vs PDF 文字层 | 529 韩文串全部在位；150 答案键全部在位；P8 题干 31 条、带标注题干 20 条去标注后全部在位（初查表观缺失均为标注/换行拆分，已逐项排除） |
| Q58/D1/D2/L1/Q117 | 全部在位，旧串五层全 0（§二、§六） |

## 十一、未核项

无。本轮全部核查均在只读门禁与渲染成品上完成，未遇须渲染才能跑的门禁；未取渲染锁。

## 十二、结论与修复指向

**未定稿：1 个问题。** 除 §一之外，本轮全量校对零问题：Q117 同步五层全对；150 题重推 150/150 与 P8 一致；日期、事实（2026-12-02 多源新鲜核实）、韩语层（除 §一外）、8 张卡面、机械门禁全部通过；round 2 / core round 4 已知项全部仍在位。

**修复指向（协调员另派，本轮不修）**：`production/2026-w50/2026-w50-fr-ko/expl.py:261`，`n_photo2` 由「죄네 감독의 영화 « Changer l'eau des fleurs »」改为核心注记「Les élèves ont voté」的韩语翻译「학생들이 투표했다」（或协调员定稿的同义表述）。修后重验：`p8.py extract`（仍 121/150、键不变）+ `p8.py compare`（仍 CLEAN）+ `freeze.py diff`（仍新增 CJK 2866、拉丁串 266）；渲染产物预期逐字节不变，三产物 SHA 应与 §零核实值相同——若 SHA 有变，须另查原因。修完重验通过后，本版可定稿。
