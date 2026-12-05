# 2026-w50-fr-ko 第 5 轮独立校对报告

**结论：定稿（FINAL）——本轮全量校对零问题**

- 版：2026-w50-fr-ko（法语目标 × 韩语读者，VOL.7，刊期 2026-12-07–2026-12-13）
- 校对：round 5 独立全量校对（SOP §8），2026-12-05 02:28–约 03:30 EST（07:28–约 08:30 UTC）
- 校对对象：fix5 同步后新产物（SYNC-LOG §九；round4 唯一问题 `n_photo2` 已修并重渲染，见 §一）。
- 方法：怀疑视角独立重推——150 题逐题从正文重推（不抄 P8 答案），与 `p8.py extract` 机械提取键逐一比对；全部日期 `TZ=Europe/Paris date -d` 核实；核心事实以 2026-12-05 当日公开来源多源新鲜核实；`expl.py` 310 键通读；`.text.md` 全文逐行精读；8 张卡片逐版目视；机械门禁全部独立重跑（脚本与日志见 `hidden_files/w50/scratch-fr-ko-round5/`）。
- 红线遵守：未改任何版文件（本报告除外）、未 commit、未 push、未跑 `lint --write`、未取渲染锁、未直接 import 本版 `content*.py`、未写 `/tmp`。
- 缺口说明：盘上无 `proofread-round3.md`（仅 round1/2/4 在盘），此缺口已在 SYNC-LOG §九与 KIT §十四注明；本轮即 round5，未补写 round3。

## 零、产物核对（先于校对，与任务简报逐项一致）

| 产物 | 实测 | 简报 |
|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-fr-ko.pdf` | 13,391,621 B，8 页，SHA-256 `5f30ad9cecbb9ad846b71c555d49fedc5e724c31d8e4f557ee1e8e3c712d63f3` | 一致 |
| 网页 PDF `La-Lucerna-VOL7-fr-ko-web.pdf` | 1,438,300 B，8 页（< 7 MB），SHA-256 `59ae5a636b3963ae335a062fe1e6db2c0763c45d5a644fe979609a62bed7b462` | 一致 |
| `.text.md` `2026-w50-fr-ko.text.md` | 51,174 B，SHA-256 `736abc8805fc6318caad76a24486c9487acef210c9282da042ec3f4017167ae8` | 一致 |

SVG 8 枚 SHA（`freeze baseline` 实测）：p1 `673e641d…`、p2 `7cd4c2b718fb11fb`、p3 `028600eb…`、p4 `32e860ff…`、p5 `81926183…`、p6 `89484c44…`、p7 `a79dda72…`、p8 `937f5462…`；仅 p8 与 Q63 fix 态不同（fix5 两句落点），其余 7 枚与同步前逐字节相同。

## 一、round4 唯一问题已修复并验证

- `expl.py:261` `n_photo2` 现为「학생들이 투표했다」（正确，核心注记「Les élèves ont voté」的韩语翻译）；旧错置值「죄네 감독의 영화 « Changer l'eau des fleurs »」全卷只剩 2 处——`n_vf5`（:232，Q30）与 `n_mcq_b7`（:313，Q123），两处 Jeunet 注记归属均正确。
- Q63 不在 P8 印刷注记集内（121/150，见 §九），P8 只印裸键 `63. B`；`.text.md` 答案 63 亦为裸键。源码修复无任何读者面变化，符合 round4 修后预期（渲染产物逐字节不变之外的 fix5 变化见 §二）。

## 二、fix5（T1/T2）五层核验：全对

空白归一化后重计（`verify_fix5.py` 原始整串计数报的 8 项 FAIL 均为提取伪影：行末断行 + 栏间交错 + SVG 节点拼接丢空格，见下注；归一化 + 片段核对后全过）。核验脚本 `verify_round5.py` / `verify_round5b.py` / `verify_round5c.py`，日志 `verify-round5.log`。

| 检查 | 源码 | SVG | print 文字层 | web 文字层 | `.text.md` |
|---|---|---|---|---|---|
| T1 新 `achètent des lumignons au marché de Noël` | 1 | 1 | 1* | 1* | 1 |
| T1 旧 `donnent au Téléthon` | 0 | 0 | 0 | 0 | 0 |
| T2 新 `on présentait les candidates de Miss France et les équipes du derby` | 1 | 1 | 1 | 1 | 1 |
| T2 旧 `J'ai donné au 36 37` / `vendaient des gâteaux` | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| `36 37`（仅正确日期句，P2 两处） | 0† | 2 | 2* | 2* | 2 |
| Q125–129 键 | A / B / A / A / A（`.text.md` 附录与 P8 答案区一致；P8 卡面目视亦见） | | | | |

\* print/web 整串计 0（或原始计数 1）系提取伪影，非缺失，已逐项以片段 + 行定位排除：T1 在 P8 原始提取中为 `achètent des`（行）与 `lumignons au marché de Noël.`（行）两片段，顺序正确；`36 37` 在 P2 一处完整（`on appelle le 36 37`），另一处断为 `le 36` / `37.` 两行（LA SEMAINE EN CHIFFRES 框内正常断行）；F7/F8 同理（§六）。P8 卡面目视：T1 新句与 T2 新句（MODÈLE 范文晨句）均完整无溢出。
† 源码层 `36 37` 计 0：`content8.py` 内无该串（Téléthon 36 37 句在 `content12.py` P2）；`36 37` 全源码层计 2（P2 两处），与 print/web/`.text.md` 一致。
- 范文词数：fix5 后 MODÈLE《Mon samedi 12 décembre》96 词（空白符切分实测；fix5 前 97 词，T2 晨句由 20 词减为 18 词），仍在 80–100 词要求内。

## 三、150 题独立重推：150/150 与 P8 答案一致

从各篇正文独立重推（不抄 P8），再与 `p8.py extract` 机械提取的 150 个键逐一比对，**全部一致**；Q150 为开放自由写作，无固定答案。比对脚本见 `verify_round5.py`：149/149 直接一致（Q131–139 的 P8 提取值为完整句，内含重推的填空词：`venais` / `a goûté` / `Selon moi` / `vote` / `déjà` / `plus vite` / `depuis` / `allons préparer` / `encore`，逐项核对无误）。

抽查重推要点：Q1 40、Q5 201、Q6 33（9 场比分之和 1+7+4+3+5+2+2+5+4=33）、Q10 B（13e journée 4–6 déc.）、Q19 B 1 501,94 €、Q21 C（110→3 600 ≈ +3 200 %；350→12 300 ≈ +3 400 %）、Q24 c、Q40 2 h 12、Q58 Le Mans（与 J12 赛果表一致）、Q63 B（学生 4–2 投票淘汰 Ydriss）、Q66 C（11 décembre 是周五）、Q72 aller、Q94 "va" 是词库唯一可填词、Q99 choisir（四不定式）、Q102 vote（subjonctif）、Q103 échouait（si + imparfait）、Q109 lundi、Q113 propose（cinéma 单数）、Q114 aimé（avoir，无性数配合）、Q117 B dimanche 29、Q119 C jeudi 26、Q120 B irais（si + imparfait → conditionnel）、Q125–129 A/B/A/A/A（T1 新句：下午看灯 → B「voir les lumières」）、Q130 va revenir、Q131 venais、Q135–139 改写题（déjà / plus vite / depuis / futur proche / encore）逐题核对、Q145–149 对话（quelle heure / 21 h 10 / un téléphone / devant la / prime）。

- 词库双射：5 组 « Complétez avec »（P3 Q31–34 {27, 19, 9, 12}、P4 Q56–61 {29, Lens, Le Mans, Paris FC, 14e, Katowice}、P5 Q67–72 {samedi, comédie musicale, Soprano, 10, comparer, aller}、P6 Q92–96 {a échoué, ont adopté, va, peut, 18 avril 2027}）与配对题（Q22–25、Q49–52、Q73–76、Q85–88、Q140–144）逐组核对无误。
- 题量分布：P1 10（1–10）、P2 15（11–25）、P3 18（26–43）、P4 18（44–61）、P5 17（62–78）、P6 18（79–96）、P7 12（97–108）、P8 42（109–150），合计 150，编号连续无缺重；P8 RÉPONSES 区 1–150 号全部在场。

## 四、日期：全部核实正确

2026-10-08 至 2027-04-18 间文中全部日期–星期配对均以 `TZ=Europe/Paris date -d` 核实，无错：10-08 周四、10-23 周五、11-04 周三、11-18 周三、11-20 周五、11-22 周日、11-25 周三、11-26 周四、11-28 周六、11-29 周日、11-30 周一、12-01 周二、12-02 周三、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-17 周四、12-18 周五、12-19 周六、12-20 周日、12-24 周四、2027-01-02 周六、01-03 周日、01-04 周一、02-06 周六、04-18 周日。

## 五、事实：核心事实以 2026-12-05 公开来源多源新鲜核实，全部属实；其余沿用 round4 已验结论并重读正文无抵触

- **橄榄球决赛**（2026-12-05 新鲜检索，Reuters / AFP via Boursorama / AP / Orange）：法国 40-34 南非，Twickenham，2026-11-29 周日，首届 Nations Championship 冠军；Attissogbe 鸣哨后制胜达阵（终场后，法国末段 13 打 15，79 分钟时 33-34 落后）；四达阵对四达阵，罚踢 4 对 2；法国升世界第一。——与正文逐项一致。
- **SMIC**（2026-12-05 新鲜检索，service-public.gouv.fr 官方 + 多源）：2026-12-01 起 +1,6 %，净 1,501.94 €（+24.01 €/月），时薪毛 12.31→12.51 €，法令 2026-1082（11-25 颁布）；2026 年内累计 +5,3 %。——与正文逐项一致。
- **其余事实（沿用 round4 的 2026-12-02 多源新鲜核实结论，本轮重读正文未见与之抵触的新表述）**：Star Academy S14（11-28 面对面 prime：Ydriss 淘汰，学员 4–2 挺 Brieuc，Mélina 公众救回，Leeloo 老师救回，Cameron 凭 « Couleur menthe à l'eau » 胜 Félix 获豁免并开场 12-05 prime；剩 10 人；12-05 音乐剧 prime 21h10）；CMP/预算（7+7 混合委员会 2026-11-26 周四上午失败、无共同文本；50 天期限 11-26 午夜到期；文本回国民议会新读自 12-07；参议院 Sécu 投票 11-18 通过 201–124；国家预算收入参议院 11-29 通过 194–119；截止 12-17 午夜，宪法第 47 条）；法甲 MD12（9 场比分全如所印，共 33 球；积分 PSG 29 / Paris FC 23 / Marseille 21 / Brest 21；Sima 单场 5 球、Wahi 三球）；Fête des Lumières（12-05–08，27 件作品，14 国，免费，19h–23h、周日 18h–22h）；Miss France 2027（12-12 周六，Futuroscope，31 名候选人，第 97 届；Foucault 第 32 年主持；Mandy Goudal 38 岁、两孩、史上最年长；Marie Villez 文化测试 16.5/20；主题 "Les Miss et la mode"）；参议院 3% 平台/AI 税（2026-11-26，修正案 I-3054 rect. bis，Cédric Vial，逆政府意愿，尚未成法；庄严投票 2026-12-09）；女子手球欧锦赛（2026-12-03–20，法国 E 组卡托维兹；热身 34-34 平德国，2026-11-28）；电影 2026-12-09（Jeunet《Changer l'eau des fleurs》2h12、Honoré《Mariage au goût d'orange》）；Astérix《Le Royaume de Nubie》（2026-12-02 上映，2026-11-22 预映 80,000+ 人次）；Téléthon（第 40 届，2026-12-04–05，Patrick Fiori 任教父，Gabin 任大使，36 37）；民调（Ifop 2026-11-13–16、Elabe 2026-11-12–13；总统首轮 2027-04-18 周日）；欧国联抽签（2026-11-20 周五，尼翁，法国–西班牙）；natalophobie 研究；斯特拉斯堡圣诞市场（2026-11-27–12-24，每日 11h30–21h）；罢工/交通（CGT 预告 2026-10-08–12-15；12-18 罢工须最迟 12-12 周六前提交预告；寒假 12-19 周六至 2027-01-04 周一）；人物生卒（Bruegel 1525–1569、Méliès 1861–1938、Chéret 1836–1932、Atget 1857–1927）。

## 六、韩语讲解层：通读 `expl.py` 310 键，零问题

- D1/D2/L1 仍在位：`법안은 혼합위원회로 넘어갑니다.`（P6 参议院引言框）、`퓌튀스코프에 가기`（P8 答案 72；print 文字层中「퓌」行末 + 「튀스코프에 가기」次行，正常音节块断行，字全）、`네 개의 부정사`（P7 Q99 注记；源码 2 处 = `gp3` + `n_gp3`，print 层 1 处——`n_gp3` 不进 PRINT_NOTES，属设计，见 §八第 5 条）；旧串「국회로 돌아갑니다」/「수요일에 영화관에 가기」/「네 가지 시제」五层均为 0。
- `.text.md` 中全部 529 个韩文连续串（≥2 字）在印刷 PDF 文字层中逐一核对（空白剔除比对），**全部在位**；web 版同样 529/529。150 个答案键全部在位；P7 八句金句逐字在位；P8 31 条题干（109–150）逐项在位；20 条带标注题干（11–18、26–30、35–37、105–108）去标注后逐项在位。
- Q58 簇仍在位：`victoire contre Lille` / `Lille a perdu contre ___` / `르망이 릴을 2-1로 이겼다` 源码/print/web/`.text.md` 各 1（韩语串 SVG 层计 0 系 tspan 按音节块拆分口径）；旧串 `victoire à Marseille` 等五层全 0。
- F7/F8 仍在位：F7 `annulée par le Sénat` / `défendue par les députés` 源码/SVG/`.text.md` 各 1，print/web 层整串计 0 系行末断行（P6 原始提取第 55 行 `…annulée par le Sénat, défendue` + 第 59 行 `par les députés.`），片段各 1 且顺序正确；F8 `340 euros, selon le baromètre Cofidis / CSA de novembre 2026` 同理（P2 `340 euros, selon le` + `baromètre Cofidis / CSA de novembre` 两片段各 1）；旧串 `rétablie par le Sénat` / `refusée par les députés` / `471,60` 五层全 0。
- `n_photo2` 之外无其他错置：`n_vf5` 与 `n_mcq_b7` 的 Jeunet 注记归属正确；`n_mcq_b3` / `n_chart5`「혼합위원회는 11월 26일 목요일 결렬」、Q117/Q119 答案注记均正确。
- 「une bougie — 작은 불꽃」「une couronne — 우승 상품」沿用 round4 裁定：忠实翻译核心释义（「une petite flamme」「le prix」），不计缺陷。另见 §九观察第 2 条（`g3` 与词表对 `la couronne` 的两种韩语写法）。
- 未用键（观察，非问题）：`bridge_trains`（「참인가 거짓인가? 파업 예고는 파업이 아닙니다.」）在 `expl.py` 与核心版 `expl.py` 中均有定义，但无任何 `content*.py` 引用——核心与 fan-out 共有的死键，不影响任何一层印刷品。

## 七、8 张卡片逐版目视：全部干净

P1（徽章、页脚「제 1 면 / 총 8 면」、橄榄球照片说明、Q7–10）、P2（F8 新句「340 euros, selon le baromètre Cofidis / CSA de novembre 2026」完整、DIRE LA DATE 表、练习 11–25、Bruegel 图；LA SEMAINE EN CHIFFRES 框内「le 36 / 37.」为正常断行）、P3（Méliès 图、词表、Q26–43）、P4（LE DÉBAT「sa victoire contre Lille」、Q58「Lille a perdu contre ___」、积分表「Le Mans – Lille 2-1」/「Auxerre – Marseille 0-2」）、P5（Star Academy、Q63「B. par les élèves」、Chéret 图、Q62–78）、P6（F7 新句「annulée par le Sénat, défendue par les députés」完整、预算日历、练习 79–96）、P7（Q99 注记、Littré 图注、读者来信框、VOL.8 预告）、P8（T1 新句「achètent des lumignons au marché de Noël」与 T2 新句「on présentait les candidates de Miss France et les équipes du derby」完整无溢出、练习 109–150、H 写作、MODÈLE、RÉPONSES 全区、Q117「C. jeudi 26」+ Q119、答案区 `117. B` / `119. C` / `63. B` 裸键、Q125–129 键 A/B/A/A/A、Atget 图注）——均无溢出、重叠、页脚侵入、韩文缺字（豆腐块）。ABSTRACT.txt 一行韩文、无 ASCII 引号、事实正确。

## 八、已知项（不计新问题）

1. **Q117C 已修复，不再是已知项**：见 §二，五层全对。
2. **round4 唯一问题已修复**：见 §一，`n_photo2` 已改为「학생들이 투표했다」。
3. **B4（12 月 12 日场景文本）**：P7 读者园地示例与 P8 写作范文以 passé composé 叙述 « Mon samedi 12 décembre »，均已明确标注为编辑部示例/范文（「Exemple de la rédaction (ce texte n'est pas une lettre de lecteur)」），且未写任何赛果（无比分、无冠军名），为已接受项，不阻定稿。
4. **TO-FILL 原样保留**：仅 2 处，均在 `.py` 源码注释（content12.py:5、expl.py:6，VOL.8 占位注记）；SVG/印刷/网页/.text.md 中为 0。
5. **Q58 以 2026-12-01 14:22 协调员裁决为准**：三处 + 赛果表五层一致（§六）；J12 赛果本轮外网新鲜证实（§五）。
6. **Q99「quatre infinitifs」注记不进 PRINT_NOTES 是设计**：`p8.py extract` 印出注记 121/150，99 ∉、98 ∉、58 ∈、72 ∈，与 W49 设计同一集合；P8 只印裸键 `99. choisir`。注记内容已在 P7 语法点全文印出（`quatre verbes à l'infinitif — gagner, voter, s'illuminer, choisir`）。
7. **probe_cjk「三」「色」「蛾」3 hits 为已知假报**：飞蛾品牌字，KIT §六已裁定；本轮重测 SVG 内 CJK 字符恰为「三」「色」「蛾」各 1 处，核心版 P1 SVG 同样含 1 处，非韩语讲解层漏入汉字。

## 九、观察项（非阻塞，不影响定稿结论）

1. **圣诞礼物预算 340 €（P2，F8 新句）**：F8 已由核心 fix4 改为「340 euros, selon le baromètre Cofidis / CSA de novembre 2026」，出处明确（Cofidis / CSA 2026 年 11 月晴雨表），本轮沿用 round4 观察——旧数 471.60 € 的年份口径问题已随改动消除。
2. **`la couronne` 的两种韩语写法（讲解层内部不一致，沿用 round4 观察）**：`g3` 解说框作「우승자의 왕관」（优胜者的王冠），词表 `mots_fetes` 作「우승 상품」（优胜奖品）；核心同一词两处释义分别为「le prix de la gagnante」与「le prix」，韩语两处各取一义，均可解，未造成事实错误。本轮仅作记录，不列入问题清单；如下次统稿可由讲解层统一为一义。
3. **民调误差范围**：通用教学表述，round1 已裁定可接受（Elabe 误差 1.1–3.1 已确认，正文「1,5 à 3,1」成立）。
4. **Q22–25 配对词「se rétracter」「la pluie verglaçante」只出现在练习本身**：核心级设计，定义本身正确，沿用 round1 观察。
5. **`bridge_trains` 死键**：见 §六末段，核心与 fan-out 共有，未印出；如下次清理核心 `expl.py` 可一并去掉。

## 十、机械门禁（全部独立重跑，日志见 scratch-fr-ko-round5/gates-round5.log，JSON gates-round5.json）

| 门禁 | 结果 |
|---|---|
| freeze diff vs core-fr SVG | rc=0；新增 CJK 2,866（韩语讲解层，与 round4 / fix5 同步态相同）；新增拉丁串 266（与 fix4 值一致，Q63 轮的 277 已回落） |
| freeze baseline | **8/8**（重建后各页字节一致；核心 SVG 未动，核心完整性 OK） |
| p8 extract | 注记集 **121/150**（解析：joined）；63 ∉ 注记集，30 ∈、123 ∈ |
| p8 compare vs core P8 | **CLEAN**；missing=[]，extra_count=0，keydiff=[150] 仅（Q150 自由写作，工具文档注明为信息项） |
| occlusion_audit.py | 自检 OK（6 类植入全部触发、干净对照静默）；**0 flags** |
| 印刷/网页文字层 | 逐页一致；pdftotext 各 51,542 B，字节相等；`-layout` 各 106,063 B，字节相等 |
| P8 最小字号 | **11.25 pt**（答案区与全页最小值），达 SOP §1.1 目标 |
| TO-FILL | 0/0/0/0（SVG/印刷/网页/.text.md）；VOL.8 在 SVG 中 16 处（与 KIT 一致） |
| boxtitle_check.py | 48 标题 / 567 正文行，**0 DEFECT / 0 OBSERVE / 0 marginal** |
| spill_sweep.py | 33 框 / 153 候选，**0 SPILL**（153 OBSERVE 均为工具判定的非溢出） |
| probe_cjk | 「三」「色」「蛾」各 1 处，已知假报（§八第 7 条） |
| .text.md vs PDF 文字层 | 529 韩文串全部在位（空白剔除比对，print/web 各 529/529）；150 答案键全部在位；P8 题干 31 条、带标注题干 20 条去标注后全部在位 |
| fix5 / Q117 / F7 / F8 / Q58 / D1 / D2 / L1 | 全部在位，旧串五层全 0（§二、§六；整串计 0 处均为行末断行/栏间交错/节点拼接提取伪影，片段已逐项排除） |
| 范文词数 | MODÈLE 96 词，在 80–100 词要求内 |

## 十一、未核项

无。本轮全部核查均在只读门禁与渲染成品上完成，未遇须渲染才能跑的门禁；未取渲染锁。

## 十二、结论

**定稿（FINAL）：本轮全量校对零问题。** round4 唯一问题（`n_photo2` 错置）已修复并验证；fix5 T1/T2 五层全对；150 题重推 150/150 与 P8 一致；日期、事实（核心事实 2026-12-05 多源新鲜核实）、韩语层、8 张卡面、机械门禁全部通过；round2 / round4 已知项全部仍在位。本版可交付。
