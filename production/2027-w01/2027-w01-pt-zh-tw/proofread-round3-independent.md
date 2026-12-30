FINAL — 整轮零问题（行首标点修复后 round3 全轮重校）。
# 獨立校對 round 3 — 2027-w01-pt-zh-tw（VOL.11，刊期 2027-01-04–01-10）
範圍：SOP+brief 全文；8 版可見文本逐版精讀；150 答案逐題對題面/正文/
圖表復核；日期星期 date -d（America/Sao_Paulo）；8 卡逐版看圖；機械門自跑。
## 四 SHA 自算（與派單/KIT 逐字一致）
- text 49,604 B cda24806c922f982955afc5547e60d672c9bf15f13668f3e1b322229e7ce5192
- print 974,268 B 8ec102a6283365141c405fd5c2d24c8feda177cc05fa715e3e7f000a63a32924
- web 788,920 B 9693c94f1b3d2c538a625c4d362af6fa63ebc3e4f877f1111311c6ed52804cf5
- ABSTRACT 428 B 602489f3f524d85f6100d9a51ef506ecf080f0dc8513f980b43b9293286ff36c
- core-pt text 4cbf72c8a973addb6939018d2a0f506623b87ab11188a99a2b562dc56597f71d 一致

## 重點複核（round2 唯一問題）
- P7 B1 橋改句「…foi、trouxe 等。日期總是跟著一起出現。」SVG 節點
  x=538.5 y=752.4 整行以「等。」起行，p7 卡目視確認，無「。」行首。
- 全冊行首標點複掃：8 SVG 重組 1,523 視覺行段，行首收尾標點
  （。！？；：、）」』等）0 命中。
## 零問題項
- 講解層全繁體台灣用法（準決賽/十二碼/國定假日/素人/首播/特賣/工時/
  虛擬式/州長），簡體專用字掃描 0、無大陸詞彙混入；詞條 25+橋均帶繁體
  釋義且詞真在正文（rumor 在 P4）；家具/徽章/頁腳/頁碼繁體，徽章 P1
  可見；無他語講解殘留（配對定義/金句釋義行葡語為核心層）。
- 核心葡語未動（core SHA 一致，freeze diff 新增 CJK 2,892=繁體講解層、
  Latin 325 碎片）；TO-FILL 14 處與 KIT 清單一致、原樣保留、無答案依賴，
  設計內不阻塞 FINAL。
- 答案 1–150 連續無缺重，逐題復核全對（51,79−48,21=3,58、合計 100%、
  裙 −63,9%≈63%、工資 +122≈7,5%、Copinha 32×6=192、範文實數 80 詞）；
  目錄/跨版引用/頁碼/級別徽章一致；日期星期 1/4一…1/10日、1/11一、
  1/18一、2/1一、3/19五與正文一致。
- 圖 6 張 PD/CC0 繁體圖注與圖相符、出處行不動；8 卡無溢出/重疊/壓
  頁腳/豆腐；ABSTRACT 繁體單行無 ASCII 雙引號，事實只取本期，含
  VOL.11、A2–B2、150 練習。

## 機械門（自跑，tools/venv）
- occlusion_audit：自檢 6/6，0 flags，NEW vs core 0。
- boxtitle_check：20 題 0 DEFECT；spill_sweep：31 框 0 SPILL。
- p8 compare：CLEAN 150/150 missing=[] extra=0 keydiff=[]。
- freeze diff：新增 CJK 2,892（+「等」）、Latin 325，與 KIT 一致。
- pdftotext print=web=50,093 B 逐字節一致（cmp）；兩 PDF 8 頁
  1462.5×2025pt；pdffonts 僅 Noto Serif/Sans CJK TC，無 SC，
  emb/sub/uni 全 yes；CJK↔Latin 交界無吃空格（目視 P1/P7/P8）。
未發布、未 git、未改任何版文件（僅本報告）。
