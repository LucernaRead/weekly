# Lucerna Weekly — VOL.7 Traditional Chinese × French (W50 zh-tw-fanout-A)

## Edition identity

- **Pairing:** zh-tw × fr — Traditional Chinese text, explanations in French.
- **Issue week:** Monday 2026-12-07 to Sunday 2026-12-13 (VOL.7; from `production/volumes.json`, already allocated).
- **Slug:** `2026-w50-zh-tw-fr`. Edition dir: `production/2026-w50/2026-w50-zh-tw-fr/`.
- **Masthead:** Lucerna (no article — Chinese is article-less), UnifrakturMaguntia 147pt.
- **Top strip (P1):** left `VOL.7　繁體中文版`, centre `台灣　香港　TAÏWAN ET HONG KONG`, right `2026年12月7日至12月13日` (top strip translated into French; core prints `TAIWAN AND HONG KONG`).
- **Edition line (P1, 27pt bold, OLIVE):** `繁體中文週報　VOL.7　耶誕演唱會　聖誕市集　大雪` (same as core).
- **Badge line (P1, 16pt, GREY):** `繁體中文正文　法語講解` — the reader-language name is the only new Chinese in this edition (see freeze adjudication below).
- **Format:** 8 pages (a multiple of 4), 1462.5×2025 pt (1950×2700 px), 4 columns, newsprint paper #fbfaf6. Same layout, images, charts and exercise registry as the zh-tw core.
- **Traditional Chinese is natively produced for the Taiwan/Hong Kong ecosystem.** It is not converted or transcoded from any Simplified edition; Simplified and Traditional are independent editions that are never translated into each other. No zh-cn text was copied or converted anywhere in this build.

## Fan-out method

- Core `production/2026-w50/core-zh-tw/` is frozen (round3 zero findings; print 9,668,689 B SHA `987c608e…77c60c` at fill time — see core KIT for the final build-7 values). This edition changes **only the explanation layer**: glosses, exercise notes, box second lines, P8 key notes, badge, footers and section labels are rewritten in French; all Traditional Chinese target text, exercise stems, numbers, dates and facts are byte-identical to the core.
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
| `Lucerna-VOL7-zh-tw-fr.pdf` (print) | 9478685 | `0ceec747f1fe07f9148613f1ff1e8e1e60468614fe2a1084ccd52ae89e0a0faf` |
| `Lucerna-VOL7-zh-tw-fr-web.pdf` (web, text layer) | 1831235 | `d90d9d4a3f6b10444da9d2447c9bb4a9b1c3e1d48e94295f1297ca4c0b56bb9f` |
| `2026-w50-zh-tw-fr.text.md` | 55288 | `c0498bad0395046fcfe0f57df559c2fa6e4c686b58fcdf8069c8cade3aa01cd0` |

- Rendered 2026-12-07 02:18–02:19 UTC (build-12 sync; see §11). 8 pages, VOL.7.
- Superseded build-11 values: print 9472176 `d6357d365fca95dea98494ac1a502a39a58a6fb34f79e360e0113b32ce2c69e4`; web 1820086 `28bcfe934cdd54e47cb3345920d39c91e5813e3a7385fdce7bf5c24ff969f41c`; text 55167 `62035ee5d98b26e868a346de209800b69fd3171d15f5486fa4832aacb77ec2aa`.
- Superseded build-10 values (2026-12-05)：print 9467035 `71cfdeb779b1be30823a4f0b9486b6369087f4111b452e09f490d09803e28740`；web 1810076 `0e00ab1959b44036f28dc8af04452009c9996789b18fdf5db3acb5a92d7d0831`；text 54308 `d166291f1da5214c059d88408ed38b3181008454e623318e6c2493b747ae93c4`。

- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (reader-language abstract, single line): see file in this directory.

## SVG sources (sha256, for freeze reproduction — build 12, 2026-12-07)

- `p1-front.svg` `d74c950c98424278241cff65c6fb6f786bce60893cdbdffeb734f672cd8a412c`
- `p2-life.svg` `ebe168bea4206cf129d9bfa57e51658f14e1b9f2db9c8ba5d6e7ee97644b5b3c` (build-10 舊值 `de687faba0d68a0cb5a72ba6bfbaec7a046dc32d796bb8eb5ec99ad9fb486886`，2026-12-06 補記）
- `p3-culture.svg` `7469941d9e9566a50916e28fe2b45d3f7844b9824350e83d4b97c5454a628dad` (2026-12-01 舊值 `6becb00aba5c10cfd7225ee027f83a7c839b5e2e82e58a1d7ef5cc4ba2872966`，2026-12-05 補記）
- `p4-sport.svg` `9f61270caa9320d0884dcf76218ad00575064a60e1846c375acca5f92dafd0a5` (build-10 舊值 `8d67463517fafd4233ec1ab603195c23ff7cc42be5a9402fb77b2887c3d8d1a0`，2026-12-06 補記）
- `p5-youth.svg` `cc8b291a2ef22e405e7864afd166a6fda49adfe48b6950ef500462ed8aa801a7` (build-10 舊值 `4f9c3274e7774dd93ae477df7cf8818c671f6f993a82fa42ad1dfd1cc25b8975`，2026-12-06 補記）
- `p6-deep.svg` `b17eae535d14b4b344e961bd43934f75c3e98dc9c89ff5fece0f06d9100d6971`
- `p7-lang.svg` `abc80a24531ea6a221284754751ed62e366e82d2eae8eaba9a1a088c0da67eb6`
- `p8-test.svg` `bf8325da6caea9c7f8287d6c58647d8b90bae06f67db5e3f26863f528751d292` (2026-12-01 舊值 `9d7d57e3ec4b06fefa205c766b91d8672b1460d0d6c9c68382d0d2dac3d94499`，2026-12-05 補記）

(Build-11 values (2026-12-06 sync): p1-front `a27e5edd357b…`, p2-life `ebb601deb910…`, p3-culture `41a7300043e1…`, p4-sport `ba55cda65c0a…`, p5-youth `891953ed5529…`, p6-deep `ce98e18d9f01…`, p7-lang `2f44ac3ec151…`, p8-test `dd0ed7cf9d10…`.)

## Gates (build-10 sync, round 2, 2026-12-05; sync logs in `hidden_files/w50/scratch-zh-tw-sync-a/`; round-2 re-verification logs in `hidden_files/w50/scratch-zh-tw-fr-round2/`)

| Gate | Result |
|---|---|
| `run.py` registry | TOTAL 150, rc=0, 0 FLOW OVERFLOW / HEAD TOO WIDE |
| `checks.py` | CHECKS PASS, SIMP_ONLY_HITS [] |
| `freeze.py diff --strict-cjk` | 判定 PASS — 新增 CJK 僅「法」「語」重排；新增 Latin 511 = 法語講解層（與 Dec 1 裁決同） |
| `freeze.py prefix diff` (round-1 SVG vs round-2 SVG) | 新增 CJK 0、新增 Latin 0（只改 P2 框高，文字零變） |
| `p8.py extract --total 150` | 150/150 |
| `p8.py compare` vs core | CLEAN, missing [] extra 0 keydiff [] |
| `occlusion_audit.py` | rc=0, 0 flags, self-test 6 類全觸發、乾淨對照靜默 |
| `boxtitle_check.py` | 53 titles, 666 body lines, 0 DEFECT, 0 OBSERVE |
| `spill_sweep.py` | 0 SPILL, 166 OBSERVE (rc=0) — P2 框 396、P5 框 350（見 §9 m1） |
| print/web text (PyMuPDF, per page) | 逐頁字元數相同（2423/3270/2847/2638/3497/2235/3454/9927），逐頁字元多重集與完整字串皆完全相同；`.text.md` CJK 6,952 = print PDF CJK 6,952 |
| P8 answer-zone min font | 9.75pt (keys), page min 9.75pt; 0 spans < 9.75pt on either PDF |
| TO-FILL occurrences in SVG | 3 (same as core) |

- （2026-12-05 補記：上表取代 2026-12-01 舊表——當時 spill_sweep 為 2 SPILL（P2/P5 TO-FILL 框，core-inherited）、boxtitle 53 titles / 665 body lines、pdftotext print 49946 B / web 49947 B。）

- **Freeze `--strict-cjk` adjudication (no fix):** the only added CJK characters are the reader-language name in the P1 badge furniture (`法/語` — the badge must name the reader language in Chinese) plus wrap fragments of characters already in the core (re-wrapping splits strings differently). Added Latin strings are the translated explanation layer itself, expected for a fan-out. Recorded in scratch `fix-log.md`; the core's own text is untouched.
- **Spill adjudication — SUPERSEDED 2026-12-05 (see §9 m1):** the Dec 1 2 SPILLs were the core's own spill positions (P2 weather TO-FILL box, P5 live-reports TO-FILL box). The build-10 sync applied the core build-9 box heights (P2 300→370, P5 300→350) and, after the French footnote needed one more line, P2 370→396; round-2 `spill_sweep.py` reports **0 SPILL** (166 OBSERVE, rc=0).

## Visual QA (this run)

- 8-card contact sheet `contact-fr.png` (scratch): all 8 pages inspected — masthead, headlines, columns, images, P8 keys in place; no overflow, overlap or missing furniture visible.
- Fixed-region close-ups inspected: P2 right-column 「你呢？」 box (grey para now 2 lines, inside the box), P6 chart gloss (ends inside its column, clear of the 「看活動三問」 box), P4/P5 box titles. No defect found.

## Fix record (gates run 1 → this continuation)

Full record in scratch `fix-log.md` (2026-12-01). Summary:

- boxtitle DEFECTs fixed by shortening the reader-language gloss in bilingual box titles (Chinese part untouched; all new titles ≤ 362.4px vs 400.5px box budget): fr had 3 before the fix, 0 after.
- P6 TEXTX fixed by shortening the chart gloss to end ≤ 992px (measured, 20pt sans).
- P2 「你呢？」 grey para compressed to 2 lines (was 4 lines in de/fr, 3 in en/es, spilling below its box); P3 de 「你呢？」 compressed to 3 lines. Chinese para above untouched; the "write to us" idea kept in all 4.
- This continuation re-ran `run.py` + `checks.py` from the fixed sources, re-rendered print + web PDFs, re-exported `.text.md`, and re-ran all gates above (boxtitle 0 DEFECT, spill only the 2 inherited, occlusion 0, p8 CLEAN). No source changes were made in this continuation.

## §9 Core build-10 sync + independent proofread round 2 (2026-12-05)

### Sync (core-zh-tw build 10 → zh-tw-fr)

- **同步員 / 時間：** zh-tw-sync-a，2026-12-05 UTC。同步記錄：`hidden_files/w50/scratch-zh-tw-sync-a/SYNC-LOG.md`（fr 一節）。本次為 fr 首次 build-10 同步（同步前三版皆仍帶「得了4項」，無既往同步記錄）。
- **同步內容（15 處，`apply_sync.py` 全斷言通過）：**《雙囍》8 處改為 3 項，與《功夫》並列本屆最多（Q29 鍵 A、Q38 鍵 3、Q119 鍵 A；干擾項 Q29 B「4項」/ Q119 C「4項」保留）；燈光秀 7點/19:00 → 6點/18:00–23:00（2 處）；P2 TO-FILL 框 300→370、P5 框 300→350（core build 9）；KIT 頂欄 centre `TAÏWAN ET HONG KONG`。舊串全刊 0 命中。
- **第 1 輪渲染：**失敗於 spill 門——法語 TO-FILL 末行 `déc. arrive.` 基線超出 P2 框底 +5.40px（build 9 的 +70px 對法語不夠一行）；其餘門禁全綠。期間 VM 重啟約 15:51–15:53Z 殺死驅動，15:53:51Z 重起同一驅動（快照重拍，冪等）。續修：content12.py:204 P2 框 370 → **396**（+26px = 一行，末行基線余量 20.6px），文字未動。
- **第 2 輪渲染（全綠，2026-12-05 16:42:32Z–17:02:36Z）：**run.py TOTAL 150 rc=0；checks.py PASS；freeze 判定 PASS（新增 CJK 僅「法」「語」重排；新增 Latin 511 = 法語講解層）；freeze prefix diff（第 1 輪 SVG vs 第 2 輪）新增 CJK 0、新增 Latin 0（只改 P2 框高，文字零變）；p8 150/150 CLEAN；occlusion 0 flags；boxtitle 53 titles / 666 body lines / 0 DEFECT；spill_sweep **0 SPILL** / 166 OBSERVE；render.py + webpdf.py + export 皆 RC=0；pdf-checks OK（8 頁，print/web 文字層一致）；五層核驗 OK（源碼/SVG/print/web/.text.md）；目檢新卡片無溢出/重疊。
- **三產物（取代 Dec 1 舊版）：**見上「Delivered files」表（build-10 同步版）。

### Independent proofread round 2 (2026-12-05 ~19:43–20:30 UTC)

- **結論：未定稿（NOT FINAL）——產品本身零問題，唯一阻塞項 K1 即本次 KIT 修復。**150 題全對、全部機械門禁全綠、8 張卡目檢全過；round1 的 C1（《雙囍》4 項→3 項）已在全部 8 處改淨、m1（TO-FILL 溢出）已修淨。報告：`proofread-round2.md`。
- **K1（阻塞級）：**KIT 仍認證已被取代的 Dec 1 舊產物——「Delivered files」表與 SVG SHA 表（p2/p3/p5/p8）皆為 Dec 1 值，且無 §9 同步小節。本次修復只改 KIT：更新上表、SVG 表、Gates 表，補本 §9；不動任何源碼/SVG/PDF/.text.md，不重渲染。
- **觀察項（不阻塞，留待後續修版）：**o1 — P7 金句末條「先選一件，其他的留到下次」法譯只譯前半；m3 — Q127 題幹歧義（未寫「一般票價」，VIP 7,880 可能誤導）。

## §10 Core build-11 sync (2026-12-06)

### Sync (core-zh-tw build 11 → zh-tw-fr)

- **同步員 / 時間：** zh-tw family sync，2026-12-06 UTC。同步記錄：`hidden_files/w50/scratch-zh-tw-sync-dec06/SYNC-LOG.md`（fr 一節）。
- **同步內容（27 處，`apply_sync.py` 全斷言通過）：**P2 天氣框填數（CWA 12月7–12日預報＋13日展望；框 396 → 492，標題去（待補），法語 gloss 重寫）；P4 賽果框填數（TPBL 12月2/4/5日賽果＋壁球決賽名單，11 項；框 300 → 896，「你呢？」框＋HBL 提醒下移，偏移 318 → 896，yy 行亦改——首輪 en 曾漏改該行，diff 審查時抓回）；P5 現場框填數（12月5日四場演出實況＋AAA 第一天得獎，5 項；框 350 → 731，標題去（待補），法語 gloss 重寫）；孤字修 `首度擴大為雙日` → `首度雙日`。12月6日晚間項（TPBL 兩場、壁球冠軍、阿信、AAA 第二天、CWA 17:00 更新）仍為待填行，待晚間填數＋同步。
- **渲染（全綠，2026-12-06 10:33–10:35 UTC）：**取鎖即得；內存門等約 18 分鐘（max 361MB 至 10:26，後峰值 593MB）；run.py TOTAL 150 rc=0；checks.py PASS；freeze 判定 PASS（新增 CJK 多重集 法:9/語:9/《:1/》:1，允差 法語 後 EMPTY；新增 Latin 511 = 法語講解層）；p8 150/150 CLEAN（keydiff=[]）；occlusion 0 flags；boxtitle 53 titles / 750 body lines / 0 DEFECT / 0 OBSERVE；spill_sweep **0 SPILL** / 166 OBSERVE；render.py + webpdf.py + export 皆 RC=0；pdf-checks OK（8 頁，逐頁最小字號 9.75pt，print/web 文字層多重集相同，pdftotext 121050 B = 121050 B）；SVG 核驗（vs 真實 build-10 基線 recon）：僅 p2/p4/p5 變，p1/p3/p6/p7/p8 字節相同。目檢 P2/P4/P5 卡片逐張通過（天氣／賽果／現場框已填、法語 gloss 在位、無溢出；「你呢？」框在賽果框之下）。
- **三產物（取代 build-10 版）：**見上「Delivered files」表（build-11 同步版）。
- **未動項（待 re-proofread / 後續 fix）：**round 2 觀察項 o1（P7 金句末條法譯只譯前半）、m3（Q127 題幹歧義，VIP 7,880 可能誤導）；12月6日晚間填數待晚間同步，填數後另走一輪確認。本同步的自檢 + 門禁 + 目檢已完成，產品零問題。
- **TO-FILL 3 框已填數（2026-12-06 build-11 同步）：**P2 本週天氣（CWA 12月7–12日預報＋13日展望）、P4 本週賽果（TPBL 12月2/4/5日賽果＋壁球決賽名單）、P5 現場與得獎（12月5日四場現場＋AAA 第一天得獎）皆已填入，三框無留空；僅剩 12月6日晚間項（TPBL 兩場、壁球冠軍、阿信 12月6日現場、AAA 第二天得獎、CWA 17:00 更新）為待填行，待晚間填數＋同步。（2026-12-06 補記：此條取代同步前舊寫法——舊寫法誤稱三框留空、無任何預寫數值，與同節上一行及產品本身矛盾，見 round-4 K2。）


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
- KIT line 117 ("TO-FILL 3 框已填數（2026-12-06 build-11 同步）") wording preserved verbatim. Round-2 observation o1 (P7 French gloss, still open) is NOT in this sync's scope and remains carried.
Gates (rendered 2026-12-07 02:18–02:19 UTC; logs in
`hidden_files/w50/scratch-zh-tw-sync12-dec06/`): run.py TOTAL 150 RC=0;
checks.py PASS; freeze diff --strict-cjk rc=1, adjudicated PASS (added CJK 4 {'法': 2, '語': 2});
p8 extract 150/150, compare CLEAN (keydiff=[]);
occlusion 0 flags (selftest OK); boxtitle 53 titles /
782 body lines / 0 DEFECT / 0 OBSERVE; spill 0 SPILL /
166 OBSERVE; render.py + webpdf.py + export rc=0; PDF checks
PASS (8 pages, min font 9.75pt both PDFs, pdftotext 121404 B =
121404 B, text multiset identical). SVG check vs true
pre-sync baseline (recon from pre-sync sources): changed p1-front, p2-life, p4-sport, p5-youth, p6-deep, p7-lang, p8-test;
p3-culture byte-identical. p6-deep changes because
the P6 「數字一覽」 box carries the Stray Kids ticket line (門票還在賣 wraps to
2 lines there; identical wrap in core build-12). Memory gate: free column
peaked 517MB during the wait; pipeline ran in ~1 min. This sync only —
NOT final; independent re-proof is the coordinator's separate dispatch.
## Reproducible build

Build code lives in `production/2026-w50/2026-w50-zh-tw-fr/` (bslib4.py, svglib.py, run.py, render.py, content12/34/56/7/8.py, checks.py, export_zhtw_textmd.py, assets/). Run with the toolkit venv, holding the w50 render lock (owner.txt/noclobber protocol, 5s poll, 20min cap; release only after verifying the owner is yours):

```
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-fr
~/workspace/weekly-git/tools/venv/bin/python run.py
~/workspace/weekly-git/tools/venv/bin/python checks.py
~/workspace/weekly-git/tools/venv/bin/python render.py
TMPDIR=<scratch> ~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-zh-tw-fr-web.pdf
~/workspace/weekly-git/tools/venv/bin/python export_zhtw_textmd.py svg 2026-w50-zh-tw-fr.text.md "VOL.7 · Traditional Chinese text · French explanations explanations"
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/boxtitle_check.py . --json-dir <scratch>/boxtitle-fr-cont
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/spill_sweep.py . --json-dir <scratch>/spill-fr-cont
~/workspace/weekly-git/tools/venv/bin/python <scratch>/run_gates.py fr
```

Outputs: 8 SVGs in `svg/`, 8 full-page PNGs in `cards/`, print PDF `Lucerna-VOL7-zh-tw-fr.pdf`, web PDF `Lucerna-VOL7-zh-tw-fr-web.pdf` (text layer via webpdf.py only), `2026-w50-zh-tw-fr.text.md`.

## Delivery note

- **Not committed, not pushed, no `lint --write`, no Discord** — per the fanout-A task. Insert/commit is the coordinator's step (`insert.py --bundle`).
- **Independent proofread round 1** for this edition is a separate dispatch (not done in this run); the builder's self-check + gates above are complete. No round-1 findings exist yet to record here.（2026-12-05 補記：round 1 與 round 2 均已完成，見 §9；round 2 結論為產品零問題、唯一阻塞 K1 即本次 KIT 修復。）

## 補記 — KIT 修復复核（2026-12-05）

本次只改 WEEKLY-KIT.md（K1 修復）；未改源碼/SVG/PDF/.text.md/報告，未渲染、未 commit、未 push、未 lint。
复核：KIT 所載全部 SHA/大小與盤上實測逐項比對——print `71cfdeb7…` 9,467,035 B ✓、web `0e00ab19…` 1,810,076 B ✓、text `d166291f…` 54,308 B ✓；SVG p1 `e636a730…` ✓、p2 `de687fab…` ✓、p3 `7469941d…` ✓、p4 `8d674635…` ✓、p5 `4f9c3274…` ✓、p6 `52dae55c…` ✓、p7 `e84d4ea9…` ✓、p8 `3cf8e0bc…` ✓。11/11 一致，零不一致。
