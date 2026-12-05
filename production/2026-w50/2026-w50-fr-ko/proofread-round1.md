# 2026-w50-fr-ko 第 1 轮独立校对报告

- **版次**：2026-w50-fr-ko（法语目标 · 韩语读者，VOL.7，刊期 2026-12-07–2026-12-13）
- **校对员**：独立全量校对（round 1），2026-12-01
- **结论：未定稿（1 个问题，核心级 P0）**

## 产物身份（已核实）

| 产物 | 大小 | SHA-256（前 8 位） | 页数 |
|---|---|---|---|
| La-Lucerna-VOL7-fr-ko.pdf（print） | 13,391,575 B | 829ec8c5… | 8 |
| La-Lucerna-VOL7-fr-ko-web.pdf（web） | 1,438,262 B | f31b9294… | 8 |
| 2026-w50-fr-ko.text.md | 51,143 B | 62f3e86f… | 150 题 |

## 问题清单

### 问题 1 — Q58  cluster：题干、辩论框、P8 注记与同页赛果表矛盾（核心级，P0）

- **位置**
  - P4 Q58 题干：`content34.py:193`（核心冻结文本，本版同文）——“Marseille a perdu contre ___, le promu.”
  - P4 LE DÉBAT 框：`content34.py:161`——“Le Mans peut-il rester en Ligue 1 après sa victoire à Marseille ?”
  - P8 答案 58 注记：核心 `expl.py:270` `n_micro4c` “Le Mans gagne à Marseille”；本版韩语 “58. Le Mans (르망이 마르세유 원정에서 3-2로 승리)”
- **矛盾**：同页 MD12 赛果表（已核实为真）写 `Le Mans – Lille 2-1` 与 `Auxerre – Marseille 0-2`（马赛客场 2-0 胜）。“马赛输给了勒芒”在第 12 轮是假的；3-2 是上一轮第 11 轮（马赛 2–3 勒芒，主场 Vélodrome），本期未注明轮次。练习无法从所测文章推出答案，且与同页表格直接冲突。
- **核实**：2026-12-01 新鲜查证多源（lepetitlillois、universdusport、vavel、pari-ligue1）：MD12 九场 33 球，Le Mans–Lille 2-1、Auxerre–Marseille 0-2、PSG 29 分；MD11 Marseille 2–3 Le Mans 已确认（kickfootball、vavel）。
- **历史**：fix1 曾把这三处修成 Lille（“Lille a perdu contre ___, le promu.” / “sa victoire contre Lille” / “Le Mans gagne contre Lille”），fix1b 按上级指令改回 Marseille；fix1b 日志第 82 行已写明“须 round4 重裁”。本轮即该重裁：**维持 Marseille 是错的**。
- **修法（核心先改，再 fanout 到全部 fr 版）**：
  1. Q58 题干 → “Lille a perdu contre ___, le promu.”
  2. 辩论框 → “Le Mans peut-il rester en Ligue 1 après sa victoire contre Lille ?”
  3. 核心 P8 注记 → “Le Mans gagne contre Lille”；本版韩语注记 → “르망이 릴을 2-1로 이겼다”
  4. 答案键仍为 Le Mans；词库（29 / Lens / Le Mans / Paris FC / 14e / Katowice）不变。

## 门禁结果（全部只读重跑，日志见 scratch-fr-ko-round1）

| 门禁 | 结果 |
|---|---|
| freeze diff（vs 核心 SVG） | rc=0；新增 CJK 2871（与 KIT 一致），**汉字 0 个**（全为韩文 + U+3000）；删除串全为法语解说层；新增拉丁串仅为韩语注释内法语词头、冻结 P8 答案键、练习词库、家具（VOL.7/VOL.8/A2/B1/B2），无新增法语事实句 |
| freeze diff --strict-cjk | rc=1（ko 版预期：韩语解说加 CJK，本身不是失败） |
| p8 extract + compare | 注记 121/150；compare **CLEAN**，missing=[]，extra=0，keydiff=[150] 仅（Q150 自由写作，注记语言差异，工具文档注明为 informational） |
| occlusion_audit.py | 自检 OK（6 类植入全触发，干净对照静默）；**0 flags** |
| boxtitle_check.py | 本版 48 标题 / 567 正文行，**0 DEFECT / 0 OBSERVE / 0 marginal**；核心亦跑：30 标题 / 277 行，0/0/0 |
| spill_sweep.py | 本版 33 框 / 152 候选 / **0 SPILL**；核心亦跑：33 框 / 107 候选 / 0 SPILL（核心 KIT 本身未记录 spill 运行，本轮在核心上直接补跑） |
| print/web 文字层 | pdftotext 各 51,504 B，**逐字节一致** |
| P8 最小字号 | print 与 web 均为 **min 11.25 pt，0 spans < 11.25**（919 spans），达 SOP §1.1 目标 |
| TO-FILL | SVG 与 .text.md 中 0 个；仅 .py 源码注释 2 处（VOL.8 槽位说明，非印刷内容） |
| VOL.8 指向 | .text.md 中 16 处（与 KIT §六一致） |
| D1/D2/L1 三处修正 | 源码与印出版面均已验证在位（P6 参议院引言框、P7 Q99 注记“네 개의 부정사”、P8 Q72 注记“퓌튀스코프에 가기”）；旧串 0 残留 |

## 独立重推与核实

- **150 题逐题重推**（不抄 P8 答案）：149 题与 P8 答案一致；**仅 Q58 簇不一致**（见问题 1）。Q15–18 futur proche、Q35–37 ne…jamais/pas、Q97–104 语法、Q105–108 改错、Q109–116 完形、Q120 B irais、Q130–139 改写、Q145–149 对话均已重推无误；Q150 自由写作无固定键。
- **日期–星期**：2026-11-18 至 2027-04-18 全部配对用 `date -d`（Europe/Paris）逐项核实，全部一致。
- **事实新鲜核实**（2026-12-01 公开来源）：橄榄球决赛法国 40–34 南非（Twickenham，11-29，周日，首届 Nations Championship 冠军，Attissogbe 压哨绝杀，法国登顶世界第一）；SMIC +1.6%（2026-12-01 起，净 1,501.94 €，+24.01 €/月，时薪 12.31→12.51 €，法令 2026-1082）；里昂灯光节 12-05–08、27 件作品、14 国、免费；Miss France 2027（12-12 周六，Futuroscope，第 97 届，31 人，TF1 21h10，Foucault 第 32 年，Mandy Goudal 38 岁两孩史上最年长，Marie Villez 文化测试 16.5/20，主题 « Les Miss et la mode »）；Star Academy S14（11-28 面对面淘汰 Ydriss，学生 4–2 投 Brieuc，Mélina 公众救回，Leeloo 老师救回，Cameron 豁免，剩 10 人）；参议院 3% 税（11-26 周四，修正案 I-3054 rect. bis，Cédric Vial，尚未成法，12-09 严肃表决）；预算/CMP（11-26 CMP 失败，50 天期限 11-26 午夜到期，12-07 周一新读，Sécu 参议院 11-18 通过 201–124，国民议会 10-23 否决 Sécu 收入 115–1、11-04 否决预算收入 458–0，参议院 11-29 通过预算收入 194–119，截止 12-17 午夜 art. 47）；总统选举首轮 2027-04-18（周日）；民调 Ifop 11-18（勒庞 32–36%，梅朗雄 17–19.5% 第二，误差 1.5–2.5）与 Elabe 11-14（误差 **1.1–3.1**，故正文“1,5 à 3,1”成立）；12-09 上映五片（Jeunet、Honoré、Wildwood、Le Chat chapeauté 法语配音 Ahmed Sylla、Bill Evans）；Astérix 12-02 上映、11-22 预映 80,000+ 人；Téléthon 第 40 届 12-04–05，Patrick Fiori，Gabin，36 37；女子手球欧锦赛 12-03–20（法国 E 组卡托维兹：12-05 18h 波兰、12-07 20h30 法罗、12-09 20h30 乌克兰，决赛 12-20）；Ligue 1 MD14 赛程（12-11 20h45 Auxerre–Toulouse；12-12 17h15 PSG–Paris FC、20h45 Nice–Lens 等；12-13 20h45 Lyon–Marseille；1 月 2–3 日恢复）；natalophobie 研究（phobies.fr，2026-11-19：2025 年 12 月 +3,200%，3,600 vs 月均 110；67 个孤独表述 350→约 12,300，+3,400%；11 月 +340%）；法国–威尔士 2027-02-06 周六（六国赛揭幕，法兰西体育场）。以上与正文全部一致，**除 Q58 簇外无事实错**。
- **8 张卡片逐版目视**：P1–P8 均无溢出/遮挡/重叠/页脚侵入；Q58 缺陷已确认印在 P4 版面上；P6 参议院引言框与 P7 Q99 注记修正已印出；P8 Q72 注记在 “퓌” 后断行（韩语音节块断行，正常）。
- **.text.md vs PDF 文字层**：150 题题干与 P8 全部答案头均在 print 文字层中；68 个标题全部在位（pdftotext 换行拆分造成的表观缺失已逐项排除）；token 差异仅为 markdown 标记与换行拆分。
- **韩语解说层**：expl.py 310 键中 288 个韩语值逐条读过，无错字/误译；“une couronne — 우승 상품”为核心法语注释“le prix de la…”的忠实译法，可接受。
- **P7 金句**：8 句全部逐字出自 P1–P6 正文（另 19 条引用亦逐字在位）。
- **模范作文**：« Mon samedi 12 décembre » 自 “Samedi” 起计 **97 词**（要求 80–100）。
- **页眉页脚**：8 页均有 “제 N 면 / 총 8 면” 与 VOL.7；P1 徽章“프랑스어 텍스트　한국어 해설 — 한국어 독자를 위한 판”在位。

## 观察（非问题，不阻塞）

- Q22–25 配对词 “se rétracter”“la pluie verglaçante”只出现在练习本身，未出现在任何正文（核心级设计；定义本身正确）。
- spill OBSERVE 数本版 152 vs 核心 107——均为工具裁定的非溢出（同流测试失败），两版皆 0 SPILL；差异因韩语解说增加框边行数所致。
- P8 Q72 注记断行位置与 KIT 描述一致，属正常韩文断行。

## 定稿条件

修好问题 1（核心先改，fanout 到全部 fr 版）后，本版可定稿；其余门禁与核实均已通过。
