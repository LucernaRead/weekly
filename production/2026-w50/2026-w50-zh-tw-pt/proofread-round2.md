結論：定稿 (FINAL)

# W50 zh-tw-pt 獨立全量校對報告 — round 2（post-sync 確認輪）

- **版次：** 2026-w50-zh-tw-pt（繁體中文正文 × 葡萄牙語講解，VOL.7）
- **產品：** core build-11 sync，2026-12-06 12:57–12:58 UTC 渲染
- **校對員：** 獨立校對（round 2；與 syncer 不同人；round 1 為 pre-sync 產品定稿，見 `proofread-round1.md`）
- **校對日期：** 2026-12-06（UTC）
- **標準：** SOP §8 獨立全量校對 + 本輪 sync 驗證。只做校對：未改產品、未渲染、未 commit、未 push、未跑 `lint --write`、未碰渲染鎖與推循環。
- **工作日誌 / 腳本：** `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-tw-pt-round2/`（`run_gates_r2.py`、`reg_vs_p8_r2.py`、`gates-round2.log`、`gates-round2.json`、`p8-extract-pt-r2.json`、`p8-compare-pt-r2.json`、`freeze-diff-pt-r2.json`、`occlusion-pt-r2.json`、`reg-vs-p8-r2.json`、`print.txt`/`web.txt`、`qc_p7_readers_corner.png`）
- **範圍（本輪）：** 驗證 build-11 sync——三處填空就位（P2 天氣、P4 賽果、P5 現場）、round-1 已確認項不變、《雙囍》修訂與現行核心一致。**12月6日晚間項目（TPBL 12月6日兩場、壁球冠軍、阿信12月6日演唱會、AAA Day 2）仍為 pending lines，不在本輪範圍內；晚間 sync 填入 + 重渲染後須再做一輪全量校對。**

## §1 產品與 SHA-256（校對首尾兩次實測一致）

| 產品 | 字節 | SHA-256 |
|---|---|---|
| print `Lucerna-VOL7-zh-tw-pt.pdf` | 9,033,348 | `2f732bf229558ccd6cf69764eceabb391509d4abfcf3d060958f6403cab69471` |
| web `Lucerna-VOL7-zh-tw-pt-web.pdf` | 1,726,767 | `d800fbd3b970b97bf96723803f811d3002adab11c711bbb141d10aee5128ec60` |
| text `2026-w50-zh-tw-pt.text.md` | 55,730 | `c0fc43d7fbdfeaf6fec680b196cff6d549321487a59a4506f0074af40c632f44` |

三者與任務給定值逐字一致；校對開始與結束時各實測一次，完全相同，產品在校對前後未變。同步源 core build 11 亦實測確認：print 9,679,312 B `73b69c5f…160946f`、web 2,023,427 B `303485af…55f4415c`，與 KIT 一致。

## §2 門禁獨立重跑

腳本 `run_gates_r2.py`（日誌 `gates-round2.log` / `gates-round2.json`）。以下逐項為獨立重跑實測：

- **checks.py：PASS。**
- **freeze baseline（`tools/freeze.py baseline`，scratch 拷貝，輸出重定向）：版 8/8 SVG byte-identical；核心 8/8 SVG byte-identical。** 兩路重跑均未改動已發文件（core integrity：8 檔重哈希不變）。
- **freeze diff `--strict-cjk`：rc=1（預期內，已裁決）。** 新增 CJK 共 43 字：葡 8 / 萄 8 / 牙 8 / 語 7（P1 badge + 頁腳讀者語名）+ 王 1 / 海 1 / 神 1 / 劉 1 / 若 1 / 英 1 / 阿 1 / 信 1——人名用字已見於核心（見 KIT 裁決），與 KIT 所列逐字一致；無其他新增 CJK。新增 Latin 626 條（講解層翻譯，預期內）。
- **p8.py extract：150/150**（rc=0）。**compare vs core：CLEAN，keydiff []，missing []，extra []。** 單字母鍵分布與 core 完全相同：A 28 / B 26 / C 25。
- **occlusion audit：** selftest 通過，0 flags，vs core 新增 0。**boxtitle：** 48 titles / 780 body lines / 0 DEFECT / 0 OBSERVE。**spill sweep：** 0 SPILL（39 boxes，159 candidates，全 OBSERVE）。
- **print == web 文字層：** P2–P8 全部 0 posdiff / 0 msdiff；P1 僅 1 處 posdiff——masthead "Lucerna" x 座標差 2.6 pt（499.1 vs 501.7），core build 11 兩路 PDF 存在完全相同的位移，系兩路 PDF 管線的系統性 artifact，非 pt 缺陷（round-1 觀察 9，再確認）。`pdftotext -layout`：print 112,830 B = web 112,830 B，diff 為空。
- **頁最小字號（print = web）：** P1 12.0，P2–P5/P7 11.62，P6 12.75，P8 9.75；全刊最小 9.75 pt（P8 keys 區）。
- **TO-FILL：本版 0 = core 0**（`TO-FILL`/`待補` 皆 0）。**§1.1：** 紙色 #fbfaf6 存在，VOL.7 計數 10 = core 10，頁腳 `·` 計數 0。
- **已發 `.text.md`：** 由 SVG 導出復現，`cmp` 逐字節相同（55,730 B）。

## §3 150 題逐項比對（REG vs P8，腳本化）

腳本 `reg_vs_p8_r2.py`：從 freeze build-copy 源文件解析全部 `.ex()` / `.match_set()` / `reg_ex()` 調用建成 registry，與已發 P8 extract 逐項比對。結果：

- **REG 共 150 題，序號 1–150 連續，無缺失、無重複。**
- **鍵逐項比對：0 處不符**（Q150 寫作題 extract 記為 `✓`，與 registry 的開放題一致）。
- **單選 / 完形單選鍵全部屬於 {A, B, C}**（0 項越界）。
- **配對 16 項，4 組各覆蓋 a–d：** Q25–28、Q43–46、Q61–64、Q79–82。
- **級別：** A2 44 / B1 74 / B2 32。**題型：** 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1。
- **按頁：** P1 10，P2–P6 各 18，P7 12，P8 38；與 KIT 一致。
- **範文（Q150）：147 字**（自 `.text.md` 計數），在 120–180 字要求內。
- **P8 級別 chips：** core = pt = A2 8 / B1 20 / B2 10（round 1 已核，本輪 p8 compare CLEAN 再次確認）。

## §4 Sync 驗證（本輪重點）

- **僅 P2/P4/P5 變動：** 5 張 SVG（p1/p3/p6/p7/p8）SHA 與 KIT round-9 列表逐項相同；p2/p4/p5 SHA 與 KIT 所列 build-11 sync 值逐項相同。round-1 已確認項未變。
- **填空逐字驗證（core → pt，空白歸一化子串比對）：** P2 天氣整段、P4 6 條賽果（12月2/4/5日 + 半場84分破紀錄 + 攻城獅第100勝）、P5 5 條現場（劉若英 / JANNABI / Stray Kids / RubberBand / AAA 大賞）**全部在 pt SVG 中與核心逐字一致**，無一缺失。
- **Pending lines（4 條，全部在位，措辭與核心一致）：** 「12月6日：海神對夢想家，今晚開打」「12月6日：攻城獅對特攻，今晚開打」「壁球決賽今晚5點30分開打」「AAA第二天得獎待續，阿信今晚台北小巨蛋開唱」。
- **框標題：** P2「O tempo　Weather」、P4「Resultados　Results」、P5「Ao vivo　Live reports」——框標題為葡語譯名 + 英文第二行，屬 fan-out 講解層設計（round-1 §4 已確認），P4 第二行已由「Results to fill」改為「Results」。三處葡萄牙語 gloss（天氣 / 賽果 / 現場）逐句審過，語法正確、數字與中文一致（見 §5 末）。
- **P4 「你呢？」框 + HBL note 已下移 +578px：** 卡面目檢確認在賽果框之下，無重疊（sync log 所述 en 版漏移 bug 在 pt 不存在；pt 的 yy 行已驗）。
- **P5 孤兒修正：** 「首度擴大為雙日」→「首度雙日」已在位。
- **《雙囍》修訂與現行核心一致：** P3 正文、film file、Q29/Q38/Q119 與 P8 keys 均為「3項 / 與《功夫》並列本屆最多」；keys Q29=A、Q38=3、Q119=A（p8 extract 實測）。

## §5 填空事實重驗（新鮮來源，2026-12-06 當日檢索，不復用舊輪結論）

- **天氣（P2）：** CWA 一週預報（12月6日 05:00 發布）：12月7日台北 22–32°C、8日 22–30°C；8日鋒面接近、9日鋒面通過 + 東北季風增強、北部轉涼；10–12日台北白天 21–23°C（10日 20–23、11/12日 19–22）、北部東半部短暫雨。與填空一致（見 §7 觀察 2 的措辭注記；13日降雨機率見 §7 觀察 3）。
- **TPBL（P4）：** 12月2日國王 104–99 戰神（TSNA 12月2日）、12月4日國王 98–79 特攻（TSNA 12月4日）、12月5日海神 143–102 雲豹、半場 84 分 + 全場 143 分雙破聯盟紀錄（緯來 / TSNA 12月5日）、12月5日攻城獅加時 96–92 戰神、隊史例行賽第 100 勝（TSNA 12月5日）。**全部確認。**（附帶糾正 round-1 §5 一處：round-1 稱「12月4日勝攻城獅 98–79」有誤，當日對手是特攻；當時賽果框尚為 TO-FILL，產品無誤；核心 build 11 寫對了。）
- **壁球（P4）：** 女單決賽 艾舒比妮（Nour ElSherbini）對 艾哈瑪美（Hania El Hammamy）、男單 阿薩爾（Mostafa Asal）對 高爾（Paul Coll），決賽 12月6日 17:30 開打（PSA 官方）。與填空一致。
- **P5 現場：** 劉若英小巨蛋唱 3 小時（18:30–21:30）、27 首歌（KKBox 台北站歌單計 27 首）、4年53城112場巡演畫句點；JANNABI 北流最終站唱了《淚橋》（現場 fancam 標題驗證）；Stray Kids 香港站 30 首歌、安可兩次、8 人全員（setlist 頁）；RubberBand 西九 3 小時、29 首歌、安可兩次（KKBox rundown 計 29 首；娛壹「連兩次 encore 共 29 首歌」）、6號唱了《夢之延續》（明周：首唱未完整、第二次 encore 重唱唱畢）。**全部確認。**
- **AAA Day 1（P5）：** 大賞 ATEEZ（Album of the Year）、RIIZE（Stage of the Year）、ITZY（Music Icon of the Year）；影帝金宣虎、影后高允真（皆 OTT，憑《這愛情可以翻譯嗎？》）；高允真另得 Best Couple + Asia Celebrity，首日三獎；告五人得 Inspiring Choice（MoneyToday / u4get 12月6日）。與填空一致。
- **葡語 gloss 審核：** P2「A 7 e 8 de dezembro continua quente, em Taipei acima de 30 °C. A 9 de dezembro passa uma frente; a monção arrefece o norte para 21–23 °C de 10 a 12 de dezembro, com chuvas breves. A 13 de dezembro sobe a probabilidade de chuva.」；P4「國王 venceu duas vezes; 海神 bateu o recorde de pontos da liga, 143–102. Os jogos de 6 de dezembro e as finais de squash são hoje à noite.」；P5「5 de dezembro: 劉若英, 27 canções; final dos JANNABI; Stray Kids, 30; RubberBand, 29. AAA: ATEEZ, RIIZE, ITZY. 阿信 + 2.º dia dos AAA hoje à noite.」——三段語法正確，數字與中文填空一致；P2 gloss 略去「12月8日晚上鋒面接近」一節，屬 gloss  condensação，與全刊 gloss 風格一致。

## §6 卡面目檢（8/8，全分辨率）

`cards/p1-front.png` … `p8-test.png`（1950×2700）逐張看過：版頭、badge、標題、欄、圖片、P8 keys 均在位；無溢出、無重疊、無缺件、無頁腳侵入。

- **P1：** 與 round 1 相同（SVG 未變），版頭、badge、主標題、兩篇文章、Notas 框、右側欄、Q1–10 齊全。
- **P2（sync 改動頁）：** 天氣框「O tempo　Weather」已填滿——中文 5 行 + 葡語 gloss 6 行，全部在框內，無溢出；「E tu?」框在其上，完整無壓；頁腳清晰。
- **P3：** 與 round 1 相同（SVG 未變），《雙囍》3項 / 與《功夫》並列本屆最多在正文、Q29/Q38、film file 中表述一致。
- **P4（sync 改動頁）：** 賽果框「Resultados　Results」已填滿——11 條 + gloss，全部在框內；「E tu?」框 + HBL note 在其下，無重疊；時間軸標題完整、距右緣充足；Q47–64 齊全。
- **P5（sync 改動頁）：** 現場框「Ao vivo　Live reports」已填滿——5 條 + gloss，全部在框內，框底距頁腳充足；其餘欄位與 round 1 相同。
- **P6：** 與 round 1 相同（SVG 未變），時間軸標題「Linha do tempo de 7 a 13 de dezembro — Uma semana numa linha – as datas importantes」完整、末詞齊全、距右緣留白充足。
- **P7：** 與 round 1 相同（SVG 未變）；「Canto dos leitores　Readers' corner」標題曾在縮放圖上疑似切邊，已用 2× 放大裁切（`qc_p7_readers_corner.png`）逐字核對——「corner」末字母完整，無切邊。
- **P8：** 與 round 1 相同（SVG 未變），A–F 六區、Q113–150、答案 keys（每題附葡語短注）、範文 147 字、寫作區照片均在位；keys 區收尾乾淨，無疊印。

## §7 觀察（非阻擋，共 7 項）

1. **P1 masthead 位移：** print vs web 的 x 座標差 2.6 pt（499.1 vs 501.7）。core build 11 存在完全相同的位移，系兩路 PDF 管線的系統性 artifact，非 pt 缺陷（round-1 觀察 9，再確認）。僅作記錄。
2. **天氣框數字措辭（核心原文，pt 逐字同步）：** 「12月7日、8日還是暖熱，台北白天30°C以上」——CWA 12月6日 05:00 表給台北 12月7日高溫 32°C、12月8日高溫 30°C（22–30），「以上」對 12月8日略寬（恰為 30，非 30 以上）；「早晚17到20°C」——台北自身低溫為 19–20°C，17°C 是北部地區表的低溫。句意（仍暖熱、後半週轉涼）正確，屬核心的凝縮寫法，不改。
3. **13日降雨機率：** CWA 一週產品只覆蓋 13日到 06:00；「13日降雨機率提高」取自 11月27日一個月展望（核心 KIT 已註明），晚間 sync 將以 17:00 CWA 更新精修。不改。
4. **Round-1 觀察 1–10：** 全部仍適用、未變（sync 只動 P2/P4/P5 三框 + 指引句 + P4 「你呢？」位移 + P5 孤兒修正）；其中 round-1 觀察 5（「12月2日起轉偏東南風」措辭）與觀察 2（菊展 45 萬人次未獨立證實）等仍為記錄，不阻定稿。
5. **P2 天氣 gloss 略寫：** 葡語 gloss 未提「12月8日晚上鋒面接近」，只寫 9日鋒面通過。gloss  condensação，與全刊風格一致，不改。
6. **壁球女單決賽在本輪校對進行時已有結果：** PSA 現場報導（台北時間 12月6日約 18:50）稱 ElSherbini 3–2 逆轉 El Hammamy 奪冠。但 sync 時點（12月6日約 17:00 台北）決賽尚未開打，「今晚開打」在填入時正確；冠軍由晚間 sync 填入。不改。
7. **Round-1 §5 一處事實陳述更正（非產品問題）：** round-1 報告稱國王「12月4日勝攻城獅 98–79」；實為勝特攻（TSNA 12月4日）。當時賽果框為 TO-FILL，產品未寫錯；核心 build 11 與本版均正確。記於此，供後續輪次不再沿用。

## §8 範圍外待填（晚間 sync，須再做一輪全量校對）

1. **P4：** TPBL 12月6日兩場賽果（海神–夢想家 14:30、攻城獅–特攻 17:00）+ 香港壁球公開賽冠軍（女單 / 男單）。
2. **P5：** 阿信 12月6日個人演唱會現場（19:00 台北小巨蛋）+ AAA Day 2 得獎名單。
3. **P2：** 12月13日白天精修（17:00 CWA 更新）。

三處目前均為中性 pending lines（「今晚開打」「得獎待續」），措辭無一處提前寫了賽果、得獎者或現場細節。

## §9 結論

- **結論：定稿。**
- **Blocking 清單：無。**
- 門禁獨立重跑通過（除 P1 masthead 2.6 pt 系統性位移與已裁決的 freeze CJK 新增外，見 §2）；150 題逐項比對 0 不符；sync 三處填空與核心逐字一致、事實用 2026-12-06 新鮮來源逐項重驗通過；8 張卡逐張全分辨率目檢通過（含 P2/P4/P5 三個改動頁的填框檢查與 P7 標題放大復核）；§7 的 7 項觀察均為非阻擋記錄，無需修復。
- 本報告只做校對，未修改任何產品文件；§1 的三產物 SHA 在校對結束時復測，與開始時一致。
