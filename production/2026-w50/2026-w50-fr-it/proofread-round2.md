# 校对报告 — W50 fr-it（2026-w50-fr-it）第 2 轮独立校对

- 校对员：第 2 轮独立校对员（subagent）
- 校对对象：`production/2026-w50/2026-w50-fr-it/`（法语核心 + 意大利语讲解版），fix4 后产物
- 校对时间：2026-12-02
- 依据：SOP 全文（已读）；本版 `SYNC-LOG.md`（fix4 + Q117 章节）、core-fr `FIX4-LOG.md`、上一轮 `proofread-round3.md` 已读
- 工作方式：只读核验。未改任何版文件、未重渲染、未跑 `lint --write`、未 git add/commit/push、未碰其他周、未发 Discord。未直接 import `content*.py`。全部工作日志与门禁输出在 `hidden_files/w50/scratch-fr-it-round2/`。

## 结论：定稿

本轮全量校对（fix4 五层逐项复核 + 150 题逐题重推 + 全部日期星期核验 + 事实外部新鲜核实 + 8 版逐版目检 + 全部标准门禁独立重跑）**未发现任何问题**。本版此前已定稿交付（计入 40/130），本次为同步 fix4 后的重新确认——定稿即重新确认交付，计数不变。

上一轮 round2（2026-12-01，fix1 态）记录的 KIT 数字滞后项（`485` → `483`）本轮核实已解决：`WEEKLY-KIT.md` 现三处均记 483，并附注「原记 485 系对照 02:44 interim 核心」，仅存的一处 `485` 为该历史附注本身，正确无误。

## 一、盘上成品核实

| 项目 | 实测 | 结论 |
|---|---|---|
| print PDF | 8 页，11,026,490 B，SHA-256 `ca64890e2ddb9dca5841564ca9e7479eed05b462996e83c45eb4f7e4f0c2134a` | 与任务书一致 ✓ |
| web PDF | 8 页，1,127,783 B，SHA-256 `152e6a9e4d3940d1f81ae4bbf50975a10e625deb6b45d2d765991dbfd9c48d26` | 与任务书一致 ✓（< 7 MB） |
| .text.md | 50,167 B，SHA-256 `a1a2ce20e6122c2918ab6eb3fa1aa8e1eaa2a41bbeff81c1fe11e88c19d274c5` | 与任务书一致 ✓ |
| print/web 文字层 | pdftotext 无 layout 各 50,454 B，逐字节相同；逐页 `-layout` 各 106,132 B，归一化后逐字相同 | 一致 ✓ |
| P8 最小字号 | print 11.25pt / web 11.25pt（PyMuPDF 实测，P8 495 spans，两版相同） | ≥ 9.75pt 下限，达 11.25pt 目标 ✓ |
| TO-FILL / TODO / FIXME | `.text.md` 与 print 文字层 0 处；仅源码注释（`expl.py:7`、`content12.py:5`，关于 VOL.8 占位）与 SVG grep 0 | 占位完好 ✓ |
| VOL.8 指向 | 16 处，均为预告（Téléthon 总额、J13/J14 赛果、法国小姐结果、参议院 12 月 9 日投票后续、灯光节总结等），无预写赛果 | ✓ |

## 二、fix4 五层逐项复核（源码 / SVG / print 文字层 / web 文字层 / .text.md）

| # | 键 / 位置 | 源码 | SVG | print | web | .text.md | 结论 |
|---|---|---|---|---|---|---|---|
| Q117 | `jeudi 26` ×4（题干 4、答案 119、P1 议程注记、P6 日程表） | 4 | 4 | 4（逐词序列） | 4（逐词序列） | 4 | ✓ 旧串 `mercredi 26` 全卷 0 处 |
| F7 | `annulée par le Sénat, défendue par les députés`（P6 导语） | 1 | 1（逐词序列） | 1（逐词序列） | 1（逐词序列） | 1 | ✓ 旧串 `rétablie par le Sénat` / `refusée par les députés` 全卷 0 处 |
| F8 | `340 euros, selon le baromètre Cofidis / CSA de novembre 2026`（P2） | 1 | 1（逐词序列） | 1（逐词序列） | 1（逐词序列） | 1 | ✓ 旧串 `471,60` 全卷 0 处 |
| D1 | `Il testo va alla commissione mista.`（P6 引用框） | 1 | 1 | 1 | 1 | 1 | ✓ |
| D2 | `Andare al Futuroscope`（Q72 答案注记） | 1 | 1 | 1 | 1 | 1 | ✓ |
| L1 | `quattro infiniti`（P7 gp3 标题） | 1 | 1 | 1 | 1 | 1 | ✓ 全串 `quattro infiniti: choisir` 仅源码登记表；P8 只印 `99. choisir`，属设计（见 SYNC-LOG） |
| Q58 | `58. Le Mans`（P8 答案） | 0（注记仅存于 `expl.py` 意语 gloss，属设计） | 1 | 1 | 1 | 1 | ✓ 正确（J11：2026-11-22，Marseille 2–3 Le Mans） |

注：整串计数在 PDF 文字层为 0 的两处（F7、F8）仅因换行/分栏拆散，逐词序列在各页均完整连续，与 SYNC-LOG 所述现象一致，非缺失。

## 三、法语正文与 core-fr 比对（冻结正文）

- `content56.py`、`content7.py`、`content8.py`、`bslib4.py` 与 core-fr **逐字节相同**。
- `content12.py` / `content34.py` 仅差 5 处已知字号补丁（sommaire_title 24→23、head_budget3 23→21、head_mots_fetes 23→21、head_chiffres 23→20、head_mots_tennis 23→22）。
- 法语正文逐字与核心一致；`.text.md` 与 core-fr `.text.md` 的 808 行差异全部为意大利语讲解层替换法语讲解层。
- P1 目录页码与各版实际内容一致；页脚 `Pagina N di 8`、VOL.7、刊期 7–13 dicembre 2026 全卷一致。

## 四、意大利语讲解层（`expl.py`，363 行，全读）

- 全部意大利语；法语仅出现在 gloss 词头、冻结法语句干 `stem_e1`–`stem_e5`、`Punto di grammatica` 行内的法语形态、法语家具标题——均属设计。
- 全部 gloss 词头（g1–g6）与全部词表词头均真实出现在法语正文中。
- 印出值中 CJK 字符 0 个；U+3000 分隔符 83 处，属预期。
- P7 8 句金句逐字对照 P1–P6 正文：**8/8  verbatim**（第 5 句 `La plus âgée, Mandy Goudal…` 在 P5 原文逐字在位）。

## 五、150 题逐题重推（题面 / 原文 / 图表再验算）

题干 1–149 齐全；Q150 为开放写作题（H 节，无编号题干，属设计）；答案 1–150 全部在位。逐题对照题面、原文、图表重推，答案键全部正确。

- Q1–10：40 / Attissogbe / treize / 26 / 201 / 33 / B / B / C（5 buts）/ B（13e journée 4–6 déc.）✓
- Q11–14 日期填空：lundi / mardi / mercredi / dimanche ✓
- Q15–18 futur proche：va augmenter / allons fêter / vas prendre / allez visiter ✓
- Q19–21：B（1 501,94 €）/ A（无罢工公告）/ C（+3 200%）✓
- Q22–25 配对：don→a、lumignon→b、se rétracter→c、pluie verglaçante→d ✓
- Q26–30 Vrai/Faux：V / F / V / F / V ✓
- Q31–34 词库 {27, 19, 9, 12} ✓；Q35–37 ne…jamais/pas 改写 ✓；Q38–43：Lyon / 8 / 2 h 12 / gratuite / 2 / 38 ans ✓
- Q44–48：A / B / A / B / A ✓；Q49–52 配对：corner→a、derby→b、coup franc→c、gardien→d ✓；Q53–55 比较级：plus vite / plus grand / moins longue ✓
- Q56–61 词库 {29, Lens, Le Mans, Paris FC, 14e, Katowice} ✓（Q58 见 §二）
- Q62–66：B / B / B / A / C（vendredi，12 月 11 日为周五）✓
- Q67–72 词库 {samedi, comédie musicale, Soprano, 10, comparer, aller} ✓；Q73–76 配对：prime→a、plateau→b、séance→c、bonne affaire→d ✓；Q77 le prime、Q78 21 h 10 ✓
- Q79–84 日程表读数：B / B / B / B / B / C（18 avr. 2027）✓
- Q85–88 配对：sénateur→a、rejeter→b、vote→c、commission→d ✓（Q87 定义偏松但配对唯一，见 §九观察项 3）
- Q89–91 比较级：plus long / moins simple / aussi important ✓；Q92–96 词库 {a échoué, ont adopté, va, peut, 18 avril 2027} ✓
- Q97–104：a gagné / s'illumine / choisir / seront / plus âgée / vote / échouait / met ✓
- Q105–108 改错：La France a gagné le titre. / Le Sénat vote mercredi. / Il est prévu que le Sénat vote le budget. / La Fête des Lumières commence samedi 5 décembre. ✓
- Q109–116 完形：lundi / Lyon / résultats / goûté / propose / aimé / jouent / écrit ✓
- Q117–124：B（dimanche 29）/ A / C（jeudi 26）/ B（irais）/ A（semble）/ B（jouent）/ A（Jeunet）/ B（le 5 déc.）✓
- Q125–129 阅读：A / B / A / A / A ✓；Q130–134：va revenir / venais / a goûté / Selon moi / vote ✓
- Q135–139 改写：déjà / plus vite / depuis / futur proche / encore ✓
- Q140–144 配对：sénateur→a、vainqueur→b、tirage→c、vin chaud→d、don→e ✓；Q145–149 对话：quelle heure / 21 h 10 / un téléphone / devant la / prime ✓；Q150 开放写作题 ✓

算术复核：SMIC 1501,94 − 1477,93 = 24,01；J12 九场进球 1+7+4+3+5+2+2+5+4 = 33；natalophobie 3600/110 ≈ 32,7×（+3 200%）、12300/350 ≈ 35,1×（+3 400%）；范文 97 词（80–100 词内）✓。

## 六、日期 / 星期（`TZ='Europe/Paris' date -d`，30 个日期逐一核验）

全部一致：2026-11-16 周一、11-18 周三、11-20 周五、11-22 周日、11-26 周四、11-27 周五、11-28 周六、11-29 周日、11-30 周一、12-01 周二、12-02 周三、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-09 周三、12-11 周五、12-12 周六、12-13 周日、12-17 周四、12-18 周五、12-19 周六、12-24 周四、2027-01-03 周日、2027-01-04 周一、2027-02-06 周六、2027-04-18 周日、2026-11-09 周一。

## 七、事实外部新鲜核实（2026-12-02 浏览器检索）

- **F7**：参议院 11 月 16–17 日夜采纳修正案 n°323（art. 35 ter），废止 2023 年改革的暂停，200–129（scrutin n°112）；众议员拒绝收回暂停（Olivier Henno：« Nous n'avons pas l'intention d'y renoncer »，Le Figaro）；11 月 26 日 CMP 失败正因此点（nosparlementaires.fr、carriva.fr、retraiteenfrance.fr、Public Sénat）。✓
- **F8**：Cofidis 官方新闻稿 2026-11-04，第 10 届圣诞晴雨表（CSA Research）：礼物均价 **340 €**（较 2025 年 +43），总预算 581 €，餐饮 132 €，交通 33 €，中位数 400 €，n=1 009，2026 年 10 月 6–8 日。✓
- **橄榄球决赛**：法国 40–34 南非，Twickenham，2026 年 11 月 29 日周日，Attissogbe 终场哨后第 84 分钟达阵，法国 13 对 15，四次达阵各四，Ramos 4 罚球 + 4 转换，法国周一登顶世界第一，首个国家锦标赛冠军；下场法国–威尔士 2027-02-06（AFP / Reuters / Boursorama / Sportradar / itsrugby）。✓
- **法甲 J12**：九场比分逐场核实（Brest–Paris FC 1-0、Angers–Lens 2-5 Sima 五球、Le Havre–Strasbourg 1-3、Le Mans–Lille 2-1、Nice–Troyes 4-1 Wahi 帽子戏法、PSG–Lorient 2-0、Auxerre–Marseille 0-2、Toulouse–Rennes 3-2、Lyon–Monaco 1-3）；积分 PSG 29、Paris FC 23、Marseille/Brest/Lille 21；Q58 Le Mans–Lille 2-1（11 月 28 日周六）正确；Le Mans 11 月 22 日 J11 亦 3-2 胜 Marseille。✓
- **J13/J14 赛程**：J13 12 月 4–6 日、J14 12 月 11–13 日逐场核实（Auxerre–Toulouse 周五 20h45；PSG–Paris FC 周六 17h15；Nice–Lens、Angers–Strasbourg、Brest–Troyes、Le Havre–Le Mans 周六 20h45；Lyon–Marseille 周日 20h45）；冬歇，2027 年 1 月 2–3 日周末恢复。✓
- **SMIC**：2026 年 12 月 1 日 +1,6%，净 1 501,94 €（原 1 477,93，+24,01），时薪毛 12,31→12,51 €，法令 n°2026-1082（2026 年 11 月 25 日），11 月 9 日社会会议后宣布，2026 年第三次上调，全年 +5,3%（service-public.gouv.fr / 劳动部）。✓
- **法国小姐 2027**：2026 年 12 月 12 日周六，Futuroscope Arena，31 位候选人，TF1 21h10，Jean-Pierre Foucault 第 32 次连续主持（与 Thierry Baumann），主题 « Les Miss et la mode »（11 月 13 日公布），Hinaupoko Devèze 为继任者加冕，Mandy Goudal（Poitou-Charentes）38 岁史上最年长、两个孩子、首位母亲；Marie Villez（Picardie）文化常识奖 16,5/20（11 月 19 日测试、21 日公布）；年龄 18–38 岁。✓
- **Téléthon 2026**：12 月 4–5 日，第 40 届，赞助人 Patrick Fiori，大使 Gabin，36 37，自 1987 年起（France Télévisions / AFM-Téléthon）。✓
- **里昂灯光节 2026**：12 月 5–8 日，27 件作品，14 国艺术家，约 20 个场地，19h–23h（周日 18h–22h），免费，约 200 万观众（2025 年 2 000 000）；火炬游行 12 月 8 日周二，Saint-Jean → Fourvière；部分作品（Paseo d'hiver，rue de la République）展至 2027 年 1 月 3 日；1643 年瘟疫誓愿 / 1852 年起源。✓
- **12 月 9 日电影**：《Changer l'eau des fleurs》（Jeunet，Leïla Bekhti 饰墓园管理员，原著 Valérie Perrin，**2h12**）；《Mariage au goût d'orange》（Honoré，Adèle Exarchopoulos、Vincent Lacoste、Paul Kircher，七兄妹，1978 年南特婚礼）；《Wildwood》（Laika，Travis Knight）；《Le Chat chapeauté》（法语配音 Ahmed Sylla）；《Everybody Digs Bill Evans》（Grant Gee）。Astérix《Le Royaume de Nubie》12 月 2 日上映，11 月 22 日周日预映 80 000+ 人次（AFP）。✓
- **女子手球欧锦赛 2026**：E 组 Katowice（Spodek），法国–波兰 12 月 5 日周六 18h、法国–法罗群岛 12 月 7 日周一 20h30、乌克兰–法国 12 月 9 日周三 20h30；主轮 11/13/15/16 日，半决赛 18 日，决赛 20 日；5 个主办国；小组赛仅 beIN SPORTS；热身法国–德国 11 月 26 日 Stuttgart 32–27 负、11 月 28 日 Neu-Ulm 34–34 平（FFHandball）。✓
- **星学院 S14**：自 2026 年 10 月 10 日起，Vianney 赞助人，Mosimann 总监，Nikos Aliagas 主持，主题曲 « Dans un autre monde »（Céline Dion）；Ydriss（19 岁）11 月 28 日周六淘汰，学员 4–2 投票选 Brieuc，公众救 Mélina，老师救 Leeloo；Cameron 以 « Couleur menthe à l'eau »（Eddy Mitchell）胜 Félix，免疫，12 月 5 日开场；剩 10 名学员；12 月 5 日档期为音乐喜剧（Ladislas Chollat），嘉宾 Soprano + Angèle（+ Pomme、Camille Yembe）；下档期破例为 12 月 11 日周五（巡演档期）。✓
- **3% 税**：参议院 2026 年 11 月 26 日采纳修正案 I-3054 rect. bis（Cédric Vial + 8 位同僚），对使用新闻的搜索/社交/视频/消息/AI 征 3%，违政府意见；预算庄严投票 12 月 9 日；CMP 12 月中旬。✓
- **预算 / CMP 日程**：国民议会 10 月 23 日否决社保收入部分 115–1（scrutin 9097，22 票弃权）；11 月 4 日否决预算收入部分 458–0；参议院 11 月 18 日通过社保 201–124（15 票弃权）；CMP 11 月 26 日周四失败（7 名众议员 + 7 名参议员，约 1h15）；新读自 12 月 7 日周一；50 天期限 11 月 26 日午夜到期（art. 47-1）；参议院 11 月 29 日通过预算收入 194–119；参议院整体预算庄严投票 12 月 9 日周三 16h30 后（解释投票 16h30，公开投票）；期限 12 月 17 日周四午夜（art. 47）；49.3 未排除。✓
- **民调**（Ifop 11 月 18 日 / Elabe 11 月 14 日，据 expl.py 头注）：勒庞首轮 31–36%（Ifop-Fiducial 11 月 18 日：32–36%），梅朗雄第二 17–19,5%（Ifop 11 月 16 日：17–19,5%）；误差 1,5–3,1 个点；首轮 2027 年 4 月 18 日。✓
- **国家联赛抽签**：2026 年 11 月 20 日周五，Nyon；法国（A1 组头名，种子队）四分之一决赛对西班牙，次回合在法国，2027 年 3 月。✓
- **斯特拉斯堡圣诞市场**：11 月 27 日–12 月 24 日，每日 11h30–21h（11/12/18/19 日延至 22h，24 日 18h 关闭）。✓
- **12 月 1 日公共部门行动日**：八大工会号召（11 月 20 日宣布），此前为 9 月 29 日 / 11 月 5 日 / 11 月 17 日；CGT-Cheminots 长期预告 10 月 8 日–12 月 15 日；12 月 1 日无全国 SNCF 罢工号召——本版表述与此完全一致。✓
- **« natalophobie » Google-Trends 研究**：该研究本身无独立外部来源（与 round3 相同）；内部算术已核实正确；属引述研究数据，非本版事实错误。
- **图片说明**：「Le XV de France en 1920 : 106 ans de rugby…」——2026−1920=106 ✓。

## 八、8 版逐版目视（现行 print PDF 新渲染 110dpi 卡面，qc-pages/fr-it-p1..p8.png）

P1–P8 逐版看过：刊头 / 图片 / 答案区在位，无溢出、无重叠、无压页脚、无细线穿字、无空白页。

- P1：刊头、头条、议程表、目录、1920 法国队图与出处（Le Miroir des Sports, 1920, domaine public）在位；Q1–10 题面清晰。
- P2：Smic 文、圣诞市场文、Bruegel 图与出处、日期表、Q11–25 在位；F8 句（340 euros, Cofidis/CSA）在第 2 栏完整呈现。
- P3：灯光节文、Méliès 图与出处、词表、Q26–43 在位；`une bougie — una piccola fiamma` 见 §九观察项 2。
- P4：`LES CHIFFRES DU SPORT` 单语法语栏头在位；Q58 题干与辩论框在位；J12 赛果文在位。
- P5：星学院文、Chéret 海报与出处、Q62–78 在位。
- P6：F7 句（annulée par le Sénat, défendue par les députés）在导语完整呈现；D1 引用框 `Il testo va alla commissione mista.` 在位；日程表、Q79–96 在位。
- P7：三级精讲、`quattro infiniti` 标题、L1、Q97–108、读者来信、VOL.8 预告在位；Littré 肖像与出处在位；金句 #5/#7 跨栏断句见 §九观察项 1。
- P8：Q109–150 题面、范文（97 词）、Atget 图与出处、全部答案在位；答案区 `117. B (Finale domenica 29)`、`119. C (La CMP è fallita giovedì 26)`、`72. aller (Andare al Futuroscope)`、`58. Le Mans (Le Mans vince a Marsiglia)`、`99. choisir` 均在答案区内。

## 九、机械门禁（独立重跑，工具 venv，输出见 scratch-fr-it-round2/）

| 门禁 | 命令 | 结果 |
|---|---|---|
| freeze baseline | `tools/freeze.py baseline --build production/2026-w50/2026-w50-fr-it --core-svg <本版 svg> --out freeze-out/` | **8/8 SVG 字节一致**（p1 `e7f5df05…`、p2 `e5128121…`、p3 `bf8c86d1…`、p4 `dd54c00c…`、p5 `6bbf1450…`、p6 `74d1c636…`、p7 `813ed0ed…`、p8 `fc581f5d…`）；已发 SVG 未被改动 |
| freeze diff | `tools/freeze.py diff --core-svg core-fr/svg --edition-svg fr-it/svg` | 新增 CJK **28** 个，全部 U+3000（分版 4/6/4/4/5/2/2/1）；新增 Latin **483**（意语讲解层，预期内） |
| p8 extract | `tools/p8.py extract --p8 svg/p8-exercices.svg --total 150` | 印出注记 **121/150**（parse: joined） |
| p8 compare | `tools/p8.py compare --core-p8 core-fr/svg/p8-exercices.svg --edition-p8 fr-it/svg/p8-exercices.svg --total 150` | **CLEAN**，missing=[]，extra_count=0，keydiff=[150]（开放题，预期内） |
| occlusion audit | `tools/occlusion_audit.py production/2026-w50/2026-w50-fr-it` | 自检 OK（6 类阳性对照全触发），**0 flags** |
| boxtitle | `tools/boxtitle_check.py production/2026-w50/2026-w50-fr-it` | 37 titles, 282 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** |
| spill sweep | `tools/spill_sweep.py production/2026-w50/2026-w50-fr-it` | 33 boxes, 112 candidates, **0 SPILL**，112 OBSERVE |
| P8 最小字号 | PyMuPDF 实测 print/web | 11.25pt / 11.25pt（P8 全页 495 spans，两版相同） |
| print/web 文字层 | pdftotext 对比（无 layout + 逐页 layout） | 逐字节相同（无 layout 各 50,454 B；逐页 layout 各 106,132 B） |

注：首次调用 freeze baseline 时误用位置参数（返回 rc=2）；正确调用须为 `baseline --build <dir> --core-svg <svgdir> --out <out>`，纠正后 8/8。日志中首次失败调用为参数误用，非版面问题。

## 十、问题清单

### 阻塞级（Major）：0 项

### 非阻塞级：0 项

### 观察项（非问题，沿用 round3 裁定，本轮目检复核维持）

1. **P7 金句 #5 / #7 句中跨栏断开（版式流，非错误）**：#5 « La plus âgée, Mandy Goudal (Poitou-Charentes), a 38 ans et deux enfants. » 在第 2 栏底断于 `deux`、第 3 栏顶续 `enfants. » (page 5)`；#7 « Si la commission mixte paritaire de décembre échouait, l'Assemblée reprendrait le texte. » 同样在第 3 栏底断于 `l'Assemblée`、第 4 栏顶续 `reprendrait le texte. » (page 6)`。卡面目检确认阅读顺序连续、无歧义——意语语法行较长所致的版式流，非错误。
2. **P3 词表「une bougie — una piccola fiamma」（轻微，核心层）**：核心原文即 `une bougie — une petite flamme`；意译忠实。措辞本身欠准：bougie 是蜡烛（una candela），火焰是 la flamme。修正须动核心，属核心层面事项，不属本版 fan-out 缺陷。
3. **P6 Q87 配对定义「un vote — décider ensemble」（轻微，可接受）**：定义偏松（vote 是投票行为），但四组配对按排除法唯一确定，答案键正确；核心内容，裁定可接受，不改。

### 本轮初疑、经核实排除的疑点（均不列为问题）

4. **Q117 / F7 / F8 整串在 PDF 文字层计数为 0**：仅因换行/分栏拆散，逐词序列在各页均完整连续，卡面亦完整呈现，非缺失（见 §二注）。
5. **上一轮 round2 的 KIT 数字项（485 → 483）**：本轮核实 KIT 已更新为 483 并附历史注记，解决。
6. **freeze baseline 首次调用 rc=2**：参数误用（位置参数），纠正后 8/8，非版面问题。

## 十一、工作日志与证据

- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-it-round2/`（本轮全部输出）
  - `print.txt` / `web.txt`（逐页 layout，各 106,132 B）、`print-plain.txt` / `web-plain.txt`（无 layout，各 50,454 B）：print/web 文字层提取
  - `qc-pages/fr-it-p1.png` … `fr-it-p8.png`：现行 print PDF 新渲染 110dpi 卡面（目检用）
  - `freeze-baseline.log` / `freeze-baseline.json`（8/8）、`freeze-diff.log` / `freeze-diff.json`（28/483）、`freeze-out/`
  - `p8-extract.log` / `p8-extract.json`（121/150）、`p8-compare.log` / `p8-compare.json`（CLEAN）
  - `occlusion.log`（0 flags，自检 OK）、`boxtitle.log`（0 DEFECT）、`spill.log`（0 SPILL）
- 本报告仅为校对记录：未改任何版文件，未跑 insert.py，未 commit、未 push、未发 Discord。
- 待他人处理：无。观察项 2–3 属核心层面措辞，如需改动须走核心修正流程（重渲染 + 核心重新校对），本版不因此返工。
