# 校对报告 — La Lucerna · VOL.7 · 西班牙语 × 俄语读者版（2026-W50）· 第三轮独立校对

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-ru/` — 8 张渲染卡 `cards/*.png`、print PDF `La-Lucerna-VOL7-es-ru.pdf`（2,264,857 B，SHA-256 `c5dfccce39af82467c6942c94336bc6610bcac0249c8cc837275e012727109c5`）、web PDF `La-Lucerna-VOL7-es-ru-web.pdf`（545,560 B，SHA-256 `11c5a897ee8d7eb134e99b0a00d27578054cebee8368f23cae7f9e007dae9c4a`）、8 页 SVG `svg/`、文本导出 `2026-w50-es-ru.text.md`（54,103 B，SHA-256 `5406d9999c95a4dca2cb8307a70dd21a12b3c1247c47e5d3a2ab3e8559201a2f`，1,973 行）、`ABSTRACT.txt`、`WEEKLY-KIT.md`、`registry.json`（SHA-256 `57ee3768f018b3d938a0ef2ad7958b8946b18e8dd74f3c6906b515f718b5fe04`）
- **校对员**：独立校对员（第 3 轮，与构建者无关），本轮只认渲染成品
- **校对日期**：2026-12-01
- **依据**：SOP 全文（本地版 commit 1462daca；git fetch 失败、隧道断，以本地 SOP 为准）；核心 `core-es/`（C-1 fix1 后，`content12.py:145` 与 `content34.py:126` 均为 `del 15 al 17`）作对照；C-1 同步 B 组 SYNC-LOG 与 KIT 仅作问题清单来源，全部结论本轮独立重做、逐项重验；第 2 轮报告（C-1 同步前旧版）不作结论依据
- **结论：本轮发现 0 个问题——定稿（填数前）。**C-1 两处 `del 15 al 17` 在 print 文字层 + SVG + `.text.md` 三侧全部落地，旧串 0 命中；Q75 `jugar` 完好，`jugando` 0 命中；第 2 轮 ru 次要问题 F2（P1 词注桥 `(CERA)`）已落地；P1/P7 栏头右缘 1843.9/1843.8 px 均在 1861 px 栏内；150 题逐题重推全部正确；全部机械门禁复跑通过；P1–P8 逐页目检无溢出、无重叠。22 处 TO-FILL 仍待填数轮执行，填数后按 SOP 须再做完整一轮校对。
- **门禁日志**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-ru-proof3/`（`p8extract-proof3.log/.json`、`p8compare-proof3.log`、`boxtitle-proof3.log`、`freeze-proof3.log/.json`、`freeze-long-del.log`、`occlusion-proof3.log/.json`、`sweep-proof3.log`、`pdf-layers.log`、`print.txt`、`web.txt`、`ru-print-pdftotext.txt`、`ru-web-pdftotext.txt`、`keycheck-proof3.log`、`headers-proof3.log`、`q137-q150-check.log`、`stems-proof3.log`、`stems2-proof3.log`、`registry-keys.log`、`modelo-cjk.log`、`modelo-count.log`）

---

## 一、C-1 同步核验（本轮重点，逐项从头重验）

### C-1（国王杯 1/16 决赛 12 月 15–17 日窗口）

| 位置 | 核验结果 |
|---|---|
| P1 SVG（`svg/p1-portada.svg`） | `diciembre. Los dieciseisavos, del 15 al` + 次行 `17.`（与核心 fix1 同样换行）；P1 卡片目检：LA COPA 框印 `Los dieciseisavos, del 15 al 17. (Página 4)` |
| P4 SVG（`svg/p4-deporte.svg`） | `Los dieciseisavos son del 15 al 17 de diciembre`，与核心 `core-es/svg/p4-deporte.svg` 同文逐字一致；P4 卡片目检同文 |
| print PDF 文字层 | `del 15 al` 2 命中（P1、P4 各 1） |
| web PDF 文字层 | `del 15 al` 2 命中，与 print 逐字节一致 |
| `.text.md` | 第 148 行 `diciembre. Los dieciseisavos, del 15 al`、第 712 行 `dieciseisavos son del 15 al 17 de` |
| 旧串 `el 16 y el 17` | **0 命中**：8 张 SVG、`.text.md`、5 个源码文件（`content*.py`）、print/web 两 PDF 文字层、核心 SVG 全部为 0 |
| 外部核实 | Eurosport Copa del Rey 2026-27：第二轮 12 月 1–3 日，1/16 决赛 12 月 15、16、17 日，Supercopa 四队（Real Madrid、Barcelona、Atlético、Real Sociedad）轮空至该轮；Sestao–Villarreal 第二轮 12 月 2 日 21:00，抽签 11 月 23 日——与本版 P1/P4 及 Q62/Q63 全部一致 |

### Q75 `jugar` 完好（C-1 同步未动）

| 位置 | 核验结果 |
|---|---|
| P8 SVG | 印 `75. jugar — dejar de + инфинитив` |
| print/web PDF 文字层 | 同文，各 `jugar` 4 命中 |
| `.text.md` | 第 1736 行附近答案栏 `75. jugar — dejar de + инфинитив` |
| `registry.json` | 第 75 条：`"n": 75, "page": 5, "level": "B1", "key": "jugar", "note": "dejar de + инфинитив"` |
| 题头桥接句 | P5 C 节标题下印 `Внимание: после dejar de употребляется инфинитив.`（P5 卡片、SVG 文本、`.text.md` 第 1039 行附近、print 文字层均确认）；题干仍为 `La gente no deja de ___ a GTA VI. (jugar)`，与答案键一致 |
| `jugando` 全版命中 | **0**：8 张 SVG、`.text.md`、`registry.json`、5 个源码文件、print/web 两 PDF 文字层均为 0 |

语法复核：`dejar de + 不定式`，本期 P5 正文原句 `El juego no se apaga porque la gente no deja de jugar con él.` 与答案键一致，无自相矛盾。

### F2（第 2 轮 ru 次要问题）P1 词注桥补 `(CERA)`：已落地，正文两处未动

- 词注桥：`.text.md` 第 48 行印 `el voto exterior (CERA) = голоса из-за рубежа`；print/web 文字层同文；P1 卡片目检同文。
- 正文两处 `el voto exterior, el CERA` 均未动：P1 正文（`…también el voto exterior, el CERA.`）、P6 正文（`incorporan el voto exterior, el CERA,`）。P1 SVG 中 `CERA` 出现 2 次（词注桥 1 次＋正文 1 次），与修复后状态一致。
- P1 词注桥其余三词未动：`el escrutinio general = подсчёт`、`la proclamación = провозглашение`、`la mayoría absoluta = большинство`。

### P1/P7 栏头右缘复核（与 proof2 同法实测：PIL 按声明字体测宽）

| 栏头 | 字号 | 实测右缘 | 栏右缘 | 结论 |
|---|---|---|---|---|
| P1 `EN ESTA EDICIÓN　В этом выпуске` | 20.5 pt | **1843.9 px** | 1861 px | 在框内（余 17.1 px） |
| P7 `ERRORES TÍPICOS　Типичные ошибки` | 18.5 pt | **1843.8 px** | 1861 px | 在框内（余 17.2 px） |

与任务书给定值逐值一致；P1、P7 卡片目检栏头完整在栏内，无出框残留；C-1 同步未引入新溢出（仅 P1/P4 SVG 变化，其余 6 页哈希与 KIT §9 一致，见 §二）。

---

## 二、机械门禁复跑结果（独立复跑，非轻信 KIT/SYNC-LOG 输出）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| 文件哈希与 KIT §9 核对 | 通过：print PDF `c5dfccce…`（2,264,857 B）、web PDF `11c5a897…`（545,560 B）、`.text.md` `5406d999…`（54,103 B）、`ABSTRACT.txt` `82b30ed4…`、registry `57ee3768…`，与 KIT §9 / SYNC-LOG 所列**逐个一致**；8 张 SVG 哈希与 KIT §9 所列逐个一致（P1 `4ec70e34…`、P2 `691126d3…`、P3 `68bea91a…`、P4 `d54fc8b8…`、P5 `08eb2bff…`、P6 `52d055be…`、P7 `754d2376…`、P8 `1761f8f6…`） | 本轮实测 |
| `tools/p8.py extract --total 150` | 通过：**150/150**，编号 1–150 连续无缺重 | `p8extract-proof3.log/.json` |
| `tools/p8.py compare`（vs C-1 fix1 后核心 P8，150 条） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]（翻译题，见 §三） | `p8compare-proof3.log` |
| `tools/freeze.py diff`（vs C-1 fix1 后核心 SVG） | exit 0；新增 CJK 字符 8，全部为全角空格 U+3000；新增 Latin 字符串 136；**长西班牙语删除串（>40 字符）0 条**；长新增 Latin 串 0 条 | `freeze-proof3.log/.json`、`freeze-long-del.log` |
| `tools/occlusion_audit.py svg/` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** | `occlusion-proof3.log/.json` |
| `tools/boxtitle_check.py`（每轮必跑） | exit 0：**0 DEFECT**，36 titles / 537 body lines；1 OBSERVE：P2 `[TITLE] EL PUENTE, COMUNIDAD A COMUNIDAD` 右溢 +102.5 px，**与核心同值（inherited from core），非回归**，卡片目检无裁切、无重叠（见 §五） | `boxtitle-proof3.log` |
| `sweep_text_overflow.py`（出框扫查） | **0 flags**（right>1890 或 y>2690），ru 版 | `sweep-proof3.log` |
| print/web PDF 文字层 | 通过：PyMuPDF 提取均为 54,696 字节，逐字节一致；`pdftotext` 均为 **55,753 字节**（与 KIT §1 一致），逐字节一致；均为 8 页，1462.5 × 2025 pt；字体全部已嵌入（`pdffonts` 全 `yes`，web 版为 Lucerna- 前缀裁切字体） | `pdf-layers.log`、`print.txt`、`web.txt`、`ru-print-pdftotext.txt`、`ru-web-pdftotext.txt` |
| P8 答案最小字号 | 通过：PyMuPDF 实测 **10.125 pt**（P8 全部 span 最小值；860 个 span），高于 SOP §1.1 下限 9.75 pt | `pdf-layers.log` |
| REG vs P8 印刷键（本轮自写比对） | **KEY DIFFS 2**，均已裁定非缺陷：137 号为工具切分残影（印版全句在，见 §三）；150 号为作文题（registry 键为 `(Открытый вопрос; образец ниже)`，印版为 `✓ См. образец…`，见 §三） | `keycheck-proof3.log` |
| TO-FILL 残留 | **22 处**，SVG / print 文字层 / web 文字层 / 文本导出四处 occurrence 计数一致；分布 P1 7、P4 3、P6 12 | 逐 SVG 计数 + PyMuPDF 逐页计数 |

注：PyMuPDF 提取 54,696 字节与 round2 的 54,588 字节之差，系 C-1 同步后重渲染的文字层变化（两处 `del 15 al 17`），print 与 web 两版提取值相同、逐字节一致，`pdftotext` 55,753 字节与 KIT §1 一致，无异常。

---

## 三、本轮全量校对覆盖与结果（SOP §8，从头全量，不信任 round2 任何结论）

题干与答案键的对应关系本轮以各页 SVG 文档顺序为准（`.text.md` 为多栏交错导出，题号与题干的视觉邻接不可直接采信；凡 `.text.md` 顺序与 SVG 顺序不一致处，均以 SVG 为准复核，如 Q18/Q19、Q37/Q41、Q114/Q126）。

### 3.1 全部 150 题答案逐题重推：**150/150 正确，0 问题**

逐题对题面、原文、图表重推（题干与答案键均逐字核对，非只看答案栏；题干出自 SVG，答案键出自 registry + P8 印刷答案双源比对）。易错点复核：

- **Q75 `jugar`**（本轮重点）：`dejar de + 不定式`，与 P5 正文 `no deja de jugar` 一致 ✓。
- Q1–Q10（P1）：7 / 23 / 16 / 22 / 350 / 176 / C / B / A / B，全部与 P1 正文一致 ✓。
- Q11–Q15：7 / 8 / 3 / 31 / diciembre（「El lunes 7 y el martes 8 son de diciembre」——月份小写，答案栏注「Месяцы пишутся с маленькой буквы」）✓。
- Q16–Q20 现在完成时：he votado / has viajado / hemos visto / ha encendido / han comprado——SVG 题干顺序为 18. Nosotros (ver)、19. Madrid (encender)，与答案栏 18. hemos visto、19. ha encendido 一一对应 ✓。
- Q21–Q24：B / A / C / B ✓；Q25–28 配对：puente→c、festivo→a、Inmaculada→b、trasladar→d ✓。
- Q29–Q33 正误：Verdadero / Falso / Verdadero / Falso / Verdadero（字典 10 月 30 日呈出，非 12 月 3 日；12 月 8 日置 belén 为传统）✓；Q34–Q36：vela / belén / décimo ✓；Q37 sillón（Grijelmo，SVG 题干确认）/ Q38 estreno ✓；Q39 B Teatro Real / Q40 B 99.990 / Q41 C dos tercios（SVG 题干确认）/ Q42 B viernes 4 ✓。
- Q43–Q45 造句：`La tercera vela se enciende el domingo 13.` / `El Gordo se sortea el martes 22.` / `La RAE vota a su director el jueves 3.` ✓；Q46 间接问句 `Todos preguntan cuándo se enciende la vela.`（无问号，cuándo 保留重音）✓。
- Q47–Q51：A / B / C / B / A ✓；Q52–55 配对：jornada→b、fase liga→d、eliminatoria→a、pleno→c ✓；Q56 más importante、Q57 muchísimos、Q58 peor、Q59 mejor ✓。
- Q60–Q64 现在完成时改写：`ha sumado` / `ha ganado` / `ha empezado` / `ha enfrentado` / `ha terminado`——全部为出版前已完成事实（欧冠 J5 皇马 5 胜、国王杯第二轮 12-01 已开始、11-23 抽签、皇马 J5 第一）；Q62/Q63 限定词齐全 ✓。
- Q65–Q69：A / C / B / C / B ✓；Q70 emisora / Q71 canción / Q72 plantilla / Q73 exámenes / Q74 puente ✓；Q76–Q78 `estar + 动名词`（estudiando / cantando / viajando）✓；Q79–Q82 正误：Verdadero / Falso / Verdadero / Falso（Judeline 唱 «Besito» 非 «Candy»；«GTA 6 Car Wash» 是视频潮流非赛车游戏）✓。
- Q83–Q96（P6）：B / A / C / B / C / B / B / A / C / B / B / A / C / B——逐项与 P6 正文、图表标注一致（176/350/3%/4 天/24 天/68,2%/15 点/AEMET 稳定有雾/ proclamación 8–16 日）✓；Q97 escrutinio / Q98 escaños / Q99 mayoría / Q100 pacto ✓。
- Q101–Q103：He votado / has viajado / hemos visto ✓；Q104 B Visto ✓；Q105 belén / Q106 villancico / Q107 alumbrado ✓；Q108 B un puesto ✓；Q109 human / Q110 mogging / Q111 arancel ✓（外部核实见 §3.7）；Q112 B 1 de diciembre ✓。
- Q113–Q120：A / B / A / B / A / B / A / A——SVG 题干确认 114. 为 `El escrutinio general ___ del 4 al 7 de diciembre. (A. termina · B. es)` → B，126. 为 `La mayoría absoluta son... C. 176` ✓。
- Q121–Q128：A / B / A / C / B / C / B / C ✓；Q129–Q132 阅读：A Lucía / B hace puente / A con su fecha / B «Dos ciudades, un puente»——Lucía 周日上午在 Sevilla 投票、Diego 周一 7 日连休、两人都按日期读结果 ✓。
- Q133–Q136 造句：`El domingo votamos en España.` / `El lunes hacemos puente en Madrid.` / `El viernes empieza la jornada 16.` / `¿A qué hora empieza el escrutinio?` ✓。
- 翻译 Q137–Q140：Q137 `El martes es la Inmaculada. → Вторник — праздник Непорочного Зачатия.`、Q138 `El lunes hacemos puente en Madrid. → В понедельник у нас длинные выходные в Мадриде.` 俄语译文准确；Q139 `El escrutinio general es del 4 al 7 de diciembre.` ✓；Q140 `Cada escaño tiene que contar.`（俄语题干「Каждое место должно учитываться」——措辞略松，见 §五观察 4，非错误）。**p8.py 提取键 `Вторник` 系解析残影属实**：键内本身含 ` — `，工具按首个破折号切分所致；印版（P8 卡片、PDF 文字层、`.text.md` 第 1886 行、SVG 文本、`registry.json` 137 号键）均为完整句 `137. Вторник — праздник Непорочного Зачатия. — Сверься с оригиналом`，印版正确，非缺陷。Q138 全句亦完整在印。
- 对话 Q145–149（décimo / cuesta / 22 / mercado / cierra）✓；Q141–144 配对：escrutinio→b、escaño→c、mayoría→d、pacto→a ✓。
- Q150 作文题：印 `150. ✓ См. образец в разделе H на этой странице (99 слов)`；范文 `Mi puente de diciembre` 本轮从 SVG 顺序文本逐词点数 **99 词**（`Vivo(1)…semana(99)`），在 80–100 要求内；内容自洽（周一 7 连休、周二 8 Inmaculada、周五 11 第 16 轮开赛、周日 13 第三支蜡烛、周二 22 El Gordo）✓。

### 3.2 编号、级别、按版题量

- 编号 1–150 连续无缺重（p8 extract 150/150；REG vs 印刷键 148/150 直接一致，另 2 项已裁定，见 §二）。
- 按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38，合计 150 ✓（`registry.json` 实测）。
- 按级别：A2 47 / B1 75 / B2 28（`registry.json` 实测）。按题型（俄语）：Дополнить предложения 47、Выбрать ответ 51、Подобрать пары 12、Верно или неверно 9、Составить предложения 7、Преобразовать предложения 6、Заполнить пропуски 13、Перевести 4、Сочинение 1。

### 3.3 日期与星期（全部用 `date`，Europe/Madrid 重验）

11-19 周四、11-21 周六、11-29 周日、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三、10-30 周五、11-03 周二、11-18 周三、10-25 周日、11-26 周四、12-01 周二、11-27 周五、12-31 周四；文中全部星期表述与之相符，包括：周日 29 日投票、周六 21 日马德里亮灯、周四 3 日 RAE 投票、周五 4 日电影上映、周二 22 日 El Gordo、周日 6 日宪法日、周日 13 日第三支蜡烛、周一 14 日 Espanyol–Celta。另核：11-29 至 12-23 为 24 天（Q87 C 正确）；Advento 首主日 11 月 29 日（圣诞前第四主日）与「El Adviento empezó el domingo 29 de noviembre」一致。

### 3.4 西班牙语正文冻结核查

- `freeze.py diff` exit 0：新增 CJK 仅 8 个全角空格 U+3000；**长西班牙语删除串（>40 字符）0 条**；新增 Latin 串均为家具／版式切分残片与词注桥（`exterior (CERA) = ` 等），无内容丢失。
- 金句 8/8：正文各 1 次＋P7 各 1 次，卡片目检逐条确认（P7 每句附俄语译文与页码注 `Страница {n}` 正确：P1/P3/P1/P4/P2/P5/P2/P6）。8 句原文逐字与 P1–P6 正文一致。
- 核心 C-1 fix1 的两处改动与本版逐字一致（P1 换行拆分亦同）；核心其余修复点（Q63、答案 73、P2「22,2 metros」、P5「tres semanas después」、Q60–Q64 已完成事实、P6「el escrutinio en cada mesa」与术语区分、P3「EL GORDO, EN TRES DATOS」第三条新球数据）在本版全部落地。
- 数字复核：El Gordo 净奖 400,000 − 20% × (400,000 − 40,000) = 328,000 ✓；35,958,711 + 2,769,645 = 38,728,356 选民 ✓；176 + 174 = 350 ✓；P6 两图柱长带数字标注（176/174、1/4/24 天），Q87 等按标注作答 ✓；P4 赛程表 10 场与正文逐场一致。

### 3.5 俄语讲解层逐项对照正文

`.text.md` 全 1,973 行逐版精读：讲解层均为俄语原生重写，准确通顺，未见机器翻译腔；术语统一（`el escrutinio general` = официальный подсчёт、`hacer puente` = длинные выходные、`la Inmaculada` = Непорочное Зачатие、`el décimo` = билет（десятая часть）、`trasladar` = переносить（праздник）、`laborable` = рабочий день）。

- 金句俄语译注 8 条逐条核对，译文准确。
- 注释的词均真实出现在正文里（SOP §8.1）：逐版核查词表均在场（P1 escrutinio/voto exterior/proclamación/mayoría；P2 puente/trasladar/laborable/Inmaculada；P3 vela/corona/belén/sillón/estreno；P4 jornada/fase liga/pleno/eliminatoria/modesto；P5 emisora/plantilla/lavado/repasar/modo estudio；P7 belén/villancico/alumbrado/caseta/pista de hielo、human/mogging/maxxing）。
- 中文残留：`.text.md` 中统一汉字 **0 个**；8 张 SVG 可见文本中汉字 **0 个**（P1 三色蛾 SVG `<title>Lucerna 三色蛾</title>` 元数据内的 `三色蛾` 3 字不可见，与核心同文）。
- P1 顶栏俄语注 `НЕДЕЛЯ ПОДСЧЁТА　ИТОГОВ НЕТ` 与 P1 栏头 `¡EL RESULTADO OFICIAL LLEGA ESTA SEMANA!` 对应，属同一 gloss 的俄语翻译，非误译。

### 3.6 目录、跨版引用、页码、级别徽章

- P1 目录 7 条版名、级别与实际各版一致（P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2→B2、P8 todos）；各版栏头级别与目录一致（P2 NIVEL A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 三级分栏）。
- P1→P2/P3/P4/P6、P2→P7、P3→P4、P4→P6 的版面指引均指向正确版面；P1「UNA SEMANA, TRES CITAS」三事与 P2/P4/P3 一致（周一 7 连休、周二 8 Inmaculada + Barça–City、周日 13 第三支蜡烛 + Atlético–Valencia）。
- P4 赛程表 10 场与正文逐场一致（日期、时间、球场均正确；周一 14 日 Espanyol–Celta 标注「fuera de esta semana」正确）。
- 页脚 `Страница {n} из 8` 8 版齐全；刊头 VOL.7、刊期「SEMANA DEL 7 AL 13 DE DICIEMBRE DE 2026」正确；页脚家具正确。

### 3.7 事实外部核实（本轮新做公开网络复核，非引述 round2）

- **29-N 大选**：真实选举。El Nuevo Día / EFE：RAE 投票在「大选四天后」；多家 11 月 30 日报道：PP 获胜（暂计 132–134 席）、PSOE 115–116、Vox 52，Sánchez 致电 Feijóo 祝贺；18:00 投票率 **68,15%**（本版写 68,2%，四舍五入正确），「比 2023 年同一时刻高约 15 点」一致。本版不印席位数字、留 TO-FILL 的做法诚实（见 §四）。
- **欧冠 J6**：UEFA 官方赛程：12 月 8 日 Villarreal–Sabah 18:45、Barcelona–Man City 21:00；12 月 9 日 Betis–Como 18:45、Arsenal–Real Madrid 21:00、PSV–Atlético 21:00——与本版 P4 逐场一致（此前看似可疑的 Sabah/Como 均为真实对手）。J5 赛果（皇马 5–1 PSV、Sabah 1–4 Barça）与本版「皇马 15 分第一、巴萨 12 分第四」一致。
- **LaLiga J16**：EFE / Besoccer：10 场日期时间与本版赛程表逐场一致（Elche–Sevilla 周五 21:00 至 Espanyol–Celta 周一 21:00）。
- **国王杯**：Eurosport：第二轮 12 月 1–3 日 28 场、Sestao–Villarreal 12 月 2 日 21:00、抽签 11 月 23 日；1/16 决赛 12 月 15、16、17 日；Supercopa 四队轮空——C-1 修复的事实依据确凿。
- **GTA VI**：Rockstar 官网：2026 年 11 月 19 日发售 ✓；Cocoteo FM 由 Bad Bunny 与 RaiNao 主持，Rosalía «Candy»、Judeline «Besito»、Bb trickz «Malvada」均在播单内 ✓；「三周后」11 月 19 日 + 3 周 = 12 月 10 日，正在刊期内 ✓。
- **年度词**：Cambridge 官网：`human` 为 2026 年度词，2026 年 11 月 18 日公布 ✓；Collins：`mogging`，11 月 3 日 ✓；Dictionary.com 官网（2026 年 10 月 25 日）：`maxxing` ✓（本版 P7 写 10 月 25 日正确，26 日为部分二次报道的时区日期）；Oxford：四位候选 `doomerism / microdrama / post-literate / slopaganda`，12 月 1 日公布 ✓；FundéuRAE 官网：2025 年度词 `arancel`，2025 年 12 月 17 日公布 ✓。
- **DLE 第 24 版**：2026 年 10 月 30 日呈出，99,990 条目、约 209,000 义项，新词含 `turistificación`、`basuraleza`、`influencer` ✓。
- **RAE 主任投票**：EFE 11 月 28 日：12 月 3 日周四秘密投票，Muñoz Machado 需三分之二票连任第三任期，未达则新程序「预定 12 月 10 日周四」；Grijelmo 12 月 13 日就任 sillón ✓——与本版 P3 逐字一致。
- **马德里圣诞灯光**：马德里市政府 diario.madrid.es：11 月 21 日周六 19:00 Cibeles 点亮，1,400 万＋ LED、250＋ 处、Sol 树约 37 米、Cibeles 冷杉 22.2 米 ✓。
- **Belén**：Palacio Real 12 月 4 日–1 月 10 日；Comunidad de Madrid（Real Casa de Correos, Sol）11 月 26 日–1 月 6 日，500＋ 人物、128 m²（本版写「casi 130 m²」准确）✓。
- **El Gordo 2026**：2,870M 欧元（2025 年 2,772M，+98M）、205 系列、100,000 号码、1,807 奖球、 décimo 20 欧元、Gordo 400,000/ décimo、净奖 328,000 ✓。
- **圣诞消费**：Sensormatic Solutions《Navidad 2026》：户均 482.90 欧元、31% 消费者将用 AI 工具 ✓。
- **TikTok 周榜数字**（#gta6 103.8M、#huelga 96.6M、#mercadona 85.3M）与「GTA 6 Car Wash」模板 11 月 14 日：属趋势池数据，公开搜索无法独立复核，按核心趋势池采信，未列为问题。

### 3.8 8 版逐版看图

8 张 PNG 全部目检，无溢出、无重叠、无压页脚、无细线穿字（occlusion 0 flags、boxtitle 0 DEFECT 与出框扫查 0 flags 佐证）；图片与出处：P1 投票箱线描标注「Ilustración de la redacción, no una fotografía」＋「Ilustración: La Lucerna」；P3 Teatro Real 1853 照片标注「Fotografía: Charles Clifford, 1853 — dominio público (Wikimedia Commons)」；P7 中世纪祈祷书图注「Manuscrito medieval — dominio público」；P8 天鹅钢笔「Pluma de cisne — dominio público (Wikimedia Commons)」。

- **P1**：栏头在栏内；LA COPA 框 `del 15 al 17` 在印；词注桥 `(CERA)` 在印；TO-FILL 结果框 7 处；QUIZ Q7–10 完整。
- **P2**：Q11–28 完整；「EL PUENTE, COMUNIDAD A COMUNIDAD」栏头跨栏但无裁切、无重叠（boxtitle OBSERVE，见 §五）。
- **P3**：Q29–46 完整；El Gordo 三数据框完整。
- **P4**：`Los dieciseisavos son del 15 al 17 de diciembre` 在印；10 场赛程表完整；Q47–64 完整。
- **P5**：C 节标题下桥接句 `Внимание: после dejar de употребляется инфинитив.` 清晰在印；Q75 题干 `La gente no deja de ___ a GTA VI. (jugar)` 在印；Q65–82 完整。
- **P6**：图表柱长带数字标注；TO-FILL 结果框 12 处；Q83–100 完整。
- **P7**：`ERRORES TÍPICOS` 栏头在栏内；金句 8 条附页码注；读者园地 Marta 信；Q101–112 完整。
- **P8**：答案栏 `75. jugar — dejar de + инфинитив` 卡片目检确认；全部 150 条答案在印，与 `.text.md` 一致；范文 99 词在印。

---

## 四、核实通过清单（已逐项复核，非推断）

- **22 处 TO-FILL 诚实留空**：P1 结果框 7 处（胜者、得票、席位、参与率、是否绝对多数、与谁组阁）、P4 赛程结果 3 处（J16 赛果、第二轮国王杯赛果）、P6 结果框 12 处（PP/PSOE/Vox/Frente Amplio 各得票＋席位 8 项、参与率、绝对多数）；四处 occurrence 计数一致（SVG、print 文字层、web 文字层、`.text.md` 均为 22 处）。
- **席位数字红线**：print 文字层检索 184/186/187 均 0 命中；132/133/134 仅作为题号 132–134 出现。纸面不写任何编造席位；KIT §6 要求「填数时胜者须为 PP/Feijóo」已被真实结果证实（PP 获胜，Sánchez 致电 Feijóo 祝贺）；真实初步数据（PP 133±1、PSOE 115–116、Vox 52）暂不写入本版，填数轮以 JEC / 内政部官方计票为准。
- **C-1 同步产物三侧一致**：P1/P4 两处 `del 15 al 17` 在 SVG、PDF 文字层（print 与 web 各 2 命中）、`.text.md`（第 148、712 行）全部落地；其余 6 页 SVG 哈希与 KIT §9 一致，无意外变动。
- **读者园地**：P7 Marta 信明确标注为编辑部示例（`Marta（ejemplo, escrito por la redacción）`），俄语注亦明确（`настоящих писем к сдаче номера не пришло, публикуем этот пример; обещание переносится в VOL.8`）；承诺顺延 VOL.8；下期预告为 VOL.8。
- **ABSTRACT.txt**：一行俄语摘要，无 ASCII 双引号，含刊名、目标语、主题（29-N、puente、El Gordo、J16、欧冠、GTA VI）、150 题、A2–B2 分级及「объяснениями на русском」。
- **字体**：两 PDF 全部字体已嵌入（含 Newsreader / Noto Serif / Noto Sans / UnifrakturMaguntia；web 版为 Lucerna- 前缀裁切字体）。
- **版次一致性**：print 与 web 两 PDF 内容逐字节文字层一致（PyMuPDF、pdftotext 均一致），仅字体子集命名不同；8 页尺寸 1462.5 × 2025 pt 一致。

---

## 五、说明（不计入问题数）

1. **P2 栏头 OBSERVE**：`EL PUENTE, COMUNIDAD A COMUNIDAD` 右溢 +102.5 px 与核心同值，属继承项，按 STRADDLE 规则为 OBSERVATION 非缺陷；卡片目检确认无裁切、无重叠。
2. **中部留白带**：P2/P3/P5/P6/P7 中部带状留白为继承核心版式，SOP 未规定填满率；不影响阅读与练习。
3. **P6 图表柱长非严格按比例**：每柱带数字标注（176/174、1/4/24 天），读图题按标注作答；图表为示意而非比例图。
4. **Q140 俄语题干措辞略松**：`Каждое место должно учитываться`（「须被计入」）vs 西语键 `Cada escaño tiene que contar`（「须算数」）——意思相通，答案键 `Cada escaño tiene que contar` 本身准确。
5. **Q135 答案注泛化**：`El viernes empieza la jornada 16. — подлежащее + глагол + дополнение`——原文 `El viernes / empieza / la jornada 16` 实际为时间状语＋动词＋主语，答案句与主语判定本身正确（`la jornada 16` 为主语），注语为套语，可接受。
6. **P7 牛津年度词现在时**：建版日（11 月 30 日）时 12 月 1 日未到，用现在时 `Oxford anuncia la suya el 1 de diciembre` 合理；现已外部核实 Oxford 确于 12 月 1 日公布。
7. **Dictionary.com 日期**：本版写 10 月 25 日，与 Dictionary.com 官网页面日期一致；部分二次报道写 26 日为时区口径差异。
8. **TikTok 周榜数字与「GTA 6 Car Wash」模板日期**：属趋势池数据，公开搜索无法独立复核，按核心趋势池采信。
9. **P2/P4「第二轮国王杯」**：P4 正文「Los dieciseisavos son del 15 al 17 de diciembre」与 P1「LA COPA」框一致；Q62/Q63 的 `empieza el 1 de diciembre` 与 `sorteo enfrenta al Sestao con el Villarreal` 均与 Eurosport 事实一致。
10. **29-N 初步结果**：外部核实显示 PP 获胜、Feijóo 领先，但本版按 SOP 诚实留 TO-FILL，填数轮以 JEC / 内政部官方计票为准；本轮不将初步结果写入报告结论。

---

## 六、未验证清单

- **网站封面**（cover.json / 封面块 / 动图）不在本版校对范围内，未核。
- **填数轮**：22 处 TO-FILL 填数后，按 SOP 须再做完整一轮校对（本轮定稿结论仅覆盖填数前状态）。
- **TikTok 周榜数字**（#gta6 103.8M 等）与「GTA 6 Car Wash」模板 11 月 14 日：趋势池数据，公开搜索无法独立复核，按核心趋势池采信。
- **读者园地真实来信**：本期无真实来信，Marta 信为编辑部示例，已标注；承诺顺延 VOL.8。
- **29-N 官方最终席位**：截至本轮（12 月 1 日）官方计票进行中，纸面诚实留空；填数轮以 JEC / 内政部为准。

---

## 七、结论

**定稿（填数前）。**本轮发现 **0 个问题**。

- C-1 同步两处 `del 15 al 17` 在 print 文字层 + SVG + `.text.md` 三侧全部落地，旧串 0 命中；Q75 `jugar` 完好，`jugando` 0 命中；F2 词注桥 `(CERA)` 已落地；P1/P7 栏头右缘 1843.9/1843.8 px 均在栏内。
- 全部机械门禁复跑通过（p8 150/150、compare CLEAN、freeze 0 长删、occlusion 0 flags、boxtitle 0 DEFECT、出框扫查 0 flags、print/web 文字层逐字节一致、P8 最小字号 10.125 pt）。
- 150 题逐题重推 150/150 正确；全部日期星期与事实逐项外部核实通过；8 版逐版目检无溢出、无重叠。
- 22 处 TO-FILL 按 SOP 诚实留空，待填数轮执行；填数后须再做完整一轮校对。

— 第 3 轮独立校对员，2026-12-01

