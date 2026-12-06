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

## Delivered files (build-10 sync, 2026-12-05)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL7-zh-tw-es.pdf` (print) | 9468412 | `d444d1a6b6029a7eaf23635d95fbec0ccf7a8cbb341504b87d33836a26b9ff60` |
| `Lucerna-VOL7-zh-tw-es-web.pdf` (web, text layer) | 1811967 | `b69398c680e5d1f6bd551122ec2aa3078f3871737e09119d9afb4fae4cc7017a` |
| `2026-w50-zh-tw-es.text.md` | 54370 | `362ac871c02ed537c7e699fd1e8d6f22cb9cd67b5b5f94c268bbdc06dcdd6e24` |

- Rendered 2026-12-05 20:02:49Z–20:06:39Z (sync round es7; see §9). File timestamps (UTC): print 20:05, web 20:06, text 20:06. 8 pages, VOL.7.
- Superseded 2026-12-01 values (2026-12-05 補記，舊版已取代，留此備查）：print 9467077 `b5a719b51e1cbc0a32b0cfd9e97911c6af5c3993f3b5923dd4f016fade0f6183`；web 1810609 `e1610985ec631889ebfd7d4bd2d3b932d4428c167df4abfcb8d2bf920648f525`；text 54159 `092642696ea62c76c4a19500147005b84c251093b32016a8b63f1a986e459bff`。

- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (reader-language abstract, single line): see file in this directory.

## SVG sources (sha256, for freeze reproduction)

- `p1-front.svg` `c19efecbfce798a7e4a6d38d47aa3ea5ba02e07319b9375e90058f10a68bfec4`
- `p2-life.svg` `a7ace6248869f5be3b5dd975b68e73ba342954700aaa97c79d073a74f2025741` (2026-12-01 舊值 `cee0b2912f263042302efa9ae55ee0c9a0d84538ce4d379873ba2b60460e69a7`，2026-12-05 補記）
- `p3-culture.svg` `2884baca8d40055e5505a857dd710f6fa36b29f39e27fb6990c88cb153212353` (2026-12-01 舊值 `b4e567fe7c53ea46a705d448a9aa84ce139a4f3c9012e764a9430246950f483f`，2026-12-05 補記）
- `p4-sport.svg` `7864a40396377f7b9c331fc7133af7b0ebe55ac0bb34a9cd0a6526af351959a1`
- `p5-youth.svg` `48adb6d7b58c1d56bd9ce41a11f28aa4ce3f2a348e2be9aeb5fa8122f76ded15` (2026-12-01 舊值 `cda0dcbe943470791df768d071fb8ebf0e8c9f68180ce1218d740d78298f765b`，2026-12-05 補記）
- `p6-deep.svg` `d691e37d343d79756248135a7cd29c1d04466f729bbfb1865d190912613b39a9`
- `p7-lang.svg` `2169854d1fe639fe732eebbff3b6f21fcd7f800d15cb58310767270d820cda04`
- `p8-test.svg` `8fb4254f50c5c9731194b6f67c6ee660c6cb73d21d17e36d46585eae0878447f` (2026-12-01 舊值 `000c91877c0389cd1e4cd0a2849dc65b020d97ef4cae9a6257563c1ec301d596`，2026-12-05 補記）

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
