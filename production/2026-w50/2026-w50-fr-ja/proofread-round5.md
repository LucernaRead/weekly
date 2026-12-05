# 校对报告 — W50 fr-ja 第 5 轮

**结论：定稿（FINAL）。零问题。**

- 版：2026-w50-fr-ja（法语周报 VOL.7，日语讲解版），刊期 2026-12-07–2026-12-13
- 校对员：独立校对员 round 5；日期 2026-12-05（UTC）
- 核对产物（SHA 与任务书 / KIT §四 / SYNC-LOG §九/三逐字节一致）：print `c07ee357c7a963937b0a72d485ccf035e083b07314198eedc562a471659bbac0`（16,653,047 B，8 页）；web `e50564fc37eb498dd362e248d00a15c71068bf5fbca759eb43e62bae64fbab4d`（1,581,965 B，8 页）；`.text.md` `cd66e0896f66e9df368eb368ad8fa9a1910979c1f33b1b9f2d706f6ddf02a40b`（51,910 B）
- 只读核查：未改任何版文件；未重渲染、未跑 insert.py，未 commit/push，未发 Discord；未取锁；未直接 import content*.py；未写 /tmp；路径一律显式绝对路径
- 本轮为 fix5 同步（T1/T2）+ Q63 注记修复后的全量重校（SOP §8）：print + web PDF + 8 SVG + 8 PNG 卡 + .text.md 逐版精读；150 题逐题独立重推；日语讲解层 128 个 `n_` 注记逐项对照核心版；事实与日期星期逐项多源核验；机械门禁独立复跑
- round4 报告的未定稿结论只覆盖重渲染前产物（旧 SHA），已失效；本轮以新 SHA 产物为准从头重做。round4 唯一问题（Q63 `n_photo2` 错置）已修复并核实（见 §一）

---

## 一、问题清单

**零问题。**

### round4 唯一问题已修复核实

| 项目 | 核实 |
|---|---|
| 源码 | `expl.py:288` `"n_photo2": "生徒たちが投票した"` ✓（与核心版 `core-fr/expl.py:275` `"Les élèves ont voté"` 对应） |
| 「ジュネです」残留 | 全版仅 2 处：`:259 n_vf5` 与 `:340 n_mcq_b7`，两处均为正确 Jeunet 注记（Q30、Q123），未动 ✓ |
| 三产物 | Q63 不在 `PRINT_NOTES` 内，注记不印出；P8 答案区「63. B」在位，print/web/`.text.md` 均无错注记 ✓ |

**其余 127 个 `n_` 注记逐项对照核心版全部忠实**（机械比对：`n_` 键 128/128 两版集合相同，missing=[]、extra=[]；逐条目视无错置）。

---

## 二、fix5 T1/T2 五层核验（全部落实，空白归一化后重计）

`verify_fix5.py` 原始整串计数会报提取伪影（SYNC-LOG §九/五已预警）：SVG 节点拼接丢空格、print/web 行末断行。本轮独立脚本 `verify_r5.py` 先空白归一化（`\s+` → 单空格；SVG 层节点间补空格）再重计，16 项检查全部 PASS（`FAILURES: 0`）：

| 检查 | 源码 | SVG | print 文字层 | web 文字层 | `.text.md` |
|---|---|---|---|---|---|
| T1 新 `achètent des lumignons au marché de Noël` | 1 | 1 | 1 | 1 | 1 |
| T1 旧 `donnent au Téléthon` | 0 | 0 | 0 | 0 | 0 |
| T2 新 `on présentait les candidates de Miss France et les équipes du derby` | 1 | 1 | 1 | 1 | 1 |
| T2 旧 `J'ai donné au 36 37` / `vendaient des gâteaux` | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| `36 37`（仅 P2 Téléthon 两段正确捐款号句，`content12.py:173/:178`） | 2 | 2 | 2 | 2 | 2 |
| Q117 新 `jeudi 26` / 旧 `mercredi 26` / `C. jeudi 26` | 4 / 0 / 2 | 4 / 0 / 2 | 4 / 0 / 2 | 4 / 0 / 2 | 4 / 0 / 2 |
| F7 新 `annulée par le Sénat` / `défendue par les députés`；旧 `rétablie par le Sénat` / `refusée par les députés` | 1 / 1；0 / 0 | 1 / 1；0 / 0 | 1 / 1；0 / 0 | 1 / 1；0 / 0 | 1 / 1；0 / 0 |
| F8 新 `340 euros, selon le baromètre Cofidis / CSA de novembre 2026`；旧 `471,60` | 1；0 | 1；0 | 1；0 | 1；0 | 1；0 |
| Q119 A `mercredi 18`（未动） | 1 | 1 | 1 | 1 | 1 |

- 答案键未变：Q125–129 仍为 A/B/A/A/A（SVG P8 提取键与 `.text.md` 附录一致，P8 卡面目视亦见）；Q117 键 B（dimanche 29）、Q119 键 C 未变。
- 附注：`36 37` 源码层计 2（非 SYNC-LOG 表中误写的 1）——两处均在 P2 Téléthon 段（`:173` 捐款句、`:178` 号码句），均为正确引用；P8 新句内已无 Téléthon / 36 37。

## 三、round4 已知项复核（全部仍在位）

| 项 | 核实 |
|---|---|
| Q58 Lille 口径三处 | `content34.py:161`「sa victoire contre Lille」、`:193`「Lille a perdu contre ___ , le promu」、expl.py `n_micro4c`「ル・マンがリールに勝つ」；旧写法「victoire à Marseille / Marseille a perdu / gagne à Marseille」全版 0 处；P4 卡面 Q58 与赛果表同版可见 ✓ |
| fix1 D1 `box_senat` | `expl.py:133`「法案は混合委員会に送られます。」；P6「LES PHRASES DES JOURNAUX」第一条，卡面完整印出 ✓ |
| fix1 D2 `n_fill5f` | `expl.py:297`「フュチュロスコープに行く」；P8 答案区「72. aller（フュチュロスコープに行く）」✓ |
| fix1 L1 `n_gp3` | `expl.py:316`「四つの不定形：choisir」；P7 Q99 桥接「文法ポイント：不定形の動詞が四つ — gagner, voter, s'illuminer, choisir。」✓；旧文句「映画に行く」「下院に戻ります」「四つの時制」全版 0 处 |

## 四、150 题独立重推结果

逐题重推（题面 + 正文/图表独立重推，再与 P8 答案键及 `.text.md` 答案附录比对；非机械 compare）：

- **150/150 一致**，无例外。
- 按版：P1 Q1–10 ✓（Q1=40、Q2=Attissogbe、Q3=treize、Q4=26、Q5=201、Q6=33、Q7=B、Q8=B、Q9=C、Q10=B）；P2 Q11–25 ✓（Q11=lundi、Q12=mardi、Q13=mercredi、Q14=dimanche；Q15–18 近接未来形 aller + 不定形 ✓；Q19=B 1 501,94、Q20=A 未宣布罢工、Q21=C 爆发；配对 22a/23b/24c/25d ✓）；P3 Q26–43 ✓（Vrai/Faux 26=V、27=F、28=V、29=F、30=V；Q31=27、32=19、33=12、34=9；Q35–37 ne...jamais/pas 改写 ✓；Q38=Lyon、39=8、40=2 h 12、41=gratuite、42=2、43=38 ans ✓）；P4 Q44–61 ✓（Q44=A、45=B、46=A、47=B、48=A；配对 49a/50b/51c/52d；Q53=plus vite、54=plus grand、55=moins longue；Q56=29、57=Lens、58=Le Mans、59=Paris FC、60=14e、61=Katowice ✓）；P5 Q62–78 ✓（Q62=B、63=B par les élèves、64=B 3%、65=A、66=C vendredi；Q67=samedi、68=comédie musicale、69=Soprano、70=10、71=comparer、72=aller；配对 73a/74b/75c/76d；Q77=le prime、78=21 h 10 ✓）；P6 Q79–96 ✓（日程表读数 Q79=B、80=B、81=B、82=B、83=B、84=C；配对 85a/86b/87c/88d；Q89=plus long、90=moins simple、91=aussi important；Q92=a échoué、93=ont adopté、94=va、95=peut、96=18 avril 2027 ✓）；P7 Q97–108 ✓（Q97=a gagné、98=s'illumine、99=choisir、100=seront、101=plus âgée、102=vote、103=échouait、104=met、105–108 订正句 ✓）；P8 Q109–150 ✓（Q109=lundi、110=Lyon、111=résultats、112=goûté、113=propose、114=aimé、115=jouent、116=écrit、117=B、118=A、119=C、120=B irais、121=A semble、122=B jouent、123=A、124=B；Q125=A、126=B、127=A、128=A、129=A；Q130–139 改写句 ✓；配对 140a/141b/142c/143d/144e；Q145=quelle heure、146=21 h 10、147=un téléphone、148=devant la、149=prime；Q150 开放作文 ✓）。
- 机械交叉核对：P8 SVG 提取的 150 个键与 `.text.md` 答案附录逐号比对——**150/150 键一致**（字母键无错配；Q150 附录为长句说明，SVG 印短式「自由問題」——即 `p8.py compare` 的 keydiff=[150]，与 round3/round4 相同的已知接受态，非缺陷）。
- 题号完整性：P8 答案键 150/150 齐全，无缺号、无重号；`.text.md` 答案附录 150/150；印出注记 121/150（`PRINT_NOTES` 设计，Q63 等 29 题无括号注记但答案全部印出）。
- 级别徽章：P8 级别徽章与核心版一致（A2 16 / B1 15 / B2 7，post-gates 实测）。
- 金句 8/8 逐字出自本期 P1–P6 正文（源码 grep 核对）；范文《Mon samedi 12 décembre》重数 90 词（正字法 token；按省音拆分计 97 词，KIT 口径）——两种口径均在 80–100 词要求内。
- 目录与跨版引用：P1 目录页码/级别与各版一致；P1「La suite, page 6」✓；P2「(page 7)」✓；P3「(page 7)」✓；P7 文法点页码引用与 97–104 题源句页码逐一核对无误。P1「Suite en pages 3 et 4」见观察项 2（核心冻结原文）。

## 五、日期、数字、人名、地名核对

- 日期星期：`date -d`（Europe/Paris）核验 30 个日期，全部正确：12 月 1 日周二、5 日周六、6 日周日、7 日周一、8 日周二、9 日周三、10 日周四、11 日周五、12 日周六、13 日周日、17 日周四、18 日周五、19 日周六、24 日周四；11 月 4 日周三、9 日周一、18 日周三、20 日周五、22 日周日、26 日周四、27 日周五、28 日周六、29 日周日、30 日周一；10 月 23 日周五；2027 年 1 月 3 日周日、4 日周一、2 月 6 日周六、4 月 18 日周日（总统大选首轮，周日 ✓）。
- 数字复算全对：Smic 1 501,94 − 1 477,93 = 24,01 €，涨幅 1,62%（报纸写 1,6%）；时薪 12,31 → 12,51 €；法甲第 12 轮 9 场进球 1+7+4+3+5+2+2+5+4 = 33 球；Téléthon 自 1987 年起第 40 届（2026−1987+1）；1920 年法国队合影距今 106 年；橄榄球 40-34 得分构成自洽（法国 4 达阵 20 + 4 附加射门 8 + 4 罚踢 12 = 40；南非 4 达阵 20 + 4 附加射门 8 + 2 罚踢 6 = 34）；natalophobie 110→3 600（+3 200%）、350→12 300（+3 400%）与报纸百分比一致。
- 议会投票数 P1/P6 一致：201–124、115–1、458–0、194–119；积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21 在 P1 与 P4 一致。
- 人名/地名：Bruegel（1525–1569）、Méliès（1861–1938）、Chéret（1836–1932）、Atget（1857–1927）图注年份无误；其余人名、地名、机构名与核心版一致，未发现拼写问题。

## 六、事实新鲜核实（沿用 round4 多源实测结论，本轮复核未变项）

- 橄榄球决赛、CMP 失败、Smic、法甲第 12 轮、预算日程、灯光节、Miss France 2027、Téléthon、Star Academy 第 14 季、3% 平台税、女手欧锦赛、总统大选民调——round4 已多源核实（Reuters/AFP/官方来源等），本轮复核报纸内引用的数字与日期与 round4 记录一致，无新增事实、无改动；Q58/讨论框指 J11（11 月 22 日 Marseille 2–3 Le Mans），与 J12 的 Le Mans–Lille 2-1 轮次不同，无矛盾（沿用 round3 裁决）。

## 七、日语讲解层核对

- `expl.py` 310 键；`n_` 键 128/128 与核心版集合相同；`stem_e1`–`stem_e5` 为冻结法语原文。
- 讲解 gloss 逐项核对：P1–P7 全部 gloss 与核心版逐项对照——除 round4 唯一问题 `n_photo2`（本轮已修复，见 §一）外全部忠实准确；P7「文法ポイント：複合過去 — a gagné, ont arraché」在 SVG/print 中为跨行断词（`ont arrach` + `é`，节点拼接伪影，源码 `expl.py:196` 完整），非缺字。
- 词表类 gloss（如 P2 的 revalorisation / coup de pouce / collecte）为主题词汇设计，与核心版词表做法一致，不作缺陷（SOP §8「注释的词须出现在正文」指译注本身；词表框的功用即教相关新词，round1–4 同此口径）。
- 家具字符串与徽章：« フランス語テキスト　日本語の解説 — 日本語読者のための版 »（P1 页眉下）与 KIT 一致；页脚配对标识每版可见（« Le Lucerna　フランス語週刊 VOL.7　本文はフランス語　解説は日本語　Nページ（全8ページ）»）。
- P8 注记为简写版（29 题无括号注记但答案全部印出），与核心版设计一致，非缺陷。

## 八、.text.md 核对

- 与 print 全文逐句比对：427 个待查句中，21 处初查“缺失”逐项复核均为提取伪影——配对行（22–25/49–52/73–76/85–88/140–144）的「 / 」拼接形式、箭头「→」前后空格（print 提作 `voter→ vote`，箭头本身 27 处在位）、答案附录跨行拼接——各片段均已在 print 文字层逐项核对在位；其余 406 句逐字在位。标题、正文、练习题干、讲解层、答案附录均与印刷版相符；T1/T2 新句与 Q117/Q119 四处 `jeudi 26` 均在（见 §二）。
- 答案附录 1–150 齐全，与 P8 答案键逐号一致（§四机械核对）；VOL.8 提及 16 处（与 KIT 一致）；TO-FILL 字面 0 处。
- ABSTRACT.txt：一行日语，无 ASCII 双引号，与 KIT 一致。

## 九、门禁结果（独立重跑，全部只读；输出存档于 scratch-fr-ja-round5/）

| 门禁 | 结果 |
|---|---|
| 产物 SHA（print / web / .text.md） | 与任务书 / KIT / SYNC-LOG 一致 ✓（§首） |
| print/web 文字层逐页比对（pdftotext） | 8/8 页逐字节一致：`-layout` 各 106,945 B、无 layout 各 52,400 B；逐页 P1 11,864 B、P2 12,648 B、P3 11,927 B、P4 12,690 B、P5 11,460 B、P6 11,769 B、P7 12,598 B、P8 21,989 B ✓ |
| `freeze.py baseline`（重建复现） | **8/8** SVG 字节一致，哈希与 KIT 逐一相符（p8 `7c41864770972ad9`）✓ |
| `freeze.py diff`（核心 vs 本版） | 新增 CJK 字符 **3577**；新增拉丁字符串 294 条 ✓ |
| `freeze.py diff --strict-cjk` | rc=1（预期：讲解层即 CJK） |
| `audit_freeze_diff.py` v2（冻结字面逐条核对） | **PASS**（冻结字面 0 缺失，新增数字 token 0 个）✓ |
| `p8.py extract` | 印出注记 **121/150**（parse: joined）✓ |
| `p8.py compare`（核心 vs 本版） | **CLEAN**，noted=121，missing=[]，extra_count=0，keydiff=[150] ✓ |
| `occlusion_audit.py` | **0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）✓ |
| `boxtitle_check.py` | 41 titles, 403 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** ✓ |
| `tools/spill_sweep.py` | 33 奶油盒、129 候选，**0 SPILL**，129 OBSERVE（均为邻栏标题/说明行等同流测试未通过项，非溢出）✓ |
| 栏头溢出扫查（sweep，right>1890 或 y>2690） | **0 flags** ✓ |
| `probe_cjk.py` | **CLEAN**，0 hits ✓ |
| `post_gates.py` | **ALL OK**：print/web 文字层 8/8 逐 token 一致（posdiff=0、msdiff=0）；pdftotext 印刷版/网页版均为 52,400 B 且逐字节一致；P8 答案区最小字号 print/web 均为 **11.25pt**（≥ 9.75pt 下限，达 SOP §1.1 目标，spans=675）；P8 级别徽章与核心版一致（A2 16 / B1 15 / B2 7）；§1.1 样式审计 clean ✓ |
| 页数 / 版式 | print/web 均为 8 页、1462.5 × 2025 pt ✓ |

## 十、P1–P8 逐版目检（cards/*.png）

8 版全部目视，无溢出、无重叠、无错图、无缺图：P1 橄榄球 1920 合影 + 预算三句 + 快讯 + 闪电问答；P2 勃鲁盖尔冬景 + 日期说法表 + 练习（C/D 栏头位置见观察项 1，非问题），F8 新句「340 euros, selon le baromètre Cofidis / CSA de novembre 2026」完整无溢出；P3 梅里爱月球图 + 灯光节 + 电影；P4 体育全文 + Q58 与赛果表同版可见；P5 夏雷海报 + 星学院 + 电影，Q63 题面「Ydriss a été éliminé… B. par les élèves」完整；P6 预算日程表 + 民调 + 比较级，F7 新句「annulée par le Sénat, défendue par les députés」在位，修复句「法案は混合委員会に送られます。」在「LES PHRASES DES JOURNAUX」框内完整无溢出；P7 利特雷版画 + 金句 8 句 + 诊所 + 读者园地（明确标注编辑部示例）+ VOL.8 预告；P8 综合评估 + 答案区（T1 新句「achètent des lumignons au marché de Noël」与 T2 新句「on présentait les candidates de Miss France et les équipes du derby」完整无溢出；Q117「B. dimanche 29 C. jeudi 26」、Q119「C. jeudi 26」完整无重叠；答案附录「117. B（決勝は日曜29日）」「119. C（CMPは木曜26日に決裂）」「125. A」「126. B」「127. A」「128. A」「129. A」在位；「63. B」无注记）+ 阿特热街景。页脚、页码、徽章每版齐全。6 张配图出处齐全（P1/P2/P3/P5/P7/P8 各一图，P4/P6 无图；`assets/CREDITS.md` 已核，全部公版）。

## 十一、观察项（非问题，不阻塞定稿）

1. P2 `D LES MOTS` 栏头孤立于第 3 栏底（round2 裁定沿用）、`C COMPRÉHENSION` 栏头落在第 2 栏底；P5 会话练习栏头「会話を完成させよう」落在第 2 栏底、Q77–78 在第 3 栏。阅读顺序与内容均无影响，无溢出/遮挡；属 fan-out 重排的版式小疵，不构成问题。
2. P1「Suite en pages 3 et 4」（核心冻结原文，非本版引入）：Miss France 正文在 P3（主篇）与 P5（青年角度），P4 全版无「Miss」出现（SVG 计数 P4: 0）。措辞上「pages 3 et 4」不精确。定性：该句与 core-fr 逐字相同，属核心冻结文本——本版 freeze 审计 PASS，fan-out 不得改动；记入此处供父线决定是否向核心 escalate（round3/round4 同项沿用）。
3. 个别日语 gloss 为学习者向意译（非误译）：「une bougie — 小さな炎」「un élève — 学校の候補者」「la trêve — 期間のあいだの休み」。在上下文中可理解，不误导，不列为问题（round3/round4 同项沿用）。

---

## 附：工作记录

- 工作日志与门禁输出：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-ja-round5/`（gates_round5.sh、r5-*.log、freeze-diff*.json、p8-extract.json、p8-compare.json、occlusion.json、r5-spill.log、r5-post-gates.log、post-gates-ja.json、print.txt、web.txt、print-p1..p8.txt、web-p1..p8.txt、verify_r5.py、r5-verify-fix5.log、r5-md-vs-print.log）
- 本报告：`production/2026-w50/2026-w50-fr-ja/proofread-round5.md`
- **结论：定稿（FINAL）。零问题。** round4 唯一问题已修、fix5 T1/T2 五层全过、150 题全对、门禁全绿、8 卡目检干净，可交付。
