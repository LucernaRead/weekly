# 校对报告 — W50 fr-ja 第 2 轮

**结论：定稿。0 个问题。**

- 版：2026-w50-fr-ja（法语周报 VOL.7，日语讲解版），刊期 2026-12-07–2026-12-13
- 校对员：独立校对员 round 2；日期 2026-12-01（UTC）
- 核对产物（SHA 与任务书 / KIT 一致）：print `eb0e06e23a8be9ef5d646ec8af3f7c814c2ce0f9f55a9c447743371de411fcac`（16,653,044 B，8 页）；web `9dca47aae48b86d4235046116e9b756b4a57fc9f17a43332103f34a30bab6008`（1,581,977 B，8 页）；`.text.md` `7889f39dfca9839009378dcf4071bee06ebd13f0031fc81d74ea1b0c6cb80db7`（51,869 B）
- 只读核查：未改任何版文件；未重渲染、未跑 insert.py，未 commit/push，未发 Discord；未取锁
- 本轮为 fix1 后的全量重校（SOP §8）：print + web PDF + 8 SVG + 8 PNG 卡 + .text.md 逐版精读；150 题逐题独立重推；日语讲解层逐项对照；事实与日期星期逐项核验；机械门禁独立复跑（含 boxtitle_check.py）

---

## 一、fix1 三处落地核验（全部落实）

| 键 | 改后文句 | 落地核实 |
|---|---|---|
| `box_senat`（expl.py:133） | 法案は混合委員会に送られます。 | P6「LES PHRASES DES JOURNAUX」第一条，卡面完整印出、无溢出；SVG P6 含该句 1 处；.text.md:765 同文 |
| `n_fill5f`（expl.py:297） | フュチュロスコープに行く | P8 Q72 注记改为「72. aller（フュチュロス / コープに行く）」，两行内重排，卡面无重叠；.text.md 答案附录 Q72 同文 |
| `n_gp3`（expl.py:316） | 四つの不定形：choisir | 源码已改对；但该键在任何一页都不印出（见裁定 1），无可见版面变化 |

- 旧文句残留：全版目录（`*.py` / `*.svg` / `*.md`，round1 报告与 FIX1-LOG/KIT 的引用除外）grep「映画に行く」「下院に戻ります」「四つの時制」**0 处**。
- 变化面与 FIX1-LOG 一致：仅 P6、P8 两页 SVG 变化；freeze baseline 8/8 哈希与 KIT 逐一相符（P6 `ceda29af…`、P8 `7059ad18…`）。

## 二、本轮裁定（两点留待项）

### 裁定 1 — n_gp3 不印出：不是问题

- 核实：`n_gp3` 是 P7 练习 99 的答案注记；P7 只印题干，P8 只印 `PRINT_NOTES` 121 题注记（99 不在其中）。全 SVG grep「四つの不定形」**0 处**，即该注记确实在任何一页都不印出。
- 与 Q99 本身的设计一致：P8 对 99 只印「99. choisir」，无括号注记——29 道无注记题之一（121/150），属既有 PRINT_NOTES 设计，不得列为问题（任务书亦明示）。
- 且注记文本本身正确：四不定形为 gagner / voter / s'illuminer / choisir，Q99 答案 choisir 无误。即使将来 PRINT_NOTES 扩入 99，该注记也直接可用。
- 结论：不是问题，无需调整。

### 裁定 2 — P2 底部孤立的 `D LES MOTS` 栏头：不是问题（不阻塞定稿）

- 现象核实（卡面 + SVG 坐标）：本版 D 栏头在第 3 栏底 y=2430.6，其下空至页脚；22–25 题在第 4 栏顶。核心版 D 栏头在第 4 栏 y=2007，其下即 22–25 题。成因是日语 gloss 使 B 节变高：C 节头被推至第 2 栏底、19–21 题进第 3 栏，D 栏头随之落在第 3 栏底。
- 不构成问题的理由：阅读顺序未乱（第 3 栏底 D 栏头 → 第 4 栏 22–25 题）；D 节内容无缺失、无错位；第 4 栏另有「A2 22–25 結びつけよう」小标题，读者不会误读；无溢出、无遮挡（occlusion / sweep 均为 0）。
- 定性：fan-out 重排的版式小疵（栏头落在栏底），round1 亦未立项，P2 与旧版逐字节一致、属既有版式。记为观察项，建议后续 fan-out 注意栏头与首项同栏，但不构成定稿障碍。

## 三、已裁决事项（本轮不再立项）

- **Q58 不动**：题干「Marseille a perdu contre ___ , le promu」、辩论框「sa victoire à Marseille」、P8 注记「58. Le Mans（ル・マンがマルセイユで勝つ）」三处口径一致，均指 J11（2026-11-22 Marseille 2–3 Le Mans）；P4 赛果表为 J12 另一轮次，无矛盾。本轮仅核实三处口径一致，不再列为问题。
- **Q99 不在 PRINT_NOTES**：P8 只印「99. choisir」，属设计，不列为问题。

---

## 四、150 题独立重推结果

逐题重推（题面 + 正文/图表独立重推，再与 P8 答案键比对；非机械 compare）：

- **150/150 一致**，无例外。
- 按版：P1 Q1–10 ✓；P2 Q11–25 ✓（配对 22a/23b/24c/25d 与印出定义逐一核对）；P3 Q26–43 ✓；P4 Q44–61 ✓（配对 49a/50b/51c/52d 核对；Q44 选项 A. 40–34 ✓；Q56=29、57=Lens、58=Le Mans（J11，已裁决）、59=Paris FC、60=14e、61=Katowice ✓）；P5 Q62–78 ✓（配对 73a/74b/75c/76d 核对；Q72 答案 aller ✓，注记已修为フュチュロスコープ ✓）；P6 Q79–96 ✓（配对 85a/86b/87c/88d 核对）；P7 Q97–108 ✓（Q99=choisir ✓；Q104 met ← mettre ✓；Q105–108 订正句 ✓）；P8 Q109–150 ✓（配对 140a/141b/142c/143d/144e 核对；Q109–116 填空题与选项逐一核对，Q113 propose（主语 Le cinéma 单数）、Q114 aimé（avoir + 过去分词、无前置直宾故不变）均复算无误；Q145–149 对话填空 ✓；Q150 开放作文 ✓）。
- 题号完整性：印刷版文字层含 Q1–149 全部题干编号（Q150 为 H ÉCRITURE 开放作文、无数字题干，属设计）；P8 答案键 150/150 齐全，无缺号、无重号；.text.md 答案附录 1–150 齐全。
- 金句 8/8 逐字出自本期 P1–P6 正文（已逐句核对出处）；范文《Mon samedi 12 décembre》97 词，在 80–100 词要求内。
- 分级：A2 52 · B1 75 · B2 23（与 KIT 一致）；P8 级别徽章与核心版一致（A2 16 / B1 15 / B2 7，post-gates 实测）。

## 五、日期、数字、人名、地名核对

- 日期星期：`date -d`（Europe/Paris）核验 33 个日期，全部正确：12 月 7 日周一、8 日周二、9 日周三、10 日周四、11 日周五、12 日周六、13 日周日；11 月 29 日周日、26 日周四、28 日周六、22 日周日、20 日周五、18 日周三、27 日周五、30 日周一、4 日周三、9 日周一；12 月 5 日周六、6 日周日、4 日周五、3 日周四、1 日周二、2 日周三、17 日周四、18 日周五、19 日周六、24 日周四；2027 年 1 月 2 日周六、3 日周日、4 日周一、2 月 6 日周六、4 月 18 日周日。
- 数字复算全对：Smic 1 501,94 − 1 477,93 = 24,01 €，涨幅 1,62%；时薪 12,31 → 12,51 €（+1,62%）；« natalophobie » 3 600 vs 月均 110（≈ +3 200%）；孤独相关搜索约 350 → 约 12 300（≈ +3 400%）；法甲第 12 轮 9 场进球 1+7+4+3+5+2+2+5+4 = 33 球；Téléthon 自 1987 年起第 40 届（2026−1987+1）；1920 年法国队合影距今 106 年；橄榄球 40-34 得分构成自洽（法国 4 达阵 20 + 4 附加射门 8 + 4 罚踢 12 = 40；南非 4 达阵 20 + 4 附加射门 8 + 2 罚踢 6 = 34；79 分钟 33-34 后法国达阵 + 附加射门得 7 分反超）。
  - 附注（round1 笔记纠正，非版面问题）：round1 笔记写「南非 2 次附加射门 = 34」算术有误（20+6+4=30）；正确为 4 次附加射门（20+8+6=34）。版面正文只写「四罚踢对二罚踢」，自洽无误。
- 议会投票数 P1/P6 一致：201–124、115–1、458–0、194–119；积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21 在 P1 与 P4 一致。
- 人名/地名：Bruegel（1525–1569）、Méliès（1861–1938）、Chéret（1836–1932）、Atget（1857–1927）图注年份无误；其余人名、地名、机构名与核心版一致，未发现拼写问题。

## 六、日语讲解层核对

- `expl.py` 310 键（round1 已核键集合与核心版一致）；`n_` 键 128/128 与核心版 1:1 齐全；`stem_e1`–`stem_e5` 为冻结法语原文。
- 讲解 gloss 逐项抽查：P1（un essai / la sirène / arracher / une pénalité）、P2（le Smic / une revalorisation / un coup de pouce / un préavis / la solitude / un don / la collecte）、P3（s'illuminer / un lumignon / une œuvre / une candidate / la couronne；节日词表 10 条）、P4（un quintuplé / un triplé / un derby / la trêve / un tour principal / un corner；解说员用语 4 句；足球词表 8 条）、P5（un prime / nommé / immunisé / sauvé / une plateforme；电视词表 8 条；ACHETER MALIN、OÙ SORTIR、LE CINÉMA DU MERCREDI 日语段）、P6（CMP 相关 5 条、报纸用语 3 条——第一条已修为「法案は混合委員会に送られます。」、其余两条无误）、P7（文法点 8 条、编辑部评论 2 段、来週预告）——全部忠实准确。
- 词表类 gloss（如 P2 的 revalorisation / coup de pouce / collecte）为主题词汇设计，与核心版词表做法一致，不作缺陷（SOP §8「注释的词须出现在正文」指译注本身；词表框的功用即教相关新词，round1 同此口径）。
- 家具字符串与徽章：« フランス語テキスト　日本語の解説 — 日本語読者のための版 »（P1 页眉下）与 KIT 一致；页脚配对标识每版可见（« Le Lucerna　フランス語週刊 VOL.7　本文はフランス語　解説は日本語　Nページ（全8ページ）»）。
- P8 注记为简写版（29 题无括号注记但答案全部印出），与核心版设计一致，非缺陷；注记内容除已修 Q72 外均与答案键及题面一致。

---

## 七、.text.md 核对

- 与 print 全文逐段比对一致：标题、正文、练习题干、讲解层、答案附录均与印刷版相符；fix1 两处可见改动均在（P6 报纸用语第一条、P8 答案附录 Q72「72. aller（フュチュロスコープに行く）」）。
- 答案附录 1–150 齐全，与 P8 答案键逐号一致；VOL.8 提及 16 处（SVG `grep -o` 计数，与 KIT 一致）；TO-FILL 字面 0 处。
- ABSTRACT.txt：一行日语，无 ASCII 双引号，与 KIT 一致。

## 八、门禁结果（独立重跑，全部只读）

| 门禁 | 结果 |
|---|---|
| 产物 SHA（print / web / .text.md） | 与任务书 / KIT 一致 ✓ |
| print/web 文字层逐页比对（pdftotext） | 8/8 页逐字节一致，各 52,353 B；`-layout` 版各 106,787 B，`cmp` 逐字节一致 ✓ |
| `freeze.py baseline`（重建复现） | **8/8** SVG 字节一致，哈希与 KIT 逐一相符 ✓ |
| `freeze.py diff`（核心 vs 本版） | 新增 CJK 字符 **3579**（与 FIX1-LOG 一致，P6 +4、P8 +7）；新增拉丁字符串 294 条（旧 295，Q72 注记重排合并 1 条）✓ |
| `freeze.py diff --strict-cjk` | rc=1（预期：讲解层即 CJK） |
| `audit_freeze_diff.py` v2（冻结字面逐条核对） | **PASS**（冻结字面 0 缺失，新增数字 token 0 个）✓ |
| `p8.py extract` | 印出注记 **121/150**（parse: joined）✓ |
| `p8.py compare`（核心 vs 本版） | **CLEAN**，noted=121，missing=[]，extra_count=0，keydiff=[150] ✓ |
| `occlusion_audit.py` | **0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）✓ |
| `boxtitle_check.py` | 41 titles, 403 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** ✓ |
| 栏头溢出扫查（sweep，right>1890 或 y>2690） | **0 flags**（fr-ja 口径）✓ |
| `probe_cjk.py` | **CLEAN**，0 hits ✓ |
| `post_gates.py` | **ALL OK**：print/web 文字层 8/8 逐 token 一致（posdiff=0、msdiff=0）；pdftotext 印刷版/网页版均为 52,353 B 且逐字节一致；P8 答案区最小字号 print/web 均为 **11.25pt**（≥ 9.75pt 下限，达 SOP §1.1 目标，spans=675）；P8 级别徽章与核心版一致（A2 16 / B1 15 / B2 7）；§1.1 样式审计 clean ✓ |
| 页数 / 版式 | print/web 均为 8 页、1462.5 × 2025 pt ✓ |

## 九、P1–P8 逐版目检（cards/*.png）

8 版全部目视，无溢出、无重叠、无错图、无缺图：P1 橄榄球 1920 合影 + 预算三句 + 快讯 + 闪电问答；P2 勃鲁盖尔冬景 + 日期说法表 + 练习（D 栏头孤立事见裁定 2，非问题）；P3 梅里爱月球图 + 灯光节 + 电影；P4 体育全文 + Q58 与赛果表同版可见（J11/J12 已裁决）；P5 夏雷海报 + 星学院 + 电影；P6 预算日程表 + 民调 + 比较级，修复句「法案は混合委員会に送られます。」在「LES PHRASES DES JOURNAUX」框内完整无溢出；P7 利特雷版画 + 金句 8 句 + 诊所 + 读者园地（明确标注编辑部示例）+ VOL.8 预告；P8 综合评估 + 答案区（Q72 注记重排后无重叠）+ 阿特热街景。页脚、页码、徽章每版齐全。

## 十、观察项（非问题，不阻塞定稿）

1. P2 `D LES MOTS` 栏头孤立于第 3 栏底（见裁定 2）：fan-out 重排所致，阅读顺序与内容无影响；建议后续 fan-out 注意栏头与首项同栏。
2. round1 笔记算术纠正（见 §五附注）：南非 40-34 得分构成应为 4 附加射门而非 2 次；版面正文无误，仅纠正 round1 笔记。

---

## 附：工作记录

- 工作日志与门禁输出：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-ja-proof2/`（WORKLOG.md、print/web 文字层、gates2.log、ja-*.log、freeze-diff-ja.json、p8-*.json、occlusion-ja.json、post-gates-ja.json、helper 脚本复本）
- 本报告：`production/2026-w50/2026-w50-fr-ja/proofread-round2.md`
