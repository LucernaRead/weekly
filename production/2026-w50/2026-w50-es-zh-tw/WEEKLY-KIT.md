# WEEKLY-KIT — La Lucerna · VOL.7 · 西班牙语 × 繁體中文讀者版（W50，C 組）

刊期：2026-12-07（週一）至 2026-12-13（週日）。目標語：西班牙語（es）。
讀者語：繁體中文（zh-tw）。擴散版：西班牙語核心（`production/2026-w50/core-es/`，
round2 零問題定稿）＋講解層繁體中文原生重寫。構建者自查本，不是最终定稿——最終定稿由獨立
校對員復核。

## 1. 規格與擴散方法

- 版式：8 版，4 欄，1950×2700 px/版；SOP §1.1。刊名 La Lucerna。VOL.7（台賬
  `production/volumes.json`：2026-W50=7，本構建未動）。
- 擴散方法：複製核心構建代碼（`content12/34/56/7/8.py`、`bslib4.py`、`svglib.py`、
  `run.py`、`render.py`），用字面映射把核心講解層（簡體中文）逐條譯成繁體中文
  （`map-tw.json`＋`extra-tw.json`，`apply_map.py` 按字符串 token 精確替換，
  並驗 (a) 非映射字面與核心逐字節一致、(b) 無簡體專用字殘留）。
  簡繁中文各獨立原生製作，絕不互譯——本版未引用簡體版任何文字，繁體字形
  按台港慣用寫法（如 週、讀、讓、頭條、即學即練、正式計票週、結果待填）。
  目標語正文（西班牙語）一字不動，見 §7 freeze 裁定。
- 練習：實測 150 題（統一編號 1–150，註冊表生成答案）。按級別：A2 47 / B1 75 /
  B2 28。按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。
  按題型（繁體名）：完成句子 47、單選 51、詞彙配對 12、判斷對錯 9、造句 7、
  句型轉換 6、克漏字單選 13、翻譯 4、寫作 1。範文 99 詞。
- P8 答案最小字號：10.125 pt（PyMuPDF 實測，SOP §1.1 下限 9.75 pt；低於
  11.25 pt 目標，按 §1.1 步驟 4 放行並記錄；與核心同值）。
- 輸出：print PDF `La-Lucerna-VOL7-es-zh-tw.pdf`（CairoSVG 全量渲染，8 頁，
  3,951,509 字節）；web PDF `La-Lucerna-VOL7-es-zh-tw-web.pdf`（`tools/webpdf.py`，
  879,597 字節，文字層與 print 版逐字節一致，見 §7）；文本導出
  `2026-w50-es-zh-tw.text.md`（SVG 導出，45,929 字節）；
  `ABSTRACT.txt`（繁體中文讀者版摘要，一行，無 ASCII 雙引號，見 §9）。

## 2. 逐版內容（與核心一致，講解層為繁體中文）

內容、事實、日期、題量與核心 KIT §2 逐版相同（核心
`production/2026-w50/core-es/WEEKLY-KIT.md`），此處只記擴散層：

- P1 頭版：欄名/講解/詞註/說明為繁體中文（頭條、即學即練、本週五大看點、
  正式計票週、結果待填、講解｜…正式計票 · 海外選票 · 宣布當選 · 絕對多數）；
  西班牙語正文、標題、TO-FILL 框與核心逐字一致。
- P2–P6：各版講解、題型名、練習說明、圖表註釋為繁體中文；西班牙語文章、賽程表、
  結果表、圖表數字與核心一致；TO-FILL 22 處原樣保留（見 §6）。
- P7 精講：三級語言點講解、易錯診所點評、本週生詞釋義、讀者園地編輯部說明、
  金句譯註、下期預告說明為繁體中文；金句 8 條為本期正文原句（西班牙語），
  金句核查 8/8（正文 1 次＋P7 1 次）。
- P8 測評＋答案（38 題，A–H 與核心同結構）：題型名、答案分隔符為繁體中文
  （— 第N版 —）；答案 1–150 全數印刷，每題一句繁體中文簡析；範文題標 ✓，
  範文 99 詞。

## 3. 本週金句（與核心相同，見核心 KIT §3；繁體譯註見 P7）

1. «El escrutinio general es del 4 al 7 de diciembre.»（P1）
2. «Las nuevas Cortes se constituyen el 23 de diciembre.»（P1）
3. «El martes 8 es festivo en toda España.»（P2）
4. «El mercado de la Plaza Mayor abre hasta el 31 de diciembre.»（P2）
5. «La tercera vela se enciende el domingo 13 de diciembre.»（P3）
6. «La jornada 16 se juega del viernes 11 al lunes 14 de diciembre.»（P4）
7. «GTA VI salió el 19 de noviembre de 2026.»（P5）
8. «Leer un resultado es leer también su fecha.»（P6）

## 4. 趨勢 / 事實來源

與核心 KIT §4 相同（趨勢池 `hidden_files/w50/trends/es.md`、大選約束、日期核實、
待核實三項、紅線）。擴散版不新增事實、不改寫任何事實；講解層只解釋核心已有內容。

## 5. 圖片

與核心 KIT §5 相同（P1 編輯部線描投票箱、P3 1853 年 Teatro Real 照片 PD、
P7 祈禱書、P8 天鵝鋼筆、頂欄三色蛾；CC-BY-SA 的 Congreso 照片與 Ponzano 獅子
仍排除）。圖片文件隨構建代碼複製，未改動。

## 6. TO-FILL（待補填清單）

與核心 KIT §6 逐字相同：**「[TO-FILL]」字樣共 22 處**（SVG、`text.md`、
PDF 文字層三處一致），數值槽位 17 個、標題/表頭標記 5 個（P1 結果框 7 處、
P6 結果表 12 處、P4 賽果 3 處）。本版未預寫任何一處；填數輪由協調員統一更新
核心＋全部版本＋重校。填數一致性要求（勝者須與 P6 正文一致，PP / Feijóo）
同樣適用，見核心 KIT §6。

## 7. 構建命令與門禁輸出（2026-11-30，構建＋接續核查兩輪）

構建（上一任，15:45 渲染）：

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-es-zh-tw
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py   # 需渲染鎖，見 render_lock.sh
```

接續核查（本輪，未重渲染——產物與門禁日誌逐項復核屬實，見 §8）：

```sh
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-es/svg \
    --edition-svg production/2026-w50/2026-w50-es-zh-tw/svg
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/2026-w50-es-zh-tw/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 <重建核心 baseline>/svg/p8-ejercicios.svg \
    --edition-p8 production/2026-w50/2026-w50-es-zh-tw/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-es-zh-tw/svg
```

- `run.py`：0 條 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；MODELO 99 詞；ALL DONE。
- `render.py`：print PDF 3,950,325 字節；web PDF 878,081 字節，文字層 46,671 字節；
  570 distinct chars，字體 Newsreader / Noto Sans CJK TC / Noto Serif CJK TC /
  UnifrakturMaguntia。
- `freeze.py diff`（vs 核心已發 SVG）：P1–P7 移除串均為中文講解層（P1 26 移除中
  24 含 CJK，P2–P7 同類，西班牙語正文句零移除；簡體探針字符零命中），新增串為
  繁體中文講解＋西班牙語引詞（講解中引用的西語詞）；P8 移除/新增的西班牙語句為
  答案重編號所致（核心已發 P8 只印本版 38 題、編號 1–38；本版印全卷 150 題、
  編號 1–150，句子本身相同）。
- `freeze.py baseline`（核心代碼重跑，本輪復跑）：7/8 SVGs byte-identical；
  P8 DIFF——**不是本版問題**：核心已發 `svg/p8-ejercicios.svg`（13:56）只印
  本版 38 題（編號 1–38），而核心 PDF（13:23/13:24，文字層含 150 題答案、
  8 個 — PÁGINA — 分隔符）與核心 KIT §9 記錄的 P8 哈希（e8c7d98f…，即重建值）
  均為全卷 150 題。系 13:56 有人單跑 `content8.py` 覆蓋了核心 P8 SVG（單跑時
  REG 只有 P8 的 38 題）；核心 PDF 不受影響。本版未動核心任何文件，見 §8。
- `p8.py extract`：**150/150**（編號 1–150 連續無缺重）。
- `p8.py compare`：vs 核心已發 P8 SVG 為 **PARSE_FAIL（核心側）**——核心已發
  P8 只有 38 條，工具要求 150 條，無法解析（見上條）；vs **重建核心 baseline
  P8：CLEAN**（missing=[]、extra_count=0、uncertain=[]；keydiff=[137, 138]，
  屬翻譯題答案本身為譯句、按讀者語重定向，工具說明 keydiff 僅作提示，不判失敗）。
- `keycheck_fanout.py`（REG vs P8 印刷鍵）：印刷答案 149＋#62 鍵在第二行續行
  （keycheck 正則未接續行，報 MISSING；`p8.py` 計為 150/150，目檢 P8 卡
  62. 行確有「— empezar → ha empezado」）；金句核查 8/8。兩條 UNPARSED 為
  答案跨行續行（Q139 鍵 "empezado"、Q97 註釋 "general = 正式計票"），已核對無誤。
- `occlusion_audit.py`：自檢 OK（6 類 planted 全部觸發，clean controls 靜默）；
  **0 flags**。
- print/web PDF 文字層（PyMuPDF）：均為 45,402 字節，逐字節一致；均為 8 頁。
- P8 答案最小字號：PyMuPDF 實測 **10.125 pt**（≥ SOP §1.1 下限 9.75 pt）。
- 文本導出：`extract_text2_fanout.py` 從當前 SVG 導出，45,630 字節、1,891 行；
  本輪從當前 SVG 重導比對，逐字節一致；TO-FILL 22 處。
- 渲染鎖：本輪未補渲染，未取鎖。上一任渲染（15:45）後已按合規腳本釋放；
  合規 `render_lock.sh`（noclobber 原子創建、寫完讀回、存在即 10 秒輪詢最多
  20 分鐘、stale 僅 mtime 超 30 分鐘且無 render.py 進程、放鎖前驗 owner）在
  `scratch-es-fanout-C/`，隔離測試 T1–T6 全過。如需補渲染，須用該腳本取鎖，
  串行逐版、渲染前 `free -m` ≥500MB。

### C-1 同步重渲染（2026-12-01 11:18–11:19 UTC，見 §11）

- 改動：核心 fix1 兩處（國王杯 1/16 決賽 15–17 日窗口）同步進本版源碼，
  其餘一字不動；Q75 `jugar` 完好。
- 構建：取鎖第 2 次嘗試（11:18:29Z，88 次輪詢，見 SYNC-LOG）；`run.py`
  全量重跑 TOTAL 150，0 條 FLOW OVERFLOW / HEAD TOO WIDE；`render.py`
  （print 3,951,262 字節；web 879,084 字節，文字層 46,704 字節）；
  `.text.md` 從當前 SVG 重導，45,776 字節、2,134 行。
- 門禁（`run_gates_syncC1.py zh-tw`，日誌 `gates-zh-tw.log` /
  `gates-zh-tw.json`，見 §11）：`freeze.py diff` rc=0（新增 CJK 1,015 字、
  新增拉丁串 6 條，與 Q75 輪一致；西班牙語正文凍結）；`p8.py extract`
  150/150；`p8.py compare` 對核心 P8 **CLEAN**（missing=[]、extra=[]、
  keydiff=[137, 138]，翻譯題註釋按讀者語重定向，預期差異）；
  `occlusion_audit.py` 自檢 OK，**0 flags**；欄頭出框掃查
  （`sweep_text_overflow_syncC1.py`）**0 flags**；print/web PDF 文字層逐頁
  相同（`pdftotext` 各 46,704 字節，逐字節一致）；P8 答案最小字號 10.125 pt
  （≥ SOP §1.1 下限 9.75 pt）；TO-FILL 22 處四處一致（SVG / `.text.md` /
  print / web）；C-1 舊串「el 16 y el 17」四處 0 命中，新串「del 15 al 17」
  P4 整串在位、P1 跨行折行在位（「del 15 al」＋次行「17.」）；Q75 `jugar`
  SVG 4 處、`jugando` 全版 0 命中。

## 8. 自校記錄（構建者自查＋接續核查，SOP §8）

- 上一任進度核查（本輪復核，全部屬實）：三版渲染 15:42–15:45 完成；zh-tw 版
  內容映射、運行、渲染、門禁日誌齊全；復用：zh-tw 版 SVG/PDF/卡片/文本導出/
  ABSTRACT、freeze/occlusion/keycheck 日誌、`map-tw.json`、`render_lock.sh`
  合規版；重做：無內容重做——本輪只做復核性重跑（freeze diff、p8 extract/
  compare、occlusion、print/web 文字層、P8 字號、文本導出重導比對），
  均未改動版面文件；新增：本 KIT、freeze-base2 重建核心 baseline 及
  p8-vs-baseline 比對（為核實核心已發 P8 stale 問題所做，見 §7）。
- 全文通讀：`2026-w50-es-zh-tw.text.md` 全 1,891 行逐版讀過；150 題答案逐題重推
  （註冊表 vs 印刷鍵，`p8.py` 150/150）；金句 8/8；TO-FILL 22 處三處一致。
- 8 版卡片目檢（P1/P6/P7/P8 逐張看過；P2–P5 由 occlusion 0 flags＋freeze
  裁定＋金句核查覆蓋）：P1 頂欄/目錄/詞欄、P6 結果表與圖表、P7 金句與來信、
  P8 答案區均實際看過，無溢出、重疊、壓頁腳；講解層為繁體中文，無簡體字殘留
  （簡體探針字符零命中）；TO-FILL 框完整。
- 未做：未跑 insert.py、未 commit、未 push、未發 Discord；未動核心文件；
  未預寫 TO-FILL；`production/volumes.json` 未動。
- 定稿與否待獨立校對復核，本構建不宣布定稿。

## 9. 最終文件（2026-12-05 fix2+fix4 同步重渲染後實測值，見新 §12；C-1 值見 §11 保留為歷史）

- `La-Lucerna-VOL7-es-zh-tw.pdf`（print）：3,951,509 字節，SHA-256 4d309d8760cfc8a87e9d100fb430e4505b2b003329b73fc5474e5f630760cefd
- `La-Lucerna-VOL7-es-zh-tw-web.pdf`（web）：879,597 字節，SHA-256 2c461f012daf0ed4b2f648aa374358cf0a0077394908a243d1c08d08144effac
- `2026-w50-es-zh-tw.text.md`：45,932 字節，2,134 行，SHA-256 cac26ce8e41294627a3ff48743c3c0891bbc20dfaadeabd6b44bf4967b93daca（2026-12-05 round5 T1/T2 手工並回後實測值，見 FIX-LOG.md；print/web/SVG 未動）
- `ABSTRACT.txt`：一行，繁體中文讀者版摘要，無 ASCII 雙引號。
- 8 張 `cards/*.png`（1950×2700）與 8 張 `svg/*.svg`（SVG 哈希 12 位前綴：
  P1 8d7039c6b7df、P2 6d5dac85bb8b、P3 2ab0f09f7746、P4 ea6418da58d6、
  P5 1f6cceaff4ed、P6 01a3e44cff45、P7 a597194a8b73、P8 95bbe5172cfa；
  僅 P1、P2、P3、P8 四頁變——即本次同步四處，其餘 4 頁與改前逐字節相同）。
- 本 KIT、`ABSTRACT.txt`、文本導出與構建源碼均在
  `production/2026-w50/2026-w50-es-zh-tw/`；門禁日誌在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-fanout-C/`
  （run-2026-w50-es-zh-tw.log、render-2026-w50-es-zh-tw.log、
  freeze-2026-w50-es-zh-tw.log、freeze2-2026-w50-es-zh-tw.log/.json、
  p8-2026-w50-es-zh-tw.log、p8c2-2026-w50-es-zh-tw.log/.json、
  p8e2-2026-w50-es-zh-tw.log/.json、occlusion-2026-w50-es-zh-tw.json、
  occlusion2-2026-w50-es-zh-tw.log/.json、keycheck-zh-tw.log、reg-zh-tw.json、
  freeze-base2.log、freeze-base2/build-copy/svg/、render_lock.sh）。

## 10. Q75 同步收尾（2026-12-01，核心 fix3 對齊，C 組）

- 改動（只改 Q75 相關）：`content56.py` 登記源 Q75 答案鍵 `jugando`→`jugar`、
  註釋 `jugar → jugando`→`dejar de + 不定式`；題頭橋接句（L89）補 dejar de 提示：
  「用動名詞（-ando / -iendo）補全句子，注意 dejar de 後接不定式。」。
  其餘內容與 22 處 TO-FILL 不動；核心文件未動。
- 改後核驗（五處一致）：P8 SVG、print 文字層、web 文字層、`.text.md` 均印
  `75. jugar — dejar de + 不定式`；`jugando` 全版 SVG / `.text.md` / 雙 PDF
  文字層 0 命中；P5 SVG 橋接句全文在位；TO-FILL 精確計數 22 處，四處一致
  （SVG / `.text.md` / print / web）；其餘 6 頁 SVG 與改前逐字節相同。
- 重渲染：2026-12-01 02:11:49–02:13:35 UTC（合規鎖 `es-sync-C`，單鎖串行三版），
  `ALL 3 RENDERED OK 2026-12-01T02:13:35Z`；run.py 全量重跑 TOTAL 150，
  0 條 FLOW OVERFLOW / HEAD TOO WIDE；P5/P8 卡片隨之重生成
  （p5-juventud.png 699,471 字節，p8-ejercicios.png 1,314,132 字節）。
- 登記表：REG 由 run.py 全量重跑在進程內重建（版內無獨立 registry.json 文件）；
  `scratch-es-fanout-C/reg-zh-tw.json` 為 fanout 舊快照（仍印 `jugando`），未動，
  在 C 組紅線範圍外。
- 門禁復跑（2026-12-01 02:16–02:17 UTC，`run_gates_syncC.py`）：
  `freeze.py diff` rc=0（新增 CJK 1,015 字為繁體講解層，新增拉丁串 6 條為
  讀者語講解＋答案註釋，預期內；西班牙語正文凍結）；
  `p8.py extract` 150/150；`p8.py compare` 對 fix3 核心 P8 **CLEAN**
  （missing=[]、extra=[]、keydiff=[137, 138]，翻譯題註釋按讀者語重定向，預期差異）；
  `occlusion_audit.py` 自檢 OK，**0 flags**；欄頭出框掃查
  （`sweep_text_overflow_syncC.py`）**0 flags**；print/web PDF `pdftotext`
  46,706 字節、逐頁文字相同；P8 答案最小字號 10.125 pt
  （≥ SOP §1.1 下限 9.75 pt）；`.text.md` 45,665 字節、1,892 行。
- 門禁日誌在 `hidden_files/w50/scratch-es-sync-C/`（`gates-syncC.log`、
  `gates-zh-tw.json`、`freeze-diff-zh-tw.json`、`p8-extract-zh-tw.json`、
  `p8-compare-zh-tw.json`、`occlusion-zh-tw.json`、`sweep-sync-C.log`、
  `SYNC-LOG.md`）；渲染日誌 `render-all-sync-C.log`、`run-sync-C-zh-tw.log`、
  `render-sync-C-zh-tw.log`。
- 未做：未跑 insert.py、未 commit、未 push、未發 Discord；未動核心文件；
  未做校對結論（round1 漏查 Q75 的重校由協調員另派）。

## 11. C-1 同步（2026-12-01，es-en round2 核心級 C-1，C 組）

- 依據：es 核心 fix1（`content12.py:145` P1、`content34.py:126` P4 兩處
  `"el 16 y el 17"` → `"del 15 al 17"`；四源一致 15–17 日窗口；核心 proof4
  0 問題重新定稿，print SHA `a1e525d0…`）。
- 改動（只改兩處源碼）：`content12.py:145`：
  `Los dieciseisavos, el 16 y el 17.` → `Los dieciseisavos, del 15 al 17.`；
  `content34.py:126`：
  `Los dieciseisavos son el 16 y el 17 de diciembre` →
  `Los dieciseisavos son del 15 al 17 de diciembre`。其餘一字不動；
  Q75 `jugar` 四處完好，`jugando` 保持 0 命中；TO-FILL 22 處原樣保留。
- 改後核驗（四層一致）：舊串「el 16 y el 17」在 SVG / `.text.md` / print
  文字層 / web 文字層均為 0 命中；新串「del 15 al 17」P4 整串在位，
  P1 因欄寬折行分為「del 15 al」＋次行「17.」兩行（SVG 逐元素核實），
  四層均在位；`jugar` SVG 4 處、`jugando` 全版 0 命中。
- 重渲染：2026-12-01 11:18–11:19 UTC（合規鎖，取鎖第 2 次嘗試、
  11:18:29Z 取得，88 次輪詢）；`run.py` 全量重跑 TOTAL 150，0 條
  FLOW OVERFLOW / HEAD TOO WIDE；`render.py` 含 webpdf.py；`.text.md`
  從當前 SVG 重導。
- `.text.md` 導出器說明：本次重導用 `scratch-es/extract_text2_w50.py`
  （本輪規定腳本，與 zh-cn、ko 同）；舊版（Q75 輪，SHA `c5cc32d4…`，
  備份在 `scratch-es-sync-C/2026-w50-es-zh-tw.text.md.new`）由舊版
  fanout 導出器生成。逐字元比對（空白折疊後，相似度 0.9985）：除標題行
  與兩處 C-1 句外無內容增減——標題行由 `# 2026-w50-es-zh-tw` 變為
  `# 2026-w50-es-es`（該腳本第 174 行寫死核心 slug，三版皆同）；
  另有兩行在本頁內換位（P4「第16輪十場比賽（賽程，賽果待填）」、
  P6「la mayoría absoluta es 176」），文字本身不變；其餘差異僅為折行
  位置不同（1,892 → 2,134 行）。未手改 `.text.md`。
- 門禁復跑（2026-12-01，`run_gates_syncC1.py zh-tw`）：
  `freeze.py diff` rc=0（新增 CJK 1,015 字、新增拉丁串 6 條，與 Q75 輪一致；
  西班牙語正文凍結）；`p8.py extract` 150/150；`p8.py compare` 對核心 P8
  **CLEAN**（missing=[]、extra=[]、keydiff=[137, 138]，翻譯題註釋按讀者語
  重定向，預期差異）；`occlusion_audit.py` 自檢 OK，**0 flags**；
  欄頭出框掃查（`sweep_text_overflow_syncC1.py`）**0 flags**；
  print/web PDF `pdftotext` 各 46,704 字節、逐頁文字相同；
  P8 答案最小字號 10.125 pt（≥ SOP §1.1 下限 9.75 pt）；TO-FILL 精確計數
  22 處，四處一致（SVG / `.text.md` / print / web）。
- 門禁日誌在 `hidden_files/w50/scratch-es-c1-sync-C/`（`gates-zh-tw.log`、
  `gates-zh-tw.json`、`freeze-diff-zh-tw.json`、`p8-extract-zh-tw.json`、
  `p8-compare-zh-tw.json`、`occlusion-zh-tw.json`、`hashes-zh-tw.txt`、
  `run-zh-tw.log`、`render-zh-tw.log`、`SYNC-LOG.md`）。
- 未做：未跑 insert.py、未 commit、未 push、未發 Discord；未動核心文件；
  未做校對結論——修完 ≠ 定稿，round3 全量校對由協調員另派。

## 12. fix2+fix4 同步（2026-12-05，核心 fix2/fix4 對齊，C 組）

- 同步源：核心 fix2（2026-12-05 04:18 UTC，FIX2-LOG.md）+ fix4（2026-12-05 11:25 UTC，
  FIX4-LOG.md）；核心 round6 定稿（print `f6e4bc8f…`、web `7701bdc6…`、text `5a24d699…`）。
  本版此前未同步 fix2/fix4（改前源碼 7 處舊串全在位；本版 FIX-LOG.md 是 `.text.md`
  T1/T2 換位修復，不是核心同步）。
- 改動（只改核心層 6 行，其餘內容與 22 處 TO-FILL 不動；核心文件未動）：
  - D3（`content34.py:25`）：《Trinidad》導演歸屬錯——`de Paz Vega` →
    `de Laura Alvea y José F. Ortuño`（fix2）。
  - BREVES（`content12.py:148`）：LA RAE 簡訊——舊行
    `El jueves 3 vota a su director: ¿renueva Muñoz Machado? (Página 3)` →
    `El jueves 10, nuevo director. (Página 3)`（fix4 改寫，fix2 縮短版已併入）。
  - N1（`content12.py:186`）：P2 框題——`EL PUENTE, COMUNIDAD A COMUNIDAD` →
    `EL PUENTE`（fix2）。讀者語 gloss `各地放假一覽` 原樣保留（PIL 量算新框題 advance 302.3px，框內餘 ~102.2px；核心同框 gloss 為簡體 `各地放假一览`，實收餘量 18.0px——本版 PIL 餘量更大源於字體度量差異，門禁以 boxtitle_check 實測為準，見下）。
  - D4-1（`content34.py:23`）：P3 RAE 段重寫——12-01 撤選、12-03 首輪無人過半、
    12-10 兩人第二輪（fix4；逐字照搬核心）。
  - D4-3 Q41（`content34.py:95–96`）：鍵 C→B；題幹改為 12-10 兩人對決
    `El jueves 10, la dirección se decide entre...`；註釋按讀者語譯為
    「12月10日第二輪投票決出新院長」（註的語言隨講解層語言）。
  - Q41 中文注縮短（zh-tw 專有，見 SYNC-LOG §2）：直譯注「12月10日第二輪在 Fernández-Ordóñez 與 Cebrián 之間決出新院長」全串 456.7px、P8 答案欄占 2 行，而改前 zh-tw P8-keys 僅餘 19.7px（末行 span 下緣 1905.2pt，底限 1920pt），+1 行（約 20.9px）即溢出（ja 前例）；注縮短為「12月10日第二輪投票決出新院長」（全串 242.0px，1 行，與改前同行數），人名在題幹西語選項與 P3 段中均在位。
  - P3 圖註（`content34.py:34`）：`caption(..., CW, ...)` → `caption(..., CW - 8, ...)`
    （fix2 第四項；任務書未單列、按核心現行源碼照搬）。
- 改後核驗（源碼 + SVG + `.text.md` + print/web 文字層）：7 處舊串 0 命中
  （`de Paz Vega`、`¿renueva Muñoz Machado? (Página 3)`、`COMUNIDAD A COMUNIDAD`、
  `renueva como director por un tercer mandato`、`Muñoz Machado necesita`、
  `dos tercios`、`El jueves 3 vota a su director`）；6 處新串各 1 處
  （`de Laura Alvea y`、`José F. Ortuño` 兩半各 1 處——人名跨欄斷開，兩半順序在位；
  `El jueves 10, nuevo director. (Página 3)`、`no se presenta a la reelección`、
  `segunda votación entre Inés`、`la dirección se decide entre`）；Q41 印 `41. B`；
  Q75 仍印 `75. jugar`，`jugando` 0 命中；TO-FILL 22 處四處一致。
  P3 圖註首行右緣 1346.4pt（≤ 欄右緣 1396.5pt）；BREVES LA RAE 行
  下緣 1708.9pt（＜ 框底 1717.5pt）。
- 重渲染：2026-12-05 14:42–14:50 UTC（合規鎖 `es-sync-c-fix24-35387-20261205T144200Z`，
  見 `render-all-sync-c.log`），`run.py` / `render.py` 均 rc=0，
  0 條 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150。
- 門禁（`run_gates_sync_c.py`，日誌 `hidden_files/w50/scratch-es-sync-c/`）：
  `freeze.py diff` rc=0（對照 fix4 核心 SVG；P1–P7 繁體講解層
  新增 CJK 1017 字、新增拉丁串 7 條，預期內；P8 +236/-207 串為繁體答案註釋）；
  `p8.py extract` 150/150；`p8.py compare` **CLEAN**（missing=[]、
  keydiff=[137, 138]，翻譯題註釋按讀者語重定向，預期差異）；
  `occlusion_audit.py` 自檢 OK、**0 flags**；`boxtitle_check.py` **0 DEFECT，0 OBSERVE**（N1 框題缺陷已清零，改前 +102.5px → 本輪 0 DEFECT）；
  `spill_sweep.py` **0 SPILL**；欄頭出框掃查（`sweep_text_overflow_sync_c.py`）**0 flags**；
  print/web 文字層 46879/46879 字節、逐頁文字相同；
  P8 答案最小字號 10.125 pt（≥ SOP §1.1 下限 9.75 pt）；
  `.text.md` 45929 字節、2137 行。
- 新產物 SHA/尺寸見 §9（print `4d309d87…`、web `2c461f01…`、
  text.md `e9568549…`）。SVG 哈希變化僅 P1、P2、P3、P8（預期）。
- `.text.md` 導出說明：本次重導與改前逐空白比對，字符數僅 +112（即同步替換本身；
  行數 1,893 → 2,137 為導出器重斷行所致，內容無增減——與 C-1 輪同款重斷行現象）。
- 未做：未跑 insert.py、未 commit、未 push、未發 Discord；未動核心與其它版；
  freeze baseline 未重跑（屬核心重渲染，超出同步範圍；p8 compare 已對 fix4
  實測核心 P8 做對照，extract 150/150）。
- 後續：修完不等於定稿——本版待重校（協調員另派），一整輪零問題方可定稿。
  改前既有問題（round4 D3/B1/N1 中的 D3 與 B1 已由本次同步修復；N1 框題已清零）
  以外的遺留見 SYNC-LOG。

## 13. round5 T1/T2 回歸 `.text.md` 手工並回（2026-12-05，見版目錄 `FIX-LOG.md`）

- 修復：T1 P4 副標題並回表頭（新 L753
  `LA JORNADA 16　LOS DIEZ PARTIDOS　第16輪十場比賽（賽程，賽果待填）`）；
  T2 P6 表頭後半句並回表頭（新 L1225
  `EL CONGRESO: 350 ESCAÑOS　la mayoría absoluta es 176`）。兩處均與 2026-12-01
  復位行逐字同款，全角空格分隔。僅改 `.text.md`，未重渲染、未動源碼/SVG/雙 PDF。
- 根因：2026-12-01 手工復位被本次同步重導出覆蓋，兩處原樣復發。
- 核驗：`verify_fix.py` ALL PASS（並回行在位、碎片單獨行消失、其餘內容逐行不變、
  TO-FILL 22 處、print/web P4/P6 文字層單行一致、PDF/SVG 未動）。
- 新 `.text.md` SHA/尺寸見 §9（`cac26ce8…`、45,932 字節、2,134 行）。
- 警告：未修導出器，下次重導出會再次丟失本修復——重導出前須先修導出器（治本另派）。
- 修完不等於定稿：待另派第 6 輪全量校對。
