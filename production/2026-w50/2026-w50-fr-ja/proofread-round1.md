# 校对报告 — W50 fr-ja 第 1 轮

**结论：未定稿。3 个问题：P0 × 1（阻塞，核心级）、P1 × 1、P2 × 1。**

- 版：2026-w50-fr-ja（法语周报 VOL.7，日语讲解版），刊期 2026-12-07–2026-12-13
- 校对员：独立校对员 round 1；日期 2026-12-01（UTC）
- 核对产物（与 KIT 一致）：print SHA `d4d73155076f58bfed067fc1fb004264ef432b584d40dbc8f2b1fb8e4e193a43`（16,651,270 B，8 页）；web SHA `f15f759a7251dd54e358a58318c97af89127f7e4ec29556aa71e78db6505383a`（1,579,696 B，8 页）；`.text.md` SHA `9908307aae32ed31dd4466eaaba5f65c97969114dacde65d779b1661e8975f8f`（51,836 B）
- 只读核查：未改任何版文件；未重渲染、未跑 insert.py，未 commit/push，未发 Discord；未取锁

---

## 一、问题清单

### P0-1（阻塞，核心级）：Q58 题干 + 辩论框 + P8 注记三处与本版 P4 赛果表自相矛盾

**位置：P4。**

证据（均见于本版印刷版文字层与卡面）：

1. P4 正文第 12 轮赛果表（同一页）：
   - « Le Mans – Lille 2-1, le promu continue de surprendre »
   - « Auxerre – Marseille 0-2 »
   - 即：第 12 轮勒芒胜的是里尔（主场 2-1）；马赛胜的是欧塞尔（客场 2-0）。第 12 轮没有马赛–勒芒一战，马赛从未输给勒芒。
2. Q58 题干（P4 MICRO-DRILLS）：
   - « 58. Marseille a perdu contre ___ , le promu. »
   - 答案键 Le Mans。按题干，马赛输给了升班马勒芒——与同页赛果表直接矛盾。
3. P4 辩论框（LE DÉBAT）：
   - « Le Mans peut-il rester en Ligue 1 après sa victoire à Marseille ? »
   - 同样断言勒芒在马赛获胜，与赛果表矛盾。
4. P8 答案注记（— 4ページ —）：
   - « 58. Le Mans（ル・マンがマルセイユで勝つ）»（勒芒在马赛获胜）——与赛果表矛盾。
5. 本期全文无任何第 11 轮内容：« 11e journée » / « J11 » / « onzième journée » 在印刷版文字层中出现 **0 次**。练习归属 P4 文章（MICRO-DRILLS 词库 29 / Lens / Le Mans / Paris FC / 14e / Katowice，其余 5 题 56、57、59、60、61 均可由 P4 文章直接推得），读者无法从本期推得 Q58 答案，且按本期唯一赛果表会得出相反结论。

**关于核心版此前的辩护：**核心版 KIT 曾以「J11 马赛主场 2-3 负勒芒，已证实为真」为由不改 Q58。该事实即使属实，也不能消除本版内的矛盾——第 11 轮赛果不在本期正文中，练习的作答依据只能是本期 P4 文章；且 fr-es round1 已按同一标准定为 P0。

**关于核心 fix1 的实测现状（2026-12-01 约 03:00 UTC 工作树状态）：**
- 核心版 `core-fr/content34.py` 已于 2026-12-01 02:43 改为修复后文本：题干 « Lille a perdu contre ___ , le promu »、辩论框 « sa victoire contre Lille »；核心 PDF 已于 02:45 重建，核心 P4 文字层已含修复后题干。
- **本版仍为修前文本**：本版 `content34.py` 时间戳 2026-11-30 23:33，题干与辩论框均为旧版「Marseille / à Marseille」。即本版系从修前核心构建，须随核心修复重做 fan-out + 重渲染 + 全量重校。
- **核心修复本身不完整，须注意**：核心版 `expl.py` 的 `n_micro4c`（P8 Q58 注记）仍为 « Le Mans gagne à Marseille »，核心新 PDF（02:45 重建）的 P8 仍印此注记。按修复后题干（勒芒主场 2-1 胜里尔），注记应为勒芒胜里尔，而非「在马赛获胜」。若只按现有核心重做 fan-out，题干与辩论框会修好，但 P8 注记仍错。建议核心 fix1 同步修正 `n_micro4c` 后再重做 fan-out（此为向协调员的提示，非本轮可改事项——本轮只读）。

### P1-1（次要，核心级）：Q72 答案注记地点错误

**位置：P5 题干、P8 答案。**

- 题干（P5）：« 72. Pour voir la soirée, on peut ___ au Futuroscope. »（去 Futuroscope 看演出）
- 答案 aller 本身正确。
- P8 注记（— 5ページ —）：« 72. aller（映画に行く）»——「去看电影」，地点错误；应为「（フュチュロスコープに行く）」。
- 同源：核心版 P8 法语注记同样写 « 72. aller (Aller au cinéma) »，日语注记为忠实转译。与 fr-es round1 的同类问题（« (Ir al cine) » 应为 « (Ir al Futuroscope) »）同一缺陷。

### P2-1（轻微，核心级）：P6「报纸用语」第一条译注译错方向

**位置：P6，LES PHRASES DES JOURNAUX。**

- 原文：« Le texte part en commission mixte. »（法案送交混合委员会）
- 本版日语译注：« — 法案は下院に戻ります。 »（法案回到下院）——方向错误。
- 同源：核心版法语释义同样写 « — Le texte repart à l'Assemblée. »，日语为忠实转译。其余两条译注核对无误（« Ce calendrier peut encore bouger. » — 日付は変わることがあります；« Les résultats ne sont pas connus. » — 結果を待っています）。
- 不影响任何练习题答案，故定为 P2。

---

## 二、150 题独立重推结果

逐题重推（题面 + 正文/图表 + P8 答案键），配对题字母-释义逐一核对印出定义：

- **149/150 一致**，唯一例外为 Q58（P0-1）。
- 按版：P1 Q1–10 ✓；P2 Q11–25 ✓（配对 22a/23b/24c/25d 与印出定义逐一核对）；P3 Q26–43 ✓；P4 Q44–61 除 Q58 外 ✓（配对 49a/50b/51c/52d 核对；Q44 选项 A. 40–34 ✓；Q56=29、57=Lens、59=Paris FC、60=14e、61=Katowice ✓）；P5 Q62–78 ✓（配对 73a/74b/75c/76d 核对；Q72 答案 aller ✓，仅注记错，见 P1-1）；P6 Q79–96 ✓（配对 85a/86b/87c/88d 核对）；P7 Q97–108 ✓（Q104 met ← mettre ✓；Q105–108 订正句 ✓）；P8 Q109–150 ✓（配对 140a/141b/142c/143d/144e 核对；Q109–116 填空题与选项逐一核对；Q145–149 对话填空 ✓；Q150 开放作文 ✓）。
- 题号完整性：印刷版含 Q1–150 全部题干（Q109–116 以 (109)___ 形式见于填空文，Q145–149 见于对话）；P8 答案键 150/150 齐全，无缺号、无重号。
- 金句 8/8 逐字出自本期 P1–P6 正文（已逐句核对出处）；范文《Mon samedi 12 décembre》97 词，在 80–100 词要求内。
- 分级：A2 52 · B1 75 · B2 23（与 KIT 一致）。

---

## 三、日期、数字、人名、地名核对

- 日期星期：`date -d`（Europe/Paris）核验 35 个日期，全部正确：12 月 7 日周一、8 日周二、9 日周三、10 日周四、11 日周五、12 日周六、13 日周日；11 月 29 日周日、26 日周四、18 日周三、20 日周五、28 日周六；12 月 5 日周六、6 日周日、4 日周五、3 日周四、19 日周六；2027 年 1 月 4 日周一、2 月 6 日周六、4 月 18 日周日；12 月 17 日周四、12 月 1 日周二、11 月 9 日周一、10 月 23 日周五、11 月 4 日周三、12 月 18 日周五、2027 年 1 月 2 日周六、3 日周日、11 月 27 日周五、12 月 24 日周四、11 月 22 日周日、12 月 2 日周三。
- 数字抽查全对：Smic 1 501,94 − 1 477,93 = 24,01 €，涨幅 1,62% ≈ 1,6%；时薪 12,31 → 12,51 €（+1,62%）；« natalophobie » 3 600 vs 月均 110（32,7 倍，≈ +3 200%）；孤独相关搜索约 350 → 约 12 300（35,1 倍，≈ +3 400%）；法甲第 12 轮 9 场进球 1+7+4+3+5+2+2+5+4 = 33 球；Téléthon 自 1987 年起第 40 届（2026−1987+1）；1920 年法国队合影距今 106 年；橄榄球 40-34 比分算术自洽（双方各 4 个达阵；法国 4 次罚踢 + 4 次附加射门 = 40，南非 2 次罚踢 + 2 次附加射门 = 34；79 分钟 33-34 后法国达阵+附加射门得 7 分反超）。
- 议会投票数 P1/P6 一致：201–124、115–1、458–0、194–119；积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21 在 P1 与 P4 一致。
- 人名/地名：Bruegel（1525–1569）、Méliès（1861–1938）、Chéret（1836–1932）、Atget（1857–1927）图注年份无误；其余人名、地名、机构名与核心版一致，未发现拼写问题。

---

## 四、日语讲解层核对

- `expl.py` 310 键，与核心版键集合完全一致，无缺失、无多余；`n_` 键 128/128 与核心版 1:1 齐全；`stem_e1`–`stem_e5` 为冻结法语原文，逐字节一致。
- 讲解 gloss 逐项抽查：P1（un essai / la sirène / arracher / une pénalité）、P2（le Smic / une revalorisation / un coup de pouce / un préavis / la solitude / un don / la collecte）、P3（s'illuminer / un lumignon / une œuvre / une candidate / la couronne；节日词表 10 条）、P4（un quintuplé / un triplé / un derby / la trêve / un tour principal / un corner；解说员用语 4 句；足球词表 8 条）、P5（un prime / nommé / immunisé / sauvé / une plateforme；电视词表 8 条；ACHETER MALIN、OÙ SORTIR、LE CINÉMA DU MERCREDI 日语段）、P6（CMP 相关 5 条、报纸用语 3 条——第 1 条错，见 P2-1）、P7（文法点 8 条、编辑部评论 2 段、来週预告）——除 P2-1 外全部忠实准确。
- 家具字符串与徽章：« フランス語テキスト　日本語の解説 — 日本語読者のための版 »（P1 页眉下）与 KIT 一致；页脚配对标识每版可见（« Le Lucerna　フランス語週刊VOL.7　本文はフランス語　解説は日本語　Nページ（全8ページ）»）。
- P8 注记为简写版（29 题无括号注记但答案全部印出），与核心版设计一致，非缺陷；注记内容除 Q58（P0-1）与 Q72（P1-1）外均与答案键及题面一致。

---

## 五、门禁结果（独立重跑，全部只读）

| 门禁 | 结果 |
|---|---|
| 产物 SHA（print / web / .text.md） | 与 KIT 一致 ✓ |
| print/web 文字层逐页比对（pdftotext） | 8/8 页逐字节一致，各 52,319 B ✓ |
| `freeze.py baseline`（重建复现） | **8/8** SVG 字节一致，哈希与 KIT 逐一相符 ✓ |
| `freeze.py diff`（核心 vs 本版） | 新增 CJK 字符 **3568**，与 KIT 一致；新增拉丁字符串 297 条为翻译重排产物（同 slug 门禁口径，不作缺陷） |
| `audit_freeze_diff.py` v2（冻结字面逐条核对） | **FAIL**：326 条冻结字面中 2 条缺失，均为 Q58 修前/修后差异（核心已修、本版仍旧）；新增数字 token **0 个** |
| `p8.py extract` | 印出注记 **121/150**（parse: joined）✓ |
| `p8.py compare`（核心 vs 本版） | **CLEAN**，missing=[]，extra_count=0，keydiff=[150] ✓ |
| `occlusion_audit.py` | **0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）✓ |
| `boxtitle_check.py` | 41 titles, 403 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** ✓ |
| 栏头溢出扫查（sweep，right>1890 或 y>2690） | **0 flags** ✓ |
| P8 最小字号（PyMuPDF） | print/web 均为 **11.25pt**（≥ 9.75pt 下限，达 SOP §1.1 目标）✓ |
| TO-FILL 计数 | SVG 内字面 `TO-FILL` 0 处；`VOL.8` 提及 **16 处**，与 KIT 一致；待填 10 项均为 VOL.8，无一预填 ✓ |
| ABSTRACT.txt | 一行日语，无 ASCII 双引号 ✓ |
| `run.py` | 本轮未在版目录重跑（红线：不重渲染）；复现性由 freeze baseline 的异地重建 8/8 证明 |

**门禁说明：**除 `audit_freeze_diff.py` v2 的 2 条 Q58 字面缺失外，其余机械门禁全绿；该 2 条缺失的根源是本版构建所用核心为修前版本（见 P0-1），不是本版构建器的问题。

---

## 六、P1–P8 逐页目检（cards/*.png）

8 版全部目视，无溢出、无重叠、无错图、无缺图：P1 橄榄球 1920 合影 + 预算三句 + 快讯 + 闪电问答；P2 勃鲁盖尔冬景 + 日期说法表 + 练习；P3 梅里爱月球图 + 灯光节 + 电影；P4 体育全文 + Q58 与赛果表同版可见（矛盾肉眼可见）；P5 夏雷海报 + 星学院 + 电影；P6 预算日程表 + 民调 + 比较级；P7 利特雷版画 + 金句 8 句 + 诊所 + 读者园地（明确标注编辑部示例）+ VOL.8 预告；P8 综合评估 + 答案区 + 阿特热街景。页脚、页码、徽章每版齐全。

---

## 七、修复指向（供协调员，不由本轮执行）

1. P0-1 须核心层先完成 fix1（含 `expl.py` 的 `n_micro4c` 注记同步修正），再重做 fr-ja fan-out（同步核心 `content34.py` 的 2 处修复），重渲染后全量重校。
2. P1-1 与 P2-1 同为核心级：核心 `expl.py` 的 Q72 注记（法语 « Aller au cinéma »）与 P6 报纸用语第一条法语释义（« Le texte repart à l'Assemblée »）须在核心层修正，各 fan-out 随核心重做一并更新。
3. 本轮未发现版级（仅 fr-ja 有）问题：日语讲解层除 P2-1（核心源）外无误；版式、门禁、字号、图片均合规。

---

## 附：工作记录

- 工作日志与门禁输出：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-ja-proof1/`（WORKLOG.md、print/web/core 文字层、p8/freeze/occlusion/sweep/boxtitle 日志与 JSON、核查脚本）
- 本报告：`production/2026-w50/2026-w50-fr-ja/proofread-round1.md`
