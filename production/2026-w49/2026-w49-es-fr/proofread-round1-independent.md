# 独立校对报告 — W49 es-fr（La Lucerna VOL.6，西语目标 / 法语读者）

- 校对日期：2026-12-23（EST）
- 对象：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-fr/`
- 核心：`/home/hatch/workspace/weekly-git/production/2026-w49/core-es/`（zh-cn 读者版）
- 依据：`weekly-direct/SOP.md` §8（全量 proofread、150 题逐题复核、8 版看图、机械门禁共享工具）
- 方式：只读 + 跑门禁；未改源文件、未推送、未派 subagent。

## 结论：PASS（零真缺陷）

一整轮全量校对零真缺陷。观察项 4 条（见 §7），均不构成缺陷、不需重渲。

## 1. 哈希实测（与版 KIT §8 / 派单数字逐一一致）

| 文件 | 字节 | SHA-256（实测） |
|---|---|---|
| `La-Lucerna-VOL6-es-fr.pdf`（print） | 1,553,247 | `88f41e64b0363e7af0d5ff3cf92d3ec14ad5a6843ee26d1fb75ef8bb3ab37ae4` |
| `La-Lucerna-VOL6-es-fr-web.pdf`（web） | 419,029 | `42d41c00507593c6fba78a0f7c92a1664603b92d1bd46d91c74a6aa2bd9ffd8c` |
| `2026-w49-es-fr.text.md` | 44,595（1,461 行） | `3a13337c0f08f3e38e32516c1be90912e5564207978f5d368be332753877ca75` |
| `ABSTRACT.txt` | 461（一行法语，无 ASCII 双引号） | `3c4d53f19a445021214342f7bef9220b7e4ffd6aed2a61da369cebd0f0fd29c4` |

## 2. 全量精读（8 版逐版，非抽样）

`2026-w49-es-fr.text.md` 1,461 行逐版读完（P1 头版 / P2 Vida / P3 Cultura / P4 Deporte /
P5 Juventud / P6 A fondo / P7 Lengua / P8 Ejercicios y respuestas），并对照核心 KIT §2–§3。

- **西语正文冻结**：源码逐文件 diff（核心 vs 本版 `content12/34/56/7/8.py`、`bslib4.py`、
  `svglib.py`、`run.py`、`render.py`）——被删行中不含汉字的仅 3 行：P1 西语标语
  「EL PERIÓDICO SEMANAL PARA APRENDER…」（换法语徽章，沿 W53 es-fr 模式）与
  `render.py` 两个 PDF 文件名（加 `-es-fr` 后缀）。其余被删行全部含中文讲解。
  即西语正文 / 题干 / 选项 / 数字 / 图注 / 范文零改动，与核心逐字一致。
  `freeze.py diff` 佐证：新增汉字 0（工具计的 7 个「added CJK」全为 U+3000 全角空格，
  每版 1 个、P1 为 0）；被删非汉字串均为中文讲解的断行碎片与家具碎片
  （`LUCERNA SPANISH WEEKLY`、`VOL.6` 等），无整句西语正文被删。
- **法语讲解**：逐项读过——刊头徽章、五大看点/目录/快讯法语副题、数字框法语注、
  日历法语日名注、¿Y TÚ? 法语版（P2–P5）、练习 instr（Compléter / Vrai ou faux /
  Former la phrase / Réécrire / Traduire / Associer / Écrire）与说明句、P7 三栏讲解桥
  （Passé composé espagnol… / Imparfait = décor… / cuando + futur → subjonctif…）、
  常见错误法语注、生词法语释义、金句法语译注、P8 答案注 150 条、ABSTRACT。
  拼写、性数配合、动词变位、法语标点（冒号/问号前空格、« » 内空格）均正确；
  无西语讲解残留（西语仅正文、被注词、例句与 P2「Ojo: para el futuro…」核心冻结的
  西语教学句，同核心）；无中文残留（见 §5）。
- **译注词真实出现在正文**：5 条 Note 共 21 个被注词逐一核对，全部在同版正文/框文出现
  （P1 elecciones anticipadas——正文作「elecciones generales anticipadas」/
  escrutinio general / mayoría absoluta / puente；P2 puente / festivo / pedir el día /
  Inmaculada；P3 ópera / premio / director artístico / belén / vela；P4 jornada / derbi /
  aplazado（正文 partidos aplazados）/ eliminatoria / en abierto；P5 freestyler / dembow /
  hombro / examen / modo estudio）。法语释义均准确（pont férié、dépouillement officiel、
  crèche、élimination directe、en clair、mode révision 等）。
- **目录/页码/徽章**：P1 目录 Pág.2–8 七条与各版标题、级别（A2 / A2→B1 / B1 / B1 / B2 /
  A2→B2 / todos）逐条对版面无误；跨版引用（P1→página 2/6、P2→página 6/7、P4→página 6、
  快讯→Página 2/3/4、答案 Réponses page 8）全部指向正确版面。徽章
  「TEXTES EN ESPAGNOL　EXPLICATIONS EN FRANÇAIS — L’ÉDITION POUR LES LECTEURS
  FRANCOPHONES」、刊头行「HEBDOMADAIRE ESPAGNOL VOL.6」、8 版页脚
  「La Lucerna　HEBDOMADAIRE ESPAGNOL VOL.6　Textes en espagnol　Explications en
  français」+「Page N sur 8」（N=1–8 连续）在位。VOL.6 共 9 处、VOL.7 共 3 处
  （H-01 披露西+法各 1、下期预告 1），无错号。
- **金句逐字**：P7 八句与核心 KIT §3 逐字一致；程序核查每句在 text.md 恰出现 2 次
  （正文 1 + P7 1），页码标注（Página 1/1/2/2/3/4/5/6）正确；法语译注数字无误
  （38,7 M / 35,96 M / 2,77 M 与正文 38.728.356 / 35.958.711 / 2.769.645 对应）。
- **H-01 双语披露在位**：P7「CARTAS DE LOS LECTORES」示例信标注
  「（ejemplo, escrito por la redacción）」；披露西语原文
  「Nota de la redacción: sin cartas reales ni textos de la página 8 al cierre,
  publicamos este ejemplo; ambas promesas pasan al VOL.7.」+ 法语版
  「Aucune lettre réelle ni texte de la page 8 à la clôture : voici un exemple ;
  les deux promesses passent au VOL.7.」——同时覆盖来信与最佳 P8 作文两项，
  顺延 VOL.7，下期预告亦含「tus cartas y los mejores textos de la página 8」，
  未编造获奖者。法语版与西语原文语义一致、语法正确。

## 3. 150 题逐题复核

- 编号 1–150 连续无缺无重（P8 答案区程序核查 150 条连续；分版
  P1 10 / P2 18 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 38，与 KIT 一致）。
- **键与核心一致**：`p8.py extract --json` 本版与核心逐键比对——150 键中 148 键与核心
  逐字一致，差异仅 137/138（翻译题法语键，预期内，见下）。
- 逐题对题面/原文/图表重推：日期题（29/20:00/7/23、30/1/6/4…）、制度题（350/176/3%/
  D'Hondt 按省）、民调题（93 40dB 31,9−31,6=0,3 点 B；94 Data10 32,5−26,5=6 点 A；
  95 CIS el PSOE C；96 禁发期 24–28 B）、赛程题（47–51、124 16:15 C）、
  语法题（将来时 jugará/empezará/encenderemos/comprarás；比较级 más importante/
  muchísimos/peor/mejor；pretérito perfecto 60–64、101–104；gerundio rapeando/
  estudiando/creciendo/viendo；两过去时 voté/votaba/compré；虚拟式 sepa/sea/haya）、
  配对题（25–28 c/a/b/d、52–55 b/a/d/c、141–144 b/c/d/a）、对话题（145–149 全 A）
  均与正文/图表一致，键无误。73 键「exámenes — Pluriel d’examen : exámenes」
  与 74「vídeos」口径一致（H-02 已修状态保持）。
- **137/138 法语译文键**：137「Dimanche, c’est le jour du vote.」←
  「El domingo es el día de votar.」；138「Lundi, nous achetons un livre sur
  internet.」←「El lunes compramos un libro por internet.」——译文准确、法语无误。
  139 题干法语「Le dépouillement général a lieu du 4 au 7 décembre.」键
  「El escrutinio general es del 4 al 7 de diciembre.」；140「Chaque siège doit
  compter.」键「Cada escaño tiene que contar.」——与核心键一致（139/140 键在
  148 个一致键内），译法成立。
- **150 条答案注法语**逐条读过：一句一条、事实只取正文（如 80「Né dans la rue,
  pas en studio」无报外事实）、无中文/西语讲解残留。范文 99 词实测
  （`Texto modelo` 词数 = 99），与「tiene 99 palabras / 99 mots」一致。

## 4. 数字与日期复核（独立重算）

- 选民：35.958.711 + 2.769.645 = 38.728.356 ✓；PP 132 + Vox 52 = 184，+UPN-PP 2 = 186 ✓；
  全院席位 132+117+52+11+10+7+5+4+3+3+2+2+2 = 350 ✓；多数 176、余 174 ✓。
- 西甲第 15 轮十场逐场进球相加 4+3+3+4+5+2+2+3+11+7 = 44 球 ✓，与框文/表注一致；
  来源标注 LaLiga 在位。结果框/结果表口径标注（席位正式计票含 CERA、得票/投票率
  Interior 临时 99,99 %、Fuente: JEC / Interior）P1/P6 两处一致。
- 日期星期用 `date`（Europe/Madrid）逐一核：11-21 周六、11-23 周一、11-29 周日、
  11-30 周一、12-01 周二、12-02 周三、12-04 周五、12-05 周六、12-06 周日、
  12-07 周一、12-08 周二、12-22 周二、12-23 周三——与纸面全部相符。
- TO-FILL / 占位：print、web、text.md、ABSTRACT 均为 0。

## 5. 机械门禁独立重跑（共享工具，venv = weekly-git/tools/venv）

日志存 `hidden_files/w49/scratch-proof-es-fr/`。

- `occlusion_audit.py svg`：阳性对照自检 OK（6 类 planted 全触发、clean controls
  静默），**0 flags**，exit 0。
- `p8.py extract --total 150`：noted set = **150 of 150**；`p8.py compare`
  （core-es vs 本版）：**CLEAN**，missing=[]、extra=0、keydiff=[137, 138]（预期内）。
- `freeze.py diff`（core-es/svg vs 本版 svg）：新增汉字 0（7 个 U+3000 全角空格除外）。
- print/web 文字层：`pdftotext -layout` 两版均 **101,293 字节、8,109 词，逐字节一致**
  （`cmp` 相同）；web 419,029 字节 < 7 MB 且带真实文字层；两版均 8 页。
- **P8 最小字**：PyMuPDF 实测 print/web 一致 **10.12 pt**（P8 各 401 spans；
  全册最小亦 10.12 pt），≥ SOP §1.1 下限 9.75 pt。
- 中文残留：text.md / print.txt / web.txt / ABSTRACT 汉字数均为 **0**
  （SVG 内 moth 素材 `<title>` 中文三字不印刷，核心同，KIT 已记）。

## 6. 8 版渲染图逐版目视（cards/*.png，1950×2700）

P1–P8 逐版实际打开看过：无溢出、无重叠、无压页脚、无豆腐块；P1 刊头/徽章/结果框/
目录/投票箱线描（已标注非照片）、P3 1890 版画与图注出处（dominio público /
Wikimedia Commons）、P4 十场赛果表、P6 两图表（176/174、1/4/24 天）、
P7 金句/来信/双语披露/预告、P8 天鹅钢笔图与图注、答案区四栏逐项看过，
图片与出处齐全。第三栏留白与核心同构（P3/P5/P6/P7）。

## 7. 观察项（非缺陷，不需重渲）

1. P1 目录「Pág. 7 Tres niveles, tres herramientasA2→B2」标题与级别徽章相贴无间隙
   （裁图确认无墨迹重叠，occlusion 0 flags；核心同构，核心 r4 已 PASS）。
2. P4 练习 B 选项 c 行尾「…más tarde de」与 D 组法语说明「Réécris au pretérito
   perfecto…」栏间相贴（裁图确认无重叠、可读；occlusion 0 flags）。
3. P5 Note 末尾无句号（「…mode révision」），其余 4 条 Note 有句号——核心同位置
   曾因孤字删句号，属沿袭排版，不影响理解。
4. P2 日历框「(vendredi : Liga + dépouillement)」冒号落在行首（法语排版习惯为
   冒号前空格，断行所致），可读、无误义。

## 8. 真缺陷

无。**PASS**——可按协调员流程 insert（本校对未 insert、未推送）。
