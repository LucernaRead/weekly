FINAL — 2026-w53-it-zh-tw 独立校对 round2，整轮零问题（TO-FILL 11 为核心既定占位，非缺陷）。

- P7 两触发语：«spero che»×6、«è bello che»×2 全在（P7 Nota + 105–108）。
- 繁體原生：簡體-only 探針 text.md/ABSTRACT 排除共用字里/雪后 = {}；講解層繁體（臺灣用法），無簡體殘留。
- TC 非 TC 0：pdffonts print/web 僅 Noto Sans/Serif CJK TC + Newsreader + UnifrakturMaguntia，無 SC/JP/KR。
- kinsoku 0：8 SVG 視覺行掃描 0 hits / 0 flagged lines。
- freeze 限定：diff core→版 added CJK 2,619（繁體講解層）、added Latin 298 全為 CJK 邊界碎片/數字/家具，長 Latin 新增 0；removed 僅義文講解/圖注/家具 + P8 注重排，無核心正文遺失。
- .text.md 完整 grep 0：2,518 行；serif/sans 獨行、hex、字體名、saved/TOTAL/MODEL/flow[、SOP/proofread/lint/scratch、2026-w53/W53/TODO 全 0；長行重複 0。義文講解殘留（Nota —/SPIEGAZIONI/Le risposte sono/dominio pubblico/Foto:/Completa con/Leggi la pagina/Testo modello）全 0；（Pagina N）×8 與 P1 副題 SETTIMANALE 為核心義文標籤，非講解殘留（KIT「SETTIMANALE 0」措辭不準，版面本身無誤）。
- P8 note-set 150：p8 compare CLEAN，core/edition 均 150 noted，missing=[] extra=0 uncertain=[] keydiff=[]；答案 1–150 連續。
- occlusion 0：selftest OK，版 0 flags，NEW vs core 0；boxtitle 24 titles/238 lines 0 DEFECT/0 OBSERVE。
- 四 SHA 與 KIT 一致：text 49,916B decd38216ebd843f3b7e62e454b469ddcd28dffd1d19d7f33c2075bf573f7534；print 764,230B 279949923f47c11bd6296b9c0a8aef7b988cf4a9aff34cbb02db0c0a11892595；web 883,305B 0440df95b2ca8457cc3d4fc0e836dbfa4ac4eb03573c8583041d1cf6dd7dd2f1；ABSTRACT 416B bfd6aff8f78e6a1661631e11a78ae8c586c8677a7ca29225e3acce523159132b。
- TO-FILL 11：text.md/print pdftotext/web pdftotext 各 11，與 KIT 8 組清單一致；pdftotext print=web 50,609B 逐字節相同，雙 PDF 8 頁 1462.5×2025pt。
- 8 頁看圖：逐版全圖無溢出/重疊/壓頁腳/豆腐，TC 字形正確，徽章+頁腳配對每版可見，圖注與圖相符、照片出處齊。
- run.py 不在版目錄跑：僅 scratch 副本（/tmp/qc-it-zh-tw/buildcopy）重跑，TOTAL 150、A2 46/B1 71/B2 33、頁分布 10/18/18/18/18/18/12/38、零 FLOW/HEAD/NOSPACE；QC 抽查在 qc/ 目錄、無 f 前綴檔名。
- abstract 合規：繁體單行、無 ASCII 雙引號、含刊名/VOL.10/義大利語/A2–B2/150道以本週話題為素材的練習、主題皆本期真實內容。
- excerpt 逐字：donor 摘錄與 core-it P1 正文逐字一致（空白正規化後命中）。
- 日期星期：Europe/Rome date -d 核 12/28 Mon–1/3 Sun、1/5 Tue、1/6 Wed、2/16 Tue、2/20 Sat 全合印刷。
