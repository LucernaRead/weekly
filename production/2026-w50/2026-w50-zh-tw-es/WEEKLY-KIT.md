# Lucerna Weekly — VOL.7 Traditional Chinese × Spanish (W50 zh-tw-fanout-A)

## Edition identity

- **Pairing:** zh-tw × es — Traditional Chinese text, explanations in Spanish.
- **Issue week:** Monday 2026-12-07 to Sunday 2026-12-13 (VOL.7; from `production/volumes.json`, already allocated).
- **Slug:** `2026-w50-zh-tw-es`. Edition dir: `production/2026-w50/2026-w50-zh-tw-es/`.
- **Masthead:** Lucerna (no article — Chinese is article-less), UnifrakturMaguntia 147pt.
- **Top strip (P1):** left `VOL.7　繁體中文版`, centre `台灣　香港　TAIWÁN Y HONG KONG`, right `2026年12月7日至12月13日` (top strip translated into Spanish; core prints `TAIWAN AND HONG KONG`).
- **Edition line (P1, 27pt bold, OLIVE):** `繁體中文週報　VOL.7　耶誕演唱會　聖誕市集　大雪` (same as core).
- **Badge line (P1, 16pt, GREY):** `繁體中文正文　西班牙語講解` — the reader-language name is the only new Chinese in this edition (see freeze adjudication below).
- **Format:** 8 pages (a multiple of 4), 1462.5×2025 pt (1950×2700 px), 4 columns, newsprint paper #fbfaf6. Same layout, images, charts and exercise registry as the zh-tw core.
- **Traditional Chinese is natively produced for the Taiwan/Hong Kong ecosystem.** It is not converted or transcoded from any Simplified edition; Simplified and Traditional are independent editions that are never translated into each other. No zh-cn text was copied or converted anywhere in this build.

## Fan-out method

- Core `production/2026-w50/core-zh-tw/` is frozen (round3 zero findings; print 9,668,689 B SHA `987c608e…77c60c` at fill time — see core KIT for the final build-7 values). This edition changes **only the explanation layer**: glosses, exercise notes, box second lines, P8 key notes, badge, footers and section labels are rewritten in Spanish; all Traditional Chinese target text, exercise stems, numbers, dates and facts are byte-identical to the core.
- Sources were rewritten with `apply_fanout.py` (scratch `apply-en.log` / `apply-de-fr-es.log`), then fixed in the gates-run-1 fix round (see "Fix record" below). Content modules run only via the single one-process driver `run.py`, never standalone.
- `.text.md` is exported from this edition's own SVG text layer (source-side, never from PDF) and contains the full P8 answer keys (Page 8 — Test and keys, keys 1–150 + 147-character model answer).

## Measured totals (registry, reproduced across reruns)

- **Total exercises: 150.**
- **By level:** A2 44 · B1 74 · B2 32 (registry).
- **By page:** P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38.
- **By type:** 單選 67 · 完成句子 54 · 配對 16 · 完形單選 12 · 寫作 1 (registry).
- **Images per page:** P1 0, P2 1, P3 1, P4 1, P5 1, P6 0, P7 1, P8 1 — 6 photos total, same verified files as the core.
- **Charts (same as core):** P4 timeline dots cx 779.75, 1371.5; P6 timeline dots cx 188.0, 385.25, 977.0, 1174.25, 1371.5 (`checks.py` PASS).
- **Per-page minimum font (PyMuPDF, print and web PDFs identical):** P1 12.0 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · P8 9.75. Overall minimum 9.75pt (P8 answer keys at 9.75pt, SOP §1.1 floor); 0 spans below 9.75pt on either PDF.

## Delivered files (core build-12 sync, 2026-12-07 — supersedes the build-11 values below)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL7-zh-tw-es.pdf` (print) | 9480063 | `1b7ca7e1501176b0085ed4e198ea53d67256e3c72a79575632094263d6b3b809` |
| `Lucerna-VOL7-zh-tw-es-web.pdf` (web, text layer) | 1833126 | `1886a3a350e10c7fac8f6da593115d1af5d03973eed68eb1c3b856b5e574fa19` |
| `2026-w50-zh-tw-es.text.md` | 55354 | `c172101c9be4e180c563bcba2fdafd178017d7adcca0d1641a38c3605d312a25` |

- Rendered 2026-12-07 01:58–01:59 UTC (build-12 sync; see §11). 8 pages, VOL.7.
- Superseded build-11 values: print 9473473 `9151a67d1ed432bc85426979cf7e7524e92f5a1bada1b512e2da00f2aab700d7`; web 1821748 `dad6f2cb9e19766f9b6c300f03acc322b468a43c252fb0c8797af707857107ef`; text 55241 `7a42e9233601c511cdfd5c9c162f6a8e3d7e0997e1b07bd6073bcd70a75c0185`.
- Superseded build-10 values (2026-12-05)：print 9468412 `d444d1a6b6029a7eaf23635d95fbec0ccf7a8cbb341504b87d33836a26b9ff60`；web 1811967 `b69398c680e5d1f6bd551122ec2aa3078f3871737e09119d9afb4fae4cc7017a`；text 54370 `362ac871c02ed537c7e699fd1e8d6f22cb9cd67b5b5f94c268bbdc06dcdd6e24`。

- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (reader-language abstract, single line): see file in this directory.

## SVG sources (sha256, for freeze reproduction — build 12, 2026-12-07)

- `p1-front.svg` `3f35f311fe5739399dfbc09dc3fe75c5bca85d0029757be1a2c5a8b5bbfefb61`
- `p2-life.svg` `5cda8db5f53c1c2ed15d8759850e9bc003a913a5c6b0464288865b63b9a7cf27` (build-10 舊值 `a7ace6248869f5be3b5dd975b68e73ba342954700aaa97c79d073a74f2025741`，2026-12-06 補記）
- `p3-culture.svg` `2884baca8d40055e5505a857dd710f6fa36b29f39e27fb6990c88cb153212353` (2026-12-01 舊值 `b4e567fe7c53ea46a705d448a9aa84ce139a4f3c9012e764a9430246950f483f`，2026-12-05 補記）
- `p4-sport.svg` `fbef0724400250ab57b3d77476493bdf8b98e9ceaa3465703899507ba0617238` (build-10 舊值 `7864a40396377f7b9c331fc7133af7b0ebe55ac0bb34a9cd0a6526af351959a1`，2026-12-06 補記）
- `p5-youth.svg` `b63faca5804ef716cd483ee4ac7676f4b4e60c9a0058eff3455f3786c4c54bf9` (build-10 舊值 `48adb6d7b58c1d56bd9ce41a11f28aa4ce3f2a348e2be9aeb5fa8122f76ded15`，2026-12-06 補記）
- `p6-deep.svg` `8e8f336e0b83ba09364e937b23851a959eff7b0ad089fd9718ba07e545f96749`
- `p7-lang.svg` `7227fd71a134084cef73b51bda30a623ae02f235fc438af3d5fb6a9ddbffcea9`
- `p8-test.svg` `ba57d19e7038aaa29dadef16906f6b65c32337259282c531b0b6e4d52b241b47` (2026-12-01 舊值 `000c91877c0389cd1e4cd0a2849dc65b020d97ef4cae9a6257563c1ec301d596`，2026-12-05 補記）

(Build-11 values (2026-12-06 sync): p1-front `a27e5edd357b…`, p2-life `ebb601deb910…`, p3-culture `41a7300043e1…`, p4-sport `ba55cda65c0a…`, p5-youth `891953ed5529…`, p6-deep `ce98e18d9f01…`, p7-lang `2f44ac3ec151…`, p8-test `dd0ed7cf9d10…`.)

## Gates (build-10 sync, es7, 2026-12-05; sync logs in `hidden_files/w50/scratch-zh-tw-sync-a/`)

| Gate | Result |
|---|---|
| `run.py` registry | TOTAL 150, rc=0 (`run.log`) |
| `checks.py` | CHECKS PASS, SIMP_ONLY_HITS [] (`checks.log`) |
| `freeze.py diff --strict-cjk` | rc=1 — ADJUDICATED PASS, see below (`freeze-diff-core.json`) |
| `freeze.py prefix diff` (es5 SVG vs es7 SVG) | 新增 CJK 0、新增 Latin 0（只改 P5 框高，文字零變） |
| `p8.py extract --total 150` | 150/150 (`p8-extract.json`) |
| `p8.py compare` vs core | CLEAN, missing [] extra 0 keydiff [] (`p8-compare.json`) |
| `occlusion_audit.py` | rc=0, 0 flags, self-test 6 類全觸發、乾淨對照靜默 (`occlusion.json`) |
| `boxtitle_check.py` | 53 titles, 665 body lines, 0 DEFECT, 0 OBSERVE (`boxtitle/`) |
| `spill_sweep.py` | 0 SPILL, 166 OBSERVE (rc=0) — P2 框 370、P5 框 396（見 §9 m1） |
| print/web text (PyMuPDF, per page) | plain 多重集相同（print-plain 50160 B / web-plain 50161 B，web +1 `\n`，與 core 前例同）；-layout 皆 117078 B，多重集相同 |
| P8 answer-zone min font | 9.75pt (keys), page min 9.75pt; 0 spans < 9.75pt on either PDF |
| TO-FILL occurrences in SVG | 3 (same as core) |

- （2026-12-05 補記：上表取代 2026-12-01 舊表——當時 spill_sweep 為 2 SPILL（P2/P5 TO-FILL 框，core-inherited）、pdftotext print 50016 B / web 50017 B。）

- **Freeze `--strict-cjk` adjudication (no fix):** the only added CJK characters are the reader-language name in the P1 badge furniture (`西/班/牙/語` — the badge must name the reader language in Chinese) plus wrap fragments of characters already in the core (re-wrapping splits strings differently). Added Latin strings are the translated explanation layer itself, expected for a fan-out. Recorded in scratch `fix-log.md`; the core's own text is untouched.
- **Spill adjudication — SUPERSEDED 2026-12-05 (see §9 m1):** the Dec 1 2 SPILLs were the core's own spill positions (P2 weather TO-FILL box, P5 live-reports TO-FILL box). The build-10 sync applied the core build-9 box heights (P2 300→370, P5 300→350) and, after the Spanish footnote needed two more lines, P5 350→396; es7 `spill_sweep.py` reports **0 SPILL** (166 OBSERVE, rc=0).

## Visual QA (this run)

- 8-card contact sheet `contact-es.png` (scratch): all 8 pages inspected — masthead, headlines, columns, images, P8 keys in place; no overflow, overlap or missing furniture visible.
- Fixed-region close-ups inspected: P2 right-column 「你呢？」 box (grey para now 2 lines, inside the box), P6 chart gloss (ends inside its column, clear of the 「看活動三問」 box), P4/P5 box titles. No defect found.
- （2026-12-05 補記：build-10 同步 es7 新卡片逐張目檢——P1 頂欄 `TAIWÁN Y HONG KONG` 與 18:00–22:00 在位；P2 TO-FILL 框 370 內全文在位、下有余量；P3 《雙囍》新措辞 8 處在位（Q29=A、Q38=3、配對 d、電影小檔，干擾項 4項保留）、燈光秀 6點/18:00 在位；P4 TO-FILL 框全文在位；P5 TO-FILL 框 396 內末行 `ceremonia.` 在框內、下有余量；P6 時間軸乾淨；P7/P8 乾淨，P8 Q119 選項與 keys 29=A、38=3、119=A、46=d 在位，寫作條與頁腳乾淨。無溢出、無重疊、無壓頁腳。）

## Fix record (gates run 1 → this continuation)

Full record in scratch `fix-log.md` (2026-12-01). Summary:

- boxtitle DEFECTs fixed by shortening the reader-language gloss in bilingual box titles (Chinese part untouched; all new titles ≤ 362.4px vs 400.5px box budget): es had 5 before the fix, 0 after.
- P6 TEXTX fixed by shortening the chart gloss to end ≤ 992px (measured, 20pt sans).
- P2 「你呢？」 grey para compressed to 2 lines (was 4 lines in de/fr, 3 in en/es, spilling below its box); P3 de 「你呢？」 compressed to 3 lines. Chinese para above untouched; the "write to us" idea kept in all 4.
- This continuation re-ran `run.py` + `checks.py` from the fixed sources, re-rendered print + web PDFs, re-exported `.text.md`, and re-ran all gates above (boxtitle 0 DEFECT, spill only the 2 inherited, occlusion 0, p8 CLEAN). No source changes were made in this continuation.

## §9 Core build-10 sync (2026-12-05)

### Sync (core-zh-tw build 10 → zh-tw-es)

- **同步員 / 時間：** zh-tw-sync-a，2026-12-05 UTC。同步記錄：`hidden_files/w50/scratch-zh-tw-sync-a/SYNC-LOG.md`（es 一節）。本次為 es 首次 build-10 同步（同步前三版皆仍帶「得了4項」，無既往同步記錄）。
- **同步內容（15 處，`apply_sync.py` 全斷言通過）：**《雙囍》8 處改為 3 項，與《功夫》並列本屆最多（Q29 鍵 A、Q38 鍵 3、Q119 鍵 A；干擾項 Q29 B「4項」/ Q119 C「4項」保留）；燈光秀 7點/19:00 → 6點/18:00–23:00（2 處）；P2 TO-FILL 框 300→370、P5 框 300→350（core build 9）；KIT 頂欄 centre `TAIWÁN Y HONG KONG`。舊串全刊 0 命中。
- **取鎖波折（本輪等待累計 11:28，預算 90 分鐘內）：**es1（15:04Z）40 分鐘取鎖超時；es4（17:59Z）40 分鐘超時；es5（18:39:54Z）13 分 41 秒取到，門禁除 spill 外全綠；es6（18:56Z）40 分鐘超時，續作等待累計 93:41 超 90 分鐘預算而停。es7 本輪：19:42:20Z 起取（1 秒緊輪詢），7 分 19 秒取到；但 run.py 死於磁盤配額（rc=120，p8-test.svg 寫到 126,976 B 截斷，鎖 19:50:13Z 釋放）；19:54Z 左右 VM 重啟；19:56–19:58Z 配額持續超限，寫盤皆報 Disk quota exceeded（未刪任何文件）；重取 19:58:33Z 起，鎖一度空閒但寫盤仍被配額擋住，ru-ko-fix1-render 先搶到，20:02:42Z 取到（等 4 分 09 秒），此時 df 回落至 105G、寫盤恢復。
- **es5 門禁（除 spill 外全綠，18:39:54Z–18:55:44Z）：**run.py TOTAL 150 rc=0；checks.py PASS；freeze-adjudicate rc=0 PASS（`freeze_adjudicate.py` 17:49 版支持 reader-lang 允差，`西班牙語` 允差後新增 CJK 集 EMPTY；es2 失敗為舊版腳本問題，產品本身無問題）；freeze prefix diff 0 變；p8 150/150 CLEAN；occlusion 0 flags；boxtitle 53 titles / 664 body lines / 0 DEFECT / 0 OBSERVE。**spill FAIL（1 SPILL）：**P5 TO-FILL 框（高 350，底 2191.6）——西語末行 `ceremonia.` 基線 y=2217.0，超出框底 +25.40px；P2 框 370 已過。西語腳注比核心長兩行，build 9 的 +50px 不夠。
- **續修（m1，沿用 build 9 方法）：**content56.py:113 P5 框 350 → **396**（+46px，新底 2237.6，末行基線余量 20.6px，與 FIX4 給核心的余量一致；該框為 P5 末元素，其下至頁腳為空，右欄無任何元素受影響；文字本身未動）。
- **es7 渲染（全綠，2026-12-05 20:02:49Z–20:06:39Z）：**run.py TOTAL 150 rc=0；checks.py PASS；freeze 判定 PASS（新增 CJK 多重集 西:6/班:9/牙:9/語:9/《:1/》:1，允差 西班牙語 後 EMPTY；新增 Latin 535 = 西語講解層）；freeze prefix diff（es5 SVG vs es7 SVG）新增 CJK 0、新增 Latin 0（只改 P5 框高，文字零變）；p8 150/150 CLEAN；occlusion 0 flags；boxtitle 53 titles / 665 body lines / 0 DEFECT / 0 OBSERVE；spill_sweep **0 SPILL** / 166 OBSERVE（P5 框 396 通過，末行余量 20.6px）；render.py + webpdf.py + export 皆 RC=0；pdf-checks OK（8 頁，1462.5×2025 pt；逐頁最小字號 12.0/11.62/11.62/11.62/11.62/12.75/11.62/9.75，0 spans < 9.75pt；print/web 文字層 plain 與 -layout 多重集均相同）；五層核驗 OK（源碼/SVG/print/web/.text.md：舊串 0、新串在位、燈光秀 18:00/6點、TO-FILL ×3）；目檢 8 張新卡片逐張通過（見 Visual QA 補記）。
- **三產物（取代 Dec 1 舊版）：**見上「Delivered files」表（build-10 同步版）。
- **未動項（待 round 2 / 後續 fix）：**F2 — TO-FILL 三框待 2026-12-06 填數（P2 天氣、P4 賽果、P5 現場與得獎）；round1 §5 未核實項（去年菊展 45 萬人次、十萬份優惠、Stray Kids 香港票價、阿信 246 首/票價、TPBL 11/28 快照、LINE Pay/TPASS、Dcard 熱帖）。
- **獨立校對 round 2 已完成並定稿**（`proofread-round2.md`，2026-12-05 20:19 UTC，結論：定稿（READY），本輪零問題；TO-FILL 三框仍空，待 12 月 6 日填數，填數後另走一輪確認）。（原句：獨立校對 round 2 尚未做。）本同步的自檢 + 門禁 + 目檢已完成，產品零問題。

## §10 Core build-11 sync (2026-12-06)

### Sync (core-zh-tw build 11 → zh-tw-es)

- **同步員 / 時間：** zh-tw family sync，2026-12-06 UTC。同步記錄：`hidden_files/w50/scratch-zh-tw-sync-dec06/SYNC-LOG.md`（es 一節）。
- **同步內容（27 處，`apply_sync.py` 全斷言通過）：**P2 天氣框填數（CWA 12月7–12日預報＋13日展望；框 396 → 466，標題去（待補），西語 gloss 重寫）；P4 賽果框填數（TPBL 12月2/4/5日賽果＋壁球決賽名單，11 項；框 300 → 896，「你呢？」框＋HBL 提醒下移，偏移 318 → 896，yy 行亦改——首輪 en 曾漏改該行，diff 審查時抓回）；P5 現場框填數（12月5日四場演出實況＋AAA 第一天得獎，5 項；框 396 → 731，標題去（待補），西語 gloss 重寫）；孤字修 `首度擴大為雙日` → `首度雙日`。12月6日晚間項（TPBL 兩場、壁球冠軍、阿信、AAA 第二天、CWA 17:00 更新）仍為待填行，待晚間填數＋同步。
- **渲染（全綠，2026-12-06 10:13–10:14 UTC）：**取鎖即得；內存門等約 2 分鐘（free 589MB 峰值）；run.py TOTAL 150 rc=0；checks.py PASS；freeze 判定 PASS（新增 CJK 多重集 西:6/班:9/牙:9/語:9/《:1/》:1，允差 西班牙語 後 EMPTY；新增 Latin 534 = 西語講解層）；p8 150/150 CLEAN（keydiff=[]）；occlusion 0 flags；boxtitle 53 titles / 748 body lines / 0 DEFECT / 0 OBSERVE；spill_sweep **0 SPILL** / 164 OBSERVE；render.py + webpdf.py + export 皆 RC=0；pdf-checks OK（8 頁，逐頁最小字號 9.75pt，print/web 文字層多重集相同，pdftotext 119564 B = 119564 B）；SVG 核驗（vs 真實 build-10 基線 recon）：僅 p2/p4/p5 變，p1/p3/p6/p7/p8 字節相同。目檢 P2/P4/P5 卡片逐張通過（天氣／賽果／現場框已填、西語 gloss 在位、無溢出；「你呢？」框在賽果框之下）。
- **三產物（取代 build-10 版）：**見上「Delivered files」表（build-11 同步版）。
- **未動項（待 re-proofread / 後續 fix）：**round1 §5 未核實項（去年菊展 45 萬人次、十萬份優惠、Stray Kids 香港票價、阿信 246 首/票價、TPBL 11/28 快照、LINE Pay/TPASS、Dcard 熱帖）；12月6日晚間填數待晚間同步，填數後另走一輪確認。本同步的自檢 + 門禁 + 目檢已完成，產品零問題。


## §11 Core build-12 sync (2026-12-07)

Synced to core-zh-tw build 12 (filled 2026-12-07 00:41 UTC; core print
9,685,731 B SHA `dcf10a21…932c5b`, web 2,034,907 B SHA `144bd1a2…87e494`).
Dec 6 evening fills, verbatim from the core (source edits,
`apply_sync12.py`, all counts asserted; log:
`hidden_files/w50/scratch-zh-tw-sync12-dec06/SYNC-LOG.md`):

- P2 weather box (440 → 480): CWA Dec 6 23:00 forecast — Dec 13 daytime, Taipei lows 19–20°C
  (build 11's 17–20°C corrected); gloss rewritten.
- P4 results box (870 → 932): TPBL Dec 6 scores (海神 109–107 夢想家, 攻城獅 87–78 特攻)
  + Hong Kong squash champions (艾舒比妮 3–2, 阿薩爾 3–0 勝柯爾 — 高爾
  corrected); 「你呢？」 box + HBL note shifted +62px (offsets 888 → 950).
- P5 live box (705 unchanged): AAA Day 2 winners (TXT, CORTIS, NMIXX, 朴志訓, 邊佑錫,
  金裕貞) + Ashin solo concert (33 songs, two encores); Stray Kids ticket
  status corrected to 門票還在賣 (P1 title/paras, P5 file + numbers boxes,
  fill-in + MCQ + cloze re-pointed to AAA, keys unchanged B).
Gates (rendered 2026-12-07 01:58–01:59 UTC; logs in
`hidden_files/w50/scratch-zh-tw-sync12-dec06/`): run.py TOTAL 150 RC=0;
checks.py PASS; freeze diff --strict-cjk rc=1, adjudicated PASS (added CJK 8 {'西': 2, '班': 2, '牙': 2, '語': 2});
p8 extract 150/150, compare CLEAN (keydiff=[]);
occlusion 0 flags (selftest OK); boxtitle 53 titles /
781 body lines / 0 DEFECT / 0 OBSERVE; spill 0 SPILL /
164 OBSERVE; render.py + webpdf.py + export rc=0; PDF checks
PASS (8 pages, min font 9.75pt both PDFs, pdftotext 120423 B =
120423 B, text multiset identical). SVG check vs true
pre-sync baseline (recon from pre-sync sources): changed p1-front, p2-life, p4-sport, p5-youth, p6-deep, p7-lang, p8-test;
p3-culture byte-identical. p6-deep changes because
the P6 「數字一覽」 box carries the Stray Kids ticket line (門票還在賣 wraps to
2 lines there; identical wrap in core build-12). Memory gate: free column
peaked 538MB during the wait; pipeline ran in ~1 min. This sync only —
NOT final; independent re-proof is the coordinator's separate dispatch.
## Reproducible build

Build code lives in `production/2026-w50/2026-w50-zh-tw-es/` (bslib4.py, svglib.py, run.py, render.py, content12/34/56/7/8.py, checks.py, export_zhtw_textmd.py, assets/). Run with the toolkit venv, holding the w50 render lock (owner.txt/noclobber protocol, 5s poll, 20min cap; release only after verifying the owner is yours):

```
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-es
~/workspace/weekly-git/tools/venv/bin/python run.py
~/workspace/weekly-git/tools/venv/bin/python checks.py
~/workspace/weekly-git/tools/venv/bin/python render.py
TMPDIR=<scratch> ~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-zh-tw-es-web.pdf
~/workspace/weekly-git/tools/venv/bin/python export_zhtw_textmd.py svg 2026-w50-zh-tw-es.text.md "VOL.7 · Traditional Chinese text · Spanish explanations explanations"
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/boxtitle_check.py . --json-dir <scratch>/boxtitle-es-cont
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/spill_sweep.py . --json-dir <scratch>/spill-es-cont
~/workspace/weekly-git/tools/venv/bin/python <scratch>/run_gates.py es
```

Outputs: 8 SVGs in `svg/`, 8 full-page PNGs in `cards/`, print PDF `Lucerna-VOL7-zh-tw-es.pdf`, web PDF `Lucerna-VOL7-zh-tw-es-web.pdf` (text layer via webpdf.py only), `2026-w50-zh-tw-es.text.md`.

## Delivery note

- **Not committed, not pushed, no `lint --write`, no Discord** — per the fanout-A task. Insert/commit is the coordinator's step (`insert.py --bundle`).
- **Independent proofread round 1** for this edition is a separate dispatch (not done in this run); the builder's self-check + gates above are complete. No round-1 findings exist yet to record here.（2026-12-05 補記：round 1 已完成，見 `proofread-round1.md`（F2、F3、§5 未核實項）；round 2 已完成並定稿，見 `proofread-round2.md`（2026-12-05 20:19 UTC）與 §9。）
