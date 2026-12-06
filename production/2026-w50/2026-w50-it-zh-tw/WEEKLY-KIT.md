# WEEKLY-KIT — La Lucerna VOL.7 · IT 擴散 C 組 · 讀者繁體中文 · 2026-W50

Edition：`2026-w50-it-zh-tw`（目標語 it，讀者母語 zh-tw）。
刊期：2026-12-07–2026-12-13。VOL.7。
核心：`production/2026-w50/core-it/`（fix9+fix10 build 16，2026-12-05
落地：fix9 五句正文新句 + fix10 Q18 題幹 `(andare)`；核心 SVG 與 PDF 均已重渲，
本輪實測 print/web 皆印 6ª ×1、18.20 ×3、7ª/17.30 皆 0）。
核心指紋（build 16 實測）：
print `La-Lucerna-VOL7.pdf` 12,066,379 B，sha256
`0b566ad7d79ce468e81597f625bd155950bc10dddaafdf5cd9406666d8e4cfd1`；
web `La-Lucerna-VOL7-web.pdf` 1,067,157 B，sha256
`719354c1ad005ba953ad40637ebacd26b686498f67f8beb1fb918b44d547a41c`；
text `2026-w50-it.text.md`（核心目錄內同名文件）44,032 B，sha256
`90914e8432e379ddd32433da255cea74787aeeebf5c0c1f700464c9706f6b622`。
（補記 2026-12-05 19:30Z：頭行原為 fix8 build 14 + fix8 指紋 print
`b9bfeab4…` 12,066,158 B、web `ec381be1…` 1,066,915 B、text `28116515…`
43,671 B；已按 SYNC-VERIFY-2026-12-05.md §4 與核心 build 16 實測更新。）
意大利語正文、數字、事實與答案鍵全部凍結自核心——只把講解層按繁體中文
原生重寫（簡體中文版各自原生，絕不互譯；本版與 it-zh-cn 版無任何互譯
關係；與 it-ja / it-ko 版亦無互譯關係）。

製作：`hidden_files/w50/scratch-it-fanout-C/`（transform_it_c.py +
tables_zh_tw.py + furniture_it_c.py + export_it_c.py + adjudicate_it_c.py，
W50 IT 擴散機具）。P4 窄盒修表已在首輪前一併入 `tables_zh_tw.py`
（與 it-zh-cn 同修：U+3000 版 `LA CLASSIFICA　DOPO 13 GIORNATE`
去譯注、只留意大利語；空格版 `LA CLASSIFICA DOPO 13 GIORNATE`
P6 通欄 26pt 保留譯注「13輪後積分榜」），本版首輪即含修復，無需重做。
注意：it-zh-cn / it-zh-tw 目錄內的 render.py 是核心 render.py 的逐字節
副本（BASE 指向 core-it），絕不能運行；各版渲染前一律用
render_it_template.py 重新生成 print-only render.py。

## 交付物

- Print PDF：`La-Lucerna-VOL7-it-zh-tw.pdf`，13,395,648 B，8 頁，sha256
  `d761cd5c7c15ad0c69a168f8549c0f8b58a04fc752ad4c17f34185bdfaa3ec0c`
  （2026-12-05 15:06Z fix9+fix10 同步重渲；04:21 舊版已取代）。
- Web PDF：`La-Lucerna-VOL7-it-zh-tw-web.pdf`，1,467,300 B，8 頁，sha256
  `45f02fa994e85fbba720477b7e98112832d725b56ae1668ba5bd43a8331c5a47`
  （同上重渲）。
- Text：`2026-w50-it-zh-tw.text.md`，44,488 B，1329 行，sha256
  `5e29134cf3ceb2bbcd160d53bd2c1c5798f3c16dc868855d04a95724e6010a1a`
  （同上重導；6ª ×1、7ª 0、18.20 ×3、17.30 0；fix9 五句 + fix10 Q18
  `(andare)` 在位；Q15「sospese in 14」+「15. 14」）
  （含 Answers 附錄 1–150 與 7 幅圖片說明 + 出處；登記表頁分布
  {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，與核心一致）。
- Cards：`cards/` P1–P8 PNG 1950×2700，共 7,375,014 B。
  （補記 2026-12-05 19:30Z：原 7,321,273 B；盤上 8 張 PNG 實測合計
  7,375,014 B，差 53,741 B，按 SYNC-VERIFY-2026-12-05.md §4 更正。）
- ABSTRACT.txt：繁體中文單行，無 ASCII 雙引號。
- 練習 150 題：A2 47 / B1 70 / B2 33；model words 91。
- TO-FILL 7 處原樣保留（見下文“TO-FILL 7 處”一節）。

## 製作經過（前 4 輪取鎖超時 → 第 5 輪一次取鎖渲染成功）

- 前 4 輪（render-zh-tw3/4/6/7.log）均取鎖 240 次約 20 分鐘超時停手，
  期間鎖先後為 fr-ja-sync、fr-ko-sync、ru-fanout-B、fr-nl-sync、
  fr-ru-sync、de-sync-A/B、ja-fanout-B-es、fr-zh-cn-sync、fr-de-fix1、
  de-sync-B-nl、en-de-fix1、de-sync-B-ru、de-sync-C zh-tw、it-fanout-A，
  均未刪鎖、未搶鎖。8 張 SVG 與重跑前快照逐字節相同，無需重跑 run.py。
- 第 5 輪（render-zh-tw9.log）：鎖空閒，noclobber 一次取到
  `it-zh-tw-2026-12-02T04:08:01Z`；渲染前內存門 available 511MB
  （≥500MB 通過；04:08 前一度 332–435MB，輪詢期間回升，未開渲染）；
  render.py rc=0（8 卡 + print PDF）→ webpdf.py rc=0（44,800 text bytes，
  04:08 舊渲染值；現盤 render4 文字層為 45,185 B，見門禁節）；
  釋放前精確比對 owner 等於本輪 token 後刪鎖（render_lock.sh 的前綴
  匹配與本輪 token 格式不兼容，未用它釋放）。渲染期間鎖隨即由
  ko-fanout-A-en（04:09:13Z）接手，屬他輪正常取鎖，未干預。
- render_zh-tw7.sh 不含 .text.md 導出與門禁：渲染成功後另跑
  export_it_c.py zh-tw（export-zh-tw.log，150 題）與
  run_gates_it_c.py zh-tw（gates-zh-tw.log / gates-zh-tw.json）。

## 同步（it-sync-C，2026-12-05 04:07–04:2xZ，詳見 SYNC-LOG.md）

- 原因：核心 fix8 改 P6 排名 7ª→6ª（最終裁定 01:50）與 P2 Gubbio
  17.30→18.20；本版舊渲染（12-02）仍印 7ª，須重渲。源碼核驗：
  `content56.py:184` 為 6ª，`content12.py` 18.20 ×3、17.30 ×0。
- 取鎖：5 秒緊輪詢 155 輪約 13 分鐘（鎖先為 it-en-fix1，後 it-sync-A，
  均未刪/改他人 owner.txt）；04:20:17Z noclobber 取到
  `it-sync-C-zh-tw 2026-12-05T04:07:15Z pid=13164`；渲染前內存
  available 1186MB。渲染 + 門禁後驗 token 一致才釋放。
- 渲染：run.py rc=0（TOTAL 150）→ render.py rc=0 → webpdf.py rc=0 →
  export_it_c.py rc=0；無 FLOW 警告。僅 p6 SVG 改變
  （`fb5df349e5ae…`，餘 7 張逐字節相同）；P4「il girone」未動（fix9 項）。
- 門禁全綠（`gates-zh-tw.json` / `pdf-gates-zh-tw.json` 在
  `hidden_files/w50/scratch-it-sync-C/`）：freeze baseline **8/8**
  （round1 的 7/8 已解決）、freeze diff 修串 0、adjudication PASS、
  p8 CLEAN（keydiff=[150]）、occlusion 0、boxtitle 0 DEFECT、
  spill 0 SPILL、sweep 0 flags、print/web 文字層逐頁相同各 44,800 B
  （04:21 舊值；現盤 render4 為 45,185 B，見下文門禁節）、
  P8 最小字號 9.75pt。
- 未 commit、未 push、未動 it-ko 與核心。**修完 ≠ 定稿**，定稿待 round2。

## 同步（it-sync-C fix9+fix10，2026-12-05 15:02–15:07Z，render4）

- 原因：核心 fix9+fix10（presepe 新句、Q18 `(andare)`、due pareggi、
  rimonta、girone、copertura）；it-ko / it-zh-cn 已於 10:55/10:56 重渲，
  本版前三任等鎖 40 分鐘均超時，產物仍為 04:21 舊版。
- 取鎖：5 秒緊輪詢 134 輪約 10.7 分鐘（鎖主依次 zh-tw-sync-a →
  ko-sync-b-ko-it → 空閒）；15:02:32Z noclobber 取到
  `it-sync-C-fix9fix10 2026-12-05T14:51:11Z pid=40530`；渲染前內存
  available 1777MB。渲染 + 門禁後驗 token 一致才釋放。
- 渲染：run.py rc=0（TOTAL 150）→ render.py rc=0 → webpdf.py rc=0 →
  export rc=0；無 FLOW 警告。legacy 驗證：p6 6ª ×1、SVG 無 7ª、
  p2 18.20 ×3、17.30 ×0；verify_fix9fix10.py rc=0。
- 門禁全綠（`gates-zh-tw.json` / `pdf-gates-zh-tw.json` 在
  `hidden_files/w50/scratch-it-sync-c-render4/`）：freeze baseline **8/8**、
  freeze diff 核心修串增減均 0（核心已為 fix9+fix10 build 16）、adjudication
  PASS、p8 CLEAN（keydiff=[150]）、occlusion 0、boxtitle 0 DEFECT、
  spill 0 SPILL、sweep 0 flags、print/web 文字層逐頁相同各 45,185 B、
  P8 最小字號 9.75pt；.text.md 答案 distinct 150、missing=[]、
  簡體獨用字 0 命中；8 卡目檢無溢出/重疊/截斷。
  （補記 2026-12-05 19:30Z：原「核心已為 fix8 build 14」為錯誤；render4
  對照核心為 build 16，見 SYNC-VERIFY-2026-12-05.md §4。）
- SVG 變化（僅 p2/p4/p6 因 fix9/10 改動，餘 5 張與 04:21 版逐字節相同）：
  p1 `6e6a4502…`、p2 `5c3398b8…`、p3 `4a1fd1b6…`、p4 `cd4ff065…`、
  p5 `992149d1…`、p6 `9e740c2b…`、p7 `13b241ec…`、p8 `0264a3cb…`
  （全值見 gates-zh-tw.json `svg_sha256`）。
- 未 commit、未 push。P4「il girone」已由 fix9 補入 P4 正文並同步在位
  （源碼 `content34.py:127`、SVG p4、`.text.md` 第 411 行、雙 PDF 文字層
  全數在位，見 SYNC-VERIFY-2026-12-05.md §2–§3）；round1 遺留 ① freeze
  7/8（現 baseline 8/8）② 均已關閉。定稿狀態見附註。
  （補記 2026-12-05 19:30Z：原「P4『il girone』仍待核心 fix9，round2
  須複核」與已落地事實直接矛盾，按核查報告 §4 更正。）

## 門禁結果（全部獨立重跑，最終輪）

- `freeze.py baseline`（核心自複現）：**8/8 SVG byte-identical**
  （2026-12-05 同步重渲後重跑，`freeze-baseline-zh-tw.log`；核心 SVG
  未動。round1 的 7/8（核心 P2 17.30 陳舊）已由 fix8 + 本次重渲解決）。
- `freeze.py diff` 核心 vs 本版（gates-zh-tw.json；freeze-diff-zh-tw.json）：
  新增 CJK 2458 字（繁體中文講解層合法引用）、新增 Latin 串 243，
  全部為講解層；核心修串（17.30/7ª/18.20/6ª）增減均 0。
  刪除串同為意大利語講解層（核心講解為意大利語）。
- 凍結裁決 `adjudicate_it_c.py`：**PASS**（adjudicate-zh-tw.log）。
  Layer A 源字面差分 0 未解釋；Layer B 渲染串 0 未解釋。
- `p8.py compare` vs 核心：**CLEAN**，150/150 noted，missing=[]，
  extra=[]，keydiff=[150]（Q150 註解改向，信息性）。
- `occlusion_audit.py`：自檢 OK（6 類 planted 全觸發，乾淨對照靜默）；
  **0 flags**，核心 0 flags，NEW vs core 0（occlusion-zh-tw.json
  為修復後重跑結果）。
- `boxtitle_check.py`：**0 DEFECT**，24 titles，229 body lines
  （boxtitle-zh-tw/，修復後重跑）。
- `spill_sweep.py`：**0 SPILL**，29 boxes，85 candidates，85 OBSERVE
  （spill-zh-tw/）。
- `sweep_it_C.py`（右緣溢出）：**0 flags**（sweep-zh-tw.log）。
- Print/Web 文字層：各 8 頁，各 **45,185 B，逐字節相同**（pdftotext）。
  （補記 2026-12-05 19:30Z：原 44,800 B 為 04:21 舊值；本次 pdftotext
  實測 print/web 各 45,185 B 逐字節相同，見 SYNC-VERIFY-2026-12-05.md
  §1/§5。上文「製作經過」與「同步（it-sync-C）」兩節內的 44,800 B 為
  04:08/04:21 歷史記錄，已標舊值。）
- P8 最小字號：print 與 web 均為 **9.75pt**（PyMuPDF 實測，恰為下限，
  與核心同）。
- `.text.md` 答案：distinct 150，missing=[]，extra=[]。
- 8 卡目檢：P1–P8 逐張看過——masthead、中文副標、欄頭譯文、練習區、
  圖表、答案附錄均無溢出/重疊/截斷；P4 classifica 窄盒標題已去譯注、
  盒內無溢出，P6 全寬標題保留譯注；P8 答案 113–150 與 RISPOSTE
  附錄完整。P2 欄末 “E a scuola? Lunedì 7 dicembre le”一行懸句與
  核心卡片逐字相同，屬核心版式原樣攜帶，非本版缺陷（已對核心 P2
  卡片核對）。全版繁體中文（義大利語週報、講解繁體中文），text.md
  抽查簡體獨用字（为/说/国/学/义/发/对/让/头/读）均為 0 命中，
  無簡體字形殘留。
- SVG sha256（gates-zh-tw.json，2026-12-05 fix9+fix10 重渲 render4 現值；
  僅 p2/p4/p6 因 fix9/10 改動，餘 5 張與 04:21 版逐字節相同）：
  p1 `6e6a4502…`、p2 `5c3398b8…`、p3 `4a1fd1b6…`、p4 `cd4ff065…`、
  p5 `992149d1…`、p6 `9e740c2b…`、p7 `13b241ec…`、p8 `0264a3cb…`
  （全值見 gates-zh-tw.json `svg_sha256`；盤上 8 張 SVG 實測哈希一致）。
  （補記 2026-12-05 19:30Z：原表為 04:21 舊值 p2 `45120d18…`、p4
  `5c205490…`、p6 `fb5df349…`；已按 SYNC-VERIFY-2026-12-05.md §1/§4
  換為 render4 現值。）

## TO-FILL 7 處（核心 KIT §7，填數前原樣保留）

源碼級計數與核心完全相同（披露句為凍結意大利語正文，一字未動），
共 5 項、7 處印刷標記：

1. Euro 2028 抽籤分組（P1 `IL GIRONE (TO-FILL)` 欄頭 + 段落）——
   抽籤 12 月 6 日週日 18:00，貝爾法斯特。
2. Serie A 第 13 輪週一 30 日場次（P4 段落 + classifica 盒註）——
   Lecce–Atalanta 18:30、Cagliari–Milan 20:45。
3. Coppa Italia 16 強結果（P4 段落）——Inter–Genoa（12 月 1 日）、
   Como–Cremonese（12 月 2 日）、Juventus–Sassuolo（12 月 3 日）。
4. Torino Film Festival 獲獎者（P3 段落）——閉幕 12 月 2 日，三項競賽。
5. Sarà Sanremo 優勝者 + 23 Big（P5 段落）——12 月 11 日週五晚 Rai 1。
（註：P7 讀者來信欄為編輯部示例，已按核心披露句譯出中文說明；
核心 KIT §5 第 5 項：無真實來信到達，絕不虛構。）

## 圖片授權（assets/CREDITS.md，核心同文件）

7 幅入版圖片全部明確公版，圖說出處印在圖下：

- stadio.jpg（P1）：羅馬 Stadio Rondinella 老球場，PUBLIC DOMAIN。
- mercatino.jpg（P2）：Carl Wenzel Zajicek《Am Hof 聖誕市場》1908，
  PUBLIC DOMAIN。
- verdi.jpg（P3，VOL.7 新圖）：Ferdinand Mulnier 繪 Giuseppe Verdi，
  約 1870，PUBLIC DOMAIN。
- nazionale1938.jpg（P4）：1938 年世界盃意大利國家隊老照片，
  PUBLIC DOMAIN。
- mina1960.jpg（P5）：Mina 在 1960 年 Sanremo 音樂節，PUBLIC DOMAIN。
- manzoni.jpg（P7）：Francesco Hayez 繪 Alessandro Manzoni 肖像，
  PUBLIC DOMAIN。
- lettera.jpg（P8）：Johannes Vermeer《寫信的女人與女僕》，
  PUBLIC DOMAIN。
- P6 圖表為程序繪製（第 13 輪後官方積分，10 場已賽 8 場；數據來源
  印在頁上）。未入版：ariosto/bruegel/castagne/chaplin/dante/
  lettrice/salute/tartufo/tennis/torrazzo.jpg 僅存於 `assets/`。

## 附註

- 定稿狀態：2026-12-05 同步重渲後門禁全綠（見上文「同步」一節）；
  15:43 round1（對 render4 的新一輪）稱定稿，但協調員已定奪不直接採信，
  須 round3 獨立全量重校複核。**round3 在跑，定稿待 round3 獨立全量重校
  結論。**本輪未跑 insert.py，未 commit，未 push，未發 Discord。
  （補記 2026-12-05 19:30Z：原「本版未定稿……P4『il girone』仍待核心
  fix9，round2 須複核」已按核查報告 §4/§6 與任務書更新——girone 已由
  fix9 解決；15:43 round1 存在且稱定稿，但結論待 round3 複核，故不預寫
  定稿、亦不寫「未定稿」抹掉該輪。）
