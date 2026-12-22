FINAL
# W53 ja-zh-tw 獨立校對 round2（新派、懷疑視角；只報告，未改未發布）

- JP+TC雙層：SVG faces Newsreader2018/SerifJP1555/SansJP387/SerifTC339/SansTC328/Unifraktur1；SC/KR runs0、TC runs內kana0；pdffonts print/web僅JP+TC（無SC/KR）；逐頁kana multiset與core-ja P1–P8全等（599/770/687/745/708/606/610/654），JP core逐字凍結（P4開/幕跨行+TC開幕裁定正常）。
- 繁體原生：TC runs簡體專用探針{}（命中手/拜/僧/候/企/用/捐/果/算/表/名/申/少/估皆繁簡同形）；譯註/題型/150答案注/abstract台灣用語（驛傳/壓歲錢/紅白歌合戰/唱片大賞/四強賽/日圓/週一/開工/受詞/範例）全量讀畢無簡體殘留。
- kinsoku：ja-core-checks KINSOKU []（0）；golden PHRASE=1×8；VOL.10=10、VOL.9=0。
- freeze：diff added CJK841（TC講解層）、added Latin0；限定來源半句`來源與日期見各篇，非精確統計`在P1趨勢框保留（text.md/PDF各1），JTB預測≠實績等hedge保留。
- .text.md完整：38,772B、1105行、8頁齊；內部語義grep（serif/sans/Noto/Newsreader/Unifraktur/saved,/exercises so far/TOTAL exercises/MODEL words/flow[/SOP/proofread/lint/scratch/色碼）全0；連續重複行0。
- P8：p8 compare CLEAN，core/edition noted各150/150，missing=[] extra=0，keydiff[137,138,140]僅翻譯鍵；registry 150列n=1..150連續、note全非空，答案逐題對題面/原文核畢。
- occlusion：selftest OK，0 flags，NEW vs core 0。
- TO-FILL：6（SVG/text.md/PDF提取一致，與KIT清單一致，設計內待賽後填）。
- 8頁看圖：P1–P8全幅目檢無溢出/重疊/壓頁腳，圖注相符（麥克風P1/御節P2/清水寺P3/東京塔P8，CC0出處在），徽章/頁腳配對可見。
- run.py未在版目錄跑（僅讀SVG/PDF/text；機械門輸出在scratch-proof-ja-zh-tw-r2/qc/，檔名無f前綴）。
- abstract：317B單行、無ASCII雙引號，繁體原生，含VOL.10/A2至B2/練習150題/繁體中文講解，合規。
- excerpt逐字：`箱根駅伝の往路は、1月2日に行われます。朝8時に東京の大手町を出て、箱根の芦ノ湖まで走ります。`與已發ja-en frontmatter及core P1正文逐字一致。
- 日期星期：TZ=Asia/Tokyo date -d核12/18–1/11全部與印刷一致；PDF print/web各8頁1462.5×2025pt，pdftotext各49,623B逐字節相同。
- 四SHA（與KIT一致）：text 38,772B `688699f01debfc55e5ec923f64fb467ab1c709cfc9ff32d81d303e614ef4f280`；print 997,436B `c39c4c3b215d20021284822e6e379aa8d17be62455c93735efe8169f3c90a761`；web 1,891,013B `7a3a20258d874beadcf8b87435e1c08cc163fd4b0c4ba5f675576d12d48139d6`；ABSTRACT 317B `90c3f7360130805295171426d7a4f0a24bcb2c44933cc138a958eae828f21798`。core四SHA複算亦與core KIT一致未變。
- 問題：0。
