# proofread-round4-independent — 2026-w52-en-zh-tw

FINAL

整輪全量復驗零問題（不只 Q50）。只讀校對，未 insert/commit/push。

## 範圍
- 讀 SOP、倉 AGENTS、通用校對 brief、WEEKLY-KIT、FIX-round3、自校 proofread-round1。
- text.md 與 core-en 逐行 diff：247 處替換全審；其餘英語凍結逐字同（含 P8 閱讀/範文/金句/TO-FILL 盒文）。
- 講解層繁中原生、台灣用語；無簡體字形/大陸用語/簡繁互譯痕跡；專名漢譯音形符（Q50 Tom Latham=拉瑟姆，text:1175、content34.py:128；全版無「拉森」）。
- 核心口徑：Boxing Day 英/澳/紐/加四國、無美國 lead、2026 無 Ashes（僅否定句）、Boxing Day Test 澳洲對紐西蘭。
- 150 題連續、A2 60/B1 68/B2 22、分版 10/17/18/18/18/18/12/39、MODEL 90 詞；答案 key 與核心僅 Q150 標籤譯文不同，keydiff=[150]。
- TO-FILL 7（T1×2、T2×2、T3/T4、T5、T6）與核心逐字同；日期星期 date -d 核（12/21 Mon、12/25 Fri、12/26 Sat、12/28 Mon、12/31 Thu、1/3 Sun）。
- 來信披露齊：編輯示例、無真實來信、姓名城市自願、VOL.10 起刊；最佳短評/作文刊 VOL.10；下期新主題齊。VOL.9/VOL.10 不斷行。
- text.md 首行含 The Lucerna 英語週報 VOL.9 與主題；匯出 stub/練習標籤繁中；框題齊；header 與核心欄一致。
- ABSTRACT 繁中單行、無 ASCII 雙引號、事實與本期符。

## 機械門（自跑）
- freeze diff rc=0：added CJK 2,008、added Latin 106，與 KIT 同。
- p8 compare CLEAN：75=75、missing=[]、extra=0、keydiff=[150]。
- occlusion_audit selftest OK、0 flags（vs core NEW 0）；boxtitle 22/247/0/0/0；spill 36 盒/151/0 SPILL。
- pdffonts print/web 僅 Noto Serif/Sans CJK TC、無 SC；SVG TC>0、SC=0。
- 8 卡逐張目檢：徽章/頁腳不壓圖、右緣不觸邊、CJK↔Latin 無重疊、圖注出處齊；P1 TO-FILL「】」孤行與 core-en 凍結版同，非問題。
- print/web 各 8 頁；pdftotext 均 45,114 B 逐位元組同；壓圖 q80（KIT 實測 diff print max 0.000181、web max 0.000279 ≤0.0005，未用 q85）；Q50 註不在 SVG/PDF，print/web 不重渲不陳舊。

## 四 SHA（實測，與派單/KIT 一致）
- text `1f9792899cdaa0291efad8be5bdea43e3fd8e2235383bdd4828107225ebc4f43` 55,279 B
- print q80 `02528837c1986e7385dc06a42cfdb0f65d367602a2c314f917e21617c9e18d13` 1,917,602 B
- web q80 `f9bc65cc77f0184cf9306cc8a6e5ccb2aa68ce8a4b308f336ab8c5755874805a` 742,902 B
- ABSTRACT `32f3df96852fcef61940a7c23d81d898999960790a47f8234e6b649a5d113f6f` 399 B

結論：FINAL，零問題。
