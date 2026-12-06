# W50 it-zh-tw 獨立校對第 2 輪報告

定稿

- **版**：it-zh-tw（目標語意大利語，讀者母語繁體中文）
- **刊期**：2026-w50（2026-12-07–2026-12-13），VOL.7
- **校對員**：獨立校對員，第 2 輪，懷疑視角（不采信舊結論）
- **校對日期**：2026-12-05
- **核心對照**：core-it（fix8，build 14）
- **版目錄**：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-it-zh-tw/`
- **Scratch**：`hidden_files/w50/scratch-it-zh-tw-round2/`（門禁產物均在其中）
- **實際輪次**：第 2 輪（盤上僅有 proofread-round1.md，無 round2，輪次正確）

## 結論：定稿

本輪為同步重渲後（it-sync-C，2026-12-05 04:20–04:21 UTC）的完整獨立全量校對：三產物 SHA 與 SYNC-LOG 逐字節一致；round1 問題 ①（freeze 7/8）已落地解決，復核通過；round1 問題 ②（P4「il girone」）按任務書列為已知項、不計為問題，原樣保留待 fix9；150 題逐題重推、全部日期星期實測、全部 Nota 詞逐頁核查、8 張卡片逐張目檢、12 項機械門禁獨立重跑——**本版層零問題**。唯一登記為觀察 D：KIT 卡片總字節數一處算術筆誤（不影響內容、答案、渲染，見觀察）。

> 說明：按任務書，「il girone」是已知項（核心層，填數輪 fix9 處理），本輪不計為問題；若按 round1 的計法，本輪仍有該 1 項未決核心層問題待 fix9。定稿結論以任務書口徑為準。

## 三產物核對（與 SYNC-LOG 逐字節一致）

| 產物 | 大小 | SHA-256 |
|------|------|---------|
| Print PDF `La-Lucerna-VOL7-it-zh-tw.pdf` | 13,395,426 B | `a4c733a67ae06254f54ce78ff64920d7c1b8496bdb7a46f2fa322180e8ba8cab` |
| Web PDF `La-Lucerna-VOL7-it-zh-tw-web.pdf` | 1,467,086 B | `1aa76ec2608217fa39fc333bcbb8602394c56e0a92183ca8b771c99f1a63100e` |
| Text `2026-w50-it-zh-tw.text.md` | 44,127 B，1329 行 | `808801bb1ef9eb31a58a3f10a78425f5cc0bea494830e980602c415649e3412c` |

KIT 交付物節所載三產物大小、SHA、行數與盤上實測完全一致。

## 復核：round1 兩項

### ① 6ª / 18.20 已落地——通過

成品實測（SVG + print PDF 文字層 + web PDF 文字層 + .text.md 四處一致）：

| 項 | 應為 | 實測 |
|----|------|------|
| P6 排名句 | `Nel ranking stagionale l'Italia è 6ª con 9,214 punti.` | print/web PDF 第 6 頁各 ×1；SVG p6 ×1；.text.md 第 717 行 ×1 |
| 7ª | 0 處 | SVG 全體 0、雙 PDF 0、.text.md 0（註：P4/P6 各一處「La 6ª giornata」為正當用法，非排名句） |
| 18.20 | ×3（P2） | SVG p2 ×3、print PDF p2 ×3、.text.md ×3 |
| 17.30 | 0 處 | SVG 全體 0、雙 PDF 0、.text.md 0 |

- 僅 p6 SVG 變化（`fb5df349e5ae…`，與 SYNC-LOG 一致），其餘 7 張 SVG 逐字節未變。
- **外部新鮮核實（2026-12-05 搜尋，多源一致）**：賽季排名意大利第 6、9,214 分——kicker 表（截至 11 月 26 日 23:59）、Football Italia / livescore、settecalcio、fcinternews、sport-expert 均為英格蘭 10.500、葡萄牙 9.900、比利時 9.600、德國 9.571、土耳其 9.500、**意大利 9.214 第 6**、西班牙 9.125 第 7。P6 框題「L'Italia insegue il quinto posto」與第 6 名自洽（追第 5 名土耳其 9.500）。round1 驗為第 7 名的是 11 月 27 日上午前的舊快照，已被隨後歐戰賽果推翻；fix8 改 6ª 正確。
- **18.20 外部依據不變**：Comune di Gubbio 官方節目單（round1 已核），三處均為點燈時刻。

### ② P4「il girone」原樣保留——已知項，不計問題

- P4 講解行「la capolista · il pareggio · la rimonta · il girone · i rigori.」原樣在（`content34.py:128` 未動）；P4 全頁除講解行本身外，「girone」詞幹仍為 0 處（核心 P4 SVG 同樣僅講解行 1 處）。與 round1 完全相同，待 fix9（核心層二選一：刪講解詞或正文補詞）。本輪只報告，不改。

## 門禁逐項結果（獨立重跑，Python 一律 `tools/venv/bin/python`，輸出進本輪 scratch）

| 門禁 | 要求 | 實測 | 結果 |
|------|------|------|------|
| freeze.py baseline | 8/8 | **8/8 SVG byte-identical**（p1 `6e6a4502…`、p2 `45120d18…`、p3 `4a1fd1b6…`、p4 `5c205490…`、p5 `992149d1…`、p6 `fb5df349e5ae…`（新）、p7 `13b241ec…`、p8 `0264a3cb…`；核心 SVG 完整性未變） | PASS |
| freeze.py diff 核心 vs 本版 | 無核心修串殘留 | 新增 CJK 2458 字、新增 Latin 串 243（與 SYNC-LOG 一致）；17.30 / 7ª / 18.20 / 6ª 增減均 0 | PASS |
| adjudicate_it_c.py | PASS | Layer A 未解釋 0；Layer B 未解釋 0；CJK 新增 2458；Latin 新增 243 | PASS |
| p8.py extract | 150/150 | 150/150 noted | PASS |
| p8.py compare vs 核心 | CLEAN | CLEAN，missing=[]，extra=[]，keydiff=[150]（Q150 註解改向，信息性，與 round1 同） | PASS |
| occlusion_audit.py | 0 flags | 自檢 OK（6 類 planted 全觸發，乾淨對照靜默）；**0 flags** | PASS |
| boxtitle_check.py | 0 DEFECT | 0 DEFECT，24 titles，229 body lines | PASS |
| spill_sweep.py | 0 SPILL | 0 SPILL，29 boxes，85 candidates，85 OBSERVE | PASS |
| sweep_it_C.py（右緣溢出） | 0 flags | 0 flags | PASS |
| Print/Web 文字層 | 逐頁一致、非空 | 8 頁逐頁 identical；pdftotext 各 **44,800 B，逐字節相同**；`-layout` 各 100,806 B，逐字節相同 | PASS |
| P8 最小字號 | ≥ 9.75pt | print 與 web 均 **9.75pt**（keys-zone 與頁 min 同，與核心同） | PASS |
| .text.md 答案附錄 | 150 distinct | distinct 150（1–150 全有，無缺無多） | PASS |
| 簡體獨用字掃描 | 0 命中 | 为/说/国/学/义/发/对/让/头/读 在 .text.md 中均為 0 命中 | PASS |

## 150 題逐題重推

- **答案附錄**：distinct 150（1–150 全有）；題幹編號 1–150 全有。
- **答案鍵逐題重推**：150 題全部答案鍵與題面/原文/圖表一致（含正則未提取的 20 個多詞鍵：40/41/43/44/45/46/58/60–64/77/133–138/150，逐題人工驗過）。
  - 配對題：Q25–28（c/a/d/b）、Q52–55（d/a/c/b）、Q141–144（b/d/c/a）與選項表逐項對上。
  - 算術：Q85（35−33=2）、Q86（33+32=65）正確。
  - 動詞變位抽查重點：Q40 ha aperto、Q41 è andata、Q42 portava（imperfetto，習慣義）、Q43 si è chiusa、Q60 ha vinto、Q61 ha segnato、Q62 sono arrivati、Q63 abbiamo guardato、Q64 ha pareggiato、Q77 ci sarà、Q93–96 cambi/voti/trovi/decida、Q101–103 giocherà/vedremo/vincerà、Q105–107 porti/vinca/sia、Q109–111 cambierebbero/leggeremmo/avessi——全部正確。
  - Q150 寫作範文人工數詞為 **91 詞**（程序計數同），與標註「H 範文（91 詞）」一致。
- **中文講解層逐項對照**：P7 金句 8 條中文釋義均準確且逐字引自本期文章；無簡體獨用字（見門禁表）。

## 日期星期表（TZ='Europe/Rome' `date -d` 實測，全部通過）

| 日期 | 星期 | 版內用法 |
|------|------|----------|
| 2026-12-06 | 週日 | 抽籤（Euro 2028，18:00 貝爾法斯特） |
| 2026-12-07 | 週一 | Scala《Otello》開季、Sant'Ambrogio、Gubbio 點燈 |
| 2026-12-08 | 週二 | Immacolata、教宗西班牙廣場 16:00 |
| 2026-12-09 | 週三 | manovra 復會、《I Swear》上映 |
| 2026-12-10 | 週四 | 歐戰（Juventus、Milan、Atalanta） |
| 2026-12-11 | 週五 | Sarà Sanremo、Udinese–Frosinone |
| 2026-12-12 | 週六 | Serie A MD15 週六場 |
| 2026-12-13 | 週日 | 德比 Lazio–Roma、Santa Lucia |
| 2026-12-14 | 週一 | MD15 週一場 |
| 2026-11-27 | 週五 | Bolzano 市集開幕 |
| 2026-11-29 | 週日 | BookCity 閉幕 |
| 2026-11-30 | 週一 | MD13 週一場（TO-FILL） |
| 2026-11-23 | 週一 | MD12 收官（Monza–Fiorentina） |
| 2026-12-01 | 週二 | Coppa Italia Inter–Genoa |
| 2026-12-02 | 週三 | Coppa Italia Como–Cremonese、Torino FF 閉幕 |
| 2026-12-03 | 週四 | Coppa Italia Juventus–Sassuolo |
| 2026-12-04 | 週五 | Scala Under 30 預演 |
| 2026-12-05 | 週六 | （橋週首日；P2「il ponte va dal 5 all'8 dicembre」，P7 金句釋義「週六到週二」正確） |
| 2026-12-16 | 週三 | 下期預告（Avengers: Doomsday、Dune – Parte Tre 上映） |
| 2026-12-18 | 週五 | manovra 進 Aula |
| 2026-12-30 | 週三 | （聖誕假期間） |
| 2026-12-31 | 週四 | manovra 最終批准截止 |
| 2027-01-07 | 週四 | 返校（多數大區） |
| 2027-01-10 | 週日 | Gubbio 燈亮至此日 |
| 1976-12-07 | 週二 | 50 年前 Scala《Otello》首次電視直播 |
| 2026-11-20 | 週五 | Verona 市集開幕 |
| 2026-11-21 | 週六 | Aosta 市集開幕 |
| 2026-11-22 | 週日 | （BookCity 期間） |
| 2026-11-28 | 週六 | （BookCity 期間） |
| 2027-11-22 | 週一 | 下屆 BookCity 開幕 |
| 2027-11-28 | 週日 | 下屆 BookCity 閉幕 |
| 2027-02-16 | 週二 | Sanremo 2027 開幕 |
| 2027-02-20 | 週六 | Sanremo 2027 閉幕 |

另：P7 ERRORI TIPICI「Lunedì 1º dicembre → Martedì 1º dicembre」糾正正確（12 月 1 日確為週二）。

## 全部 Nota 詞核查（SOP §8.1：講解詞須真實出現在正文）

逐頁 SVG 文字層核查（詞幹計數，扣除講解行本身）：P1 sorteggio / testa di serie / girone、P2 ponte / ferie / patrono / casetta / presepe / albero di Natale、P3 Prima / direttore musicale / regia / cast / diretta、P4 capolista / pareggio / rimonta / rigori、P5 finalista / brano / inedito / commissione / pronostico、P6 emendamento / scaglione / relatore / copertura / deficit、P7 girone（A2 例句「Domenica abbiamo saputo il girone」）——**全部在正文或練習中出現**。唯一例外為 P4「il girone」（見上節 ②，已知項待 fix9）。

## 外部事實核實（本輪新驗兩項；其餘沿用 round1 2026-12-04 新鮮核實，內容未變）

- **UEFA 賽季排名 6ª / 9,214**：見上節 ①，多源一致，fix8 正確。
- **DPB 10 月 15 日**（round1 未獨立核實，本輪補驗）：確認。MEF/RGS 官方 DPB 2027 文件為部長會議 10 月 13 日通過；政府於 10 月 15 日凌晨向布魯塞爾送交（worldnotix 2026-10-15 報導；Broxlab：DPB 須於 10 月 15 日前送交；Italwire 10 月 14 日：次日傍晚前送交）。版內「mandato a Bruxelles il 15 ottobre」正確。
- **紅線掃描**：通過。無國際政治；P6 manovra 為意大利國內政治（目標國意大利，SOP 允許）；「in attesa del via libera dell'Unione europea」「mandato a Bruxelles」僅為國內法案程序的事實條件。無中國相關內容。

## 8 卡目檢記錄（cards/ 下 8 張 PNG，1950×2700，逐張看過；均為 2026-12-05 04:20 新渲染）

| 卡 | 目檢結果 |
|----|----------|
| p1-prima | 乾淨。刊頭、頭條橫幅、兩欄正文、LA SETTIMANA 欄、IN QUESTO NUMERO、LA PAROLA DELLA SETTIMANA、德比照片+圖說、QUIZ LAMPO 10 題均無溢出/重疊/壓字。 |
| p2-vita | 乾淨。Gubbio 專欄「Lunedì 7 dicembre, ore 18.20」右對齊正確；LO SAPEVI / E TU 框無溢出。懸句「E a scuola? Lunedì 7 dicembre le」與核心卡片逐字相同（核心版式攜帶，round1 已登記）。中文譯文末尾括號跨行（見觀察 C）。 |
| p3-cultura | 乾淨。Verdi 照片+圖說、IL PROGRAMMA / E TU 框、練習 A–D（含 Q46 置於第 4 欄頂）均無溢出/重疊。 |
| p4-sport | 乾淨。積分榜框、15 輪賽程表（隔行底色，10 場與文字層一致）、譯註框（含「il girone」）、練習 A–D 均無溢出。 |
| p5-giovani | 乾淨。Mina 照片+圖說、IL PIANO DELLA SETTIMANA、I GIOVANI IN NUMERI、E TU 框無溢出；中欄下半留白較多（文章結束早），非缺陷。中文譯文末尾孤「。」（見觀察 C）。 |
| p6-approfondimento | 乾淨。**目視確認 IL RANKING UEFA 框印「Nel ranking stagionale l'Italia è 6ª con 9,214 punti.」**；LA STRADA DELLA MANOVRA 時間軸框、LEGGERE I NUMERI 框、積分條形圖（Lazio 35 最長、Juventus 21 最短，比例正確）均正確無溢出。 |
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

### 觀察 D——KIT 卡片總字節數筆誤（本輪新發現，僅 KIT 文檔）

- KIT 交付物節寫 cards/ 共 7,321,117 B；盤上 8 張 PNG 實測合計 **7,321,273 B**（`stat` 逐張 + `du -cb` 雙重核實，差 156 B）。
- 不影響任何內容、答案或渲染；正確值 7,321,273 B 供 KIT 維護人順手更正。

## TO-FILL 登記（7 處 / 5 項，與 round1 相同，只登記，不填數）

| # | 位置 | 內容 | 狀態（2026-12-05 校對時） |
|---|------|------|---------------------------|
| 1 | P1 IL GIRONE (TO-FILL) | Euro 2028 抽籤分組（對手、日程、意大利首戰） | 抽籤 12 月 6 日週日 18:00 貝爾法斯特；校對時尚未開獎，填數輪取官方結果填入 |
| 2 | P1/P4 MD13 週一場 | Lecce–Atalanta 18:30、Cagliari–Milan 20:45 賽果 | 現已知：Lecce–Atalanta **1–2**、Cagliari–Milan **0–1**（供填數輪參考） |
| 3 | P4 Coppa Italia 16 強 | Inter–Genoa、Como–Cremonese、Juventus–Sassuolo 賽果 | 現已知：Inter–Genoa **1–0**、Como–Cremonese **0–2**、Juventus–Sassuolo **2–1**（供填數輪參考） |
| 4 | P3 Torino Film Festival | 三競賽獲獎者 | 現已知：最佳影片《L'Espèce explosive》（Sarah Arnold）、紀錄片《Dream of Another Summer》、短片並列《Qué tú hace, Sara?》/《Monochrome》（供填數輪參考） |
| 5 | P5 Sarà Sanremo | 優勝者 + 其餘 23 Big | 12 月 11 日週五晚 Rai 1，校對時尚未發生 |

## 其他已核對無誤的細節

- P1「LA SETTIMANA」與 P4 賽程、P2/P3/P5/P6 各節日期互相一致。
- P4/P6 兩處積分榜一致（Lazio 35、Roma 33、Inter 32、Como 29、Milan 27、Frosinone 23、Juventus 21）；P6 條形圖與數字一致。
- .text.md 全文 1329 行已逐行精讀；意大利語核心正文拼寫/性數/變位/標點無誤；繁體中文講解層逐項對照無誤。
- ABSTRACT.txt 為繁體中文，內容與本期相符（VOL.7、8 版、A2–B2、150 題）。
- P8 附錄卡片目視與 .text.md 附錄逐條一致（抽查 85/119/139/150 等均相符）。

## 校對紀律

- 未改任何生產文件、未渲染、未跑 lint --write、未做 git 操作、未碰 rebase 狀態、未碰其他版/其他周、未碰 W49。
- 未運行 dump_reg.py；未 import 任何 content*.py；freeze --out 指本輪 scratch，未指版目錄。
- 本報告為本輪唯一寫入生產目錄的文件；門禁產物均在 `hidden_files/w50/scratch-it-zh-tw-round2/`。
