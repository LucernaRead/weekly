# W50 it-zh-tw 獨立校對第 3 輪報告（fix9+fix10 render4）

- **版**：it-zh-tw（目標語意大利語，讀者母語繁體中文）
- **刊期**：2026-w50（2026-12-07–2026-12-13），VOL.7
- **校對員**：獨立校對員，第 3 輪，懷疑視角（不采信舊結論；SYNC-VERIFY-2026-12-05.md 只作線索，其結論逐項重驗）
- **校對日期**：2026-12-05（UTC 19:29 之後）
- **核心對照**：core-it（fix9 build 15 + fix10 build 16；實測 print `0b566ad7…` 12,066,379 B、web `719354c1…` 1,067,157 B、text `90914e84…` 44,032 B，與 FIX10-LOG 逐字節一致）
- **校對對象**：fix9+fix10 同步重渲 render4（2026-12-05 15:02–15:07Z）
- **版目錄**：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-it-zh-tw/`
- **Scratch**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-zh-tw-round3/`（門禁產物、取鎖腳本、baseline 日誌均在其中）
- **說明**：盤上 `proofread-round1.md`（15:43，對 render4）與 `proofread-round2.md`（04:48，對 04:21 舊渲染 fix8）均原樣保留，本輪為全新一輪，不覆寫任何一份。SOP.md 全文已讀（本地版為準）。

## 結論：定稿

本輪為 render4 的完整獨立全量校對：三產物 SHA 與任務書 / SYNC-LOG / KIT 逐字節一致；**13 項機械門禁獨立重跑全綠**（含本輪取鎖補跑的 freeze baseline 8/8——前兩輪均未重跑該項，本輪首次補上）；fix9 五句 + fix10 Q18 `(andare)` 在源碼、SVG、.text.md、雙 PDF 文字層五層全部在位，舊裸題幹 0 殘留；round1（12-04）的兩項遺留——① freeze 7/8、② P4「il girone」——均已解決且本輪逐項驗證；150 題逐題重推 0 錯配（附錄鍵與 P8 SVG 鍵逐題比對 0 錯配，含 20 個多詞鍵）；33 個日期星期全部 `date -d` 實測通過；外部事實本輪新鮮核實 8 組（意甲 MD13、歐冠 MD5、Euro 2028 抽籤、Scala、BookCity、Sanremo、manovra、Gubbio）全部與版內一致；8 張卡片逐張目檢乾淨；TO-FILL 7 處原樣保留；繁體版簡體獨用字逐字複核 0 命中；15:43 輪（proofread-round1.md）的關鍵結論逐項複核全部成立——**本版層零問題，零缺陷**。僅 3 項觀察（沿用 A/B/C；D2 已關閉），均不阻塞定稿（見「觀察」）。

> 範圍說明：freeze baseline 本輪**已獨立重跑**（取 goals 側渲染鎖，見「門禁」一節）；其餘 12 項門禁同為獨立重跑。首次 baseline 嘗試曾以 rc=120 無輸出夭折（見門禁節注），重跑一次即乾淨 8/8，核心 SVG 前後哈希未變。

## 三產物核對（與任務書 / SYNC-LOG / KIT 逐字節一致）

| 產物 | 大小 | SHA-256 | mtime（UTC） |
|------|------|---------|--------------|
| Print PDF `La-Lucerna-VOL7-it-zh-tw.pdf` | 13,395,648 B | `d761cd5c7c15ad0c69a168f8549c0f8b58a04fc752ad4c17f34185bdfaa3ec0c` | 2026-12-05 15:05:07 |
| Web PDF `La-Lucerna-VOL7-it-zh-tw-web.pdf` | 1,467,300 B | `45f02fa994e85fbba720477b7e98112832d725b56ae1668ba5bd43a8331c5a47` | 2026-12-05 15:06:40 |
| Text `2026-w50-it-zh-tw.text.md` | 44,488 B，1329 行 | `5e29134cf3ceb2bbcd160d53bd2c1c5798f3c16dc868855d04a95724e6010a1a` | 2026-12-05 15:06:44 |

- 雙 PDF 各 8 頁，頁尺寸 1462.5 × 2025 pt；pdftotext 提取各 **45,185 B，逐字節相同**（逐頁 identical，見門禁表）。
- 8 張 SVG 哈希與 KIT fix9+fix10 節、render4 `gates-zh-tw.json` 全數一致：p1 `6e6a4502…`、p2 `5c3398b8…`、p3 `4a1fd1b6…`、p4 `cd4ff065…`、p5 `992149d1…`、p6 `9e740c2b…`、p7 `13b241ec…`、p8 `0264a3cb…`。變化面與 fix9/10 預期一致：僅 p2/p4/p6 變，其餘 5 張與 04:21 版逐字節相同。
- 核心三產物本輪實測（build 16）：print `0b566ad7d79ce468e81597f625bd155950bc10dddaafdf5cd9406666d8e4cfd1` 12,066,379 B、web `719354c1ad005ba953ad40637ebacd26b686498f67f8beb1fb918b44d547a41c` 1,067,157 B、text `90914e8432e379ddd32433da255cea74787aeeebf5c0c1f700464c9706f6b622` 44,032 B，與 FIX10-LOG 及 SYNC-LOG 補記值逐字節一致。
- baseline 重跑後複測：三產物 SHA 與上表逐字節相同，SVG mtime 仍為 15:03（未被改寫），確認渲染重跑未動任何產品文件。

## 門禁逐項結果（獨立重跑，Python 一律 `tools/venv/bin/python`，輸出進本輪 scratch）

| 門禁 | 要求 | 實測 | 結果 |
|------|------|------|------|
| freeze.py baseline（本輪取鎖補跑） | 8/8 | **8/8 SVG byte-identical**（核心 SVG 哈希：p1 `016f81b8…`、p2 `45f190bd…`、p3 `7ea74521…`、p4 `565470fd…`、p5 `1be4e8f6…`、p6 `68758d92…`、p7 `cbd003e1…`、p8 `71ddf923…`，與 SYNC-VERIFY §1 核心哈希一致；核心完整性：重跑前後 8 檔重哈希未變） | PASS |
| freeze.py diff 核心 vs 本版 | 無核心修串殘留 | 新增 CJK 2458 字、新增 Latin 串 243（與 render4 一致）；17.30 / 7ª / 18.20 / 6ª 增減均 0；與 render4 `freeze-diff-zh-tw.json` **逐字節相同** | PASS |
| adjudicate_it_c.py | PASS | Layer A 未解釋 0；Layer B 未解釋 0；CJK 新增 2458；Latin 新增 243；ADJUDICATION: PASS | PASS |
| p8.py extract | 150/150 | 150/150 noted | PASS |
| p8.py compare vs 核心 | CLEAN | CLEAN，missing=[]，extra=[]，keydiff=[150]（Q150 註解改向，信息性，與前輪同）；與 render4 `p8-compare-zh-tw.json` **逐字節相同** | PASS |
| occlusion_audit.py | 0 flags | 自檢 OK（6 類 planted 全觸發，乾淨對照靜默）；**0 flags**；與 render4 `occlusion-zh-tw.json` **逐字節相同** | PASS |
| boxtitle_check.py | 0 DEFECT | 0 DEFECT，24 titles，229 body lines | PASS |
| spill_sweep.py | 0 SPILL | 0 SPILL，29 boxes，85 candidates，85 OBSERVE | PASS |
| sweep_it_C.py（右緣溢出） | 0 flags | 0 flags | PASS |
| Print/Web 文字層 | 逐頁一致、非空 | 8 頁逐頁 identical；pdftotext 各 **45,185 B，逐字節相同** | PASS |
| P8 最小字號 | ≥ 9.75pt | print 與 web 均 **9.75pt**（keys-zone 與頁 min 同，與核心同） | PASS |
| .text.md 答案附錄 | 150 distinct | distinct 150（1–150 全有，無缺無多；附錄鍵與 P8 SVG 鍵逐題比對 0 錯配，見下節） | PASS |
| 簡體獨用字掃描 | 0 命中 | 为/说/国/学/义/发/对/让/头/读 逐字 codepoint 計數在 .text.md、8 張 SVG、雙 PDF 文字層中**全部為 0** | PASS |

- 取鎖補跑 freeze baseline 經過：鎖先由 `ru-fanout-A-fix2` 持有（其 render.py 進程存活，絕不碰他人鎖）；本輪取鎖腳本（`take_lock_1s.sh`，noclobber 原子創建、讀回驗證、1 秒緊輪詢、90 分鐘 cap、stale 僅在 >30 分鐘且無渲染進程時）第 101 輪約 100 秒取到，token `it-zh-tw-round3-freeze-baseline 2026-12-05T19:31:11Z pid-102283`；取鎖後 `free -m` available 1798MB（≥500MB 門通過）；跑完驗 token 精確一致才刪 `owner.txt` 釋放，鎖目錄留空。
- Baseline 注：首次嘗試約 2.4 秒即以 rc=120 退出、stdout/stderr 全空、build-copy 只拷了一部分（缺 content12.py/content56.py，未建 svg/ 輸出目錄）；當時磁碟 107G 已用/43G 可用、內存 available 約 1798MB，dmesg 無 OOM 跡象，原因未查明（屬瞬時夭折，非門禁結論）。同一鎖持有內立即重跑一次，21.5 秒乾淨 8/8，核心 SVG 前後重哈希未變；結論以第二次完整運行為準。
- 本輪門禁輸出與 render4 的 `gates-zh-tw.json` 逐項比對：SVG 哈希、freeze diff、p8 extract/compare、occlusion、boxtitle、spill、sweep、adjudicate **全部一致**（freeze-diff / p8-compare / occlusion 三份 JSON 逐字節相同），無漂移。唯一差異是本輪新增了 freeze baseline 8/8（render4 記錄本就有，round1 未重跑）。

## 點名核查 1——fix9 五句 + fix10 Q18 五層核實（源碼 / SVG / .text.md / print PDF / web PDF）

| 項 | 源碼 | SVG（去標籤提取） | .text.md | print PDF | web PDF | 舊錨殘留 |
|----|------|------|----------|-----------|---------|----------|
| P2 presepe「In molte piazze c'è anche il presepe, con le statuine e le luci.」 | `content12.py:170` ×1 | p2 ×1 | 第 191 行 ×1 | ×1（P2） | ×1（P2） | — |
| P4 pareggi「due pareggi senza gol」 | `content34.py:124` ×1 | p4 ×1 | 第 405 行 ×1 | ×1（P4） | ×1（P4） | — |
| P4 rimonta「La Roma, seconda a due punti, sogna la rimonta sulla Lazio capolista.」 | `content34.py:126` ×1 | p4 ×1 | 第 409 行 ×1 | ×1（P4） | ×1（P4） | — |
| P4 girone「Domenica 6 dicembre, a Belfast, l'Italia scopre il girone di Euro 2028」 | `content34.py:127` ×1 | p4 ×1 | 第 411 行 ×1 | ×1（P4） | ×1（P4） | — |
| P6 copertura「Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti.」 | `content56.py:126` ×1 | p6 ×1 | 第 647 行 ×1 | ×1（P6） | ×1（P6） | — |
| fix10 Q18「Noi ___ (andare) al mercatino di Bolzano.」 | `content12.py:244` ×1 | p2 `(andare)` ×1、整句 ×1 | 第 263 行 ×1 | ×1（P2） | ×1（P2） | 舊裸題幹「Noi ___ al mercatino di Bolzano.」在源碼/SVG/.text.md/雙 PDF 全處 0 |
| Q18 答案鍵 `andiamo` | 附錄「18. andiamo — andare: noi → andiamo」 | P8 SVG 鍵 `andiamo` | 同左 | P8 文字層在位 | P8 文字層在位 | — |

- 注：雙 PDF 原始提取對其中 4 句精確短語計 0，是分欄交錯提取的假象——經空白正規化（去全部空白後比對）後，五句在雙 PDF 各 ×1、頁碼正確；核心 build 16 自身 print PDF 用同一方法提取亦同此行為。SVG 原始 grep 亦因 `<tspan>` 切分計 0，去標籤提取後五句各 ×1、頁碼正確。
- 核心對照：核心源碼同六處在 `content12.py:170`、`content34.py:123/125/126`、`content56.py:125`、`content12.py:243`（本版行號除 presepe 外各 +1，系講解層插入一行所致，句面逐字相同）；核心 24 條 `f.para` 正文段落逐條與本版逐字相同，本版段落集與核心段落集完全一致。
- 五層核實方法：`verify_fix9fix10.py` 獨立重跑 rc=0（VERIFY PASS，覆蓋 .text.md / print PDF / SVG）；源碼 grep、web PDF（PyMuPDF 空白正規化逐頁計數）、SVG 去標籤提取為本輪另行實測。

## 點名核查 2——P4「il girone」：已解決，不阻斷定稿

- **現狀**：fix9 已將該詞補入 P4 正文（「E in Europa?」段末，見上表 girone 句）。print P4 `girone` ×2（正文新句 ×1 + 講解行 ×1）；核心 build 16 的 P4 同為 ×2，句式逐字相同。
- **裁決**：round1（12-04）問題 ② 已落地關閉。本輪 SOP §8.1 逐頁核查：P4 五個講解詞 capolista / pareggio / rimonta / girone / rigori 在 P4 正文或練習中全部出現（girone 除講解行外另有正文 1 處）。**不阻斷定稿。**

## 點名核查 3—— legacy 數字（6ª / 7ª / 18.20 / 17.30）

| 項 | 應為 | 實測 |
|----|------|------|
| P6 排名句 | 「Nel ranking stagionale l'Italia è 6ª con 9,214 punti.」×1 | 源碼 `content56.py:184` ×1、SVG p6 ×1、print p6 ×1、web p6 ×1、.text.md 第 717 行 ×1；卡片目視確認在位 |
| 6ª 其餘 | 僅正當「La 6ª giornata」用法 | .text.md 另 ×2（第 411、719 行，皆為「La 6ª giornata」）；SVG 全體另 ×2（p4 ×1、p6 ×1，同句）；無其他 6ª |
| 7ª | 0 處 | 源碼 0、SVG 全體 0、雙 PDF 0、.text.md 0 |
| 18.20 | P2 ×3 | 源碼 ×3、SVG p2 ×3、print p2 ×3、web p2 ×3、.text.md ×3 |
| 17.30 | 0 處 | 源碼 0、SVG 全體 0、雙 PDF 0、.text.md 0 |

## 點名核查 4——Q15、P2 懸句、繁體字、SVG 變化面

- **Q15**：.text.md 第 195 行「lezioni sono sospese in 14」在位；答案附錄「15. 14 — 12月7日週一，14個大區和自治省不上課。」在位；print P2 文字層同句在位；外部核實：12 月 7 日停課實為 12 大區 + Trento + Bolzano = 14 個實體（見「外部事實核實」）。
- **P2 欄末懸句**：「E a scuola? Lunedì 7 dicembre le / lezioni sono sospese in 14 tra / regioni e provin…」卡片目視在位（第二欄頂以「San Pietro.」收束上段後接續）；正文段落與核心逐字相同（24/24 段落核驗），屬核心版式原樣攜帶，非本版缺陷。
- **繁體版簡體獨用字逐字複核**：以 Python codepoint 逐字計數（不用 bracket grep，避免 locale 下多字節字符誤報）：为 0、说 0、国 0、学 0、义 0、发 0、对 0、让 0、头 0、读 0——在 .text.md、8 張 SVG、雙 PDF 文字層中**全部 0 命中**。
- **SVG 變化面（與 04:21 版逐字節比對）**：僅 p2/p4/p6 改變，其餘 5 張逐字節相同——p1 `6e6a4502…` 同、p2 `45120d18…`→`5c3398b8…` 變、p3 `4a1fd1b6…` 同、p4 `5c205490…`→`cd4ff065…` 變、p5 `992149d1…` 同、p6 `fb5df349…`→`9e740c2b…` 變、p7 `13b241ec…` 同、p8 `0264a3cb…` 同。現值與 SYNC-LOG / KIT fix9+fix10 節完全一致。

## 150 題逐題重推

- **答案附錄**：distinct 150（1–150 全有，無缺無多；附錄段正則核實）。
- **答案鍵 vs P8 SVG**：附錄鍵與 `p8.py extract` 提取的 P8 印刷鍵逐題比對 **0 錯配**（含 20 個多詞鍵：40/41/43/44/45/46/58/60–64/77/133–138/150，逐題驗過，全部逐字相等）。
- **答案鍵 vs 核心**：p8 compare CLEAN（keydiff=[150] 僅註解改向）；P8 附錄卡片目視與 .text.md 附錄逐條一致（抽查 113/115/118/120/125/129/133/137/141/144/147/149/150 均相符）。
- **逐題人工重推**：150 題全部答案鍵與題面/原文/圖表一致（全文 1329 行已逐行精讀）。
  - 配對題：Q25–28（c/a/d/b）、Q52–55（d/a/c/b）、Q141–144（b/d/c/a）與選項表逐項對上。
  - 算術：Q85（35−33=2）、Q86（33+32=65）正確。
  - 動詞變位抽查重點：Q40 ha aperto、Q41 è andata、Q42 portava（imperfetto，習慣義）、Q43 si è chiusa、Q60 ha vinto、Q61 ha segnato、Q62 sono arrivati、Q63 abbiamo guardato、Q64 ha pareggiato、Q77 ci sarà、Q93–96 cambi/voti/trovi/decida、Q101–103 giocherà/vedremo/vincerà、Q105–107 porti/vinca/sia、Q109–111 cambierebbero/leggeremmo/avessi——全部正確。
  - Q150 寫作範文程序計數（空白切分）為 **91 詞**，與標註「H 範文（91 詞）」一致。
- **中文講解層逐項對照**：P7 金句 8 條中文釋義均準確且逐字引自本期文章（頁碼：P1/P2×2/P3/P4/P5/P6×2，與正文出處一致）；無簡體獨用字（見門禁表）。

## 全部 Nota 詞核查（SOP §8.1：講解詞須真實出現在正文）

逐頁 print PDF 文字層核查（詞幹計數，含講解行本身 1 處；與 15:43 輪計數逐項相同）：P1 sorteggio ×9 / testa di serie ×4 / girone ×8、P2 ponte ×12 / ferie ×5 / patrono ×3 / casetta ×2 / presepe ×3 / albero di Natale ×2、P3 Prima ×17 / direttore musicale ×3 / regia ×4 / cast ×3 / diretta ×4、P4 capolista ×4 / pareggio ×2 / rimonta ×3 / girone ×2 / rigori ×2、P5 finalista ×3 / brano ×3 / inedito ×2 / commissione ×5 / pronostico ×1（另有 pronostici / pronosticati / pronosticata 變體）、P6 emendamento ×1（另有 emendamenti ×4）/ scaglione ×3 / relatore ×1（另有 relatori ×1）/ copertura ×3 / deficit ×3、P7 girone ×3——**全部在正文或練習中出現**（單數僅見於講解行者均有複數/派生變體在正文，屬 round 7 已接受先例）。P4「il girone」自 fix9 起正文在位，不再是例外。

## 日期星期表（TZ='Europe/Rome' `date -d` 實測，全部通過）

| 日期 | 星期 | 版內用法 |
|------|------|----------|
| 2026-12-06 | 週日 | 抽籤（Euro 2028，18:00 貝爾法斯特） |
| 2026-12-07 | 週一 | Scala《Otello》開季、Sant'Ambrogio、Gubbio 點燈、學校停課 |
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

另：P7 ERRORI TIPICI「Lunedì 1º dicembre → Martedì 1º dicembre」糾正正確（12 月 1 日確為週二）；「Sabato 13 dicembre → Domenica 13 dicembre」糾正正確（12 月 13 日確為週日）。

## 外部事實核實（本輪新鮮核實 8 組；其餘沿用前輪核實，內容未變）

- **意甲 MD13（2026-11-27–29）**：Como–Juventus 3–0（juventus.com 官方戰報、flashscore；Nico Paz 45'+1、Douvikas 63'/80'）、Roma–Monza 4–0、Inter–Genoa 4–0、Lazio–Torino 2–1（客勝保榜首）、Venezia–Bologna 0–0、Frosinone–Parma 3–0、Udinese–Fiorentina 1–0、Sassuolo–Napoli 0–0；積分榜 Como 29 分第 4、Juventus 21 分第 7（serieagoal、giornalerossoblu、lavoceditalia 均一致）；週一場 Lecce–Atalanta 18:30、Cagliari–Milan 20:45（TO-FILL，賽果已知 1–2 / 0–1）。版內 8 場已賽 + 2 場待賽、積分榜 7 隊分數全部一致。
- **歐冠 MD5（2026-11-24–25）**：Como–AEK Atene 1–0、Manchester City–Napoli 2–2、Inter–Stoccarda 2–0、Paris Saint-Germain–Roma 2–2（onefootball、sport-minute、webtech360 等多源一致；「Como Rise to Third」——Como 12 分第 3；Inter 12 名 9 分——與版內「Il Como è terzo con 12 punti, l'Inter è 12ª con 9, la Roma è 25ª con 5, il Napoli è 28º con 4」一致）。
- **Euro 2028 抽籤**：12 月 6 日週日 17:00 GMT / 18:00 CET，貝爾法斯特國際會議中心；54 隊、12 組、12 組頭名 + 8 個最佳次名出線；意大利為 12 支種子隊之一，避開的 11 隊（Francia、Belgio、Olanda、Germania、Spagna、Inghilterra、Portogallo、Danimarca、Norvegia、Croazia、Grecia）與版內逐字一致；預選賽 2027 年 3–11 月；決賽圈 2028 年 6 月 9 日–7 月 9 日，英/蘇/威/愛（FIGC 官方、football-italia 多源一致）。
- **Scala《Otello》**：12 月 7 日週一 18:00 開季，Myung-Whun Chung 首任音樂總監首演、Damiano Michieletto 導演首演、Brian Jagde / Eleonora Buratto / Luca Salsi 主演；Rai 1 自 17:45 直播、Rai Radio 3 同播；Prima Diffusa 自 11 月 30 日；Under 30 預演 12 月 4 日週五；50 週年首次電視直播（1976 年 12 月 7 日，同為《Otello》）（teatroallascala.org 官方、arte-news、quamilano 多源一致）。
- **BookCity**：第 15 屆，11 月 29 日週日於 Teatro Franco Parenti 閉幕（Samantha Harvey、Paolo Giordano）；官方結算 537 場 BookCity 直辦活動（另 439 城辦、241 省辦）；下屆 2027 年 11 月 22–28 日（BookCity 官方通稿、ameve 多源一致）。
- **Sarà Sanremo**：12 月 11 日週五 21:30、Rai 1、Teatro del Casinò；六位決賽者 Florinda《Senza 'e te》、Petit《Sei tu》、Santamarea《Tutto questo mare dentro》、Lens《Che scemo》、Nausica e l'Inganno《Ancora》、Primogenito《Ho già le mie battaglie》；無 televoto、由 Stefano De Martino 主持的音樂委員會選出；勝者為第 24 位 Campione，同晚公布其餘 23 Big；Sanremo 2027 於 2 月 16–20 日在 Ariston（allmusicitalia、eolo、londononeradio 多源一致）。
- **manovra**：修正案總數——版內「circa 6.558」，外部來源兩說：6,559（doppiominimo 11-29 截稿、studiomecommercialisti）與 6,558（metroxroma、jamma「Delle 6.558 proposte complessivamente presentate」）；版內有「circa」兜底且 6,558 亦有來源直接佐證，Q90 答案 A 仍以版內數為準，版內自洽（見觀察 A）。其餘數字全部一致：約 700「segnalati」、委員會 12 月 3–4 日首輪投票、12 月 9 日復會、12 月 10 日修正案截止、12 月 16 日委員會收尾、12 月 18 日進 Aula、12 月 30–31 日最終批准；約 260 億、157 條；Irpef 33% 至 55,000 歐（原 50,000）；DPB 10 月 15 日送布魯塞爾（前輪已驗）。
- **Gubbio**：12 月 7 日週一 18:20 點燈（官方節目單 11 月 27 日更新；ilmeteo、preghiere.ai），與聖彼得廣場連線首度同亮；點燈人 Bebe Vio Grandis（殘奧冠軍）；750 米高、約 450 米底、8,500 米電纜；Guinness 紀錄自 1991；Alberaioli 志工自 1981；燈亮至 2027 年 1 月 10 日（多源一致）。
- **學校停課（Q15 依據）**：12 月 7 日停課為 12 大區 + Trento 自治省 + Bolzano 自治省（5–8 日連休）= 14 個實體；仍上課為 Emilia-Romagna、Lazio、Lombardia、Marche、Sardegna、Toscana、Basilicata 7 個（米蘭因 Sant'Ambrogio 另休）；聖誕假多數大區 12 月 23 日起、2027 年 1 月 7 日週四返校（Sicilia 例外 1 月 8 日，版內寫「多數」已兜底）（operanewsapp、gomamma、tecnicadellascuola 多源一致）。
- 沿用前輪核實（內容未變）：UEFA 賽季排名 6ª / 9,214（多源一致，fix8 正確）；Torino FF 第 44 屆 12 月 2 日閉幕（獲獎者 TO-FILL）；Santa Lucia 錫拉庫薩遊行、cuccìa/arancine；1976 年《Otello》Kleiber/Zeffirelli。

## 紅線掃描：通過

- 無國際政治（戰爭、地緣政治、外交均無）；P6 manovra 是意大利國內政治（目標國意大利，SOP 允許）；「in attesa del via libera dell'Unione europea」「mandato a Bruxelles」僅為國內法案程序的事實條件，非國際政治內容。
- 無中國相關內容（目標國非中國；全版無中國國內政治）。關鍵詞掃描（print + web 文字層 + .text.md 合併）：中國/台灣/美國/俄羅斯/烏克蘭/戰爭/普京/川普/拜登/習近平/台灣海峽/南海/以色列/加沙/哈馬斯/北約/NATO/Ukraine/Russia/guerra 均為 0 命中。

## 8 卡目檢記錄（cards/ 下 8 張 PNG，1950×2700，逐張看過；均為 2026-12-05 15:04 新渲染）

| 卡 | 目檢結果 |
|----|----------|
| p1-prima | 乾淨。刊頭、頭條橫幅、兩欄正文、LA SETTIMANA 欄、IN QUESTO NUMERO、LA PAROLA DELLA SETTIMANA、德比照片+圖說、QUIZ LAMPO 10 題均無溢出/重疊/壓字；IL GIRONE (TO-FILL) 欄頭與 TO-FILL 句在位。 |
| p2-vita | 乾淨。新 presepe 句「In molte piazze c'è anche il presepe, con le statuine e le luci.」渲染正常；Q18「Noi ___ (andare) al mercatino di Bolzano.」在位；Gubbio 專欄「Lunedì 7 dicembre, ore 18.20」右對齊正確；LO SAPEVI / E TU 框無溢出；懸句位於第二欄頂，版式與核心一致。中文譯文末尾括號跨行（見觀察 C）。 |
| p3-cultura | 乾淨。Verdi 照片+圖說、IL PROGRAMMA / E TU 框、練習 A–D（含 Q46 置於第 4 欄頂）均無溢出/重疊；Torino FF TO-FILL 句在位。 |
| p4-sport | 乾淨。fix9 三句全部清晰可見（due pareggi / rimonta / girone）；積分榜框、15 輪賽程表（隔行底色，10 場與文字層一致）、譯註框（含「il girone」）、練習 A–D 均無溢出；Nota 框位於第三欄。 |
| p5-giovani | 乾淨。Mina 照片+圖說、IL PIANO DELLA SETTIMANA、I GIOVANI IN NUMERI、E TU 框無溢出；中欄下半留白較多（文章結束早），非缺陷。中文譯文末尾孤「。」（見觀察 C）。 |
| p6-approfondimento | 乾淨。**目視確認 IL RANKING UEFA 框印「Nel ranking stagionale l'Italia è 6ª con 9,214 punti.」**；copertura 句在稅收段落清晰可見；LA STRADA DELLA MANOVRA 時間軸框、LEGGERE I NUMERI 框、積分條形圖（Lazio 35 最長、Juventus 21 最短，比例正確）均正確無溢出。 |
| p7-lingua | 乾淨。三欄語法（A2 未來時 / B1 虛擬式 / B2 假設句）、ERRORI TIPICI 框、Manzoni 照片+圖說、FRASI DELLA SETTIMANA 8 條金句（逐字引自本期文章，頁碼 P1/P2×2/P3/P4/P5/P6×2 正確）、下期預告黑條均無溢出/壓字。 |
| p8-valutazione | 乾淨。練習 A–H（113–150 題）、Vermeer 照片+圖說、RISPOSTE 附錄 1–150 三欄均完整可讀，無溢出/重疊；最小字號 9.75pt（見門禁表）。 |

**目檢總評**：8/8 無溢出、無重疊、無壓字、無壓框線。

## 15:43 輪（proofread-round1.md）關鍵結論逐項複核

| 15:43 輪結論 | 本輪複核 | 成立？ |
|---|---|---|
| 三產物 SHA 與 SYNC-LOG / KIT 逐字節一致 | 本輪實測三值逐字節相同（見上表） | ✓ 成立 |
| 12 項機械門禁獨立重跑全綠 | 本輪 12 項全部獨立重跑，全綠；另補跑 freeze baseline 8/8（該輪未跑） | ✓ 成立 |
| 門禁輸出與 render4 記錄逐字節相同、無漂移 | freeze-diff / p8-compare / occlusion 三份 JSON 逐字節相同；其餘門禁逐項一致 | ✓ 成立 |
| fix9 五句 + fix10 Q18 在位，舊裸題幹 0 殘留 | 五層核實（源碼/SVG/.text.md/雙 PDF）全部在位，舊題幹全處 0 | ✓ 成立 |
| 遺留 ① freeze 7/8 已解決 | 本輪親取鎖重跑 baseline **8/8**（核心 SVG 前後未變） | ✓ 成立 |
| 遺留 ② P4「il girone」已由 fix9 補入正文 | 五層核實 + print P4 `girone` ×2，與核心同數同式 | ✓ 成立 |
| 150 題逐題重推 0 錯配 | 本輪逐題重推 + 附錄鍵 vs P8 SVG 鍵 0 錯配 | ✓ 成立 |
| Q150 範文 91 詞 | 空白切分計數 91 詞 | ✓ 成立 |
| 全部 Nota 詞逐頁核查通過 | 逐頁計數與該輪逐項相同（見上節） | ✓ 成立 |
| 8 卡逐張乾淨 | 本輪逐張目檢，8/8 乾淨 | ✓ 成立 |
| TO-FILL 7 處原樣保留 | .text.md ×7、SVG ×7（p1×2/p3×1/p4×3/p5×1）、print ×7、web ×7，四處一致 | ✓ 成立 |
| 繁體版簡體獨用字 0 命中 | codepoint 逐字計數，.text.md + 8 SVG + 雙 PDF 全部 0 | ✓ 成立 |
| 觀察 D2：KIT 卡片總字節數滯後（7,321,273 B） | **已關閉**：KIT 已於 2026-12-05 19:30Z 更正為 7,375,014 B；本輪 `stat` 逐張求和實測 7,375,014 B，一致 | ✓ 關閉 |
| 觀察 A：修正案數 6.558 vs 6.559 | 仍為觀察（見下）：本輪新查到 6,558 亦有來源（metroxroma、jamma），「circa」兜底，非缺陷 | 觀察存續 |
| 觀察 B：P7 A2 例句用 passato prossimo | 仍在位，教學觀察，非缺陷 | 觀察存續 |
| 觀察 C：卡片兩處中文換行孤字 | 仍在位（P2 括號跨行、P5 孤「。」），正常 CJK 換行，非缺陷 | 觀察存續 |

- 另：SYNC-VERIFY-2026-12-05.md §4 的記錄閉合項（KIT 6 處 + SYNC-LOG 2 處）在本輪工作期間（2026-12-05 19:30–19:31Z）已由他人補記完成：KIT 頭行已為 build 16 指紋、卡片總計已為 7,375,014 B、文字層已為 45,185 B、SVG 哈希表已為 render4 現值、「il girone 仍待 fix9」已更正；SYNC-LOG render4 節已標明「同步 core-it build 16」並列核心指紋、已加遺留閉合句，04:21 節結論亦已加補記標明過時。本輪實測：KIT 所載核心指紋與 FIX10-LOG 及本輪核心實測逐字節一致；卡片總計與 `stat` 實測一致。**記錄層已閉合，無遺留。**

## 觀察（非缺陷，不阻塞定稿）

### 觀察 A——修正案數 6.558 vs 6.559（沿用 round1，極小觀察；本輪有新證據）

- 版內寫「circa 6.558 emendamenti」；外部來源兩說：6,559（doppiominimo，2026-11-29 截稿）與 6,558（metroxroma、jamma「Delle 6.558 proposte complessivamente presentate」）。
- 有「circa」兜底，且 6,558 本身有來源直接佐證；Q90 答案 A 仍以版內數為準，版內自洽；不列為硬缺陷，僅登記供協調員酌情。

### 觀察 B——P7 A2 例句用 passato prossimo（沿用 round1，教學觀察）

- P7 A2 節（futuro semplice 講解）例句「Domenica abbiamo saputo il girone」用 passato prossimo。語法正確、對比有意，僅登記。

### 觀察 C——卡片兩處中文換行孤字（沿用 round1，排版觀察）

- P2「E TU?」框中文譯文末尾「（讀者來信）。」括號跨行拆開；P5「E TU?」框中文譯文末尾單獨一個「。」成行。均為正常 CJK 換行，無溢出、無重疊、無壓字，不構成缺陷。

## TO-FILL 登記（7 處 / 5 項，只登記，不填數）

| # | 位置 | 內容 | 狀態（2026-12-05 校對時） |
|---|------|------|---------------------------|
| 1 | P1 IL GIRONE (TO-FILL) 欄頭 + 段落 | Euro 2028 抽籤分組（對手、日程、意大利首戰） | 抽籤 12 月 6 日週日 18:00 貝爾法斯特；校對時抽籤尚未見報填入，填數輪取官方結果填入 |
| 2 | P1/P4 MD13 週一場 | Lecce–Atalanta 18:30、Cagliari–Milan 20:45 賽果 | 現已知：Lecce–Atalanta **1–2**、Cagliari–Milan **0–1**（供填數輪參考） |
| 3 | P4 Coppa Italia 16 強 | Inter–Genoa、Como–Cremonese、Juventus–Sassuolo 賽果 | 現已知：Inter–Genoa **1–0**、Como–Cremonese **0–2**、Juventus–Sassuolo **2–1**（供填數輪參考） |
| 4 | P3 Torino Film Festival | 三競賽獲獎者 | 現已知：最佳影片《L'Espèce explosive》（Sarah Arnold）、紀錄片《Dream of Another Summer》、短片並列《Qué tú hace, Sara?》/《Monochrome》（供填數輪參考） |
| 5 | P5 Sarà Sanremo | 優勝者 + 其餘 23 Big | 12 月 11 日週五晚 Rai 1，校對時尚未發生 |

- 核實：TO-FILL 出現次數 .text.md ×7、SVG ×7（p1×2、p3×1、p4×3、p5×1）、print PDF ×7（p1×2、p3×1、p4×3、p5×1）、web PDF ×7，四處一致，均為預期占位。

## 其他已核對無誤的細節

- P1「LA SETTIMANA」與 P4 賽程、P2/P3/P5/P6 各節日期互相一致；P4 MD15 賽程表 10 場與文字層一致（VEN 1 / SAB 3 / DOM 4 / LUN 2）。
- P4/P6 兩處積分榜一致（Lazio 35、Roma 33、Inter 32、Como 29、Milan 27、Frosinone 23、Juventus 21）；P6 條形圖與數字一致。
- .text.md 全文 1329 行已逐行精讀；意大利語核心正文拼寫/性數/變位/標點無誤；繁體中文講解層逐項對照無誤。
- ABSTRACT.txt 為繁體中文單行，無 ASCII 雙引號，內容與本期相符（VOL.7、8 版、A2–B2、150 題；主題：Euro 2028 抽籤、Otello、Immacolata、意甲、Sanremo、manovra）。
- 核心對齊：freeze diff 修串 0、adjudicate PASS（Layer A/B 未解釋 0）、p8 compare CLEAN、核心 24 條正文段落逐條與本版逐字相同。
- 卡片 mtime 均為 2026-12-05 15:04（render4）；8 張 PNG 合計 7,375,014 B，與 KIT 更正值一致。

## 校對紀律

- 未改任何生產文件、未渲染（freeze baseline 重跑 run.py 除外——其只重建核心 build-copy 的 SVG baseline，不改源碼/產品；跑完複測三產物 SHA 逐字節未變）、未跑 lint --write、未做 git 操作、未碰 rebase 狀態、未碰其他版/其他周、未碰 W49。
- 未運行 dump_reg.py；未 import 任何 content*.py；freeze --out 指本輪 scratch，未指版目錄；未動 `hidden_files/w50/ledger.md` 與 `run-log.md`；未碰 stash、未碰推循環。
- 渲染鎖：僅取 goals 側 `render.lock.d` 一把（1 秒緊輪詢取到，取鎖後 `free -m` 1798MB 通過，跑完驗 token 精確一致才釋放）；除此之外未取任何渲染鎖。
- SYNC-LOG.md / WEEKLY-KIT.md 在本輪工作期間（19:30–19:31Z）由他人補記更新（本輪只讀未改）；本報告所述記錄狀態以更新後現版為準。
- 本報告為本輪唯一寫入生產目錄的文件；門禁產物均在 `hidden_files/w50/scratch-it-zh-tw-round3/`。
