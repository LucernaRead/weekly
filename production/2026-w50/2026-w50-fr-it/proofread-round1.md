# 校对报告 — W50 fr-it（2026-w50-fr-it）第 1 轮独立校对

- 校对员：第 1 轮独立校对员（subagent）
- 校对对象：`production/2026-w50/2026-w50-fr-it/`（法语核心 + 意大利语讲解版）
- 校对时间：2026-11-30（UTC）/ 2026-12-01
- 依据：SOP 全文（本地版 commit 1462daca；git fetch 隧道断，以本地版为准）

## 结论：定稿

本轮全量校对（8 版逐版精读 + 150 题逐题重推 + 机械门禁独立重跑 + 8 版逐版目视）
**未发现本版级别的缺陷**。两处措辞松动均为法语核心原文照搬（见「观察项」，核心层面记录、不阻塞本版定稿），
KIT §四所列旧 SHA 为重渲染前数值（KIT 纠正员正并行更新，不属本版缺陷）。

## 一、盘上成品核实

| 项目 | 实测 | 结论 |
|---|---|---|
| print PDF | 8 页，11,026,399 B，SHA-256 `ff6f0dbf68a9e88838a959220c3c7e819a605db01b5d2eeb656ee3f13bc9115b` | 与任务书一致 ✓ |
| web PDF | 8 页，1,127,694 B，SHA-256 `af3e4cbadca7b7a0134fff3a7cefaa0e09b62a71031cdf68e71ddd440d364a34` | 与任务书一致 ✓ |
| P7 标题 | 渲染图确认 `BOÎTE À OUTILS　UTENSILI` | 已改短 ✓ |
| HEAD TOO WIDE / FLOW OVERFLOW / NOSPACE | freeze baseline 重跑日志 0 警告 | 无 ✓ |
| print/web 文字层 | pdftotext 各 50,402 字节，逐字相同 | 一致 ✓ |
| P8 最小字号 | print 11.25pt / web 11.25pt（PyMuPDF 实测） | ≥9.75pt 下限，达 11.25pt 目标 ✓ |
| TO-FILL 字面 | 全卷 grep 0 处；VOL.8 指向 16 处（P1 1、P2 3、P4 3、P6 1、P7 5、P8 3） | 原样 ✓ |
| .text.md | 50,126 B，含 RÉPONSES 附录，答案 1–150 齐全（150 为开放题），无 TO-FILL；P7 标题已为新版 `UTENSILI`，与现行 PDF 一致 | ✓ |
| ABSTRACT.txt | 一行意大利语，无 ASCII 双引号，含刊名/目标语/150 题/A2–B2/刊期 | ✓ |

注：KIT §四所列 print SHA `440bbf17…`（11,026,404 B）、web SHA `876fe71f…`（1,127,687 B）、
.text.md SHA `48789db4…` 均为 2026-12-01 02:14 重渲染前数值，与盘上现行文件不符；
盘上三件套（PDF ↔ SVG ↔ .text.md）彼此一致，均为新版。KIT 数值由 KIT 纠正员并行更新，
此处仅记录、不改 KIT。

## 二、问题清单

### 阻塞级（Major）：0 项

### 观察项（核心原文照搬，本版忠实复现；不阻塞本版，记入核心记录）

1. **P3 词表「une bougie — una piccola fiamma」（轻微，核心层）**
   核心原文即 `une bougie — une petite flamme`（core-fr P3 同文）；意译忠实。
   措辞本身欠准：bougie 是蜡烛（una candela），火焰是 la flamme；lumignon 才是小蜡烛。
   修正须动核心，属核心层面事项，不属本版 fan-out 缺陷。
2. **P8 Q72 答案注记「72. aller (Andare al cinema)」（轻微，核心层）**
   核心原文即 `72. aller (Aller au cinéma)`；意译忠实。答案 `aller` 本身正确，
   但注记与题干不符（题干是去 Futuroscope 看晚会，不是去电影院）。
   修正须动核心，属核心层面事项。
3. **P6 Q87 配对定义「un vote — décider ensemble」（轻微，可接受）**
   定义偏松（vote 是投票行为），但四组配对按排除法唯一确定，答案键正确；
   核心内容，裁定可接受，不改。

### 本轮初疑、经核实排除的疑点

4. **P4 Q58「Marseille a perdu contre Le Mans, le promu.」+ P4 辩论「après sa victoire à Marseille」——核实为真，不修。**
   初读疑与 P4 正文 J12 赛果矛盾（J12：Le Mans–Lille 2-1 主场胜；Auxerre–Marseille 0-2 马赛客场胜）。
   核查：核心第 1 轮已作同样怀疑并外网证实——J11（11 月 21–22 日周末）马赛主场 2-3 负勒芒；
   本轮独立再查外网多源一致证实（Orange Sports / Flashscore / OneFootball / RDS：
   2026-11-22 Vélodrome，OM 2-3 Le Mans，Gouiri 33'、Paixao 40'、Mafouta 70'、Colas 84'、Vercruysse 90'+5）。
   两处前提均为真（指 J11，非 J12），答案注记「Le Mans vince a Marsiglia」亦真。**不要当错修掉。**

## 三、逐项核实通过的内容

### 1. 日期/星期（`date -d` 逐一核验，Europe/Paris）
全部一致：2026-11-29 周日、11-26 周四、12-12 周六、12-07 周一、12-01 周二、11-18 周三、
12-05 周六、12-06 周日、11-22 周日、2027-01-03 周日、12-19 周六、2027-01-04 周一、
12-18 周五、2027-02-06 周六、11-09 周一。另核：J13 12 月 4–6 日（周五–周日）、
J14 12 月 11–13 日（周五–周日）、2027-04-18 首轮周日。

### 2. 算术与事实复核
- Smic：1 501,94 − 1 477,93 = 24,01 €/月 ✓；时薪 12,31→12,51（+1,6%）✓；2026 年 +5,3%（核心冻结数）。
- « natalophobie »：3 600 vs 110/月 ≈ +3 200% ✓；67 表述 350→12 300 ≈ +3 400% ✓。
- J12：9 场比分逐场加总 1+7+4+3+5+2+2+5+4 = 33 球 ✓；积分 PSG 29、Paris FC 23、Marseille 21、Brest 21 ✓。
- Téléthon 自 1987 年起，2026 年为第 40 届 ✓；范文《Mon samedi 12 décembre》97 词（80–100 词内）✓。
- 议会票数 115–1 / 458–0 / 201–124 / 194–119 与日程表逐项一致 ✓；民调只给区间（勒庞 31–36%、梅朗雄 17–19,5%），未编造机构数据 ✓。

### 3. 150 题逐题独立重推（题号连续 1–150，无缺重）
按版：P1 1–10、P2 11–25、P3 26–43、P4 44–61、P5 62–78、P6 79–96、P7 97–108、P8 109–150。
逐题对题面/原文/图表重推，答案键全部正确，重点如下：
- Q5 201、Q10 B（13e journée 4–6 déc.）、Q11–14 日期填空（lundi/mardi/mercredi/dimanche）✓。
- Q15–18 futur proche（va augmenter / allons fêter / vas prendre / allez visiter）✓；
  Q17 注记「tu → vas」为法语动词形态教学内容，非漏译 ✓。
- Q22–25 配对（don→a、lumignon→b、se rétracter→c、pluie verglaçante→d）✓；
  Q24/Q25 两词仅见于该练习本身（核心同文），词义与释义自洽，练习自足可解。
- Q31–34 词库 {27, 19, 9, 12} 与答案一一对应 ✓；Q35–37 ne…jamais/pas 改写（含 « ne sort jamais de films » 的 de）✓。
- Q44–48、Q49–52 配对、Q53–55 比较级（plus vite / plus grand / moins longue）✓；
  Q56–61 词库 {29, Lens, Le Mans, Paris FC, 14e, Katowice} 与答案键逐一对应 ✓（核心 round2 修复已落实）。
- Q62–66、Q67–72 词库 {samedi, comédie musicale, Soprano, 10, comparer, aller} ✓；
  Q73–76 配对（prime→a、plateau→b、séance→c、bonne affaire→d）✓；Q77 le prime、Q78 21 h 10 ✓。
- Q79–84 日程表读数、Q85–88 配对、Q89–91 比较级（plus long / moins simple / aussi important）、
  Q92–96 词库 {a échoué, ont adopté, va, peut, 18 avril 2027} ✓。
- Q97–104：a gagné / s'illuminer（il presente）/ choisir / seront / plus âgée / vote（虚拟式）/
  échouait（未完成过去时）/ met；Q104 注记「mettre → met」为法语动词形态教学内容，非漏译 ✓。
- Q105–108 改错（a gagné / vote / vote（虚拟式）/ samedi 5 décembre）✓。
- Q109–116 完形（lundi / Lyon / résultats / goûté / propose / aimé（avoir 无性数配合，aimée 为陷阱）/
  jouent / écrit）✓；Q117–124、Q125–129 阅读 ✓。
- Q130–134（va revenir / venais / a goûté / Selon moi / vote）✓；
  Q135–139 改写（déjà / plus vite / depuis / futur proche / encore）✓，题干均为法语冻结句。
- Q140–144 配对（sénateur→a、vainqueur→b、tirage→c、vin chaud→d、don→e）✓；
  Q145–149 对话（quelle heure / 21 h 10 / un téléphone / devant la / prime）✓；Q150 开放写作题 ✓。
- P8 印出注记 121/150（29 题无括号注记但答案全部印出），与核心版一致，属 PRINT_NOTES 设计，非缺陷。

### 4. 讲解层逐项对照正文（意大利语层）
- 全部 Nota 词条逐项核对：所注法语词均真实出现在当页正文或当期练习中；
  词义准确（arracher、essai、sirène、pénalité、Smic、préavis、lumignon、quintuplé、triplé、derby、
  trêve、tour principal、don、collecte、corner、prime、nommé、immunisé、sauvé、plateforme、
  CMP、nouvelle lecture、dernier mot、ordonnance、49.3、prévu、décidé 等）。
- P7 8 句金句逐字对照 P1–P6 正文：8/8 出自本期文章（第 5 句为句中截取 « La plus âgée, Mandy Goudal… »，
  用词逐字无改，属正常摘录）。
- P7 三级例句（A2 Smic 句、B1 « Une semaine en quatre temps »、B2 « Il est prévu que… »）
  与 P2/P1/P6 原文逐字一致；BOÎTE À OUTILS 三句与三级例句一一对应。
- 家具双语标题（法语主标题 + 意大利语副标题）全卷一致；P1 议程末行意大利语注记
  `13ª giornata: risultati nel VOL.8.` 为 expl.py 讲解层键（灰色小字，与 agenda_sub 同式），
  属讲解层设计，非正文漏译——初疑后按源码核实排除。
- P2 « une danse — passi di danza »、P3 « une bougie — une petite flamme » 均忠实于核心原文
  （核心：« des pas en musique » / « une petite flamme »），意译无新增偏差。

### 5. 跨版引用与目录
- P1 目录页码与版名：p.2 Smic、p.3 Lyon、p.4 40-34、p.5 Star Academy、p.6 CMP、p.7 Les mots nouveaux、
  p.8 Exercices——与各版实际内容一致 ✓；页脚 « Pagina N di 8 »、VOL.7、刊期 7–13 dicembre 2026 全卷一致 ✓。
- VOL.8 指向 16 处，均为预告（Téléthon 总额、J13/J14 赛果、法国小姐结果、参议院 12 月 9 日投票后续、
  灯光节总结、女手欧锦赛决赛、星学院 12 月 5/11 日档期），无预写赛果 ✓；
  W49 承诺兑现（CMP 失败、J12 赛果、法国小姐预告）✓；读者来信沿用编辑示例并明确标注非真实来信 ✓。

### 6. 8 版逐版目视（print PDF 110dpi 渲染卡）
P1–P8 逐版看过：刊头/图片/答案区在位，无溢出、无重叠、无压页脚、无细线穿字、无空白页。
P6 右上栏留白较大（版式使然，与核心同版），非缺陷。6 张公版图（1920 法国队、勃鲁盖尔、
梅里爱、夏雷海报、利特雷版画、阿特热街景）均在位并配出处。

## 四、机械门禁（独立重跑，工具 venv）

| 门禁 | 命令 | 结果 |
|---|---|---|
| freeze baseline | `tools/freeze.py baseline --build production/2026-w50/2026-w50-fr-it --core-svg …/svg --out <scratch>/baseline-frit` | **8/8 SVG 字节一致**，与 KIT 所列 SHA 逐一相同；构建零警告；core SVG 未被改动 |
| freeze diff | `tools/freeze.py diff --core-svg core-fr/svg --edition-svg fr-it/svg` | 新增 CJK 27 个，全部为 U+3000 分隔符；新增拉丁串为意大利语讲解层（core-vs-edition 口径下预期内） |
| p8 extract | `tools/p8.py extract --p8 svg/p8-exercices.svg --total 150` | 印出注记 **121/150**（parse: joined） |
| p8 compare | `tools/p8.py compare --core-dir core-fr --edition-dir fr-it --target fr --total 150` | **CLEAN**，noted=121，missing=[]，extra_count=0，keydiff=[150]（开放题，预期内） |
| occlusion audit | `tools/occlusion_audit.py production/2026-w50/2026-w50-fr-it --core core-fr` | 自检 OK（6 类阳性对照全触发），**0 flags**；vs core 新增 0 |
| 栏头出框扫查 | `sweep_text_overflow.py`（fr-it 版改写） | **0 flags**（right>1890 或 y>2690） |
| P8 最小字号 | PyMuPDF 实测 print/web | 11.25pt / 11.25pt |
| print/web 文字层 | pdftotext 对比 | 逐字相同，各 50,402 字节 |
| .text.md | 答案附录核对 | 150/150，含 RÉPONSES 附录 |

## 五、工作日志与证据

- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-it-proof1/`
  （逐页文本 print-p1..p8.txt、web-p1..p8.txt、渲染卡 print-p1..p8.png、核心对照 core-p1..p8.txt、
  门禁日志 freeze-baseline.log / freeze-diff.log / freeze-diff.json / p8-extract.log / p8-compare.log /
  occlusion.log / occlusion.json / sweep-frit.log、sweep 改写脚本 sweep_frit.py）
- 本报告仅为校对记录：未改任何版文件，未跑 insert.py，未 commit、未 push、未发 Discord。
- 待他人处理：KIT §四旧 SHA（三件套）由 KIT 纠正员并行更新；观察项 1–2 属核心层面措辞，
  如需改动须走核心修正流程（重渲染 + 核心重新校对），本版不因此返工。
