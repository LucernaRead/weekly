# WEEKLY-KIT — 2026-w53-ru-ja（VOL.10，俄语目标 × 日语讲解）

状态：独立校对 round2 NOT FINAL 3 项已修（FIX-LOG.md），fix 自校全门绿，
待整轮重校。未发布（未 insert/commit/push、未动 index.json）。
核心同误（答案46注 подлежащее 标法）不回改核心，本版讲解层 in-map 修正。

## 核心（只读，FINAL）
core-ru/proofread-round4-independent.md 首行 FINAL。核心四 SHA（实测与 KIT 一致）：
- text 2026-w53-ru-core.text.md 74,218 B
  9247978c0c68d25428da34af2b84ae7e1ce24beaa8c0e7c91e1b96da5296eaa8
- print Lucerna-VOL10.pdf 524,991 B
  27be76c6e078778c0d7684f8e9e24b8c411d83faaf50d491a6fafb7b05c2b04c
- web Lucerna-VOL10-web.pdf 566,176 B
  39fe1c4fb30581a121facf6b2aaf6e40aa38cb520f03ea34c65b5aa78914b79b
- ABSTRACT 658 B
  49f7d5dda06a5423124f6a3bdc44353f5ba2094ce68059d7b0417e08759a92a3

## 本版四 SHA
- text 2026-w53-ru-ja.text.md 69,899 B
  0337b5f5f0350ea56ab07137e571203d5c3f210d6fa92b87521db4c96d2ebeda
- print Lucerna-VOL10-ru-ja.pdf 764,231 B
  749daa340cf55ba1d28db7e498c7481e58a80ebafe91f10ca34617842e091472
- web Lucerna-VOL10-ru-ja.web.pdf 1,015,675 B
  391e8e46007d072f26ccf554f6dad16373d25b9026e491cd2b5ddfb2a0176a87
- ABSTRACT.txt 734 B
  b8fb657002e798955b158d670d19e83aeeeaf2fe326cb128132a788ad5f1f6ca

规格：8 页，150 题（P1:10 P2:18 P3:18 P4:18 P5:18 P6:18 P7:12 P8:38；
A2 41/B1 84/B2 25；空所補充54 選択55 組み合わせ20 文を作る12 書き換え4
言い換え4 作文1），范文 89 词，2026-12-28–2027-01-03。
excerpt 种子（逐字）：В четверг, 31 декабря, Новый год придёт одиннадцать
раз. Сначала полночь наступит на Камчатке. Последним Новый год встретит
Калининград. exercises=150。
ABSTRACT 日语单行、无 ASCII 双引号、150 问练习框架。

## Build / repro
Python /home/hatch/workspace/weekly-git/tools/venv/bin/python。
run.py（TOTAL 150、零 FLOW OVERFLOW/HEAD TOO WIDE/BOX TITLE TOO WIDE）→
dump_reg.py / check_core.py → ru_textmd.py 导出 text.md →
渲染锁内 render.py（8 cards + print raw）+ tools/webpdf.py（web raw）→
锁外 tools/jpeg_passthrough.py（A4 150PPI）+ tools/font_dedup.py（print）、
tools/flate_to_jpeg.py --quality 80（web）。
翻译 map：scratch-fanout-ru-ja/map.json 352 条/546 处两阶段核数；
fix1.py 13 项 count 断言替换。改 .py 只用 exec Python 替换脚本。

## Gates（实测）
- run.py TOTAL 150 rc0 零警告；registry key/页/级别与核心一致（#150 label 除外）
- check_core：golden 8×2、BAD 0、gloss fails 0
- occlusion_audit：自检 OK，0 flags；boxtitle 0 DEFECT/0 OBSERVE；
  spill 0 SPILL（198 OBSERVE）
- p8 compare：core 150 / edition 150，CLEAN，keydiff []
- freeze baseline 8/8 逐字节，核心 SVG 前后不变；freeze diff rc0，
  added CJK 3,202（日语讲解层，预期；strict-cjk 不适用于读者语 CJK 版），
  removed 为俄语讲解/家具/重排，源 diff 证明核心正文未动
- pdfinfo 两 PDF 8 页 1462.5×2025pt；pdffonts 仅 JP 面
  （NotoSerifCJKjp / NotoSansCJKjp），无 SC/TC/KR
- pdftotext print/web 逐字节一致（64,898 B），raw→final 文字层逐字节相同；
  TO-FILL×10 两边
- web q80 渲染差 max 0.000362 ≤0.0005（100dpi 灰度 mean-abs，逐页）；
  print raw→final max 0.001743（A4 150PPI 降尺寸，核心路线）
- P8 最小字号 9.75pt；末条编号答案行 bbox 底 1920.9pt（页脚线 1947pt 上）
- 接缝几何扫：574 跨脚本相邻 + 495 跨脚本空格，负间隙 0、塌陷/过宽 0；
  kinsoku 视觉行 1,447 行 0 违规；QC 裁图 scratch qc/（无 f 前缀名）
- .text.md 内部语义 0（SOP/proofread/occlusion/geometry/freeze/scratch/
  cover/excerpt/lint/serif/sans 独立行均 0），TO-FILL×10
- 8 卡逐版看图无溢出/重叠/压页脚，图注署名齐
- date -d Europe/Moscow 核星期全对（见 proofread-round1.md）

## 家具与翻译决策
家具承袭 W52 ru-ja 同槽位 VOL.9→10（ロシア語週刊、footer、页码、
解説 — 前缀、盒题俄+日 U+3000、题型/指示日语、答案头、页分隔）。
「no single correct answer」照 W52 ru-ja 已发形：作文です。決まった答えは
1つではありません。例文（89語）は下にあります。
只译讲解层；俄语标题/正文/侧盒正文/题干/keys/match/范文/golden 引文保留。
注约定：日期 12月31日 形、城市片假名、金额 28,935ルーブル、
语法 主語＋動詞＋場所、P8 注俄语词首形（поэтому＝だから 等，避免换行漏检）。

## TO-FILL（10，与 core 等值同序，未预写）
1 P2 Вологда 3 Jan 节日地点/时间；2 P2 莫斯科跨年夜官方交通时刻表；
3 P2 «Ледовая Москва» 最终票价；4 P3 四片 1–3 Jan 票房；
5 P3 31 Dec 精确电视节目；6 P4 1 Jan 跑步人数；7 P4 表格 1 Jan 参赛人数；
8 P4 表格 30 Dec 与 3 Jan 比分；9 P4 30 Dec 与 3 Jan 比赛比分；
10 P5 Ded Moroz 列车本周确切停靠时刻。

## 渲染锁记录
原子 mkdir /home/hatch/workspace/weekly-git/tools/render.lock.d，
owner "ru-ja-builder 2026-12-22T03:43:12Z"；avail 抢锁 581MB /
render 569MB / webpdf 751MB（均 ≥500MB）；owner 读回核验后只删自己锁。
