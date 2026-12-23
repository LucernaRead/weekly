# 独立校对报告（第五轮）— W49 es-zh-cn（西语目标、简体中文读者，核心版，答案 135 修复后）

- 对象：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-zh-cn/`
- 方法：SOP §8.4 全量独立校对（不抽样）：text.md 全文逐版通读（西语正文 + 中文讲解层）+ 150 题逐题核键与简析 + print PDF 100 dpi 渲染 8 版逐版目视（版目录无 `cards/*.png`，以 print PDF 渲染 p-1..p-8.png 代之，scratch 在 `hidden_files/w49/scratch-es-zh-cn-r5/`）+ 门禁只读复核 + 哈希实测。未改版目录任何文件，未 insert、未推送。

## 最终结论：PASS（零缺陷）

**150 题全核、8 版全看**，答案 135 修复正确落版，门禁全绿，哈希与派单一致。

## §1 哈希实测（与派单逐项一致，非 BLOCKED）

- print `La-Lucerna-VOL6.pdf`：3,337,364 B，sha256 `f8f3995d0cd63b12ef64fe415255e456222e26e045b6d88c0441c4f32c9df638`
- web `La-Lucerna-VOL6-web.pdf`：781,499 B，sha256 `1fdb3664dde252e1cf112d8246b77fd109ea273be803ce9fe9f0f20bdca9bd38`
- text.md：44,757 B，sha256 `d3780f864c862a10175d77731f4e3d4c4d741f0260ee7cda16a3a17f03c81523`
- 两 PDF 均 8 页、1462.5×2025 pt。

## §2 答案 135 修复确认

- `content8.py:65` 现为 `"时间在前，动词第二"`；text.md 答案行「135. El viernes empieza la jornada 15. — 时间在前，动词第二」；P8 答案区（右栏）目视确认新简析完整可读、无溢出。成分分析正确：el viernes 时间状语在前、empieza 动词第二、la jornada 15 主语后置。
- 体例一致性：133「El domingo votamos en España. — 时间在前，动词第二」与 135 完全同式；134「El lunes compramos por internet. — 时间在前」简析较短但陈述无误（动词 compramos 亦居第二），属详略差、非错误，不判缺陷（与 r4 口径一致）。

## §3 8 版目视（p-1..p-8.png 逐版看过）

无溢出裁切、无重叠、无压页脚、无豆腐块、无徽章贴碰致不可读。重点项：P1 masthead 配对可见（「西班牙语周报 VOL.6」+「每周一期 读西班牙人正在读的西班牙语」+ EL 29-N / LA CONSTITUCIÓN / LA LIGA）、结果框与目录完整；P4 十场赛果表十行齐、表注完整；P6 结果框与两图表（176/174、1/4/24 天）完整；P7 三级语法框、常见错误框、来信框与 VOL.7 预告完整；P8 练习区 A–H 与答案区 1–150 分页排列完整，135 新简析见 §2。页脚「第 N 版／共 8 版」8 版齐。

## §4 正文通读（西语 + 中文讲解层，全量）

- 西语：拼写/重音/性数/变位/标点逐版查过，无错误。目录 7 条（P2–P8）与各版标题、级别一致（P2 A2、P3 A2→B1、P4/P5 B1、P6 B2、P7 A2→B2、P8 todos）；跨版引用指向正确。
- 中文讲解层：全中文（西语仅为被注词/例句），无错字、无他语残留；译注词均真实出现在正文。
- 日期/星期（Europe/Madrid `date` 实测）：11-21 周六、11-23 周一、11-29 周日、11-30 周一、12-01 周二、12-02 周三、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-22 周二、12-23 周三，与纸面全部一致。
- H-01 双语披露在位：P7 西文「sin cartas reales ni textos de la página 8 al cierre, publicamos este ejemplo; ambas promesas pasan al VOL.7」+ 中文「截稿时未收到真实来信，也未收到第8版优秀作文投稿，本期登载示例信，两项承诺顺延至VOL.7」，示例信标注 ejemplo/编辑部撰写，未编造获奖者。
- ABSTRACT.txt 中文（「La Lucerna 西班牙语周报 VOL.6：2026 年 11 月 29 日西班牙大选结果……」），与本期内容相符。
- TO-FILL 0：text.md 及源码（.py/.md/.txt，WEEKLY-KIT 除外）TO-FILL/「结果待填」/「赛果待填」出现次数均为 0。

## §5 数字/事实内部一致

- 29-N：选民 35.958.711+2.769.645＝38.728.356 ✓；350 席、绝对多数 176、余 174 ✓；PP 132 / PSOE 117 / Vox 52 / Frente Amplio 10、得票 9.203.551 / 8.168.941 / 4.555.225 / 1.434.767、投票率 79,52 %，P1 结果框与 P6 结果框两处一致，均标注席位为正式计票（4–7 dic.，含 CERA）、得票与投票率为内政部临时计票（99,99 %）、来源 JEC / Interior；PP+Vox＝184、+UPN-PP＝186 验算无误；民调差 31,9−31,6＝0,3、32,5−26,5＝6 点无误；11-29 至 12-23 共 24 天、正式计票 4 天无误。
- La Liga MD15：十场比分 P4 表、数字框、表注三处一致（Alavés 2-2 Espanyol、Racing 1-2 Deportivo、Rayo 2-1 Levante、Villarreal 3-1 Real Sociedad、Barcelona 4-1 Celta、Osasuna 2-0 Elche、Athletic 1-1 Real Madrid、Getafe 0-3 Valencia、Atlético 5-6 Betis、Sevilla 6-1 Málaga），合计 44 球（4+3+3+4+5+2+2+3+11+7）验算无误，标注来源 LaLiga。

## §6 150 题逐题复核（全部重推，无错误）

- P1（1–10）：29、20:00、7、23、350、176、C、B、A、B ✓
- P2（11–28）：30、1、6、4、diciembre、voy a hacer、jugará、empezará、encenderemos、comprarás、B、A、C、B、c、a、b、d ✓
- P3（29–46）：Verdadero、Falso、Verdadero、Falso、Verdadero、premio、teatro、ópera、vela、belén、B、B、C、B、造句 3 句、Todos preguntan cuándo se enciende la vela. ✓（43 主语+动词+宾语+地点、44 地点在前动词第二、45 主语+动词+时间，成分分析均正确）
- P4（47–64）：A、B、C、B、A、b、a、d、c、más importante、muchísimos、peor、mejor、ha jugado、ha ganado、ha empezado、ha eliminado、ha cerrado ✓
- P5（65–82）：A、C、B、C、B、hombro、acera、sonido、exámenes、vídeos、rapeando、estudiando、creciendo、viendo、Verdadero、Falso、Verdadero、Falso ✓
- P6（83–100）：B、A、C、B、C、B、B、A、C、A、B、B、A、C、B、escrutinio、escaños、mayoría、pacto ✓
- P7（101–112）：He votado、has visto、hemos comprado、B、voté、votaba、compré、B、sepa、sea、haya、B ✓
- P8（113–150）：A、B、A、B、A、B、A、A、A、A、A、B、A、C、B、C、B、C、A、B、A、B、造句 4 句（133/134/135/136 见 §2）、翻译 4 句、配对 b/c/d/a、对话 A×5、写作 ✓；范文实测重数 99 词（80–100 带内）；题量分版 10/18/18/18/18/18/12/38＝150，编号 1–150 无缺重，每题一句中文简析。

## §7 门禁复核（只读，weekly-direct/tools）

- `occlusion_audit.py svg --json`：阳性对照自检 OK，**0 flags**（flag_count=0）。
- `p8.py extract --p8 svg/p8-ejercicios.svg --total 150`：noted set = **150 of 150**。
- pdftotext print/web：两版均 104,948 字节、6,477 词，`cmp` 逐字节一致，词多重集 diff 双向 **0**。
- P8 最小字号：PyMuPDF 实测 print/web 均 **10.125 pt**（817 spans），≥ 9.75 pt 下限。

## §8 观察项（非缺陷，不拦定稿）

1. P3 边栏题「EL TEATRO REAL, EN TRES DATOS」右端伸出浅色框底约一字宽，未裁切、未与他物重叠（occlusion 0 标记；r4 已记）。
2. P1 目录 P7 行标题与「A2→B2」徽章紧贴无间隙，可读（r4 已记）。
3. 答案 134 简析「时间在前」较 133/135 简略，陈述无误（见 §2）。
4. P7 VOL.7 预告首项「El resultado oficial del 29-N」本期已刊，属预告冗余（r4 已记）。

**结论重申：PASS，零缺陷。150 题全核、8 版全看，答案 135 修复正确，可定稿（insert/推送由协调员另行安排，本轮未做）。**
