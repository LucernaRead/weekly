# 独立校对报告 · 第 1 轮 — Le Lucerna 法语周报 VOL.7 · 德语（de）讲解版（2026-w50-fr-de）

- **刊期**：2026-12-07–2026-12-13；VOL.7；8 版；150 题。
- **校对员**：独立校对员（第 1 轮，怀疑视角）；**结论：未定稿——1 项小问题（m1）**。按 SOP §8.4：改 expl.py → 整期重渲染 → 从头再做一轮全量校对；直到一整轮零问题才算定稿。
- **校对时间**：2026-11-30（UTC）。
- **校对范围**：SOP 全文已读（本地版 commit 1462daca）；print PDF `La-Lucerna-VOL7-fr-de.pdf` + web PDF + 8 SVG + 8 PNG 卡 + `2026-w50-fr-de.text.md` 逐版精读；150 题逐题从题干 + 正文/图表独立重推再与 P8 答案键比对（机械 compare 不作答案正确性的证据）；德语讲解层逐项对照法语正文；事实与日期星期逐项核验；机械门禁独立复跑（见 §五）。
- **校对对象核对**：print PDF 11,031,758 B，SHA-256 `cbc954babd9bc35b43e18879f8269ba7b0798e1191850f241c79c4b6238a9919`；web PDF 1,133,043 B，SHA-256 `c35fd53a27956489303d33b767e60c2178e1f8ba41764a0250c39226dd7a47c8`；`.text.md` 50,390 B，SHA-256 `a75a17e07e46e5647640a791cc2286c70f32629f98711909f83f8f7248eb2a81`——三者均与 KIT §四一致，校对对象即协调员核验的收尾版。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-de-proof1/`（print.txt、web.txt、p8-extract.json、p8-compare.json、freeze-baseline.log、freeze-diff.json、freeze-diff.log、occlusion.log、sweep-frde.log、boxtitle.log、cjk-check.txt）。
- **说明**：只读核查，未改任何版文件，未跑 insert.py，未 commit，未 push，未发 Discord，未重渲染成品（`freeze.py baseline` 重建副本写进 scratch，shipped SVG 经工具自验未被改动）。

## 一、问题清单——1 项小问题

### m1 — P1 `agenda_note`：核心 « 13e journée » 被译成 « 14. Spieltag »，数字在翻译中变了，KIT 无记录

- **位置**：P1 右栏 « CETTE SEMAINE / JOUR PAR JOUR » 日程表下方小字（SVG p1-une，卡片 p1-une.png 目视确认）：« 14. Spieltag: Ergebnisse im VOL.8. »
- **证据**：
  - 核心 expl.py：`"agenda_note": "13e journée : résultats dans le VOL.8."`；本版 expl.py：`'agenda_note': '14. Spieltag: Ergebnisse im VOL.8.'`。
  - 同批 fan-out 的英、西版均保留 13：en « Matchday 13: results in VOL.8. »、es « Jornada 13: resultados en el VOL.8. »（`scratch-fr-fanout-A/translate_expl.py` 第 43/690 行；德版第 366 行是唯一的 14）。
  - 本版内同一数字的其余译法全部忠实：`teaser_note` « die Ergebnisse des 13. Spieltags »、P8 注记 `n_q4` « 13. Spieltag: 4.–6. Dez. »、P4 `n_micro4e` « 14. Spieltag: 11.–13. Dez. »。302 个键 en/de 数字集合逐键比对：仅此一处是真正的数字改动（另两处差异是 « 7 p.m. » → « 19 Uhr » 的制式换算）。
- **定性**：孤立看 « 14. Spieltag: Ergebnisse im VOL.8 » 并不假（J14 赛果确实也在 VOL.8，见 P4 « Les résultats seront dans le VOL.8 »），但它不是核心注记的翻译：核心写的是 13e journée，且 KIT 未记录任何有意的更正。讲解层数字不得在翻译中无声改动。
- **修正**：expl.py `agenda_note` 改回 « 13. Spieltag: Ergebnisse im VOL.8. »；若协调员认定核心的 13e 在此位置本身是错的、14e 才是 intended，则改为在 KIT 中写明更正理由（并同步核心与英/西版），不要只改德版一个数。

## 二、150 题逐题独立重推——149 题正确，0 题错误，Q150 开放题

- 方法：8 页 print PDF 文字层全文精读，每题从题干 + 正文/图表独立推导答案，再与 P8 答案键/答案注逐一比对；不以机械 `p8 compare CLEAN` 代替重推。
- 结果：**149/149 确定性答案正确，0 错误**；Q150 为开放写作题（« Mon samedi 12 décembre »，80–100 词），无固定答案键，范文 97 词（空白符切分），在要求范围内。
- 配对题（字母–释义，印刷版 SVG 原文核对）：5 组全部对应——P2 Q22–25（a l'argent donné pour aider / b une petite bougie / c changer d'avis après un achat / d la pluie qui gèle sur les routes → 22.a 23.b 24.c 25.d）；P4 Q49–52（a coin du terrain / b rivaux proches / c après une faute / d garde le but → 49.a 50.b 51.c 52.d）；P5 Q73–76（a direct du samedi soir / b lieu du tournage / c un film, à une heure précise / d achat moins cher → 73.a 74.b **75.c** 76.d）；P6 Q85–88（a élu du Sénat / b dire non / c décider ensemble / d groupe qui prépare → 85.a 86.b 87.c 88.d）；P8 Q140–144（a élu du Sénat / b joueur qui a gagné / c sort qui fait les groupes / d boisson chaude de Noël / e l'argent donné pour aider → 140.a 141.b 142.c 143.d 144.e）。
- 词库双射：全卷 5 组 « Complétez avec » 逐一核对——P2 日期 {lundi, mardi, mercredi, dimanche}、P3 Q31–34 {27, 19, 9, 12}、P4 Q56–61 {29, Lens, Le Mans, Paris FC, 14e, Katowice}、P5 Q67–72 {samedi, comédie musicale, Soprano, 10, comparer, aller}、P6 Q92–96 {a échoué, ont adopté, va, peut, 18 avril 2027}，均与答案一一对应，无脱节。
- Q75 类防漏（题干不定式与答案注不定式逐组核对）：P2 未来最近时 Q15–18（augmenter→va augmenter、fêter→allons fêter、prendre→vas prendre、visiter→allez visiter）、P7 Q97–104（gagner→a gagné、s'illuminer→s'illumine、être→seront、âgée→plus âgée、voter→vote、échouer→échouait、mettre→met）、P8 Q130–134（revenir→va revenir、venir→venais、goûter→a goûté、voter→vote）全部一致；Q135–139 改写题（déjà / plus vite / depuis / futur proche / encore）亦逐题核对，无不一致。
- 抽查重推要点：Q5 201（201+124+15=340）；Q10 B（13e journée 4–6 déc.）；Q19 B（1 501,94 €）；Q21 C（+3 200 %）；Q42 2（2025 两百万）；Q58 Le Mans（初疑后证实：J11 马赛主场 2–3 负勒芒，核心 round1/round3 已外网证实，P4 辩论 « après sa victoire à Marseille » 前提亦为真，**不要当错修掉**）；Q72 « aller »；Q77 « le prime »；Q78/Q146 « 21 h 10 »；Q109 lundi；Q113 « propose »（cinéma 单数）；Q114 « aimé »（avoir，无性数配合，« aimée » 为陷阱）；Q145–149 对话（quelle heure / 21 h 10 / un téléphone / devant la / prime）。
- 编号：1–150 连续无缺重（按版 P1 1–10 · P2 11–25 · P3 26–43 · P4 44–61 · P5 62–78 · P6 79–96 · P7 97–108 · P8 109–150）；分级徽章 SVG 实测与核心版逐数相同（白字徽章 A2 49 / B1 65 / B2 20；独立文本 A2 52 / B1 68 / B2 22——KIT 的 A2 52 / B1 75 / B2 23 是按题登记口径，含区间题与 Q150 计 B1，两种口径均与核心一致，无改动）。

## 三、P8 三处注记核查（任务指定）——均为法语动词形态/时态教学内容，非漏译

| 注记 | 核查 |
|---|---|
| Q17 « tu → vas » | 法语动词形态：futur proche，aller 现在时第二人称单数 vas（tu vas prendre le train）；冻结键 `n_futur3`，与核心逐字相同。✓ |
| Q104 « mettre → met » | 法语动词形态：mettre 现在时第三人称单数 met（on met des lumignons）；冻结键 `n_gp8`，与核心逐字相同。✓ |
| Q138 « Futur proche + préparer » | 法语时态教学：futur proche（aller + infinitif）+ 动词 préparer（nous allons préparer nos affaires）；冻结键 `n_e4`，与核心逐字相同。✓ |

三处均是所教的法语形式与时态名本身，保留法语正确；德语版其余 8 个同类冻结键（`stem_e1`–`stem_e5` 法语改写句、`n_futur2/4`、`n_neg1/2`）亦与核心逐字相同，无漏译。

## 四、德语讲解层逐项核对——除 m1 外全部通过

- **expl.py 全量**：310 键，德版与核心逐键比对，0 缺失、0 多余；19 个与核心值完全相同的键全部合规（`note_wrap` 配置；`MICRO-DRILLS`、`NIVEAU A2/B1/B2` 栏目标签沿用；5 条 `stem_e1`–`stem_e5` 冻结法语改写句；`tu → vas` / `mettre → met` / `Futur proche + préparer` 等法语形态注记；`21 h 10`）。
- **数字保真**：en/de 302 键数字集合比对，仅 m1 一处真改动（其余为 7 p.m.→19 Uhr 制式换算）；德版内 13e/14e 的其余 3 处（teaser_note、n_q4、n_micro4e）均忠实。
- **家具与标题**：刊头/页脚/页码行/栏目条/栏头全部为德语（« FRANZÖSISCHE WOCHENZEITUNG VOL.7 »、« Seite N von 8 » 8/8）；法语栏目标题按设计保留（目标语），德语副标齐全；无中文残留（可见文本 CJK 0 处；P1 的 3 个 CJK 字符是三色蛾 logo `<title>Lucerna 三色蛾</title>` 的元数据，与核心逐字相同，非可见文本）。
- **德语正确性**：全部德语说明、指示、注释、答案注逐条读过，拼写与语法正确（例：« Der durchgestrichene Preis muss der niedrigste der letzten dreißig Tage sein » 是核心法语注记 « Le prix barré doit être le plus bas des trente derniers jours » 的忠实翻译，非德版自加事实）。
- **TO-FILL**：SVG 内字面 `TO-FILL` 0 处；VOL.8 提及 16 处，与 KIT 一致，全部为预告/指向，无预写结果；« · » 0 处，全角空格分隔符合 §1.1。
- **金句 8/8**：P7 八句逐字出自本期 P1–P6 正文（独立抽查 8/8）。
- **事实与算术**：Smic 1 501,94 − 1 477,93 = 24,01 €/月 ✓；时薪 12,31→12,51 €（+1,6 %）✓；J12 9 场 33 球逐场加总一致 ✓；议会票数 115–1 / 458–0 / 201–124 / 194–119 与核心一致 ✓；« natalophobie » 3 600 vs 110/月 ≈ +3 200 %、350→12 300 ≈ +3 400 % ✓；1920→2026 = 106 年 ✓；Téléthon 自 1987 年第 40 届 ✓；橄榄球 40–34 计分自洽（4 达阵 + 4 附加 + 4 罚踢 = 40；4 达阵 + 4 附加 + 2 罚踢 = 34）✓。
- **日期星期**（`date -d`，Europe/Paris）：全部核对无误——11 月 25 日周三（法令）、26 日周四（CMP/3% 税）、27 日周五（斯特拉斯堡市场开市）、28 日周六（星学院）、29 日周日（橄榄球决赛）、12 月 1 日周二、4 日周五（Téléthon 开幕）、5 日周六、6 日周日、7 日周一、8 日周二、9 日周三、10 日周四、11 日周五、12 日周六、13 日周日、17 日周四（47 条期限）、18 日周五、19 日周六、20 日周日（手球决赛）、2027 年 1 月 3 日周日、1 月 4 日周一、2 月 6 日周六（法国–威尔士）、4 月 18 日周日（总统首轮）。
- **图片**：6 张公共领域图（1920 年法国队、勃鲁盖尔《雪中猎人》、梅里爱《月球旅行记》、夏雷雅典娜喜剧院海报、利特雷版画、阿特热巴黎街景）均带目标语法语图说 + 小字出处，与核心一致。
- **ABSTRACT.txt**：一行德语，无 ASCII 双引号，事实只取本期内容（橄榄球 40–34、灯光节、预算回国民议会、法国小姐 2027 预告、150 题、A2–B2、12 月 7–13 日）。
- **`.text.md`**：50,390 B，含 Answers 附录，150/150 逐号核对齐全（print 文字层扁平化复核亦 150/150）；无中文指示残留。

## 五、机械门禁——全部独立重跑

| 门禁 | 实测结果 |
|---|---|
| `tools/freeze.py baseline`（本版目录重建） | **8/8** SVG 字节一致；SHA 与 KIT §四逐项一致；shipped SVG 未被改动 |
| `tools/freeze.py diff`（核心 vs 本版） | 新增 CJK 字符仅 U+3000（全角空格分隔符），共 32 个；移除串逐条审过，全部为讲解层/家具（法语文章句无一移除；唯一数字串是 m1 的 `agenda_note`） |
| `tools/p8.py extract --total 150` | 印出注记 **121/150**（parse: joined），与核心同一集合 |
| `tools/p8.py compare`（核心 P8 vs 本版 P8） | **CLEAN**，noted=121，missing=[]、extra_count=0、keydiff=[150]（Q150 开放题，无固定键，预期内） |
| `tools/occlusion_audit.py svg/` | **0 flags**；自检 OK（6 类阳性对照全部触发，干净对照静默） |
| `sweep_text_overflow.py`（本版定向重跑，right>1890 或 y>2690） | **0 flags** |
| `tools/boxtitle_check.py`（本版目录） | **0 DEFECT**（37 titles、294 body lines、0 OBSERVE、0 marginal） |
| print/web 文字层 | `pdftotext` 逐字节一致，各 **50,733 B**；各 8 页，1462.5 × 2025 pt；web PDF 1,133,043 B < 7 MB |
| P8 最小字号（PyMuPDF） | print/web 均为 **11.25 pt**（= SOP §1.1 目标，≥ 9.75 pt 下限） |
| 页脚 | « Seite N von 8 » 8/8 |

## 六、8 版逐版看图——干净

8 张卡（cards/*.png）逐版目视：刊头/图片/答案区在位，无溢出、无重叠、无压页脚、无空白页；P1 日程表小字含 m1 的 « 14. Spieltag »（内容问题见 §一，版式本身无溢出）；P2 日期表与练习 A–D、P3 词表与 ZOOM 框、P4 配对题 a–d 与 MICRO-DRILLS、P5 海报图注与 TV 词表、P6 时间线表与练习、P7 语法三栏与金句练习、P8 A–H 节 + 范文 + 答案附录 + 阿特热图均干净。细线穿字、栏头出框均无（机械扫查见 §五）。

## 七、观察记录（非问题，不构成 findings，不需修复）

1. **HINWEIS 注释词与正文的关系**：全部 HINWEIS 框逐项核对；4 个法语词头只出现在自己的注释行、不出现在对应文章散文里——P2 « une revalorisation » / « un coup de pouce »、P4 « un quintuplé »、P5 « nommé »（« la collecte » 在 P8 Q118 选项中出现，« un corner » 在 P4 Q49 题中出现，全卷口径下算出现）。此点与核心版逐字相同，核心 round1 已就同一组词头裁定（« 注释词均真实出现在正文里（P3 “la couronne”、P5 “nommé” 为同词根派生，未作问题计）；配对/词汇框含少量正文外延词，属词汇教学设计，未作问题计 »），round2 复核确认；德语释义本身全部正确。本轮不推翻该裁定，记为观察：若协调员日后收紧此规则，需在核心层统一处理（向文章补词或换词头），不应只改德版。
2. **P8 注记简写体**：Q22 « don: gegebenes Geld (a) » 为简写体（与 Q144 « Geld, das zum Helfen gegeben wird » 同义），语法可接受，符合 KIT §六「答案注记为简写版」的设计，不改。

## 八、结论

**未定稿。1 项小问题（m1，P1 `agenda_note` 13→14）。** 其余全量校对零问题：150 题重推 0 错、德语讲解层除 m1 外全部忠实正确、机械门禁全绿、8 版目检干净。修复 m1（expl.py 一词 + 重渲染）后须从头再做一轮全量校对，零问题方可定稿。
