# WEEKLY-KIT — La Lucerna 西班牙語週報 VOL.11（2027-w01，es-zh-tw）

刊期 2027-01-04 至 01-10。目標語西班牙語，讀者母語繁體中文（台灣用法，
獨立原生撰寫，未參照、未轉換簡體中文版）。8版、150題、A2–B2。
未發布：不 insert、不 commit、不 push。建構者自校本，不自認證 FINAL。

## Spec / 內容

- 報頭配對徽章：「西班牙語正文　繁體中文講解 — 給繁體中文讀者的版本」；
  頁腳「正文西班牙語　講解繁體中文」、「第n版／共8版」。
- 練習150題：版別10/18/18/18/18/18/12/38；級別A2 43、B1 79、B2 28；
  題型完成句子51、單選52、詞彙配對12、句型轉換9、判斷對錯4、
  克漏字單選13、造句4、翻譯4、寫作1。P8範文83詞，答案最小字級10.12pt，
  末行 baseline y=2550.38px，頁腳線2596，間距45.62px。
- 內容同核心：P1三王花車遊行（週二5日18:00馬德里）、P2國王餅與開學、
  P3 Alcoy最古老遊行、P4國王盃十六強與Liga第19輪、P5寫信與退換貨、
  P6 El Niño彩券與折扣數字、P7 ir a+不定詞／carroza等／aunque、para que
  +虛擬式、本週單字carroza、範例信與披露、佳句8句逐字摘自本期、VOL.12預告、
  P8綜合評估與全部答案。圖片同核心授權（P1 Velázquez PD、P3 Alcoy CC0、
  P5編輯部線描、P7/P8 PD），無新增圖片。
- 詞條均帶繁體釋義（如 carroza 花車、tique 收據、décimo 十分之一張彩券、
  precio anterior 先前價格）；台灣用語：週、遊行、開學、收據、兌換券、彩券。

## TO-FILL（11處，原樣保留）

1. P1遊行出席與天氣（1月5日晚，市政來源）。
2. P3 Alcoy氛圍與出席（1月5日晚）。
3. P4國王盃十六強（1月5–7日）與Liga第19輪（1月8–10日）比分，共6處。
4. P6 El Niño中獎號碼（1月6日12:00後官方名單）與折扣季確認日期／首日
   銷售（1月7日起），共3處。

## 核心身分（fan-out 證明）

- 核心四SHA建構前後核對一致：text be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976
  （51,131B）；print 7d568f062ac854a046e6f0ce35e160c4200fa408951fe53d80b711de6c41b89c
  （2,474,576B）；web ae987e3ee205de049491b3068f9194dc4b92853603321b744eade2a43e8639d7
  （702,615B）；ABSTRACT e0fb7a23968bf71b0fec0801b5ee0614e6a7089e4d9b0f52843b6093cd8a2783（244B）。
- freeze baseline：核心8/8 SVG byte-identical。freeze diff rc=0：新增CJK
  1,109字（繁體講解層；--strict-cjk 不適用於中文講解版，核心講解為簡體）、
  新增拉丁串22全為重排碎片（日期去空格、註解換行），逐串裁定無核心改動。
- 登記表與核心：級別／版別全同；key差異僅137、138（翻譯範文繁體）與
  150（開放題註記繁體）；139、140題幹繁體、西語key不變。
- p8 extract 150/150；compare CLEAN，missing=[]、extra_count=0、keydiff=[137,138]。
- 本週佳句8句各在正文與P7出現（carta句另為138題幹），8/8。

## Build / repro

```
# scratch 副本構建（不在版目錄跑 run.py / render.py）
SCR=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-es-zh-tw
cp -r <edition>/assets <edition>/*.py $SCR/build/
cd $SCR/build && /home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python $SCR/export_text.py $SCR/build 2027-w01-es-zh-tw
sh $SCR/render_driver.sh   # 記憶體門 available>=500MB + 原子 mkdir render.lock.d + owner.txt，只釋自有鎖
# 成品 svg/cards/PDF/text 複製回版目錄後跑門（見下）
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2027-w01/core-es --core-svg production/2027-w01/core-es/svg --out $SCR/freeze-base
tools/venv/bin/python tools/freeze.py diff --core-svg production/2027-w01/core-es/svg --edition-svg production/2027-w01/2027-w01-es-zh-tw/svg --json $SCR/freeze-diff.json
tools/venv/bin/python tools/p8.py extract --p8 production/2027-w01/2027-w01-es-zh-tw/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2027-w01/core-es/svg/p8-ejercicios.svg --edition-p8 production/2027-w01/2027-w01-es-zh-tw/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2027-w01/2027-w01-es-zh-tw/svg --core production/2027-w01/core-es/svg --json $SCR/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2027-w01/2027-w01-es-zh-tw --json-dir $SCR
tools/venv/bin/python tools/spill_sweep.py production/2027-w01/2027-w01-es-zh-tw --json-dir $SCR
tools/venv/bin/python tools/style_check.py production/2027-w01/2027-w01-es-zh-tw/La-Lucerna-VOL11-es-zh-tw.pdf production/2027-w01/2027-w01-es-zh-tw/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2027-w01/2027-w01-es-zh-tw
pdftotext La-Lucerna-VOL11-es-zh-tw.pdf print.txt; pdftotext La-Lucerna-VOL11-es-zh-tw-web.pdf web.txt  # byte-identical
```
Scratch：build_map.py（282條）、map.json、apply_map.py（兩階段計數核驗）、
fix1.py、fix2.py、export_text.py、render_driver.sh、登記表、log與門JSON。

## Measurements

- run.py（scratch）：零 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；MODELO 83。
  flow P1-headline 1715/1828、P2-feature 1535/1540、P3-main 1537/1560、
  P4-main 970/1080、P4-ex col3 y=1865、P5-main 1373/1560、P6-main 1322/1540、
  P6-ex 2434/2580、P7 1388/1355/1477、P8-ex 941/1252、P8-keys 2396/2560。
- occlusion：陽性對照OK，0 flags，NEW vs core 0。boxtitle：48 titles、
  385 body lines、0 DEFECT。spill：38 boxes、162 candidates、0 SPILL。
- style_check rc=0：8頁、紙色#fbfaf6、徽章141錯配0、CJK可見字元455；
  字級下限 p1/p3/p5/p7 11.62pt、p2/p4/p6 12.75pt、p8 10.12pt。
  pdf_edge_scan：8頁、0 TOUCH、0 NEAR。checks.py PASS（徽章x1、頁腳x8、
  TO-FILL 11、簡體專用字0、ABSTRACT單行無ASCII雙引號）。
- 字體 pdffonts：Newsreader + UnifrakturMaguntia + Noto Serif/Sans CJK TC
  （print為CJKtc、web為Lucerna*TC子集），無SC面。
- pdftotext print/web逐位元組一致，52,284B。
- print La-Lucerna-VOL11-es-zh-tw.pdf：2,559,474B，sha256
  6a66e1f54c3fb27d8f02d7f5447694a23dcefe58f2ffe3494bc089bcd1056d60
- web La-Lucerna-VOL11-es-zh-tw-web.pdf：834,694B，sha256
  b4ec061372161e6fbc622a52a93001130ff3ef7b7165b6f594d8a2b64b47e150
- text 2027-w01-es-zh-tw.text.md：51,561B，sha256
  dd837bfb20485fc478e08ca5d85d7cb9b7439a83e3f99d91e13745349b615078
- ABSTRACT.txt：326B繁體單行，sha256
  ac6d961b137f47e60825f9a25c3708ccc11447a82ce301258700161ec76939ea
- SVG sha256：p1 ab989865bac9dd75745c5deaea3b2631f0a6ea34172bbf76057151207d370050；
  p2 f3828c3c1b270e9d757fd8ca2f001222e0936614f1aecfdeb1f2edb224d0110a；
  p3 1279e6280418c83b6295643a72c4e9b126ed31a3db8a5eed0c36d7d6c690b93f；
  p4 4bdb978dbd04374c8306115ec9cb1eb584fc65ef8645285205465827a100499f；
  p5 63ca536b6e0ac1debaf6382744a10b5ae7afa7d93817e8cdc9872f6b8562d836；
  p6 cf53b9ebd4e6a63818f8b2ae6ce993b09d24ebf9d36647d6c3a1c98f6e1677c8；
  p7 d3742c5a8a201fc365bcd3b29f1c16f5bc9c508d440c4c734dadd2b4c1fd76e8；
  p8 ab4056496ab8e81100ebfd612275391d99f184121dc81353a9aa63293d4239fe。
- 渲染鎖：2026-12-28T20:27:46Z取得（avail 2,484MB），rc=0釋自有鎖；
  fix2後20:31:38Z重渲（avail 2,142MB），rc=0釋自有鎖。

## Proofread record

建構者自校一輪見 proofread-round1.md（P2溢出與P5/P2註解2項已修、重渲、
全門重跑、8卡全看）。不自認證 FINAL，待獨立校對。
