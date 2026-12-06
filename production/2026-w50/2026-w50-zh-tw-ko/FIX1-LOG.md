# FIX1-LOG — 2026-w50 zh-tw-ko（proofread round1 兩項 blocker 修復）

- **版別**：2026-w50 zh-tw-ko（繁體中文正文 × 韓語講解），VOL.7
- **修復日期**：2026-12-05（UTC）。修復依據：`proofread-round1.md`（未定稿，F1 + F2）
- **範圍**：只修本版源碼（`content7.py`、`content56.py`、`content8.py`）+ 全量重渲染 + 門禁復核。不寫校對報告（round2 另派）、不 commit、不 push、不跑 `lint --write`。未改 core、未改其他版。
- **工作目錄**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-tw-ko-fix1/`（渲染日誌 `render-ko-fix1.log`、門禁日誌 `gates-ko-fix1.log`、門禁 JSON 於 `gates/`）

## F1 — Q101、Q103 答案詞（燈飾、熱紅酒）在 P1–P7 中文正文 0 次

### 調查

- core-zh-tw build 10 的 P7（`core-zh-tw/content7.py:18–20`）A2 三行列出中文詞：`聖誕、市集、燈飾、熱紅酒`（說明句：`燈飾就是聖誕燈，熱紅酒就是加熱的紅酒`）。
- ja 姊妹版 P7（`2026-w50-zh-tw-ja/content7.py:18–20`）同樣列出四個中文詞：`聖誕、市集、燈飾、熱紅酒`（P7 燈飾 3 次／熱紅酒 2 次）。
- ko fanout 時 A2 三行被換成純韓語形（`성탄, 마켓, 조명, 핫 와인`），中文形全丟。其中聖誕／市集在 P1–P6 中文正文另有出處（P1 刊頭、P1/P5/P6 德國市集段落），唯獨燈飾／熱紅酒在本期中文裡再無出處——因此只有這兩詞推不出來。P7 診所（易錯診所）三條與此無關，未動。
- 鍵本身無錯：Q101 鍵 燈飾、Q103 鍵 熱紅酒正確；Q101 韓語註 `크리스마스랜드의 크리스마스 조명`、Q103 韓語註 `추워지면 핫 와인…` 與生詞 gloss 一致。按任務要求修生詞欄、不改鍵。

### 改動（`content7.py:18–20`，A2 生詞欄三行，寫法照 ja 姊妹版：韓語句 + 中文詞形括注）

| 行 | 改前 | 改後 |
|---|---|---|
| 18 intro para | `…배우자. 성탄, 마켓, 조명, 핫 와인.` | `…배우자. 성탄(聖誕), 마켓(市集), 조명(燈飾), 핫 와인(熱紅酒).` |
| 19 expl | `크리스마스 단어 4개: 성탄, 마켓, 조명, 핫 와인.` | `크리스마스 단어 4개: 성탄(聖誕), 마켓(市集), 조명(燈飾), 핫 와인(熱紅酒).` |
| 20 說明 para | `성탄은… 마켓은… 조명은 크리스마스 조명이다. 핫 와인은 데운 적포도주…` | `성탄(聖誕)은… 마켓(市集)은… 조명(燈飾)은 크리스마스 조명이다. 핫 와인(熱紅酒)은 데운 적포도주…` |

- `조명(燈飾)` 明確把 조명 配對到燈飾（與 P3 燈光秀的燈光區分開；core 寫法 `燈飾就是聖誕燈`，ko gloss `크리스마스 조명` 同義）。`핫 와인(熱紅酒)` 配對到熱紅酒（core `加熱的紅酒`，ko `데운 적포도주` 同義）。
- Q101、Q103 題幹、鍵、鍵註未動。

### 修後驗證（重推導）

- P7 SVG 燈飾 3 處（intro 行、expl 行、說明行）、熱紅酒 3 處；P1–P7 合計同數（其餘各頁 0 次，符合預期——兩詞只在 P7 生詞欄出現）。
- Q101「耶誕城的___很漂亮」：生詞欄已教 燈飾 = 크리스마스 조명，鍵註 `크리스마스랜드의 크리스마스 조명은 매우 아름답다` 可推出 燈飾。✓
- Q103「德國市集有熱___」：生詞欄已教 熱紅酒 = 핫 와인（데운 적포도주），鍵註 `추워지면 핫 와인을 마시면 몸이 따뜻해진다` 可推出 熱紅酒。✓
- 附註：expl 行（18pt 灰字）換行時 `燈飾` 被切在兩行行尾／行首（`燈` 在第一行尾、`飾` 在第二行首）——渲染器按寬度斷行、CJK 逐字切分的常態（同頁他處亦有，如 `集` 單字成行），肉眼可讀，不是缺字；grep 計數因此在 SVG 上讀到燈飾 2 次（完整形 2 處 + 切分 1 處），以節點傾印核實三處皆在。
- 版式影響：P7-a2 flow 由 y=1318 增至 y=1378（+60，bottom 1560 內）；P7 圖片底由 1571.47 增至 1631.01，仍在金句區起點 1792.92 之上；B1/B2/col3 不變。卡面目檢 P7 乾淨（見下）。

## F2 — 韓語層把新台幣票價寫成 원（韓元），共 6 處（8 個 원 字符）

### 改動（원 → NT$，金額數字不變；寫法照題目本身與 ja 姊妹版鍵註保留的 NT$）

| 位置 | 檔案：行 | 改前 | 改後 |
|---|---|---|---|
| P5 Stray Kids gloss | `content56.py:21` | `티켓은 2,880원부터 6,880원까지` | `티켓은 NT$2,880부터 NT$6,880까지` |
| P5 阿信 gloss | `content56.py:28` | `티켓은 800원부터 4,500원까지` | `티켓은 NT$800부터 NT$4,500까지` |
| P8 鍵註 Q68 | `content56.py:40`（note） | `JANNABI 티켓 최저가는 1,980원이다.` | `JANNABI 티켓 최저가는 NT$1,980이다.` |
| P8 鍵註 Q70 | `content56.py:44`（note） | `아신 티켓 최고가는 4,500원이다.` | `아신 티켓 최고가는 NT$4,500이다.` |
| P8 鍵註 Q98 | `content56.py:194`（note） | `Stray Kids 티켓은 2,880원부터.` | `Stray Kids 티켓은 NT$2,880부터.` |
| P8 鍵註 Q127 | `content8.py:47`（note） | `Stray Kids 타이베이 공연 티켓 최고가는 6,880원이다.` | `Stray Kids 타이베이 공연 티켓 최고가는 NT$6,880이다.` |

### 殘留 원 核查（逐一確認，不批量替換）

- 改後源碼 grep：數字+원 0 處；`content*.py` 剩餘 원 全部合法：`화보공원`（圓山花博公園）、`관디 공원`（士林官邸公園）、`원정 경기`（客場比賽）、`응원`（應援）。
- 重渲染後 `.text.md` 的 원 共 10 次：`화보공원에` 4、`화보공원에서` 2、`공원에서` 2、`응원하나` 1、`원정` 1——全部合法，無幣別 원。
- 三層核實：SVG（`grep '[0-9]원' svg/*.svg` 無）、print PDF 文字層（`pdftotext` 數字+원 0 次）、`.text.md`（上）。print/web 文字層 NT$ 金額：NT$800×3、NT$1,980×3、NT$2,000×1、NT$2,880×3、NT$3,000×1、NT$4,000×1、NT$4,500×3、NT$4,980×1、NT$6,880×3、NT$7,880×1（與題目選項一致）。
- 港元未動：HK$ 價只在中文層與題目選項（Q78），韓語 gloss 不提 HK$，與 round1 報告一致。

## 重渲染

- **鎖**：`hidden_files/w50/render.lock.d/`。等鎖前先清掉一個陳舊空鎖目錄：前一 holder（fanout-e pt，token `zh-tw-fanout-e-pt-20261205T224506Z-pid-60029`）22:51:13Z 已在自己日誌寫 `render pt OK / lock released` 且 pid 已死，但空目錄殘留，致使 `mkdir` 取鎖自 22:51 起全部失敗（ja-de fix3 waiter 空轉 30+ 分鐘）；核實 owner.txt 已空 13 分鐘、無渲染進程後 `rmdir` 該空目錄，ja-de waiter 隨即恢復輪轉。等鎖期間本版與 ja-de 兩 waiter 按既定協議（取鎖後 `free -m` 的 free 列 ≥500MB 才啟動 driver，不足則釋放重等）輪流取放；本版 23:36:21Z 取鎖（free=559MB），23:38:11Z 釋放（token 驗證）。
- **Driver**（KIT 既定流程，venv python）：`run.py` rc=0（TOTAL 150，HEAD/FLOW/BOXTITLE 0）→ `checks.py` rc=0（CHECKS PASS）→ `render.py` rc=0（8 cards）→ `tools/webpdf.py svg Lucerna-VOL7-zh-tw-ko-web.pdf` rc=0 → `export_zhtw_textmd.py` rc=0。渲染時間 23:36:46Z–23:37:34Z。
- **三產物（新，與 round-3 舊版全部不同）**：

| 產物 | 字節 | SHA-256（新） | 舊 SHA-256（round 3） |
|---|---|---|---|
| print `Lucerna-VOL7-zh-tw-ko.pdf` | 10,556,691 | `0398ad526f47d0ed66fa9f7a9171f39537818684e409abaa98686f0d863f4840` | `017301f48fc12465512ef5f950a9d3f4436893da34d2b1098523723d8c4426f3` |
| web `Lucerna-VOL7-zh-tw-ko-web.pdf` | 1,991,901 | `92dece0af5c974e33cf70d7cdec58bdcba63d345465f8c8d603cd599f2439f5e` | `bccfad27ab5c01e0edf662bf2a2c5d04bd9a57cd1f4c1671b14d232f70dff6e3` |
| `2026-w50-zh-tw-ko.text.md` | 60,434 | `cf6dcf79da7f08c3f5d9fe763b3dca9bf2fd31f15e14db06873de315498b0a93` | `2ef6c1e8d8a9a91beb596db9b001266a20b793e6c1332923b3e803bb4b09cf67` |

- **SVG 變化**：僅 p5-youth、p7-lang、p8-test 三個 SHA 變了（p5 `e73d10596db6314c2f9f1ee86070e2f4b5ee85eed66d775398830300e7a73095`、p7 `3a87eff5b7a565a07382e8450795ff98261483eddaec12de892a074850415a45`、p8 `88e543831c215f6e39a4c0a7b791b56bcc94fd799315f73f4178ab8cbb2c8c18`）；p1/p2/p3/p4/p6 與 round 3 逐字節相同。

## 門禁復核（獨立重跑，`gates_fix1.py`，round1 同款，`gates-ko-fix1.log`）

| 門禁 | 結果 |
|---|---|
| `run.py` registry | PASS — TOTAL 150，HEAD 0 / FLOW 0 / BOXTITLE 0 |
| `checks.py` | PASS — CHECKS PASS |
| p8 extract | PASS — 150/150 |
| p8 compare vs core | PASS — CLEAN，keydiff=[] |
| p8 單選鍵分布 | PASS — A 28 / B 26 / C 25，與 core 一致 |
| freeze baseline | PASS — 8/8 byte-identical；core SVG 未被改動 |
| freeze diff `--strict-cjk` | RECORDED — 新增 CJK 5,362（round1 5,370，−8 = 恰好 8 個幣別 원 字符被 NT$ 取代；新增漢字仍 0，新增的中文詞全在 core 已有）；新增 Latin 60（round1 52，+8 = 恰好 8 個新增 `NT$<金額>` token：NT$2,880×2、NT$6,880×2、NT$800×1、NT$4,500×2、NT$1,980×1；其餘 unexpected Latin 串與 round1 逐字相同）——裁決：通過，+8 皆為本次 F2  intended 的幣別碼，與 core 題目選項所用 NT$ 同一寫法 |
| print/web 文字層 | PASS — 8/8 頁，posdiff=0、msdiff=0；P7 token 264→266（+2，新增中文詞）；其餘各頁 token 數與 round1 相同 |
| `pdftotext` | print 52,836 B / web 52,837 B（web +1 尾換行，與 core 前例一致） |
| P8 字號 | PASS — 答案區最小 9.75pt、中位 9.75pt、1,059 spans；每頁最小值皆 ≥9.75pt（print/web 皆然） |
| P8 程度標籤 | PASS — core = 本版：A2 8 / B1 20 / B2 10 |
| §1.1 SVG 審計 | PASS — 非調色板 0、無金色、描邊矩形 0、VOL.7 = 10 = core、紙色 #fbfaf6 在、頁腳中圓點 0 |
| spill_sweep | PASS — 0 SPILL |
| occlusion_audit | PASS — core 0 flags；NEW vs core 0 |
| boxtitle_check | PASS — 0 DEFECT、0 OBSERVE |
| TO-FILL | PASS — 3 處（= core） |

OVERALL: ALL PASS（`gates_fix1.py` rc=0，`gates/gates-zh-tw-ko.json` 17/17 true）。

## 卡面目檢（改動的三頁，1950×2700）

- **P5**：兩處 gloss 現為 `티켓은 NT$2,880부터 NT$6,880까지`、`티켓은 NT$800부터 NT$4,500까지`，在框內、無溢出；中文層未動。
- **P7**：A2 生詞欄三行皆見中文詞（intro 行、灰字 expl 行、說明行）；Q101/Q103 題幹在欄內；圖片、金句、預告、頁腳皆乾淨，無溢出。
- **P8**：鍵註 Q68 `NT$1,980`、Q70 `NT$4,500`、Q98 `NT$2,880`、Q127 `NT$6,880` 皆在鍵區內；Q101 燈飾、Q103 熱紅酒鍵註無變；其餘題目與寫作條不變。

## 未動事項

- 未寫校對報告、未 commit、未 push、未跑 `lint --write`。定稿須另派 round2 整輪全量校對（SOP §8）。
- O1（Stray Kids 售罄時效性）、O2（燈光秀 19:00 次級來源）為 round1 觀察項，非 blocker，未動。
- TO-FILL 三框（P2 天氣、P4 賽果、P5 現場與得獎）按設計留空，未動。
