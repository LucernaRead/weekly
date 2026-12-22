NOT FINAL — 1 issue (independent proofread round 2, 2026-w53-de-zh-tw, VOL.10)

## Issue
1. P7 LESERBRIEFE defer line wraps「將刊登在 VOL.1 / 1。」— VOL.11 split across lines (reads as VOL.1; zh-cn sibling wraps VOL.11 whole); shorten (e.g. 將刊於 VOL.11。) or force whole-token wrap, re-render, re-proof.

## Gates (self-run, scratch qc/ only, no f-prefixed frames, run.py not run in edition dir)
- 繁體原生：簡體探針 {} (SVG + .text.md); 共用字複核 面0/里0/後2（然後/之後，TC 正字）/准1（核准）/台6（跳台）, 皆 TC 合法, 非簡轉; 台灣用語 週報/講解/計畫/手機/路跑/受詞/滑雪跳台/飛鏢, 講解全繁體, HINWEIS/ERKLÄRUNGEN AUF DEUTSCH/Antworten auf Seite 8 = 0.
- 字體：SVG 漢字全在 Noto Serif/Sans CJK TC (458+78 runs, 非 TC 面漢字 0); pdffonts print/web 僅 Newsreader/UnifrakturMaguntia/Noto CJK TC (tc/TC), 無 SC/JP/KR; 8 卡目檢無豆腐/錯字形.
- kinsoku: 自掃視覺行 1,470 行, 行首閉標點/行尾開標點 0 (builder 1,460/0 同向).
- freeze diff rc=0: added CJK 1,995 = 繁體講解層; added Latin 221 逐類裁定為 CJK 邊界切分片段/數字/家具/P8 重排, 無新德語核心文; removed 僅德語講解/家具/P8 重排; 來源限定全在 (Umweltbundesamt/FOM/照片出處 CC0·公共領域 5 圖).
- .text.md: 題幹/金句出處 (SÄTZE DER WOCHE 8 句附第N版·級別)/TOC (IN DIESER AUSGABE S.2–S.8) 齊; 內部 grep serif/sans 獨行/hex/字體名/saved,/exercises so far/TOTAL/MODEL/flow[/SOP/proofread/lint/scratch 全 0.
- P8 note-set: p8 compare CLEAN 150/150, missing=[] extra=0 uncertain=[] keydiff=[]; 150 答案逐題對題面/原文/圖表複核全對 (含 17:3,80/18:70/85:70歐分/88:每季393歐元/90:5560億), reg n/page/level/key vs core 150/150 零差, 92 註含繁體; 編號連續, 分頁 10/18/18/18/18/18/12/38, A2 69/B1 68/B2 13, 徽章逐版可見.
- occlusion_audit 自跑 selftest OK, 0 flags; boxtitle 30 titles/305 lines 0 DEFECT/0 OBSERVE; 8 版逐版看圖無溢出/重疊/壓頁腳 (除 issue 1 斷詞), 圖注與圖相符.
- pdftotext print=web 逐字節相同 45,223 B; 兩 PDF 8 頁 1462.5×2025 pt; TO-FILL text/print/web 各 10, 與 KIT 清單 1:1 (含 TO-FILL 4 雙標記).
- 日期星期 TZ=Europe/Berlin date -d: 12-28 Mon/12-29 Tue/12-31 Thu/01-01 Fri/01-02 Sat/01-03 Sun/01-05 Tue/01-06 Wed/01-08 Fri 全符印面.
- excerpt (KIT, donor de-en): 與 core P1 原文逐字相符 (flat-text 驗); abstract 單行無 ASCII 雙引號, 繁體, VOL.10/A2–B2/150道以本週話題為素材的練習/學德語, 主題皆本期實事, 合規.

## Four SHA (recomputed = KIT)
- 2026-w53-de-zh-tw.text.md — 44,513 B — 24b415f99dafd5ad0d95f360ef4f0e3a9fc38a532cd55879e8119b2127c1b726
- Die-Lucerna-VOL10-de-zh-tw.pdf — 906,724 B — 5e8f23ea992f6f11a7d9829ecf9e0b6f55b551bf54ff93448e9f8d6d405c8422
- Die-Lucerna-VOL10-de-zh-tw.web.pdf — 628,576 B — c43368f19ae3565ee979a58d532ba8d9cd6ba90e2335be1768f4fac1f5c0c908
- ABSTRACT.txt — 396 B — dacbe87db7ba2c6494aa276337d668d1e42a4487288fd1a1d748c1342573239b
