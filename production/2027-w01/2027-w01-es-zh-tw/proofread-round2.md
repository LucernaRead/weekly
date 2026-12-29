FINAL — 2027-w01 es-zh-tw VOL.11 獨立校對 round 2，整輪零問題（TO-FILL 11處設計內不阻塞）。

## 範圍與方法
- 讀 brief-proofreader.md、SOP 全文、WEEKLY-KIT、FIX/SYNC-LOG、round1、trend-es、w53-promises es條。
- text.md 全文逐版精讀（西語拼寫/重音/性數/變位/標點 + 繁體講解層逐項對正文）；150題逐題對題面/原文/圖表複核；8卡逐版目檢；機械門自跑（scratch: hidden_files/w01/scratch-proof-es-zh-tw-r2）；未改檔、未發布、未 git，run.py 未在版目錄跑。

## 文本與答案
- 西語核心無誤：重音（cabalgata/roscón/décimo）、變位（voy/vas/va/vamos/vais/van、saldrá/veremos/llegarán/habrá、llueva/puedas/vean）、性數配合、¿¡標點、無重複詞/截斷句；目錄頁碼、跨版引用（P.4/6、答案第8版）、徽章與頁腳配對可見。
- 150題編號連續、版別10/18/18/18/18/18/12/38、答案逐題正確（含配對25–28/52–55/141–144、比較級56–59、完成式60–64、判斷79–82、翻譯137–140繁體題幹/key對應）；範文83詞（80–100內）。
- 數字驗算：頭獎200,000−20%×160,000=168,000、二獎75,000−20%×35,000=68,000、三獎免稅；55×100,000 billetes×200€×70%=770M；precio anterior例64€；圖表條長與標籤相符，練習例已標明。
- 講解層全繁體台灣用法（週/遊行/開學/收據/兌換券/彩券/行事曆/實體店/線上），簡體專用字掃描0，未參 zh-cn；詞條均帶繁體釋義（carroza花車、tique收據、décimo十分之一張彩券、precio anterior先前價格等）且註詞皆真實出現於正文；數字無空格（1月5日週二、第1版／共8版）。

## 事實與日期（新查）
- date -d Europe/Madrid：2027-01-04週一至01-10週日、01-11週一，與刊期/星期全合。
- Alcoy 1866文獻/1885持續/1914大雪停辦/1924 Bando、Igualada 1895、Granada 1912：BOE-A-2011-3415及新查來源合。
- El Niño 1月6日12:00（Canarias 11:00）、décimo 20€、55 series、37,922獎/serie、三reintegro、40,000€免稅、兌獎三個月：2027官方獎金方案報導合；Copa 5–7日八場、Liga J19 8–11日、rebajas無官方日期（2012起）/precio anterior 30天、開學7/8/11三批：與 trend-es 來源合。
- 承諾兌現：cabalgata 1-5、Reyes/El Niño 1-6、rebajas 1-7正面報道；讀者來信無真實來信，範例信已披露並順延VOL.12，下期預告已印。

## 圖與版面（8卡全看）
- 無溢出/重疊/壓頁腳；P1 Velázquez 1619 PD、P3 Alcoy Zarateman CC0、P5編輯部線描（已標非照片）、P7/P8 PD，圖注與圖相符、出處齊。
- kinsoku孤行（P4「。」、P5「）/（」、P7「，」行首）與核心 FINAL 卡逐處相同，屬繼承版面，保留不改西語核心串；CJK↔Latin交界無吃空格缺陷（詞條格式同核心）。

## 機械門（自跑，全綠）
- occlusion_audit 陽性對照OK、0 flags、NEW vs core 0；boxtitle 48 titles/385 lines/0 DEFECT；spill 38 boxes/0 SPILL；style_check rc0（8頁、紙色#fbfaf6、徽章141錯配0、P8最小10.12pt）；pdf_edge_scan 8頁0 TOUCH/0 NEAR。
- p8 extract 150/150；compare CLEAN missing=[] extra=0 keydiff=[137,138]（翻譯範文繁體，設計內）。
- freeze diff rc0：新增CJK 1,109（繁體講解層）、新增拉丁串22逐串裁定為重排碎片（日期去空格/註解換行尾空格），無核心西語改動；核心四SHA未動。
- pdffonts：Newsreader+UnifrakturMaguntia+Noto Serif/Sans CJK TC（print CJKtc、web Lucerna*TC子集），無SC面；pdftotext print/web逐位元組一致52,284B，兩PDF各8頁1462.5×2025pt。

## TO-FILL 與四SHA（自算，與KIT一致）
- TO-FILL 11處與KIT清單一致（P1×1、P3×1、P4×6、P6×3），無答案依賴。
- text dd837bfb20485fc478e08ca5d85d7cb9b7439a83e3f99d91e13745349b615078（51,561B）
- print 6a66e1f54c3fb27d8f02d7f5447694a23dcefe58f2ffe3494bc089bcd1056d60（2,559,474B，CJK子集成本已裁決接受、不入倉）
- web b4ec061372161e6fbc622a52a93001130ff3ef7b7165b6f594d8a2b64b47e150（834,694B）
- ABSTRACT ac6d961b137f47e60825f9a25c3708ccc11447a82ce301258700161ec76939ea（326B繁體單行、無ASCII雙引號，含VOL.11/150題/A2–B2/刊期）
- 核心 es text be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976（51,131B）核對一致；SVG 8張SHA與KIT一致。

結論：FINAL，零問題。未發布、不 git。
