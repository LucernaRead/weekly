# 独立校对报告 — W49 es-ko（西语目标 × 韩语读者）

结论：**FAIL**（2 项真缺陷，余全过）。校对员独立全量一轮，不抽样；未改源文件、未推送。
对象：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-ko/`
依据：`weekly-direct/SOP.md` §8、本版 `WEEKLY-KIT.md`、核心 `weekly-git/production/2026-w49/core-es/WEEKLY-KIT.md`。

## 真缺陷（须修后整期重渲、从头再校一轮）

### F-01（P8 答案 135 简析成分分析错误）
印刷键：`135. El viernes empieza la jornada 15. — 주어 + 동사 + 목적어`
（主语 + 动词 + 宾语）。该句实际成分：`El viernes` 是时间状语，`empieza`
是不及物动词，`la jornada 15` 是主语，**无宾语**。简析把主语说成宾语、
漏掉时间状语，教错句法。此缺陷继承自核心版中文简析（主语+动词+宾语），
但在本版同样成立。键句本身正确，只须改简析，例如
`시간 표현 + 동사 + 주어`（时间 + 动词 + 主语）。

### F-02（P1 目录 Pág. 7 行标题与级别徽章相贴）
目录行 `Pág. 7 Tres niveles, tres herramientasA2→B2`：标题尾字与徽章
`A2→B2` 之间零间隙、视觉相贴（SVG：标题 x=1527.5、17pt，徽章 A2
x=1770.9，标题墨迹恰抵徽章起点；裁图目视确认）。其余 6 行标题与徽章均有
明显间隙。occlusion_audit 未标记（无重叠、仅相贴）。此版式继承自核心版，
但在本版同样成立。修法：该行标题再缩字号或徽章右移/标题截短，留出间隙。

## 观察项（非阻断，供协调员裁量）

- O-01 P3 框题 `EL TEATRO REAL, EN TRES DATOS` 尾部（DATOS）伸出米色框
  右缘约一词宽；核心版同一版式，文字完整可读、未出页边，occlusion 0。
- O-02 P4 练习 B 组选项 c/d 右缘与 C 栏 Q59 第二行 `del otoño.` 及 D 组
  标题线相贴（`...más tarde de` 与 `del otoño` 几乎连读）；核心版同一
  位置更挤（与中文说明重叠），本版韩语说明已避开，仅剩相贴，occlusion 0。
- O-03 P1 SVG 内嵌蛾标 `<title>Lucerna 三色蛾</title>` 含 3 个汉字，
  为不可见元数据；可见层（text.md / print / web）汉字均为 0。KIT
  「SVG 中文汉字为 0」的说法就可见文本成立，严格按文件字节则有此 3 字。
- O-04 答案 93/94 简析百分比用西语小数逗号（31,9% 等），核心中文简析用
  小数点；数字本身一致，属本地化写法，非缺陷。
- O-05 P4 译注 `la eliminatoria 토너먼트` 译法简化（实为淘汰赛轮次/对决），
  练习 54 的西语定义准确，不误导答题。

## 全量核查记录（通过项）

### 逐版精读（8/8）
- text.md 全 1,464 行逐行读完。西语正文/题干/选项/数字与核心冻结一致：
  `freeze.py diff` 逐版差分中，新增拉丁串全部为韩语接合处 run 切分碎片
  （括号/标点/尾空格差异），被删拉丁串除每版刊头西语副题与
  `LUCERNA SPANISH WEEKLY` 家具（已换韩语家具）外无正文删改。
- 韩语讲解层逐项核对：刊头徽章
  `본문은 스페인어　해설은 한국어 — 한국어 독자를 위한 판` 在位；
  页脚 8 版齐（`제 N 면 / 총 8 면`）；各版家具/练习说明/¿Y TÚ? 译文/
  日历注/数字框注韩语正确，数字换算无误（748,6M=7억 4,860만、
  172,4M=1억 7,240만、38M=3,800만、38.728.356≈3,873만 等）。
- 译注词全部真实出现在正文（P1 elecciones generales anticipadas /
  escrutinio general / mayoría absoluta / puente；P2 puente / festivo /
  pedir el día / Inmaculada；P3 ópera / premio / director artístico /
  belén / vela；P4 jornada / derbi / aplazado / eliminatoria /
  en abierto；P5 freestyler / dembow / hombro / examen / modo estudio）。
- 无中文残留：text.md / print / web 汉字 0（SVG 仅 O-03 元数据）；
  TO-FILL 0；VOL.6 9 处 + `VOL. 6` 1 处，VOL.7 仅下期预告/顺延披露 3 处。
- 目录页码 2–8 与各版标题、级别徽章逐字核对（Pág.7 相贴见 F-02，文字本身无误）。

### 150 题逐题复核
- 1–150 题干、选项、键、韩语简析逐题重推：键与核心一致（p8 compare
  CLEAN，keydiff 仅 137/138 合法韩语翻译键）。
- 137 `일요일은 투표하는 날이에요.`、138
  `월요일에 우리는 인터넷으로 책 한 권을 사요.` 韩语译文正确；
  139/140 题干韩语、键西语冻结无误（140 韩语「모든 의석이 제 몫을
  해야 해요」与键 `Cada escaño tiene que contar.` 语义对应）。
- 唯一简析错误为 135（F-01）。其余简析（含 43/44/45/133/134 成分说明、
  73/74 复数、93–95 民调数字）均正确。
- 范文实测 99 词；题量 150、编号连续。

### H-01 与金句
- P7 示例信标注 ejemplo/编辑部撰写；西语披露
  `sin cartas reales ni textos de la página 8 al cierre, publicamos este
  ejemplo; ambas promesas pasan al VOL.7.` 与韩语披露
  `편집부 안내: 마감까지 실제 편지도, 8면 우수 글 투고도 받지 못해…두 약속은
  VOL.7로 미룹니다` 双语在位，两项承诺（来信+第 8 版优秀作文）均覆盖，
  未编造获奖者；下期预告 VOL.7 含两项。
- 金句 8/8：每句在 text.md 恰出现 2 次（正文 1 + P7 1），逐字与核心
  KIT §3 一致，韩语译注与页码标注（Página 1/1/2/2/3/4/5/6）正确。

### 机械门禁（独立重跑，工具 weekly-direct/tools/，venv weekly-git/tools/venv）
- `occlusion_audit.py svg`：阳性对照自检 OK（6 类 planted 全触发），**0 flags**。
- `p8.py extract --total 150`：noted set = 150 of 150。
- `p8.py compare`（对核心 P8）：**CLEAN**，missing=[]、extra=0、
  uncertain=[]、keydiff=[137, 138]（翻译题韩语键，合法）。
- `freeze.py diff`（对核心 SVG）：见上，新增 CJK 全为 Hangul 讲解层，
  新增拉丁 69 串全为接合碎片。
- print/web 文字层：`pdftotext -layout` 两版各 107,653 字节，逐字节相同
  （cmp IDENTICAL），词级 diff 为 0（KIT 记 107,659 字节/7,909 词，
  与本次 pdftotext 口径略差，不影响一致性结论）。
- P8 最小字号：PyMuPDF 实测 print/web 均 10.125 pt（≥9.75 pt 下限），
  P8 spans 858。
- web PDF 701,038 字节（<7 MB）且带文字层；print/web 均 8 页、
  1462.5×2025 pt。
- `pdffonts` print/web：CJK 字体全为 Noto Sans/Serif CJK **KR**，
  SC 字体 0；其余 Newsreader / UnifrakturMaguntia。

### 渲染图目视（8/8）
cards/p1–p8 逐版看过：KR 字形正确、无豆腐块、无溢出压页脚；
P1 目录裁图确认 F-02；P3/P4 相贴见 O-01/O-02；P8 图注完整在答案线之上。

### 哈希实测（与 KIT §8 逐项一致）
- print `La-Lucerna-VOL6-es-ko.pdf`：3,834,481 字节，
  SHA-256 `e4b178c460f3111bdab662aae3116d6ab3821eabecea47d67da65dacf444d217`
- web `La-Lucerna-VOL6-es-ko-web.pdf`：701,038 字节，
  SHA-256 `ae38980305adb736c8d506f5c742e2b058ac366741d05ab8d16ac81b1671e726`
- text.md：47,418 字节 / 1,464 行，
  SHA-256 `b578f5ee92e53256b452ff072f3f89b61b4e7a411981d2ade652ee7c06028077`
- ABSTRACT.txt：462 字节，一行韩语，无 ASCII 双引号，
  SHA-256 `94fb7a60e169ae0b5bd19bf5f68cdd60b5f6efe870170f684df2e1c637eb2e4d`
- 8 个 SVG 字节数与 SHA-256 前 16 位与 KIT 一致（p1 4e44e2c816a9ba44、
  p2 66f23df823db8313、p3 065c84d9de3c93f1、p4 5f35d3697367af39、
  p5 2608bbccb9960065、p6 d26c1fad7e08f77e、p7 43f72c54e7120a54、
  p8 57dc79cb7ad6ba7f）；8 张 cards PNG 字节数与 KIT 一致。

## 结论
**FAIL**：F-01（答案 135 简析成分错误）、F-02（P1 目录 Pág.7 标题与徽章
相贴）两项真缺陷须修；其余全量核查通过。按 SOP §8，修复后整期重渲染并
从头再做一轮全量校对，零问题才定稿。
