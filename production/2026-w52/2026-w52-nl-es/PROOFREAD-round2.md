NOT FINAL — 2026-w52-nl-es 独立校对 round 2（全量，2026-12-14）

## 问题清单（1 条，2 处）

1. **P6「VUURWERK: WAT MAG NOG?」框，西语括号注释后破折号前缺空格**
   - 位置：P6 右栏框内第 1、2 条；源码 `content56.py:176-177`；`.text.md` 第 1263–1266 行；卡片 `cards/p6-verdieping.png` 目检确认。
   - 原文：`F1: sterretjes en knalerwten (bengalas, petardos)— mag wel, vanaf 12 jaar.`
   - 原文：`F2, F3, F4: pijlen en cakes (cohetes y baterías)— verboden voor consumenten.`
   - 问题：西语半角括号注释与后续荷语之间 `)—` 无空格，与全版其余破折号用法（`Nota —`、`RESPUESTAS — ordenadas` 等均为两侧空格）不一致；属构建者 round 1 fix4 修「括号前空格」时漏掉的同类「括号后空格」。全版 `.text.md` 检索 `)—` 仅此 2 处。
   - 修正建议：改为 `(bengalas, petardos) — mag wel, …` 与 `(cohetes y baterías) — verboden …`，重渲染后复跑 occlusion/boxtitle 并目检 P6 框（加空格后注意换行是否仍在框内），再做一整轮全量校对。

除上条外，本轮全量未发现其他问题。

## 校对范围与方法
- 先读 SOP 全文（`/home/hatch/workspace/weekly-direct/SOP.md`）与 brief（`hidden_files/w52/brief-proofreader.md`）、本版 WEEKLY-KIT / SYNC-LOG / proofread-round1。
- P1–P8 全文逐行精读（`.text.md` 1959 行 + 8 张卡片整页目检，P1/P6 另裁图放大）；150 题题面、选项、答案键与 150 条西语简析逐题复核（编号 1–150 连续，150 为写作 ✓ + 范文实测 92 词）；算术复核（Jolene 98−10=88、88+2=90、2000−19=1981、 speelronde 16 八场 26 球、08:48–16:29=7h41）。
- 西语讲解层对照核心中文讲解与荷语原文逐项核：家具/刊头配对（SEMANARIO NEERLANDÉS、Texto en neerlandés / Explicaciones en español、Página n de 8、Nota —、— PÁGINA n —）、各页译注、桥句、题型/指令、P7 诊所与金句西语释义、ABSTRACT。重点盯同类缺陷均无误：讲解未误译荷语例子、与纠错一致（110 `doneer je`、111 `zing ik` 注中明示倒装形；56 `finales = plural de finale`；42 `hebben meegezongen` 原样）；截止/起始语义准确（12/24 `hasta el 3 de enero`、64 `dura hasta el 3 de enero`、66 `acceso a partir de las 16:00`、90 `desde los 12 años`、88/128 `en vigor desde el 1 de agosto`）；首次/顺序无误（29/121 完整榜单 14 日 vs top 10 7 日、32/116 98→10）；同串映射未误译答案键/事实框（137/138 西语键、139/140 西语题干与荷语键一致，sterretjes=bengalas、vuurpijlen=cohetes 全版一致）；情态/口径强弱与核心一致（89/127 `Solo siguen permitidos los F1`、140 mogen/verboden）。
- 日期星期用 `TZ=Europe/Amsterdam date -d` 复核：7/14/21 Mon、12 Sat、13/20/27 Sun、15 Tue、18 Fri、19/26 Sat、23 Wed、24/31 Thu、25 Fri、28 Mon；2027-01-03 Sun、01-04 Mon、01-08 Fri、02-28 Sun——与正文/讲解/答案全一致。
- 冻结荷语：源码 diff（content12/34/56/7/8.py）删除行全部含中文讲解（唯一例外 P8 分隔符 `PAGINA→PÁGINA` 家具）；bslib4 仅页脚/译注前缀家具，svglib 仅 `_D5_READER="latin"` + D2 trailing-space 修复，render.py 仅输出文件名。版内无汉字（Han 计数 0），仅 TO-FILL 全角括号与 U+3000 家具分隔。

## 机械门（自己重跑，tools/venv）
- freeze diff（core-nl/svg → 本版 svg）：rc=0；added CJK 总计 16，全部 U+3000（每页 2），无 Han 新增。
- p8 compare（total 150）：`CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[137, 138]`，核心与本版均 150 noted，note-set 相等。
- occlusion_audit：selftest OK，0 flags。
- boxtitle_check：25 titles、232 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
- pdftotext print vs web：各 52,713 B，`cmp` 逐字节一致，文字层存在。
- 两 PDF 均 8 页、1462.5×2025 pts；web pdffonts 为 Newsreader/UnifrakturMaguntia + Noto CJK SC 子集（仅 TO-FILL 括号/U+3000，无汉字文本），无 CJK↔Latin 接合墨水重叠/负间隙（卡片目检 + occlusion TEXTX 零标记）。
- TO-FILL 9 处原样：T1（P1）、T2×2（P1/P6）、T3×2（P2/P7）、T4（P3）、T5/T6/T7（P4），与核心同序同文，未填造。
- ABSTRACT：西语单行（1 个换行符结尾）、无 ASCII 双引号，含刊名/目标语/A2–B2/150 题与本期真实主题。

## 四 SHA 复算（与派单/KIT 一致）
本版：
- text `2026-w52-nl-es.text.md` 51,615 B `1fbdf460908a1339f1e4fd80536b418839f1151e59434f91766327e4191bef8a`
- print `Lucerna-VOL9.pdf` 845,939 B `0352d0ef3dd829a8afc15f0082763454209b4716abd2abab76034052309155c4`
- web `Lucerna-VOL9.web.pdf` 506,310 B `be76de9264b330a3fd5790c956fb48dcdb1c5c4d2ef2d86818458d240f3342a8`
- ABSTRACT `ABSTRACT.txt` 486 B `94cd5b06f8b35c04c6c8cb0ab7a1e707e8211a4ad7620f88ef782a4a4e2169ae`

核心 core-nl（复核一致）：
- text 49,537 B `0d6a19436e56e4ec1042705b0ae423cb1ae6df8e2c8864d61865f72c108c0e40`
- print 2,245,521 B `bcfa72d20dd3d09723cecc3f84f6c3c2f420d36112d1c714bba4b4f0bd31ccbe`
- web 833,579 B `fcbff0771a7318386887cf22a387ffd8977b57659f56061439651f5b42c8a507`
- ABSTRACT 506 B `93bce39772fb265a945aa330058d9385d1b5e5ea5c17c452d844e8fbaca93176`

## Verdict
NOT FINAL：仅问题 1（P6 两处 `)—` 缺空格）。修正并重渲染后须再做一整轮全量零问题校对方可 FINAL。本轮只读，未改任何文件（仅写本报告）。
