# WEEKLY-KIT — La Lucerna · VOL.6 · испанский для русскоязычных (W49 es-ru)

刊期 2026-11-30 至 2026-12-06。目标语西班牙语（es），读者语俄语（ru）。
fan-out 版 `2026-w49-es-ru`，2026-12-23 续做完成（前任 builder 已完成讲解层
俄语化与 ABSTRACT，本轮核磁盘后补构建、渲染、text.md、门禁与本 KIT）。
未 insert、未推送、未改核心。构建者自查本，最终定稿待独立校对。
2026-12-23 独立校对 FAIL 3 项真缺陷已修并整期重渲染（见 KIT/FIX-LOG.md），
§4/§5 数字与哈希已按修复后实测更新；待重新独立校对。

## 1. 规格

- 8 版，4 栏，1950×2700 px/版；SOP §1.1：纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、徽章 A2 #5c6e30 / B1 #46581f / B2 #37402f；分隔符全角空格；
  刊头配对「ИСПАНСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.6」、页脚「ТЕКСТЫ НА ИСПАНСКОМ
  ОБЪЯСНЕНИЯ НА РУССКОМ」「Страница n из 8」。
- 字体：西语正文 Newsreader；俄语讲解 Noto Sans（svglib `_D5_READER="ru"`，
  Latin+Cyrillic 路由 Noto Sans Medium/Bold），无豆腐块。
- 练习 150 题（A2 47 / B1 75 / B2 28；分版 10/18/18/18/18/18/12/38；
  类型 Пропуски 47、Выбор ответа 51、Соотнесение слов 12、Верно или
  неверно 9、Составьте фразу 7、Перепишите 6、Пропуски с выбором 13、
  Перевод 4、Письменное задание 1）。范文 99 词。
- P8 答案最小字号实测 10.125 pt（PyMuPDF，print/web 一致，773 spans；
  ≥9.75 pt 下限，同核心）。
- 西语正文冻结：与 core-es 逐行 diff 核实——每一处改动的原行均含中文
  （讲解层），无一处纯西语行被改；翻译题 137/138 键转俄语、139/140
  题干俄语而西语键不变（同 es-en 先例），其余 146 键与核心一致
  （p8.py compare CLEAN，keydiff=[137,138]）。
- H-01：P7 示例信（Marta，标注 ejemplo）+ 西语与俄语双语延期披露，
  覆盖来信与最佳 P8 作文两项，顺延 VOL.7，未编造获奖者。
- ABSTRACT.txt：一行俄语，753 字节，无 ASCII 双引号。

## 2. 逐版内容（同核心，讲解层俄语）

P1 头版：España votó el 29-N，结果框 PP 132 席、投票率 79,52 %、
PP+Vox=184（加 UPN-PP 186），本周词 «el puente»。P2 生活：本周日历、
马德里圣诞灯、El Gordo。P3 文化：Teatro Real 再夺最佳歌剧院、belén。
P4 体育：西甲第 15 轮 10 场赛果（44 球）、国王杯第 2 轮、欧冠前瞻。
P5 青年：TikTok #gta6、«Dame Hombro»、Karol G、考试季。P6 深读：
如何读 29-N 结果（D'Hondt、3% 门槛、350/176、民调 40dB/Data10/CIS
均标注为民调）、结果表。P7 精讲：现在完成时、两种过去时、虚拟式、
常见错误、«el escrutinio general»、示例信+双语披露、8 句金句（逐字
出自本期正文，俄语注）、VOL.7 预告。P8：38 题 A–H + 150 答案俄语简析。

## 3. 来源与图片（沿用核心 KIT §4–§6，不重查）

席位取正式计票（2026-12-04–07，含 CERA，JEC Acuerdo 567/2026），
得票与投票率取内政部临时计票 99,99 %，纸面标注「Fuente: JEC /
Interior」；西甲赛果来源 LaLiga；民调只作民调引用。图片：P1 编辑部
线描投票箱（已标注非照片）；P3 1890 年 Teatro Real 版画（Narciso
Méndez Bringa，PD，Wikimedia Commons）；P7 中世纪祈祷书（PD）；
P8 天鹅钢笔（PD）。assets 与核心相同。

## 4. 构建与门禁（2026-12-23 实测，日志在 scratch-es-ru/）

```sh
cd /home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-ru
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
# text.md 从 SVG 生产源导出（scratch-es-ru/extract_text.py），不从 PDF 倒抽
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/occlusion_audit.py svg --json <scratch>/occlusion.json
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/p8.py extract --p8 svg/p8-ejercicios.svg --total 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/p8.py compare --core-p8 /home/hatch/workspace/weekly-git/production/2026-w49/core-es/svg/p8-ejercicios.svg --edition-p8 svg/p8-ejercicios.svg --total 150
```

- 渲染锁：`hidden_files/w49/render.lock.d/owner.txt` 原子创建+读回 pid，
  只删自己的锁；单进程单版；渲染前可用内存各轮 446–1,428 MB。
- run.py：exit 0，FLOW OVERFLOW / HEAD TOO WIDE = 0（修复过程：P1
  col2 溢出 1 处、P8-keys 末列溢出——缩短俄语注记/框题后消除）；
  TOTAL 150，MODELO 99 词，ALL DONE。
- occlusion_audit：自检 OK，**0 flags**（初跑 3 flags：P1 词注压线、
  P7 金句注 TEXTX、P8 图注压线，缩短俄语注后清零）。
- p8.py extract：noted set = 150 of 150；compare：CLEAN，
  missing=[] extra=0，keydiff=[137,138]（翻译键转俄语，预期内）。
- print/web 文字层：pdftotext 两版均 112,713 字节、8,107 词，词级
  多重集 diff 双向 0；web 670,921 字节 <7 MB，文字层 53,093 字节。
- 残留：print/web/text.md 中 CJK 字符 0、TO-FILL 0；SVG 中 CJK 3 字
  仅蛾标 `<title>Lucerna 三色蛾</title>`（不可见，核心同款）；西里尔
  7,019 字。金/砖红 token 0。
- 8 版 cards 逐版目视：无溢出/重叠/豆腐块；P1 结果框、P2 日历框题、
  P5 TikTok 框题、P7 披露与金句、P8 答案 149/150 逐项看过。
- 全文自读：text.md 1,492 行逐行读完，150 题逐题核键无误。

## 5. 最终文件（实测）

- `La-Lucerna-VOL6-es-ru.pdf`（print）：1,827,553 字节，
  SHA-256 35a301b6b76e1aca0471e949ff7041dfd7b65248979fd15c77553c3afb975b24
- `La-Lucerna-VOL6-es-ru-web.pdf`（web，tools/webpdf.py）：670,921 字节，
  SHA-256 0108ab8fcedd0abc623a8b9911365094b5e519491b1664d19dd5ae831499ffb3
- `2026-w49-es-ru.text.md`：52,726 字节，1,493 行，
  SHA-256 325385aa2f153a60eb50f6a2988623f018b0839159b98bd9a2c3062512609ef4
- `ABSTRACT.txt`：753 字节，一行俄语，
  SHA-256 55e99bb275bbcb21a57d603328b138794044602e7d60916f65f45f907e59aac5
- 8 SVG（sha256 前 16 位）：p1 593eb0816ce1625e、p2 f07580c0bd1f5c68、
  p3 280e898709b59ada、p4 1f81affd5f311daa、p5 15df70a9df8e5e79、
  p6 471560ffb902ee73、p7 f8922314fc217e87、p8 4c9fa2e537bfa6b5
- 8 张 cards/*.png（1950×2700）。门禁日志：
  `goals/lucernaread-social-media-operations/hidden_files/w49/scratch-es-ru/`
  （run.log、render.log、extract.log、occlusion.log/json、
  p8extract.log、p8compare.log、gates.log、print.txt、web.txt；
  修复轮同名 *-fix.log + freeze-fix.log/json，裁图 qc-fix/）。
