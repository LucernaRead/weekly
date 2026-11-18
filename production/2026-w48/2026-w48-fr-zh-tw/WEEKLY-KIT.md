# WEEKLY-KIT — 2026-W48 fr-zh-tw（法語 × 繁體中文讀者）

## 一、版次

- 目標語：法語（fr）；讀者母語：繁體中文（zh-tw）。VOL.5，刊期 2026-11-23（週一）至 2026-11-29（週日）。
- 目錄：`~/workspace/weekly-git/production/2026-w48/2026-w48-fr-zh-tw/`
- 印刷 PDF：`La-Lucerna-VOL5-fr-zh-tw.pdf`，19,105,916 B，SHA-256 `9b6fb6a3c610375e3f3ad7ee0819b162ba22021f819cec29ca381d9fdaa6d674`
- 網頁 PDF：`La-Lucerna-VOL5-fr-zh-tw-web.pdf`，2,112,417 B，SHA-256 `89d42ddfde20812e64897e86fcd5f538ec8e9e31efde2ed79777f8ccec8bc933`（真實文字層 47,659 B）
- 文本導出：`2026-w48-fr-zh-tw.text.md`，47,496 B，SHA-256 `6b225d5c30fca0a25813e1e6709884590e83b56b156cc4692bda03f9ae322756`，40,490 字符，547 條目，150 道練習。
- 練習：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42）；A2 53 / B1 75 / B2 22；134 個等級徽章。
- 渲染內存：搶鎖時可用 1189MB（`fanout-fr-zh-tw pid=21392 2026-11-17T06:36:46Z avail=1189MB`），≥500MB 門通過；render.py rc=0，webpdf.py rc=0。
- 構建：run1 一次通過，零溢出、零修復輪次（本版無 run2）。

## 二、內容

- 法語正文、題目、答案鍵、數字、事實、日期一字未改（與 core-fr 一致，keys_check 150/150 逐題復核通過）。
- 講解層全部繁體中文原生重寫：詞彙框譯注（「譯注｜」）、Notes（「文法｜」）、P7 語言欄、練習說明、P8 答案注記、刊頭配對徽章與頁腳標注。
- 刊頭：`法語週報　VOL.5　藍軍與黑色星期五的一週`；頁腳：`Le Lucerna　法語週報 VOL.5　正文法語　講解繁體中文`。
- 字體：`_D5_READER = "cjk"`；繁體中文無豆腐塊，漢字渲染完整。
- 簡體殘留掃描：NONE——80 個簡體專用字（為說國會發對時實頭學讓過這來們個長車東電見樂馬門鳥龍鳳義書畫讀語話請謝親愛熱點線組結給廣廠產么義務風從雙豐肅歸當錄盡僅達運遲還進遠違連選適遺郵鄧鄭陳陸陽陰際湯沒漢）掃過 `2026-w48-fr-zh-tw.text.md`、`expl.py`、`ABSTRACT.txt`，零命中；全文自讀 1103 行亦零簡體殘留。
- F-MAIL：沿用核心版編輯部示例信 + 延期披露，譯成繁體中文；未編造新來信，未查郵箱。
- ABSTRACT.txt（一行、繁體中文、無 ASCII 雙引號，108 字）：
  > 藍軍晉級國家聯賽八強，杜林決賽於11月22日星期日落幕，黑色星期五在11月27日，史特拉斯堡聖誕市集開幕，參議院表決社會保障預算：給繁體中文讀者的法語週報——150道練習，A2–B2，2026年11月23日至29日。

## 三、W47 承諾兌現

- W47 fr-zh-tw 的翻譯復用 197 鍵（逐鍵比對 core expl，一字未動）；132 鍵全新翻譯（116 變 + 16 新），fresh_zh_tw.py 已核驗（缺 0、多 0）。
- 復用值 VOL 陷阱：已逐值檢查，無 W47 殘留 VOL 號/日期；`chart_note` 繁體版不含 VOL 號，安全復用；`n_cloze3` 為變鍵，新譯指向 VOL.6。
- P8 答案注記：24 條復用注記已按 W48 長度重寫（OVERRIDE_ZH_TW 24 條，均為 n_* 注記縮短；chart_note 繁體版不含 VOL 號，安全復用，不在 override 內）。
- W47 zh-tw 無內容補丁；W48 亦無（PATCHES_ZH_TW 空）。

## 四、構建與復現

- 構建器：`scratch-fanout-fr/build_expl.py zh-tw`（tools/venv/bin/python）：載入 W47 core expl、W48 core expl、W47 fr-zh-tw expl、fresh_zh_tw.py；斷言全覆蓋、繁體無簡體中文殘留；復制 core `*.py` + `assets/`；按 W48 鍵序寫 expl.py；打 `_D5_READER = "cjk"` 補丁與 render.py 補丁；寫 ABSTRACT.txt；py-compile。
- 翻譯文件：`scratch-fanout-fr/fresh_zh_tw.py`（FRESH_ZH_TW 132、ABSTRACT_ZH_TW、HEADER_ZH_TW、OVERRIDE_ZH_TW 24、PATCHES_ZH_TW 0）。
- 導出：`scratch-fanout-fr/export_lang.py`（W48_BUILD_DIR / W48_OUT_MD / W48_LANG=zh-tw），含 P7 Doré 插圖 stub-insert 檢查（本版 LOG 已含 Doré 圖注，無需插入）。
- 門禁：`scratch-fanout-fr/gates.py zh-tw`。
- expl.py：329 鍵；197 復用 + 132 新譯；CJK 字符（除 U+3000 外）全為繁體中文；U+3000 計 15（freeze diff 新增）。
- fix-xmlspace：本版構建時已自動應用（build_expl.py 給 svglib.py 的混合字體 `<text>` 加 `xml:space="preserve"`，svglib.py:303；模板級缺陷，core-fr 本身 129 處；本版與 ru/ja 一樣自帶修復）。箭頭驗證見 §七。

## 五、實測門禁輸出（gates.py zh-tw，2026-11-17，全 PASS）

- head_check：zh-tw-run1.log PASS（exit 0，零 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE）。
- P8：extract 121 注記 how=joined；compare CLEAN，keydiff=[150]。
- occlusion_audit：0 flags（真實審計，非 --selftest）。
- freeze baseline：8/8（Pillow 13.0.0 / FreeType 2.14.3）。
- freeze diff：新增 CJK 1052 字（繁體講解層本身，預期），其中 U+3000 15；繁體特有字 38 種、236 次命中（週讀語國與藍軍抽籤決賽等），gates.py 的 freeze_diff_cjk 繁體分支通過。
- check_mcq：PASS（45 個題體、1486 渲染行，0 缺陷、0 未定位）。
- boxtitle：40 titles，372 body lines，0 DEFECT，0 OBSERVE，0 marginal。
- spill：33 boxes，107 candidates，0 SPILL，107 OBSERVE。
- census_quotes：PASS。
- orphan_punct：PASS（orphans=[]；ko 版新增檢查，本版復掃零孤兒標點）。
- 文字層：print/web 默認 47,659/47,659 B、布局 103,902/103,902 B，詞級多重集完全相同。
- P8 最小字號：11.62pt（n=827）≥ 9.75pt。
- pdf_edge_scan：PASS；8 頁 0 TOUCH、0 NEAR。
- §1.1：paper / no-gold / no-middot / VOL.5 均 PASS。
- keys_150：PASS（150 題逐題與核心版一致）。
- SVG 哈希（freeze json，前 12 位）：p1 `35f89e420f59`，p2 `179fe6cd5320`，p3 `d78bcbf13a1c`，p4 `5d693a78802b`，p5 `48c7404c19b4`，p6 `698b7d61196b`，p7 `eb9e089e7e1d`，p8 `06108db2484f`。
- run1 日誌：P2 col3 1389.75；P7 B1 flow 851.49（Doré 槽 867.49）；P8 battery flow 1484.52；P8 keys flow 2106.15（Hiroshige 圖已放置，y=1995.25）。

## 六、構建過程 fix 記錄

- run1 一次通過：零 HEAD TOO WIDE、零 occlusion flags、零 boxtitle/spill 缺陷。P1 副標題「法語週報　VOL.5　藍軍與黑色星期五的一週」與導讀條「八強抽籤　週日杜林決賽」寬度均在限內；P7 披露段一次 fits（未觸發外溢模式）；P8 keys 流 2106.15，Hiroshige 圖直接放置。
- 渲染鎖等待記錄（2026-11-17 06:01–06:36 UTC，約 35 分鐘）：接手時鎖由 fanout-zh-cn-keyfix2 pid=13033 持有（06:00:46Z 搶得）；06:21 核查該 PID 已不存在、無 render 進程，鎖成孤兒——按規則不刪他人鎖，只記錄等待；06:29:31 鎖轉到 fix-en-ja pid=19246，06:31:19 轉到 core-fr-xmlspace pid=17580，06:34:36 轉到 fix-en-ko pid=20362；06:36:36 鎖空閒，本版立即搶得（mkdir，06:36:46Z 寫 owner.txt，可用 1189MB），渲染 06:37–06:39，06:39:36 釋放鎖（rm owner.txt + rmdir）。
- 前一手孤兒鎖（keyfix2 pid=4746，05:12 搶得、05:27 刪 owner.txt 未 rmdir）由協調員在交接前親自核實並清除；本版未動該鎖。

## 七、目視（8 卡全檢，零問題）

- P1：副標題在頁內，導讀條「八強抽籤　週日杜林決賽」與頭條無重疊；「譯注｜un quart de finale 八強賽　brader 賤賣　le Black Friday 黑色星期五　un tirage au sort 抽籤。」空格正常；Atget 圖 + 圖注在。
- P2：band「VIE QUOTIDIENNE　日常生活」與右側「Le Lucerna」間隙明確；日期表「lundi 23 novembre　11月23日星期一：黑色星期五週開始」空格正常；Bruegel 圖在。
- P3：「LES MOTS DE NOËL　聖誕單字」fits；「un sapin – 杉樹、聖誕樹」fits；「譯注｜un vin chaud 熱紅酒　un bredele（阿爾薩斯）聖誕餅乾　une bougie 蠟燭　une couronne 花圈　illuminer 照亮　artisanal 手工的。」空格正常；大教堂圖在。
- P4：評論員框「« Allez ! » – 加油！　« Quelle action ! » – 好球！」空格正常；「À SUIVRE　待續」fits；「LES PHRASES DU COMMENTATEUR」無溢出。
- P5：「譯注｜une remise 折扣　un prix barré 劃線價　acheter 買　la seconde main 二手　un atelier 工作坊　une séance 場次。」空格正常；Méliès 圖在。
- P6：「examiner → examine, voter → vote, changer → change」箭頭後空格已恢復（fix-xmlspace 在繁體版亦生效）；「LE CALENDRIER　行事曆（表決在週三）」fits；「註｜prévu 預定　réaliser 實現。」空格正常。
- P7：「BOÎTE À OUTILS　工具箱」fits；「réduire → a réduit」空格正常；診所標題「CLINIQUE DES ERREURS　易錯診所」fits；披露段在框內（編輯部說明 + 繁體譯文兩段齊全）；Doré 圖在；「LA SEMAINE PROCHAINE　下週　VOL.6」fits。
- P8：頁眉標題「EXERCICES & RÉPONSES　練習與答案」與「Le Lucerna」間隙明確；Hiroshige 圖在；答案區完整。
- 箭頭間隙專項驗證（fix-xmlspace 生效證據）：SVG 源中箭頭後接元素帶 `xml:space="preserve"` 且首字符為空格（如 P2 Q15：`→</text><text …> ___</text>`）；P2 Q15 區域放大裁圖實測「(brader).→ ___」箭頭與填空線之間有一個空格寬間隙，非 0 間隙；P6/P7/P8 的「→ examine / → vote / → a réduit」同樣有空格。
- 凍結事實完好：P1 導讀條 "Dimanche, la finale de Turin."；P7 A2 例句 "Vendredi, nous allons visiter le marché de Strasbourg"；Q16 "Jeudi, nous (visiter) Strasbourg" 原樣。

## 八、全文自讀（2026-w48-fr-zh-tw.text.md 全文，零問題）

- 繁體中文自然正確，無簡體中文殘留，無另一母語講解殘留；法語正文與核心一致。
- P8 答案注記尾字母（如 "22. a（remise=折扣 a）"）為既定匹配題記法，與核心一致。
- F-MAIL 為編輯部示例 + 披露的繁體中文版，無編造來信。

## 九、修復 FIX-LOG（2026-11-17，fix-fanout-fr-zh-tw）

修前基線：print `9b6fb6a3c610…` 19,105,916 B / web `89d42ddfde20…` 2,112,417 B / text `6b225d5c30fc…` 47,496 B。

- D1（P8 Q149 注記）：`expl.py:335 n_g5` 与 `scratch-fanout-fr/fresh_zh_tw.py:168` 由 `"Bon film! 好電影！"` 改為 `"Bon film ! 好電影！"`。text.md L1097（答案行）現為 `149. film（Bon film ! 好電影！）`。
- D2（P8 Q135 注記）：`expl.py:326 n_e1` 与 `fresh_zh_tw.py:166` 由 `"regarder = 看決賽"` 改為 `"regarder une finale = 看決賽"`。text.md L1097 現為 `135. Regarder une finale, c'est déjà apprendre le français.（regarder une finale = 看決賽）`。
- 公布→公佈（協調員追加裁定，推翻任務書 O2「不要修」）：`expl.py` 4 處全改，只動該詞：L103 `bridge_debat6`「在結果出爐前公佈行程？」；L128 `box_connus`「結果尚未公佈。」；L206 `stem_e5`「結果尚未公佈。」；L287 `n_micro6e`「結果尚未公佈」。text.md 4 處（L767、L811、L1045、L1089）、SVG 4 處（p6 ×2、p8 ×2）同步更新；全版 text.md + 8 SVG + print/web 文本層中「公布」0 處、「公佈」4 處。
- KIT O3 數字更正（§四、§五）：freeze diff「新增 CJK 2125 字、其中 U+3000 193」→ 實測「新增 CJK 1052 字、其中 U+3000 15」。說明：proof 實測 1050 為修前值；修後重測 1052，因 freeze diff 按頁計淨增量——舊字「布」在核心重疊字串中只淨計 2，新字「佈」淨計 4，淨 +2；U+3000 仍 15。
- 重渲染：鎖 08:50:56Z 搶得（可用 1456MB），run.py rc=0 零溢出、render.py rc=0、webpdf.py rc=0、export_lang.py 重導 text.md；09:00:00Z 釋放鎖（rm owner.txt + rmdir，自家鎖）。
- 新 SHA：print `698ba2d24952…` 19,106,180 B / web `881f16f6f93c…` 2,112,735 B / text `70203572addb…` 47,508 B。
- 自驗門（全自跑）：gates.py zh-tw ALL PASS rc=0（head_check、p8 extract 121 joined、p8 compare CLEAN keydiff=[150]、occlusion 0、freeze baseline 8/8、freeze diff CJK 繁體分支通過、check_mcq 0 缺陷、boxtitle 40 titles 0 DEFECT、spill 33 boxes 0 SPILL、census_quotes、orphan_punct 0、print/web 文本層默認 47,667/47,667 B 與 -layout 104,127/104,127 B 逐字節一致且詞集相同、P8 最小字號 11.62pt、pdf_edge_scan、§1.1 全 PASS、keys_150 PASS）；D1/D2 在 SVG、print/web PDF 文本層（`Bon film !` 各 1 處；`regarder une finale` 各 1 處，注記跨行拼接完整）與 150dpi 放大裁圖中親自確認；8 頁 72dpi 目視乾淨（P6 兩處「公佈」、P8「96. connus（結果尚未公佈）」肉眼在位）。
- 法語 `!` 前空格計數：text.md 18 處 = 核心 18 處（D1 已清）。附註：SVG 拼接文本與 PDF 文本層計 17，差 1 處為舊有排版——P4 評論員框「« C'est gagné ! »」換行把 `!` 頂到行首（核心同句在一行），源字串空格本在，不屬 D1 類丟空格，proof 目視已通過，本次未動（不在修復範圍）。
