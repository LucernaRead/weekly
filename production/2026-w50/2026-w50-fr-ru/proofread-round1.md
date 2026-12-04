# W50 fr-ru 校对第一轮报告（proofread round 1）

- 版：2026-w50-fr-ru（法语目标 × 俄语读者）
- 刊期：2026-12-07–2026-12-13，VOL 7
- 校对员：round1（重派，从头完整一轮）
- 校对日期：2026-12-01
- 依据：SOP.md（全文已读）；门禁只读重跑，未改任何版文件、未重渲染、未跑 insert.py、未 commit/push

## 结论：未定稿

本轮发现 **2 处已印出的内容错误（D1、D2）+ 1 处潜在错误（L1）+ 2 处轻微俄语问题（M1、M2）**。
按 SOP §8.4，修复后须重渲染并从头完整重校一轮（零发现方可定稿）。
全部修复只涉及 `expl.py` 五个键（见问题清单），不涉及法语正文与题干。

## 问题清单

### D1 — 已印出，严重：P6 参议院引文注记方向说反

- **位置**：P6「LES PHRASES DES JOURNAUX」第一条；`expl.py:133` `box_senat`
- **印出内容**：引文 « Le texte part en commission mixte. » 下方俄语注记为
  «Текст возвращается в Национальное собрание。»（文本回到国民议会）
- **证据**：「partir en commission mixte」= 文本**送交**混合委员会（CMP），是下一步；
  回到国民议会是 CMP 失败后的**再后一步**（nouvelle lecture）。同页正文自证：
  正文写「Si la commission mixte paritaire de décembre échouait, l'Assemblée
  reprendrait le texte」（只有 12 月 CMP 失败，国民议会才重新接手文本）；
  同页 g6 注记亦正确地把「une nouvelle lecture」译为文本回到国民议会。
  姊妹版 en/de/es/it 均已修为「送交混合委员会」方向
  （en: "The bill goes to the joint committee."）。
- **定性**：事实方向错误，已印出，误导读者对立法程序的理解。
- **修复指向**：`expl.py` `box_senat` → «Текст направляется в смешанную комиссию。»
  （或等效表述）。核心版 expl.py 05:13 已改为正确法语
  "Le texte part en commission mixte paritaire."，但核心版已出 SVG 仍印旧错，
  须与本版修复一并重渲染（见文末协调说明）。

### D2 — 已印出，严重：P8 第 72 题答案注记与题干不符

- **位置**：P8「RÉPONSES — Страница 5」第 72 条；`expl.py:297` `n_fill5f`
- **印出内容**：「72. aller (Пойти в кино)」（去看电影）
- **证据**：题干（P5，Q72）为 « Pour voir la soirée, on peut ___ au Futuroscope. »
  （去 Futuroscope 看晚会），答案键 `aller` 本身正确，但注记「去看电影」
  与题干地点 Futuroscope 矛盾。核心版 expl.py 现为 "Aller au Futuroscope"，
  en 版已修为 "Go to Futuroscope"。
- **定性**：答案注记与题干事实不符，已印出。
- **修复指向**：`expl.py` `n_fill5f` → «Пойти в Футуроскоп»（或 «aller = идти/пойти»）。

### L1 — 未印出，潜在：Q99 语法点注记把「不定式」写成「时态」

- **位置**：`expl.py:316` `n_gp3`；Q99 不在 P8 印出注记集（121/150）内，故未印出
- **印出/源码内容**：`n_gp3` = «четыре времени: choisir»（四个时态）
- **证据**：Q99 语法点是四个不定式（gagner, voter, s'illuminer, choisir）；
  同题 P7 栏内俄语标签本身正确：「четыре глагола в инфинитиве」。
  核心版 expl.py 现为 "quatre infinitifs: choisir"，en 版 round1 同为 latent L1。
- **定性**：潜在错误（latent），本次未印出，但须与 D1/D2 同批修复，
  以免下次渲染或 P8 注记集调整时印出。
- **修复指向**：`expl.py` `n_gp3` → «четыре инфинитива: choisir»。

### M1 — 已印出，轻微：P8 写作题说明前置词

- **位置**：P8「H ÉCRITURE」说明；`expl.py:227` `writing_instr`
- **印出内容**：«Расскажите о огнях, матче или передаче。»
- **证据**：俄语前置词 о 在元音开头词前用 об：应为 «об огнях»。
- **定性**：轻微俄语语法错误，已印出。
- **修复指向**：`expl.py` `writing_instr` → «Расскажите об огнях, матче или передаче。»

### M2 — 已印出，轻微：P2 日期行把 Paris FC 译作「巴黎」

- **位置**：P2「DIRE LA DATE」samedi 12 décembre 行；`expl.py:123` `date_12`
- **印出内容**：«ПСЖ — «Париж»»（周六 12 日 — «Мисс Франция»; ПСЖ — «Париж»）
- **证据**：法语原文为 PSG – Paris FC；«Париж» 易被读作巴黎圣日耳曼（ПСЖ），
  与 Paris FC 混淆。en 版保留 "Paris FC"。
- **定性**：轻微歧义，已印出。
- **修复指向**：`expl.py` `date_12` → «ПСЖ — «Пари ФК»»。

## Q58 — 通过（按 brief 裁决，不列为问题）

- 本版 Q58 三处互洽：题干（P4）« Marseille a perdu contre ___, le promu. »；
  辩论框（P4）« Le Mans peut-il rester en Ligue 1 après sa victoire à Marseille ? »；
  P8 注记 58 « Le Mans («Ле-Ман» выигрывает в Марселе) »；答案键 Le Mans；
  词库 29 / Lens / Le Mans / Paris FC / 14e / Katowice 与 56–61 题答案键一一对应。
- 事实独立外网复核（2026-12-01）：J11 2026-11-22（周日）马赛 2–3 勒芒，
  韦洛德罗姆球场；勒芒 0–2 落后反超，Vercruysse 90+5 绝杀。
  来源：sportradar、sports.orange.fr、onefootball、soccerway、c3e.fr。
  同版 J12 赛果（Le Mans–Lille 2–1；Auxerre–Marseille 0–2）属另一轮，不构成反证。
- **协调说明（非本版问题）**：核心版 fix1（2026-12-01 02:41–02:48 UTC）后又于 05:13
  改 expl.py，把核心版自身 Q58 三联改为 Lille
  （« Lille a perdu contre ___ » / « sa victoire contre Lille » /
  « Le Mans gagne contre Lille »），并把 `n_micro4c` 改回 « Le Mans gagne à Marseille »，
  与核心版 content34.py:193（Lille）及已出 SVG（印 « contre Lille »）自相矛盾；
  en 版（05:13 重渲染）仍印 Marseille 三联，与本版一致。
  刷新前请协调员先定 Q58 哪一写法为 canonical；本版按 brief 裁决不需改 Q58。

## P2-feature 遗留观察 — 目视复核：不构成问题

- 观察来源：fr-B proof1 brief 注明的「P2-feature 流终值超流底边 1px」。
- 复核方法：目视 P2 卡面全页 + 局部放大裁切（y 1450–1650，见 scratch
  `p2-feature-crop2.png`）。
- 结果：特写流末行（« Et les marchés de Noël ? À » 及右侧桥接注记
  « Пояснение — un don : деньги в помощь / la collecte : сбор пожертвований。»）
  与下方「DIRE LA DATE」分隔线之间有约 20px 净空，无接触、无压线、无遮挡。
  1541/1540 的 1px 为流盒自身的亚像素记账差，不是版面缺陷。
  **结论：该观察不成立，不列为问题，无需修复。**

## 门禁结果（只读重跑，2026-12-01）

| 门禁 | 结果 |
|---|---|
| freeze（核心 SVG vs 本版 SVG） | removed 462 / added 1,363 串；新增西里尔 33（全为 U+3000 全角空格分隔符）；已移除串逐条核查，均为讲解层/家具/P8 注记，无一法语正文被移除；新增拉丁 259 串为保留法语碎片（动词变位、人名、VOL.7/8、词库项），属西里尔 fan-out 预期 |
| p8 extract（--total 150） | 印出注记 **121/150**，与核心版设计一致；缺失 29 题均为单字母/单词或自足句答案，答案键齐全 |
| p8 compare（核心 vs 本版） | **CLEAN**；noted=121/121，missing=[]，extra_count=0，uncertain=[]，keydiff=[150]（150 为开放写作题） |
| occlusion_audit（svg/） | 自检 6 类植入全触发、干净对照静默；**0 flags** |
| boxtitle_check | **0 DEFECT**（47 标题，608 正文行，0 OBSERVE，0 marginal） |
| sweep_text_overflow | **0 flags**（right>1890 或 y>2690；注：该扫查用后备字体测算，近似值；occlusion 真墨 0 flags 为更强门禁） |
| P8 最小字号（PyMuPDF，print PDF p.8，872 spans） | **10.50pt**，0 spans < 9.75pt；符合 SOP §1.1 ≥9.75pt 下限，未达 11.25pt 目标（第 4 步让步，与 KIT 一致） |
| print/web 文字层 | `pdftotext` 逐字节一致（无 `-layout` 各 58,126 字节；`-layout` 各 115,006 字节，`cmp` 通过） |
| 8 SVG SHA | 与 KIT §4 逐一吻合（见下） |

## 文件指纹（与 KIT 核对一致）

- 印刷版 PDF：11,197,765 字节，8 页，
  SHA-256 `9a6a9c77e5b5984e0ff3364fba8be5e6809ad6ef30811d20dbf806799eb4ab8a`
- 网页版 PDF：1,281,078 字节，8 页，
  SHA-256 `3757e7bc08abd099389fd6021819e5ea7d830cbc9d3f85bd6d5ee2d0eb4b2420`
- `.text.md`：57,216 字节，
  SHA-256 `180352db2dad8cade773d55280fb062c871d9b4d8832ccf484c755d07baf5eb2`
- SVG SHA：p1 `a9a72cbb…f5dfd`、p2 `61cd78b8…ea1dc`、p3 `7bdeea01…79dee`、
  p4 `cb6e952a…9dcbc`、p5 `aae18a7e…25e0e`、p6 `78b4b2cd…36f8f`、
  p7 `a41f4bd0…a02ab`、p8 `7bf337ce…2b712`（全 64 位与 KIT 一致，见工作日志）

## 已核实通过项

- **150 题逐题重推**：149 题答案正确，Q150 为开放写作题（无唯一答案）；
  编号 1–150 连续无缺漏/重复；分布与 KIT 一致
  （P1 10 / P2 15 / P3 18 / P4 18 / P5 17 / P6 18 / P7 12 / P8 42；
  A2 52 / B1 75 / B2 23）。
- **金句 8/8**：每句与 P1–P6 正文逐字核对一致。
- **作文样例**：« Mon samedi 12 décembre » 独立重数 **97 词**（80–100 词内）。
- **VOL.8 指向 16 处**：`.text.md` 与印刷版文字层均为 16 处。
- **日期/星期**：以 `TZ='Europe/Paris' date -d` 逐一核对
  （11-22 周日、11-26 周四、11-28 周六、11-29 周日、12-01 周二、12-04 周五、
  12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、
  12-11 周五、12-12 周六、12-13 周日、12-17 周四、12-18 周五、12-19 周六、
  12-24 周四、2027-01-03 周日、2027-01-04 周一、2027-02-06 周六、
  2027-04-18 周日等），与版面标注全部一致。
- **事实外网复核（2026-12-01，公开来源）**：
  橄榄球决赛法国 40–34 南非（2026-11-29 周日，Twickenham，首届国家锦标赛，
  Attissogbe 终场哨后达阵，法国升世界第一；79 分钟时 33–34 落后与 Libbok
  第 78 分钟罚踢反超一致）；法甲 J12 全部 9 场比分与总进球 33 球
  （Brest–Paris FC 1-0；Angers–Lens 2-5，Sima 五球；Le Havre–Strasbourg 1-3；
  Le Mans–Lille 2-1；Nice–Troyes 4-1；PSG–Lorient 2-0；Auxerre–Marseille 0-2；
  Toulouse–Rennes 3-2；Lyon–Monaco 1-3；积分 PSG 29、Paris FC 23、
  Marseille/Brest/Lille 21）；Smic +1.6% 自 12 月 1 日起，净月薪 1,501.94 €
  （原 1,477.93 €，+24.01 €），时薪 12.31→12.51 €，法令 2026-1082（11 月 25 日），
  2026 年第三次上调；预算/CMP：混合委员会 11 月 26 日（周四）失败、无共同文本，
  文本回国民议会新读（社会事务委员会 11 月 30 日当周，12 月 7 日周一起全体审议），
  国民议会 10 月 23 日以 115–1 否决 Sécu 收入部分，参议院 11 月 18 日以 201–124
  通过，50 天期限 11 月 26 日午夜到期；Miss France 2027：12 月 12 日（周六）
  Futuroscope 体育馆，31 名候选人，第 97 届，TF1 21h10，Jean-Pierre Foucault 主持，
  主题 « Les Miss et la mode »，Mandy Goudal（Poitou-Charentes）38 岁史上最年长、
  两个孩子的母亲，Marie Villez（Picardie）常识 16.5/20；
  里昂灯光节 12 月 5–8 日，27 件作品、14 国艺术家、约 20 个场地、免费，
  19h–23h（12 月 6 日周日 18h–22h），12 月 8 日（周二）烛光登山，起源 1643 年誓愿/
  1852 年 lumignons；Star Academy 第 14 季：11 月 28 日（周六）face-à-face，
  Ydriss（19 岁）淘汰，Mélina 公众票保留、Leeloo 导师票保留、Brieuc 同学 4–2 保留，
  Cameron 凭 « Couleur menthe à l'eau » 战胜 Félix 获豁免并开场 12 月 5 日黄金档，
  剩 10 名学员，下一黄金档破例改 12 月 11 日（周五）；
  Téléthon 第 40 届 12 月 4–5 日，Patrick Fiori 任 parrain，Gabin 为大使，
  捐款 36 37，1987 年创办；女手欧锦赛 12 月 3–20 日，法国 E 组 Katowice，
  12 月 5 日 18h 对波兰、12 月 7 日 20h30 对法罗群岛、12 月 9 日 20h30 对乌克兰，
  主轮 11/13/15/16 日，决赛 12 月 20 日 18h（ffhandball.fr）。
  其余事实（J14 赛程 12 月 11–13 日、热身赛 34–34 对德国 11 月 28 日 Neu-Ulm、
  斯特拉斯堡圣诞市场 11 月 27 日–12 月 24 日、2027 总统大选民调仅用 Ifop 11 月 18 日 /
  Elabe 11 月 14 日数据、3% 平台/AI 税为参议院 11 月 26 日修正案未成法律、
  CGT 罢工预告 10 月 8 日–12 月 15 日、圣诞假期 12 月 19 日–2027 年 1 月 4 日、
  国家联赛抽签 11 月 20 日 Nyon 法国–西班牙、12 月 9 日上映影片）
  沿用核心版 round3 已核实结论，未发现矛盾。
- **讲解层 310 键全比对**（核心法语 vs 本版俄语 vs en 版）：无缺键、无多余键；
  保留法语的键均为有意为之（法语栏头、动词变位注记 n_futur2–4、n_g2、n_gp8、
  n_neg1–3、stem_e1–5）；其余俄语译文准确，仅 D1/D2/L1/M1/M2 五处有误。
  已核实修正到位：Q17 `(tu → vas)`、Q104 `(mettre → met)`、Q107 注记
  （Subjonctif: vote）、读者来信评语（按核心 F6 改写，无 "promenade"、
  无 futur proche 断言）、Q53 注记「Быстрее, чем в футболе」、
  Q36 题干「lundi」、P4 « trêve hivernale » 定义、
  « Le tirage de la Ligue des nations » 命名、P2 斯特拉斯堡句复数。
- **ABSTRACT.txt**：一行俄语，无 ASCII 双引号；`.text.md` 无 "·"。
- **8 张卡面目检**：逐页看过 p1–p8 PNG（1950×2700），无溢出、无遮挡、
  无文字压线；D1（P6）、D2（P8 注记 72）、M1（P8 写作说明）、M2（P2 日期行）
  均在卡面上目视确认。P1「LE MOT DE LA SEMAINE」俄语注记与下方分隔线有净空。
  非问题留白：定高框中部留白（P3 ZOOM、P4 LES CHIFFRES DU SPORT、
  P5 OÙ SORTIR / LE DÉBAT）与 P3/P7 页底留白，与核心版 F15 同类，属版式，
  不构成缺陷。

## 协调说明（非本版问题，提请协调员注意）

1. 核心版 expl.py 于 2026-12-01 05:13 被编辑：D1/D2/L1 三处已改为正确法语值，
   但核心版 SVG（02:44 渲染）与 `.text.md`（02:45 导出）仍印旧错值，
   expl.py 改后未重渲染。同次编辑还把 `n_micro4c` 改回 « Le Mans gagne à Marseille »，
   与核心版 content34.py:193（Lille）及已出 SVG（印 « contre Lille »）自相矛盾。
   本版建于 02:24–02:27（fix1 之前），与核心版已出物一致，不受该编辑影响。
2. 本版修复（expl.py 五键）重渲染后，须按 SOP §8.4 从头完整重校一轮；
   重校前请先定 Q58 canonical 写法（见上），避免核心版与各 fan-out 版再次分叉。

## 工作日志

见 `hidden_files/w50/scratch-fr-ru-proof1/`：
`extract.py`、逐页 SVG 文字提取 `p1-une.txt`…`p8-exercices.txt`、
`all-svg.txt`、`p8-extract.log`、`p8-compare.log`、`occlusion.log`、
`boxtitle.log`、`freeze-diff.log`、`freeze-diff.json`、`freeze-removed.txt`、
`print.txt`、`web.txt`、`print-layout.txt`、`web-layout.txt`、
`sweep_text_overflow.py`、`sweep.log`、`expl-compare.md`、
`p2-feature-crop.png`、`p2-feature-crop2.png`、`p1-motgloss-crop.png`、
`worklog.md`。
