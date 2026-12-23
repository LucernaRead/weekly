# WEEKLY-KIT — La Lucerna · VOL.6 · 西班牙语核心（W49）

刊期：2026-11-30（周一）至 2026-12-06（周日）。目标语：西班牙语（es）。读者语：中国大陆
（zh-cn）。构建者自查本（builder self-check），不是最终定稿——最终定稿由独立校对员复核。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Newsreader / Noto Serif）。刊名 La Lucerna。VOL.6（台账
  `production/volumes.json`：W48=5，W49=6）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
  `content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、`render.py`
  复用 W48 核心模板，页脚改为 VOL.6。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 47 / B1 75 / B2 28。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。范文 99 词（实测
  `len(MODELO.split()) == 99`）。
- 正文总字符：36,374（含空格）/ 30,525（不含空格），SVG 文本节点拼接实测（填数轮 2026-12-23）。
- P8 答案最小字号：10.12 pt（SOP §1.1 下限 9.75 pt；低于 11.25 pt 目标，按 §1.1 步骤 4
  放行并记录）。
- 输出：print PDF `La-Lucerna-VOL6.pdf`（CairoSVG 全量渲染，8 页）；web PDF
  `La-Lucerna-VOL6-web.pdf`（`tools/webpdf.py`，文字层 >0 字节）；文本导出
  `2026-w49-es-zh-cn.text.md`（SVG 生产源导出，44,757 字节，1,452 行）；`ABSTRACT.txt`（西班牙语读者版
  摘要，见 §9）。

## 2. 逐版内容

- P1 头版（A2）：「España votó el 29-N」。投票日事实（11-29 09:00–20:00 半岛、
  加那利 19:00 关门；38,728,356 选民＝境内 35,958,711＋海外 2,769,645；350 席、
  绝对多数 176；新议会 2026-12-23 成立）、提前大选起因（众议院否决两项住房法令，
  随后抗议与总罢工；Sánchez 2026-10-05 召集大选）、结果框（填数轮 2026-12-23
  填入：PP 9.203.551 票 / 132 席、投票率 79,52 %、无一党单独过 176、
  PP＋Vox＝184、加 UPN-PP 2 席为 186；席位为正式计票含海外票，得票与投票率
  为内政部临时计票 99,99 %，框内已标注口径与来源 JEC / Interior）。
  本周词：«el puente»。插图：编辑部线描投票箱（非照片，已标注）。
- P2 生活（A2）：本周日历 11-30–12-06（Cyber Monday 30 日；国王杯第 2 轮 1 日起；
  两场西甲补赛 2 日；第 15 轮＋正式计票 4 日起；宪法日 6 日）；马德里圣诞灯光
  （11-21 点亮，Cibeles 上空 500 架无人机，1400 万＋LED，至 1-06）；El Gordo
  （抽奖周二 2026-12-22 09:00，Teatro Real；每注 €20；205 个系列；奖金 €2,870M，
  ＋3.5%）。
- P3 文化（A2→B1）：Teatro Real 再夺 International Opera Awards 世界最佳歌剧院
  （周六 2026-11-21，维也纳；第二次，首次 2021-05-10；4 项提名；艺术总监
  Joan Matabosch；对手含里昂、ENO、汉堡、亚特兰大、萨格勒布；自 2013 年仅 3 家
  剧院两度获奖）＋将临期第二支蜡烛 12-06、12-08 摆 belén 传统、马德里 25＋个
  belén、Cibeles belén 出自 José Luis Mayo Lebrija。图片：1890 年 Teatro Real
  版画（见 §5）。
- P4 体育（B1）：西甲第 15 轮完整 10 场赛程表（周五 4 日 21:00 Alavés–Espanyol；
  周六 5 日 Racing–Dépor 14:00、Rayo–Levante 16:15、Villarreal–Real Sociedad 18:30、
  Barcelona–Celta 21:00；周日 6 日 Osasuna–Elche 14:00、Athletic–Real Madrid 16:15
  San Mamés、Getafe–Valencia 18:30、Atlético–Betis 21:00；周一 7 日 21:00
  Sevilla–Málaga 安达卢西亚德比，DAZN 免费播出）——填数轮已填赛果（见 §6：
  10 场全比分入表，44 球，Atlético–Betis 5-6、Sevilla–Málaga 6-1、
  Athletic–Real Madrid 1-1，来源 LaLiga）；
  国王杯第 2 轮赛制；欧冠第 6 轮前瞻：纸面只写周二 8 日 Barcelona–Man City
  21:00（P4 正文＋P6 时间线）；趋势池另有 Villarreal–Sabah、Betis–Como、
  Arsenal–Real Madrid、PSV–Atlético 4 场，未进正文（F-07a 更正，见 §8）。
- P5 青年（B1）：西班牙 TikTok——#gta6 七天 7.486 亿次观看、#illojuan、
  #universidad/#examen 考试季；«Dame Hombro»（Kevin Wai、Bulin 47、264,200 条视频，
  10 月马德里街头视频、录音室版 10-07）；Karol G «BbY WOW»（Judeline＋Rusowsky）；
  #larevuelta 1.724 亿次观看；购物标签 #ofertasparati 4.626 亿、
  #tiktokshopblackfriday 3.187 亿；黑五周末人均预算 €175。
- P6 深读（B2）：如何读 29-N 结果（D'Hondt 按省分配、3% 门槛、350/176、宪法第 99 条
  组阁）＋民调与结果的教训（40dB 11-22：PP 31.9% / PSOE 31.6%，差 0.3 个百分点；
  Data10 11-20：PP 32.5% / PSOE 26.5%，差 6 个百分点；CIS 11 月民调：el PSOE 领先
  约 10 个百分点，无席位预测；11-24–28 民调禁发期）——全部明确标注为民调。
  时间线 11-29 → 12-23；350 席图（176/174）与 1/4/24 天日历图（系统事实，复用 W48）。
  结果表填数轮填入：投票率 79,52 %；PP 9.203.551 / 132、PSOE 8.168.941 / 117、
  Vox 4.555.225 / 52、Frente Amplio 1.434.767 / 10；无绝对多数，
  PP＋Vox＝184（加 UPN-PP 为 186）。口径同 P1 结果框。
  练习只用制度事实与民调方法事实，绝不用结果数字。
- P7 精讲（A2→B2）：A2 现在完成时（he votado…）；B1 未完成过去时 vs 简单过去时；
  B2 cuando / es posible que / ojalá que 后虚拟式。常见错误：he＋原形、el puente 性别、
  日期格式、cuando＋虚拟式。本周生词：«el escrutinio general»。读者来信：示例信
  （Marta，在北京学西班牙语，标注 ejemplo、编辑部撰写）＋中西双语延期披露
  （H-01 修复 2026-12-23：披露同时覆盖来信与最佳 P8 作文两项，两项承诺顺延
  VOL.7，未编造获奖者）。下期预告（VOL.7）：29-N 正式结果、街头圣诞、读者来信、
  最佳 P8 作文、欧冠继续、El Gordo 临近。
- P8 测评＋答案（38 题）：A 补全编年 8、B 常识 8、C 阅读 4、D 造句 4、E 翻译 4、
  F 配对 4、G 对话 5、H 写作 1；答案按版面分页排列，每题一句中文简析；范文 99 词
  （首次投票、Cyber Monday 买书、第 15 轮、正式计票、宪法连休、第二支将临期蜡烛）。

## 3. 本周金句（P7，逐字摘自本期 P1–P6，程序核查每句正文 1 次＋P7 1 次）

1. «Estaban llamados a votar 38.728.356 electores: 35.958.711 residen en España y
   2.769.645 en el extranjero.»（P1）
2. «Las nuevas Cortes se constituyen el 23 de diciembre.»（P1）
3. «El lunes 30 de noviembre es el Cyber Monday: el lunes de las ofertas en internet,
   para cerrar la semana del Black Friday.»（P2）
4. «El domingo 6 es el Día de la Constitución: en 1978, los españoles votaron la
   Constitución que todavía nos rige.»（P2）
5. «Es la segunda vez: la primera fue el 10 de mayo de 2021.»（P3）
6. «La jornada 15 de Liga se juega del viernes 4 al lunes 7 de diciembre.»（P4）
7. «Diciembre es mes de exámenes y los estudiantes ya están en modo estudio.»（P5）
8. «Una encuesta no es un resultado.»（P6）

## 4. 趋势 / 事实来源

- 趋势池：`hidden_files/w49/trend-es.md`（全部选题与 W48 承诺核实、待补核清单、
  剔除项为准）。W48 承诺兑现：29-N 完整结果（填数轮 2026-12-23 已填，见 §6）、
  读者来信＋最佳 P8 作文（来信示例信＋双语披露覆盖两项，承诺顺延 VOL.7；
  P8 作文为范文）、圣诞临近（P2/P3）、联赛继续（P4，含第 15 轮赛果）。
- 建版日（2026-11-23）逐项核实：国王杯第 2 轮 2026-12-01–03、28 场单场淘汰、
  弱队主场；56 支球队（15 支西甲、18 支西乙、14 支 Primera RFEF、8 支 Segunda RFEF、
  1 支 Copa Federación 冠军 Sestao River）；皇马、巴萨、马竞、皇家社会因超级杯豁免至 32 强；已核对配对
  Sestao–Villarreal、Portugalete–Deportivo、Gimnástica Torrelavega–Alavés；
  Espanyol 是首轮唯一出局的西甲队（负于 Sestao River）。周三 2026-12-02 两场西甲
  补赛：Real Sociedad–Real Madrid、Barcelona–Atlético（开球时间未核实，未写）。
  周一 2026-12-07 为九个自治区＋梅利利亚假日（Andalucía、Aragón、Asturias、
  Cantabria、Castilla y León、Extremadura、Madrid、Murcia、La Rioja、Melilla），
  据 2025-10-17 BOE 决议（BOE-A-2025-21667，2025-10-28 公布）；12-08 Inmaculada
  为全国假日；12-05–08 四天连休（7 日为假日的地方）。
- 日期 / 星期全部用 `date`（Europe/Madrid）核实：11-29 周日、11-30 周一、12-01 周二、
  12-02 周三、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、
  12-08 周二、12-22 周二、12-23 周三。
- 民调数字只作民调引用：40dB（11-22）、Data10（11-20）、CIS（11 月民调），
  均标明机构与日期，绝不作结果使用。

## 5. 图片（只用明确 PD/CC0，逐张核许可）

| 版 | 图片 | 许可 / 署名 |
|---|---|---|
| P1 | 编辑部线描投票箱 `illus_voto` | 非照片，编辑部插图，已标注 |
| P3 | `assets/teatro_real1890.jpg`（960×710）——1890 年 Teatro Real 舞会版画 | PD（Commons 类别 PD-scan / PD-old-80-expired / CC-PD-Mark，License "pd"）；绘图 Narciso Méndez Bringa（卒于 1933），刻版 Bernardo Rico；刊于《La Ilustración Española y Americana》1890-06-08；署名取自 Commons API Artist 字段。下载注意：直接 `upload.wikimedia.org` 链接返回 Wikimedia Error HTML，须走 `commons.wikimedia.org/wiki/Special:FilePath/<文件名>?width=800`，并用 PIL 验文件后再入仓 |
| P7 | `book_hours.jpg` 中世纪祈祷书装饰首字母 | PD，复用 W47/W48 |
| P8 | `swan_pen.jpg` 天鹅钢笔照片 | PD，复用 W47/W48 |

- 复制进 `assets/` 但本期未用：`adviento_kepler.jpg`（Kepler 1903 将临期日历，PD）、
  `mercado_navidad1930.jpg`（Ritter 纽伦堡圣诞市场，PD）——不列为本期图片。
  `urna_small.jpg` 已从 W49 assets 删除。

## 6. 填数轮记录（2026-12-23，21 槽位全填，残留 0）

建版时（2026-11-23）留下的 21 个 TO-FILL 槽位（P1 结果框 7、P4 赛果 2、
P6 结果表 12）已于填数轮 2026-12-23 全部填完，并同批修复第三轮校对
H-01（P7 最佳 P8 作文顺延披露，西＋中双语＋VOL.7 预告补最佳作文一项，
未编造获奖者）与 H-02（P8 答案 73 键改为「exámenes — examen 的复数是
exámenes」，与 Q74 口径一致）。全文 TO-FILL 出现次数、读者面「结果待填／
赛果待填」标注均为 0（实测见 §7）。ABSTRACT.txt「2026 年 11 月 29 日
西班牙大选结果」措辞填数后属实，未改。

**29-N 大选（P1 结果框 7 槽＋P6 结果表 12 槽）**：席位取正式计票
（escrutinio general，2026-12-04–07，含海外 CERA 票；Junta Electoral
Central Acuerdo 567/2026；正式计票仅变动一席：A Coruña 末席 BNG→PSOE，
PSOE 116→117、BNG 3→2）；得票与投票率取内政部临时计票（99,99 %，
2026-11-30 03:12，不含 CERA；含 CERA 的官方得票汇总 BOE 截至
2026-12-13 尚未公布，纸面框内已标注两口径与来源「JEC / Interior」）。
填入数字：得票与席位胜者 PP（9.203.551 票 / 132 席）；PSOE
8.168.941 / 117；Vox 4.555.225 / 52；Frente Amplio 1.434.767 / 10；
投票率 79,52 %；绝对多数 176，无一党单独达到；PP＋Vox＝184，
加 UPN-PP 2 席为 186。全院席位核对：132＋117＋52＋11（ERC）＋10＋
7（EH Bildu）＋5（Junts）＋4（Adelante Andalucía）＋3（Compromís）＋
3（EAJ-PNV）＋2（BNG）＋2（CC）＋2（UPN-PP）＝350。与仓内已发布
W50 es-en 版同源数字逐项一致，无差异。独立核实来源（2026-12-23
检索）：observatoriodecongreso.com/resultados（注 JEC Acuerdo 567/2026
与内政部临时计票）、politicheck.es/29n-resultados、
datosclaros.es/resultados-29n-congreso-escanos-participacion、
democrata.es（CERA 后结果）、pactometro.es/29n/programas（全院席位表）。

**西甲第 15 轮赛果（P4 两槽）**：2026-12-04–07 十场全比分入赛程表：
Alavés 2-2 Espanyol、Racing 1-2 Deportivo、Rayo 2-1 Levante、
Villarreal 3-1 Real Sociedad、Barcelona 4-1 Celta、Osasuna 2-0 Elche、
Athletic 1-1 Real Madrid、Getafe 0-3 Valencia、Atlético 5-6 Betis、
Sevilla 6-1 Málaga；合计 44 球（逐场相加核对）。「LA JORNADA 15,
EN CIFRAS」框与赛程表注同步填入并标注来源 LaLiga。核实来源
（2026-12-23 检索）：laliga.com 官方赛程页（Sevilla–Málaga 6-1 等）与
laliga.com 官方视频页比分（Atlético 5-6 Betis、Barcelona 4-1 Celta、
Osasuna 2-0 Elche）、realmadrid.com 第 15 轮赛果表（十场）、
masquealdia.com 第 15 轮赛果表（注明来源 laliga.com 官方结果）、
futboltotal.futbol 第 15 轮综述（44 球）。

练习同步核对：涉及结果的题目逐题核过——P1/P6 题目只考制度与日期
（350/176、正式计票 4–7 日、29 日晚为临时结果），与真实数字无冲突，
答案键不变；P4 题目只考赛程日期与时态，键不变；唯一键改动为 H-02
的 Q73。填后整期重渲染并重跑全部门禁（见 §7），门禁日志存
`hidden_files/w49/scratch-es-fill/`。

## 7. 构建命令与门禁输出（填数轮重建，2026-12-23；此前各轮数字见 git 历史与 §8）

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w49/core-es
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
# text.md 从 SVG 生产源按阅读顺序导出（scratch-es-fill/extract_text.py），不从 PDF 倒抽
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/occlusion_audit.py svg --json <scratch>/occlusion.json
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/p8.py extract --p8 svg/p8-ejercicios.svg --total 150
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w49/core-es --core-svg production/2026-w49/core-es/svg --out <scratch>/freeze
```

- 渲染锁：`hidden_files/w49/render.lock.d/owner.txt` 原子创建＋读回 pid
  确认，只删自己的锁；渲染前可用内存实测 699–1,063 MB（≥500 MB 门槛；
  此前约 25 分钟可用内存低于 500 MB，按规矩等待，未抢跑）。
- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE（首轮填数 P1 曾溢出
  Q6 与下栏标题重叠，缩短 P1 结果框首行与「LA SEMANA EN CIFRAS」两条
  后消除）；TOTAL 150（A2 47 / B1 75 / B2 28；分版 10/18/18/18/18/18/12/38）；
  MODELO 99 词；ALL DONE。
- `render.py`：print PDF 3,337,364 字节；web PDF 781,499 字节
  （`tools/webpdf.py`，文字层 45,351 字节，<7 MB）。
- `freeze.py baseline`：8/8 SVGs byte-identical。终版 SVG 哈希：
  P1 ab4210f72c3bed47、P2 277dbc2d2c035905、P3 df4d728de7f5ec69、
  P4 a9ee06ab9c46cef4、P5 21bcbec69761db16、P6 afbd56b486a55f7f、
  P7 8d1bcdc48a30e16d、P8 fb76fde727399b0b（P1–P7 与 F-03 修复前一致，
  仅 P8 随 F-03 答案 135 简析变化，与改动范围相符）。
- `p8.py extract`：noted set = 150 of 150。
- `occlusion_audit.py`（weekly-direct/tools 版，venv 用 weekly-git/tools/venv）：
  自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags**。
- print/web 文字层：`pdftotext -layout` 两版均 104,948 字节、7,359 词，
  词级多重集 diff 双向均为 0。
- TO-FILL 残留：print / web / text.md 出现次数均为 0；「结果待填／
  赛果待填」均为 0。
- P8 答案最小字号 10.12 pt（PyMuPDF 实测，print/web 一致，817 spans；
  ≥9.75 pt 下限）。
- keycheck：RESPUESTAS 印刷键 150 个无缺无重，73 为「exámenes —
  examen 的复数是 exámenes」、74 为「vídeos — vídeo 的复数是 vídeos」
  （H-02 已修）；金句核查 8/8（每句 SVG 文本中恰出现 2 次：正文＋P7）。
- 8 版渲染图逐版目视（cards/*.png）：无溢出、无重叠、无豆腐块；
  P1 结果框、P4 赛果表、P6 结果表、P7 披露与预告、P8 答案 73 逐项看过。
  P6 结果框框题曾超出框宽，已缩短为「EL RESULTADO, EN CIFRAS」重渲复验。
- 原图嵌入分辨率（pdfimages -list）：P3 960×710 @217 ppi、P7 620×190
  @141 ppi、P8 800×789 @182 ppi；print 包 3.34 MB、web 包 0.78 MB，
  无超大包问题，未压图，母带留磁盘 assets/。
- 文本导出：44,757 字节，1,452 行（导出器按 SVG 绘制顺序＝阅读顺序，
  与旧导出器的栏间交错排序不同，行数口径随之变化；内容与渲染文本一致，
  词级核对见上）。
- 门禁日志：`hidden_files/w49/scratch-es-fill/`（run.log、render.log、
  extract.log、occlusion.log/json、occlusion-selftest.log、p8extract.log、
  gates.log、freeze.log、keycheck.log、print.txt、web.txt、sources.md）。

## 8. 自校记录（构建者自查，SOP §8）

- 全文通读：`2026-w49-es-zh-cn.text.md` 全 1,796 行逐版读过（旧数 1,854 行已按实测订正，填数轮）；150 题答案逐题
  重推（注册表 vs 印刷键 0 差异）；日期/星期逐项核对；跨版引用核对
  （P1→P2/P6、P4→P6、P2→P7 均指向正确版面）。
- 8 版 PNG 全量目检（非只看数字）：P1 顶栏、P3 版画、P4 赛程表、P6 图表、
  P7 金句与来信、P8 答案区均实际看过。
- 本轮修掉的问题（6 处，均已重建并复跑全部门禁）：
  1. P1 顶栏中央中文与右侧日期重叠（25.4 px）——中央文案删去「CADA SEMANA EN
     ESPAÑOL」，保留右侧年份。
  2. P8 天鹅钢笔图注与 RESPUESTAS 标题及答案键 114–116 重叠（17 标记）——图片高
     240→130，图注改写为两行「La pluma del escritor: escribe tú. El texto modelo
     tiene 99 palabras.」，图注块在答案线 1264 之前收尾。
  3. P8 C 组阅读短文日期错误：「el martes 1 vio el sorteo de la Copa del Rey」——
     抽签实际为 11-23，改为「el martes 1 siguió la segunda ronda de la Copa del Rey」。
  4. P6 民调段补 CIS 日期：「Y el CIS, en su encuesta de noviembre, decía…」。
  5. P5 译注尾部孤字「。」独占一行——删去译注末尾句号。
  6. P7 金句第 8 句「El Congreso tiene 350 diputados.」在正文出现 2 次（正文＋图表注）
     ——换为只出现 1 次的「Una encuesta no es un resultado.」，金句核查恢复 8/8。
- 禁词检查：源码中两项禁词 0 次（均已 grep 核实）。TO-FILL 槽位见 §6，grep 可查。
- 未入仓、未跑 insert.py / lint / git 操作；`production/volumes.json` 的 M 状态为
  协调员事前分配 VOL.6 所致，本构建未动。
- 独立校对第一轮（2026-11-23，`hidden_files/w49/proof-es.md`）修复记录（本轮，
  2026-11-23 13:02 重建；F-03 TO-FILL 17 处不在本轮范围，未动）：
  1. F-01 P6 民调补日期：正文改为「40dB, en su encuesta del 22 de noviembre…
     Data10, en su encuesta del 20 de noviembre…」；Q93/Q94 题干同步补日期
     （「Según 40dB (22 de noviembre)」「Según Data10 (20 de noviembre)」）。
     日期核实：trend-es.md §1.2（40dB 11-22 更新 PP 31.9/PSOE 31.6；
     Data10 11-20 PP 32.5/PSOE 26.5）与纸面数字一致；校对报告 §3 联网核实
     40dB 数字属实。`date`（Europe/Madrid）：11-20 周五、11-22 周日。
  2. F-02 P6 CIS 表述：正文「Sánchez iba por delante」→「el PSOE iba por delante」；
     Q95 选项 C「Sánchez」→「el PSOE」，答案 95 简析同步（注册表生成，P8 自动
     更新）；KIT §2 P6 同步改「el PSOE 领先约 10 个百分点」。
  3. F-04 P8 答案 80 简析：删去报外事实（录音室版 10 月 7 日），改为
     「《Dame Hombro》诞生于马德里街头，不是在录音室」——只用正文已有事实。
  4. F-05 P4「¿Y TÚ?」：改为「El domingo a las 16:15, ¿lo ves en San Mamés o en
     la tele de tu casa?」，中文译注同步改为「你在圣马梅斯现场看还是在家看电视？」。
  5. F-06 P3 图注「noche del 30」：四次检索（校对员三次＋修复者一次）均未能核实
     具体日期，按校对报告 fallback 删去「del 30」，改为「un baile de gala en
     1890」——只保留已核实表述（1890 年版画、Méndez Bringa 绘图）。
  6. F-07 KIT 更正：(a) §2 P4 欧冠前瞻按纸面改为只写 Barça–Man City 一场，其余
     4 场注明仅见于趋势池、未进正文；(b) §4 国王杯分组改为 15＋18＋14＋8＋1
     （Sestao River 为 Copa Federación 冠军单列，非 Segunda RFEF）。
  7. F-08 P1 目录 P7 条目：改为版面标题「Tres niveles, tres herramientas」；
     该标题 20pt 宽 282 px，超出徽章前可用空间（约 243 px），该行按 17pt 排
     （240 px），实测与「A2→B2」徽章无接触（occlusion 0 标记佐证，P1 目检确认）。
- 第二轮校对修复（G-01，2026-11-23 13:27 重建；F-03 TO-FILL 21 个槽位不在本轮
  范围，未动；ABSTRACT.txt 未动）：
  1. G-01 P3 边栏「EL TEATRO REAL, EN TRES DATOS」第三条：由「La segunda vela de
     Adviento se enciende el domingo 6 de diciembre.」换为正文已有的剧院事实
     「Desde 2013, solo tres teatros han ganado dos veces este premio.」
     （content34.py 边栏 facts 列表第三项；栏题未动）。修后边栏三条皆为 Teatro
     Real 事实：(1) 11 月 21 日维也纳获奖；(2) 第二次，首次 2021-05-10；
     (3) 自 2013 年仅三家剧院两度获奖。将临期蜡烛句仍保留在 P3 正文
     （「el Adviento empezó el domingo 29 y la segunda vela se enciende el
     domingo 6 de diciembre」），P3 练习 Q32/Q37/Q45 与 P8 答案 45 均以正文
     为据，不受影响；Q40 选项 A「en 2013」仍为干扰项（2013 年是该奖设立
     年，非首次获奖年），答案 B 不变。P3 渲染图目检：边栏无溢出、无重叠，
     与下方「¿Y TÚ?」框无接触（见 scratch-es-fix-r2/p3-r2.png）。
  2. KIT §6 TO-FILL 计数更正：槽位总数 21 个（P1 7、P4 2、P6 12），分布在
     17 行上；此前「17 处」为行数。§7 文本导出残留同步改为 21 个槽位。
- 修复后自校（构建者第二轮自查，SOP §8）：文本导出 1,796 行全文通读；150 题答案
  逐题重推（keycheck 0 差异）；8 版 PNG 逐版目检（P1 目录、P3 图注、P4 问句、
  P6 民调段与 Q93–95、P8 答案 80/93/94/95 逐项看过）；未发现新问题。定稿与否
  待独立校对第二轮复核，本构建不宣布定稿。

- 填数轮自校（2026-12-23，§6）：21 槽位全填＋H-01/H-02 同批修复；
  涉及结果的练习逐题核对（键除 Q73 外不变）；8 版 PNG 逐版目视；
  全部门禁重跑全绿（见 §7）。KIT §1 文本字节旧数（44,115）与 §8
  行数旧数（1,854）已按实测订正。未 fan-out、未 insert、未推送、
  未改其他目录。定稿与否待独立校对从头全量复核，本轮不宣布定稿。

- F-03 核心同步修复（2026-12-23，源自 es-nl 独立校对 F-03）：P8 答案 135
  简析由「主语 + 动词 + 宾语」改为「时间在前，动词第二」（content8.py:65；
  该句为时间状语 El viernes + 谓语 empieza + 主语 la jornada 15，无宾语；
  与答案 133 同体例，P7 语言栏未讲语序）。同一改动同步三处源文件
  （weekly-git core-es、weekly-direct core-es、weekly-direct
  2026-w49-es-zh-cn）；整期重渲染核心（渲染锁 + 内存门实测可用
  1,160/1,023 MB），门禁全绿：构建 0 溢出、TOTAL 150、occlusion 0 flags、
  p8 noted 150/150、print/web 文字层词多重集 diff 双向 0、P8 最小字
  10.12 pt（≥9.75）、8 版目视无溢出/重叠、text.md 重新导出 44,757 字节。
  新 print/web/text.md 已拷回 weekly-direct es-zh-cn edition 目录（text.md
  亦同步 weekly-direct core-es），三处 KIT 哈希实测一致（见 §9）；仅 P8 SVG
  哈希变化（fb76fde727399b0b），P1–P7 不变。门禁日志：
  `hidden_files/w49/scratch-es-f03-core/`。各 fan-out 版同题简析由各版修复轮
  处理，本轮未动 fan-out 目录；未 insert、未推送。

## 9. 最终文件

- `La-Lucerna-VOL6.pdf`（print）：3,337,364 字节，SHA-256 f8f3995d0cd63b12ef64fe415255e456222e26e045b6d88c0441c4f32c9df638
- `La-Lucerna-VOL6-web.pdf`（web）：781,499 字节，SHA-256 1fdb3664dde252e1cf112d8246b77fd109ea273be803ce9fe9f0f20bdca9bd38
- `2026-w49-es-zh-cn.text.md`：44,757 字节，SHA-256 d3780f864c862a10175d77731f4e3d4c4d741f0260ee7cda16a3a17f03c81523
- `ABSTRACT.txt`：344 字节，一行，西班牙语读者版摘要，无 ASCII 双引号；
  「大选结果」措辞填数后属实，未改。
- 8 张 `cards/*.png`（1950×2700）。
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w49/core-es/`；填数轮门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w49/scratch-es-fill/`。
