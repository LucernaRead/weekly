結論：定稿 (FINAL)

# Proofread Round 3 (post-sync confirmation, core build 11) — 2026-w50 zh-tw-es（繁體中文 × 西班牙語）

- **版**：`2026-w50-zh-tw-es`，刊期 2026-12-07–2026-12-13，VOL.7
- **校對時間**：2026-12-06（UTC；build-11 同步後產品）
- **校對方式**：獨立全量重驗，不抄舊結論。同步核查（build-11 三框填數逐字對 core build 11）+ 填數事實逐項外部新查（非抄舊報告）+ 150 題鍵核對 + 門禁獨立重跑 + print/web 文字層與字號核對 + 8 張卡面逐張目檢。round-2 已定稿項（《雙囍》3 項、燈光秀 18:00、框高）逐項重驗未變；未變內容的逐題重推沿用 round-2 結論，並以本輪 p8 compare CLEAN + .text.md 150 鍵齊全 + 填數不進任何題面（grep 核實）佐證。
- **範圍（本輪任務界定）**：12 月 6 日晚間項（TPBL 12 月 6 日兩場、壁球冠軍、阿信 12 月 6 日現場、AAA 第二天）仍為待填行（pending lines），**不在本輪範圍內、不作缺陷**；晚間填數 + 重渲染後須另走一輪完整校對。本輪 FINAL 僅指本範圍內零問題。

## 1. 產物狀態（校對前實測，與任務給定逐字一致）

| 產物 | 字節 | SHA-256（實測） | 時間戳 |
|---|---|---|---|
| `Lucerna-VOL7-zh-tw-es.pdf`（print） | 9,473,473 | `9151a67d1ed432bc85426979cf7e7524e92f5a1bada1b512e2da00f2aab700d7` | Dec 6 10:14 UTC |
| `Lucerna-VOL7-zh-tw-es-web.pdf`（web） | 1,821,748 | `dad6f2cb9e19766f9b6c300f03acc322b468a43c252fb0c8797af707857107ef` | Dec 6 10:14 UTC |
| `2026-w50-zh-tw-es.text.md` | 55,241 | `7a42e9233601c511cdfd5c9c162f6a8e3d7e0997e1b07bd6073bcd70a75c0185` | Dec 6 10:14 UTC |

8 頁，1462.5×2025 pt；8 SVG + 8 卡面 PNG 齊全。舊串全刊 0 命中：`得了4項` / `得了 4 項` / `ganó 4` / `4 premios` / `TO-FILL` / `待補` / `首度擴大為雙日` 皆 0；`4項` 僅 2 處，皆為合法干擾項（Q29 B、Q119 C）；`3項` 5 處（P3 正文、Q29 A、配對 46 d、電影小檔、Q119 A）；`18:00` ×14；print/web 文字層計數一致。

## 2. 同步核查（core build 11 → zh-tw-es，27 處）

- **三框中文與 core build 11 逐字一致**（joined-text 比對，core `2026-w50-zh-tw-en.text.md`）：P2 天氣框 111 字、P4 賽果框 166 字、P5 現場框 192 字，三段皆完整出現在本版 .text.md。框高與 KIT 一致：P2 466、P4 896、P5 731（SVG 實測；舊高 370/396/350 已無）。
- **P2 天氣**：12/7–8 暖熱台北白天 30°C 以上；12/8 晚鋒面接近、12/9 鋒面通過、東北季風增強、北部轉涼；12/10–12 台北白天 21–23°C、早晚 17–20°C、北部東半部短暫雨；13 日降雨機率提高。標題去（待補），西語 gloss 重寫在位。
- **P4 賽果**：12/2 國王 104–99 戰神；12/4 國王 98–79 特攻；12/5 海神 143–102 雲豹（半場 84 分、全場 143 分，破聯盟紀錄）；12/5 攻城獅加時 96–92 勝戰神（隊史例行賽第 100 勝）；12/6 兩場「今晚開打」待填；壁球決賽今晚 17:30，女單艾舒比妮對艾哈瑪美、男單阿薩爾對高爾。框 896，「你呢？」框 + HBL 提醒在賽果框之下（卡面確認）。
- **P5 現場**：劉若英小巨蛋 3 小時、27 首歌，4 年 53 城 112 場巡演畫下句點；JANNABI 北流最終站唱了《淚橋》；Stray Kids 香港站 30 首歌、安可兩次、8 人全員；RubberBand 西九 3 小時、29 首歌、安可兩次，6 號唱了《夢之延續》；AAA 大賞 ATEEZ、RIIZE、ITZY，影帝金宣虎、影后高允真，告五人得獎、高允真一人拿三獎；「AAA 第二天得獎待續，阿信今晚台北小巨蛋開唱」待填。孤字修 `首度雙日` 在位。
- **待填行（範圍內、非缺陷）**：4 行在位——P4「12月6日：海神對夢想家，今晚開打」「12月6日：攻城獅對特攻，今晚開打」「壁球決賽今晚5點30分開打」、P5「AAA第二天得獎待續，阿信今晚台北小巨蛋開唱」。
- **round-2 確認項未變**：P1/P3/P6/P7/P8 SVG 與 build-10 基線逐字節相同（sync log recon 核實；本輪 freeze diff 僅 P2/P4/P5 的講解層與填數差異）；《雙囍》3 項 8 處、燈光秀 18:00/6 點皆在位。

## 3. 填數事實外部新查（本輪新做，非抄舊報告）

| 填數項 | 核實結果 | 來源 |
|---|---|---|
| CWA 一週預報（12/6 05:00 發布） | 台北 12/7 22–32、12/8 22–30、12/9 22–27、12/10 20–23、12/11 19–22、12/12 19–22；8 日鋒面接近、9 日鋒面通過及東北季風增強、10–12 日東北季風影響北部偏涼有短暫雨。版內「21–23°C / 17–20°C」與氣象署新聞稿「北部高溫 21～23 度、低溫 17～20 度」一致；「13 日降雨機率提高」取自 11/27 一個月展望（CWA 週產品僅覆蓋 13 日至 06:00，待晚間 17:00 更新細化，見 §7） | cwa.gov.tw 一週天氣預報 W11.pdf；applealmond 12/6 整理 |
| TPBL 12/2 國王 104–99 戰神 | ✓ | TSNA 12/2；sportradar |
| TPBL 12/4 國王 98–79 特攻 | ✓ | flashscore；smoance |
| TPBL 12/5 海神 143–102 雲豹，半場 84 + 全場 143 雙破聯盟紀錄 | ✓ | 緯來新聞網；TSNA；D6star |
| TPBL 12/5 攻城獅加時 96–92 戰神，隊史例行賽第 100 勝 | ✓ | TSNA（標題即「收隊史第100勝」）；D6star |
| 壁球決賽 12/6 17:30：艾舒比妮–艾哈瑪美、阿薩爾–高爾 | ✓ | PSA 官方 live blog 12/6（17:15「15 分鐘後開打」） |
| 劉若英 12/5 小巨蛋：27 首歌、3 小時、4 年 53 城 112 場 | ✓（18:30–21:30 = 3 小時；KKBOX 歌單頁標「27 首歌曲」「歷時4年 世界3大洲 53城市 112場」） | KKBOX 20261205 歌單；台北小巨蛋公告 |
| JANNABI 北流最終站唱了《淚橋》 | ✓（fancam 標題「261205 JANNABI - 淚橋 \| 2026 ASIA TOUR FINAL SWEAT & STARDUST TAIPEI」） | YouTube fancam |
| Stray Kids 香港 12/5：30 首歌、安可兩次、8 人全員 | ✓ | note.com setlist（兩份獨立歌單記錄一致） |
| RubberBand 西九 12/5：3 小時、29 首歌、安可兩次、6 號唱《夢之延續》 | ✓（mpweekly：6 號在第二次 Encore 環節重唱《夢之延續》、「歷時近三小時」；娛壹：「連兩次encore共29首歌」。Viu1 標題寫「3度Encore」——計入《夢之延續》重唱請願的一次；正文證據支持「安可兩次」，不作缺陷） | mpweekly；娛壹 Viu1 |
| AAA 第一天：大賞 ATEEZ / RIIZE / ITZY；影帝金宣虎、影后高允真；高允真三冠王；告五人 Inspiring Choice；兩天 10 萬張售罄；第二天 12/6 由張員瑛 + 池昌旭主持 | ✓（第一天 5 座大賞：Album ATEEZ、Stage RIIZE、Music Icon ITZY、Actor 金宣虎、Actress (OTT) 高允真；高允真另拿 Best Couple + Asia Celebrity = 三冠王） | beautipin AAA 得獎名單 |

- **日期星期**（`TZ=Asia/Taipei date -d`）：12/7 週一、12/8 週二、12/9 週三、12/10 週四、12/11 週五、12/12 週六、12/13 週日，皆與版內寫法一致。45 天（11/13–12/27 含首尾）、17 天（11/27–12/13）、6 天（12/7→12/13）口徑一致。

## 4. 150 題與 P8

- 編號 1–150 無缺無重；`.text.md` 答案區 joined 核對 150/150 齊全（缺 0）；`p8.py extract` 150/150；`p8.py compare` vs core **CLEAN**（missing []、extra 0、keydiff []）。
- 分布 P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38 = 150；級別 A2 44 · B1 74 · B2 32；題型與 KIT 一致。Q150 範文實測 **147 字**，與標註「147 caracteres」一致。
- 填數不進任何題面：grep 核實——新填數字（104/99、98/79、143/102、96/92、27/30/29 首歌、ATEEZ/RIIZE/ITZY、金宣虎/高允真、21–23°C）只出現在三個填數框及其西語 gloss，P1–P7 題幹/選項無一處引用；round-2 的逐題重推結論（150/150 全對）因此不受填數影響。Q51（壁球 12/6 收尾）、Q123（AAA 十萬張）為填數前已有的題，答案未變。
- 西語講解層通讀：新 gloss 三段無拼寫/語法硬錯；「Los Kings ganaron dos veces」「los Aquas batieron el récord de anotación de la liga, 143–102」「5 de dic.: Rene Liu, 27 canciones… AAA: ATEEZ, RIIZE, ITZY」皆與中文框一致。P5 gloss「final de JANNABI」為簡略寫法（指 JANNABI 最終站收尾），語境清楚，不作缺陷。
- 簡繁獨立性：SIMP_ONLY_HITS []；全版繁體原生。

## 5. 門禁重跑結果（獨立重跑，輸出在 `hidden_files/w50/scratch-zh-tw-es-round3/`）

| 門禁 | 結果 |
|---|---|
| checks.py | **PASS**：8 句金句各 2 次；SIMP_ONLY_HITS []；P4 圖點 [779.75, 1371.5]、P6 圖點 [188.0, 385.25, 977.0, 1174.25, 1371.5] 皆與預期一致，rc=0 |
| p8.py extract | **150/150**，rc=0 |
| p8.py compare | **CLEAN**，missing [] extra 0 keydiff []，rc=0 |
| freeze.py diff `--strict-cjk` | rc=1（預期內）；新增 CJK 多重集僅 西:6/班:9/牙:9/語:9/《:1/》:1；新增 Latin 534 = 西語講解層 |
| freeze adjudicate | **ADJUDICATION PASS**：新增 CJK 集合（版−核）僅 {牙，班}，皆為讀者語名「西班牙語」所含，允差後 EMPTY；《/》為重排換行碎片。無新增核心中文 |
| occlusion_audit.py | **0 flags**，self-test OK（6 類陽性對照全觸發），rc=0 |
| boxtitle_check.py | **0 DEFECT，0 OBSERVE**（53 titles，748 body lines），rc=0 |
| spill_sweep.py | **0 SPILL**，164 OBSERVE（欄間相鄰文字，工具已知噪聲），rc=0 |

註：`run.py` 本輪未重跑（重跑會重寫已凍結的 SVG；registry 由 checks.py PASS + p8 extract 150/150 + .text.md 150 鍵齊全交叉驗證）。`freeze_adjudicate.py` 不在 `tools/` 內，取自 sync-a scratch（與 round-2 同一腳本）。

## 6. 文字層與字號

- `pdftotext` print vs web：plain 50,910 B / 50,911 B（web +1 `\n`，與 core 前例同）；-layout 皆 119,564 B；**plain 與 -layout 多重集皆相同**（joined 比對）。
- 字號門禁（PyMuPDF）：print 與 web 逐頁最小字號完全相同——P1 12.00 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · P8 9.75；**0 個 span 低於 9.75pt**（SOP §1.1 下限）；8 頁，1462.5×2025 pt。

## 7. 卡面目檢（8/8，逐張看過 `cards/*.png`）

| 卡面 | 目檢結果 |
|---|---|
| P1 front | 乾淨。刊頭、頭條、側欄小表、本週大事/一詞、快測 Q1–Q10 無溢出、無重疊、無壓頁腳 |
| P2 life | 乾淨。天氣框（高 466）全文 + 西語 gloss 在框內、下有余量；其餘欄位、事實框、「你呢？」框、照片圖注均正常 |
| P3 culture | 乾淨。《雙囍》3 項 8 處相關位置在位；燈光秀 18:00–23:00 在位；無溢出 |
| P4 sport | 乾淨。賽果框（高 896）11 項 + gloss 在框內；「你呢？」框 + HBL 提醒在框之下、頁內；時間軸圖點落在 12/12、12/13 |
| P5 youth | 乾淨。現場框（高 731）5 項 + gloss 在框內；其餘正常 |
| P6 deep | 乾淨。時間軸五點位置正確（12/7、12/8、12/11、12/12、12/13）；數字一覽、三問框正常 |
| P7 lang | 乾淨。三級專欄、診所、句式、讀者園地、金句 8 條、下期預告正常 |
| P8 test | 乾淨。A–F 六區、題號連續、答案區 1–150 齊全可讀、範文完整；Q119 選項與 keys 29=A、38=3、119=A 在位 |

## 8. 承接觀察（非阻塞；沿用 round-2 §9）

以下事實 round-1 未能核實到來源、亦無反證，本輪內容未變，故沿用「觀察、不作定稿阻擋項」的裁定：去年菊展「累計約 45 萬人次入園」；「全城有超過十萬份冬日優惠」；Stray Kids 香港站座位「799–2,299 港元」；阿信「出道至今創作超過 246 首歌曲」及票價「800–4,500 元」；TPBL「開季排名到 11 月 28 日」快照；「LINE Pay Money 納入 TPASS 2.0 回饋」；「Dcard 電影板上，金馬 63 得獎名單是熱門話題」。另：P7 讀者園地「延期披露」無誤，下期（VOL.8）須兌現真實來信與最佳作文（SOP §10）。12 月 13 日白天天氣待晚間 CWA 17:00 更新細化（見 §3）。

## 9. 範圍說明

- 本輪只校對，未改源碼、未重渲染、未 commit、未 push、未跑 lint、未碰 ledger/run-log/stash/推循環。
- 工作目錄：`hidden_files/w50/scratch-zh-tw-es-round3/`（gates.log、gates2.log、p8-extract.json、p8-compare.json、freeze-diff-core.json、freeze-adjudicate.log、occlusion.json、boxtitle/、spill/、print/web-plain.txt、print/web-layout.txt、joined-text、joined_check.py、本報告）。
- **問題數：0。** 晚間填數後須另走一輪完整校對。
