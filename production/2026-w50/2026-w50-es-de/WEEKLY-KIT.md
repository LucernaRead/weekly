# WEEKLY-KIT — La Lucerna · VOL.7 · 西班牙语扩散版（W50，读者语：德语）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：西班牙语（es）。读者语：德语
（German）。本版为 es 核心（`production/2026-w50/core-es/`，round2 零问题定稿）
的扩散版：西班牙语正文一字不动（freeze diff 见 §7），讲解层（题目讲解、词汇注释、
语法点、范文点评、读者园地说明等一切面向读者的解释文字）按读者母语德语原生
重写，非机翻、非西班牙语讲解层搬运。构建者自查本，不是最终定稿——最终定稿由
独立校对员复核。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Newsreader / Noto Serif）。刊名 La Lucerna。VOL.7（台账
  `production/volumes.json`：2026-W50=7，协调员分配，本构建未动）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
  `content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、`render.py`
  复用 es 核心构建代码，页脚改为 VOL.7，刊头副标为「SPANISCHER TEXT — DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER」。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 47 / B1 75 / B2 28。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。按题型（德语题型名）：
  见 `run.py` 输出（与核心一致的数量分布）。
  范文 99 词（核心实测 `len(MODELO.split()) == 99`，扩散未动）。
- P8 答案最小字号：10.125 pt（SOP §1.1 下限 9.75 pt；低于 11.25 pt 目标，按 §1.1
  步骤 4 放行并记录；与核心同值）。
- 输出：print PDF `La-Lucerna-VOL7-es-de.pdf`（CairoSVG 全量渲染，8 页）；web PDF
  `La-Lucerna-VOL7-es-de-web.pdf`（`tools/webpdf.py`，文字层 48907 字节，与 print PDF
  文字层字节一致）；文本导出 `2026-w50-es-de.text.md`（SVG 导出，47873 字节，
  1942 行）；`ABSTRACT.txt`（德语读者版摘要，见 §9）。

## 2. 逐版内容

- P1 头版（A2）：「El resultado oficial del 29-N」。只写程序性事实：投票日 11-29
  09:00–20:00 半岛、加那利 19:00 关门；38,728,356 选民＝境内 35,958,711＋海外
  2,769,645；正式计票 12-04–07、 reclamaciones 12-04–08、proclamación 12-08–16、
  新议会 12-23 成立；350 席、绝对多数 176。结果数字一律 TO-FILL（见 §6），正文零席
  位数字。本周词：«el escrutinio general»。插图：编辑部线描投票箱（非照片，已标注）。
  顶栏口号「¡EL RESULTADO OFICIAL LLEGA ESTA SEMANA!」。
- P2 生活（A2）：「El puente divide España en dos」。12-06 宪法日逢周日，九个自治区＋
  梅利利亚挪假至周一 7 日（Andalucía、Aragón、Asturias、Cantabria、Castilla y León、
  Extremadura、Madrid、Murcia、La Rioja、Melilla）；其余地区周一上班；周二 8 日
  Inmaculada 全国放假；Navarra 另有周四 3 日 San Francisco Javier；连休 12-05–08
  四天。马德里圣诞灯光（11-21 点亮，1,400 万＋LED，250＋处；Sol 树约 37 米，
  Cibeles 冷杉 22.2 米）；Plaza Mayor 市场 11-27–12-31（104 摊）。AND YOU? 征集继续。
- P3 文化（A2→B1）：「La tercera vela y el belén」。将临期第三支蜡烛 12-13 周日；
  Belén del Palacio Real 12-04–01-10、Belén Comunidad de Madrid（Real Casa de Correos）
  11-26–01-06（500＋人物，约 130 m²）。RAE：12-03 周四投票选院长，Santiago Muñoz
  Machado 需三分之二票连任第三届，否则新程序预计 12-10；DLE 第 24 版 10-30 发布，
  99,990 词条、约 209,000 义项，新词 turistificación、basuraleza、influencer；
  Álex Grijelmo 12-13 周日就座。电影：12-04 周五 Dune 重映、Ray Gunn、Noche de paz 2、
  Trinidad；12-11 周五 En nombre de otro、Jasmine & Jambo。图片：1853 年 Charles
  Clifford 的 Teatro Real 照片（见 §5）。
- P4 体育（B1）：「La jornada 16: el Barça visita Málaga y el Madrid recibe a Osasuna」。
  西甲第 16 轮完整 10 场赛程表（周五 11 日 21:00 Elche–Sevilla；周六 12 日
  Levante–Alavés 14:00、Villarreal–Rayo 16:15、Málaga–Barcelona 18:30、Betis–Racing
  21:00；周日 13 日 Atlético–Valencia 14:00、Deportivo–Athletic 16:15、Real
  Sociedad–Getafe 18:30、Real Madrid–Osasuna 21:00；周一 14 日 21:00
  Espanyol–Celta）——只列赛程，赛果 TO-FILL。欧冠第 6 轮：周二 8 日 Villarreal–Sabah
  18:45、Barcelona–Manchester City 21:00 Camp Nou；周三 9 日 Real Betis–Como 18:45、
  Arsenal–Real Madrid 21:00、PSV–Atlético 21:00；第 5 轮后皇马唯一全胜 15 分第一，
  巴萨第四 12 分。国王杯第 2 轮 12-01–03（28 场单场淘汰，弱队主场）；32 强 12-16–17，
  含 4 支超级杯队（皇马、巴萨、马竞、皇家社会）；抽签日期未核实，未写。
- P5 青年（B1）：「GTA VI no se apaga: tres semanas después, sigue mandando」。GTA VI
  2026-11-19 发售；11-16 那周 #gta6 1.038 亿次观看，西班牙 TikTok 榜首，领先 #huelga
  9,660 万与 #mercadona 8,530 万；Cocoteo FM（Bad Bunny＋RaiNao 主持），西班牙声音
  Rosalía «Candy»、Judeline «Besito»、Bb trickz «Malvada»；«GTA 6 Car Wash» 模板
  11-14 起。考试季：#universidad、#examen 仍居热门。
- P6 深读（B2）：「Cómo se lee un escrutinio: del 29-N al 23 de diciembre」。只用制度
  事实与程序事实：D'Hondt 按省分配、3% 门槛、350/176；29 日 18:00 投票率 68.2%，
  比 2023 年同一时刻高约 15 个百分点；Sánchez 选举夜致电 Feijóo 祝贺；AEMET：12 月
  初稳定、偏暖、多雾、少雨，12-07–13 气温回落至当季值。时间线 11-29 → 12-23；
  350 席图（176/174）与 1/4/24 天日历图（11-29→12-23 共 24 天，复用 W49 结构）。
  结果表 TO-FILL（见 §6）。
- P7 精讲（A2→B2）：A2 现在完成时（he votado…；he＋过去分词，he 后不接原形）；
  B1 圣诞词汇（belén、villancico、alumbrado、caseta、pista de hielo）＋三动词
  （encender las luces、poner el belén、cantar un villancico）；B2 年度词
  （Cambridge «human» 11-18、Collins «mogging» 11-03、Dictionary.com «maxxing»
  10-25、Oxford 12-01 公布，候选 doomerism、microdrama、post-literate、slopaganda；
  FundéuRAE 12 月选西班牙年度词，2025 年 «arancel» 12-17 公布，2026 年日期未核实、
  未写）。常见错误：he＋原形、el puente 性别、日期格式（el 7 de diciembre）、
  cuando＋将来虚拟式。本周生词：«el décimo»。读者园地：示例信（Marta，在北京学
  西班牙语，标注 ejemplo、编辑部撰写）＋双语披露，无真实来信，承诺顺延 VOL.8。
  下期预告（VOL.8）：El Gordo、街头圣诞、读者来信、欧冠继续、年终电影。
- P8 测评＋答案（38 题）：A 补全编年 8、B 常识 8、C 阅读 4、D 造句 4、E 翻译 4、
  F 配对 4、G 对话 5、H 写作 1；答案按版面分页排列，每题一句读者语简析；范文
  «Mi puente de diciembre» 99 词（12-07 连休、12-08 Inmaculada、12-11 第 16 轮开赛、
  12-13 第三支蜡烛、12-22 El Gordo）。

**讲解层（本版特有）**：全部解释文字用德语原生重写，包括 P1 桥接 gloss、每版
练习题干与题型名、词汇注释、P6 图表说明、P7 语法讲解与常见错误点评、P8 每题一句
简析与范文点评、读者园地披露。西班牙语正文、标题、引文、金句一字不动。

## 3. 本周金句（P7，逐字摘自本期 P1–P6，程序核查每句正文 1 次＋P7 1 次；与核心一致）

1. «El escrutinio general es del 4 al 7 de diciembre.»（P1）
2. «Las nuevas Cortes se constituyen el 23 de diciembre.»（P1）
3. «El martes 8 es festivo en toda España.»（P2）
4. «El mercado de la Plaza Mayor abre hasta el 31 de diciembre.»（P2）
5. «La tercera vela se enciende el domingo 13 de diciembre.»（P3）
6. «La jornada 16 se juega del viernes 11 al lunes 14 de diciembre.»（P4）
7. «GTA VI salió el 19 de noviembre de 2026.»（P5）
8. «Leer un resultado es leer también su fecha.»（P6）

## 4. 趋势 / 事实来源（与核心一致）

- 趋势池：`goals/lucernaread-social-media-operations/hidden_files/w50/trends/es.md`
  （T-01…T-16、拟定 8 版结构、图片线索、红线过滤 R-01…R-10、待核实 §5）。
  W49 承诺兑现：29-N 正式结果（TO-FILL，见 §6）、P2 AND YOU? 征集继续、读者园地
  示例信＋披露（承诺 VOL.8）、下期预告写 VOL.8、圣诞临近（P2/P3）、欧冠继续（P4）。
- 大选约束（本期最大约束）：2026-11-30 流传的临时席位数字互相矛盾（PP 132/133/134；
  PP+Vox+UPN 184/186/187；Frente Amplio 9/10/11），且缺海外票（CERA）。趋势池内零
  席位数字。本期正文不写任何席位数字、不拿民调当结果；只写程序性事实，全部结果槽
  位见 §6，待 2026-12-04–07 正式计票后由填数轮另行填入。
- 日期 / 星期全部用 `date`（Europe/Madrid）核实：12-03 周四、12-04 周五、12-05 周六、
  12-06 周日、12-07 周一、12-08 周二、12-13 周日、12-22 周二、12-23 周三。
- 待核实三项（趋势池阻塞点），处理结果：(1) 国王杯 1/16 抽签日期——未核实，正文只写
  32 强比赛日 12-16–17，不写抽签日；(2) *Vengadores: Doomsday* 上映日（17 或 18 日）
  ——未核实，正文不写该片具体上映日；(3) FundéuRAE 年度词公布日期——未核实，正文只写
  「12 月选」，不写具体日期。三项均按「核实不了就不用或只写已确认的部分」处理。
- 红线：不碰国际政治；西班牙国内政治可以。48 周年纪念不作选题（只留桥假日历节点）。
- 事实核对要点：桥假九个自治区＋梅利利亚（据趋势池 §6）；马德里灯光 11-21 点亮、
  1,400 万＋LED、250＋处、Sol 树约 37 米、Cibeles 冷杉 22.2 米；Belén Comunidad de
  Madrid 11-26–01-06、500＋人物、约 130 m²；Plaza Mayor 市场 11-27–12-31、104 摊；
  El Gordo 12-22 周二 09:00 Teatro Real、奖金 €2,870M（比 2025 年多 €98M）、205 个
  系列、每注 €20、Gordo 每注 €400,000（€40,000 以上 20% 扣留，净 €328,000）、新球
  （100,000 个号码＋1,807 个奖）；LaLiga J16 与欧冠 J6 全部赛程与时间（见 §2 P4）；
  29-N 18:00 投票率 68.2%、比 2023 年同一时刻高约 15 个百分点；选民总数
  38,728,356＝35,958,711＋2,769,645（加法已验）；AEMET 12 月初预报（稳定、偏暖、
  晨雾、少雨）。

## 5. 图片（只用明确 PD/CC0，逐张核许可；与核心一致）

| 版 | 图片 | 许可 / 署名 |
|---|---|---|
| P1 | 编辑部线描投票箱 `illus_voto` | 非照片，编辑部插图，已标注 |
| P3 | `assets/teatro_real1853.jpg`（1280×853，PIL 验过）——1853 年 Teatro Real 照片 | PD（Commons API：LicenseShortName "Public domain"，License "pd"，AttributionRequired false）；摄影 Charles Clifford（1820–1863）；文件 `File:Teatro Real de Madrid en 1853.jpg`；署名取自 Commons API Artist 字段。下载走 `commons.wikimedia.org/wiki/Special:FilePath/<文件名>?width=1200` |
| P7 | `assets/book_hours.jpg` 中世纪祈祷书装饰首字母 | PD，复用 W47/W48/W49 |
| P8 | `assets/swan_pen.jpg` 天鹅钢笔照片 | PD，复用 W47/W48/W49 |
| 顶栏 | `assets/lucerna-moth.svg` | 复用 W49 |

- 明确排除：Congreso 半圆大厅照片（CC-BY-SA 3.0，不合 SOP §6）；Ponzano 狮子
  `File:Leon Cortes.jpg`（Commons API 核实：LicenseShortName "CC BY-SA 3.0 es"，
  AttributionRequired true，不可用）。
- 复制进 `assets/` 但本期未用：`teatro_real1890.jpg`（1890 年 Teatro Real 舞会版画，
  W49 已核 PD，复用文件，本期 P3 改用 1853 年照片，故未用）。

## 6. TO-FILL（待补填清单）与填数流程（与核心一致，原样保留）

建版时（2026-11-30）以下数字尚不存在，全部留明确槽位，正文只写程序性事实＋计票
制度＋结果时间表，绝不编造、绝不拿民调当结果。**「[TO-FILL]」字样共 22 处**
（SVG 内 `grep -o "TO-FILL"` 计数；文本导出 18 处，见 §7），其中数值槽位 17 个、
标题/表头标记 5 个：

1. **P1 结果框**「EL RESULTADO — [TO-FILL]」（7 处字样）：标题标记 1 处；表头标记
   1 处（`[TO-FILL — RESULTADO OFICIAL DEL 29-N]`）；数值槽 5 个——得票胜者、
   席位胜者、投票率、是否绝对多数（176）、与谁相加能过半。填数：2026-12-04–07
   正式计票期间，来源 Junta Electoral Central / Ministerio del Interior 官方结果。
2. **P6 结果表**「EL RESULTADO — [TO-FILL]」（12 处字样）：标题标记 1 处；表头标记
   1 处（同上）；数值槽 10 个——投票率；PP 得票/席位；PSOE 得票/席位；Vox 得票/
   席位；Frente Amplio 得票/席位；是否绝对多数（176）。填数时间与来源同上；
   注明临时与正式之差。
3. **P4 赛果**（3 处字样）：第 16 轮赛果 2 处（框「LA JORNADA 16, EN CIFRAS」内
   `[TO-FILL — JORNADA 16]` 1 处＋赛程表注 `[TO-FILL — se completan del 11 al 14 de
   diciembre, con la fuente oficial de LaLiga]` 1 处，同一组数）；国王杯第 2 轮赛果
   1 处（`[TO-FILL — resultados, con la fuente oficial de la RFEF]`）。填数：
   第 16 轮 2026-12-11–14、国王杯第 2 轮 2026-12-01–03，来源 LaLiga / RFEF 官方。

填数流程：填数人在对应 `content*.py` 的 `[TO-FILL]` 槽位填入数字（保留「临时/
正式」标注与来源），重跑 `run.py`＋`render.py`，复跑 §7 全部门禁（freeze 8/8、
p8 compare、occlusion 0 标记、print/web 文字一致、keycheck、金句核查），确认
TO-FILL 残留为 0 后再交独立校对。

**§6 一致性要求（核心 KIT 2026-11-30 写入，校对 round1 §五）**：P6 正文已写胜者——
「el presidente Sánchez llamó a Feijóo para felicitarle por la victoria」
（来源：趋势池 T-15，elnuevodia 11 月 30 日报道「la derecha gana」及致电祝贺）。
填数轮填入 P1 结果框「得票胜者 / 席位胜者」与 P6 结果表「PP 得票/席位」时，
胜者须与正文一致（PP / Feijóo 为胜者），不得出现正文称 A 胜、结果框填 B 胜的
矛盾。红线禁的是席位/得票数字而非胜者身份，故正文写胜者不违规；但填数时若
官方结果与正文胜者表述冲突，须先改正文、再填数框，不得只改一边。

## 7. 构建命令与门禁输出（2026-11-30）

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-es-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-es/svg --edition-svg production/2026-w50/2026-w50-es-de/svg
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/2026-w50-es-de/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 <基线复现的核心 P8，见下注> --edition-p8 production/2026-w50/2026-w50-es-de/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-es-de/svg --json <scratch>/occlusion-de.json
```

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；按级别 A2 47 / B1 75 /
  B2 28；按版 P1 10、P2–P6 各 18、P7 12、P8 38；ALL DONE。
- `render.py`：print PDF 2097344 字节；web PDF 402507 字节，文字层 48553 字节。
- `freeze.py diff`（核心 SVG vs 本版 SVG）：rc=0；新增拉丁串 467 条（读者语讲解＋
  答案注释，预期内），移除串为中文讲解；新增 CJK 字符 14 个，全部为 U+3000
  表格分隔符。西班牙语正文冻结。
- `p8.py extract`：150/150。`p8.py compare`：**CLEAN**（missing=[]、extra=[]、
  keydiff=[137, 138]——Q137/138 为翻译题，答案注释按读者语重定向，属预期差异，
  与 B 组 ja 版同值）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
  **0 flags**。
- print/web PDF `pdftotext` 字节一致（48553 字节），文字层相同。
- P8 答案最小字号 10.125 pt（PyMuPDF 实测，答案区最小 span；≥ SOP §1.1 下限 9.75 pt）。
- 文本导出：`extract_text2_fanout.py`（B 组 D5-aware 脚本，SVG 导出）重导，
  47526 字节，1933 行；TO-FILL 残留 18 处字样（与核心文本导出同值；SVG 内
  22 处，另 4 处在导出器合并/跳过的元素内）。

**注：核心 P8 SVG 陈旧（2026-11-30 发现）**：已入库的 `core-es/svg/p8-ejercicios.svg`
（mtime 13:56:18）仅含「— PÁGINA 8 —」＋本地编号 1–38 答案，系独立 `content8.py`
运行产物（注册表当时只有 P8 的题），非完整 `run.py` 产物；核心 KIT §7a 称 freeze 8/8
在 13:40–13:50，发生在 13:56 覆盖之前。核心 print PDF（13:23 建）含全部 8 个
PÁGINA 头与 150 答案，不受影响。本版 p8 compare 改对 freeze-baseline 复现的核心 P8
（完整 `run.py` 产物，P1–P7 与入库核心逐字节相同，extract 150/150）做对照，结果
CLEAN。本版未动核心任何文件；该问题已上报协调员。

## 8. 自校记录（构建者自查，SOP §8）

- 扩散方式：复用核心构建代码与上一任 A 组员已渲染的 8 SVG＋8 卡＋PDF（2026-11-30
  15:13–15:15Z 渲染，TOTAL 150，级别/版面分布与核心一致）；讲解层为上一任原生重写
  （非机翻），本轮未重写讲解层，只修版式溢出与遮挡（见下）。
- P1 溢出修复（德语版）：P1 溢出 93 px（bridge 折 5 行、CIFRAS 框第 3 条折 3 行，框溢至第 2 栏）：bridge 删 `Hinweis ·`/`die`/`le/la` 等冠词、第 3 条 gloss 缩为 `(Ziehung, 22. Dezember)`；重测 flow 止于 y=1515。
- P8 溢出修复（四版同）：答案行合计核心 155 行，本版初版 169 行、P8-keys
  止于 y≈2590（超底 2560）。按 SOP §1.1 阶梯第 2 步把变长的 2 行答案注释各缩为
  1 行（答案键本身一字未动）：如 `Subject + verb + time` → `S + V + time`、
  Q137/138 注释 → `Cf. original.`；Q60/62/63/64/139 在核心中亦为 2 行，原样保留；
  en Q46、de Q81 无法缩至 1 行，原样保留。重测合计 156 行。
- 遮挡修复（四版，occlusion audit 实测缺陷，均源于译文长于固定单行槽位；缩短方案
  与 B 组 ja/pt/nl/ru 的已过审写法一致）：P1 边栏一句（`Fünf Schlüssel, keine erfundenen Zahlen.`，362 px ≤ 378.5 px）、P1 本周词一句（`„Allgemeine Auszählung“: 4.–7. Dezember.`，1 行）；P7 读者园地披露 `ldcn` 缩为 3 行（`Anmerkung: Bis Redaktionsschluss keine echten Briefe — wir drucken dieses Beispiel. Versprechen gilt für VOL.8!`），栏高回落 58 px，下期预告不再撞页脚。
- 重渲染：2026-11-30 18:55–19:03Z，合规锁脚本 `wait_and_render.sh`（noclobber 原子
  取锁、读回确认 token、释放前比对 token；第 3 轮 20 分钟超时因前一持锁者未放，
  第 4 轮取锁成功），4 版串行重渲染，`ALL 4 RENDERED OK 2026-11-30T19:02:57Z`，
  0 条 FLOW OVERFLOW / HEAD TOO WIDE。
- 门禁复跑：见 §7，全绿；改动页卡片目检：P1 四版＋de P7 实际看过，边栏一句、
  本周词一句、副标题、下期预告与页脚均无遮挡。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json`
  未动；核心文件未动。

## 9. 最终文件（2026-12-06 Villamarín→La Cartuja 同步重渲染后实测值，见新 §14；Copa R2 旧值见 §13）

- `La-Lucerna-VOL7-es-de.pdf`（print）：2097677 字节，SHA-256 0fb0022ae2893fea840d8759c0376e0187a23cc4640fb06985f32850a399630f
- `La-Lucerna-VOL7-es-de-web.pdf`（web）：402839 字节，SHA-256 eb325142894e0e4381287e8236ffb9667f636ac3f2e60cbac49236d2066ae164
- `2026-w50-es-de.text.md`：47873 字节，SHA-256 e7971dae172bcfbba6e68d642a6f57fed948692139738ae11952baeb39e696e9
- `ABSTRACT.txt`：一行，德语读者版摘要，无 ASCII 双引号。
- 8 张 `cards/*.png`（1950×2700）与 8 张 `svg/*.svg`（渲染中间件，可由构建代码
  逐字节复现；SVG 哈希：
- p1-portada.svg: a4e06853c02d1f66f721ace9f5cf39d32a0cfd6a2e8dac58e6175cdd009ddaf9
- p2-vida.svg: ce6a0a13ed57ca51f23f49f9bb2818b4ddeb4a25c050e6006ee4493b0686b339
- p3-cultura.svg: 7132c84aff15f89d95a9a6dfd918bcc86868bb05bbc43b44c1eab6aee926aa56
- p4-deporte.svg: 6bf84b8f9e46e006a09f26f41a0d472a89617363520bd9a319875bafb00ede58
- p5-juventud.svg: 3a6626767a9e1fedf42283762d687d72883d17721ac3b37e8c480cabd39ca677
- p6-afondo.svg: f76180f53cc729807eed22650b799e910e050543d0edc88ce2ea771803da051b
- p7-lengua.svg: be3bddcd2fa655d67bccbd36ac0f074d78b83597f85a13808ca091a8a3dad5a3
- p8-ejercicios.svg: 1b14f6749b6ef6f19d3680a657afe465bbfbd99fa0b9bb759b4b4f4a7da634e8
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w50/2026-w50-es-de/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-sync-a/`
  （`run-de.log`、`render-de.log`、`gates-de.json`、`freeze-diff-de.json`、
  `p8-extract-de.json`、`p8-compare-de.json`、`occlusion-de.json`、
  `render-all-sync-a.log`、`SYNC-LOG.md`）。

## 10. Q75 同步收尾（2026-12-01，核心 fix3 对齐，A 组）

- 改动（只改 Q75 相关）：`content56.py` 登记源 Q75 答案键 `jugando`→`jugar`、
  注释 `jugar → jugando`→`dejar de + infinitivo`；题头桥接句补 dejar de 提示：
  「Ergänze die Sätze mit dem Gerundium (-ando / -iendo). Beachte: Nach dejar de steht der Infinitiv.」。其余内容与 22 处 TO-FILL 不动；核心文件未动。
- 改后核验（五处一致）：P8 SVG、print 文字层、web 文字层、`.text.md` 均印
  `75. jugar — dejar de + infinitivo`；`jugando` 全版 SVG / `.text.md` / 双 PDF
  文字层 0 命中；P5 SVG 桥接句全文在位；TO-FILL 精确计数 22 处，四处一致
  （SVG / `.text.md` / print / web）。**订正 §7 旧文**：`.text.md` TO-FILL
  旧记「18 处」系 `grep -c` 行数（18 行含 22 处，4 行一行两处），实测 22 处，
  无导出器缺失。
- 重渲染：2026-12-01 00:01–00:02 UTC（同步员上一任，合规锁），
  `ALL 4 RENDERED OK 2026-12-01T00:04:22Z`，0 条 FLOW OVERFLOW / HEAD TOO WIDE；
  P5/P8 卡片随之重生成。收尾员未重渲染、未改源码。
- 门禁复跑（2026-12-01 02:06–02:09 UTC，收尾员独立重跑，`run_gates_syncA.py`）：
  `freeze.py diff` rc=0（新增拉丁串 437 条为读者语讲解＋答案注释，预期内；
  新增 CJK 14 个，全为 U+3000 表格分隔符；西班牙语正文冻结）；
  `p8.py extract` 150/150；`p8.py compare` 对 fix3 核心 P8 **CLEAN**
  （missing=[]、extra=[]、keydiff=[137, 138]，翻译题注释按读者语重定向，预期差异）；
  `occlusion_audit.py` 自检 OK，**0 flags**；栏头出框扫查
  （`sweep_text_overflow_syncA.py`）**0 flags**；print/web PDF `pdftotext`
  48599 字节、逐页文字相同；P8 答案最小字号 10.125 pt
  （≥ SOP §1.1 下限 9.75 pt）；`.text.md` 47574 字节、1936 行。
- 门禁日志在 `hidden_files/w50/scratch-es-sync-A/`（`gates-syncA.log`、
  `gates-de.json`、`freeze-diff-de.json`、`p8-extract-de.json`、
  `p8-compare-de.json`、`occlusion-de.json`、`sweep-syncA.log`、
  `SYNC-LOG.md`）；渲染日志 `render-all-sync-A.log`、`render-de.log`。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json`
  未动；freeze baseline 未重跑（属核心重渲染，超出收尾范围；p8 compare 已对
  fix3 实测核心 P8 做对照，extract 150/150）。

## 11. C-1 同步（2026-12-01，核心 fix1 对齐，A 组）

- 问题：核心级错误 C-1——国王杯 1/16 决赛窗口应为 12 月 15–17 日（三天），
  核心 es fix1 已把 P1、P4 两处改为「del 15 al 17」（print SHA a1e525d0…）。
- 改动（A 组前任已改源码，本任只核验＋重渲染）：`content12.py`（P1）与
  `content34.py`（P4）各含「del 15 al 17」×1、「el 16 y el 17」×0（重渲染前核验）。
  Q75 不动：`jugar` 4 处、`jugando` 0 命中；TO-FILL 22 处原样。
- 重渲染：2026-12-01 11:13–11:14 UTC，合规锁（`es-c1-syncA-11018-20261201T110219Z`，
  noclobber 取锁、读回验 token），`run.py` / `render.py`（内含 webpdf）均 rc=0，
  0 条 FLOW OVERFLOW / HEAD TOO WIDE；仅 p1、p4 SVG 变化，p2/p3/p5/p6/p7/p8 SVG SHA
  与 §9 Q75 旧值逐一一致。`.text.md` 重导后仅两处 C-1 行变化（另修正导出器
  标题行硬编码 `# 2026-w50-es-es`→`# 2026-w50-es-de`，恢复本版旧标题；见 SYNC-LOG.md）。
- 门禁复跑（`run_gates_syncC1.py`＋`boxtitle_check.py`，日志
  `hidden_files/w50/scratch-es-c1-sync-A/`）：freeze diff rc=0；
  p8 extract 150/150；p8 compare **CLEAN**（keydiff=[137, 138]，预期差异）；
  occlusion **0 flags**；栏头出框扫查 **0 flags**；boxtitle **0 DEFECT**
  （1 OBSERVE，P2 标题超框 +102.5px，核心同值，继承；另 1 marginal）；
  print/web 文字层 8/8 页逐字相同（`pdftotext` 各 48597 字节、相等）；
  P8 答案最小字号 10.125 pt（≥ SOP §1.1 下限 9.75 pt）；TO-FILL 22 处四处一致；
  C-1 旧串「el 16 y el 17」SVG / `.text.md` / 双 PDF 文字层 0 命中，新串
  「del 15 al 17」每处连写计数 1（P1 一处被行尾折行拆开，SVG 与 print 文字层
  均为「del 15 al」＋次行「17」，已逐字核验在位）。
- 新产物 SHA/尺寸见 §9（print `fb657aef…`、web `553244f1…`、text.md `1a8db505…`）。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json`
  未动；核心与其它版未动；freeze baseline 未重跑（属核心重渲染，超出同步范围）。
- 后续：修完不等于定稿——本版待 round2 全量校对（协调员另派），一整轮零问题方可定稿。

## 12. fix2+fix4 同步（2026-12-05，核心 fix2/fix4 对齐，A 组）

- 同步源：核心 fix2（2026-12-05 04:18 UTC，FIX2-LOG.md）+ fix4（2026-12-05 11:25 UTC，
  FIX4-LOG.md）；核心 round6 定稿（print `f6e4bc8f…`、web `7701bdc6…`、text `5a24d699…`）。
  本版此前同步到核心 fix3（Q75，见 §10）。
- 改动（只改核心层 6 行，其余内容与 22 处 TO-FILL 不动；核心文件未动）：
  - D3（`content34.py:25`）：《Trinidad》导演归属错——`de Paz Vega` →
    `de Laura Alvea y José F. Ortuño`（fix2）。
  - BREVES（`content12.py:148`）：LA RAE 简讯——旧行
    `El jueves 3 vota a su director: ¿renueva Muñoz Machado? (Página 3)` →
    `El jueves 10, nuevo director. (Página 3)`（fix4 改写，fix2 缩短版已并入）。
  - N1（`content12.py:186`）：P2 框题——`EL PUENTE, COMUNIDAD A COMUNIDAD` →
    `EL PUENTE`（fix2；读者语 gloss 亦缩短以入框：`Feiertage nach Region` → `Feiertage regional`，见 §6；缩短后 boxtitle 0 DEFECT）。
  - D4-1（`content34.py:23`）：P3 RAE 段重写——12-01 撤选、12-03 首轮无人过半、
    12-10 两人第二轮（fix4；逐字照搬核心）。
  - D4-3 Q41（`content34.py:95–96`）：键 C→B；题干改为 12-10 两人对决
    `El jueves 10, la dirección se decide entre...`；注释按读者语译为
    「Am 10. Dezember entscheidet die zweite Runde zwischen Fernández-Ordóñez und Cebrián über den neuen Direktor」（注的语言随讲解层语言，见 C 组 SYNC-LOG 规则）。
  - P3 图注（`content34.py:34`）：`caption(..., CW, ...)` → `caption(..., CW - 8, ...)`
    （fix2 第四项；任务书未单列、按核心现行源码照搬——改前本版 print 文字层实测
    首行右缘 1400.2pt、超栏右缘 1396.5pt，与核心 fix2 缺陷同值）。
- 改后核验（源码 + SVG + `.text.md` + print/web 文字层）：7 处旧串 0 命中
  （`de Paz Vega`、`¿renueva Muñoz Machado? (Página 3)`、`COMUNIDAD A COMUNIDAD`、
  `renueva como director por un tercer mandato`、`Muñoz Machado necesita`、
  `dos tercios`、`El jueves 3 vota a su director`）；其余 4 处新串各 1 处
  （人名 `de Laura Alvea y José F. Ortuño` 跨栏断开、两半各 1 处且顺序在位，`El jueves 10, nuevo director. (Página 3)`、
  `no se presenta a la reelección`、`segunda votación entre Inés`、
  `la dirección se decide entre`）；Q41 印 `41. B`；Q75 仍印 `75. jugar`，
  `jugando` 0 命中；TO-FILL 22 处四处一致。
  P3 图注首行右缘 1346.4pt（≤ 栏右缘 1396.5pt）；BREVES LA RAE 行
  下缘 1708.9pt（＜ 框底 1717.5pt）。
- 重渲染两轮（均合规锁，见 `render-all-sync-a.log`，首轮日志另存 `run1-logs/`）：
  首轮 2026-12-05 13:01–13:03 UTC（同步 6 项后）；次轮 2026-12-05 13:11–13:16 UTC
  （gloss 缩短后）；每轮 `run.py` / `render.py` 均 rc=0，0 条 FLOW OVERFLOW /
  HEAD TOO WIDE；TOTAL 150。
- 门禁（`run_gates_sync_a.py`，日志 `hidden_files/w50/scratch-es-sync-a/`）：
  `freeze.py diff` rc=0（对照 fix4 核心 SVG）；
  `p8.py extract` 150/150；`p8.py compare` **CLEAN**（missing=[]、
  keydiff=[137, 138]，翻译题注释按读者语重定向，预期差异）；
  `occlusion_audit.py` 自检 OK、**0 flags**；`boxtitle_check.py` **0 DEFECT**；
  `spill_sweep.py` **0 SPILL**；栏头出框扫查（`sweep_text_overflow_sync_a.py`）**0 flags**；
  print/web 文字层 48818/48818 字节、逐页文字相同；
  P8 答案最小字号 10.125 pt（≥ SOP §1.1 下限 9.75 pt）；
  `.text.md` 47784 字节、1942 行。
- 新产物 SHA/尺寸见 §9（print `e1f311bd…`、web `1214aff1…`、
  text.md `1c1e30cf…`）。SVG 哈希变化仅 P1、P2、P3、P8（预期）。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；未动核心与其它版；
  freeze baseline 未重跑（属核心重渲染，超出同步范围；p8 compare 已对 fix4
  实测核心 P8 做对照，extract 150/150）。
- 后续：修完不等于定稿——本版待重校（协调员另派），一整轮零问题方可定稿。

## 13. Copa R2 填数同步（2026-12-06，核心 fill 对齐，A 组）

- 同步源：核心 fill（`content34.py:167`，2026-12-06 07:33 UTC 重渲染，print `20b516aa…`、
  web `e9161be8…`、text `7071fc55…`）。核心填数内容见核心 KIT §6/§7f 与
  `FILL-SYNC-LOG.md`（`hidden_files/w50/scratch-es-fill-dec06/`）。
- 改动（只改一处，逐字照搬核心）：`content34.py:167` 赛程表注 tnote——Copa 分句
  `[TO-FILL — resultados, con la fuente oficial de la RFEF]` →
  `seis equipos de Primera caen: Levante, Racing, Elche, Rayo, Celta y Getafe, ante Antequera, Reus, Cartagena, Europa, Arosa y Real Ávila (fuente: RFEF).`
  （`content34.py:3-5` 文件头注释同步更新。）其余内容与 21 处 TO-FILL 不动；核心文件未动。
  29-N 官方最终结果仍未出炉（内政部官方门户仍为临时计票 99.99%，正式计票 12-04–07
  进行中），P1/P6 共 19 处 TO-FILL 不填；第 16 轮 12-11–14 为未来赛程，不填。
- 改后核验（源码 + SVG + `.text.md` + print/web 文字层）：旧 Copa 槽位 0 命中；新句
  `seis equipos de Primera caen` 与 `Real Ávila (fuente: RFEF)` 四处各 1 处；Q41 印
  `41. B`；Q75 仍印 `75. jugar`，`jugando` 0 命中；TO-FILL 21 处四处一致；
  P3 图注首行右缘 1346.4pt（≤ 栏右缘 1396.5pt）；BREVES LA RAE 行下缘 1708.9pt
  （＜ 框底 1717.5pt）；P4 注脚末行底缘 1242.4pt（＜ 练习区分隔线 1281pt）。
  fix2/fix4 同步项复核在位：`de Laura Alvea y` / `José F. Ortuño`、
  `El jueves 10, nuevo director. (Página 3)`、`no se presenta a la reelección`、
  `segunda votación entre Inés`、`la dirección se decide entre` 四处各 1 处；7 处旧串 0 命中。
- 重渲染：2026-12-06 07:35–07:38 UTC，合规锁（`es-fill-dec06-ed-46300-20261206T073541Z`，
  noclobber 取锁、读回验 token）；每版 `run.py` / `render.py` / 文本导出均 rc=0，
  0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150。文本导出用本轮补丁版
  `extract_text2_fill.py`（核心 `extract_text2_w50.py` 加标题参数；旧 fanout 导出器
  已随 scratch 清理消失）；与 fix2+fix4 版 diff 仅 Copa 注脚 1 行（行数不变，
  1942 行）。
- 门禁（`run_gates_fill.py` + `sweep_text_overflow_fill_ed.py`，日志
  `hidden_files/w50/scratch-es-fill-dec06/`）：`freeze.py diff` rc=0（对照 fill 后核心 SVG）；
  `p8.py extract` 150/150；`p8.py compare` **CLEAN**（missing=[]、
  keydiff=[137, 138]，翻译题注释按读者语重定向，预期差异）；`occlusion_audit.py`
  自检 OK、**0 flags**；`boxtitle_check.py` **0 DEFECT**；`spill_sweep.py` **0 SPILL**；
  栏头出框扫查（`sweep_text_overflow_fill_ed.py`）**0 flags**；print/web 文字层
  48911/48911 字节、逐页文字相同；P8 答案最小字号 10.125 pt
  （≥ SOP §1.1 下限 9.75 pt）；`.text.md` 47877 字节、1942 行。
- 新产物 SHA/尺寸见 §9（print `e78a37ca…`、web `3345a31c…`、
  text.md `e25542da…`）。SVG 哈希变化仅 P4（预期）。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；未动核心与其它版；
  freeze baseline 未重跑（属核心重渲染，超出同步范围；p8 compare 已对 fill 后
  实测核心 P8 做对照，extract 150/150）。
- 后续：修完不等于定稿——本版待重校（协调员另派），一整轮零问题方可定稿。

## 14. Villamarín→La Cartuja 同步（2026-12-06，核心 fix 对齐，A 组）

- 触发：es-de proofread-round3 问题 1（阻塞，核心层事实错误）——P4 J16 赛程表第 5 行
  「Betis – Racing (en el Villamarín)」球场注错；核心已修（`core-es/content34.py:155` →
  `Betis – Racing (en La Cartuja)`；贝蒂斯 2026-27 主场为卡图哈球场，Villamarín 自
  2025 年夏关闭改造、计划 2027-28 回归；Sportradar 逐场表 + 多源新鲜核实，见核心 KIT §7g
  与 `VILLAMARIN-FIX-LOG.md` §1）。其余球场注（La Cerámica、Riazor、Anoeta、Bernabéu）
  已核实无误，不动。
- 改动：`apply_sync_edits.py` 逐字照搬核心改动到本版 `content34.py:155`（1 处断言通过）。
  其余内容不动。
- 重渲染：08:10:29–08:11:18 UTC，合规锁（`es-villa-ed-2631-20261206T080828Z`，08:09:44 取锁、08:12:46 验 token 后释放；
  本版渲染前内存可用 1255MB）；`run.py` / `render.py` / 文本导出均 rc=0，
  0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150。文本导出用 `extract_text2_fill.py`
  （核心 `extract_text2_w50.py` 加标题参数）；与 Copa R2 版 diff 仅赛程表第 5 行 1 处
  （行数不变，1942 行）。
  注：首轮渲染中 en 版 export 一度 rc=2（脚本引用的 `extract_text2_fill.py` 文件名
  在 scratch 复制时被改名，run/render 已过）；已在锁内补齐文件、de/fr/it 三版 export
  均 rc=0，随后在锁外单独重跑 en export rc=0（仅读本版 SVG、写本版 .text.md），
  产物以最终磁盘实测 SHA 为准；另首轮渲染曾被运行时重启在 en run.py 中途杀死
  （孤儿锁为本任务自有锁、持有者已死，已移除后完整重跑），详见 `VILLAMARIN-FIX-LOG.md` §3b。
- 门禁（`run_gates_villa.py` + `sweep_text_overflow_villa_ed.py`，日志
  `hidden_files/w50/scratch-es-villamarin-fix/`）：`freeze.py diff` rc=0（对照修后核心 SVG；
  新增拉丁字符串 438 条为读者语讲解 + 答案注释，新增 CJK 14 条均为 U+3000
  表格分隔符）；`p8.py extract` 150/150；`p8.py compare` **CLEAN**（missing=[]、
  keydiff=[137, 138]，翻译题注释按读者语重定向，预期差异）；`occlusion_audit.py`
  自检 OK、**0 flags**；`boxtitle_check.py` **0 DEFECT**（32 titles, 274 body lines, 0 DEFECT, 0 OBSERVE, 1 marginal）；
  `spill_sweep.py` **0 SPILL**（29 boxes, 80 candidates, 0 SPILL）；栏头出框扫查
  （`sweep_text_overflow_villa_ed.py`）**0 flags**；print/web 文字层
  48907/48907 字节、逐页文字相同；P8 答案最小字号 10.125 pt
  （≥ SOP §1.1 下限 9.75 pt）；`.text.md` 47873 字节、1942 行。
- 改后核验（源码 + SVG + `.text.md` + print/web 文字层）：旧串 `en el Villamarín`
  0 命中；新串 `Betis – Racing (en La Cartuja)` 四处各 1 处；Q41 印 `41. B`；Q75 仍印
  `75. jugar`，`jugando` 0 命中；TO-FILL 21 处四处一致；P3 图注首行右缘 1346.4pt
  （≤ 栏右缘 1396.5pt）；BREVES LA RAE 行下缘 1708.9pt（＜ 框底 1717.5pt）；
  P4 注脚末行底缘 1242.4pt（＜ 练习区分隔线 1281pt）。fix2/fix4 同步项复核在位：
  `de Laura Alvea y` / `José F. Ortuño`、`El jueves 10, nuevo director. (Página 3)`、
  `no se presenta a la reelección`、`segunda votación entre Inés`、`la dirección se decide entre`
  四处各 1 处；7 处旧串 0 命中；Copa 填数句 `seis equipos de Primera caen` 与
  `Real Ávila (fuente: RFEF)` 四处各 1 处（回归在位）。
- 新产物 SHA/尺寸见 §9（print `0fb0022a…`、web `eb325142…`、
  text.md `e7971dae…`）。SVG 哈希变化仅 P4（预期）。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；未动核心与其它版；
  freeze baseline 未重跑（属核心重渲染，超出同步范围；p8 compare 已对修后
  实测核心 P8 做对照，extract 150/150）。
- 后续：修完不等于定稿——本版待重校（round4，协调员另派），一整轮零问题方可定稿。
