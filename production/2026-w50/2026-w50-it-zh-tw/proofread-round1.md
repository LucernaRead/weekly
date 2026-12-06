# W50 it-zh-tw 獨立校對第 1 輪報告（fix9+fix10 render4）

- **版**：it-zh-tw（目標語意大利語，讀者母語繁體中文）
- **刊期**：2026-w50（2026-12-07–2026-12-13），VOL.7
- **校對員**：獨立校對員，懷疑視角（不采信舊結論）
- **校對日期**：2026-12-05（UTC 15:30 之後）
- **核心對照**：core-it（fix10，build 16；實測 print `0b566ad7…`、web `719354c1…`、text `90914e84…`，與 FIX10-LOG 逐字節一致）
- **校對對象**：fix9+fix10 同步重渲 render4（2026-12-05 15:02–15:07Z）
- **版目錄**：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-it-zh-tw/`
- **Scratch**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-zh-tw-round1/`（門禁產物均在其中）
- **說明**：版目錄原有一份同名報告（2026-12-04，對 12-02 舊渲染，已定稿前狀態），本輪覆寫前已備份至本輪 scratch `proofread-round1-2026-12-04-backup.md`。本輪為 render4 的全新一輪全量校對，輪次編號按任務書。

## 結論：定稿

本輪為 fix9+fix10 重渲後（render4）的完整獨立全量校對：三產物 SHA 與 SYNC-LOG / KIT 逐字節一致；12 項機械門禁獨立重跑全綠（與 render4 記錄逐字節相同）；fix9 五句 + fix10 Q18 `(andare)` 在 text.md 與 print PDF 中全部在位，舊裸題幹 0 殘留；round1（12-04）的兩項問題全部落地解決——① freeze 7/8 已解決（核心現為 build 16，本版與核心差分修串 0），② P4「il girone」已由 fix9 補入 P4 正文；150 題逐題重推、答案附錄 distinct 150、P8 鍵抽查全過、全部 Nota 詞逐頁核查通過、8 張卡片逐張目檢、TO-FILL 7 處原樣保留、繁體版簡體獨用字逐字複核 0 命中——**本版層零問題，零缺陷**。僅 4 項觀察（沿用 3 項 + 新增 1 項 KIT 文檔數字），均不阻塞定稿（見「觀察」）。

> 範圍說明：freeze baseline（自複現渲染）本輪**未獨立重跑**——任務書明令本輪不渲染，該門禁須重跑 render.py。替代核驗：本版 8 張 SVG 哈希與 render4 門禁記錄逐字節相同，核心 SVG 哈希與 FIX10 build 16 逐字節相同，render4 的 baseline 8/8 記錄與盤上狀態一致。本輪其餘 11 項門禁均為獨立重跑。

## 三產物核對（與 SYNC-LOG / KIT 逐字節一致）

| 產物 | 大小 | SHA-256 |
|------|------|---------|
| Print PDF `La-Lucerna-VOL7-it-zh-tw.pdf` | 13,395,648 B | `d761cd5c7c15ad0c69a168f8549c0f8b58a04fc752ad4c17f34185bdfaa3ec0c` |
| Web PDF `La-Lucerna-VOL7-it-zh-tw-web.pdf` | 1,467,300 B | `45f02fa994e85fbba720477b7e98112832d725b56ae1668ba5bd43a8331c5a47` |
| Text `2026-w50-it-zh-tw.text.md` | 44,488 B，1329 行 | `5e29134cf3ceb2bbcd160d53bd2c1c5798f3c16dc868855d04a95724e6010a1a` |

- 雙 PDF 各 8 頁；KIT 交付物節所載三產物大小、SHA、行數與盤上實測完全一致；卡片 mtime 均為 2026-12-05 15:04（render4）。

## 門禁逐項結果（獨立重跑，Python 一律 `tools/venv/bin/python`，輸出進本輪 scratch）

| 門禁 | 要求 | 實測 | 結果 |
|------|------|------|------|
| freeze.py diff 核心 vs 本版 | 無核心修串殘留 | 新增 CJK 2458 字、新增 Latin 串 243（與 render4 一致）；17.30 / 7ª / 18.20 / 6ª 增減均 0 | PASS |
| adjudicate_it_c.py | PASS | Layer A 未解釋 0；Layer B 未解釋 0；CJK 新增 2458；Latin 新增 243 | PASS |
| p8.py extract | 150/150 | 150/150 noted | PASS |
| p8.py compare vs 核心 | CLEAN | CLEAN，missing=[]，extra=[]，keydiff=[150]（Q150 註解改向，信息性，與前輪同） | PASS |
| occlusion_audit.py | 0 flags | 自檢 OK（6 類 planted 全觸發，乾淨對照靜默）；**0 flags** | PASS |
| boxtitle_check.py | 0 DEFECT | 0 DEFECT，24 titles，229 body lines | PASS |
| spill_sweep.py | 0 SPILL | 0 SPILL，29 boxes，85 candidates，85 OBSERVE | PASS |
| sweep_it_C.py（右緣溢出） | 0 flags | 0 flags | PASS |
| Print/Web 文字層 | 逐頁一致、非空 | 8 頁逐頁 identical；pdftotext 各 **45,185 B，逐字節相同** | PASS |
| P8 最小字號 | ≥ 9.75pt | print 與 web 均 **9.75pt**（keys-zone 與頁 min 同，與核心同） | PASS |
| .text.md 答案附錄 | 150 distinct | distinct 150（1–150 全有，無缺無多） | PASS |
| 簡體獨用字掃描 | 0 命中 | 为/说/国/学/义/发/对/让/头/读 逐字 codepoint 計數均為 0（見下節） | PASS |

- 本輪門禁輸出與 render4 的 `gates-zh-tw.json` 逐項比對：SVG 哈希、freeze tail、p8 compare、occlusion、boxtitle、spill、sweep、adjudicate **全部逐字節相同**，無漂移。
- freeze baseline：未獨立重跑（見結論範圍說明）；替代核驗一致。

## 點名核查 1——fix9 五句 + fix10 Q18（`verify_fix9fix10.py` 獨立重跑，rc=0，VERIFY PASS）

| 項 | text.md | print PDF | SVG |
|----|---------|-----------|-----|
| P2 presepe 句「In molte piazze c'è anche il presepe, con le statuine e le luci.」 | ×1 | ×1 | p2 `presepe` ×3（講解行 + 新句 + 練習 D 詞庫，與核心 build 16 同數） |
| P4 pareggi 句「due pareggi senza gol」 | ×1 | ×1 | — |
| P4 rimonta 句「La Roma, seconda a due punti, sogna la rimonta sulla Lazio capolista.」 | ×1 | ×1 | — |
| P4 girone 句「Domenica 6 dicembre, a Belfast, l'Italia scopre il girone di Euro 2028: i dettagli sono a pagina 1.」 | ×1 | ×1 | — |
| P6 copertura 句「Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti.」 | ×1 | ×1 | — |
| Q18 新題幹「Noi ___ (andare) al mercatino di Bolzano.」 | ×1（text.md 第 263 行） | ×1 | p2 `(andare)` ×1 |
| Q18 舊裸題幹「Noi ___ al mercatino di Bolzano.」 | ×0 | ×0 | — |

## 點名核查 2——P4「il girone」：已解決，不阻斷定稿

- **現狀**：fix9 已將該詞補入 P4 正文（「E in Europa?」段末，見上表 girone 句）。print P4 `girone` ×2（正文新句 ×1 + 講解行 ×1）；核心 build 16 的 P4 同為 ×2，句式逐字相同。
- **裁決**：round1（12-04）問題 ② 已落地關閉。本輪 SOP §8.1 逐頁核查：P4 五個講解詞 capolista / pareggio / rimonta / girone / rigori 在 P4 正文或練習中全部出現（girone 除講解行外另有正文 1 處）。**不阻斷定稿。**

## 點名核查 3—— legacy 數字（6ª / 7ª / 18.20 / 17.30）

| 項 | 應為 | 實測 |
|----|------|------|
| P6 排名句 | 「Nel ranking stagionale l'Italia è 6ª con 9,214 punti.」×1 | print p6 ×1、web p6 ×1、SVG p6 ×1、text.md 第 717 行 ×1；卡片目視確認在位 |
| 6ª 其餘 | 僅正當「La 6ª giornata」用法 | text.md 另 ×2（第 411、719 行，皆為「La 6ª giornata」）；SVG p4 ×1、p6 另 ×1（同句）；無其他 6ª |
| 7ª | 0 處 | SVG 全體 0、雙 PDF 0、text.md 0 |
| 18.20 | P2 ×3 | SVG p2 ×3、print p2 ×3、web p2 ×3、text.md ×3 |
| 17.30 | 0 處 | SVG 全體 0、雙 PDF 0、text.md 0 |

## 點名核查 4——Q15、P2 懸句、繁體字、SVG 變化面

- **Q15**：text.md 第 195 行「lezioni sono sospese in 14」在位；答案附錄第 1047 行「15. 14 — 12月7日週一，14個大區和自治省不上課。」在位；print P2 文字層同句在位。
- **P2 欄末懸句**：「E a scuola? Lunedì 7 dicembre le / lezioni sono sospese in 14 tra / regioni e provin…」與核心 P2 卡片文字層**逐字相同**（PyMuPDF 提取比對），屬核心版式原樣攜帶，非本版缺陷。卡片目視：懸句位於第二欄頂，版式與核心一致。
- **繁體版簡體獨用字逐字複核**：以 Python codepoint 逐字計數（不用 bracket grep，避免 locale 下多字節字符誤報）：为 0、说 0、国 0、学 0、义 0、发 0、对 0、让 0、头 0、读 0。**0 命中。**
- **SVG 變化面（與 04:21 版逐字節比對）**：僅 p2/p4/p6 改變，其餘 5 張逐字節相同——p1 `6e6a4502…` 同、p2 `45120d18…`→`5c3398b8…` 變、p3 `4a1fd1b6…` 同、p4 `5c205490…`→`cd4ff065…` 變、p5 `992149d1…` 同、p6 `fb5df349…`→`9e740c2b…` 變、p7 `13b241ec…` 同、p8 `0264a3cb…` 同。現值與 SYNC-LOG / KIT fix9+fix10 節完全一致。

## 150 題逐題重推

- **答案附錄**：distinct 150（1–150 全有，無缺無多；附錄段正則核實）。
- **答案鍵 vs 核心**：p8 compare CLEAN（keydiff=[150] 僅註解改向）；P8 SVG 鍵抽查 113/115/118/120/125/129/133/137/141/144/147/149/150 全部與附錄一致。
- **逐題人工重推**：150 題全部答案鍵與題面/原文/圖表一致（全文 1329 行已逐行精讀）。
  - 配對題：Q25–28（c/a/d/b）、Q52–55（d/a/c/b）、Q141–144（b/d/c/a）與選項表逐項對上。
  - 算術：Q85（35−33=2）、Q86（33+32=65）正確。
  - 動詞變位抽查重點：Q40 ha aperto、Q41 è andata、Q42 portava（imperfetto，習慣義）、Q43 si è chiusa、Q60 ha vinto、Q61 ha segnato、Q62 sono arrivati、Q63 abbiamo guardato、Q64 ha pareggiato、Q77 ci sarà、Q93–96 cambi/voti/trovi/decida、Q101–103 giocherà/vedremo/vincerà、Q105–107 porti/vinca/sia、Q109–111 cambierebbero/leggeremmo/avessi——全部正確。
  - Q150 寫作範文程序計數為 **91 詞**，與標註「H 範文（91 詞）」一致。
- **中文講解層逐項對照**：P7 金句 8 條中文釋義均準確且逐字引自本期文章；無簡體獨用字（見門禁表）。

## 全部 Nota 詞核查（SOP §8.1：講解詞須真實出現在正文）

逐頁 print PDF 文字層核查（詞幹計數，含講解行本身 1 處）：P1 sorteggio ×9 / testa di serie ×4 / girone ×8、P2 ponte ×12 / ferie ×5 / patrono ×3 / casetta ×2 / presepe ×3 / albero di Natale ×2、P3 Prima ×17 / direttore musicale ×3 / regia ×4 / cast ×3 / diretta ×4、P4 capolista ×4 / pareggio ×2 / rimonta ×3 / girone ×2 / rigori ×2、P5 finalista ×3 / brano ×3 / inedito ×2 / commissione ×5 / pronostico ×1（另有 pronostici / pronosticati / pronosticata 變體）、P6 emendamento ×1（另有 emendamenti ×4）/ scaglione ×3 / relatore ×1（另有 relatori ×1）/ copertura ×3 / deficit ×3、P7 girone ×3——**全部在正文或練習中出現**（單數僅見於講解行者均有複數/派生變體在正文，屬 round 7 已接受先例）。P4「il girone」自 fix9 起正文在位，不再是例外。

## 日期星期（沿用前輪實測，內容未變；fix9/10 新句僅涉 12 月 6 日週日）

- fix9 girone 句「Domenica 6 dicembre」：2026-12-06 確為週日（前輪 `TZ='Europe/Rome' date -d` 實測表已驗）；其餘日期星期與 round2 實測表相同，內容未變。

## 外部事實核實（本輪無新增核實項；沿用 round1 2026-12-04 + round2 2026-12-05 新鮮核實）

- UEFA 賽季排名 6ª / 9,214（多源一致，fix8 正確）；Gubbio 18.20（Comune 官方節目單）；DPB 10 月 15 日（round2 補驗通過）；其餘事實（Euro 2028 抽籤、MD13 賽果、Scala、BookCity、Sanremo、manovra 等）均沿用前輪核實，fix9/10 未改動任何事實數字（新句均為已驗數字或通用真陳述）。

## 紅線掃描：通過

- 無國際政治（戰爭、地緣政治、外交均無）；P6 manovra 是意大利國內政治（目標國意大利，SOP 允許）；「in attesa del via libera dell'Unione europea」「mandato a Bruxelles」僅為國內法案程序的事實條件，非國際政治內容。
- 無中國相關內容（目標國非中國；全版無中國國內政治）。關鍵詞掃描：中國/台灣/美國/俄羅斯/烏克蘭/戰爭/普京/川普/拜登/習近平/台灣海峽/南海/以色列/加沙/哈馬斯/北約/NATO/Ukraine/Russia/guerra 均為 0 命中。

## 8 卡目檢記錄（cards/ 下 8 張 PNG，1950×2700，逐張看過；均為 2026-12-05 15:04 新渲染）

| 卡 | 目檢結果 |
|----|----------|
| p1-prima | 乾淨。刊頭、頭條橫幅、兩欄正文、LA SETTIMANA 欄、IN QUESTO NUMERO、LA PAROLA DELLA SETTIMANA、德比照片+圖說、QUIZ LAMPO 10 題均無溢出/重疊/壓字；IL GIRONE (TO-FILL) 欄頭與 TO-FILL 句在位。 |
| p2-vita | 乾淨。新 presepe 句「In molte piazze c'è anche il presepe, con le statuine e le luci.」渲染正常；Q18「Noi ___ (andare) al mercatino di Bolzano.」在位；Gubbio 專欄「Lunedì 7 dicembre, ore 18.20」右對齊正確；LO SAPEVI / E TU 框無溢出；懸句與核心逐字相同（見點名核查 4）；Nota 講解框位於第三欄頂（fix9 版式，已裁定乾淨）。中文譯文末尾括號跨行（見觀察 C）。 |
| p3-cultura | 乾淨。Verdi 照片+圖說、IL PROGRAMMA / E TU 框、練習 A–D（含 Q46 置於第 4 欄頂）均無溢出/重疊；Torino FF TO-FILL 句在位。 |
| p4-sport | 乾淨。fix9 三句全部清晰可見（due pareggi / rimonta / girone）；積分榜框、15 輪賽程表（隔行底色，10 場與文字層一致）、譯註框（含「il girone」）、練習 A–D 均無溢出；Nota 框位於第三欄。 |
| p5-giovani | 乾淨。Mina 照片+圖說、IL PIANO DELLA SETTIMANA、I GIOVANI IN NUMERI、E TU 框無溢出；中欄下半留白較多（文章結束早），非缺陷。中文譯文末尾孤「。」（見觀察 C）。 |
| p6-approfondimento | 乾淨。**目視確認 IL RANKING UEFA 框印「Nel ranking stagionale l'Italia è 6ª con 9,214 punti.」**；copertura 句在稅收段落清晰可見；LA STRADA DELLA MANOVRA 時間軸框、LEGGERE I NUMERI 框、積分條形圖（Lazio 35 最長、Juventus 21 最短，比例正確）均正確無溢出。 |
| p7-lingua | 乾淨。三欄語法（A2 未來時 / B1 虛擬式 / B2 假設句）、ERRORI TIPICI 框、Manzoni 照片+圖說、FRASI DELLA SETTIMANA 8 條金句（逐字引自本期文章，頁碼正確）、下期預告黑條均無溢出/壓字。 |
| p8-valutazione | 乾淨。練習 A–H（113–150 題）、Vermeer 照片+圖說、RISPOSTE 附錄 1–150 三欄均完整可讀，無溢出/重疊；最小字號 9.75pt（見門禁表）。 |

**目檢總評**：8/8 無溢出、無重疊、無壓字、無壓框線。

## 觀察（非缺陷，不阻塞定稿）

### 觀察 A——修正案數 6.558 vs 6.559（沿用 round1，極小觀察）

- 版內寫「circa 6.558 emendamenti」；外部來源（doppiominimo，2026-11-29 截稿）為 6,559 件。
- 有「circa」兜底，Q90 答案 A 仍以版內數為準，版內自洽；不列為硬缺陷，僅登記供協調員酌情。

### 觀察 B——P7 A2 例句用 passato prossimo（沿用 round1，教學觀察）

- P7 A2 節（futuro semplice 講解）例句「Domenica abbiamo saputo il girone」用 passato prossimo。語法正確、對比有意，僅登記。

### 觀察 C——卡片兩處中文換行孤字（沿用 round1，排版觀察）

- P2「E TU?」框中文譯文末尾「（讀者來信）。」括號跨行拆開；P5「E TU?」框中文譯文末尾單獨一個「。」成行。均為正常 CJK 換行，無溢出、無重疊、無壓字，不構成缺陷。

### 觀察 D2——KIT 卡片總字節數滯後（本輪新發現，僅 KIT 文檔）

- KIT 交付物節寫 cards/ 共 7,321,273 B（04:21 版值）；盤上 8 張 PNG 實測合計 **7,375,014 B**（`stat` 逐張求和，差 53,741 B；p2/p4/p6 卡片於 render4 重渲後尺寸變化所致）。
- 不影響任何內容、答案或渲染；正確值 7,375,014 B 供 KIT 維護人順手更正。（同類項 round2 觀察 D 亦未阻塞定稿。）

## TO-FILL 登記（7 處 / 5 項，只登記，不填數）

| # | 位置 | 內容 | 狀態（2026-12-05 校對時） |
|---|------|------|---------------------------|
| 1 | P1 IL GIRONE (TO-FILL) 欄頭 + 段落 | Euro 2028 抽籤分組（對手、日程、意大利首戰） | 抽籤 12 月 6 日週日 18:00 貝爾法斯特；校對時抽籤尚未見報填入，填數輪取官方結果填入 |
| 2 | P1/P4 MD13 週一場 | Lecce–Atalanta 18:30、Cagliari–Milan 20:45 賽果 | 現已知：Lecce–Atalanta **1–2**、Cagliari–Milan **0–1**（供填數輪參考） |
| 3 | P4 Coppa Italia 16 強 | Inter–Genoa、Como–Cremonese、Juventus–Sassuolo 賽果 | 現已知：Inter–Genoa **1–0**、Como–Cremonese **0–2**、Juventus–Sassuolo **2–1**（供填數輪參考） |
| 4 | P3 Torino Film Festival | 三競賽獲獎者 | 現已知：最佳影片《L'Espèce explosive》（Sarah Arnold）、紀錄片《Dream of Another Summer》、短片並列《Qué tú hace, Sara?》/《Monochrome》（供填數輪參考） |
| 5 | P5 Sarà Sanremo | 優勝者 + 其餘 23 Big | 12 月 11 日週五晚 Rai 1，校對時尚未發生 |

- 核實：TO-FILL 出現次數 text.md ×7、print PDF ×7（p1 ×2、p3 ×1、p4 ×3、p5 ×1）、SVG ×7，三處一致，均為預期占位。

## 其他已核對無誤的細節

- P1「LA SETTIMANA」與 P4 賽程、P2/P3/P5/P6 各節日期互相一致。
- P4/P6 兩處積分榜一致（Lazio 35、Roma 33、Inter 32、Como 29、Milan 27、Frosinone 23、Juventus 21）；P6 條形圖與數字一致。
- .text.md 全文 1329 行已逐行精讀；意大利語核心正文拼寫/性數/變位/標點無誤；繁體中文講解層逐項對照無誤。
- ABSTRACT.txt 為繁體中文單行，無 ASCII 雙引號，內容與本期相符（VOL.7、8 版、A2–B2、150 題）。
- P8 附錄卡片目視與 .text.md 附錄逐條一致（抽查 113/115/118/120/125/129/133/137/141/144/147/149/150 均相符）。

## 校對紀律

- 未改任何生產文件、未渲染、未跑 lint --write、未做 git 操作、未碰 rebase 狀態、未碰其他版/其他周、未碰 W49。
- 未運行 dump_reg.py；未 import 任何 content*.py；freeze --out 指本輪 scratch，未指版目錄；freeze baseline 未跑（須渲染，見結論範圍說明）。
- 本報告為本輪唯一寫入生產目錄的文件；門禁產物均在 `hidden_files/w50/scratch-it-zh-tw-round1/`；舊同名報告已備份至該 scratch（`proofread-round1-2026-12-04-backup.md`）。
