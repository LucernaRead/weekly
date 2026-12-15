FINAL — 2026-w52-nl-es 独立校对 round 4（全量，2026-12-15）

整轮零问题。round2 唯一问题（P6 VUURWERK 框两处 `)—` 缺空格）已修复为 `) —`，本轮全量重校未发现其他问题。

## 四 SHA 复算（与派单/KIT 一致）
- text `2026-w52-nl-es.text.md` 51,617 B `1451fdd7a2f4075650031fa3d9d9d4854dd97d12ac4d32d2aff5be7c79ba644e`
- print `Lucerna-VOL9.pdf` 845,942 B `b7abac856f2e852d08f670ddb8cbc6bfbadc35d4e4b5beaef34a688d85e7a688`
- web `Lucerna-VOL9.web.pdf` 506,307 B `c283ec26dfeeca4d3ff8288c5af6273ffc6770909cbd3bfe90e53e9bec3990a1`
- ABSTRACT `ABSTRACT.txt` 486 B `94cd5b06f8b35c04c6c8cb0ab7a1e707e8211a4ad7620f88ef782a4a4e2169ae`

## 校对范围与方法
- 先读 SOP 全文、weekly-git/AGENTS.md、brief-proofreader.md、本版 WEEKLY-KIT / SYNC-LOG / FIX-round3 / PROOFREAD-round2。
- P1–P8 全文逐行精读（.text.md 1,959 行）+ 8 张卡片整页目检：徽标不压图、盒右缘不溢出、无溢出/重叠/压页脚；P6 框两行均为 `) —` 且在框内。
- 西语讲解逐句对荷语原文与核心中文讲解：家具配对（SEMANARIO NEERLANDÉS、Texto en neerlandés / Explicaciones en español、Página n de 8、Nota —、— PÁGINA n —）、各页译注/桥句/题型指令、P7 诊所与金句释义、ABSTRACT。无误译、添事实、缩短丢限定；金句短串与核心中文释义同口径（如 F1 句省略号收尾）；时态/情态准确（完成时、过去时、gaan 将来、als 倒装注 110 `doneer je` / 111 `zing ik`；`a partir de las 16:00`、`desde los 12 años`、`en vigor desde el 1 de agosto`、`hasta el 3 de enero` 方向无误）；破折号两侧空格全版一致，`.text.md` 无 `)—`、无未空格破折号。人称一致：全版 tú（AHORA TÚ、¿Y TÚ?、Escribe/envíalas、busca tu número、Envía la tuya 及祈使式指令），Véase/Véanse 为标准交叉引用式。
- 150 题逐题复核题面/选项/答案键/P8 西语简析：编号 1–150 连续，note-set 与核心相等；137/138 西语键、139/140 西语题干与荷语键互译一致（sterretjes=bengalas、vuurpijlen=cohetes 全版一致）；150 写作 ✓ + 范文实测 92 词。算术复核：98−10=88、88+2=90、2000−19=1981、图表 Avond 8→6 (+2) / Black 6→5 (+1) / Roller Coaster 5→7 (−2)、speelronde 16 八场 26 球、08:48–16:29=7h41。
- 荷语冻结：源码 diff（content12/34/56/7/8.py）删除行全部含中文讲解（唯一例外 P8 分隔符 PAGINA→PÁGINA 家具）；bslib4 仅页脚/译注前缀家具，svglib 仅 `_D5_READER="latin"` + D2 trailing-space 修复，render.py 仅输出文件名。版内汉字 0。首行 VOL.9 与核心一致；assets 与 core-nl `diff -rq` 零差异。
- TO-FILL 9 处原样：T1×1、T2×2、T3×2、T4/T5/T6/T7×1，与核心同序同文（提取排序后 md5 一致），未填造。
- 日期星期 `TZ=Europe/Amsterdam date -d` 复核：7/14/21 Mon、12 Sat、13/20/27 Sun、15 Tue、18 Fri、19/26 Sat、23 Wed、24/31 Thu、25 Fri、28 Mon；2027-01-03 Sun、01-04 Mon、01-08 Fri、02-28 Sun——与正文/讲解/答案全一致。
- ABSTRACT：西语单行（1 个换行符结尾）、无 ASCII 双引号，含刊名/目标语/A2–B2/150 题与本期真实主题，事实与正文一致（24 日关、25 日零点开、Jolene 98→10、Groningen–Feyenoord 6–5 等）。
- KIT 实测抽验（scratch 副本跑 dump_reg.py，未在版目录跑构建）：TOTAL 150，编号连续；by page 10/18/18/18/18/18/12/38，levels A2 47 / B1 71 / B2 32，types Completar frases 64 / Opción única 45 / Texto con huecos 13 / Relacionar palabras 8 / Formar frases 8 / Verdadero o falso 7 / Traducción 4 / Escritura 1，范文 92 词——与 KIT 逐项一致。

## 机械门（自己重跑，tools/venv）
- freeze diff（core-nl/svg → 本版 svg）：rc=0；added CJK 总计 16，全部 U+3000（每页 2），无 Han 新增。
- p8 compare（total 150）：`CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[137, 138]`，核心与本版均 150 noted，note-set 相等。
- occlusion_audit：selftest OK，0 flags，NEW vs core 0。
- boxtitle_check：25 titles、232 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
- spill_sweep：26 boxes、67 candidates，0 SPILL、67 OBSERVE。
- pdftotext print vs web：各 52,715 B，`cmp` 逐字节一致，文字层存在。
- 两 PDF 均 8 页、1462.5×2025 pts；web pdffonts 为 Newsreader（Regular/Bold/Italic）/ UnifrakturMaguntia + Noto CJK SC 子集（仅 TO-FILL 括号/U+3000，无汉字文本）。

## Verdict
FINAL：整轮全量校对零问题。本轮只读，未改版内任何文件（仅写本报告；registry 在 /tmp scratch 副本复跑）。
