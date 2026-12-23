# W49 es-zh-tw 独立校对报告

- 对象：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-zh-tw/`（西语目标、繁體中文读者，VOL.6，8 版）
- 依据：`weekly-direct/SOP.md` §8、本版 `WEEKLY-KIT.md`、核心 `weekly-git/production/2026-w49/core-es/WEEKLY-KIT.md`
- 方式：只读 + 跑门禁，未改源文件、未推送。8 版可见文本逐版精读（text.md 全 1,454 行）、150 题逐题复核键与繁體简析、8 张渲染图逐版目视、机械门禁独立重跑。
- **结论：FAIL**（2 项真缺陷，见下；其余全过。修后须按 SOP §8 整期重渲染并从头再做一轮全量校对。）

## 真缺陷（findings）

### F-01（P8 答案 135 简析成分分析错误）
- 位置：P8 RESPUESTAS 第 135 题，现文：`135. El viernes empieza la jornada 15. — 主詞＋動詞＋受詞`
- 问题：`El viernes` 是时间状语，`la jornada 15` 是主语（与 empieza 性数一致），`empieza` 在此为不及物用法、无宾语/受詞。现简析把时间状语误作主詞、把主语误作受詞，教错成分分析。
- 对照：核心 zh-cn 版同题简析为「時間在前，動詞第二」（`core-es/2026-w49-es-zh-cn.text.md` 第 1434 行），本版 fan-out 改写时改错；同组 133/134 本版亦为「時間放前面，動詞排第二／時間放前面」，135 与之自相矛盾。
- 建议改法（供构建者）：`135. El viernes empieza la jornada 15. — 時間放前面，動詞排第二`（或「時間狀語＋動詞＋主詞」）。

### F-02（P1 目录 Pág.7 行标题与徽章相贴）
- 位置：P1「EN ESTA EDICIÓN 本期目錄」`Pág. 7 Tres niveles, tres herramientasA2→B2`
- 实测：渲染图上标题末字 `herramientas` 与徽章 `A2→B2` 几乎相贴；PDF 文字框量测标题右缘 x=1327.63 pt、徽章左缘 x=1328.18 pt，间隙仅 0.55 pt；其余 6 行标题与徽章间均有明显空白。text.md 该行亦无分隔（`Pág. 7Tres niveles, tres herramientasA2→B2`，其余行有全形空格分隔）。
- 说明：occlusion_audit 0 flags（未重叠），属排版间隙缺陷而非遮挡；核心版同行亦如此（继承），但本版出厂仍须修（缩标题字号或左移/给徽章留间隙）。

## 观察项（非缺陷，不阻定稿）

- O-01：OpenCC s2t 扫描 text.md 仅 2 处差异，均为「布」（布置聖誕樹、公布的數據），系台灣正字，非简体残留；ABSTRACT 0 差异。
- O-02：P5 译注末尾无句号（`el modo estudio 備考模式`），核心版为避孤字删去句号，本版沿用，可读。
- O-03：配对题答案简析选项字母与释义相连（如 `25. c — puente＝連假c`，52–55、141–144 同式），继承核心排式，可辨认。
- O-04：本版 KIT §5 称源碼无 CJK 字面量 973 = 973；我以 AST 计 content*.py 无 CJK 字面量为 972 = 972（与核心逐项全等、双向差集皆空）。计数口径小差，不影响「西语冻结」结论。

## 逐项核查结果（通过项）

### 西语正文与核心一致性
- content*.py 无 CJK 字面量多重集与核心逐项全等（972 = 972，core-only / tw-only 均空）；SVG 非 CJK 文本节点差异仅为全形符号（＝／＋）与分段口径，无西语词句增删改。拼写、重音、性数、变位、标点随核心冻结，未见截断句/重复词。
- 日期/星期实测（Europe/Madrid `date`）：11-29 周日、11-30 周一、12-01 周二、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-22 周二、12-23 周三，与纸面全符。
- 数字复算：选民 35.958.711 + 2.769.645 = 38.728.356；PP 132 + Vox 52 = 184，加 UPN-PP 2 = 186；P4 十场比分合计 44 球；350/176、79,52 %、9.203.551 等与 P1/P6 两处口径一致（席位正式计票含 CERA、得票/投票率 Interior 临时 99,99 %，来源 JEC / Interior 已标注）。

### 繁體讲解层
- 全文通读：台灣用語原生（網路星期一、影片、電玩、國王盃、歐冠、將臨期、單字、虛擬式、身分證件、巴塞隆納、畢爾包、聖馬梅斯、多明尼加等），无简体残留（见 O-01），非简繁转换痕迹。
- 译注词真实出现在正文：P1（elecciones generales anticipadas / escrutinio general / mayoría absoluta / puente）、P2（puente / festivo / pedir el día / Inmaculada）、P3（ópera / premio / director artístico / belén / vela）、P4（jornada / derbi / aplazado / eliminatoria / en abierto）、P5（freestyler / dembow / hombro / examen / modo estudio）、P7 本週生字 el escrutinio general，逐词在同版正文核到。

### 150 题逐题复核
- 编号 1–150 连续无缺无重；分版 10/18/18/18/18/18/12/38 与 KIT 一致；范例文章实测 99 词。
- 键与核心：`p8.py compare` CLEAN，keydiff 仅 [137, 138]（西译中翻译题，答案本为读者语）；text.md 答案区逐键比对核心，其余键逐字一致。137「星期日是投票日。」、138「星期一，我們在網路上買一本書。」繁體译文正确；139/140 中译西键正确。
- 每题繁體简析逐条读过：除 F-01（135）外，成分/时态/事实说明均正确（如 43 主詞＋動詞＋受詞＋地點、45 主詞＋動詞＋時間、73 exámenes、93/94 民调差 0,3/6 个百分点、95 CIS el PSOE 领先）。

### H-01 双语披露
- P7 CARTAS DE LOS LECTORES：西语 `Nota de la redacción: sin cartas reales ni textos de la página 8 al cierre, publicamos este ejemplo; ambas promesas pasan al VOL.7.` 与繁體「編輯部說明：截稿前沒有收到讀者真實來信，也沒有第8版作文投稿，本期先刊登這封示範信；兩項承諾都延到VOL.7，歡迎來信！」双语在位，覆盖来信 + 最佳 P8 作文两项，顺延 VOL.7；Marta 信标注 ejemplo / escrito por la redacción，未编造获奖者；下期预告 VOL.7 含 tus cartas y los mejores textos de la página 8。

### 目录/页码/徽章/金句
- P1 目录 Pág.2–8 标题与各版版面标题逐字一致，徽章 A2 / A2→B1 / B1 / B1 / B2 / A2→B2 / todos 与各版级别一致（Pág.7 间隙问题见 F-02）。
- 页脚第1–8版／共8版齐全，VOL.6 一致，VOL.5 出现 0 次；跨版引用（P1→P2/P6、P2→P6/P7、P4→P6）指向正确。
- 本週金句 8 句与 KIT §3 逐字一致，每句在 text.md 恰出现 2 次（正文 + P7），Página 标注 1/1/2/2/3/4/5/6 正确，繁體译文无误。

### 机械门禁（独立重跑，工具 `/home/hatch/workspace/weekly-direct/tools/`，venv `weekly-git/tools/venv`）
- `occlusion_audit.py svg`：自检 OK（6 类 planted 全触发、clean controls 静默），**0 flags**。
- `p8.py extract --total 150`：noted set = 150 of 150。`p8.py compare`（核心 vs 本版）：CLEAN，missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]。
- print/web 文字层：`pdftotext -layout` 两版均 104,982 字节，`cmp` 逐字节一致；web PDF 905,554 字节 < 7 MB 且带文字层。
- P8 最小字号：PyMuPDF 实测 print/web 均 10.125 pt（825 spans，≥ 9.75 pt 下限）。
- `pdffonts`：print 与 web 均 CJK TC 24 项、CJK SC 0 项。
- TO-FILL：SVG 8 版与 text.md 均 0；纸色 #fbfaf6 8 版齐，#f7f1e2 0 次；两 PDF 均 8 页。

### 8 版渲染图目视
- cards/p1–p8 逐版看过：TC 字形正确（週/讀/講/繁體等），无豆腐块、无溢出、无重叠、无压页脚；P1 投票箱插图及标注、P3 Teatro Real 1890 版画及 PD 署名、P7 祈祷书首字母、P8 天鹅钢笔图及图注（在 RESPUESTAS 线前收尾）均正常。唯一版面问题为 F-02。

### 哈希实测（与 KIT §7 一致）
- print `La-Lucerna-VOL6-es-zh-tw.pdf`：3,410,431 字节，SHA-256 `6b526edce7bbfe8d1139f1c2988deae51ed9a1dd8889788ea1cecd01ad0890f0`
- web `La-Lucerna-VOL6-es-zh-tw-web.pdf`：905,554 字节，SHA-256 `d1aba28c8de0119a27fdbe5b4767b69d7d2e75e3726c4b8ad5956c1ff5ff440e`
- `2026-w49-es-zh-tw.text.md`：45,153 字节，1,454 行，SHA-256 `b70882d383f3959ea0569bec15b992c95f8c10a7cb09a2ace1da05f671093aa0`
- `ABSTRACT.txt`：405 字节，一行，SHA-256 `42fba29f2898a54f3c22fd79fd7f1bf49bb48f155e6c680df47f571ee45665ff`（繁體摘要，无 ASCII 双引号，含 VOL.6/150 题/A2–B2）
- 8 个 SVG SHA-256 前 16 位与 KIT 一致（P1 215d3e97d36bc1f4、P2 574e6cec289731d2、P3 275d4fc710326b10、P4 5c8d97af2ec8aeb3、P5 5838465e8d370088、P6 d61d8301e774fc69、P7 c4950b04dd764f3a、P8 754f4d73c1f28033）。
