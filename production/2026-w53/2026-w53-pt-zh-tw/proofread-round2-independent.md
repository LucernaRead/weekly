FINAL — 2026-w53-pt-zh-tw（葡語×繁體 VOL.10）獨立校對 round 2，零問題。

校對方式：懷疑視角全量——.text.md 全文精讀（1,039 行）、8 張 cards 逐版目檢、機械門全部自跑（不信 KIT 自述）、登記表與核心逐欄比對、日期以 `TZ='America/Sao_Paulo' date -d` 核。未改任何文件、未發布。

## 葡語正文凍結
- freeze.py baseline（核心副本重跑）：8/8 SVG byte-identical，核心完整性 re-hash 不變。
- freeze.py diff core→edition：added CJK 3,014 字＝繁體講解層；added Latin 304 條逐條裁定——277 條為核心文本節點的逐字子串，餘 27 條為 CJK 邊界切開的碎片（譯註詞目 `· bolão — `／`pretérito perfeito`、答案鍵＋詞目 `10. A — Mega` 類、`Sisu 19`／`U20` 類），無新增葡語正文；removed 僅葡語講解層／圖注／家具。
- 登記表（dump_reg 核心 vs 本版）：150/150，n／page／level／key diff 全 []；題型 完成句子 74／單選 49／詞彙配對 12／造句 7／改寫句子 4／判斷對錯 3／寫作 1；級別 A2 47／B1 72／B2 31；頁分布 p1 10、p2–p6 各 18、p7 12、p8 38；note 相異 143（7 條葡語公式注保留）。
- P8：p8.py compare --total 150 CLEAN，note-set 150/150＝核心，missing=[] extra_count=0 uncertain=[] keydiff=[]。

## 講解層繁體（台灣用法）
- 簡體專用探針（寬表，迎配黑近等兩岸共用形除外）：SVG 文本命中 {} = 0。kana／hangul／cyrillic 0。
- 非 TC Han = 0：han run 582（Serif TC 304＋Sans TC 278），distinct CJK 457 全在 TC cmap（svglib TTC index 3）；pdffonts print／web 僅 Newsreader＋UnifrakturMaguntia＋Noto Sans/Serif CJK TC 子集，無 SC/JP/KR。
- 葡語講解殘留（Nota —／As respostas estão／Leia o texto／Complete com／Foto:／Domínio público／Exemplo da redação／E você?／Ligue a palavra／EXPLICAÇÕES EM PORTUGUÊS）：全 0。譯註詞目均在正文出現。
- 限定詞保留：P1 圖注「市政府預計約250萬人」、答案 117「獎金預計超過10億雷亞爾」、答案 13「里約在年末住宿搜尋中居首 —— 是搜尋，不是預訂」、P2 譯註「busca — 網路搜尋、未預訂」。
- 中文數字去千分點：1743雷亞爾（答案 6／85／126、ABSTRACT）、50063860分之一（答案 88）；葡語正文 1.743／50.063.860 凍結不動。
- 台灣用法目檢：週報／影片／網路搜尋／實境秀／大學入學考／聖嬰現象／青年盃／路跑／彩券／無人機／駁船，均自然；8 卡字形為 TC，無豆腐、無重疊、CJK↔Latin 接縫乾淨。

## 版面與機械門
- occlusion_audit.py 自跑：陽性對照六類全觸發，0 flags。boxtitle_check：20 titles／273 body lines，0 DEFECT／0 OBSERVE。spill_sweep：31 boxes，0 SPILL／75 OBSERVE。
- kinsoku：中文閉標點行首／開括行尾 0。掃描初旗 5 處皆為葡語清單分隔「·」行首（P2 譯註 `· escala`、P6 詞框 `· posse`、P2/P4/P8 選項 `· B.`），非中文禁則標點；其中 3 處為核心凍結折行，`· escala` 在 pt-zh-cn 姊妹版同樣存在，裁定接受，與同週 es/nl-zh-tw 先例一致。
- 8 卡目檢：無溢出／重疊／壓頁腳；徽章與頁腳配對每版可見（葡萄牙語正文　繁體中文講解／第N版／共8版）；圖注與圖相符、出處齊（P1/P2/P7 Wilfredor CC0、P3 Dirk Stoop 公共領域、P5 Washoe Theater 公共領域、P8 Instituto Moreira Salles 公共領域）。
- .text.md：內部語義 grep（serif/sans 獨行、hex 色、字體名、saved,/exercises so far/TOTAL exercises/MODEL/flow[、SOP/proofread/lint/scratch、W53/TODO/wrap）0 命中；題干 1–150 齊、P1 TOC Pág.2–8 與各版欄名／級別相符、P7 金句 8 條來源版號（P1×2、P2、P3、P4、P5、P6、P7）與正文相符、讀者來信範例披露＋承諾順延 VOL.11 在位。
- pdftotext print vs web byte-identical（plain 51,839 B、-layout 105,910 B，cmp 乾淨）；兩 PDF 均 8 頁 1462.5×2025 pt。

## TO-FILL、日期、ABSTRACT
- TO-FILL 14 原樣攜帶：SVG 文本 14 條與核心逐條相同（首段逐字比對一致），.text.md 14、pdftotext print 14、web 14。無一填寫、無編造。
- 日期星期全對（date -d）：12/28 週一、29 週二、30 週三、31 週四、1/1 週五、1/2 週六、1/3 週日、1/4 週一、1/5 週二、1/6 週三、1/7 週四、1/8 週五、1/10 週日、1/11 週一、1/18 週一、1/19 週二、1/23 週六、1/25 週一、1/29 週五、3/2 週二；中文層星期宣稱（12月31日週四、1月1日週五、1月2日週六、12月29日週二、1月4/11/18日週一、1月5日週二）全符。
- ABSTRACT.txt：繁體單行、無 ASCII 雙引號、框架「以本週話題為素材的150道練習」在位，限定詞「預計超過10億雷亞爾」與 1743雷亞爾正確。

## 四 SHA 複算（與 KIT 一致）
- 2026-w53-pt-zh-tw.text.md — 51,417 B — ea70e9a2401f08b46941a3472ed3ef2f5f4b08856ae35e9f45145e07df937882
- A-Lucerna-VOL10.pdf — 1,225,963 B — 951c65aa5c4a216c4d221d56716ed15a091d2175f7ccbc35ce86ed6177cadd27
- 2026-w53-pt-zh-tw.web.pdf — 894,554 B — 2830ffd84cfcede535de6c74b5de1335f8fad9b9b2b47c62da5ccac66611371c
- ABSTRACT.txt — 495 B — e430149e126e28c7c50c4cf200c962da3e76b88ab3840d4ca85aa3ced3207ae3

結論：整輪零問題，FINAL。
