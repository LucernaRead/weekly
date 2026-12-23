# WEEKLY-KIT — La Lucerna · VOL.6 · 西班牙语 × 葡萄牙语读者版（W49 es-pt）

刊期：2026-11-30（周一）至 2026-12-06（周日）。目标语：西班牙语（es）。读者语：
葡萄牙语（pt）。构建者自查本（builder self-check），不是最终定稿——最终定稿由
独立校对员复核。未 insert、未推送、未改核心。

## 1. 规格与做法

- 由核心 `weekly-git/production/2026-w49/core-es/`（zh-cn 读者版，定稿 PASS）
  整目录复制到 `weekly-direct/production/2026-w49/2026-w49-es-pt/` 后，只重写
  讲解层为葡萄牙语原生：词汇译注（Nota —）、Notes/bridge、P7 语言栏讲解、
  练习说明与题型/指引、P8 答案注、刊头徽章与页脚配对标注
  （TEXTOS EM ESPANHOL　EXPLICAÇÕES EM PORTUGUÊS）、H-01 双语披露改西+pt
  （示例信＋最佳 P8 作文两项承诺顺延 VOL.7，未编造获奖者）、ABSTRACT.txt
  一行 pt 无 ASCII 双引号。
- 西语正文/题干/选项/数字/答案键冻结：长字符串（>25 字符）差分核对，核心
  308 条中仅 2 条不在本版——刊头英文 tagline（换成 pt 配对标注）与 Marta
  示例信（仅全角括号改半角）；其余逐字保留。答案键 150 与核心逐键一致，
  仅 137/138 翻译题键与 150 开放题标注随读者语（p8.py compare keydiff
  [137, 138]，status CLEAN）。
- 8 版，1950×2700 px/版，SOP §1.1（纸 #fbfaf6、书绿 #37402f、橄榄 #46581f、
  拉丁 Newsreader，_D5_READER=latin）。练习 150 题（A2 47 / B1 75 / B2 28；
  分版 10/18/18/18/18/18/12/38），范文 99 词。
- P8 答案最小字号 10.12 pt（PyMuPDF 实测 print/web 一致，≥9.75 pt 下限）。

## 2. 逐版内容（同核心，讲解层 pt）

P1 头版 29-N 大选结果（PP 132 席）；P2 本周日历/连休/马德里灯光/El Gordo；
P3 Teatro Real 再夺世界最佳歌剧院＋将临期/belén；P4 西甲第 15 轮赛果表＋
国王杯；P5 TikTok #gta6 与 «Dame Hombro»；P6 如何读 29-N 结果（D'Hondt、
350/176、民调教训）；P7 现在完成时/两过去时/虚拟式＋金句 8 句（逐字出自
本期）＋读者来信示例与西+pt 双语披露；P8 综合评估 38 题＋150 答案 pt 简析。
事实来源、趋势池、图片授权沿用核心 KIT（core-es/WEEKLY-KIT.md §4–§6），
不重查、不改事实。

## 3. 构建与门禁（2026-12-23 实测，日志 hidden_files/w49/scratch-es-pt/）

```sh
cd /home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
# text.md 由 scratch-es-pt/extract_text.py 从 SVG 生产源按阅读顺序导出
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/occlusion_audit.py svg --json <scratch>/occlusion.json
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/p8.py extract --p8 svg/p8-ejercicios.svg --total 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/p8.py compare --core-p8 <core>/svg/p8-ejercicios.svg --edition-p8 svg/p8-ejercicios.svg --total 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/freeze.py diff --core-svg <core>/svg --edition-svg svg
```

- 渲染锁协议照 fan-out brief（owner.txt 原子创建+读回 pid，只删自己的锁）；
  渲染前可用内存实测 697–1,647 MB（≥500 MB 门）。
- run.py：exit 0，FLOW OVERFLOW / HEAD TOO WIDE 0 条；TOTAL 150；MODELO 99 词。
- occlusion_audit：自检 OK，**0 flags**（初版 2 flags——P1 侧栏第二行被目录框
  盖、P1 本周词注被分隔线划——缩短译文重渲后清零）。
- p8.py extract：noted set = 150 of 150；compare：CLEAN，missing=[]，
  extra=0，keydiff=[137, 138]（翻译题键随读者语）。
- freeze.py diff：新增 CJK 仅全角空格 6 个，汉字 0；text.md 与 print 文字层
  汉字 0、TO-FILL 0。
- print/web 文字层：pdftotext -layout 两版均 102,164 字节、8,117 词，
  词级多重集 diff 双向 0；web 420,161 字节 <7 MB（tools/webpdf.py）。
- 8 版渲染图逐版目视：无溢出/重叠/压页脚/豆腐块（P1 刊头行字距、侧栏标题、
  P7 金句注行数、P8 天鹅图高 130→95 均已修并复看）。
- 150 题逐题核键：注册表键与核心逐键比对（见 §1）；全文自读 text.md，
  无中文讲解残留。

## 4. 最终文件（实测）

- `La-Lucerna-VOL6-pt.pdf`（print，8 页）：1,551,432 字节，
  SHA-256 30f6e5d79af42867bc3b47ee6a44ecf6e87188b251783cbd7e563ccd15b975d1
- `La-Lucerna-VOL6-pt-web.pdf`（web，8 页）：420,161 字节，
  SHA-256 96c95c0a167128872592420eacc91853a7d9034e01bce6167712e5c5d73f7a66
- `2026-w49-es-pt.text.md`：45,382 字节，1,480 行，
  SHA-256 fd208ff6cae6765f049ebd88387ceeb8f621e17fd64ebb66b2f21def52170ada
- `ABSTRACT.txt`：442 字节，一行 pt，无 ASCII 双引号，
  SHA-256 cab806cb26fe11ef92a814913dab14a56474ac9432da5beff78aa1e5466c425a
- 8 个 `svg/*.svg`（P1 7b1fc004…、P2 2ecd4c8a…、P3 505067ab…、P4 f024e51b…、
  P5 3fde8fcf…、P6 93b394e1…、P7 d6a2717a…、P8 598d543b…）+ 8 张
  `cards/*.png`（1950×2700）+ 构建源码（content12/34/56/7/8.py、bslib4.py、
  svglib.py、run.py、render.py）+ assets/（沿用核心）。
- 门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w49/scratch-es-pt/`
  （run.log、render.log、extract.log、occlusion.log/json、p8extract.log、
  p8compare.log、freeze-diff.log/json、gates.log、print.txt、web.txt）。

## 5. 校对修复记录（2026-12-23）

独立校对 FAIL（proof-es-pt.md F-01/F-02）已修复并整期重渲染，门禁全跑
通过；修法、门禁与新哈希见 `KIT/FIX-LOG.md`。本节 §3/§4 数字已按修复后
实测更新。修复后须从头全量独立校对一轮零问题方可定稿。
