# WEEKLY-KIT — A Lucerna 葡萄牙語週報 VOL.7（2026-W50，pt-zh-tw）

**刊期：** 2026-W50 — 2026年12月7–13日 · **VOL.7**
**目標語：** 葡萄牙語（巴西） · **讀者語言：** 繁體中文（台港讀者） · **級別：** A2–B2
**練習：** 150 道（編號 1–150，答案全部在第 8 版）
**結構：** 8 版標準（P1 封面 · P2 生活 · P3 文化 · P4 體育 · P5 年輕人 · P6 深度 · P7 語言 · P8 測評 + 答案）
**目錄：** `production/2026-w50/2026-w50-pt-zh-tw/` · **擴散版**——由 core-pt（`production/2026-w50/core-pt/`，proofread-round2 零問題定稿版）轉換。不 commit、不 push、不跑 insert.py（入倉由協調員統一做）。

## 1. 規格（SOP §1/§1.1）

- 版面 1950×2700 px；新聞紙 `#fbfaf6`；書綠 `#37402f`；橄欖綠 `#46581f`。
- 刊名：**A Lucerna**（UnifrakturMaguntia）。
- 頁尾：`A Lucerna　葡萄牙語週報 VOL.7　正文葡萄牙語　講解繁體中文` + `第{n}版／共8版`。
- 譯註前綴：`譯注｜`。
- P8：答案分隔符 `— 第 {n} 頁 —`；答案字號 13.5 SVG 單位 = **實測 10.125 pt**（PyMuPDF，web PDF 第 8 頁；最小 10.125，最大 34.5）。SOP §1.1 讓步順序：目標 11.25 pt → 讓步下限 9.75 pt；10.125 pt 在讓步範圍內（與核心版相同，W47/W48/W49 同一基準）。未用 `p8_keys_small`。
- ex.150 範文：**85 詞**（80–100 區間；嚴格計數，不含孤立破折號）。
- 字體：繁體中文 **Noto Serif/Sans CJK TC**（SOP §1.1，按字形選；svglib `_tc_index`，TC 字族）。拉丁正文 Newsreader。
- 無雙層外框；無國際政治；無互動元素。

## 2. 各版內容（核心凍結，講解層譯為繁體中文）

核心層（葡萄牙語正文、標題、練習題面、題號、答案鍵）與 core-pt 完全相同。講解層以繁體中文原生撰寫：定義、語法講解、練習說明、全部答案簡析、圖注、頁眉頁尾。P7 語法正文三段（a/b/c para）是核心教學文本，保留葡萄牙語（W49 先例）。

### P1 — 封面（ex. 1–10）
- 頭條（去空格 34 字，≤56）：`Grêmio × Palmeiras: a final em jogo único`。
- 副題：`葡萄牙語週報　VOL.7　A FINAL DA COPA　A LIBERTADORES　A RODADA 38`（34pt）。
- 徽章：`葡萄牙語正文　繁體中文講解 — 為繁體中文讀者編寫的版本`。
- 頂帶：`TODA SEMANA EM PORTUGUÊS　每週一期　葡萄牙語正文與繁體中文講解`。
- 內容：巴西盃決賽（12 月 6 日週日 16 時，馬內·加林查，史上首次單場決賽；TO-FILL A）· 解放者盃回顧（帕梅拉斯 1×0 大學生隊，索薩下半場 52 分鐘——CONMEBOL/Opta：全場 52 分鐘，下半場 7 分鐘；第四冠 1999/2020/2021/2026）· 第 38 輪（12 月 2 日週三 21 時 30 分；佛朗明哥奪冠 81 分，第 10 冠；TO-FILL B）· Fuvest 第二階段 + Unesp + 伊比拉普埃拉聖誕樹。
- 欄目：`A SEMANA EM NÚMEROS`（1–0 / 81 / 57 / 1.741）· `A SEMANA, DIA A DIA`（12 月 7–13 日）· `NESTA EDIÇÃO　本期目錄` · `A PALAVRA DA SEMANA «a taça»` · `A SEMANA EM DOIS TEMPOS` · `EM POUCAS PALAVRAS　快訊` · `QUIZ RELÂMPAGO　閃電問答`（7–10）。
- 圖片：馬內·加林查體育場（Luis Dantas，PD）+ 繁體中文圖注與來源。

### P2 — 生活（ex. 11–28）
- 標題：`A segunda parcela do 13º: o dinheiro de dezembro`。
- 欄目副題：`NÍVEL A2 · A segunda parcela do 13º　12 月發第二筆 13 薪`。
- `E VOCÊ?　說說你自己` 框：葡萄牙語提問保留 + 繁體中文提問行（`第二筆 13 薪你打算怎麼花？寫兩句寄來。`）。
- 譯註框：`譯注｜parcela — 付款的一部分 · desconto — 從薪水裡扣掉的錢 · feriado — 不用上班的日子 · recesso — 學校放假 · verão — 一年中最熱的季節。`

### P3 — 文化（ex. 29–46）
- 標題：`A árvore do Ibirapuera acendeu`。
- 欄目副題：`A2 → B1 · A árvore do Ibirapuera acendeu　伊比拉普埃拉聖誕樹亮了`。
- 圖片：格拉德·范·洪特霍斯特《朝拜聖嬰》（1619–1620 年）+ 繁體中文圖注與來源。
- `E VOCÊ?` 框 + 繁體中文提問行（`十二月裡你的光是什麼？寫兩句寄來。`）。
- 譯註：`譯注｜árvore — 裝飾過的聖誕樹 · vela — 將臨期的光 · acender — 把燈點亮 · estreia — 一部電影的首次上映 · inventa — 創造出新東西。`

### P4 — 體育（ex. 47–64）
- 標題：`Quarta, 2: dez jogos, uma taça e duas vagas no Z-4`。
- 欄目副題：`NÍVEL B1 · A rodada 38 e a Fórmula 1　第 38 輪和 F1`。
- `A SEMANA DO FUTEBOL　足球這一週` 賽程表（TO-FILL B/C，4 行待填）。
- `E VOCÊ?` 框 + 繁體中文提問行（`誰會降級？寫兩句寄來。`）。
- 譯註：`譯注｜cair — 掉到乙級 · rebaixamento — 降到乙級 · rodada — 聯賽一週的比賽 · piloto — 開 F1 賽車的人 · taça — 冠軍獎盃。`

### P5 — 年輕人（ex. 65–82）
- 標題：`Fuvest: a segunda fase é no domingo e na segunda`。
- 欄目副題：`NÍVEL B1 · A Fuvest e a CCXP　Fuvest 與 CCXP`。
- 圖片：圖書館裡的學生（Gary Todd，CC0）+ 繁體中文圖注與來源。
- `E VOCÊ?` 框 + 繁體中文提問行（`週日你去考 Fuvest，還是去 CCXP？寫兩句寄來。`）。
- 譯註：`譯注｜vestibular — 大學入學考試 · redação — 議論文 · convocado — 被叫去參加下一階段的考生 · vaga — 大學名額 · chamada — 錄取名單。`

### P6 — 深度（ex. 83–100）
- 標題：`O mínimo de 2027: de R$ 1.621 a R$ 1.741`。
- 欄目副題：`NÍVEL B2 · O mínimo de 2027, em números　2027 年最低工資，數字說話`。
- 圖表：2026 年 R$ 1.621 / 2027 年 R$ 1.741 柱狀圖（標籤遮擋 0%）。
- 譯註：`譯注｜mínimo — 法律允許的最低工資 · previsão — 預期的數字，還不是官方數字 · decreto — 政府的正式命令 · reajuste — 工資上調 · inflação — 物價普遍上漲。`

### P7 — 語言（ex. 101–112）
- 標題：`Três níveis, três ferramentas　三個級別，三件工具`。
- 三欄語法：A2 `O 13º E AS DATAS` · B1 `O PRETÉRITO PERFEITO` · B2 `O FUTURO DO SUBJUNTIVO`——正文葡萄牙語保留，過渡句與練習說明譯為繁體中文。
- `ERROS COMUNS　常見錯誤`、`A PALAVRA　本週生詞`、`FRASES DA SEMANA　本週金句（逐字摘自本期文章）`——引文 8 條，各附繁體中文講解 + `(Página n)` 標註。
- `CARTAS DOS LEITORES`：葡萄牙語範文 + 葡萄牙語編輯部說明原文保留；示例標籤與讀者說明譯為繁體中文（`編輯部示例，非真實來信。真實來信請寄編輯部，下期見！` / `編輯部說明：上期（VOL.6）承諾的真實來信與最佳作文截稿時未收到，本期仍刊示例，順延至下期（VOL.8）。`）。

### P8 — 測評 + 答案（ex. 113–150）
- 欄目副題：`A grande prova da semana + todas as respostas　本週大考與全部答案`。
- 練習 113–150（A–H 組）+ `RESPOSTAS　參考答案 — 按版面分段排列，找到題號即可`——答案分隔符 `— 第 {n} 頁 —`，每題一句簡析（✓ 標記的是開放題）。
- ex.150 寫作 + 範文 85 詞（`Texto modelo: ` 前綴與正文葡萄牙語保留）。
- 圖片：聖保羅三月二十五日街，安東尼奧·費里尼奧繪（1894 年）+ 繁體中文圖注與來源。

## 3. 實測（2026-11-30）

- `run.py`：TOTAL **150**（A2 48 / B1 71 / B2 31；各版 10/18/18/18/18/18/12/38）。FLOW OVERFLOW 0，HEAD TOO WIDE 0。P8 練習結束 y=859.4（三欄），P8 圖片結束 ~1219.0，P8 答案結束 y=2413（底邊 2560）。範文 85 詞。
- print PDF `A-Lucerna-VOL7.pdf`：**15,427,800 B**，2026-12-01 08:56 UTC，SHA-256 `2c34488dfb0bbd2959d061593e9f9c7193205595c2acc250fdde0d5d81b852bc`。web PDF `2026-w50-pt-zh-tw.web.pdf`：**1,522,079 B**，2026-12-01 08:57 UTC，SHA-256 `7a479721e8eb522a4fdf42085bb9792ac0db0142b8fe77b04b701f0b8c9a72c5`。各 8 頁。（m1 fix2 重渲染；fix1 版 15,427,810 / 1,522,091 B、SHA `1688529f…` / `c26e9822…` 已作廢；初版 16:45 尺寸 15,429,532 / 1,523,189 B 已作廢。）
- 8 張 cards PNG（1950×2700）：2026-11-30 21:23 UTC。
- `.text.md`：37,009 B，979 行（從源碼匯出，非 PDF 反提）；fix1 補 `## Answers` 附錄，150 題答案鍵與 P8 SVG 逐鍵核對 150/150 一致（1–149 零差異，150 為寫作題注）。**fix2（M6，2026-12-01 02:53 UTC，見 `FIX2-LOG.md`）：修共享匯出工具後重生成，36,091 B，897 行（+32 行、−0 行，純新增）：M6 全部恢復——5 條圖注 + 出處、配對詞 `a taça`（P4 B）/`a taça` + `a vela`（P8 F）、金句頁碼 `(Página 1)`/`(Página 3)` 各 1 處、`O TETRA` 小標題；SHA-256 `3f04585868a024930f827dac80d63868834fcd9e7178ad40b34987d34d0c0cb0`。fix3（M7，見 `FIX3-LOG.md`）：36,491 B，971 行，SHA `0a14101d41365a3f8d5e0c8a381765702e026b80ba6d845d6bd1bccd34623c47`。fix4（M8，見 `FIX4-LOG.md`）：37,009 B，979 行，SHA `f64eeb6d52470bd971e57eb18de03cb8b5cab1530e39a1c49e47a2bd9956cbd4`。m1 fix2 不改 `.text.md`（附錄按設計只給鍵、無簡析），SHA 仍為 fix4 值。印刷成品見上行（m1 版）。**
- print/web 詞數（各版）：855/837/751/872/905/826/692/1745——兩側相同，全文 multiset 相同。
- TO-FILL 標記：print·web PDF 文本中各 **12 處**（與源碼 12 處一致）。
- P8 最小字號：**10.125 pt**（PyMuPDF，第 8 頁；4731 字。與核心版相同）。

## 4. 門禁（2026-11-30 執行）

- `gates.py`（核心 gates 按繁體中文家具適配：頁尾 `A Lucerna　葡萄牙語週報 VOL.7…` + `第{n}版／共8版`，頂帶標記 `葡萄牙語`，P7 引文標記 ZH-TW，讀者角增加 PT 範文·PT 說明原文 + 讀者標籤·讀者說明檢查）：**17/17 PASS**（P1 頂帶間隙 PIL 278.1px；同基線墨水碰撞 0；頁面框侵入 0；P6 圖表標籤遮擋 0%；術語 25 條全部在渲染中存活；P7 引文 8 條各出現 2 次 + 頁碼標籤 + 繁體中文講解；讀者角 5/5；圖片+來源 5/5）。
- `p8.py compare`（與核心版比對）：**CLEAN**，150/150 noted，missing=[] extra=0 uncertain=[]；keydiff=[]——fix1 後 ex.46 答案鍵已為葡語句子 `O Natal é na sexta, 25 de dezembro.`，與核心一致（初版 keydiff=[46] 已作廢）。
- `occlusion_audit.py`：**0 flags**。
- `freeze.py baseline`（核心完整性）：**8/8**（重建 SHA-256 一致，核心 SVG 無改動）。
- `freeze.py diff`（與核心版比對，adjudicate_freeze.py 裁定）：各版新增字串 +161/+155/+188/+158/+188/+123/+304/+1563；新增 CJK 字元 2927 個全部在表/家具/核心範圍內；刪除與新增的渲染字串全部可用源碼講解清單解釋。**PASS**。fix1 後重跑（2026-11-30 23:28 UTC）：新增 CJK 2935，exit 0。
- `check_edition.py`（源碼 AST 字面量差分）：刪除 456 個、新增 475 個字面量全部在講解清單內；全部 CJK 字元在表/家具/核心範圍內；繁體版未發現簡體專用字。**PASS**。
- `check_final50.py`：各 8 頁，各版詞數相同，multiset 相同，TO-FILL 12/12，P8 最小 10.125 pt。**PASS**。fix1 後重跑（2026-11-30 23:28 UTC）：詞數 855/837/751/872/905/826/692/1745。
- 危險的 3 條 SEG 鍵驗證（渲染文本 joined 檢查）：`O Natal é na sexta…`——P3 正文保留；P8 答案鍵現為葡語句子（fix1，與核心一致）；`Beatriz mora em Belo Horizonte.`——P8 故事段落保留，僅答案鍵翻譯；`As aulas voltam em 11 de fevereiro de 2027.`——P2 正文（小寫 `as aulas…`）保留，僅 P8 答案鍵翻譯。
- 簡繁獨立核實：繁體版源碼字面量中無簡體專用字（配對表檢查 0 個）；簡體版另行核實（見其 KIT）。兩版講解層各自原生撰寫，絕非轉碼：片名《復仇者聯盟：末日浩劫》/《复仇者联盟：毁灭日》、球隊名 帕梅拉斯/帕尔梅拉斯、佛朗明哥/弗拉门戈、週日/周日、盃/杯、十二碼/点球等用語各自按本地習慣。
- **fix2 門禁唯讀重跑（2026-12-01，見 `FIX2-LOG.md` §3，日誌在 `scratch-pt-zh-fix2/`）：** gates 17/17、p8 CLEAN（150/150，keydiff=[]）、occlusion 0、freeze baseline 8/8、freeze diff exit 0（新增 CJK 2935）、print/web 文字逐字相同（各 102,674 B，8 頁，TO-FILL 12/12）、P8 最小 10.125 pt、溢出掃查 0 flags。印刷成品未動（print/web SHA 與 §3 一致）。
- **fix2（m1）門禁全量重跑（2026-12-01 11:05 UTC，見 `FIX2-LOG.md` §6，日誌在 `scratch-pt-zh-tw-fix2/`）：** gates 17/17、p8 CLEAN（150/150，keydiff=[]）、occlusion 0、boxtitle 0 DEFECT（29 titles，282 body lines）、freeze baseline 8/8、freeze diff exit 0（新增 CJK 2933，較 fix1 後減 2，恰為 m1 一處改動；新增 Latin 299 串不變）、check_final50 PASS（print/web 文字逐字相同，TO-FILL 12/12，P8 最小 10.125 pt）、溢出掃查 0 flags；m1 三側核驗 25 PASS（verify_fix2m1b.py）。印刷成品為 m1 版（print/web SHA 見 §3）。

## 5. 來源

- 核心版 `production/2026-w50/core-pt/`（proofread-round2 零問題；事實、數字、日期見核心 KIT §5）。
- 講解層：面向台港讀者的繁體中文原生撰寫（翻譯表 `scratch-pt-fanout-C/tables_zh_tw.py`：SEG 193 鍵、TYP/INSTR、EVOUS_EXTRA、DISC_READER；家具 `furniture.py`）。W49 pt-zh-tw 版為結構先例，但 W50 核心講解層是葡萄牙語，W49 的中文→中文轉換未復用，全部從葡萄牙語直接新寫。**簡體版是獨立原生撰寫，不是本版轉碼。**
- 圖片 5 張：與核心版相同（PD/CC0；來源為 Wikimedia Commons Artist 欄位）。

## 6. 復現

```bash
# 轉換（在 core-pt 副本上應用；腳本位於 scratch-pt-fanout-C/）
tools/venv/bin/python transform50.py production/2026-w50/2026-w50-pt-zh-tw zh-tw
tools/venv/bin/python make_gates50.py production/2026-w50/2026-w50-pt-zh-tw zh-tw
tools/venv/bin/python check_edition.py production/2026-w50/2026-w50-pt-zh-tw zh-tw
# 構建（在版面目錄內）
tools/venv/bin/python run.py            # TOTAL 150
tools/venv/bin/python gates.py          # 17/17
# p8 / occlusion / freeze（在 repo 根目錄）
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-pt/svg/p8-avaliacao.svg --edition-p8 production/2026-w50/2026-w50-pt-zh-tw/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-pt-zh-tw/svg
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-pt/svg --edition-svg production/2026-w50/2026-w50-pt-zh-tw/svg
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w50/core-pt --core-svg production/2026-w50/core-pt/svg --out <scratch>
# 渲染（共享鎖 hidden_files/w50/render.lock.d；先確認記憶體 ≥500 MB）
#   render_one.sh 2026-w50-pt-zh-tw  — noclobber 取鎖，render.py + webpdf.py，核驗後釋放
tools/venv/bin/python check_final50.py production/2026-w50/2026-w50-pt-zh-tw 2026-w50-pt-zh-tw
# .text.md（core-ko textmd.py，從源碼匯出）
tools/venv/bin/python production/2026-w50/core-ko/textmd.py production/2026-w50/2026-w50-pt-zh-tw 2026-w50-pt-zh-tw production/2026-w50/2026-w50-pt-zh-tw/2026-w50-pt-zh-tw.text.md "A Lucerna 葡萄牙語週報 VOL.7（2026-W50，2026年12月7–13日）"
```

## 7. 校對記錄（製作方自查，SOP §8.1）

- 轉換腳本 `transform50.py`，193 個 SEG 鍵全部命中（未命中 0 個）。TYP/INSTR 按位置應用（`Complete` 同時是 typ 與 instr，禁止全域替換）。
- 源碼 AST 字面量差分、CJK 字元、簡繁互查、危險 3 句驗證（見 §4）。
- 8 張 cards 目檢（P1/P7/P8 繁體版直接看過；P2–P6 與簡體版同版式，gates·occlusion 全過；韓語版 8 張亦全看）：無溢出、重疊、孤標題；繁體中文講解、圖注、頁尾正常渲染；P7 讀者角（PT 範文 + PT 說明 + 繁體中文標籤·說明）正常；P8 答案分隔符、繁體中文簡析、範文正常。
- **譯註分隔符修正（2026-11-30）：** 簡繁兩版初版 gates 中 `gloss headwords survive in render` 一項 FAIL（25 條全缺）。原因：譯註值用無空格 `——` 連接葡語詞頭與中文釋義（`parcela——付款的一部分`），gate 取 `split()[0]` 得到整串，在渲染文本（D5 分 run 後帶空格）中查不到。修正：5 條 gloss 值改用核心版同款帶空格形式 ` — `（`parcela — 付款的一部分 · …`）。其餘 `——`（說明句、圖注等非 gloss 字串）未動。重建後 gates 17/17。
- **校對員判斷請求事項（供下一輪獨立校對）：**(1) 圖注 5 條譯為繁體中文——brief 明確把圖注列入講解層故譯，但 W49 先例是圖注保留葡萄牙語。(2) P7 語法正文三段保留葡萄牙語（W49 先例）。
- **fix1（2026-11-30，見 `scratch-pt-zh-fix1/FIX1-LOG.md`）：** 獨立校對 round1 的 M1 + m1–m2 全部修復並重渲染（print 21:24 UTC、web 23:27 UTC 僅 webpdf.py 補渲染）：M1 8 處 P8 簡析補譯；m2 `pênalti — 十二碼`、分隔符統一 ` — `；ex.46 答案鍵與簡體版同步改為葡語句子（p8 keydiff 現為 []）。**P5 數字框按協調員 18:33 裁定恢復三行葡語原句**（與 core-pt `content56.py:34–36` 逐字節一致；round1 m1 要求的「補譯第 1 行」是錯的，未執行）。`.text.md` 補 `## Answers` 附錄（150 條，與 P8 SVG 逐鍵一致）。fix1 後門禁重跑：gates 17/17、p8 CLEAN（keydiff=[]）、occlusion 0、freeze baseline 8/8、print/web 文本逐字相同、TO-FILL 12/12、P8 最小 10.125 pt。
- **fix2（M6，2026-12-01，見 `FIX2-LOG.md`）：** 獨立校對 round2 的 M6（`.text.md` 匯出丟內容）修復並由修復方重生成 `.text.md`（02:53 UTC，36,091 B，897 行，+32 行/−0 行）：5 條圖注 + 出處、配對詞 `a taça`（P4 B）/`a taça` + `a vela`（P8 F）、金句頁碼 `(Página 1)`/`(Página 3)` 各 1 處、`O TETRA` 小標題全部恢復；本收尾獨立重跑 verify_fix2.py（ALL PASS）與全部標準門禁（gates 17/17、p8 CLEAN、occlusion 0、freeze 8/8、print/web 一致、P8 最小 10.125 pt、溢出 0）。印刷成品未動，未重渲染。**本版 round2 m1（ex.112 簡析措辭）本次未修，待另派 fix2——已於同日由 m1 fix2 修復並收尾，見下一條。**
- **fix2（m1，2026-12-01，見 `FIX2-LOG.md` §6–§7）：** 獨立校對 round2 的 m1（ex.112 答案簡析措辭）修復並重渲染（print 08:56 UTC、web 08:57 UTC）：`content7.py:59` 改為「`«quando» + 虛擬式未來式：levantar`」，與 ex.109–111 同式，答案鍵 B levantar 未變；三側核驗（print/web 文字層 + P8 SVG）新簡析各 1×、舊措辭 0×；`.text.md` 按設計不受影響（附錄只給鍵），SHA 仍為 fix4 值 `f64eeb6d…`。門禁全量重跑通過（gates 17/17、p8 CLEAN、occlusion 0、boxtitle 0 DEFECT、freeze 8/8、check_final50 PASS、溢出 0）。**修完不等於定稿**，round3 由協調員另派。
- **獨立校對（SOP §8.4）尚未進行**——由協調員安排，本製作方不自行宣布完成。

## 8. TO-FILL — 待填項（7 項，與核心版相同）

| # | 項目 | 填入來源 | 位置 |
|---|---|---|---|
| A | 巴西盃決賽結果（比分 + 進球者） | ge.globo.com / CBF，12 月 6 日週日 | P1 §2；P1 quiz 8（答案）；P4 表；P8 120 |
| B | 第 38 輪結果 + 冠軍頒獎 + 最後兩支降級隊 | ge.globo.com，12 月 2 日週三 21 時 30 分 | P1 §4；P4 正文 + 表；P8 47 |
| C | 阿布扎比大獎賽冠軍 + Bortoleto/Câmara 名次 + 車隊第 7 名 Haas×Audi | F1 官方，12 月 6 日週日 10 時 | P4 正文 + 表 |
| D | Fuvest 第二階段作文題 | Fuvest，12 月 6 日週日 18 時公布 | P5 正文 |
| E | Unesp 第一階段結果 + 第二階段考場 | Unesp，12 月 7 日週一 | P1 日曆；P5 正文 |
| F | Spotify Wrapped 2026 日期，**僅當 Spotify 宣布時** | Spotify 官方（媒體猜 12 月 2 日週三——只是猜測） | P5 正文；P8 69/125 |
| G | CCXP26 閉幕亮點 | CCXP26 官方，12 月 6 日週日 | P5 正文 |

**不預寫比分。** 填數輪按來源填寫後重跑 `run.py` + 門禁。
