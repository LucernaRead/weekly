# WEEKLY-KIT — La Lucerna · VOL.6 · 西班牙语 × 韩国语读者版（W49 es-ko）

刊期：2026-11-30（周一）至 2026-12-06（周日）。目标语：西班牙语（es）。读者语：
韩国语（ko）。fan-out 构建者自查本（builder self-check），不是最终定稿——最终
定稿由独立校对员复核。核心：`weekly-git/production/2026-w49/core-es/`
（zh-cn 读者版，填数轮 2026-12-23 后独立校对第四轮 PASS，见
`hidden_files/w49/proof-es-r4.md`）。本版整目录复制核心后只重写讲解层，
西语正文/题干/选项/数字/答案键冻结。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Newsreader / Noto Serif）。刊名 La Lucerna。VOL.6。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
  `content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、
  `render.py` 沿核心模板，讲解层与家具改为韩语。
- 字体（分层，绝不默认 SC）：西语 Newsreader；讲解层韩语 Noto Sans CJK KR、
  韩语衬线处 Noto Serif CJK KR（`svglib.py` 的 `_kr_index` 按 TTC 内 KR 面选字形，
  `_FAMILY` 为 KR，`_D5_READER="cjk"`）；Hangul 按 eojeol 折行（不拆词），
  并移植 W53 es-ko 的 D2/D2d 接合修复（拉丁词与韩语助词无空格相接时防墨迹重叠）。
  SVG 文本字体族实测：Newsreader 2754 run、Noto Sans CJK KR 752、
  Noto Serif CJK KR 623、UnifrakturMaguntia 1；无 SC、无豆腐块。
- 刊头徽章：`본문은 스페인어　해설은 한국어 — 한국어 독자를 위한 판`；
  页脚：`La Lucerna　스페인어 주간지 VOL.6　텍스트는 스페인어　해설은 한국어`
  + `제 N 면 / 총 8 면`（全角空格分隔家具）。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 47 / B1 75 /
  B2 28。按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。
  范文 99 词（实测 `MODELO words: 99`）。
- P8 答案最小字号：10.12 pt（print/web 一致，PyMuPDF 实测 850 spans；
  SOP §1.1 下限 9.75 pt）。
- 输出：print PDF `La-Lucerna-VOL6-es-ko.pdf`（CairoSVG 全量渲染，8 页，
  1462.5×2025 pt）；web PDF `La-Lucerna-VOL6-es-ko-web.pdf`
  （`weekly-direct/tools/webpdf.py`，文字层 47,720 字节，<7 MB）；
  文本导出 `2026-w49-es-ko.text.md`（SVG 生产源按阅读顺序导出，47,425 字节，
  1,464 行）；`ABSTRACT.txt`（一行韩语，462 字节，无 ASCII 双引号）。

## 2. 逐版内容（西语核心冻结，讲解层韩语原生重写）

内容与核心 KIT §2 逐版相同，此处只记本版讲解层处理：

- P1 头版（A2）：「España votó el 29-N」；结果框（PP 9.203.551 票 / 132 席、
  投票率 79,52 %、PP＋Vox＝184、加 UPN-PP 为 186，口径与来源 JEC / Interior
  标注不变）；本周词 «el puente» 韩语译注；五大看点/目录/快讯/闪电问答韩语家具。
- P2 生活（A2）：本周日历（Cyber Monday 30 日至宪法日 6 日）韩语注；
  马德里圣诞灯光、El Gordo（12-22 抽奖）正文冻结；¿Y TÚ? 韩语译文。
- P3 文化（A2→B1）：Teatro Real 再夺世界最佳歌剧院（11-21 维也纳，第二次）；
  将临期第二支蜡烛 12-06、belén 传统；1890 年版画图注西语冻结。
- P4 体育（B1）：西甲第 15 轮十场赛程与赛果表（44 球，来源 LaLiga）冻结；
  表题韩语注；国王杯第 2 轮、欧冠 Barça–Man City 前瞻冻结。
- P5 青年（B1）：TikTok #gta6（7.486 亿次）、«Dame Hombro»（264,200 条）、
  Karol G «BbY WOW»、考试季；数字框韩语注按韩国计数（7억 4,860만 회 등）。
- P6 深读（B2）：如何读 29-N 结果（D'Hondt、3% 门槛、350/176）+ 民调教训
  （40dB / Data10 / CIS 均标注民调）+ 结果表（口径同 P1）冻结；练习说明韩语。
- P7 精讲（A2→B2）：现在完成时、未完成/简单过去时、cuando/es posible que/
  ojalá que 虚拟式，讲解桥韩语；常见错误韩语注；本周生词
  «el escrutinio general»；读者来信为示例信（Marta，标注 ejemplo、编辑部撰写，
  西语冻结）+ H-01 双语披露改西语+韩语（未收到真实来信与第8版优秀作文，
  两项承诺顺延 VOL.7，未编造获奖者）；下期预告 VOL.7 冻结。
- P8 测评＋答案（38 题）：A–H 组同核心；答案每题一句韩语简析。
  翻译题 137/138 键为韩语（`일요일은 투표하는 날이에요.` /
  `월요일에 우리는 인터넷으로 책 한 권을 사요.`），139/140 题干韩语、键西语
  冻结——与 W53 es-ko 同口径，p8 compare 的 keydiff 仅此两题。

## 3. 本周金句（P7，逐字摘自本期 P1–P6，程序核查每句正文 1 次＋P7 1 次）

与核心 KIT §3 八句相同（西语冻结）；韩语译注逐句重写。实测每句在 SVG
文本中恰出现 2 次（8/8，见门禁日志 gates.log）。

## 4. 趋势 / 事实来源

沿用核心 KIT §4 与 §6（不重查、不改事实）：趋势池 `hidden_files/w49/trend-es.md`；
29-N 席位取正式计票（2026-12-04–07，含 CERA；JEC Acuerdo 567/2026）、
得票与投票率取内政部临时计票 99,99 %（2026-11-30 03:12），纸面已标注口径；
西甲第 15 轮十场赛果来源 LaLiga；民调（40dB 11-22、Data10 11-20、CIS 11 月）
只作民调引用。日期/星期核心已用 `date`（Europe/Madrid）核实。

## 5. 图片（沿用核心，许可不变）

| 版 | 图片 | 许可 / 署名 |
|---|---|---|
| P1 | 编辑部线描投票箱 `illus_voto` | 非照片，编辑部插图，已标注 |
| P3 | `assets/teatro_real1890.jpg`（960×710）1890 年 Teatro Real 舞会版画 | PD（Commons PD-scan / PD-old-80-expired / CC-PD-Mark）；Narciso Méndez Bringa 绘、Bernardo Rico 刻 |
| P7 | `book_hours.jpg` 中世纪祈祷书装饰首字母 | PD，复用 W47/W48 |
| P8 | `swan_pen.jpg` 天鹅钢笔照片 | PD，复用 W47/W48 |

P8 图片高由核心 130 改为 100 px：韩语写作说明折两行使练习流下移约 29 px，
原高会让图注被答案区分隔线划过；改后图注完整在分隔线之上（目视+occlusion 0）。

## 6. 构建命令与门禁输出（2026-12-23，本构建实测）

```sh
cd /home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-ko
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
# text.md 从 SVG 生产源按阅读顺序导出（scratch-es-ko/extract_text.py，空格 run 恢复），不从 PDF 倒抽
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/occlusion_audit.py svg --json <scratch>/occlusion.json
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/p8.py extract --p8 svg/p8-ejercicios.svg --total 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/p8.py compare --core-p8 <core>/svg/p8-ejercicios.svg --edition-p8 svg/p8-ejercicios.svg --total 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/freeze.py diff --core-svg <core>/svg --edition-svg svg
```

- 渲染锁：`hidden_files/w49/render.lock.d/owner.txt` 原子创建＋读回 pid 确认，
  只删自己的锁；每轮渲染前可用内存实测 1,006–1,427 MB（≥500 MB 门槛）；
  run.py 与 render.py 分进程运行，从不在同一 Python 进程连建两版。
- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150
  （A2 47 / B1 75 / B2 28；分版 10/18/18/18/18/18/12/38）；MODELO 99 词；ALL DONE。
- `render.py`：print PDF 3,834,704 字节；web PDF 701,320 字节
  （`tools/webpdf.py`，文字层 47,720 字节，<7 MB；字体族含
  Noto Sans/Serif CJK KR 裁切子集）。
- `occlusion_audit.py`：阳性对照自检 OK（6 类 planted 全触发）；**0 flags**。
- `p8.py extract`：noted set = 150 of 150。`p8.py compare`：**CLEAN**
  （missing=[]、extra=0、uncertain=[]；keydiff=[137, 138]，即翻译题韩语键，
  工具注为合法的读者语重定向，非失败）。
- `freeze.py diff`：逐版文本多重集差分已跑（added CJK/Hangul 为韩语讲解层，
  added Latin 为韩语接合处 run 切分碎片）；源码级冻结另行实测：与核心相比
  字符串字面量 removed 479 / added 479，被删者除刊头西语副题一行外全部含
  中文讲解，被加者全部含 Hangul——西语正文/题干/选项/数字/键一字未改。
- print/web 文字层：`pdftotext -layout` 两版均 107,681 字节、7,910 词，
  词级多重集 diff 双向均为 0；两版均无中文汉字。
- P8 答案最小字号 10.12 pt（PyMuPDF 实测，print/web 一致，850 spans）。
- §1.1 实测：纸 #fbfaf6 ×8 版、书绿 #37402f、橄榄 #46581f、鹅黄 #f6e08e、
  徽章 A2 #5c6e30 均在；金/砖红/近黑 0 次；无双线外框（沿核心版心）；
  VOL.6 ×9 处、VOL.7 仅下期预告/顺延披露 3 处；TO-FILL 0。
- 8 版渲染图逐版目视（cards/*.png）：KR 字形正确、无溢出/重叠/压页脚/豆腐块。
  目视修掉三处后重渲复验：P1 五大看点框两行韩语溢出框外（缩短）、
  P7 金句 4 译注第二行被下期预告条盖住（压一行）、P8 图注被答案线划过
  （图高 130→100）；另 occlusion 首跑 2 处 LINEX（P1 本周词译注第二行压
  分隔线）缩短为一行后 0 flags。
- 150 题逐题核键：text.md 答案区 1–149 键＋150 ✓ 与核心登记表/校对第四轮
  键单逐题一致（137/138 为韩语翻译键，139/140 西语键冻结）；金句 8/8。
- 全文自读：text.md 1,464 行逐行读过，讲解层全韩语、无中文讲解残留
  （SVG/text.md/print/web 中文汉字均为 0）、无另一母语残留；
  gloss 尾全角句号 3 处已改韩语句号。
- 门禁日志：`hidden_files/w49/scratch-es-ko/`（run.log、render.log、
  extract.log、occlusion.log/json、p8extract.log、p8compare.log/json、
  freeze-diff.log/json、gates.log、print.txt、web.txt、apply.log）。

## 7. 自校记录（构建者自查，SOP §8）

- 讲解层按韩语原生重写（词汇译注、Notes/桥、P7 语言栏、练习说明、P8 答案注、
  刊头徽章/页脚配对、H-01 西+韩双语披露、ABSTRACT、KIT），非机器直译；
  数字注按韩国计数习惯（만/억）但西语数字本身冻结。
- 译注词均真实出现在正文（沿核心校对结论，词表未改）。
- 未 insert、未推送、未改核心、未跑 lint --write / git 操作。
- 定稿与否待独立校对从头全量复核，本构建不宣布定稿。

## 8. 最终文件（实测字节 / SHA-256）

- `La-Lucerna-VOL6-es-ko.pdf`（print）：3,834,704 字节，
  SHA-256 `95cde1297599e95d780a6c87b46717d14d60eaa59a378337fd998e261142b401`
- `La-Lucerna-VOL6-es-ko-web.pdf`（web）：701,320 字节，
  SHA-256 `ce4955b36ff6ec0a73f6dba3e55722ba22cd90b37170c3b2a2d5359c7c92644c`
- `2026-w49-es-ko.text.md`：47,425 字节，1,464 行，
  SHA-256 `fd569424cd7e0daca7cf07293c2eebcef426ec51378c2ca6dd0db0e19da8ba02`
- `ABSTRACT.txt`：462 字节，一行韩语，无 ASCII 双引号，
  SHA-256 `94fb7a60e169ae0b5bd19bf5f68cdd60b5f6efe870170f684df2e1c637eb2e4d`
- 8 个 `svg/*.svg`：p1 50,779 / p2 59,898 / p3 495,656 / p4 48,775 /
  p5 47,188 / p6 41,675 / p7 129,520 / p8 399,219 字节；
  SHA-256 前 16 位：p1 9d39bc6fc923fbda、p2 66f23df823db8313、
  p3 065c84d9de3c93f1、p4 5f35d3697367af39、p5 2608bbccb9960065、
  p6 d26c1fad7e08f77e、p7 43f72c54e7120a54、p8 72f4c7943ae3893b。
- 8 张 `cards/*.png`（1950×2700）：p1 793,408 / p2 806,616 / p3 900,000 /
  p4 694,134 / p5 658,127 / p6 775,972 / p7 809,327 / p8 1,282,646 字节。
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w49/2026-w49-es-ko/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w49/scratch-es-ko/`。

## 9. FIX-LOG — 独立校对 FAIL（2026-12-23），2 项修复

报告：`hidden_files/w49/proof-es-ko.md`（F-01、F-02；观察项 O-01–O-05
未修）。只改此两处；西语核心、答案键、事实未动，未 insert、未推送。
整期在 `render.lock.d` 下重渲染（`owner.txt` 原子创建、读回本进程 pid
14041 确认、只删自己的锁；渲染前可用内存 788 MB，≥500 MB 门槛；
单进程单版，run.py / render.py / extract_text.py 分进程）。

- F-01 `content8.py:65`：答案 135 简析「주어 + 동사 + 목적어」→
  「시간 표현 + 동사 + 주어」（El viernes = 时间状语、empieza 不及物、
  la jornada 15 = 主语、无宾语；键句不变）。核心版中文简析有同一错误，
  本版不改核心。
- F-02 `content12.py:118`（目录行规则）：P1 目录 Pág. 7 行标题字号
  17 pt → 15.5 pt（同 es-nl/es-ja 已验修法；SVG 实测 font-size 15.5），
  标题墨迹与徽章「A2→B2」由零间隙相贴变为明显分离，裁图
  `scratch-es-ko/crop-p1-toc-fix.png` 目视确认。

修复后门禁（日志 `scratch-es-ko/*-fix.log`）：`run.py` exit 0，
0× FLOW OVERFLOW / HEAD TOO WIDE，TOTAL 150（A2 47 / B1 75 / B2 28；
分版 10/18/18/18/18/18/12/38），MODELO 99 词；`render.py` exit 0；
`occlusion_audit.py` 自检 OK、**0 flags**；`p8.py extract` noted set =
150 of 150；`p8.py compare` **CLEAN**，missing=[]、extra_count=0、
uncertain=[]、keydiff 仅 [137, 138]；`freeze.py diff` 新增 CJK 全为
Hangul 讲解层 + U+3000（逐版核验，无汉字新增），新增拉丁 69 串为韩语
接合碎片（同修复前）；print/web `pdftotext -layout` 均 107,681 字节、
7,910 词，词多重集 diff 双向 0/0；P8 最小字 10.125 pt（print/web 一致，
850 spans，≥9.75 pt）；`pdffonts` print/web CJK 字体全为 KR、SC 0；
text.md 重新导出 47,425 字节 / 1,464 行，TO-FILL 0、汉字 0、新简析
1 处、135 行逐字核对；8 版 cards 逐版目视（P1 Pág. 7 行、P8 答案 135
另裁图确认），无溢出/重叠/压页脚。§8 哈希为修复后实测；
`ABSTRACT.txt` 未变化（462 字节，SHA-256 与修复前相同）。
