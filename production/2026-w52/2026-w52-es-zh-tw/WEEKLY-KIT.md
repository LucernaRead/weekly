# WEEKLY-KIT — 2026-w52-es-zh-tw（VOL.9，刊期 2026-12-21–2026-12-27）

西班牙語正文（core-es 凍結）+ 繁體中文講解（臺灣用語，原生撰寫，簡繁獨立，
未由任何簡體版轉換）。報頭配對標示「正文西班牙語　講解繁體中文」，
頁尾同標示 +「第{n}頁／共8頁」。

## 核心
core-es FINAL（獨立校對第 3 輪零問題，proofread-round3-independent.md）。
核心四 SHA 與核心 KIT §9 一致（takeover 時實測）：
text `57d9c792bc17a8eaffed6ba498c9e71b91292115230386fb1b37d2d1b20ede5f`；
print `b0b9ba23aa110bccb6ee51c4ec0d2f7c37c8cfc45970235587d2abbd894a9c57`；
web `be76b5d67fc5e7172164686d1b8d77dd6e0e96989926e2cd90f0a84ef2927e86`；
ABSTRACT `4d55d5eb1ba4064da3cf2415c33486a6e30af5c0bc7538f3248f7e995a1ae988`。
TO-FILL 10 處與核心一致（核心 KIT §6 清單 1–8，P4 同組 3 處）；
29-N 宣告不填席位（P6 明示截稿時未完成、無黨派席位數字）。

## Build / repro commands
```sh
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-es-zh-tw
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
# 渲染：available ≥500MB + 原子 mkdir /home/hatch/workspace/weekly-git/tools/render.lock.d
# 寫 owner.txt，只釋放自己的鎖；render.py 出 cards PNG + print PDF + webpdf web PDF，
# 再 flate_to_jpeg q80 兩 PDF 原地壓圖
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w52/core-es --core-svg production/2026-w52/core-es/svg --out <scratch>/freeze
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w52/core-es/svg --edition-svg production/2026-w52/2026-w52-es-zh-tw/svg --json <scratch>/freeze-diff-final.json
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w52/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w52/2026-w52-es-zh-tw/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w52/2026-w52-es-zh-tw/svg --json <scratch>/occlusion-final.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w52/2026-w52-es-zh-tw --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2026-w52/2026-w52-es-zh-tw --json-dir <scratch>
tools/venv/bin/python tools/style_check.py production/2026-w52/2026-w52-es-zh-tw/La-Lucerna-VOL9-es-zh-tw.pdf production/2026-w52/2026-w52-es-zh-tw/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2026-w52/2026-w52-es-zh-tw
```
Scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-es-zh-tw/`
（translations.py、apply_map.py、export_text.py、renderdiff.py、gate logs/JSON）。

## Measurements（實測）
- run.py：零 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150（A2 48 / B1 74 / B2 28；
  分頁 10/18/18/18/18/18/12/38）；MODELO 89 詞。
- freeze diff：新增 CJK 1,352 字（繁中講解層）；新增 Latin 36 串（décimo 限定引詞）逐條裁定為
  講解層內引西語詞（corazón / el parón / cuando×2）與 P8 答案簡析前綴
  （題號+鍵+西語片段，後接繁中），非核心層改動；正文凍結。
- p8.py compare：core 150 / edition 150，status CLEAN，missing=[]，
  extra=0，keydiff=[137,138]（翻譯題鍵為繁中，預期）。
- occlusion_audit：陽性對照自檢 OK，**0 flags**。
- boxtitle_check：47 titles / 491 body lines，0 DEFECT / 0 OBSERVE。
- spill_sweep：38 boxes，0 SPILL（179 OBSERVE）。
- style_check：8 頁；P8 最小字 10.12pt，其餘 11.62–12.75pt；徽章 138
  （A2 42 / B1 71 / B2 25）錯配 0；紙色 #fbfaf6；palette 外色為 moth 自帶
  + 繼承色，同核心。
- pdf_edge_scan：8 頁 clean，0 TOUCH / 0 NEAR。
- 字體：pdffonts 雙層齊全——Newsreader（拉丁核心層）+ Noto Serif/Sans
  CJK TC（繁中講解層，TC 面）+ UnifrakturMaguntia（刊頭）；web 版
  Lucerna* 子集改名（LucernaNotoSerifCJKTC / LucernaNotoSansCJKTC）。
- web 壓圖：flate_to_jpeg q80，995,550→858,280 B；與未壓 fat web 逐頁
  渲染差 worst 0.000150 ≤0.0005；文字層逐字節不變。
- pdftotext：print 與 web 均 54,528 字節，cmp 逐字節一致。
- print PDF `La-Lucerna-VOL9-es-zh-tw.pdf`：2,525,964 B，8 頁
  （JPEG 直通已壓；體積主因 CairoSVG 逐頁嵌入 CJK 字體子集，同核心記錄）。
- web PDF `La-Lucerna-VOL9-es-zh-tw-web.pdf`：858,280 B，8 頁，文字層 54,528 B。
- text `2026-w52-es-zh-tw.text.md`：54,209 B（SVG 可見文本源序匯出）。
- ABSTRACT.txt：358 B，繁體中文單行，無 ASCII 雙引號。
- SHA-256：text `292ff76bda0082f410358b6539fef3ee834f744cd1e30db538dd30b380d12f65`；
  print `4fdceee0046b82a424f3937fc7f2c4d5e5534a16631875c946ab67e00e5a312c`；
  web `53728ce2349b04512e4248c3db4a838be8e33f3047f4a502338619c97adcaad2`；
  ABSTRACT `83901814da2ed082a10086894d9ff2bbdbc053d3ceea06a3d02f3e55af8e1440`。

## Proofread record
見 `proofread-round1.md`（構建者自校一輪）。不自認證 FINAL，
獨立校對由協調員另派。未 insert／commit／push。

## Fix round1（PROOFREAD-ROUND1 NOT FINAL 四組，takeover 續完）
- décimo 全版限定：完整彩券的十分之一份額／每張 décimo（P1/P3/P6/P7/P8 答案3/4/87/145/146 等）；And-you/PARA SEGUIR 補 en español、第7頁刊登承諾、三詞寄編輯部；presidir 改第一輪當選主席需要176票；P2 冒號行首、P5 配件）/二輯）/孤句號斷行已修。
- 重渲 print+web q80+8卡，門禁全綠（見回報）；不自認證 FINAL，待獨立校對 round2。

## Fix round2（獨立校對 round2 NOT FINAL：4 處 CJK kinsoku 標點行首）
- P3 ¿Y TÚ? 繁中重排：25日市集/電影問句提前，décimo（十分之一份額）限定與
  用西班牙語寫兩句不丟；P5 PARA SEGUIR「繼續探索」縮為「探索」，禮物清單
  （新的、二手的、分享的各一）不丟；P7 A2 注「動詞原形」縮為「原形」，
  ；tener→tendré 隨前行；P7 CARTAS「截稿時」縮為「截稿」，來信披露完整、
  VOL.10 不斷行。西語凍結未動。
- 全版 SVG 行首標點掃（欄/框左緣 x）：CJK kinsoku 行首 0；餘 7 處為西語
  核心選項分隔「·」/% 續行，凍結不動。
- 重渲 print+web q80+8 卡（渲染鎖原子 claim，avail 1056MB，只釋自鎖）；
  門禁：150 題（A2 48/B1 74/B2 28）、freeze 新增 CJK 1,352/Latin 36、
  p8 CLEAN keydiff=[137,138]、occlusion 0、boxtitle 47/491 0 DEFECT、
  spill 38 框 0 SPILL、edge 8 頁 0 TOUCH/NEAR、pdftotext print=web
  54,528 B 逐字節一致、web q80 diff worst 0.000150 ≤0.0005（q80，未用 q85）。
- 詳見 FIX-ROUND2.md；不自認證 FINAL，待獨立校對 round3。未 insert/commit/push。
