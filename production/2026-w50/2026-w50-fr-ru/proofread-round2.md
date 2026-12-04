# 校对报告 · 第 2 轮（重做）— 2026-w50-fr-ru

- **版次**：2026-w50-fr-ru（法语目标 × 俄语读者），VOL.7，刊期 2026-12-07–2026-12-13
- **校对员**：独立第 2 轮校对（round 2，重做）
- **依据**：SOP.md（本地版 commit 1462daca；git fetch 失败、隧道断，以本地 SOP 为准）
- **结论：定稿**（本轮全量校对零问题）
- **问题数：0**

## 0. 本轮性质：旧结论已撤销，校对对象为同步后新产物

- 11:08 的 round2 定稿报告（旧版 proofread-round2.md）为 **Q58 同步前结论，已撤销**。旧报告核对的指纹是 fix1 版：print `0cee5083…`（11,197,557 B）、web `a8b43141…`（1,280,865 B）、`.text.md` `527f6c0b…`（57,227 B）——该三件均已作废。
- 本轮为 **Q58 sync 之后、从头完整重做**的一轮全量校对，校对对象为同步后新产物（见 §1 指纹），覆盖写本报告。旧报告中 fix1 五处、Q58 三联、门禁、150 题、日期、事实、卡面的全部结论，本轮均独立重做、重新核验，不沿用旧结论。

## 1. 指纹核对（全部与任务简报及 KIT §四一致）

| 文件 | SHA-256 | 大小 | 页数 |
|---|---|---|---|
| print PDF `La-Lucerna-VOL7-fr-ru.pdf` | `c562d1ab93778323916593fc762b7a68152e7f1aef62f216ae9c8445b6a2317f` | 11,197,557 B | 8（1462.5×2025 pt） |
| web PDF `La-Lucerna-VOL7-fr-ru-web.pdf` | `db96c8f88a571ee5752c378775b82cb3c693899f2d99c84d6209912ce65367f6` | 1,280,883 B | 8（1462.5×2025 pt） |
| `.text.md` `2026-w50-fr-ru.text.md` | `1e1475d054f8fd17a1b12ea52498a8f532f7691fdbf9ad51bfeaceeec9d94e37` | 57,223 B | — |

8 个 SVG 的 SHA 与 KIT §四逐一一致（p1 `a9a72cbb…f5dfd`、p2 `55ff8f4b…f241e`、p3 `7bdeea01…79dee`、p4 `718b28e1…4526`、p5 `aae18a7e…25e0e`、p6 `beaa9278…d36d`、p7 `a41f4bd0…a02ab`、p8 `8a23c282…ba535`；其中 p4/p8 为 Q58 sync 后新值，其余 6 页与 fix1 版相同）。

## 2. fix1 五处 + Q58 三联 · 在新产物上核验

核验方法：`expl.py` 源码值 + SVG 逐节点提取（自写 `r2b-extract.py`，只读 ElementTree 解析，2,686 个 text 节点）+ PDF 文字层归一化检索 + 卡面目视。四层中 SVG 提取按 `<text>` 节点切分，跨行换行的长句在 SVG 层须按片段核对，整句以 PDF 文字层为准。

| # | 键（expl.py 行） | 源码值 | SVG | PDF 文字层 | 卡面 |
|---|---|---|---|---|---|
| D1 | `box_senat` (:133) | «Текст направляется в смешанную комиссию.» | 片段在位（P6 «направляется / смешанную / комиссию» 三行） | 整句 1 处 | ✓ P6 «LES PHRASES DES JOURNAUX» 框 |
| D2 | `n_fill5f` (:297) | «Пойти в Футуроскоп» | «Футуроскоп» 在位（P8 答案 72） | 整句 1 处 | ✓ P8 答案栏 |
| L1 | `n_gp3` (:316) | «четыре инфинитива: choisir» | P7 语法栏印 «четыре глагола в инфинитиве – gagner, voter, s'illuminer, choisir.» | n_gp3 本身 0 处（Q99 不在 PRINT_NOTES 内，同设计） | ✓ P7 语法栏 |
| M1 | `writing_instr` (:227) | «Расскажите об огнях, матче или передаче.» | 片段跨行在位 | 整句 1 处 | ✓ P8 写作说明 |
| M2 | `date_12` (:123) | «ПСЖ — «Пари ФК»» | 片段在位（P2 日期表 samedi 12 行） | 整句 1 处 | ✓ P2 日期表 |
| Q58-1 | `content34.py:161` 辩论框 | «sa victoire contre Lille» | 1 处 | 1 处 | ✓ P4 «LE DÉBAT» |
| Q58-2 | `content34.py:193` 题干 58 | «Lille a perdu contre ___ , le promu.» | 1 处 | 1 处 | ✓ P4 微练习 58 |
| Q58-3 | `n_micro4c` (:283) | ««Ле-Ман» выигрывает у «Лилля»» | «Лилля» 在位（P8 答案 58） | 整句 1 处 | ✓ P8 答案栏 |

旧错误串全版清零（归一化检索，SVG + print + web 三处）：«Пойти в кино» 0 处、«Расскажите о огнях» 0 处、«четыре времени» 0 处、«ПСЖ — «Париж»» 0 处、«sa victoire à Marseille» 0 处、«Marseille a perdu contre» 0 处、«выигрывает в Марселе» 0 处。
残留 «возвращается в Национальное собрание» 在 print/web 文字层中恰为 **2 处**，语境均正确：P2 `date_7` 议程行（nouvelle lecture 回国民议会）与 P6 g6 词表（«une nouvelle lecture» 释义），不得改动。

## 3. 机械门禁（独立重跑，全部绿灯）

工作目录：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-ru-round2b/`，日志 `r2b-gates1.log` / `r2b-gates2.log`；抽取工具 `r2b-extract.py`，产出 `p1-une.txt`…`p8-exercices.txt`、`all-svg.txt`、`print.txt` / `web.txt` 及 layout 版。

| 门禁 | 结果 |
|---|---|
| freeze diff（vs core-fr SVG） | RC=0；p1 +158/−25、p2 +315/−44、p3 +157/−39、p4 +201/−45、p5 +198/−38、p6 +173/−33、p7 +291/−36、p8 +899/−215；新增 CJK 34 字，全部 U+3000。深挖（见 §4） |
| p8 extract | 121/150（joined 解析），与 core 同集 |
| p8 compare | **CLEAN**，missing=[]、extra_count=0、keydiff=[150]（开放写作题） |
| occlusion_audit（--selftest） | 自测通过（6 类植入全部触发、干净对照静默）；**0 flags** |
| boxtitle_check | **0 DEFECT**（47 标题、608 正文行、0 OBSERVE、0 marginal） |
| spill_sweep.py | **0 SPILL**（33 boxes、163 candidates，全部 OBSERVE） |
| print/web 文字层 | `pdftotext` 逐字节一致（无 `-layout` 各 58,133 字节；`-layout` 各 115,007 字节，`cmp` 通过） |
| P8 最小字号（PyMuPDF，print p8） | **10.50 pt**，0 个 span < 9.75 pt——符合 SOP §1.1 ≥9.75 pt 下限，低于 11.25 pt 目标（第 4 步让步，同前轮，不列为问题；本次实测 874 spans，KIT 记 872，属计数口径差，最小值一致，非问题） |
| `.text.md` | «VOL.8» 出现 16 次 ✓；«·» 0 处 ✓；ABSTRACT.txt 为一行俄语、无 ASCII 双引号 ✓；8 个 `# Page N` 节齐全 |

## 4. freeze 深挖（461 条被删串逐条核查）

`freeze-diff.json` 全量分析（`freeze-deepdive2.txt`）：被删 461 条中 >60 字符的 25 条全部为讲解层/家具法语串——P7 编者注与读者来信说明（94/92/90/87 字）、P8 写作说明（92 字）、P2 日期栏与答题说明（81/75/63 字）、P6 日历说明与家具（79/78 字）、P1 栏目标语（67 字）、P8 答案区说明（62/60 字），每条均有对应俄语新增串，无一条法语正文长句被删。含数字的被删串全部为家具/答案注脚片段（«Page N sur 8» → «Страница N из 8»；«HEBDOMADAIRE FRANÇAIS VOL.7» → 俄语家具；日期栏法语行 → 俄语日期行；P8 注记号；«29 NOVEMBRE» → «29 НОЯБРЯ» 分两节点印出）或跨行切分产生的碎片（«72. aller (Aller au» 等），无数字 figure 串被移除。新增非西里尔长串最长 59 字，为 P8 答案句按 run 切分后的法语原句（«134. Il est prévu que le Sénat vote le budget. (Prévu que +»），属正常重排，无新增法语正文。

## 5. 150 题逐题重推（全部与答案键一致）

逐题由题干 + 正文重推（答案附录全文已读），编号 1–150 连续、无缺号/重号；Q150 为开放写作题（H ÉCRITURE，B1 徽章）。
分布与 KIT 一致：P1 10 / P2 15 / P3 18 / P4 18 / P5 17 / P6 18 / P7 12 / P8 42（P8 = 109–149 号题干 41 题 + Q150 写作题）；A2 52 / B1 75 / B2 23（徽章与题号逐对核对；P8 的 41 个编号题干按徽章计 A2 16 / B1 18 / B2 7，Q150 计 B1 1，合计 B1 75）。
答案附录 150/150 键齐全（8 个页首键在行首，其余 142 个在行内）；P8 SVG 答案集与 core 一致（p8 compare CLEAN）。
范文 «Mon samedi 12 décembre» 独立重数 **97 词**（空白切分，脚本复核），在 80–100 词范围内。
8 句金句（«LES PHRASES DE LA SEMAINE» / P7）逐句对 P1–P6 正文核对，8/8 逐字一致（第 5 句取自 P5 原文 «La plus âgée, Mandy Goudal (Poitou-Charentes), a 38 ans et deux enfants.»）。
抽查重推要点：Q53/Q54/Q55 比较级（plus vite / plus grand / moins longue）与 Q89/Q90/Q91（plus long / moins simple / aussi important）均为 core 通用操练题，键为自然默认读法，正文无矛盾；Q63 键 B（«par les élèves»：学生投票 4–2 保 Brieuc，Ydriss 由此出局）与正文一致；Q77 «le prime»、Q78 «21 h 10»、Q94 «va»（«Le texte va en nouvelle lecture»）、Q114 «aimé»（avoir + COD 后置不配合）、Q120 «irais»（si + 未完成过去时 → 条件式）均正确。

## 6. 日期 / 星期（`TZ='Europe/Paris' date -d` 逐个核实，全部与刊内标注一致）

2026-10-08 周四、10-10 周六、10-23 周五、11-04 周三、11-09 周一、11-18 周三、11-20 周五、11-22 周日、11-25 周三、11-26 周四、11-27 周五、11-28 周六、11-29 周日、11-30 周一、12-01 周二、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-17 周四、12-18 周五、12-19 周六、12-20 周日、12-24 周四；2027-01-02 周六、01-03 周日、01-04 周一、02-06 周六、04-18 周日（总统大选首轮）。

## 7. 事实核实（本轮独立重算 + 核心冻结事实）

本轮独立重算（不依赖旧报告）：橄榄球 40 = 4×5+4×2+4×3、34 = 4×5+4×2+2×3（双方各 4 达阵、法国 4 罚踢对南非 2 罚踢）；法甲 J12 九场比分进球合计 1+7+4+3+5+2+2+5+4 = 33 ✓，积分 PSG 29、Paris FC 23、Marseille/Brest 21 ✓；SMIC 1,501.94−1,477.93 = 24.01、时薪 12.31→12.51（+1.6%）、全年 +5.3%（1.18%×2.41%×1.6% 复利 ≈ 5.27%）✓；1920 年队照 «106 ans»（2026−1920）✓；Téléthon 自 1987 年起第 40 届（2026−1987+1）✓；寒假 12 月 19 日周六–1 月 4 日周一 ✓；J13 12 月 4–6 日、J14 12 月 11–13 日 ✓。
其余新闻事实（橄榄球决赛细节、J12/J13/J14 赛程、Miss France、灯光节、Star Academy、Téléthon、手球欧锦赛、预算/CMP 投票数、民调区间、3% 税、欧国联抽签、12 月 9 日电影、罢工/火车、圣诞市场、natalophobie 数据）为冻结核心层正文，freeze 差分证实无一法语正文被改动；其外部核实结论沿用 round1（2026-12-01，多源核对，无矛盾），本轮通读全文未发现任何与之矛盾的新表述。

## 8. 8 卡逐张目检（`cards/p1-une.png`…`p8-exercices.png`，1950×2700）

逐张通读，无溢出、无重叠、无页脚压线、无图注错位：

- **P1**：刊头、主标题、1920 年法国队照片及图注、«QUIZ ÉCLAIR» 底部栏、页脚 «Страница 1 из 8» 均正常；«LE MOT DE LA SEMAINE» 俄语注两行，止于分隔线上方，无触线。
- **P2**：Smic/火车/Noël 正文、Bruegel 配图及图注、日期表、练习区均正常；M2 修正 «ПСЖ — «Пари ФК»» 在 12 月 12 日周六行清晰可见；P2-feature 桥接注记止于 «DIRE LA DATE» 分隔线上方、有净空，流末 1px 贴边卡面目视无压线（与已裁决一致）。
- **P3**：Méliès 配图及图注、«ZOOM LES CHIFFRES DE LYON»、«DATES À RETENIR»（«dim. 3 jan. Fin des œuvres» 与正文 «jusqu'au 3 janvier 2027» 一致）均正常；页底留白与核心版同类版式。
- **P4**：Q58 题干 «Lille a perdu contre ___, le promu.» 与辩论框 «sa victoire contre Lille» 均已印出、无溢出；J12 赛果表、«LES CHIFFRES DU SPORT»、微练习栏均正常；无图页，留白均匀。
- **P5**：Chéret 海报及图注、Star Academy 正文、«OÙ SORTIR CETTE SEMAINE»、«LE CINÉMA DU MERCREDI» 均正常。
- **P6**：D1 修正框 «LES PHRASES DES JOURNAUX»（«Le texte part en commission mixte.» — «Текст направляется в смешанную комиссию.»）清晰；预算日历表、Q89 题干、«LE COMPARATIF» 栏均正常。
- **P7**：L1 修正句 «четыре глагола в инфинитиве – gagner, voter, s'illuminer, choisir.» 在语法栏清晰；Littré 版画署名 «Duvivier & Trichon, domaine public» 与 CREDITS 一致；«LE COURRIER DES LECTEURS» 编者注、VOL.8 预告均正常。
- **P8**：D2 答案 72 «aller (Пойти в Футуроскоп)»、M1 写作说明 «Расскажите об огнях, матче или передаче.»、Q58 答案 «Le Mans («Ле-Ман» выигрывает у «Лилля»)" 均在答案栏清晰；范文框、Atget 照片及图注、答案附录（1–150）及页脚 «Страница 8 из 8» 均正常。
- 图片署名：`assets/CREDITS.md` 与正文图注一致（Bruegel《雪中猎人》1565、Bruegel the Elder 1525–1569；Méliès《月球旅行记》1902、Méliès 1861–1938；Chéret 1836–1932；Atget 1857–1927；1920 年法国队合影 «106 ans»；Littré 版画 «Duvivier & Trichon»）；6 图全部公版，P1/P2/P3/P5/P7/P8 各一图，P4/P6 无图。

## 9. 已裁决事项（不列为问题，不重议）

- **Q58 canonical 为 Lille**（14:22 裁决）：三联已按 Lille 落到新产物（§2），旧 Marseille 写法 0 命中。
- **Q99 PRINT_NOTES 设计**（121/150）：29 题无括号注记但答案全部印出，与核心版一致，非缺陷。
- **B4 与 Q117C** 为已知填数轮项，不阻定稿（Q117C «mercredi 26» 为 11 月 26 日周四的干扰项写法，属填数轮已知项）。
- **P8 最小 10.50pt** 为 SOP §1.1 第 4 步让步（≥9.75pt 下限、未达 11.25pt 目标），同前轮，不列为问题。
- **P2-feature 1px 贴边**经目视复核不构成问题。

## 10. 非阻塞观察（不构成问题，不改版）

- P8 答案 59 注记 «(Против «Парижа»)» 把 Paris FC 简写为 «Париж»；键本身完整印为 «Paris FC»，无歧义，不构成问题（与 M2 修的日期表情形不同，那里无全称在前）。
- P1 «Suite en pages 3 et 4» 为冻结核心原文（core-fr P1 同句逐字一致）：读作周六 12 日两条主线——p3 Miss France + p4 巴黎德比——是连贯的，不构成问题。
- Q53/Q89 比较级默认读法与 P6 民调句 «marge d'erreur de 1,5 à 3,1 points» 通用表述、P2 礼物预算 «environ 471,60 €»（有 «environ» 限定）沿用前轮结论，可接受。
- P2 «ET VOUS ?» 俄语说明 «отправьте их в письма читателей» 略显生硬但意思明确，未达问题级别。

## 11. 结论

**定稿。** 本轮为 Q58 同步后从头重做的全量校对（指纹、fix1 五处 + Q58 三联四层核验、全部机械门禁、freeze 461 条深挖、150 题逐题重推、全部日期星期、事实重算、8 卡逐张目检、交叉核对）**零问题**，无须再修。旧 11:08 round2 定稿报告（Q58 同步前结论）已撤销，以本报告为准。
