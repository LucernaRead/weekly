# 独立校对报告 · 第 3 轮（Q117 同步后重校）— Le Lucerna 法语周报 VOL.7 · 德语（de）讲解版（2026-w50-fr-de）

- **结论：定稿。0 个问题。**
- **本轮针对 Q117 同步后新产物**（覆盖旧版 round3 报告；旧版结论针对 fix1b 旧产物，已失效，不再适用）。
- **刊期**：2026-12-07–2026-12-13；VOL.7；8 版；150 题。
- **校对员**：独立校对员（第 3 轮重校，怀疑视角；Q117 同步后从头全量重校，不采信同步结论与旧 round3 结论）。
- **校对时间**：2026-12-02（UTC）。
- **校对范围**：SOP 全文已读（本地版 commit 1462daca）；print PDF + web PDF + 8 SVG + 8 PNG 卡 + `2026-w50-fr-de.text.md` 逐版精读；150 题逐题从题干 + 正文/图表独立重推再与 P8 答案键比对（机械 compare 不作答案正确性的证据）；德语讲解层逐项对照法语正文；事实与日期星期逐项新鲜核验（本轮新做 5 组外部检索，2026-12-02）；机械门禁独立复跑（见 §九）。
- **校对对象核对**：print PDF 11,031,707 B，SHA-256 `7d56b3b9dcddea024731ab35b5069493dc328924223326ef177e45436553352e`；web PDF 1,132,982 B，SHA-256 `15814afc3da47df4f268359beb2ddbde7638a94e678e1456c793cd7bd4793640`；`.text.md` 50,375 B，SHA-256 `89c6661bcc6a27de7d84ded696d05deab1ed1f2fd2a72c64e381af7ab5d6b3bd`——三者均与派单一致，校对对象即 Q117 同步后新产物。终验时三 SHA 再次核对无变。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-de-round3-q117/`（print.txt/web.txt、print-nl.txt/web-nl.txt、freeze-baseline*.log/json、freeze-diff*.log/json、p8-extract/compare、occlusion、boxtitle、spill、sweep、p8-fontsize、textmd-vs-svg-q117.log、run_gates_q117.sh、WORKLOG.md）。
- **说明**：只读核查，未改任何版文件（本报告除外，系派单要求的唯一写操作），未跑 insert.py，未 commit，未 push，未发 Discord，未重渲染成品，未取渲染锁（`freeze.py baseline` 在 scratch 副本里重建，工具自验 shipped SVG 未被改动）。

## 一、Q117 同步逐项验证——五层在位，旧措辞 0 残留

核心 fix3 唯一改动：Q117 干扰项 C `mercredi 26` → `jeudi 26`（11 月 26 日实为星期四）。本版同步改动恰好 1 行（`content8.py:101`，与同步前快照 `pre-sync/content8.py` diff 为 `101c101` 一行）。

| 措辞 | 源码 .py | SVG（归一化） | print 文字层 | web 文字层 | `.text.md` |
|---|---|---|---|---|---|
| `mercredi 26`（旧） | 0 | 0 | 0（layout + 非 layout） | 0（layout + 非 layout） | 0 |
| `jeudi 26`（新） | 4（`content12.py` ×2「jeudi 26 novembre」+ `content8.py` Q117 C + Q119 C） | 4（p1/p6 各 1、p8 2） | 4 | 4 | 4（L41、L105、L989、L993） |
| `mercredi 18`（Q119 A，正确，须保留） | 1 | 1（p8） | 1 | 1 | 1 |
| `dimanche 29`（Q117 B，答案） | 1（题干；注记为德语「Finale Sonntag, den 29.」） | 1（p8 题干） | 1（题干；注记为德语） | 1 | 1（L989 题干） |

- **同步范围核实**：freeze diff（同步前快照 vs 同步后）p1–p7 每页 +0/−0，p8 仅 +1/−1（新增 `C. jeudi 26`、去掉 `C. mercredi 26`），新增 CJK 0；pre-sync 快照 p1–p7 SVG 与现版逐字节相同，pre-sync print PDF SHA（`fddd3605…`）与旧 round3 已验 fix1b 产物相同——同步改动确只在 p8，无其他页被波及。
- **答案键不动**：Q117 仍为 B（`dimanche 29`，决赛确为 29 日）；`content8.py:101` 答案键仍为 `"B"`；P8 答案附录 `117. B (Finale Sonntag, den 29.)` 在位（pdftotext 文本中「117.」与「B」断在两行，见 §十观察 3，非缺失）。
- **Q119 未动**：`content8.py:103`（`n_mcq_b3`）`La CMP a échoué... A. lundi 16　B. mercredi 18　C. jeudi 26` 全文未变；Q119 答案仍为 C（CMP 确于 jeudi 26 失败）；Q119 A `mercredi 18` 正确（11 月 18 日确为星期三），保留无误。
- **D1/D2/L1 与 m1 在位**（各层）：D1 `Der Text geht an den Vermittlungsausschuss.`（expl.py/p6 SVG/print 文字层/`.text.md` 各 1 处；P6 卡面目视在「LES PHRASES DES JOURNAUX」框内）；D2 `Zum Futuroscope gehen`（各 1 处；答案 72）；L1 `vier Infinitive: choisir`（各 1 处；P7 卡面「Grammatik: vier Infinitive — gagner, voter, s'illuminer, choisir.」）；m1 `13. Spieltag: Ergebnisse im VOL.8.`（P1 议程栏在位；SVG 内另两处「13. Spieltag(s)」为 P7 下期预告与 P8 答案 10 注记，均为合法的 13 提及）。
- **fix1b 指示行在位**：`Ergänze den Dialog (Star Academy).` 源码/SVG/print/web/`.text.md` 各 1 处；P5 卡面目视完整，括号闭合、句号在位，其下即页脚线，无截断。

## 二、150 题逐题独立重推——149 题正确，0 题错误，Q150 开放题

- 方法：print PDF 文字层全文 + `.text.md` 逐版精读，每题从题干 + 正文/图表独立推导答案，再与 P8 答案键/答案注逐一比对；不以机械 `p8 compare CLEAN` 代替重推。
- 结果：**149/149 确定性答案正确，0 错误**；Q150 为开放写作题（« Mon samedi 12 décembre »，80–100 词），范文空白符切分 97 词（去纯标点 token 为 92 词，两种口径均在要求范围内）。
- 配对题（字母–释义）：5 组全部对应——P2 Q22–25（22.a 23.b 24.c 25.d）；P4 Q49–52（49.a 50.b 51.c 52.d）；P5 Q73–76（73.a 74.b 75.c 76.d）；P6 Q85–88（85.a 86.b 87.c 88.d）；P8 Q140–144（140.a 141.b 142.c 143.d 144.e）。
- 词库双射：全卷 5 组 « Complétez avec » 逐一核对——P2 日期 {lundi, mardi, mercredi, dimanche}、P3 Q31–34 {27, 19, 9, 12}、P4 Q56–61 {29, Lens, Le Mans, Paris FC, 14e, Katowice}、P5 Q67–72 {samedi, comédie musicale, Soprano, 10, comparer, aller}、P6 Q92–96 {a échoué, ont adopté, va, peut, 18 avril 2027}，均与答案一一对应，无脱节。
- 易混点逐组核对：P2 未来最近时 Q15–18（va augmenter / allons fêter / vas prendre / allez visiter）、P7 Q97–104（a gagné / s'illumine / choisir / seront / plus âgée / vote / échouait / met）、P8 Q130–134（va revenir / venais / a goûté / Selon moi / vote）全部一致；Q135–139 改写题（déjà / plus vite / depuis / futur proche / encore）逐题核对，无不一致；Q113 « propose »（cinéma 单数）、Q114 « aimé »（avoir，无性数配合）、Q120 « irais »（si + imparfait → conditionnel）均正确。
- 抽查重推要点：Q5 201（201+124+15=340，含 15 票弃权）；Q6 33（J12 九场进球逐场加总 1+7+4+3+5+2+2+5+4=33）；Q10 B（13e journée 4–6 déc.，与 agenda_note 13 一致）；Q19 B（1 501,94 €）；Q21 C（+3 200 %：(3600−110)/110≈3172%）；Q42 2（2025 两百万）；Q58 Le Mans（见 §三、§七，按派单为正确，不列问题）；Q72 « aller »；Q77 « le prime »；Q78/Q146 « 21 h 10 »；Q109 lundi；Q117 B（dimanche 29；C jeudi 26 为星期正确、日期错误的合格干扰项）；Q119 C（jeudi 26；A lundi 16 星期对日期错、B mercredi 18 为参议院通过 Sécu 预算之日，非 CMP 失败日）；Q145–149 对话（quelle heure / 21 h 10 / un téléphone / devant la / prime）。
- 编号：题干 1–144 按版连续（P1 1–10 · P2 11–25 · P3 26–43 · P4 44–61 · P5 62–78 · P6 79–96 · P7 97–108 · P8 109–144），Q145–149 在 P8 G 节对话内（`(145)`–`(149)` 占位），Q150 为写作题；答案附录逐号核对 1–150 全在，无缺重。登记表独立复核（freeze 构建副本重跑 `run.py`）：TOTAL 150，分版 10/15/18/18/17/18/12/42，分级 A2 52 / B1 75 / B2 23（含 Q150 计 B1），与 KIT 一致。

## 三、Q58 裁决——正确，不列问题（按派单）

Q58「Marseille a perdu contre Le Mans」是正确的（J11 马赛主场 2–3 负勒芒），不列为问题。本轮复核：P4 辩论框 `sa victoire contre Lille`、Q58 题干 `Lille a perdu contre ___ , le promu.`、P8 注记 `Le Mans gewinnt gegen Lille` 三处在源码/SVG/印/网文字层/`.text.md` 各 1 处；P4 赛果表 `Le Mans – Lille 2-1`（J12）未动；答案键仍为 Le Mans。旧措辞 `Marseille a perdu` / `gewinnt in Marseille` / `victoire à Marseille` 全版 0 命中。

## 四、德语讲解层逐项核对——全部通过

- **expl.py 全量**：310 键，与核心 expl.py 逐键比对，0 缺失、0 多余；与核心的印刷等价性由 freeze diff 覆盖：新增拉丁字符串 487 条为德语讲解层（与 fix1b 同数），移除串抽查（p1/p8）全部为讲解层/家具替换（法语注记、徽章、栏目家具 → 德语对应项），无正文法语串被移除。
- **数字保真**：逐键数字 token 比对，52 处差异全部为德语序数词尾点（„13." vs „13" 等同一数字的不同标点）及 `head_p2ex` 页码 2（核心 `EXERCICES`，德版 `EXERCICES　ÜBUNGEN SEITE 2`，为德语栏头中的页码，非事实数字改动）；其余全部数字值零改动；`agenda_note` 为 13，与核心 `13e` 一致。
- **家具与标题**：刊头/页脚/页码行/栏目条/栏头全部为德语（« FRANZÖSISCHE WOCHENZEITUNG VOL.7 »、« Seite N von 8 » 8/8，print 文字层核对）；法语栏目标题按设计保留（目标语），德语副标齐全；print 文字层 CJK 0 处；« · » 0 处，全角空格分隔符合 §1.1；SVG 内字面 `TO-FILL` 0 处；VOL.8 提及 16 处，与 KIT 一致，全部为预告/指向，无预写结果。
- **德语正确性**：全部德语说明、指示、注释、答案注逐条读过，拼写与语法正确（例：« Der durchgestrichene Preis muss der niedrigste der letzten dreißig Tage sein »；« un prime: die Samstagabendshow »；« immunisé: geschützt, kann nicht gehen »；« une nouvelle lecture: der Text geht zurück an die Versammlung » 均准确）。
- **金句 8/8**：P7 八句逐字出自本期 P1–P6 正文（与旧 round3 同口径复核：P1 橄榄球、P3 灯光节、P1 四动词、P4 赛果、P5 Mandy、P6 预见句、P6 条件句、P3 灯笼句）。
- **事实与算术**：Smic 1 501,94 − 1 477,93 = 24,01 €/月 ✓；时薪 12,31→12,51 €（+1,6 %）✓；J12 9 场 33 球逐场加总一致 ✓；议会票数 115–1 / 458–0 / 201–124（+15 弃权）/ 194–119 与外网一致 ✓（见 §七）；« natalophobie » 3 600 vs 110/月 ≈ +3 200 %、350→12 300 ≈ +3 400 % ✓；1920→2026 = 106 年 ✓；Téléthon 自 1987 年第 40 届 ✓；橄榄球 40–34 计分自洽（4 达阵 + 4 附加 + 4 罚踢 = 40；4 达阵 + 4 附加 + 2 罚踢 = 34）✓。
- **图片**：6 张公共领域图（1920 年法国队、勃鲁盖尔《雪中猎人》、梅里爱《月球旅行记》、夏雷雅典娜喜剧院海报、利特雷版画、阿特热巴黎街景）均带法语图说 + 小字出处，与核心一致；8 张卡面目视均在位，无缺图。
- **ABSTRACT.txt**：一行德语（344 B），无 ASCII 双引号，事实只取本期内容（橄榄球 40–34、灯光节、预算回国民议会、法国小姐 2027 预告、150 题、A2–B2、12 月 7–13 日）。

## 五、日期星期（`date -d`，Europe/Paris）——全部核对无误

2026-11-04 周三、11-09 周一（社议）、11-16 周一（Q119 A 干扰项，星期对日期错）、11-18 周三（Q119 B；参议院通过 Sécu 预算）、11-20 周五（欧国联抽签）、11-22 周日（Astérix avant-premières；Q117 A 干扰项，星期对日期错）、11-23 周一、11-25 周三（Smic 法令）、11-26 周四（CMP 失败/3% 税；Q117 C 与 Q119 C 均正确）、11-27 周五（斯特拉斯堡市场开市）、11-28 周六（星学院/Le Mans–Lille）、11-29 周日（橄榄球决赛；Q117 B 答案）、11-30 周一；12-01 周二、12-02 周三、12-03 周四、12-04 周五（Téléthon 开幕）、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-15 周二（CGT 预告截止口径）、12-17 周四（47 条期限）、12-18 周五、12-19 周六、12-20 周日（手球决赛）、10-08 周四、10-23 周五、09-30 周三、2027-01-03 周日、2027-01-04 周一、2027-01-02 周六（J14 后复赛周末）、2027-02-06 周六（法国–威尔士）、2027-04-18 周日（总统首轮）。文中所有星期与日期均与之相符，无一错配。

## 六、`.text.md` 与 PDF 文字层逐行对照

- 印/网文字层：`pdftotext -layout` 两版各 **103,670 字节，逐字节一致**（`cmp` 通过）；无 `-layout` 各 **50,711 字节，逐字节一致**；各 8 页，1462.5 × 2025 pt；web PDF 1,132,982 B < 7 MB。
- 对照方法：`.text.md` 逐行在 SVG 文本中做 token 子序列核对（题号徽章/标签与题干分属不同 text 元素、配对题词与释义分栏排布，须按子序列而非整行子串核对）。结果：**除 7 行探针伪报外全部在位**——2 行「A2→B1/A2→B2」为箭头空格化差异（SVG 内为「A2 → B1」）、5 行配对题为分栏排版（词列与释义列分开印出，.text.md 导出时拼成「词 — 释义」一对，词与释义逐项均在位）；导出头行 L1–L3 为不印出的导出头行（其要素以刊头形式印出）。**不列为问题**。
- `.text.md`：50,375 B，含 Answers 附录，150/150 逐号核对齐全；无中文指示残留。

## 七、事实外部核实（本轮新做 5 组检索，2026-12-02）

- **Smic**：service-public.gouv.fr 官站——12 月 1 日起 +1,6 %，净月薪 1 501,94 €（原 1 477,93 €，+24,01 €），时薪 brut 12,31→12,51 €，9 日社议后宣布、11 月 25 日法令——与文中全部数字一致。
- **灯光节**：2026 年 12 月 5–8 日，27 件作品，14 国艺术家（含 10 支里昂团队），约 20 处地点；周六/周一/周二 19–23 时、周日 18–22 时，免费；部分作品可见至 2027 年 1 月 3 日（france.fr、jds.fr、passagelyonnais、lightzoomlumiere 一致）。
- **星学院**：第 14 季 prime 于 12 月 5 日周六 21h10，喜剧音乐周，Soprano 与 Angèle（另有 Pomme、Camille Yembe）为嘉宾；十名学生；Cameron 在 11 月 28 日 prime 击败 Félix（« Couleur menthe à l'eau »）获免疫并开场 12 月 5 日 prime；下一 prime 为 12 月 11 日周五（actuanews、stephanelarue、serie-news 一致）。文中只列 Soprano 与 Angèle，与来源不矛盾。
- **Téléthon**：第 40 届，12 月 4–5 日，parrain Patrick Fiori，ambassadeur Gabin，捐款号 36 37（francetelevisions、afm-telethon 一致）。
- **Miss France 2027**：Mandy Goudal 38 岁、Miss Poitou-Charentes、两孩之母、史上最年长候选人；31 人、18–38 岁；决赛 12 月 12 日周六 Arena Futuroscope、TF1 直播；Hinaupoko Devèze（Miss France 2026）加冕继任者（cultactu、c3e、stephanelarue、Wikipedia 一致）。
- 沿用旧 round3 已核实的核心事实（J12 赛果与积分榜、SNCF 圣诞票、12 月 9 日电影、Astérix 80 000 人次），本轮复核文中数字与之一致，未发现矛盾。

## 八、8 版逐版看图——干净

8 张卡（cards/*.png）逐版目视：刊头/图片/答案区在位，无溢出、无重叠、无压页脚、无空白页。逐版要点：P1 刊头/议程「13. Spieltag」/1920 年法国队图/Quiz 在位；P2 日期表与练习 A–D、布鲁盖尔图注；P3 词表与 ZOOM 框、梅里爱图注，Q37 在第三栏顶完整印出；P4 辩论框「sa victoire contre Lille」与 Q58 题干「Lille a perdu contre ___ , le promu.」完整、赛果表未动；P5 夏雷海报图注与 TV 词表、Q62–78 在位，**末行指示 `Ergänze den Dialog (Star Academy).` 完整印出（F1 已修）**；P6 时间线表与练习、新 box « Der Text geht an den Vermittlungsausschuss. »、g6 HINWEIS 框（正确语境）；P7 语法三栏与金句练习、« Grammatik: vier Infinitive »、利特雷图注；P8 A–H 节 + 范文 + 答案附录（58. Le Mans (Le Mans gewinnt gegen Lille)、72. aller (Zum Futuroscope gehen)、99. choisir、**117. La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26**、119. La CMP a échoué... A. lundi 16　B. mercredi 18　C. jeudi 26、117. B (Finale Sonntag, den 29.)、119. C (Der Ausschuss scheitert Donnerstag, den 26.)）+ 阿特热图。细线穿字、栏头出框均无（机械扫查见 §九）。

## 九、机械门禁——全部独立重跑，全绿

| 门禁 | 实测结果 |
|---|---|
| `tools/freeze.py baseline`（**本版构建**，`--build` 本版目录） | **8/8** SVG 字节一致（p1 `2ada5665c4fc820c`、p2 `2173d86acf538029`、p3 `ef0bd022110fceb4`、p4 `e9cda4c8e90ea2b5`、p5 `0c5503be5da5cc93`、p6 `e0fda7b7540bceba`、p7 `8de1d819a1853a97`、p8 `a160b18e76bc6c7c`）；shipped SVG 未被改动 |
| `tools/freeze.py diff`（核心 vs 本版） | 新增 CJK 字符仅 U+3000，共 32 个；新增拉丁串 487 条为讲解层翻译（预期内，core-vs-edition 口径） |
| `tools/freeze.py diff`（同步前快照 vs 同步后） | p1–p7 每页 +0/−0；p8 +1/−1（新增 `C. jeudi 26`、去掉 `C. mercredi 26`）；新增 CJK 0 |
| `tools/p8.py extract --total 150` | 印出注记 **121/150**（parse: joined），与核心同一集合 |
| `tools/p8.py compare`（核心 P8 vs 本版 P8） | **CLEAN**，noted=121，missing=[]、extra_count=0、keydiff=[150]（Q150 开放题，无固定键，预期内） |
| `tools/occlusion_audit.py svg/` | **0 flags**；自检 OK（6 类阳性对照全部触发，干净对照静默） |
| `sweep_text_overflow.py`（PIL 实测字宽，right>1890 或 y>2690） | **0 flags** |
| `tools/boxtitle_check.py`（本版目录） | **0 DEFECT**（37 titles、294 body lines、0 OBSERVE、0 marginal） |
| `tools/spill_sweep.py`（本版目录） | **0 SPILL**（33 boxes、112 candidates、112 OBSERVE，均为邻栏标题/图注/下一节标题等非溢出项） |
| P8 最小字号（PyMuPDF） | print/web 均为 **11.25 pt**（各 502 spans，达 SOP §1.1 目标值） |
| 页脚 | « Seite N von 8 » 8/8 |

## 十、观察记录（非问题，不构成 findings，不需修复）

1. **HINWEIS 注释词与正文的关系**：与旧 round3 相同裁定，本轮复核确认——4 个法语词头只出现在自己的注释行、不出现在对应文章散文里（P2 « une revalorisation » / « un coup de pouce »、P4 « un quintuplé »、P5 « nommé »；« la collecte » 在 P8 Q118 选项中出现，« un corner » 在 P4 Q49 题中出现，全卷口径下算出现）。此点与核心版逐字相同，核心 round1 已就同一组词头裁定（配对/词汇框含少量正文外延词，属词汇教学设计，未作问题计）；德语释义本身全部正确。本轮不推翻该裁定。
2. **P8 注记简写体**：Q22 « don: gegebenes Geld (a) » 为简写体（与 Q144 « Geld, das zum Helfen gegeben wird » 同义），语法可接受，符合 KIT §六「答案注记为简写版」的设计，不改。
3. **民调与研究的出处写法**：P6 民调（« Deux instituts disent la même chose »，Le Pen 31–36 %、Mélenchon 17–19,5 %）与 P2 « natalophobie » 研究（« Une étude de novembre 2026 »）均未点名机构/研究名；区间与算术与公开口径相符，且文中未编造任何具名机构的数据。属核心版冻结写法，本轮不作问题计；若日后收紧出处规则，需在核心层统一处理。
4. **Q139 范文改写**：答案 « On ne connaît pas encore les résultats. » 是对 « les résultats ne sont pas connus pour l'instant » 的合理改写（encore 已用上），可接受的范文答案，不改。
5. **P3 Festwörter « une lumière — was Licht gibt »**：德语略生硬（« was Licht gibt »），但作为词表释义可接受，不改。
6. **P6 Q79–84 题干截断体**：题干以省略号截断（« Le 23 octobre : les recettes... »），为本版统一的选项题干写法，各版一致，非截断缺陷。
7. **导出器日志「!! P7 LITTRE NOSPACE」**：为导出器 stub 重跑的内部提示，非 `run.py` 警告（run.py 零警告）；P7 卡面已目视，Littré 框与图注均在位，无缺失。已知，不列为问题。
8. **已知填数轮项（不阻定稿）**：B4 与 Q117C 为填数轮项（12-04–07 后修），本轮只核实其在位，不重议、不列为问题。Q117C 本轮已由核心 fix3 改为正确星期 `jeudi 26`，填数轮无需再动此项。
9. **旧 round3 门禁口径记录（方法学，非产品问题）**：旧 round3 的 freeze baseline 用的是 `--build CORE --core-svg CORE/svg`（其 `run_gates_round3.sh` 第 10 行），即它验证的是核心法语版构建，不是 fr-de 本版构建；其报告所列哈希（p1 `503b8f32…` 等）是核心版 SVG 哈希。本轮改用 `--build ED --core-svg ED/svg` 独立重跑，本版构建 8/8（p1 `2ada5665…` 等，与同步 baseline 一致）。同步员的 baseline 已覆盖本版，故该口径问题不影响 fix1b 定稿结论的有效性；后续轮次沿用本轮口径（`--build` 指向被校版目录）。
10. **核心 FIX3-LOG 遗留项（核心侧，不在本版交付物内）**：趋势池文件头 « 14 entrées » 与实际 T1–T15（15 条）不符，属核心版文件问题，本版无此文件，不列为本版问题。
11. **pdftotext 断行伪报**：无 `-layout` 与 `-layout` 文本中「117. B」均断为两行（「117.」行尾 + 「B (Finale Sonntag, den 29.)」下行行首），答案键在位，非缺失；P8 答案附录卡面目视亦完整。

## 十一、结论

**定稿。问题清单：0 个。**

- Q117 同步逐项验证通过：`mercredi 26` 产品层 0 残留，`jeudi 26` 五层在位（源码/SVG/印/网文字层/`.text.md`），答案键仍为 B，Q119 未动，D1/D2/L1 与 m1=13 在位，同步改动确只在 p8（freeze diff 前/后仅 p8 +1/−1）；fix1b 指示行与 fix1 四处、Q58 Lille 全部在位。
- 150 题独立重推 149/149 正确，Q150 范文 97 词合规；编号 1–150 连续无缺重；登记表 TOTAL 150（A2 52 / B1 75 / B2 23；分版 10/15/18/18/17/18/12/42）。
- 德语讲解层 310 键零缺失零多余、数字零改动（仅德语序数词尾点差异）；全部日期星期经 `date -d` 核验无误；本轮 5 组外部检索新鲜证实核心事实（Smic 官站数字、灯光节 27 件/14 国、星学院 12-05 prime、Téléthon 40 届、Miss France Mandy 38 岁史上最年长）。
- 机械门禁全绿：freeze baseline（本版构建）8/8、freeze diff 仅 U+3000 新增 32 个 + 讲解层拉丁 487 条、p8 compare CLEAN（121/150，keydiff=[150] 预期内）、occlusion 0 flags（阳性对照自检 OK）、栏头扫查 0、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层逐字节一致（各 103,670 B / 50,711 B）、P8 最小字号 11.25 pt、8 版卡面目检干净。
- **下一步**：按 SOP 定稿后流程交父线核验记账；B4 填数轮项按计划于 12-04–07 填数轮处理（Q117C 已由本次同步修正，无需再动）。
