# FIX-ROUND2 — 2026-w52-es-zh-tw（VOL.9）
獨立校對 round2 NOT FINAL 1 組 4 處 CJK kinsoku 標點行首，修繁中層斷行，西語凍結。
1. P3 ¿Y TÚ?：繁中重排為「25日去聖誕市集，還是去看電影？你和誰合買一張 décimo（十分之一份額）？用西班牙語寫兩句寄來。」？不再行首，限定不丟。
2. P5 PARA SEGUIR：「繼續探索」縮為「探索：用西班牙語列禮物清單（新的、二手的、分享的各一），算總價；…」、不再行首。
3. P7 A2 未來式注：「動詞原形」縮為「原形 + -é/-ás/-á/-emos/-éis/-án；tener→tendré，haber→habrá。」；不再行首。
4. P7 CARTAS：「截稿時」縮為「截稿未收到真實來信，本期刊登範例信，承諾順延至 VOL.10。歡迎寫信給我們！」，不再行首，披露完整、VOL.10 不斷行。
同類掃：全版 SVG 欄/框左緣行首標點，CJK kinsoku 0 處；餘 7 處西語核心選項「·」/% 續行（凍結）。
重渲：渲染鎖原子 claim（avail 1056MB）render.py 出 8 卡+print+web q80，另出 fat web 供 diff，只釋自鎖。
門禁：run 零 FLOW/HEAD、TOTAL 150（A2 48/B1 74/B2 28，分頁 10/18/18/18/18/18/12/38）；freeze baseline OK、diff 新增 CJK 1,352/Latin 36；p8 CLEAN missing=[] extra=0 keydiff=[137,138]；occlusion 0 flags；boxtitle 47/491 0 DEFECT/OBSERVE；spill 38 框 0 SPILL（179 OBSERVE）；style 徽章 138 錯配 0；edge 8 頁 0 TOUCH/NEAR；pdftotext print=web 54,528 B cmp 一致；web q80 995,550→858,280 B，fat diff worst 0.000150 ≤0.0005（未用 q85）；TO-FILL 10；四處卡面裁圖目檢乾淨。
新四 SHA：
- text 292ff76bda0082f410358b6539fef3ee834f744cd1e30db538dd30b380d12f65 54,209 B
- print 4fdceee0046b82a424f3937fc7f2c4d5e5534a16631875c946ab67e00e5a312c 2,525,964 B
- web q80 53728ce2349b04512e4248c3db4a838be8e33f3047f4a502338619c97adcaad2 858,280 B
- ABSTRACT 83901814da2ed082a10086894d9ff2bbdbc053d3ceea06a3d02f3e55af8e1440 358 B
未 insert/commit/push；不自認證 FINAL，待獨立校對 round3。
