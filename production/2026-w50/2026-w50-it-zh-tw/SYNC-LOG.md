# SYNC-LOG — W50 it-zh-tw 同步（core-it fix8 → 6ª / 18.20）

- **版**：`2026-w50-it-zh-tw`（目標語 it，讀者母語 zh-tw）
- **任務**：it-sync-C 接續員，只做 it-zh-tw；it-ko 絕不碰（另員處理）。
- **日期**：2026-12-05（UTC 04:07–04:2x；台北 12:07–12:2x）
- **Scratch**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-sync-C/`
- **版目錄**：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-it-zh-tw/`

## 前任 scratch 說明

`scratch-it-sync-C7a/` 是前任 it-sync-C 員的目錄（nl/pt/ru 驅動日誌與
`render_one_C7a.sh` / `run_gates_C7a.py` / `run_pdf_gates_C7a.py` /
`sweep_it_C7a.py`）。與 it-zh-tw 無關的內容已忽略；本輪只複用其腳本
（路徑改指本 scratch，`sweep_it_C7a.py` → `sweep_it_C.py`），未動其文件。
任務書稱鎖在 `tools/render.lock.d`，實測該路徑不存在；實際鎖目錄為
`hidden_files/w50/render.lock.d`（C7a 腳本同），本輪用實際目錄。

## 同步前核驗（未取鎖前完成）

- 源码 `content56.py:184` 為 `6ª`（`Nel ranking stagionale l'Italia è 6ª
  con 9,214 punti.`）；`content12.py` 18.20 ×3、17.30 ×0。
- 核心 `core-it/svg/` 已是 fix8 build 14：p2 18.20 ×3、p6 `è 6ª con 9,214`。
- 盤上舊三產物（2026-12-02 04:09 渲染）實測：print/web PDF 均印
  `è 7ª con 9,214`（7ª ×1、6ª ×2 皆為「La 6ª giornata」）、18.20 ×3、
  17.30 ×0——**成品印 7ª 是舊渲染，須重渲**。舊 SHA：
  print `d9f9e832…cf80` 13,395,425 B；web `2f522080…be77d` 1,467,075 B；
  text `1739297b…691a` 44,127 B。
- P4 Nota「il girone」不動（fix9 項）：源碼 `content34.py:128`  gloss 行
  原樣保留，本輪零源碼修改。

## 取鎖

- 04:07:15Z 起 5 秒緊輪詢（`wait-lock-C.sh`，20 分鐘 cap，絕不刪/改他人
  owner.txt，無 stale takeover）：鎖先為 `it-en-fix1-2026-12-05T01:59:14Z`
 （已持約 2 小時，期間無渲染進程），04:07:50Z 轉 `it-sync-A-…`，04:20:12Z
  空閒；第 155 輪 noclobber 取到，token
  `it-sync-C-zh-tw 2026-12-05T04:07:15Z pid=13164`，讀回驗證一致。
- 渲染前 `free -m` available 1186–1188MB（≥500MB 門通過）。
- 渲染 + 全部門禁完成後驗 token 精確比對一致才刪 `owner.txt` 釋放；
  鎖目錄留空未刪。釋放時鎖無他人接手（目錄為空）。

## 渲染（`render_one_C.sh zh-tw`，04:20:22–04:21:22Z，rc=0）

- run.py rc=0，TOTAL 150（A2 47 / B1 70 / B2 33；頁分布
  {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}；model words 91）。
- render.py rc=0（8 卡 + print PDF）；webpdf.py rc=0；
  export_it_c.py zh-tw rc=0（150 題，663 recorded strings）。
- 無 FLOW OVERFLOW / TOO WIDE 警告。
- 驗證（SVG + .text.md + 雙 PDF 交叉核對，base64 剝離後複核）：
  p6 `è 6ª con 9,214` ×1、SVG 全體 7ª 0 處、p2 18.20 ×3、17.30 0 處；
  .text.md 6ª ×1、7ª 0、18.20 ×3、17.30 0。

## 新三產物（2026-12-05 04:20–04:21Z 渲染）

| 產物 | 大小 | SHA-256 |
|------|------|---------|
| Print PDF `La-Lucerna-VOL7-it-zh-tw.pdf` | 13,395,426 B | `a4c733a67ae06254f54ce78ff64920d7c1b8496bdb7a46f2fa322180e8ba8cab` |
| Web PDF `La-Lucerna-VOL7-it-zh-tw-web.pdf` | 1,467,086 B | `1aa76ec2608217fa39fc333bcbb8602394c56e0a92183ca8b771c99f1a63100e` |
| Text `2026-w50-it-zh-tw.text.md` | 44,127 B，1329 行 | `808801bb1ef9eb31a58a3f10a78425f5cc0bea494830e980602c415649e3412c` |

- SVG 變化面（與重渲前快照 `presync-svg-zh-tw.txt` 比對）：**僅
  `p6-approfondimento.svg` 改變**（新 sha `fb5df349e5ae…`，舊
  `3a3c2518…`）；其餘 7 張逐字節相同。
- `.text.md` 答案 distinct 150（1–150 全有）。

## 門禁結果（全部獨立重跑，`run_gates_C.py zh-tw` + `run_pdf_gates_C.py zh-tw`）

| 門禁 | 要求 | 實測 | 結果 |
|------|------|------|------|
| freeze.py baseline | 8/8 | **8/8 SVG byte-identical**（核心 SVG 完整性未變，8 檔重哈希一致） | PASS |
| freeze.py diff 核心 vs 本版 | 無核心修串殘留 | added/removed 17.30、7ª、18.20、6ª 均 0（核心已是 fix8，差分無修串） | PASS |
| 凍結裁決 adjudicate_it_c.py | PASS | Layer A 未解釋 0；Layer B 未解釋 0；CJK 新增 2458；Latin 新增 243 | **PASS** |
| p8.py extract | 150/150 | 150/150 noted | PASS |
| p8.py compare vs 核心 | CLEAN | CLEAN，missing=[]，extra=[]，keydiff=[150]（Q150 註解改向，信息性，與 round1 同） | PASS |
| occlusion_audit.py | 0 flags | 自檢 OK（6 類 planted 全觸發，乾淨對照靜默）；**0 flags** | PASS |
| boxtitle_check.py | 0 DEFECT | 0 DEFECT，24 titles，229 body lines | PASS |
| spill_sweep.py | 0 SPILL | 0 SPILL，29 boxes，85 candidates，85 OBSERVE | PASS |
| sweep_it_C.py（右緣溢出） | 0 flags | 0 flags | PASS |
| Print/Web 文字層 | 逐頁一致、非空 | 8 頁逐頁 identical；pdftotext 各 **44,800 B，逐字節相同** | PASS |
| P8 最小字號 | ≥ 9.75pt | print 與 web 均 **9.75pt**（keys-zone 與頁 min 同，與核心同） | PASS |
| .text.md 答案附錄 | 150 distinct | distinct 150（1–150 全有） | PASS |

- SVG sha256（`gates-zh-tw.json` 全值）：p1 `6e6a4502…`、p2 `45120d18…`、
  p3 `4a1fd1b6…`、p4 `5c205490…`、p5 `992149d1…`、p6 `fb5df349e5ae…`（新）、
  p7 `13b241ec…`、p8 `0264a3cb…`。
- 門禁產物：`freeze-baseline-zh-tw.log`、`freeze-diff-zh-tw.json/.log`、
  `p8-extract-zh-tw.json/.log`、`p8-compare-zh-tw.json/.log`、
  `occlusion-zh-tw.json/.log`、`boxtitle-zh-tw/` + `.log`、`spill-zh-tw/` +
  `.log`、`sweep-zh-tw.log`、`adjudicate-zh-tw.log`、`gates-zh-tw.json`、
  `pdf-gates-zh-tw.json`、`run_gates-zh-tw.log`、`run_pdf_gates-zh-tw.log`、
  `render-zh-tw.log`、`presync.txt`、`presync-svg-zh-tw.txt`、
  `postsync-svg-zh-tw.txt`、`mytoken-zh-tw.txt`、`wait-lock-C.log`。

## 未做事項

- 未動 it-ko；未動核心（核心源碼/SVG/PDF 一字未改，只讀核驗）；
  未動其他周；未運行 dump_reg.py；freeze --out 指本 scratch，未指版目錄；
  未 commit、未 push、未碰 rebase、未跑 insert.py、未發 Discord。
- P4 Nota「il girone」留待 fix9。

## 結論

**同步完成，門禁全綠。修完 ≠ 定稿**：定稿須另派獨立全量校對 round2
一整輪零問題。round1 的兩項核心層問題中，① freeze 7/8 已由本次重渲
解決（現 8/8）；② P4「il girone」仍待 fix9，round2 須複核。

- 補記（2026-12-05 19:30Z）：上段為 04:21 節結論（當時正確，現已過時——
  ② 已由 fix9 解決，閉合見 render4 補記）。現態：15:43 round1（對 render4
  的新一輪）稱定稿，協調員已定奪不直接採信；**round3 在跑，定稿待 round3
  獨立全量重校結論**。依據：SYNC-VERIFY-2026-12-05.md §3–§4、§6。

## 2026-12-05 15:02–15:07Z — fix9+fix10 同步重渲（render4，同步 core-it build 16，it-sync-C 补渲染）
- 同步目标：core-it **build 16**（fix9 build 15 + fix10 build 16）。核心三产物指纹（实测，与 FIX10-LOG 一致）：print 12,066,379 B sha256 `0b566ad7d79ce468e81597f625bd155950bc10dddaafdf5cd9406666d8e4cfd1`；web 1,067,157 B sha256 `719354c1ad005ba953ad40637ebacd26b686498f67f8beb1fb918b44d547a41c`；text 44,032 B sha256 `90914e8432e379ddd32433da255cea74787aeeebf5c0c1f700464c9706f6b622`。
- 源码：fix9+fix10 18 处在位已复核（presepe ×1、Q18 `(andare)` ×1、旧裸题干 ×0、due pareggi ×1、rimonta ×1、girone ×1、copertura ×1、andiamo 键 ×1）。
- 取锁：5 秒紧轮询 134 轮约 10.7 分钟（zh-tw-sync-a → ko-sync-b-ko-it → 空闲）；15:02:32Z 取到 `it-sync-C-fix9fix10 2026-12-05T14:51:11Z pid=40530`；内存 1777MB。
- 渲染 rc=0：run.py TOTAL 150 → render.py → webpdf.py → export；无 FLOW 警告；verify_fix9fix10 rc=0。
- 三产物：print 13,395,648 B sha256 d761cd5c7c15ad0c69a168f8549c0f8b58a04fc752ad4c17f34185bdfaa3ec0c；web 1,467,300 B sha256 45f02fa994e85fbba720477b7e98112832d725b56ae1668ba5bd43a8331c5a47；text 44,488 B / 1329 行 sha256 5e29134cf3ceb2bbcd160d53bd2c1c5798f3c16dc868855d04a95724e6010a1a。
- 门禁全绿：freeze baseline 8/8、freeze diff 核心修串 0、adjudicate PASS、p8 CLEAN（keydiff=[150]）、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、sweep 0 flags、print/web 文字层逐页相同各 45,185 B、P8 最小字号 9.75pt；.text.md 答案 distinct 150；8 卡目检无缺陷；TO-FILL 7 处原样保留。
- 未 commit、未 push。日志：hidden_files/w50/scratch-it-sync-c-render4/。
- round1 遗留闭合：① freeze 7/8 已解决（现 baseline 8/8，8 张 SVG 与 render4 门禁记录逐字节相同）；② P4「il girone」已由 fix9 补入 P4 正文（`content34.py:127`）并同步在位（源码/SVG p4/.text.md 第 411 行/双 PDF 文字层全数在位）。
  （补记 2026-12-05 19:30Z：本节原未写同步目标 build 号、未列核心 build 16 指纹、未明写遗留闭合；已按 SYNC-VERIFY-2026-12-05.md §3–§4 补列，核心指纹与 FIX10-LOG 及本次实测一致。）
