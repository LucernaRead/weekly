# FIX-LOG — 2027-w01-pt-zh-tw（VOL.11）

## 2026-12-28 修 round2 1 處（P7 行首標點）
- 問題：P7 B1 橋（O PRETÉRITO PERFEITO 講解）「有日期的過去，用
  pretérito perfeito：eliminou、fechou、diplomou、foi、trouxe。
  日期總是跟著一起出現。」斷行後「。」落行首（SVG p7 x=538.5
  y=752.43）。
- 改動：content7.py:34 講解層 1 字，改為「…foi、trouxe 等。日期
  總是跟著一起出現。」；斷行變為「等。日期總是跟著一起出現。」整行，
  例詞全保留。核心層逐字不動（core text
  4cbf72c8a973addb6939018d2a0f506623b87ab11188a99a2b562dc56597f71d
  自算一致）；繁體台灣用法，未參 zh-cn；TO-FILL 14 原樣。
- 構建：scratch-fix-pt-zh-tw 拷源構建，run.py TOTAL 150 零警告；
  渲染鎖前台輪詢取得（2026-12-28T21:01:53Z avail 1916MB ≥500MB，
  owner 驗自有後釋放，未碰他人鎖）；render + webpdf + flate q80 +
  font_dedup（print）。
- 整輪自校（修後）：8 版可見文本逐版精讀、150 答案逐題對題面/正文/
  圖表復核、日期星期 date -d（America/Sao_Paulo）核驗、8 卡逐版
  看圖（P7 目視確認「等。」行首、無「。」行首）、ABSTRACT 繁體
  單行無 ASCII 雙引號。零新問題。不自認證 FINAL，待獨立校對。
- 門：freeze baseline 8/8、diff 新增 CJK 2,892（+「等」）、Latin 325；
  p8 CLEAN 150/150；occlusion 0 flags（自檢 6/6，NEW vs core 0）；
  boxtitle 20 題 0 DEFECT；spill 31 框 0 SPILL；pdftotext
  print=web=50,093 B 逐字節一致；兩 PDF 8 頁 1462.5×2025pt；
  pdffonts 僅 TC 無 SC，emb/sub/uni 全 yes；渲染差 vs raw
  print 0.000128 / web 0.000482（≤0.0005）；全版行首標點複掃
  0 命中；簡體專用字掃描 0。
- 新四 SHA：
  - text 49,604 B · cda24806c922f982955afc5547e60d672c9bf15f13668f3e1b322229e7ce5192
  - print 974,268 B · 8ec102a6283365141c405fd5c2d24c8feda177cc05fa715e3e7f000a63a32924
  - web 788,920 B · 9693c94f1b3d2c538a625c4d362af6fa63ebc3e4f877f1111311c6ed52804cf5
  - ABSTRACT 428 B · 602489f3f524d85f6100d9a51ef506ecf080f0dc8513f980b43b9293286ff36c（未變）
- 未發布、未 git、未動 index.json。
