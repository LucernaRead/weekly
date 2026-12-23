# WEEKLY-KIT — La Lucerna · VOL.6 · 西班牙語核心繁體中文讀者版（W49 es-zh-tw）

刊期：2026-11-30（週一）至 2026-12-06（週日）。目標語：西班牙語（es）。
讀者語：繁體中文（zh-tw）。本版由已定稿 es 核心（zh-cn 讀者版，含
2026-12-23 填數輪：29-N 大選結果與西甲第 15 輪賽果全填）fan-out 而來：
西班牙語正文凍結一字未改，講解層全繁體中文原生重寫（台灣用語：
網路、影片、電玩、克漏字、單字、虛擬式、國王盃、歐冠、將臨期等，
非簡繁轉換）。構建者自查本，不是定稿——定稿由獨立校對員複核。

## 1. 規格

- 版式：8 版，4 欄，1950×2700 px/版；SOP §1.1（新聞紙 #fbfaf6、書綠
  #37402f、橄欖 #46581f、Newsreader / Noto Serif CJK TC / Noto Sans
  CJK TC）。刊名 La Lucerna，VOL.6。
- 檔案：`content12.py`（P1+P2）、`content34.py`（P3+P4）、
  `content56.py`（P5+P6）、`content7.py`（P7）、`content8.py`（P8）；
  `bslib4.py`、`svglib.py`、`run.py`、`render.py`。
- 練習：實測 150 題（統一編號 1–150，註冊表生成答案）。按級別：
  A2 47 / B1 75 / B2 28。按版：P1 10、P2 18、P3 18、P4 18、P5 18、
  P6 18、P7 12、P8 38。範例文章 99 個單字（實測
  `len(MODELO.split()) == 99`）。
- P8 答案最小字號：10.125 pt（PyMuPDF 實測，print/web 一致，825 spans；
  SOP §1.1 下限 9.75 pt）。
- 輸出：print PDF `La-Lucerna-VOL6-es-zh-tw.pdf`（8 頁）；web PDF
  `La-Lucerna-VOL6-es-zh-tw-web.pdf`（`tools/webpdf.py`，文字層
  45,625 位元組，<7 MB）；文本匯出 `2026-w49-es-zh-tw.text.md`
  （SVG 生產源按閱讀順序匯出，45,165 位元組，1,454 行）；`ABSTRACT.txt`
  （繁體中文讀者版摘要，一行，405 位元組，無 ASCII 雙引號）。

## 2. 逐版內容（西班牙語正文與核心逐字一致，事實來源沿用核心 KIT）

- P1 頭版（A2）：「España votó el 29-N」＋結果框（PP 9.203.551 票 /
  132 席、投票率 79,52 %、無一黨單獨過 176、PP＋Vox＝184、加
  UPN-PP 為 186；席位為正式計票含海外票，得票與投票率為內政部臨時
  計票 99,99 %，框內標註口徑與來源 JEC / Interior）。本週詞
  «el puente»（連假）。插圖：編輯部線描投票箱（非照片，已標註）。
- P2 生活（A2）：本週日曆 11-30–12-06；馬德里聖誕燈飾；El Gordo
  （2026-12-22 09:00，Teatro Real）。
- P3 文化（A2→B1）：Teatro Real 再奪 International Opera Awards
  世界最佳歌劇院（2026-11-21，維也納；第二次，首次 2021-05-10）＋
  將臨期第二根蠟燭 12-06、belén 傳統。圖片：1890 年 Teatro Real
  版畫（PD，見核心 KIT §5）。
- P4 體育（B1）：西甲第 15 輪十場賽程與賽果（44 球，Atlético–Betis
  5-6、Sevilla–Málaga 6-1、Athletic–Real Madrid 1-1，來源 LaLiga）；
  國王盃第 2 輪；歐冠 Barcelona–Man City 前瞻。
- P5 青年（B1）：西班牙 TikTok——#gta6、«Dame Hombro»、Karol G
  «BbY WOW»、#larevuelta、黑五購物標籤。
- P6 深讀（B2）：如何讀 29-N 結果（D'Hondt 按省分配、3% 門檻、
  350/176）＋民調教訓（40dB 11-22、Data10 11-20、CIS 11 月，均標明
  為民調）＋結果表（口徑同 P1）。練習只用制度與民調方法事實。
- P7 精講（A2→B2）：現在完成式；未完成過去式 vs 簡單過去式；
  cuando / es posible que / ojalá que 後虛擬式。常見錯誤、本週生字
  «el escrutinio general»（正式計票）。讀者來信：範例信（Marta，
  標註 ejemplo、編輯部撰寫）＋西中雙語延期披露（來信與最佳 P8 作文
  兩項承諾順延 VOL.7，未編造獲獎者）。下期預告 VOL.7。
- P8 測評＋答案（38 題）：A 補全編年 8、B 常識 8、C 閱讀 4、D 造句 4、
  E 翻譯 4、F 配對 4、G 對話 5、H 寫作 1；答案依版面分頁排列，
  每題一句繁體中文說明；範例文章 99 個單字。

## 3. 本週金句（P7，逐字摘自本期 P1–P6，與核心一致）

1. «Estaban llamados a votar 38.728.356 electores: 35.958.711 residen
   en España y 2.769.645 en el extranjero.»（P1）
2. «Las nuevas Cortes se constituyen el 23 de diciembre.»（P1）
3. «El lunes 30 de noviembre es el Cyber Monday: el lunes de las
   ofertas en internet, para cerrar la semana del Black Friday.»（P2）
4. «El domingo 6 es el Día de la Constitución: en 1978, los españoles
   votaron la Constitución que todavía nos rige.»（P2）
5. «Es la segunda vez: la primera fue el 10 de mayo de 2021.»（P3）
6. «La jornada 15 de Liga se juega del viernes 4 al lunes 7 de
   diciembre.»（P4）
7. «Diciembre es mes de exámenes y los estudiantes ya están en modo
   estudio.»（P5）
8. «Una encuesta no es un resultado.»（P6）

## 4. 來源與圖片

趨勢池、事實來源、填數輪口徑（29-N 正式計票 JEC Acuerdo 567/2026／
內政部臨時計票；西甲第 15 輪 LaLiga）、圖片授權（P3 Teatro Real
1890 版畫 PD、P7 祈禱書首字母 PD、P8 天鵝鋼筆 PD、P1 編輯部插圖）
全部沿用核心 KIT（`core-es/WEEKLY-KIT.md` §4–§6），fan-out 未重查、
未改事實、未改答案鍵。

## 5. 構建與門禁（2026-12-23 續做輪實測；日誌存
`hidden_files/w49/scratch-es-zh-tw/`：run2/run3、render2、extract2、
occlusion2、p8extract2、p8compare2、print-final、web-final）

```sh
cd /home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-zh-tw
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/extract_text.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/occlusion_audit.py svg --json <scratch>/occlusion2.json
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/p8.py extract --p8 svg/p8-ejercicios.svg --total 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/p8.py compare --core-p8 /home/hatch/workspace/weekly-git/production/2026-w49/core-es/svg/p8-ejercicios.svg --edition-p8 svg/p8-ejercicios.svg --total 150
```

- 渲染鎖：`hidden_files/w49/render.lock.d/owner.txt` 原子建立＋讀回
  pid 確認，只刪自己的鎖；渲染前可用記憶體實測 1,032–1,149 MB
  （≥500 MB 門檻）；單進程單版。
- `run.py`：rc=0，0 條 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150
  （A2 47 / B1 75 / B2 28；分版 10/18/18/18/18/18/12/38）；MODELO
  99 詞；ALL DONE。重跑後 8/8 SVG sha256 逐位元組一致（freeze）。
- `render.py`：print PDF 3,410,431 位元組；web PDF 905,554 位元組
  （文字層 45,614 位元組，<7 MB）。
- `occlusion_audit.py`：自檢 OK（6 類 planted 全觸發，clean controls
  靜默）；**0 flags**（續做輪修掉前任遺留 2 條 LINEX，見 §6）。
- `p8.py extract`：noted set = 150 of 150。`p8.py compare`：CLEAN，
  missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]——
  137/138 為西譯中翻譯題，答案本為讀者語，與其他 fan-out 版同口徑；
  其餘 148 鍵與核心逐字一致（text.md 答案區逐鍵比對實測，150 鍵
  無缺無重，150 為 ✓ 寫作範例題）。
- 西班牙語凍結：源碼無 CJK 字面量與核心多重集逐項全等（973 = 973，
  core-only / tw-only 均空）；混合字面量差異僅講解層中文與全形
  「＝」/空格口徑。
- 繁體核查：講解層 249 條含 CJK 字面量全文通讀，台灣用語原生；
  OpenCC s2t 對 text.md / ABSTRACT 掃描僅「布」2 處（布置聖誕樹、
  公布/發布——台灣正字，非簡體殘留），ABSTRACT 0 差異。簡體殘留 0。
- TC 字形：`pdffonts` print 與 web 均 CJK TC 24 項、CJK SC 0 項。
- print/web 文字層：`pdftotext -layout` 兩版均 104,982 位元組、
  逐位元組一致（cmp identical）。
- P8 最小字號 10.125 pt（≥9.75 pt），print/web 一致。
- TO-FILL 殘留：SVG / text.md 均 0；VOL.5 0 次；紙色 #fbfaf6
  8 版齊，#f7f1e2 0 次。
- 8 版渲染圖逐版目視（cards/*.png，1950×2700）：無溢出、無重疊、
  無壓頁腳、無豆腐塊；P1 連假釋義、P8 天鵝鋼筆圖注壓線已修（§6）。

## 6. 自校記錄（構建者自查，SOP §8；2026-12-23 續做輪）

前任 builder 因運行環境重啟被殺，工作停在半途：print/web PDF、
text.md、ABSTRACT、SVG、cards 已在磁碟，但 occlusion 遺留 2 flags、
KIT 仍為 zh-cn 核心副本。本輪先核磁碟再續做，未重做已完成部分，
修掉以下問題後整期重渲並重跑全部門禁（§5 全綠）：

1. P1「LA PALABRA DE LA SEMANA」連假釋義孤字「假。」壓分隔線
   （LINEX）——釋義縮短為「「連假」：12月5日週六到8日週二，
   四天假。」
2. P8 天鵝鋼筆圖注第三行壓 RESPUESTAS 分隔線（LINEX）——圖片高
   130→105，圖注（西班牙語凍結未改）在答案線 1264 之前收尾。
3. P8 寫作說明「範例99字見下」改「範例文章見下」；P4 現在完成式
   練習說明括號孤字縮短為「（he/has/ha＋-ado/-ido）」。
4. KIT 由 zh-cn 副本重寫為本版（繁體、實測位元組/雜湊）。

全文自讀：8 版渲染圖逐版看過（全部可見文本），講解層 249 條
字面量逐條讀過，150 題答案逐鍵與核心比對（僅 137/138 翻譯題
為繁體答案），日期/星期與核心一致。未 insert、未推送、未改核心、
未改其他目錄。定稿與否待獨立校對員全量複核，本輪不宣布定稿。

## 7. 最終檔案（實測）

- `La-Lucerna-VOL6-es-zh-tw.pdf`（print）：3,410,427 位元組，
  SHA-256 e3581147466b187834b31fbe2a88b5fa231b01453d20ed796e6cd084efa15fa4
- `La-Lucerna-VOL6-es-zh-tw-web.pdf`（web）：905,564 位元組，
  SHA-256 bab7b9521493190c66b9b44c082af05c5f75539d194fedc89341d5d771d36cfc
- `2026-w49-es-zh-tw.text.md`：45,165 位元組，1,454 行，
  SHA-256 0e146ef1f9d6d63e750fad6c501be0892adc2932c0dcbca3e9cf4108d5e8926c
- `ABSTRACT.txt`：405 位元組，一行，
  SHA-256 42fba29f2898a54f3c22fd79fd7f1bf49bb48f155e6c680df47f571ee45665ff
  （修復輪未改，與修前逐位元組一致）
- 8 張 `cards/*.png`（1950×2700）；8 個 `svg/*.svg`，SHA-256 前 16 位：
  P1 e059fd474b716421、P2 574e6cec289731d2、P3 275d4fc710326b10、
  P4 5c8d97af2ec8aeb3、P5 5838465e8d370088、P6 d61d8301e774fc69、
  P7 c4950b04dd764f3a、P8 62f2f3bd1c0cf274。

## 8. FIX-LOG — 獨立校對 FAIL 修復（2026-12-23）

報告：`hidden_files/w49/proof-es-zh-tw.md`（F-01、F-02 兩項真缺陷；
觀察項 O-01–O-04 不修）。只改此兩處；西語正文、答案鍵、核心未動。
整期重渲染：渲染鎖 `hidden_files/w49/render.lock.d/owner.txt` 原子
建立＋讀回 pid 確認、只刪自己的鎖（前台 30 秒輪詢等鎖）；渲染前
可用記憶體 853 MB、render 前 959 MB（≥500 MB 門檻）；單進程單版
（`run.py`＋`render.py`＋`extract_text.py`）。日誌存
`hidden_files/w49/scratch-es-zh-tw/*-fix.log`。

1. F-01 `content8.py:65`：P8 答案 135 簡析「主詞＋動詞＋受詞」→
   「時間放前面，動詞排第二」（El viernes 為時間狀語、la jornada 15
   為主詞、empieza 不及物無受詞；與核心口徑及同組 133/134 一致）。
   鍵不變。
2. F-02 `content12.py:118`：P1 目錄寬行標題字號 17pt→15.5pt（同
   es-nl/es-ja 已驗修法）。Pág.7 行標題右緣 1311.58pt、徽章 A2→B2
   左緣 1328.18pt，間隙 0.55pt→16.60pt；裁圖目視墨跡分離、間距
   明顯，text.md 該行亦恢復全形空格分隔。

修後門禁（全實測）：`run.py` rc=0，0 條 FLOW OVERFLOW / HEAD TOO
WIDE，TOTAL 150（A2 47 / B1 75 / B2 28；分版 10/18/18/18/18/18/12/38）；
`occlusion_audit.py` 自檢 OK、**0 flags**；`p8.py extract` noted set
= 150 of 150；`p8.py compare` **CLEAN**，missing=[]、extra_count=0、
uncertain=[]、keydiff 僅 [137, 138]；西語凍結：`content*.py` 無 CJK
字面量與核心多重集逐項全等（973 = 973，雙向差集皆空）；print/web
`pdftotext -layout` 均 105,032 位元組、逐位元組一致，詞多重集
（6,956 詞）雙向差 0/0；P8 最小字號 print/web 均 10.125pt
（825 spans，≥9.75pt）；`pdffonts` print 與 web 均 CJK TC 24 項、
CJK SC 0 項；text.md / SVG TO-FILL 0；兩 PDF 均 8 頁。P2–P7 SVG
與修前逐位元組一致，僅 P1、P8 變更。8 版 cards 逐版目視：無溢出、
無重疊、無壓頁腳、無豆腐塊；P1 Pág.7 行、P8 答案 135 裁圖目視確認。
未 insert、未推送、未改核心。修後待獨立校對員全量複核，不宣布定稿。
