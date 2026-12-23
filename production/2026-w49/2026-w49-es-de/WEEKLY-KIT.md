# WEEKLY-KIT — La Lucerna · VOL.6 · 西班牙语 × 德语读者版（W49 es-de）

刊期：2026-11-30（周一）至 2026-12-06（周日）。目标语：西班牙语（es）。读者语：德语（de）。
构建者自查本（builder self-check），不是最终定稿——最终定稿由独立校对员复核。
源：`weekly-git/production/2026-w49/core-es/`（zh-cn 读者核心，填数轮后定稿 PASS，
见 `hidden_files/w49/proof-es-r4.md`）整目录复制至本目录，讲解层全部按德语原生重写；
西班牙语正文、题干、选项、数字、答案键冻结一字不改（唯一例外见 §2 翻译题）。
未 insert、未推送、未改核心。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、徽章 A2 #5c6e30 / B1 #46581f / B2 #37402f、鹅黄 #f6e08e）。
  刊名 La Lucerna。VOL.6。刊头配对标注：SPANISCHE WOCHENZEITUNG　VOL.6；
  页脚：La Lucerna　SPANISCHE WOCHENZEITUNG VOL.6　TEXT AUF SPANISCH　
  ERKLÄRUNGEN AUF DEUTSCH　Seite N von 8（全角空格分隔）。
- 字体：拉丁 Newsreader（`svglib.py` 的 `_D5_READER = "latin"` 与核心相同，未改；
  svglib.py 与核心逐字节相同）。讲解层 HINWEIS 词表、Notes、P7 语言栏桥句、
  练习说明（Ausfüllen / Richtig oder falsch / Sätze bilden / Umformen /
  Zuordnen / Übersetzen / Schreiben）、P8 答案注全部德语。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
  `content7.py`（P7）、`content8.py`（P8）；`bslib4.py`（仅页脚与 gloss 前缀改德语）、
  `svglib.py`、`run.py` 与核心相同；`render.py` 仅改输出名。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 47 / B1 75 / B2 28。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。范文 99 词（实测）。
- P8 答案最小字号：10.12 pt（PyMuPDF 实测，print/web 一致；SOP §1.1 下限 9.75 pt，
  低于 11.25 pt 目标，按 §1.1 步骤 4 放行并记录，与核心相同）。
- 输出：print PDF `La-Lucerna-VOL6-es-de.pdf`（CairoSVG 全量渲染，8 页）；
  web PDF `La-Lucerna-VOL6-es-de-web.pdf`（`tools/webpdf.py`，文字层 >0 字节）；
  命名沿 W53 es-de 模式（`La-Lucerna-VOL10-es-de.pdf` / `-web.pdf`）加读者后缀。
  文本导出 `2026-w49-es-de.text.md`（SVG 生产源按阅读顺序导出，45,118 字节，1,470 行）；
  `ABSTRACT.txt`（一行德语摘要，446 字节，无 ASCII 双引号）。

## 2. 逐版内容（西班牙语核心冻结，仅讲解层德语化）

逐版主题、事实、数字、图表、金句、练习与核心 KIT §2/§3 完全一致，不重述；
本版改动只有讲解层：

- P1：刊头/横幅右栏德语（Wahlwoche / Ergebnis PP 132 Sitze）、LA NOTICIA 副标、
  Erklärungen 桥句、数字框括注德语、AHORA TÚ 副标、CINCO CLAVES 副标与尾句、
  目录副标 Inhalt、本周词德语释义、BREVES 副标、闪电问答说明、答案注 1–10 德语。
- P2：栏目标 VIDA　Leben 与副标、EL CALENDARIO 括注改德语星期名、HINWEIS 词表、
  ¿Y TÚ? 德语段、日期栏副标、练习说明与答案注 11–28 德语（配对注含德语释义）。
- P3：CULTURA　Kultur、HINWEIS 词表、¿Y TÚ? 德语段、练习说明与答案注 29–46 德语。
- P4：DEPORTE　Sport、HINWEIS 词表、¿Y TÚ? 德语段、赛程表题德语副标、
  练习说明与答案注 47–64 德语。配对题右栏 c/d 两行越栏与核心逐像素同位
  （核心固有版式，本版未引入、未改西班牙语右栏文本）。
- P5：JUVENTUD　Jugend、TIKTOK EN CIFRAS 括注德语、HINWEIS 词表、
  ¿Y TÚ? 德语段、练习说明与答案注 65–82 德语。
- P6：A FONDO　Vertiefung、练习说明与答案注 83–100 德语（民调数字注改德语小数逗号
  31,9 % 等，纸面西班牙语数字未动）。
- P7：LENGUA　Sprache、三栏桥句德语（Perfekt / Imperfecto–Indefinido / Subjuntivo）、
  ERRORES TÍPICOS 四条德语注、LA PALABRA 德语释义、金句八句德语译注、
  下期预告副标。读者来信：示例信西班牙语原文冻结（Marta，Pekín，标注 ejemplo）；
  H-01 双语披露改西＋德：西班牙语披露句冻结，德语披露句
  「Hinweis: Keine echten Briefe, keine Seite-8-Texte — Beispiel gedruckt, beide
  Versprechen auf VOL.7.」同时覆盖来信与最佳 P8 作文两项、顺延 VOL.7，未编造获奖者。
- P8：EJERCICIOS Y RESPUESTAS　Übungen + Antworten、写作说明德语、
  RESPUESTAS 标题与说明德语、150 条答案注全部德语一句。
  翻译题 137–140 按读者语重瞄（W53 es-de 同模式）：137/138 西→德，键为德语句
  （Sonntag ist Wahltag. / Am Montag kaufen wir online ein Buch.）；
  139/140 德→西，题面德语、键西班牙语与核心逐字相同。
  除 137/138 外，全部答案键与核心一致（p8.py compare keydiff=[137, 138]）。
  P8 天鹅图高 130→100 px：德语说明使练习栏比核心高约 30 px，缩图保图注在
  RESPUESTAS 分隔线之上（文字未改）。

## 3. 趋势 / 事实来源与图片授权

全部沿用核心 KIT §4–§6（趋势池 `hidden_files/w49/trend-es.md`、29-N 正式计票
JEC Acuerdo 567/2026 与内政部临时计票口径、西甲第 15 轮 LaLiga 赛果、
民调 40dB/Data10/CIS 标注），本版未重查、未改任何事实与数字。
图片与核心相同（assets/ 与核心逐文件相同，diff -r 为空）：P1 编辑部线描投票箱、
P3 `teatro_real1890.jpg`（PD，Narciso Méndez Bringa）、P7 `book_hours.jpg`（PD）、
P8 `swan_pen.jpg`（PD）；未用图 adviento_kepler / mercado_navidad1930 同核心保留。

## 4. 构建命令与门禁输出（2026-12-23，日志存 hidden_files/w49/scratch-es-de/）

```sh
# 渲染锁 hidden_files/w49/render.lock.d/owner.txt 原子创建＋读回 pid，
# 内存门 free available ≥500 MB，同一前台会话内构建＋渲染后只删自己的锁
cd /home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/extract_text.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/occlusion_audit.py svg --json <scratch>/occlusion.json
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/p8.py extract --p8 svg/p8-ejercicios.svg --total 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/p8.py compare --core-p8 <core-es>/svg/p8-ejercicios.svg --edition-p8 svg/p8-ejercicios.svg --total 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/freeze.py diff --core-svg <core-es>/svg --edition-svg svg
```

- `run.py`：exit 0，0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150
  （A2 47 / B1 75 / B2 28；分版 10/18/18/18/18/18/12/38）；MODELO 99 词；ALL DONE。
  P7 col3 终点 1873.5 与核心相同（德语披露/生词注缩短后对齐）。
- `render.py`：print PDF 1,557,346 字节；web PDF 423,264 字节
  （`tools/webpdf.py`，文字层 45,522 字节，<7 MB；修复轮实测，见 §5）。
- `occlusion_audit.py`：阳性对照自检 OK；**0 flags**（首渲 P8 图注 LINEX 1 处，
  缩图高后复审为 0）。
- `p8.py extract`：noted set = 150 of 150。`p8.py compare`：**CLEAN**，
  missing=[]、extra=0、keydiff=[137, 138]（翻译题读者语键，见 §2）。
- `freeze.py diff`（核心 vs 本版）：新增 CJK 仅全角空格 U+3000 共 11 个
  （家具分隔符），中文汉字新增 0；各版 CJK 计数 15–21 全为全角空格。
  源码差分：svglib.py / run.py 与核心 0 行差；bslib4.py 仅页脚＋gloss 前缀；
  content*.py 改动行均为讲解层字符串（替换清单存 scratch/apply_de.py，
  每条精确替换并断言命中）；assets/ 与核心相同。
- print/web 文字层：`pdftotext -layout` 两版均 102,952 字节、7,998 词，
  逐字节相同，词级多重集 diff 双向均为 0。
- 中文残留：print/web 文字层、text.md、ABSTRACT 中文汉字均为 0，TO-FILL 为 0；
  SVG 中文汉字仅蛾图资产内的「三色蛾」3 字（非可见文本）与全角标点。
- P8 最小字号 10.12 pt（PyMuPDF，print/web 一致，403 spans；≥9.75 pt 下限）。
- §1.1 实测：纸 #fbfaf6 ×8 版、书绿 #37402f、橄榄 #46581f、徽章三色、
  鹅黄 #f6e08e 均在 SVG 中；VOL.6 9 处＋VOL. 6 1 处（顶栏），无误写；
  分隔符全角空格；无双线外框（核心版式未动）。
- 8 版渲染图逐版目视（cards/*.png）：无溢出、无重叠、无压页脚、无豆腐块；
  P1 刊头/横幅/目录、P2 日历框、P7 金句与披露、P8 图注与答案区逐项看过。
  P4 配对右栏越栏为核心固有（见 §2），occlusion 0 flags。
- 全文自读：`2026-w49-es-de.text.md` 1,469 行逐版读完，德语讲解正确、
  无中文讲解残留、无他语残留；150 题逐题核键与核心登记表一致
  （137/138 为德语翻译键，139/140 西班牙语键不变），与 proof-es-r4 键表逐项对过。
- 门禁日志：`hidden_files/w49/scratch-es-de/`（run.log、render.log、extract.log、
  occlusion.log/json、p8extract.log、p8compare.log、freeze-diff.log/json、
  gates.log、print.txt、web.txt、source-diff-stat.log、apply_de.py、build_render.sh；
  修复轮同名 *-fix.log + boxtitle-fix.log + 两张裁图）。

## 5. 自校记录（构建者自查，SOP §8）

- 首轮构建发现并修复 3 处（均改源重渲、复跑门禁）：
  1. P2 日历框德语括注过长使 feature 流溢到第 3 栏——括注缩为德语星期名，
     流终点回到第 2 栏（1403/1540）。
  2. P7 col3 德语披露＋生词注比核心高 116 px、金句区压页脚——披露缩至 3 行、
     生词注缩至 2 行，col3 终点与核心同为 1873.5。
  3. P8 图注被 RESPUESTAS 分隔线划过（occlusion LINEX 1）——天鹅图高 130→100，
     复审 0 flags，P8 目视确认图注完整在分隔线之上。
- 德语校对：讲解层逐句自读，语法/拼写/大小写无误；数字注用德语小数逗号与
  千分点（38,7 Mio.、748,6 Mio.、31,9 %），与纸面西班牙语数字对应无误；
  译注词均真实出现在正文（puente、festivo、Inmaculada、ópera、belén、jornada、
  derbi、hombro、examen、escrutinio 等）。
- 未 insert、未推送、未跑 lint、未改核心与其他目录。定稿与否待独立校对复核，
  本构建不宣布定稿。
- 修复轮（2026-12-23，独立校对 proof-es-de F-01–F-02）：P8 答案 135 简析
  改「Zeitangabe zuerst, Verb an 2. Stelle, Subjekt danach」（content8.py:65），
  P7 框题德语副题降至 18.5 pt 整行入框（content7.py:83-89，西语栏题 23 pt 不变）。
  整期重渲染，上述门禁全量复测（occlusion 0、p8 150/150·CLEAN keydiff=[137,138]、
  freeze 新增仅 U+3000×11、8 版目视 + P7/P8 裁图复验）。观察项未修。
  详情见 `KIT/FIX-LOG.md`；修后须从头再做一轮全量独立校对。

## 6. 最终文件（实测字节与 SHA-256）

- `La-Lucerna-VOL6-es-de.pdf`（print）：1,557,346 字节，
  SHA-256 32f6ceb1b9eb84ffc0f56b679491083c7f95a32d4230f21d41e42164a684c413
- `La-Lucerna-VOL6-es-de-web.pdf`（web）：423,264 字节，
  SHA-256 e3a705f52ed997406aa1be42489c358463ea551480809ff07fcc4fdb99aeb12b
- `2026-w49-es-de.text.md`：45,118 字节，
  SHA-256 ba4385b00f42cdb024c4f787a434b7c6c636fbebf63a5a9591535a3a37da187e
- `ABSTRACT.txt`：446 字节，一行德语，无 ASCII 双引号，
  SHA-256 d05ec52dc0b96f6b448d03b42a0ba1b78e0c0ca2a8b8d0e913c2030a7dcaf4e6
- 8 SVG：p1 35,910（f4793962…）、p2 33,730（68465c0f…）、p3 482,679（ecbfa30e…）、
  p4 32,405（2c8f7108…）、p5 29,431（f08110d5…）、p6 35,103（5ef2891a…）、
  p7 93,688（34236981…）、p8 260,125（39544a7e…）字节（SHA-256 前 8 位，
  全值见 scratch/gates-fix.log）。
- 8 张 `cards/*.png`（1950×2700）。
- 本 KIT、ABSTRACT.txt、文本导出与构建源码均在
  `production/2026-w49/2026-w49-es-de/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w49/scratch-es-de/`。
