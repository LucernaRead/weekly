NOT FINAL — 1 處問題（P7 行首標點），其餘全量零問題。
# 獨立校對 round 2 — 2027-w01-pt-zh-tw（VOL.11，刊期 2027-01-04–01-10）
範圍：SOP+brief 全文；8 版可見文本逐版精讀；150 答案逐題對題面/正文/圖表
復核；事實日期對 trend-pt + date -d（America/Sao_Paulo：1/4一…1/10日、
1/11一、1/18一、2/1一、3/19五，與正文一致）；8 卡逐版看圖；機械門自跑。

## 問題清單（1）
1. P7 B1 橋（O PRETÉRITO PERFEITO 講解）第二視覺行行首標點：
   原文「有日期的過去，用 pretérito perfeito：eliminou、fechou、
   diplomou、foi、trouxe。日期總是跟著一起出現。」斷行後「。」落
   下一行行首（SVG p7 x=538.5 y=752.43 節點「。日期總是跟著一起
   出現。」；p7 卡目視確認）。應改寫字句使「。」不落行首（如縮短
   例詞列或改句），重建重渲後整輪再校。同類掃描全版僅此 1 處
   （P8 x=1490.9「」。」為行中碎片，非行首）。

## 零問題項
- 講解層繁體台灣用法（準決賽/十二碼/國定假日/素人/首播/特賣/工時/
  虛擬式），未參 zh-cn；簡體專用字掃描 0；詞條 25+橋均帶繁體釋義且
  詞真在正文（rumor 在 P4）；家具/徽章/頁腳/頁碼繁體，徽章 P1 可見；
  無他語講解殘留（配對定義/金句釋義行葡語為核心層，同核心）。
- 核心葡語未動：core text 4cbf72c8…f71d 自算一致；與核心逐行差分，
  缺失行全為講解/家具/圖注/題幹說明/答案講解，文章標題題幹選項範文
  逐字在版；TO-FILL 14 處與 KIT 清單一致、原樣保留、無答案依賴。
- 答案 1–150 連續無缺重，逐題復核全對（51,79−48,21=3,58、合計
  100%、工資 +122≈7,5%、Copinha 32×6=192、範文實數 80 詞）；
  目錄/跨版引用/頁碼/級別徽章一致；圖 6 張 PD/CC0 繁體圖注與圖相符，
  出處行不動；8 卡無溢出/重疊/壓頁腳/豆腐。
- ABSTRACT 繁體單行、無 ASCII 雙引號，事實只取本期（開學/轉會/就職/
  三王節/聯賽盃/BBB/ENEM/青年盃），含刊名 VOL.11、A2–B2、150 練習。

## 機械門（自跑，tools/venv）
- occlusion_audit：自檢 6/6，0 flags，NEW vs core 0。
- boxtitle_check：20 題 0 DEFECT；spill_sweep：31 框 0 SPILL。
- p8 compare：CLEAN 150/150 missing=[] extra=0 keydiff=[]。
- freeze diff：新增 CJK 2,891（繁體講解層）、Latin 325 碎片，與 KIT 一致。
- pdftotext print=web=50,090 B 逐字節一致（cmp）；兩 PDF 8 頁
  1462.5×2025pt；pdffonts 僅 Noto Serif/Sans CJK TC，無 SC，
  emb/sub/uni 全 yes；CJK↔Latin 交界無吃空格（目視 P1/P7/P8）。
## 四 SHA 自算（與 KIT/派單一致）
- text 49,601 B 4cd99a7f2e76e963644bd3e68ed74bd3afe30e3ab4e159a6830daad2693b39a8
- print 973,705 B 261259d3ec7415b3e9afbd43835436974dc196845aed454e0c02ed55b72c8bd4
- web 788,666 B 31b4a39ba56cbd74bd5a468ee593dff03746e246a2c24871c1619aa22935edb7
- ABSTRACT 428 B 602489f3f524d85f6100d9a51ef506ecf080f0dc8513f980b43b9293286ff36c
未發布、未 git、未改任何版文件（僅本報告）。
