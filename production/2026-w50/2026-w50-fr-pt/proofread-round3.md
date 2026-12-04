# W50 fr-pt 第三轮校对报告（proofread round 3，Q117 同步后重做）

- **版次**：2026-w50，刊期 2026-12-07–2026-12-13，VOL 7，fr-pt（法语正文 × 葡萄牙语讲解）
- **校对员**：round3（从头完整一轮，SOP §8.4；Q117 同步后重做）
- **日期**：2026-12-02
- **结论：未定稿**（1 项问题：F6，潜在未印出，与 round1 的 F3 同类）
- **核对对象**：Q117 同步新产物——print PDF `64e88711…` 11,030,614 B、web PDF `b8b37518…` 1,131,892 B、`.text.md` `f60d1c7d…` 50,436 B（指纹与 KIT §四逐项核实一致，见“文件指纹”）。round2 的定稿结论针对 Q58 同步产物（print `fba0f408…`），Q117 同步后已失效，由本报告取代。

## 校对范围与方法

- 通读 `2026-w50-fr-pt.text.md` 全文（1,099 行）、`expl.py` 全文、全部正文源码（`content12/34/56/7/8.py`、`bslib4.py`、`run.py`、`render.py`、`svglib.py`），并与 core-fr 逐文件 diff。
- 150 题逐题独立重推：登记表（源码 AST 有序解析，绝不 import content 文件）× P8 答案附录（.text.md）× P8 SVG 文本节点 × P8 print 文字层四方对照，再逐题对题干/正文/图表验算；29 条不印出注记逐项核对（查出 F6）。
- 8 张卡面逐张目检（`cards/p1-une.png` … `p8-exercices.png`）。
- 全部标准门禁只读重跑（freeze baseline/diff、p8 extract/compare、occlusion、boxtitle_check、spill_sweep、print/web 文字层比对、P8 最小字号、SHA）。
- 全部日期与星期 `date -d`（Europe/Paris）核实；headline 事实独立外部新鲜核实（橄榄球决赛、法甲 J12、Smic、预算各轮投票、Miss France、Star Academy）；葡语讲解层逐项核查；冻结差分逐串分类审计（474 增 / 430 减全量）。
- 门禁日志与解析脚本存档：`hidden_files/w50/scratch-fr-pt-round3-q117/`（`gates-round3.log`、`freeze-diff-r3.json`、`freeze-added-removed-r3.json`、`p8-compare-r3.json`、`p8-extract-r3.json`、`occlusion-r3.json`、`boxtitle-r3/`、`spill-r3/`、`print-r3.txt`、`web-r3.txt`、`print-r3-layout.txt`、`web-r3-layout.txt`、`rederive3.py`、`rederive3.log`、`registry-parsed-r3.json`、`keys-appendix-p8-r3.json`）。

## 问题清单

### F6 — Q63 注记 `n_photo2` 张冠李戴（潜在，未印出）

- **位置**：`expl.py:288`，Q63 的注记值；登记于 `content56.py:27`（`f.ex("B1", "单选", "B", E["n_photo2"], "Ydriss a été éliminé... A. par le public　B. par les élèves　C. par les professeurs")`）。
- **本版写法**：`"n_photo2": "É Jeunet"`。
- **为什么是错的**：Q63 问 Ydriss 如何被淘汰，答案 B「par les élèves」（学员投票 4–2 保 Brieuc，Ydriss 出局）；「É Jeunet」说的是电影导演，属于 Q123（« Changer l'eau des fleurs », c'est... A. un film de Jeunet），Q123 的注记 `n_mcq_b7` 已是正确的 `"É Jeunet"`。同组其余四条注记均与其题一一对应（n_photo1→Q62 周六、n_photo3→Q64 3%、n_photo4→Q65 Soprano et Angèle、n_photo5→Q66 周五），只有 n_photo2 错位，属复制粘贴 slip。
- **为什么是潜在**：Q63 不在 `content8.py:14` `PRINT_NOTES`（121 项印出集）内，P8 只印 `63. B`，无注记；print/web 文字层与 P8 卡面均无此句。当前成品未印出错误。
- **仍列为问题**：与 round1 F3（`n_gp3` "quatro tempos"，已修）同一类——讲解层的值本身是错的；一旦 PRINT_NOTES 设计变动即会印错。29 条不印出注记已逐项核对，只有这一条错。
- **根源在核心**：core-fr `expl.py:275` 同样是 `"n_photo2": "C'est Jeunet"`，属核心层错误、fan-out 继承（与 F3 的核心 "quatre temps" 同源）。本版修复须同步修核心，请协调员处理核心侧。
- **修复指向**：本版 `expl.py` 的 `n_photo2` 改为 Q63 正确注记，例如 `"Os alunos votaram"`（核心对应改为 `"Les élèves ont voté"`），然后重渲染 + 按 SOP §8.4 重新完整校对。

## 重点复核：Q117 五层核验

| 层 | `mercredi 26` | `jeudi 26` | 备注 |
|---|---|---|---|
| 源码 `content8.py` | 0 | 2 | Q117:101 + Q119:103（Q119 本已正确） |
| SVG `p8-exercices.svg` | 0 | 2 | Q117 与 Q119 各一处 `C. jeudi 26` |
| print 文字层 | 0 | 4 | P1 导读 `jeudi 26 novembre`、P6 正文、Q117、Q119 |
| web 文字层 | 0 | 4 | 同 print |
| `.text.md` | 0 | 4 | L41（P1 导读）、L105（P6）、L989（Q117）、L993（Q119） |

- 答案键不动：117 仍为 B（`dimanche 29`，登记表第 117 项 level A2 / key B）；Q119（:103，`C. jeudi 26`，B1 键 C）未动；Q119 A `mercredi 18` 正确（11 月 18 日确为星期三），未动。
- 事实依据：`TZ='Europe/Paris' date -d 2026-11-26` → Thursday；26 日确为星期四。
- P8 卡面目检：Q117 `A. dimanche 22　B. dimanche 29　C. jeudi 26`、Q119 `A. lundi 16　B. mercredi 18　C. jeudi 26` 清晰在位；附录 `117. B (Final domingo, dia 29)`、`119. C (A CMP fracassa quinta-feira, 26)` 正确。

## 重点复核：Q58（Lille 版，按任务裁决，不重议，只核实在位）

| 处 | 源码 | SVG | print 文字层 | web 文字层 | .text.md | 结果 |
|---|---|---|---|---|---|---|
| P4 LE DÉBAT 框 | `content34.py:161` `après sa victoire contre Lille` | p4 恰 1 处 | 1 处 | 1 处 | 1 处 | ✅ 在位 |
| Q58 题干 | `content34.py:193` `Lille a perdu contre ___ , le promu.` | p4 恰 1 处 | 1 处 | —（同 print） | 1 处 | ✅ 在位 |
| P8 答案 58 注记 | `expl.py:283` `Le Mans vence o Lille` | p8 恰 1 处 | 1 处 | 1 处 | 1 处 | ✅ 在位 |

- **旧 Marseille 写法 0 残留**：`victoire à Marseille` / `Marseille a perdu` / `vence em Marselha` / `gagne à Marseille` / `gagne contre Lille` 五项，在源码、8 张 SVG、print/web 文字层、`.text.md` 中均为 0 处。残留的 `Marseille` 全部为正当内容：J12 赛果 `Auxerre – Marseille 0-2`、积分 `Marseille 21`、J14 赛程 `Lyon – Marseille`、Q46 选项 B。
- **事实新鲜核实（本轮独立多源）**：J12，2026-11-28（周六），Le Mans 2–1 Lille（Mafouta 45e+2、Ueda 61e、Rabillard 88e；pari-ligue1.fr；universdusport.fr；Transfermarkt；theScore）。另：J11 马赛 2–3 Le Mans 亦属实（上周），Lille 版与本期 J12 赛果表一致。
- **三处互洽且与本期 J12 赛果表一致**：P4 正文 `Le Mans – Lille 2-1, le promu continue de surprendre`；Q58 答案键仍为 Le Mans（未动）。

## 重点复核：fix1 五项逐项落地（重验）

| 项 | 源码 | SVG | PDF 文字层 | 卡面 | 结果 |
|---|---|---|---|---|---|
| F1 `box_senat` | `expl.py:133` `O texto vai para a comissão mista.` | p6 SVG 命中 | print 文字层命中 | P6 框内完整（`« Le texte part en commission mixte. » — O texto vai para a comissão mista.`） | ✅ 落地 |
| F2 `n_fill5f` | `expl.py:297` `Ir ao Futuroscope` | p8 SVG 两节点拆分（见观察） | print 文字层 `72. aller (Ir ao Futuroscope)` | P8 答案 72 可见 | ✅ 落地 |
| F3 `n_gp3` | `expl.py:316` `quatro infinitivos: choisir` | 不印出（按设计） | 0 残留 | P7 gp3 讲解 `quatro verbos no infinitivo` 正确 | ✅ 落地 |
| F4 badge | `expl.py:18` 尾句 `… LEITORES PORTUGUESES` | p1 SVG 实测右缘 1396.3px | print 文字层全句 | P1 末字 S 完整可见 | ✅ 落地 |
| F5 `head_lire` | `expl.py:74` `LIRE LE CALENDRIER　CALENDÁRIO` | p6 SVG 两段 x=88.0/366.5 | print 文字层命中 | P6 栏头完整、无重叠 | ✅ 落地 |

- **F1**：旧句 `O texto volta à Assembleia.` 在 expl.py、全部 SVG、PDF 文字层 0 残留。g6（`expl.py:47`，nouvelle lecture 语境）与 date_7（`expl.py:118`，`a Sécu volta à Assembleia`）的同句未动，语境正确，卡面 P2/P6 均可见且正确。
- **F2**：旧句 `Ir ao cinema` 全卷 0 残留（`cinema` 一词仅见于 P2/P3/P5 电影栏目正文，属正文内容）。
- **F3**：`quatro tempos` 全卷 0 残留。
- **F4**：Newsreader-Regular 16pt 实测——badge 两段右缘分别为 735.3px 与 **1396.3px**，距右侧 CETTE SEMAINE 侧栏左缘 1439.5px 有 **43.2px 余量**；P1 卡面目检末字 `S`（PORTUGUESES）完整、清晰、无遮挡。
- **F5**：栏头右缘 **528.1px**（round2 实测，本轮卡面复核一致），P6 卡面目检栏头完整、无重叠、无截断。

## 门禁结果（2026-12-02 只读重跑）

| 门禁 | 结果 |
|---|---|
| freeze baseline（core-fr 重跑） | **8/8** SVG 逐字节一致；core 完整性复核通过 |
| freeze diff（core vs 本版） | rc=0；每页增/减：p1 +32/−23、p2 +53/−44、p3 +43/−39、p4 +56/−43、p5 +42/−35、p6 +39/−32、p7 +48/−34、p8 +207/−195；新增拉丁串 472（均为葡语讲解层）、新增 CJK 41 个全为 U+3000；移除串 430 已逐条审计（见下节） |
| p8 extract（--total 150） | 注记集 **121/150**（parse: joined，与设计一致） |
| p8 compare（vs core P8） | **CLEAN**：noted 121 vs 121，missing=[]，extra_count=0，keydiff=[150]（Q150 开放题，core 法语键 vs 本版葡语键，预期差异） |
| occlusion_audit.py | 自检通过（6 类阳性对照全触发，干净对照静默）；本版 **0 flags** |
| boxtitle_check.py | 40 titles、278 body lines，**0 DEFECT、0 OBSERVE**、0 marginal |
| spill_sweep.py | 33 boxes、112 candidates，**0 SPILL**（112 OBSERVE，均非溢出） |
| print/web 文字层 | `pdftotext` 各 **50,728 字节，逐字节一致**（`cmp` 通过）；`-layout` 版各 **106,471 字节，逐字节一致**；两版各 8 页 |
| P8 最小字号（PyMuPDF，双 PDF） | 506 个 span，最小 **11.25pt**，低于 11.25pt 者 0，低于 9.75pt 者 0——符合 SOP §1.1 目标值 |
| TO-FILL / `·` / VOL.8 | print 文字层 TO-FILL 0 处；`·` 0 处；VOL.8 提及 16 次（与 KIT 一致） |
| 唯一构建警告 | `HEAD TOO WIDE [P6-ex]` 已裁定非缺陷（见 F5 实测） |

### 冻结差分审计（本轮独立重做）

- **新增串 474**：472 条拉丁串全部为葡语讲解层字符串或其换行片段（含 P8 答案行“键 + 注记”组合行、"Nota — " 前缀 + 词条组合行、`Página N de 8` / `— Página N —` 家具模板代入行）；含数字的 added 串已逐条核对，全部为葡语日期/页码/注记数字，与法文正文一致，无新增法语事实、无核心报以外事实；另 2 条为纯 U+3000 分隔串。
- **移除串 430**：316 条在 core `.text.md` 中逐字命中，全部为法语讲解层/家具串（P8 法语注记、词条、栏头、页脚 `Page N sur 8`、练习指令、日期行、读者园地、下期预告）；8 条为 `HEBDOMADAIRE FRANÇAIS VOL.7`（各页刊头家具行，SVG 节点拼接形态，本版对应 `SEMANÁRIO FRANCÊS VOL.7`）；其余 145 条为 <20 字符的短片段，已逐条列出核对——全部为栏目名（`Culture` / `Sport` / `Jeunesse` / `Actualité` / `La langue`）、`Page N sur 8`、`TEXTE EN FRANÇAIS`、`NIVEAU A2/B1/B2`、练习动词（`Associez` / `Complétez` / `Réécrivez` / `Corrigez`）、词条/注记换行尾、P8 注记片段，**无一条是冻结法文正文被移除**。正文抽查（12 句标志性正文句在 print 文字层逐句命中）与 `content*.py` 与核心逐字节一致（仅两处已记录字号补丁）双重佐证。
- **与 Q58 同步后差分对比**：p8 增减（+207/−195）与 round2 一致；唯一变化在 p8 恰为 Q117 同步所致——新增串换入 `C. jeudi 26`、换出 `C. mercredi 26`（与 SYNC-LOG §五的 pre/post freeze diff 一致）。全部变化均在 Q117 一处之内，无其他改动。

## 150 题重推（三方对照 + 逐题验算 + 不印出注记审计）

- **登记表解析**：源码 AST 有序解析（`.ex()` 调用 + `match_set()` 键表 + `reg_ex` 列表推导 + 数据表 for 循环，绝不 import content 文件）：**150 项**，分级 A2 52 / B1 75 / B2 23，按文件 content12 25（P1 10 + P2 15）/ content34 36（P3 18 + P4 18）/ content56 35（P5 17 + P6 18）/ content7 12 / content8 42，与 KIT 一致；编号连续 1–150，无缺重；唯一 None 键为 Q150（开放题，`E["writing_key"]` 表达式，预期）。
- **登记表 × .text.md 附录**：**150/150 一致，0 不符**（Q150 除外，登记表键为表达式、附录作开放题葡语说明，属预期形态，p8 compare keydiff=[150] 同理）。
- **登记表 × P8 SVG 文本节点**：150 项逐项定向核对，**0 缺失**（`N. <key>` 逐项在答案区命中，含换行拆分情形）。
- **登记表 × P8 print 文字层**：140 项直接解析命中；缺失 10 项（13/19/61/68/71/90/99/115/131/135）与 round2 完全相同，逐项在 P8 SVG 文本节点核实均为换行/分词假象——`13. mercredi`、`19. B`、`61. Katowice`、`68. comédie musicale`、`71. comparer`、`90. moins simple`、`99. choisir`、`115. jouent`、`131. Si tu venais samedi…`、`135. Regarder une finale…` 全部在位且键正确；另 3 项胶合（18/25/98）亦为分词假象，键均正确。
- **上一任 round3 脚本问题说明**：上一任 10:56 的 `rederive.log` 报 141 项“registry-vs-appendix 不符”——本轮复现并定位为脚本 bug：元组赋值 `n, a = r["n"], app_keys_a.get(n)` 右侧先求值，用的是上一轮循环的 `n`，致全部比对错位一位；另其 print 文本标记含 U+3000 而 pdftotext 输出为空格，致 `split(marker)` 越界崩溃。本轮 `rederive3.py` 已修正两处（分开赋值；标记空格归一化），重跑结果 0 不符。141 项不符是脚本假象，不是成品缺陷。
- **29 条不印出注记逐项审计**（PRINT_NOTES 外的 29 项：1/2/11/16/18/23/24/25/27/29/35/36/37/39/48/49/50/51/52/63/73/74/75/76/85/86/88/98/99）：28 项与其题干逐项对应正确；仅 Q63 的 `n_photo2` 错位 → F6。另：`n_gp2` "s'illuminer: brilhar" 为可接受译法（与 P7 gp2 "encher-se de luz" 同义不同表述），不列为问题。
- **逐题验算（全部重推，无答案键错误）**：
  - P1（1–10）：40、Attissogbe、treize、26、201、33、B、B、C、B；Q10 B = 13e journée 4–6 déc ✓。
  - P2（11–25）：星期 lundi/mardi/mercredi/dimanche 与 7/8/9/13 déc 配对经 `date -d` 核实；15–18 未来最近时正确（va augmenter / allons fêter / vas prendre / allez visiter）；19 B（1 501,94 €）、20 A、21 C；22–25 配对 a/b/c/d 与选项顺序逐项核对一致。
  - P3（26–43）：26 Vrai、27 Faux（4 日开幕为假）、28 Vrai、29 Faux（火炬上山为 8 日）、30 Vrai；31–34（27/19/12/9）；35–37 否定句正确（ne…jamais / ne…pas，de 的用法正确）；38 Lyon、39 8、40 2 h 12、41 gratuite、42 2、43 38 ans ✓。
  - P4（44–61）：44 A（40–34）、45 B（5 球）、46 A（PSG）、47 B（周六德比）、48 A（波兰）；49–52 配对 a/b/c/d 与选项顺序一致；53 plus vite、54 plus grand、55 moins longue；56 29、57 Lens、58 Le Mans（Lille 版，见上）、59 Paris FC、60 14e、61 Katowice ✓。
  - P5（62–78）：62 B（周六）、63 B（学员投票淘汰）、64 B（3%）、65 A（Soprano 与 Angèle）、66 C（11 日为周五）；67 samedi、68 comédie musicale、69 Soprano、70 10、71 comparer、72 aller；73–76 配对 a/b/c/d 一致；77 le prime、78 21 h 10 ✓。
  - P6（79–96）：79 B（23 oct 驳回）、80 B（458–0）、81 B（18 nov）、82 B（9 déc）、83 B（26 nov）、84 C（18 avr 2027）；85–88 配对 a/b/c/d 一致；89 plus long、90 moins simple、91 aussi important；92 a échoué、93 ont adopté、94 va、95 peut、96 18 avril 2027 ✓。
  - P7（97–108）：97 a gagné、98 s'illumine、99 choisir、100 seront、101 plus âgée、102 vote、103 échouait、104 met；105–108 改错句（a gagné / vote / vote / samedi 5 décembre）✓。
  - P8（109–150）：109 lundi、110 Lyon、111 résultats、112 goûté、113 propose、114 aimé（avoir + 过去分词、宾语在后无配合）、115 jouent、116 écrit；117 B、118 A、119 C、120 B（irais）、121 A（semble）、122 B（jouent）、123 A、124 B；125 A、126 B、127 A、128 A、129 A；130–134 完成句（futur proche / si+imparfait / passé composé / Selon moi / subjonctif）✓；135–139 改写句 ✓（136 比较级倒置正确：`Il court plus vite que son frère.`）；140–144 配对 a/b/c/d/e 与选项顺序一致；145 quelle heure、146 21 h 10、147 un téléphone、148 devant la、149 prime；150 开放题 ✓。
- **未发现答案键错误。**

## 日期星期核实（`date -d`，Europe/Paris）

全部配对一致：2026-11-22 周日（J11）、11-26 周四（CMP 失败）、11-20 周五（欧国联抽签）、11-28 周六（Star Academy prime、Le Mans–Lille）、11-29 周日（橄榄球决赛）、12-01 周二（Smic 上调）、12-02 周三（Astérix 上映）、12-03 周四（女手欧锦赛开幕）、12-04 周五（Téléthon 首日）、12-05 周六（灯光节开幕/Star Academy prime）、12-06 周日、12-07 周一、12-08 周二、12-09 周三（参议院投票/电影上映）、12-10 周四、12-11 周五（Star Academy prime）、12-12 周六（Miss France）、12-13 周日、12-17 周四（预算最后期限）、12-18 周五（手球半决赛）、12-19 周六（学校假期首日）、12-20 周日（手球决赛）、12-24 周四（圣诞市场末日）、2027-01-02 周六、01-03 周日（法甲复赛周末）、01-04 周一（假期末日）、2027-02-06 周六（法国–威尔士）、2027-04-18 周日（总统大选首轮）、2026-10-23 周五（议会驳回）、11-04 周三（预算驳回）、10-10 周六（Star Academy 开播）。

## 事实核查（本轮独立外部新鲜核实）

- **橄榄球决赛**：2026-11-29 周日 Twickenham，法国 40–34 南非，首届 Nations Championship 决赛；Attissogbe 终场哨后绝杀（84e，第二球），法国末段 13 打 15，半场 20–3，法国 4 达阵对 4 达阵、4 罚踢对 2 罚踢，79 分钟时 33-34（78e 罚踢后），周一登顶世界第一；“首个世界大赛冠军”（此前三次世界杯亚军）（Reuters 经 Boursorama；Orange Sports；sportradar；itsrugby；Wikipedia）。本刊全部写法一致。
- **法甲 J12**：11-27–29，9 场 33 球，无平局；Brest–Paris FC 1-0、Angers–Lens 2-5（Sima 独进 5 球，43e/64e/70e/76e/81e）、Le Havre–Strasbourg 1-3、Le Mans–Lille 2-1（Mafouta 45e+2、Ueda 61e、Rabillard 88e）、Nice–Troyes 4-1（Wahi 帽子戏法）、PSG–Lorient 2-0、Auxerre–Marseille 0-2、Toulouse–Rennes 3-2、Lyon–Monaco 1-3；积分 PSG 29、Paris FC 23、Marseille/Brest/Lille 21（pari-ligue1.fr；universdusport.fr；sportradar；Transfermarkt；theScore）。本刊全部写法一致；进球算术 1+7+4+3+5+2+2+5+4=33 ✓。
- **Smic**：自 2026-12-01 起 +1.6%（2026-11-09 社会会议后宣布；2026-11-25 第 2026-1082 号法令）；净月薪 1 501,94 €（原 1 477,93 €，+24,01 €）；时薪毛额 12,31 → 12,51 €；2026 年内第 3 次上调（service-public.gouv.fr；LégiSocial；多源）。本刊全部写法一致；P1/P2 “passe 1 500 euros”后紧跟精确值 1 501,94 €，为四舍五入表述，非错误。
- **预算**：社保预算参议院 2026-11-18 通过，201–124，15 票弃权；国民议会 2026-10-23 否决社保收入部分，115–1；混合委员会 2026-11-26（周四）失败（7 名众议员 + 7 名参议员，不到 1 小时），50 天期限于 2026-11-26 午夜到期；文本自 2026-12-07（周一）起回议会二读（11-30 当周先过委员会）；预算收入部分参议院 2026-11-29 通过，194–119；议会 2026-11-04 否决预算收入部分，458–0；参议院全体庄严投票 2026-12-09（周三，16 h 30 后）；最后期限 2026-12-17（周四）午夜；49.3 / 政令未排除（nosparlementaires.fr；Public Sénat 经多源；bonjoursenior.fr；mafrance2027.com）。本刊全部写法一致。
- **Miss France 2027**：2026-12-12（周六），Arena Futuroscope，31 名候选人，TF1 21 h 10，Jean-Pierre Foucault 主持、Thierry Baumann 搭档，主题 « Les Miss et la mode »，Hinaupoko Devèze（Miss France 2026）加冕继任者；Mandy Goudal（Poitou-Charentes）38 岁、两个孩子的母亲、最年长选手；Marie Villez（Picardie）文化常识 16.5/20（Wikipedia；coulisses-tv.fr；clsnews.fr；ffeminin.com）。本刊全部写法一致；“Foucault 第 32 年主持”承接 round2 已核实（本轮未重查，见“未独立复核项”）。
- **Star Academy S14**：2026-10-10（周六）开播，Mosimann 总监、Vianney 教父、Nikos Aliagas 主持；11 月 28 日 prime des face-à-face 后剩 10 名学员：Ydriss 淘汰（公众救 Mélina，导师一致救 Leeloo，学员 4–2 投 Brieuc 胜 Ydriss）；Cameron 凭 "Couleur menthe à l'eau"（Eddy Mitchell）击败 Félix 获豁免，2026-12-05（周六）21 h 10 开场 prime（音乐剧主题，嘉宾 Soprano 与 Angèle）；下一场 prime 破例于 2026-12-11（周五）（mradio.fr；trenddigest.com；kingofgeek.com；karlobag.eu）。本刊全部写法一致。
- **其余事实（承接 round1 2026-12-01 与 round2 2026-12-02 多源核实，核心冻结未变）**：3% 平台税（参议院 11-26 投票，Vial 修正案）、Téléthon 第 40 届（12-04–05，Patrick Fiori，36 37）、女手欧锦赛（12-03–20，卡托维兹赛程）、12-09 上映影片、民调（Ifop 11-18 / Elabe 11-14；Le Pen 31–36%、Mélenchon 17–19.5%）、法国–威尔士 2027-02-06、欧国联抽签 11-20、斯特拉斯堡圣诞市场 11-27–12-24、里昂灯光节（12-05–08，27 件作品，免费）、Astérix 12-02 上映。本轮未发现与之矛盾的新证据。
- **葡语讲解层引入的新事实**：无——全部注记只复述法文正文已有的数字/日期/事实，未引入核心报以外事实（逐项核对 expl.py 全文）。

## 葡语讲解层逐项核查（expl.py 全文）

- 全部注记（`n_*` 共 150 题对应项）与题干/正文逐项对照：除 F6（Q63 `n_photo2`）外，无错译、无张冠李戴。星期注（`n_lundi7` 等）、数字注（`n_comp1` 1 501,94 €、`n_micro6b` 194-119、`n_chart*` 时间线）、语法注（`n_gp*`、`n_futur*`、`n_e*`、`n_d*`）、配对注（`m_*` 字母与选项顺序一致）全部正确。
- 词表三组（节日/足球/电视）与图注、注释逐项对照，词义正确；`une bougie — uma chama pequena`、`une étoile — um astro que brilha` 为该词表一贯的描述性写法，非误译。
- 家具串与 `tools/tables.json` pt 模板一致（badge 已同步缩短，见 F4）；`page_line` 渲染为 `Página N de 8`；`head_avous` tu 式与同级惯例一致；`head_foot` / `head_opinion` / `head_sortir` / `head_3dates` / `head_comp6` 留法文，为 fan-out-B 既定惯例，非缺陷。
- `bridge_trains` 为定义未用的闲置键，无印出影响。
- 金句 8 句逐字出自本期 P1–P6 正文（与正文逐字比对，页码标注 gp1 P1、gp2 P3、gp3 P1、gp4 P4、gp5 P5、gp6 P6、gp7 P6、gp8 P3 全部正确）。
- P8 E 节改写句 `stem_e1`–`stem_e5` 为冻结法语原文，与核心版逐字一致。
- 范文《Mon samedi 12 décembre》97 词（空格分词计数），在 80–100 词要求内。
- ABSTRACT.txt：一行葡萄牙语，无 ASCII 双引号，内容属实（"Os Bleus campeões 40-34, o orçamento sem acordo, a Festa das Luzes de Lyon, a Miss França e o 40.º Téléthon … 150 exercícios, A2–B2, 7–13 de dezembro de 2026"）。

## 卡面目检（8 张）

- **P1**：干净；badge 末字 S 完整可见（见 F4）；刊头、头条、1920 年法国队合影 + 图注、侧栏、目录、QUIZ 均无溢出/重叠。
- **P2**：干净；Bruegel 图 + 图注无误；日期表星期/日期配对与正文一致；练习区无压页脚。
- **P3**：干净；Méliès 图 + 图注无误；ZOOM/DATES 框内文字完整。
- **P4**：干净；Q58 题干 `Lille a perdu contre ___, le promu.` 与 LE DÉBAT 框 `après sa victoire contre Lille` 清晰；J12 赛果表完整；两框无重叠。
- **P5**：干净；Chéret 海报 + 图注无误；Q63 题干与 Q72 题干 `au Futuroscope` 清晰。
- **P6**：干净；F1 新句在 LES PHRASES DES JOURNAUX 框内完整；F5 栏头完整、无重叠；日历表数字与正文一致。
- **P7**：干净；gp3 讲解 `quatro verbos no infinitivo` 正确；金句与诊所区无溢出；读者园地示例标注明确（“Exemple de la rédaction”+ 葡语披露）。
- **P8**：干净；答案附录清晰，58/72/117/119 答案可见；范文完整；Atget 图 + 图注无误。
- P2–P8 无溢出、无重叠、无页脚侵入。

## 交叉引用与一致性

- 目录页码：p.2 Smic、p.3 Lyon、p.4 rugby、p.5 Star Academy、p.6 CMP、p.7 mots nouveaux、p.8 exercices，全部与实际版面一致。
- 文内指引：P1「La suite, page 6」（预算→P6）、「Suite en pages 3 et 4」（Miss France→P3/P4）、「ver página 4」（橄榄球→P4）；P2「page 7」（读者园地→P7）；P7 金句页码标注全部正确。
- VOL.7 期号、刊期 7–13 déc. 2026、150 题、A2–B2 分级在刊头/页脚/摘要三处一致；ABSTRACT.txt 一行葡萄牙语、无 ASCII 双引号、内容属实。
- 与 core-fr 的源码 diff：`content*.py` 仅两处已记录的字号补丁（`content56.py` head_lire 25→22pt；`content7.py` head_outils 27→24pt）；`content8.py` 与核心逐字节一致（Q117 同步后）；`bslib4.py`、`run.py` 相同；`render.py` 仅 BASE 路径与 PDF 名；`svglib.py` 仅 `_D5_READER = "latin"`；其余法文正文冻结一致。

## 观察项（非缺陷）

- F2「Ir ao Futuroscope」在 P8 SVG 内被拆成两个 text 节点（`Ir ao` / `Futuroscope)`），故 pdftotext 精确短语命中为 0；但「Futuroscope」在 SVG 内 1 处、`.text.md` 内 1 处、print 文字层 `72. aller (Ir ao Futuroscope)` 完整。属渲染换行，非缺陷。
- L1「quatro infinitivos」仅在源码（`n_gp3` 为 29 条不印出注记之一，P8 长度规则不印出）；P7 gp3 讲解本身正确。非缺陷。
- Q55/Q90/Q91 比较级题干括号内给出比较词（`(moins)` / `(aussi)`）：属练习支架设计（前题自由填、后题给提示），两轮前例一致，答案本身正确，不列为问题。
- P8 印出注记 121/150 为 PRINT_NOTES 设计，与核心版一致，非缺陷。
- 写作题 Q150 开放键为葡语说明，属预期形态。
- Q53/Q89–Q91 比较级练习的“更快/更长/更简单”取值为语言练习的比较形态，非事实断言，不列为问题。

## 核查通过、不列为问题（裁决项）

- Q58 正确（Lille 版；按任务裁决不重议；事实与 J12 赛果表一致，见上）。
- Q117 正确（`jeudi 26`，五层核验通过；答案键 B 未变；Q119 未动）。
- `expl.py:47` g6 与 `:118` date_7 中的同句为正确语境（nouvelle lecture = 回到议会重审），未动且正确。
- `n_gp3` 注记按 PRINT_NOTES 设计未印入 P8（99 不在 121 印出集内），源码值已修。
- P6-ex 栏头「HEAD TOO WIDE」已裁定非缺陷（右缘 528.1px，距芯片 10.4px，卡面目检通过）。
- `n_gp2` "s'illuminer: brilhar" 与 P7 "encher-se de luz" 同义不同表述，非误译。
- F4 badge 已修复（右缘 1396.3px，余量 43.2px，卡面末字完整）。

## 未独立复核项（承接核心第 1–5 轮校对与 round1/round2，未在本轮重新查证，不列为问题）

"natalophobie" 谷歌趋势研究的具体数字（+3 200%、3 600 对 110 次搜索、67 种表述、+3 400%、自 11 月起 +340%）；CGT 罢工预告 10-08–12-15；学校假期 12-19–01-04；Foucault 第 32 年主持；Astérix《Le Royaume de Nubie》 avant-premières 80 000 观众（11-22）；Bruegel 1565 / Méliès 1902 / Chéret / Littré / Atget 图片出处（公共领域，见 CREDITS.md）。如需追查，请协调员另派。

## 文件指纹（2026-12-02 实测，与 KIT §四一致）

| 文件 | 大小 | SHA-256 |
|---|---|---|
| print PDF `La-Lucerna-VOL7-fr-pt.pdf` | 11,030,614 字节，8 页 | `64e887116dec76bf75f2295308c4f7b224c4e9af48472924427c7a07ffab57af` |
| web PDF `La-Lucerna-VOL7-fr-pt-web.pdf` | 1,131,892 字节（<7 MB），8 页 | `b8b37518030c09c9caa3d2d172d9d42fa8f8352e8d8a33ca6cac9390af25b9ad` |
| `.text.md` | 50,436 字节 | `f60d1c7db18b4a80fa2a99dd17da55e4d89b61bc99f4aa5c7df6e848f4317df4` |
| SVG | p1 `93aba1aa…`、p2 `6638714d…`、p3 `f953bd42…`、p4 `91e197e2…`、p5 `3e521911…`、p6 `4d266248…`、p7 `b3f89eb5…`、p8 `64c7dd4f…`（全值见 SYNC-LOG §五；仅 p8 较 Q58 同步后变化，恰为 Q117 所在页） | |

## 结论

**未定稿。** 本轮为 SOP §8.4 要求的完整一轮全量校对（Q117 同步后重做）：150 题四方对照零不符、8 页逐页精读与卡面目检零版面缺陷、全部日期星期核实无误、事实新鲜核查无误（含 Q58 Lille 版与 Q117 jeudi 26）、葡语讲解层逐项核查、全部机械门禁全绿、fix1 五项与 Q58/Q117 逐项落地、冻结差分逐串审计无冻结正文移除——但发现 1 项潜在问题 F6（Q63 注记 `n_photo2` "É Jeunet" 张冠李戴，未印出，根源在核心）。修复 F6 后须重渲染，并重新做**完整一轮**校对（从头，不可只复核改动处）。本报告仅针对上述指纹的成品有效。
