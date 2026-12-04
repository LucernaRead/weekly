# 校对报告 — W50 fr-es（西班牙语讲解版）第 1 轮独立校对

- 校对员：独立校对员（round 1）
- 校对对象：`production/2026-w50/2026-w50-fr-es/`（目标语法语，读者母语西班牙语）
- 刊期：2026 年 12 月 7 日（周一）–12 月 13 日（周日），VOL.7，8 版
- 印刷版 PDF：`La-Lucerna-VOL7-fr-es.pdf`，8 页，11,028,102 字节，SHA-256 `1f834cb6e07eae725b8428c4d84934e84d5f66678c3eca103620b6423486938c`（与 KIT 一致）
- 网页版 PDF：`La-Lucerna-VOL7-fr-es-web.pdf`，8 页，1,129,293 字节（< 7 MB），SHA-256 `195413e34b132790dd1cb080e8a5e901d82620df2a4cbb636e20a1a8a986c072`（与 KIT 一致）
- `.text.md`：50,351 字节，SHA-256 `c6f12a411a57fa8d3a36c6bcaa5b05cdd6292163522fcddc9478ab56b4e41af7`（与 KIT 一致）
- 校对日期：2026-11-30（UTC 12-01 02:xx）
- 依据：SOP 全文（本地版 commit 1462daca；git fetch 隧道断，以本地版为准），SOP §8 全量校对
- 工作日志：`hidden_files/w50/scratch-fr-es-proof1/`

## 结论：未定稿

本轮发现 **2 个问题：1 项阻塞（高），1 项次要（低）**。按 SOP §8.4，须改构建源码、整期重渲染、从头再做一轮全量校对，直到一整轮零问题才算定稿。

阻塞项在核心层（P4 正文与 Q58 答案键自相矛盾），fan-out 层如实继承——修法须先改核心，再重做 fan-out、重渲染、重校全量；不是只改本版注记能解决的。

## 问题清单

### P0（阻塞）— Q58 题干与答案键同版内赛果表自相矛盾；P4 辩论框亦与赛果表矛盾

- P4 正文赛果表（第 12 轮 9 场，印在同一版）：
  - `Le Mans – Lille 2-1, le promu continue de surprendre`（勒芒 2–1 胜里尔）
  - `Auxerre – Marseille 0-2`（马赛客场 2–0 胜欧塞尔）
  - 全轮 9 场中马赛只出场一次，且是胜方；马赛本轮没有输球，更没有输给勒芒。
- Q58 题干（P4，印出）：`Marseille a perdu contre ___ , le promu.`（词库：29 / Lens / Le Mans / Paris FC / 14e / Katowice）
- P8 答案键（印出）：`58. Le Mans (Le Mans gana en Marsella)`——「勒芒在马赛获胜」，与赛果表两处事实均不符。
- 同版 `LE DÉBAT` 框亦写：`Le Mans peut-il rester en Ligue 1 après sa victoire à Marseille ?`——与同一版赛果表矛盾（勒芒的胜利是对里尔，不是马赛）。
- 核查：核心版 `core-fr` P4 同文（题干、辩论框、赛果表与本版逐字相同，freeze diff 证实法语正文未动）——问题源自核心，但印在本版成品上，属本版缺陷。
- 影响：读者按正文核对即发现答案错误；Q58 无法用词库内任何词答对（词库无 Auxerre，且马赛并未输球）。
- 修复建议（供修复轮参考，非本轮改动）：最小改法是改 Q58 题干为 `Lille a perdu contre ___ , le promu.`（答案仍为 Le Mans，词库不动，与赛果表 `Le Mans – Lille 2-1` 一致），并同步改辩论框 `sa victoire à Marseille` 为 `sa victoire contre Lille`（或删此半句）；答案注记改为 `(Le Mans gana a Lille)`。改动在核心层，改后须重做 fan-out、重渲染、本版从头重校全量。

### P1（次要）— Q72 答案注记目的地写错

- Q72 题干（P5）：`Pour voir la soirée, on peut ___ au Futuroscope.` 答案 `aller` 正确（`pouvoir + 不定式`，与 Q71 `comparer` 同类，不定式一致无误）。
- P8 答案注记（印出）：`72. aller (Ir al cine)`——「去电影院」，与题干目的地 Futuroscope 不符；核心版注记为 `(Aller au Futuroscope)`。
- 影响：仅括号内提示词，不影响答案键本身；属 fan-out 翻译小错。
- 修复：改为 `(Ir al Futuroscope)`。

## 逐项核实通过的内容

### 1. 150 题逐题独立重推（题干、选项、答案键、注记）

- 全部 150 题逐题核对题面 + 正文/图表 + P8 答案，编号连续无缺重（1–150，印刷版 P8 答案号齐全，缺失 0 个；按版 10/15/18/18/17/18/12/42，与 KIT 一致）。
- P1（1–10）：40 / Attissogbe / treize / 26 / 201 / 33 / B / B / C / B，全部与正文一致。40–34 计分自洽：双方各 4 个 essai（20 分）+ 达阵附加分（8 分）+ 法国 4 个 pénalité（12 分）对南非 2 个（6 分）= 40–34。
- P2（11–25）：星期全对（7 日周一、8 日周二、9 日周三、13 日周日）；15–18 未来最近时（aller + 不定式）全对；19 B（1 501,94 €）、20 A、21 C；配对 22–25 字母与释义逐一对应（a don / b lumignon / c se rétracter / d pluie verglaçante），与印刷版 P2 的 a–d 定义逐字相符。
- P3（26–43）：Vrai/Faux（26 真、27 假、28 真、29 假、30 真）与填数（27 / 19 / 12 / 9 / 2 h 12 / gratuite / 2 / 38 ans）全部与正文一致；35–37 ne...jamais / ne...pas 改写正确（含 des→de）。
- P4（44–61）：除 Q58 外全部通过。44 A、45 B（Sima 5 球）、46 A（PSG 29 分居首）、47 B（德比周六）、48 A（对波兰）；配对 49–52（a corner / b derby / c coup franc / d gardien）与印刷版定义逐字相符；53 plus vite、54 plus grand、55 moins longue；56 29、57 Lens、59 Paris FC、60 14e、61 Katowice；词库 6 词各用一次，无剩余、无重复。
- P5（62–78）：62 B（周六）、63 B（被学员投票淘汰）、64 B（3%）、65 A（Soprano 与 Angèle）、66 C（周五 11 日）；67 samedi、68 comédie musicale、69 Soprano、70 10、71 comparer、72 aller（不定式一致）；配对 73–76（a prime / b plateau / c séance / d bonne affaire）与印刷版定义逐字相符；77 le prime、78 21 h 10。
- P6（79–96）：79 B、80 B（458–0）、81 B（18 nov.）、82 B（9 déc.）、83 B（26 nov.）、84 C（18 avr. 2027），与日程表逐项一致；配对 85–88（a sénateur / b rejeter / c vote / d commission）逐字相符；89 plus long、90 moins simple、91 aussi important；92 a échoué、93 ont adopté、94 va、95 peut、96 18 avril 2027。
- P7（97–108）：97 a gagné、98 s'illumine、99 choisir、100 seront、101 plus âgée、102 vote、103 échouait、104 met；105–108 改错句修正全对。
  - Q17 注记核查：P8 `17. Tu vas prendre le train. (tu → vas)`——注记为法语动词形态教学内容（aller 在 tu 人称的变位），题干 `tu (prendre)` 用 futur proche `vas prendre`，注记与答案一致，非漏译。
  - Q104 注记核查：P8 `104. met (mettre → met)`——注记为法语动词形态教学内容（mettre 第三人称单数现在时），题干 `on ___ (mettre)` 答案 `met`，注记与答案一致，非漏译。
- P8（109–150）：109 lundi、110 Lyon、111 résultats、112 goûté、113 propose、114 aimé、115 jouent、116 écrit；117 B、118 A、119 C、120 B（irais）、121 A（semble）、122 B、123 A、124 B；125–129 A/B/A/A/A 与阅读短文一致；130–139 改写全对（futur proche、si + 未完成过去时、passé composé、Selon moi、subjonctif、déjà / plus vite / depuis / futur proche / encore）；配对 140–144（a sénateur / b vainqueur / c tirage / d vin chaud / e don）与印刷版 P8 的 a–e 定义逐字相符；对话 145 quelle heure、146 21 h 10、147 un téléphone、148 devant la、149 prime；150 开放题。
- 金句 8 句（P7 LES PHRASES DE LA SEMAINE）逐字出自本期 P1–P6 正文，8/8 核实（11 月 29 日橄榄球句 P1、12 月 5 日灯光节句 P3、四动词句 P1、VOL.8 句 P4、Mandy Goudal 句 P5、il est prévu 句 P6、si + 条件式句 P6、lumignons 句 P3）。
- 范文《Mon samedi 12 décembre》实测 97 词，在 80–100 词要求内。

### 2. 西班牙语讲解层逐项对照法语正文

- 全部 Nota 注释、词表、题干说明、家具字符串、P8 答案简析均为西班牙语，译文准确（抽查全部 6 组 gloss + 3 组词表 + 全部 P8 西班牙语注记，未见错译——除上述 Q72 注记一处目的地笔误）。
- 法语核心正文未动：freeze diff 新增 CJK 仅 U+3000 全角空格 26 个（讲解层分隔符）；removed 清单 442 条人工逐条审过，全部为讲解层/家具（法语注释、练习指示、栏头、页脚、P8 法语注记），无任何法语正文、标题、题干被删改；P4 `« Allez ! »` 等法语感叹句在版内 1:1 保留。
- `expl.py` 310 键、5 条冻结法语改写句（stem_e1–stem_e5）与核心一致；P8 E 节法语→法语改写与核心版一致。
- P8 注记 Q17、Q104 见上（法语动词形态教学内容，保留法语正确）；其余 pt 课程注记均已译成西班牙语。
- 徽章：`TEXTOS EN FRANCÉS　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES`；页脚：`Le Lucerna　SEMANARIO FRANCÉS VOL.7　TEXTO EN FRANCÉS　EXPLICACIONES EN ESPAÑOL`；P8 分隔符 `— PÁGINA N —`、页码行 `Página N de 8`，均与 `tables.py furniture es --target fr` 一致。

### 3. 日期星期（`date -d`，Europe/Paris）

全部核验通过：12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日；11-26 周四、11-29 周日、12-01 周二、11-22 周日、11-20 周五、11-28 周六、12-18 周五、12-20 周日、12-19 周六、12-24 周四、12-04 周五、12-06 周日、12-17 周四、12-03 周四、2027-01-02 周六、2027-01-03 周日、2027-01-04 周一、2027-02-06 周六、2027-04-18 周日、2026-10-23 周五、2026-11-04 周三、2026-11-18 周三、2026-12-02 周三、2026-10-10 周六、2026-11-30 周一。

### 4. 数字与事实抽查

- Smic：1 501,94 − 1 477,93 = 24,01 €；时薪 12,31 → 12,51 €；+5,3% 全年；三处（正文、LE SAVIEZ-VOUS、Q19）一致。
- 搜索量：3 600 对 110（约 32,7 倍，称 +3 200% 合理）；350 → 12 300（约 35 倍，称 +3 400% 合理）。
- 法甲积分 PSG 29、Paris FC 23、Marseille 21、Brest 21（P1 与 P4 一致）；9 场 33 球（P1 与 P4 一致）。
- 参议院票数：201–124（Sécu 一读）、194–119（预算收入）、115–1（10 月 23 日）、458–0（11 月 4 日），正文、日程表、答案三处一致。
- Miss France：31 人、12 月 12 日、Futuroscope、21 h 10、Mandy Goudal 38 岁（P3 与 P5 一致）；灯光节 27 件作品、2025 年超 200 万访客（P3 各处一致）；Star Academy 10 名学员、21 h 10（P5 各处一致）。

### 5. 8 版逐版看图（渲染成品 cards/*.png）

P1–P8 逐版目视：刊头、图片与图注、答案区在位，无溢出、无重叠、无压页脚、无细线穿字、无空白页；栏头出框扫查 0 flags；几何审计 0 flags。图片 6 张均在位且有目标语图说 + 出处（1920 年法国队、勃鲁盖尔、梅里爱、夏雷海报、利特雷版画、阿特热街景）。

### 6. 其他机械核查

- TO-FILL：SVG 内无字面 `TO-FILL` 字符串（grep 0 处）；VOL.8 指向 16 处，与核心版相同（填数轮 12-04–07 统一更新）。
- `.text.md` 含 Answers 附录（`RÉPONSES`，150/150 逐号齐全）；ABSTRACT.txt 一行西班牙语、无 ASCII 双引号，与 KIT 一致；`.text.md` 不含摘要节（与核心版导出器一致，摘要由 insert.py 从 ABSTRACT.txt 写进 md frontmatter，非本版缺陷）。
- P8 最小字号实测 print/web 均为 11.25pt（≥ 9.75pt 下限，达 SOP §1.1 目标）。
- print/web 文字层逐字节一致（各 105,217 字节，pdftotext 提取；KIT 所称 50,629 字节为另一口径的纯文本量，文字层完整无缺）。

## 门禁结果（独立重跑，全部工具输出存档于 scratch-fr-es-proof1/）

| 门禁 | 命令 | 结果 |
|---|---|---|
| freeze baseline | `tools/freeze.py baseline --build production/2026-w50/2026-w50-fr-es --core-svg …/svg` | **8/8 SVG 字节一致**（p1 cf376f06…、p2 1592eb13…、p3 d88b04f2…、p4 2399ba2e…、p5 4b6131b0…、p6 39c17ffe…、p7 c239107c…、p8 82074d29…，与 KIT 一致）；构建副本未改动已发 SVG |
| freeze diff | `tools/freeze.py diff --core-svg core-fr/svg --edition-svg …/svg` | 新增 CJK 仅 U+3000（26 个）；新增拉丁字符串 472 条均为西班牙语讲解层；removed 442 条逐条审过，全部为讲解层/家具 |
| p8 extract | `tools/p8.py extract --p8 …/p8-exercices.svg --total 150` | 印出注记集 **121/150**（parse: joined） |
| p8 compare | `tools/p8.py compare --core-p8 core-fr/svg/p8-exercices.svg --edition-p8 …` | **CLEAN**，missing=[]，extra_count=0，keydiff=[150]（Q150 开放题注记译成西班牙语，答案键本身为开放题，无实质差异） |
| occlusion audit | `tools/occlusion_audit.py …/svg` | **0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默） |
| overflow sweep | `sweep_text_overflow.py`（改扫本版，见 scratch-fr-es-proof1/sweep_fr_es.py） | **0 flags**（right>1890 或 y>2690）。注：原脚本硬编码 4 个 es 版，未覆盖本版；本轮用副本改扫 fr-es，0 flags |
| print/web 文字层 | `pdftotext -layout` 两版逐字节比较 | 一致（105,217 字节） |
| P8 最小字号 | PyMuPDF 实测 | print 11.25pt，web 11.25pt |

## 观察项（非阻塞，记入此处）

1. P6 民调数字无具名来源：正文称「Deux instituts disent la même chose pour la présidentielle de 2027：Marine Le Pen … 31–36 %，Jean-Luc Mélenchon … 17–19,5 %」，未点名机构。按 SOP §2.6 事实须有可核来源；但此为核心层已定稿内容（round3 零问题），fan-out 无权改动，记为观察，不计入本轮问题。
2. 部分 Nota/词表词未逐字出现在当版正文（如 P2 `revalorisation`、`coup de pouce`，P3 `couronne` 仅出现动词 `couronnera`，P4 `quintuplé`，P5 `nommé`，P3 词表 `défilé`、`écharpe`，P2 配对词 `se rétracter`、`la pluie verglaçante`）。此为核心层词表教学做法（教相关词不限于正文原词），核心 round3 已接受；fan-out 未新增、未改动任何法语词，记为观察，不计入本轮问题。
3. P5 右下角 LE DÉBAT 框以下留白较大（约 15% 版高），与核心版版式相同，非本版缺陷。
4. P3 栏头 `LYON　QUIZ DE LYON`（「LYON」+「QUIZ DE LYON」并列）略显重复，与核心版逐字相同，非本版缺陷。

## 修复后复校要求

1. 在核心层修 Q58 题干 + P4 辩论框（见 P0 修复建议），同步修 P8 答案注记 `58. Le Mans (…)`。
2. 在本版修 Q72 注记 `(Ir al cine)` → `(Ir al Futuroscope)`。
3. 整期重渲染后，按 SOP §8.4 从头再做一轮全量校对（本轮报告作废，不得沿用）；新一轮零问题才算定稿。
