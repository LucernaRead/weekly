# 2026-w50-fr-ko 第 2 轮独立校对报告

**结论：定稿（0 个新问题）**

- 版：2026-w50-fr-ko（法语目标 × 韩语读者，VOL.7，刊期 2026-12-07–2026-12-13）
- 校对：round 2 独立全量校对（SOP §8），2026-12-01 17:41–23:00（多伦多时间）
- 校对产物（SHA-256 已逐个核实，与任务简报一致）：
  - 印刷 PDF `La-Lucerna-VOL7-fr-ko.pdf`：13,391,644 B，8 页，`a39fa7f8e238943146bd7fe16e05cefffcae6b9aba18dd21d02bd550a559579e`
  - 网页 PDF `La-Lucerna-VOL7-fr-ko-web.pdf`：1,438,337 B，8 页，`36beaede3e81ddf8af41e2bebf6c187efd08697bf1ff669e9efff12e26867b7b`
  - `.text.md`：51,123 B，150 题，`721e67fc19ab8c732ad72eefdccc2ea8ed1b92acaca159391bc2776392e7b848`
- 方法：怀疑视角独立重推——150 题逐题从正文重推（不抄 P8 答案）；全部日期 `TZ=Europe/Paris date -d` 核实；事实逐项以 2026-12-01 当日公开来源新鲜核实；8 张卡片逐版目视；`.text.md` 与 PDF 文字层逐项对照；机械门禁全部独立重跑（脚本与日志见 `hidden_files/w50/scratch-fr-ko-round2/`）。
- 红线遵守：未改任何版文件（本报告除外）、未 commit、未 push、未跑 `lint --write`、未取渲染锁、未直接 import 本版 `content*.py`。

## 一、Round 1 P0（Q58 簇）已闭合

Round 1 唯一问题：题干/辩论框/P8 注记称 Marseille 负于 Le Mans，与同页 MD12 积分表（Le Mans–Lille 2-1，Auxerre–Marseille 0-2）矛盾。14:22 裁决定为 Lille。同步后三处在位一致，已在四层逐一核实：

| 位置 | 新写法 | 源码 | SVG | 印刷 | 网页 | .text.md |
|---|---|---|---|---|---|---|
| content34.py:161 辩论框 | "sa victoire contre Lille" | 1 | 1 | 1 | 1 | 1 |
| content34.py:193 Q58 题干 | "Lille a perdu contre ___, le promu." | 1 | 1 | 1 | 1 | 1 |
| expl.py:256 P8 注记 | "르망이 릴을 2-1로 이겼다" | 1 | 0* | 1 | 1 | 1 |

\* SVG 计 0 系韩语 tspan 按音节块拆分所致（见 §五），P8 答案区目视确认完整印出 "58. Le Mans (르망이 릴을 2-1로 이겼다)"。

旧 Marseille 写法（"contre Marseille"、"Marseille a perdu"、"르망이 마르세유를"）在源码/SVG/印刷/网页/.text.md 五层均为 0。答案键仍为 Le Mans，词库与积分表未动。

## 二、150 题独立重推：150/150 与 P8 答案一致

从各篇正文独立重推（不抄 P8），全部 150 题答案与 P8 一致；Q150 为开放自由写作，无固定答案。抽查重推要点：

- Q94 "va" 是词库中唯一可填词；Q147 "un téléphone"、Q148 "devant la"、Q149 "prime" 均与 P5 对话语境一致。
- Q58 答案 Le Mans（见 §一）。
- Q117C 已知项见 §七（不计新问题）。

## 三、日期：全部核实正确

2026-10-08 至 2027-04-18 间文中全部日期–星期配对均以 `date -d` 核实，无错。抽样：2026-11-26 周四（CMP 失败）、2026-11-29 周日（橄榄球决赛/预算表决）、2026-12-05 周六（Fête des Lumières 开幕/Star Academy 音乐剧 prime）、2026-12-09 周三（电影上映/参议院投票）、2026-12-12 周六（Miss France 2027/德比）、2026-12-17 周四（预算截止）、2026-12-18 周五（罢工日/半决赛）、2026-12-20 周日（手球决赛）、2027-02-06 周六（法–威六国赛揭幕）、2027-04-18 周日（总统大选首轮）。

## 四、事实：逐项以 2026-12-01 公开来源新鲜核实，全部属实

- **橄榄球决赛**：法国 40-34 南非，Twickenham，2026-11-29；Attissogbe 终场哨后制胜达阵；法国升世界第一。
- **SMIC**：2026-12-01 起 +1.6%，净 1,501.94 €（+24.01 €/月），时薪 12.31→12.51 €，法令 2026-1082；2026 年内累计 +5.3%。
- **法甲 MD12**：9 场比分、33 球、Sima 单场 5 球、积分 PSG 29 / Paris FC 23 / Marseille 21 / Brest 21，全部与多源一致。
- **Fête des Lumières**：2026-12-05–08，27 件作品，14 国，免费，19h–23h（周日 18h–22h）。
- **Miss France 2027**：2026-12-12 周六，Futuroscope，31 名候选人，第 97 届；Foucault 第 32 年主持、Baumann 第 16 年；Mandy Goudal 38 岁、两孩、史上最年长；Marie Villez 文化测试 16.5/20；主题 "Les Miss et la mode"；Sophie Thalmann 任教母。
- **Star Academy S14**：自 2026-10-10，Vianney 任教父、Mosimann 任主任、Nikos 主持、校歌 Céline Dion "Dans un autre monde"；11-28 面对面 prime：Ydriss 淘汰，学员 4–2 挺 Brieuc，Mélina 公众救回，Leeloo 老师救回，Cameron 凭 "Couleur menthe à l'eau" 胜 Félix 获豁免；剩 10 人；12-05 音乐剧 prime（Soprano、Angèle 嘉宾）；12-11 周五巡演 prime。
- **参议院 3% 平台/AI 税**：2026-11-26，修正案 I-3054 rect. bis，Cédric Vial，逆政府意愿，尚未成法；庄严投票 2026-12-09。
- **女子手球欧锦赛**：2026-12-03–20，法国 E 组卡托维兹（波兰 12-05 18h、法罗 12-07 20h30、乌克兰 12-09 20h30）；主轮 11/13/15/16 日，半决赛 12-18，决赛 12-20；热身 34-34 平德国（2026-11-28，Neu-Ulm）；小组赛仅 beIN。
- **电影 2026-12-09**：Jeunet《Changer l'eau des fleurs》2h12、Honoré《Mariage au goût d'orange》、Wildwood、《Le Chat chapeauté》法语配音 Ahmed Sylla、《Everybody Digs Bill Evans》。
- **Astérix《Le Royaume de Nubie》**：2026-12-02 上映，2026-11-22 预映 80,000+ 人次（AFP）。
- **Téléthon**：第 40 届，2026-12-04–05，Patrick Fiori 任教父，Gabin 任大使，36 37。
- **预算/CMP**：社保预算收入众议院 2026-10-23 否决（115–1）；参议院 2026-11-18 通过（201–124，15 弃权）；CMP 2026-11-26 失败（7+7，无共同文本）；新读自 2026-12-07；国家预算收入参议院 2026-11-29 通过（194–119）；众议院 2026-11-04 否决预算收入（458–0）；参议院庄严投票 2026-12-09 16h30 后；截止 2026-12-17 午夜（宪法第 47 条，可颁布法令，49.3 未排除）。
- **民调**：Ifop 2026-11-13–16（11-18 公布，Le Pen 各假设 32–35%，Mélenchon 17–19.5%）、Elabe 2026-11-12–13（11-14 公布）；总统首轮 2027-04-18 周日。
- **欧国联抽签**：2026-11-20 周五，尼翁，法国–西班牙，法国为种子队、次回合主场（2027 年 3 月下旬）。
- **natalophobie 研究**（phobies.fr，2026-11-19）：2025 年 12 月 +3,200%（3,600 对 110/月）；67 个孤独相关表述 350→约 12,300（+3,400%）；11 月 +340%。
- **斯特拉斯堡圣诞市场**：2026-11-27–12-24，每日 11h30–21h。
- **罢工/交通**：CGT-Cheminots 预告 2026-10-08–12-15；12-01 全国动员日、SNCF 无全国预告；圣诞车票自 9 月 30 日开售；12-18 罢工须最迟 12-12 周六前提交预告（五日规则）；寒假 12-19 周六至 2027-01-04 周一。
- **法甲 MD14 赛程**：按印刷一致（11 日 Auxerre–Toulouse、12 日 PSG–Paris FC 17h15 与 Nice–Lens、13 日 Lyon–Marseille 20h45）。
- **人物生卒**：Bruegel（1525–1569）、Méliès（1861–1938）、Chéret（1836–1932）、Atget（1857–1927）。

判断说明（均不计问题，见 §八）：
- 50 天期限：bulletindescommunes 一源称 2026-11-27 午夜到期，nosparlementaires/Public Sénat 称 2026-11-26；正文从后者。
- 民调 "marge d'erreur de 1,5 à 3,1 points" 为通用教学表述（round 1 已裁定可接受），非单指某一家民调。

## 五、韩语讲解层：目视核实，无缺字

- `.text.md` 中全部 529 个韩文连续串（≥2 字）在印刷 PDF 文字层中逐一核对，全部在位（空白剔除比对）；150 个答案键全部在位；P7 八句金句逐字在位。
- 同步修复三处韩文目视确认：D1 "법안은 혼합위원회로 넘어갑니다。"（P6 记者句型框）、D2 "퓌튀스코프에 가기"（P8 答案 72，行尾 "퓌"、次行 "튀스코프에 가기)"——正常音节块断行，字全）、L1 "네 개의 부정사"（P7 Q99 注记）。
- 旧韩文（"국회로 돌아갑니다"、"수요일에 영화관에 가기"、"네 가지 시제"）五层均为 0。
- SVG 内韩语整串计 0 系 tspan 按音节块拆分（计数假象，非缺文）；已以渲染卡片目视 + 印刷/网页文字层核实，不以 SVG 计数为准。
- "une bougie — 작은 불꽃"、"une couronne — 우승 상품" 孤立看略松，但均忠实翻译冻结版 core-fr 释义（"une petite flamme"、"le prix"，core-fr expl.py:142–143），fan-out 不得改动核心释义——不计缺陷。

## 六、8 张卡片逐版目视：全部干净

P1（徽章、页脚 "제 1 면 / 총 8 면"、照片说明、Q7–10）、P2（DIRE LA DATE 框、练习 11–25）、P3（Méliès 图、词表、Q26–43）、P4（LE DÉBAT "sa victoire contre Lille"、Q58 "Lille a perdu contre ___"、积分表 "Le Mans – Lille 2-1" / "Auxerre – Marseille 0-2"）、P5（Star Academy、Fête des Lumières、Téléthon 各框）、P6（D1 修复句、预算日历、练习 79–96）、P7（Q99 注记、Littré 图注、读者来信框、VOL.8 预告）、P8（练习 109–150、H 写作、MODÈLE、RÉPONSES 全区、Atget 图注）——均无溢出、重叠、页脚侵入、韩文缺字（豆腐块）。

另核：范文 "Mon samedi 12 décembre" 97 词（要求 80–100）；ABSTRACT.txt 一行韩文、无 ASCII 引号、事实正确。

## 七、已知项（不计新问题）

1. **Q117C + B4**：fr 核心填数轮待项，结果未到，填数轮统一处理。Q117C：干扰项 C "mercredi 26" 星期有误（2026-11-26 是周四；答案 B "dimanche 29" 不受影响）。B4：12 月 12 日场景文本（P7 读者来信示例 + P8 模范文，过去时写尚未发生的 12 月 12 日）已接受为标注的编辑示例/范文，不给分。均按 core-fr `proofread-round4.md` §三.3–4。
2. **TO-FILL 原样保留**：仅 2 处，均在 `.py` 源码注释（content12.py:5、expl.py:6，VOL.8 占位注记）；SVG/印刷/网页/.text.md 中为 0。

## 八、观察项（非阻塞，不影响定稿）

1. **圣诞礼物预算 471.60 €（P5，core 冻结文本 content12.py:171）**：该数字确有公开流传出处（accio 趋势页："le budget moyen des ménages français pour les cadeaux de Noël s'élève à 471,60 €"），但各页年份口径不一（2024 或 2025），且为趋势聚合页、非具名调查；2026 年具名调查口径不同（Cofidis 礼物 340 €/总计 581 €；Ankorstore 总计 478 €）。正文以 "environ" 缓和、无出处标注，属次要旁述；fan-out 无权改动核心冻结文本。建议核心组下次复用前重核该数字出处与年份，不作本次定稿条件。
2. **50 天期限到期日**：一源称 11-27，多数源（nosparlementaires、Public Sénat）称 11-26；正文从后者，合理。
3. **民调误差范围**：通用教学表述，round 1 已裁定可接受。

## 九、机械门禁（全部独立重跑，日志见 scratch-fr-ko-round2/gates-round2.log）

| 门禁 | 结果 |
|---|---|
| freeze diff vs core-fr SVG | rc=0；新增 CJK 2,866（韩语讲解层；较 round 1 少 5 字，Q58 韩语注记 17→12 字所致）；新增拉丁串 266（韩语注记内法语词头、冻结 P8 答案键、练习词库、版式件） |
| freeze baseline | **8/8**（重建后各页字节一致；核心 SVG 未动，核心完整性 OK） |
| p8 extract | 注记集 **121/150**（解析：joined） |
| p8 compare vs core P8 | **CLEAN**；missing=[]，extra_count=0，keydiff=[150] 仅（Q150 自由写作，工具文档注明为信息项） |
| occlusion_audit.py | 自检 OK（6 类植入全部触发、干净对照静默）；**0 flags** |
| 印刷/网页文字层 | 逐页一致；pdftotext 各 51,484 B，字节相等 |
| P8 最小字号 | **11.25 pt**（答案区与全页最小值），达 SOP §1.1 目标 |
| TO-FILL | 0/0/0/0（SVG/印刷/网页/.text.md）；VOL.8 在 SVG 中 16 处（与 KIT 一致） |
| boxtitle_check.py | 48 标题 / 567 正文行，**0 DEFECT / 0 OBSERVE / 0 marginal** |
| spill_sweep.py | 33 框 / 152 候选，**0 SPILL**（152 OBSERVE 均为工具判定的非溢出） |
| .text.md vs PDF 文字层 | 529 韩文串全部在位；150 答案键全部在位；P7 八句金句逐字在位（早先疑似缺失均系换行拆分造成的探针假象，已用 pdftotext -layout 确认在位） |

## 十、未核项

无。本轮全部核查均在只读门禁与渲染成品上完成，未遇须渲染才能跑的门禁；未取渲染锁。
