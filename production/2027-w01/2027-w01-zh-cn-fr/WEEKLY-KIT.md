# Lucerna 简体中文周报 VOL.11 — WEEKLY-KIT（2027-w01-zh-cn-fr）

刊期：2027-01-04–2027-01-10。目标语：简体中文（核心层不动）；讲解层：法语（全法语原生撰写，简繁不互译、未参考繁體版）。
状态：builder 自校 round1 完成（proofread-round1.md），待独立校对；未 insert、未 commit、未 push。未自认证 FINAL。
核心 core-zh-cn FINAL 四 SHA：text 9a90fed8c0285543a4fbc6f9de5bda3ba1739bad9e2662af1bb752fffd509fcc (49,534 B)；print 27bd7c64f335e0428b7993334fc172e9983c3a7c24e977986a38cc1c4494e0ac (879,701 B)；web 0f2c9aa2ceca5ed842ea67205b433157f726ee2dade90b233ea05bc9b2e15e34 (717,357 B)；ABSTRACT 56b3993bdf2f0e4bf66d66c553d0a0589ef2e5c16bec9337b49ae629e2e02779 (398 B)。

## Spec / Contents / 趋势 / 图片 / TO-FILL
同核心 KIT（core-zh-cn/WEEKLY-KIT.md）：8 版 A2–B2、150 题（P1 10/P2–P6 各18/P7 12/P8 38；A2 59/B1 65/B2 26），头条「小寒遇上冰雪节，哈尔滨开门迎客」，本周词「年货」。趋势来源 hidden_files/w01/trend-zh-cn.md；图片 7 张 CC0 同核心逐张已核。TO-FILL-1..7 原样保留（到期 01-04×5、01-10、01-11），未编数。
CJK 分层：核心简体 Noto Serif/Sans CJK SC 面（TTC 索引2），法语讲解 Newsreader；D1/D2 空格修复随 svglib.py 继承。家具「法语讲解」因 strict-cjk 新增「法」字改为只印法语 EXPLICATIONS EN FRANÇAIS。

## Build 复现命令
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-zh-cn-fr
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
# 持 render 锁+内存门(available≥500MB)后：
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw.pdf> <print-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-jpeg.pdf> Lucerna-VOL11.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw.pdf> <web-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <web-jpeg.pdf> Lucerna-VOL11-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py --textmd
```
翻译：scratch-fanout-zh-cn-fr/map.json（298 条）+ apply_map.py 两阶段核次数后写。

## Measurements（2026-12-28 实测）
- run.py TOTAL 150，零 FLOW OVERFLOW/HEAD TOO WIDE/BOX TITLE TOO WIDE（自校修法语过长：P1 gloss、数字框日期行、P8 框题、「本周三件事」框题）。
- freeze.py baseline 8/8 复现、核心 SVG 未变；diff --strict-cjk：新增 CJK=0。
- p8.py compare：core 150 noted / edition 150 noted，CLEAN missing=[] extra=0 keydiff=[]。
- occlusion_audit.py（selftest 通过）：0 flags。boxtitle_check：62 titles/648 lines，0 DEFECT/0 OBSERVE/0 marginal。spill_sweep：39 boxes，0 SPILL（132 OBSERVE 邻框）。
- cards 8 版逐版目检：无溢出/重叠/压页脚，法语讲解完整、无英文讲解残留。
- print：raw 6,735,940 → flate q80 4,772,609 → font_dedup 870,523 B。web：raw 1,801,002 → flate q80 1,282,260 → font_dedup 708,163 B。
- pdftotext print=web 逐字节一致，各 50,750 B；pdfinfo 均 8 页 1462.5×2025pt。
- 渲染差（72dpi web vs print 均值）：0.000435 ≤0.0005（P1 0.001642 大图降尺寸，其余 ≤0.000516）。
- pdffonts：print NotoSerif/SansCJKsc + Newsreader + UnifrakturMaguntia；web Lucerna 前缀同组。无 TC/JP/KR 面。
- P8 答案最小字号 9.975pt；末行 baseline 1892.8pt，页脚线 1947.0pt。
- 日期星期 date -d (Asia/Shanghai)：01-04 Mon/01-05 Tue/01-07 Thu/01-08 Fri/01-09 Sat/01-10 Sun，与版面一致。
- 四 SHA：text ee0b1b2f9f0d78771fdafbc600c2810730702eb379ae0b7309f22c1354f43673 (51,474 B)；print 2a48313b692fdc000c4c975187786d0503d1f254b4aca6de4b0236a11bdf3621 (870,523 B)；web 3f490488aace4030281a3c9b43e68b1643c6a360d139e26033eedd68ee206194 (708,163 B)；ABSTRACT a096f8277b88f452f5a34b0c1a20ba8079d4a5af0f9f58abc2a273a74104d61e (524 B，法语单行，无 ASCII 双引号)。

## Proofread / 红线 / 渲染锁
自校见 proofread-round1.md；SYNC-LOG.md 记同步。红线同核心：不碰中国国内/国际政治，TO-FILL-1..7 字面保留，读者面无内部标签。
渲染锁 claim 2026-12-28T16:41:10Z（available 2281MB，多轮紧轮询后抢到），管线全程持锁，完后只释放自有锁；中间件在 scratch-fanout-zh-cn-fr。
