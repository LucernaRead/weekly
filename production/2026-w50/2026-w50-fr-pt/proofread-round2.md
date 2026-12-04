# W50 fr-pt 第二轮校对报告（proofread round 2，Q58 同步后重做）

- **版次**：2026-w50，刊期 2026-12-07–2026-12-13，VOL 7，fr-pt（法语正文 × 葡萄牙语讲解）
- **校对员**：round2（从头完整一轮，SOP §8.4；Q58 同步后重做）
- **日期**：2026-12-02
- **结论：定稿**（一整轮全量校对零问题）
- **核对对象**：Q58 同步新产物——print PDF `fba0f408…` 11,030,614 B、web PDF `2c4cdfc7…` 1,131,880 B、`.text.md` `10745352…` 50,439 B（指纹与 KIT §四逐项核实一致，见“文件指纹”）。**注意**：本目录此前 2026-12-01 14:03 的 round2 报告针对 fix1 旧产物（print `56162409…`），Q58 同步后已失效，由本报告取代。

## 校对范围与方法

- 通读 `2026-w50-fr-pt.text.md` 全文（1,099 行）、`expl.py` 全文、全部正文源码（`content12/34/56/7/8.py`、`bslib4.py`、`run.py`、`render.py`、`svglib.py`），并与 core-fr 逐文件 diff。
- 150 题逐题独立重推：登记表（源码 AST 有序解析，绝不 import content*.py）× P8 答案附录（.text.md）× P8 印出键（P8 SVG 文本节点）三方对照，再逐题对题干/正文/图表验算。
- 8 张卡面逐张目检（`cards/p1-une.png` … `p8-exercices.png`）。
- 全部标准门禁只读重跑（freeze baseline/diff、p8 extract/compare、occlusion、boxtitle_check、spill_sweep、print/web 文字层比对、P8 最小字号、SHA）。
- 全部日期与星期 `date -d`（Europe/Paris）核实； headline 事实独立外部新鲜核实（橄榄球决赛、法甲 J12 全轮次与 Q58 Lille 版、Miss France/Foucault、Star Academy）；葡语讲解层逐项核查；冻结差分逐串分类审计。
- 门禁日志与解析脚本存档：`hidden_files/w50/scratch-fr-pt-round2-q58/`（工作目录说明：任务所指 `scratch-fr-pt-round2/` 已有上一轮（fix1 产物）的审计存档，为保审计链完整，本轮改用新建的 `scratch-fr-pt-round2-q58/`；旧目录未动）。存档含 `gates-sync.log`、`freeze-diff.json`、`p8-compare.json`、`p8-extract.json`、`occlusion.json`、`print.txt`、`web.txt`、`print-one-line.txt`、`rederive.py`、`registry-parsed.json`、`keys-appendix-p8.json`、`audit_freeze.py`、`audit_freeze2.py`、`gates-round2-q58.sh`。

## 重点复核：Q58 同步三处（Lille canonical，不重议，只核实在位 + 旧写法 0 残留）

| 处 | 源码 | SVG | print 文字层 | web 文字层 | .text.md | 结果 |
|---|---|---|---|---|---|---|
| P4 LE DÉBAT 框 | `content34.py:161` `après sa victoire contre Lille` | p4 恰 1 处 | 1 处 | 1 处 | 1 处（L513） | ✅ 在位 |
| Q58 题干 | `content34.py:193` `Lille a perdu contre ___ , le promu.` | p4 恰 1 处 | 1 处 | —（同 print） | 1 处（L557） | ✅ 在位 |
| P8 答案 58 注记 | `expl.py:283` `Le Mans vence o Lille` | p8 恰 1 处 | 1 处 | 1 处 | 1 处（L1077） | ✅ 在位 |

- **旧 Marseille 写法 0 残留**：`victoire à Marseille` / `Marseille a perdu` / `vence em Marselha` / `gagne à Marseille` / `gagne contre Lille` 五项，在源码、8 张 SVG、print/web 文字层、`.text.md` 中均为 0 处。残留的 `Marseille` 全部为正当内容：J12 赛果 `Auxerre – Marseille 0-2`、积分 `Marseille 21`、J14 赛程 `Lyon – Marseille`、Q46 选项 B——与 Lille 版 Q58 无矛盾。
- **三处互洽且与本期 J12 赛果表一致**：P4 正文 `Le Mans – Lille 2-1, le promu continue de surprendre`；Q58 答案键仍为 Le Mans（未动）。
- **事实新鲜核实（本轮独立多源）**：J12，2026-11-28（周六），Le Mans 2–1 Lille（Mafouta 45e+2、Ueda 61e、Rabillard 88e；sportradar、Orange、Flashscore、pari-ligue1.fr、lepetitlillois）。Orange 原文：“Une semaine après leur victoire à Marseille, les Manceaux ont battu Lille (2-1)”——J11 马赛胜与 J12 里尔胜均属实，Lille 版与 J12 表一致。另：Lille 与 Marseille、Brest 同积 21 分（lepetitlillois）；本刊积分行只列 PSG 29、Paris FC 23、Marseille 21、Brest 21，未提 Lille 积分但无错误陈述，非缺陷。
- **核心一致性**：本版 `content34.py` 与当前 core-fr 逐字节一致（Q58 三处同为 Lille）；core fix1b（改回 Marseille）→ fix2（改回 Lille，14:22 裁决）的往复已终结于 Lille，本版与核心同步。

## 重点复核：fix1 五项逐项落地（重验）

| 项 | 源码 | SVG | PDF 文字层 | 卡面 | 结果 |
|---|---|---|---|---|---|
| F1 `box_senat` | `expl.py:133` `O texto vai para a comissão mista.` | p6 SVG 命中 | print 文字层命中 | P6 框内完整 | ✅ 落地 |
| F2 `n_fill5f` | `expl.py:297` `Ir ao Futuroscope` | p8 SVG 两节点拆分（见观察） | print 文字层 `72. aller (Ir ao Futuroscope)` | P8 答案 72 可见 | ✅ 落地 |
| F3 `n_gp3` | `expl.py:316` `quatro infinitivos: choisir` | 不印出（按设计） | 0 残留 | P7 gp3 讲解正确 | ✅ 落地 |
| F4 badge | `expl.py:18` 尾句 `… LEITORES PORTUGUESES` | p1 SVG 实测右缘 1396.3px | print 文字层全句 | P1 末字 S 完整可见 | ✅ 落地 |
| F5 `head_lire` | `expl.py:74` `LIRE LE CALENDRIER　CALENDÁRIO` | p6 SVG 两段 x=88.0/366.5 | print 文字层命中 | P6 栏头完整、无重叠 | ✅ 落地 |

- **F1**：旧句 `O texto volta à Assembleia.` 在 expl.py、全部 SVG、PDF 文字层 0 残留。g6（`expl.py:47`，nouvelle lecture 语境）与 date_7（`expl.py:118`，`a Sécu volta à Assembleia`）的同句未动，语境正确，卡面 P2/P6 均可见且正确。
- **F2**：旧句 `Ir ao cinema` 全卷 0 残留（`cinema` 一词仅见于 P2/P3/P5 电影栏目正文，属正文内容）。
- **F3**：`quatro tempos` 全卷 0 残留。`n_gp3` 按 `content8.py:14` `PRINT_NOTES` 设计不印出（99 不在 121 印出集内），P8 印 `99. choisir` 无注记，与邻题形态一致；源码值已修，登记表一致。
- **F4**：Newsreader-Regular 16pt 实测——badge 两段右缘分别为 735.3px 与 **1396.3px**，距右侧 CETTE SEMAINE 侧栏左缘 1439.5px 有 **43.2px 余量**；P1 卡面目检末字 `S`（PORTUGUESES）完整、清晰、无遮挡。
- **F5**：Newsreader-SemiBold 22pt 实测——栏头右缘 **528.1px**，距右侧 B1-83 芯片（x=538.5）留 **10.4px**；P6 卡面目检栏头完整、无重叠、无截断（与裁定一致，非缺陷）。

## 门禁结果（2026-12-02 只读重跑）

| 门禁 | 结果 |
|---|---|
| freeze baseline（core-fr 重跑） | **8/8** SVG 逐字节一致；core 完整性复核通过（注：core p4/p8 SHA 较 12-01 轮次变化，系 core 自身 Q58 同步 fix2 所致；其余 6 页与上一轮一致） |
| freeze diff（core vs 本版） | rc=0；每页增/减：p1 +32/−23、p2 +53/−44、p3 +43/−39、p4 +56/−43、p5 +42/−35、p6 +39/−32、p7 +48/−34、p8 +207/−195；新增拉丁串 472（均为葡语讲解层）、新增 CJK 41 个全为 U+3000；移除串已逐条审计（见下节） |
| p8 extract（--total 150） | 注记集 **121/150**（parse: joined，与设计一致） |
| p8 compare（vs core P8） | **CLEAN**：noted 121 vs 121，missing=[]，extra_count=0，keydiff=[150]（Q150 开放题，core 法语键 vs 本版葡语键，预期差异） |
| occlusion_audit.py | 自检通过（6 类阳性对照全触发，干净对照静默）；本版 **0 flags** |
| boxtitle_check.py | 40 titles、278 body lines，**0 DEFECT、0 OBSERVE**、0 marginal |
| spill_sweep.py | 33 boxes、112 candidates，**0 SPILL**（112 OBSERVE，均非溢出） |
| print/web 文字层 | `pdftotext` 各 **50,731 字节，逐字节一致**（`cmp` 通过）；两版各 8 页 |
| P8 最小字号（PyMuPDF） | 506 个 span，最小 **11.25pt**，低于 11.25pt 者 0，低于 9.75pt 者 0——符合 SOP §1.1 目标值 |
| TO-FILL / `·` / VOL.8 | print 文字层 TO-FILL 0 处；`·` 0 处；VOL.8 提及 16 次（与 KIT 一致） |
| 唯一构建警告 | `HEAD TOO WIDE [P6-ex]` 已裁定非缺陷（见 F5 实测） |

### 冻结差分审计（本轮独立重做，`audit_freeze2.py`）

- **新增串 472**：全部为葡语讲解层字符串或其换行片段（含 P8 答案行“键 + 注记”的组合行、"Nota — " 前缀 + 词条组合行、`Página N de 8` / `— Página N —` 家具模板代入行）；无新增法语事实、无核心报以外事实。
- **移除串 430**：400 条为法语讲解层/家具串（P8 法语注记、词条、栏头、页脚 `Page N sur 8`），其余 30 条为换行片段——其中 20 条的法语内容仍以另一换行形态存于本版（已逐条核对），10 条为短片段（`points.` / `Sport` / `équipe` / `Star Academy et écrans` / `du gouvernement` / `finale` / `Exercices et réponses` / `Les mots` / `décembre)` / `important)`），已逐项定位来源，全部为家具/词条/注记片段（例：`points.` 是 g1 词条换行尾、与本版 `pontos.` 对应；`finale` 是 g6 `la décision finale` 换行尾、与本版 `final` 对应；`Sport` 是 P4 栏头、与 `DESPORTO` 对应），**无一条是冻结法文正文被移除**。正文抽查（12 句标志性正文句在 print 文字层逐句命中，见“事实核查”）与 `content*.py` 与核心逐字节一致（仅两处已记录字号补丁）双重佐证。
- **与上一轮差分对比（p8 +205→+207、CJK 40→41）**：唯一变化在 p8，恰为 Q58 同步所致——新增串换入 `58. Le Mans (Le Mans vence o Lille)` 等 5 项、换出旧 Marseille 注记等 4 项；移除串换入核心新法语注记片段 `Mans (Le Mans gagne contre Lille)`、换出 `Mans (Le Mans gagne à Marseille)`；CJK +1 为 p8 裸 U+3000 分隔节点由 6 计为 7（Q58 注记改写致 P8 答案 58–61 行重排）。全部变化均在 Q58 三处之内，无其他改动。

## 150 题重推（三方对照 + 逐题验算）

- **登记表解析**：源码 AST 有序解析（`.ex()` 调用 + `match_set()` 键表 + `reg_ex` 列表推导 + 数据表 for 循环，绝不 import content 文件）：**150 项**，分级 A2 52 / B1 75 / B2 23，按文件 content12 25（P1 10 + P2 15）/ content34 36（P3 18 + P4 18）/ content56 35（P5 17 + P6 18）/ content7 12 / content8 42，与 KIT 一致；编号连续 1–150，无缺重。
- **登记表 × .text.md 附录**：150/150 一致（唯一例外 Q150：登记表键为 `E["writing_key"]` 表达式，附录作开放题葡语说明，属预期形态，p8 compare keydiff=[150] 同理）。
- **登记表 × P8 印出键**：150/150 一致。pdftotext 分词初版报 10 项“缺失”（13/19/61/68/71/90/99/115/131/135），逐项在 P8 SVG 文本节点核实均为换行/分词假象——`13. mercredi`、`19. B`、`61. Katowice`、`68. comédie musicale`、`71. comparer`、`90. moins simple`、`99. choisir`、`115. jouent`、`131. Si tu venais samedi…`、`135. Regarder une finale…` 全部在位且键正确（其中 61 为本轮新增假象：Q58 注记改写致答案 58–61 行重排，`61.` 与 `Katowice` 分属两节点；131/135 的首个同名节点是 P8 练习区题干，答案附录另有同名节点且键正确）。另 3 项胶合（18/25/98）亦为分词假象，键均正确。
- **逐题验算（全部重推，无答案键错误）**：
  - P1（1–10）：40、Attissogbe、treize、26、201、33、B、B、C、B；Q10 B = 13e journée 4–6 déc ✓。
  - P2（11–25）：星期 lundi/mardi/mercredi/dimanche 与 7/8/9/13 déc 配对经 `date -d` 核实；15–18 未来最近时正确（va augmenter / allons fêter / vas prendre / allez visiter）；19 B（1 501,94 €）、20 A、21 C；22–25 配对 a/b/c/d 与选项顺序逐项核对一致。
  - P3（26–43）：26 Vrai、27 Faux（4 日开幕为假）、28 Vrai、29 Faux（火炬上山为 8 日）、30 Vrai；31–34（27/19/12/9）；35–37 否定句正确（ne…jamais / ne…pas，de 的用法正确）；38 Lyon、39 8、40 2 h 12、41 gratuite、42 2、43 38 ans ✓。
  - P4（44–61）：44 A（40–34）、45 B（5 球）、46 A（PSG）、47 B（周六德比）、48 A（波兰）；49–52 配对 a/b/c/d 与选项顺序一致；53 plus vite、54 plus grand、55 moins longue；56 29、57 Lens、58 Le Mans（Lille 版，见上）、59 Paris FC、60 14e、61 Katowice ✓。
  - P5（62–78）：62 B（周六）、63 B（学员投票淘汰）、64 B（3%）、65 A（Soprano 与 Angèle）、66 C（11 日为周五）；67 samedi、68 comédie musicale、69 Soprano、70 10、71 comparer、72 aller；73–76 配对 a/b/c/d 一致；77 le prime、78 21 h 10 ✓。
  - P6（79–96）：79 B（23 oct 驳回）、80 B（458–0）、81 B（18 nov）、82 B（9 déc）、83 B（26 nov）、84 C（18 avr 2027）；85–88 配对 a/b/c/d 一致；89 plus long、90 moins simple、91 aussi important；92 a échoué、93 ont adopté、94 va、95 peut、96 18 avril 2027 ✓。
  - P7（97–108）：97 a gagné、98 s'illumine、99 choisir、100 seront、101 plus âgée、102 vote、103 échouait、104 met；105–108 改错句（a gagné / vote / vote / samedi 5 décembre）✓。
  - P8（109–150）：109 lundi、110 Lyon、111 résultats、112 goûté、113 propose、114 aimé（avoir + 过去分词、宾语在后无配合）、115 jouent、116 écrit；117 B、118 A、119 C、120 B（irais）、121 A（semble）、122 B（jouent）、123 A、124 B；125 A、126 B、127 A、128 A、129 A；130–134 完成句（futur proche / si+imparfait / passé composé / Selon moi / subjonctif）✓；135–139 改写句 ✓；140–144 配对 a/b/c/d/e 与选项顺序一致；145 quelle heure、146 21 h 10、147 un téléphone、148 devant la、149 prime；150 开放题 ✓。
- **未发现答案键错误。**

## 日期星期核实（`date -d`，Europe/Paris）

全部配对一致：2026-11-22 周日（J11）、11-26 周四（CMP 失败）、11-20 周五（欧国联抽签）、11-28 周六（Star Academy prime、Le Mans–Lille）、11-29 周日（橄榄球决赛）、12-01 周二（Smic 上调）、12-02 周三（Astérix 上映）、12-03 周四（女手欧锦赛开幕）、12-04 周五（Téléthon 首日）、12-05 周六（灯光节开幕/Star Academy prime）、12-06 周日、12-07 周一、12-08 周二、12-09 周三（参议院投票/电影上映）、12-10 周四、12-11 周五（Star Academy prime）、12-12 周六（Miss France）、12-13 周日、12-17 周四（预算最后期限）、12-18 周五（手球半决赛）、12-19 周六（学校假期首日）、12-20 周日（手球决赛）、12-24 周四（圣诞市场末日）、2027-01-02 周六、01-03 周日（法甲复赛周末）、01-04 周一（假期末日）、2027-02-06 周六（法国–威尔士）、2027-04-18 周日（总统大选首轮）、2026-10-23 周五（议会驳回）、11-04 周三（预算驳回）、10-10 周六（Star Academy 开播）。

## 事实核查

- **橄榄球决赛（本轮独立多源新鲜核实）**：2026-11-29 周日 Twickenham，法国 40–34 南非，首届 Nations Championship 决赛；Attissogbe 终场哨后绝杀（84e），法国末段 13 打 15，半场 20–3，法国 4 达阵对 4 达阵、4 罚踢对 2 罚踢，Ramos 8/8，周一登顶世界第一；“首个世界大赛冠军”（此前三次世界杯亚军）（Reuters 经 Boursorama；Orange Sports；sportradar；itsrugby；Wikipedia）。本刊全部写法一致；“33-34 à la 79e minute”为 79 分钟时比分（78e 罚踢后 33-34、84e 绝杀），表述准确。
- **法甲 J12（本轮独立多源新鲜核实）**：11-27–29，9 场 33 球，无平局；Brest–Paris FC 1-0、Angers–Lens 2-5（Sima 独进 5 球）、Le Havre–Strasbourg 1-3、Le Mans–Lille 2-1、Nice–Troyes 4-1（Wahi 帽子戏法）、PSG–Lorient 2-0、Auxerre–Marseille 0-2、Toulouse–Rennes 3-2、Lyon–Monaco 1-3；积分 PSG 29、Paris FC 23、Marseille/Brest/Lille 21（pari-ligue1.fr；universdusport.fr；sportradar；Orange）。本刊全部写法一致；进球算术 1+7+4+3+5+2+2+5+4=33 ✓。
- **Miss France 2027（本轮独立多源新鲜核实）**：2026-12-12（周六），Arena Futuroscope，31 名候选人，TF1 21 h 10，Jean-Pierre Foucault 第 32 年连续主持、Thierry Baumann 搭档，主题 « Les Miss et la mode »，Hinaupoko Devèze（Miss France 2026）加冕继任者（Wikipedia；coulisses-tv.fr；arena-futuroscope.com）。本刊全部写法一致；“32e année”一项此前未独立复核，本轮已核实。
- **Star Academy S14（本轮独立多源新鲜核实）**：2026-10-10（周六）开播，Mosimann 总监、Vianney 教父、Nikos Aliagas 主持，17 名学员起步；11 月 28 日 prime 后剩 10 名学员（Wikipedia；thedomgrav.fr；ou-regarder.fr）。本刊全部写法一致。
- **其余事实（承接 round1 2026-12-01 多源核实，核心冻结未变）**：Smic（+1.6%，净月薪 1 501,94 €，service-public.gouv.fr）、预算各轮投票（参议院 201–124、议会 115–1、458–0、194–119；CMP 11-26 失败；12-09 庄严投票；12-17 最后期限）、3% 平台税（参议院 11-26 投票，Vial 修正案）、Téléthon 第 40 届（12-04–05，Patrick Fiori，36 37）、女手欧锦赛（12-03–20，卡托维兹赛程）、12-09 上映影片、民调（Ifop 11-18 / Elabe 11-14；Le Pen 31–36%、Mélenchon 17–19.5%）、法国–威尔士 2027-02-06、欧国联抽签 11-20、斯特拉斯堡圣诞市场 11-27–12-24、里昂灯光节（12-05–08，27 件作品，免费）、Mandy Goudal 38 岁。本轮未发现与之矛盾的新证据。
- **葡语讲解层引入的新事实**：无——全部注记只复述法文正文已有的数字/日期/事实，未引入核心报以外事实（逐项核对 expl.py 全文，见下节）。

## 葡语讲解层逐项核查（expl.py 全文）

- 全部注记（`n_*` 共 150 题对应项）与题干/正文逐项对照，无错译、无张冠李戴：星期注（`n_lundi7` 等）、数字注（`n_comp1` 1 501,94 €、`n_micro6b` 194-119、`n_chart*` 时间线）、语法注（`n_gp*`、`n_futur*`、`n_e*`、`n_d*`）、配对注（`m_*` 字母与选项顺序一致）全部正确。
- 词表三组（节日/足球/电视）与图注、注释逐项对照，词义正确；`une bougie — uma chama pequena`、`une étoile — um astro que brilha` 为该词表一贯的描述性写法，非误译。
- 家具串与 `tools/tables.json` pt 模板一致（badge 已同步缩短，见 F4）；`page_line` 渲染为 `Página N de 8`；`head_avous` tu 式与同级惯例一致；`head_foot` / `head_opinion` / `head_sortir` / `head_3dates` / `head_comp6` 留法文，为 fan-out-B 既定惯例，非缺陷。
- `bridge_trains` 为定义未用的闲置键，无印出影响。
- 金句 8 句逐字出自本期 P1–P6 正文（与正文逐字比对，页码标注 gp1 P1、gp2 P3、gp3 P1、gp4 P4、gp5 P5、gp6 P6、gp7 P6、gp8 P3 全部正确）。
- P8 E 节改写句 `stem_e1`–`stem_e5` 为冻结法语原文，与核心版逐字一致。
- 范文《Mon samedi 12 décembre》97 词（空格分词计数），在 80–100 词要求内。

## 卡面目检（8 张）

- **P1**：干净；badge 末字 S 完整可见（见 F4）；刊头、头条、1920 年法国队合影 + 图注、侧栏、目录、QUIZ 均无溢出/重叠。
- **P2**：干净；Bruegel 图 + 图注无误；日期表星期/日期配对与正文一致；练习区无压页脚。
- **P3**：干净；Méliès 图 + 图注无误；ZOOM/DATES 框内文字完整。
- **P4**：干净；Q58 题干 `Lille a perdu contre ___, le promu.` 与 LE DÉBAT 框 `après sa victoire contre Lille` 清晰；J12 赛果表完整；两框无重叠。
- **P5**：干净；Chéret 海报 + 图注无误；Q72 题干 `au Futuroscope` 清晰。
- **P6**：干净；F1 新句在 LES PHRASES DES JOURNAUX 框内完整；F5 栏头完整、无重叠；日历表数字与正文一致。
- **P7**：干净；gp3 讲解 `quatro verbos no infinitivo` 正确；金句与诊所区无溢出；读者园地示例标注明确（“Exemple de la rédaction”+ 葡语披露）。
- **P8**：干净；答案附录清晰，58/72 答案可见；范文完整；Atget 图 + 图注无误。
- P2–P8 无溢出、无重叠、无页脚侵入。

## 交叉引用与一致性

- 目录页码：p.2 Smic、p.3 Lyon、p.4 rugby、p.5 Star Academy、p.6 CMP、p.7 mots nouveaux、p.8 exercices，全部与实际版面一致。
- 文内指引：P1「La suite, page 6」（预算→P6）、「Suite en pages 3 et 4」（Miss France→P3/P4）、「ver página 4」（橄榄球→P4）；P2「page 7」（读者园地→P7）；P7 金句页码标注全部正确。
- VOL.7 期号、刊期 7–13 déc. 2026、150 题、A2–B2 分级在刊头/页脚/摘要三处一致；ABSTRACT.txt 一行葡萄牙语、无 ASCII 双引号、内容属实。
- 与 core-fr 的源码 diff：`content*.py` 仅两处已记录的字号补丁（`content56.py` head_lire 25→22pt；`content7.py` head_outils 27→24pt）；`bslib4.py`、`run.py` 相同；`render.py` 仅 BASE 路径与 PDF 名；`svglib.py` 仅 `_D5_READER = "latin"`；其余法文正文冻结一致。

## 观察项（非缺陷，与 FIX1 一致）

- D2「Ir ao Futuroscope」在 P8 SVG 内被拆成两个 text 节点（`Ir ao` / `Futuroscope)`），故 pdftotext 精确短语命中为 0；但「Futuroscope」在 SVG 内 1 处、`.text.md` 内 1 处、print 文字层 `72. aller (Ir ao Futuroscope)` 完整。属渲染换行，非缺陷。
- L1「quatro infinitivos」仅在源码（`n_gp3` 为 29 条不印出注记之一，P8 长度规则不印出）；P7 gp3 讲解本身正确。非缺陷。

## 核查通过、不列为问题（裁决项）

- Q58 正确（Lille 版；按任务裁决不重议；事实与 J12 赛果表一致，见上）。
- `expl.py:47` g6 与 `:118` date_7 中的同句为正确语境（nouvelle lecture = 回到议会重审），未动且正确。
- `n_gp3` 注记按 PRINT_NOTES 设计未印入 P8（99 不在 121 印出集内），源码值已修。
- P6-ex 栏头「HEAD TOO WIDE」已裁定非缺陷（右缘 528.1px，距芯片 10.4px，卡面目检通过）。
- P8 印出注记 121/150 为 PRINT_NOTES 设计，与核心版一致，非缺陷。
- 写作题 Q150 开放键为葡语说明，属预期形态。
- Q53/Q89–Q91 比较级练习的“更快/更长/更简单”取值为语言练习的比较形态，非事实断言，不列为问题。

## 未独立复核项（承接核心第 1–4 轮校对与 round1，未在本轮重新查证，不列为问题）

"natalophobie" 谷歌趋势研究的具体数字（+3 200%、3 600 对 110 次搜索、67 种表述、+3 400%、自 11 月起 +340%）；CGT 罢工预告 10-08–12-15；学校假期 12-19–01-04；Marie Villez 文化常识 16.5/20；Bruegel 1565 / Méliès 1902 / Chéret / Littré / Atget 图片出处（公共领域，见 CREDITS.md）。Foucault 第 32 年主持与 Star Academy 开播细节本轮已独立核实（见“事实核查”）。如需追查其余项，请协调员另派。

## 文件指纹（2026-12-02 实测，与 KIT §四一致）

| 文件 | 大小 | SHA-256 |
|---|---|---|
| print PDF `La-Lucerna-VOL7-fr-pt.pdf` | 11,030,614 字节，8 页 | `fba0f408482d7b3dd7729e584633ed51888a8a6f200aa2b6907ab8a831056317` |
| web PDF `La-Lucerna-VOL7-fr-pt-web.pdf` | 1,131,880 字节（<7 MB），8 页 | `2c4cdfc7c2fbc5222dd5be11302ba6a66fc4c2385d65d1a5573dd5a98708b88a` |
| `.text.md` | 50,439 字节 | `107453527ab3895d9ed9f0a7b5158869d2a4287d73f997a88a8efeb46cab0b3f` |
| SVG | p1 `93aba1aa00f209b4d79740003249eb6c14044d770b9433d11776958d4d50a580`、p2 `6638714d870c1cb357274d50d41ebddf9800670902464c3566d620ce60de9cbf`、p3 `f953bd42bcaf85842028eb1ec03ef6e0f36fda3f42a452a6f8507923312c175f`、p4 `91e197e29c0fc83ce69f3172cdfda4e7a91b87a8ba98e4587eb1e7b4d8c5cb29`、p5 `3e521911da3d375833fa53afe67bed9a7406991cccb77b76c1a7d515fb480bdc`、p6 `4d266248b85ddc95d36a73b5f3a08b9d13a8f32bf9bbf203da1a0bb2b8bb4f91`、p7 `b3f89eb547063674a2e0606f31b05be8cbc5c40360316b64ddb0c84085890d2c`、p8 `a17fb0bf2958b9800b2a5b61f8d824b31fd29d6e5e7194790ce23de5d4065208`（已用 `sha256sum svg/*.svg` 核实；仅 p4/p8 较 FIX1 变化，恰为 Q58 所在页） | |

## 结论

**定稿。** 本轮为 SOP §8.4 要求的完整一轮全量校对（Q58 同步后重做）：150 题三方对照零不符、8 页逐页精读与卡面目检零缺陷、全部日期星期核实无误、事实新鲜核查无误（含 Q58 Lille 版与 J12 赛果表一致）、葡语讲解层逐项无误、全部机械门禁全绿、fix1 五项与 Q58 三处逐项落地、冻结差分逐串审计无冻结正文移除。本报告仅针对上述指纹的成品有效。
