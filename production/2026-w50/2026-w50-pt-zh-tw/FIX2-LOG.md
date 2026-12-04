# FIX2-LOG — 2026-w50-pt-zh-tw（M6：`.text.md` 匯出丟內容）

- 版：`2026-w50-pt-zh-tw`（pt 核心 × 繁體中文讀者），VOL.7，刊期 2026-12-07–2026-12-13
- 收尾員：pt-zh fix2 收尾，2026-12-01 UTC
- 依據：簡體版 `proofread-round2.md` §1 M6（明確指出繁體版 `.text.md` 有完全相同的缺失，屬共享匯出工具的系統性缺口）；本版 round2 報告（`proofread-round2.md`）§0 產物核對舊版 `.text.md` 為 35,063 B、865 行。印刷成品（print/web PDF）round2 零問題，問題只在交付物 `.text.md`
- 紅線遵守：只做核驗與日誌；未重渲染、未改 `.text.md` 以外任何版文件、未跑 insert.py、未 commit、未 push、未發 Discord、未跑 lint --write、未手改 index.json、未取渲染鎖；未直接 import 任何 `content*.py`；工作日誌均在 `hidden_files/w50/scratch-pt-zh-fix2/`，未用 /tmp
- **本次絕不動 m1**：本版 round2 唯一問題 m1（ex.112 答案簡析措辭，`content7.py:59`）是另一個 fix2，待收尾後另派；本次未改 `content7.py`（mtime 仍為 2026-11-30 18:30）及任何源碼，m1 原樣留待後續處理

## 1. 修復經過（修復方已完成，本收尾只核驗）

- 根因：共享匯出工具 `production/2026-w50/core-ko/textmd.py` 的全域去重把後出現的配對詞（`a taça`、`a vela`）與金句頁碼標註當重複丟掉；圖注根本未被採集（見簡體版 round2 M6「根因」）。
- 修法：修共享匯出工具——`caption()` 隨正文匯出；模組級配對詞表與金句頁碼標註按調用點保留，不參與全域去重；短標題准入（修復腳本 `scratch-pt-zh-fix2/export_textmd_fix2.py` 頭註）。
- 兩版 `.text.md` 均於 2026-12-01 02:53 UTC 由修復方重生成（修復前舊版備份在 `scratch-pt-zh-fix2/2026-w50-pt-zh-tw.text.md.orig`，865 行）。
- 本收尾未動 `.text.md`，只核驗。

## 2. M6 逐項核驗（本收尾獨立重跑，`scratch-pt-zh-fix2/verify_fix2.py` → `verify_fix2-fix2closeout.log`，ALL PASS）

新 `.text.md`：**36,091 B，897 行**（舊 35,063 B，865 行；diff **+32 行、−0 行**，純新增）。計數：`O TETRA` 1×、`a taça` 12×、`a vela` 14×（舊版分別為 0×/10×/13×）。

### (a) 5 條圖注 + 出處行——全部恢復（.text.md 與 print 雙側核對）

| # | 圖注（.text.md 行號） | 出處行 | .text.md | print |
|---|---|---|---|---|
| 1 P1 | 巴西利亞馬內·加林查體育場（L101） | Foto: Luis Dantas / Wikimedia Commons — Domínio público | ✓ | ✓ |
| 2 P3 | 格拉德·范·洪特霍斯特《朝拜聖嬰》（1619–1620 年）（L269） | Pintura: Gerard van Honthorst / Wikimedia Commons — Domínio público | ✓ | ✓ |
| 3 P5 | 圖書館裡的學生（L487） | Foto: Gary Todd / Wikimedia Commons — CC0 | ✓ | ✓ |
| 4 P7 | 路易斯·德·卡蒙斯《盧濟塔尼亞人之歌》初版，里斯本，1572 年（L677） | Domínio público / Wikimedia Commons | ✓ | ✓ |
| 5 P8 | 聖保羅三月二十五日街，安東尼奧·費里尼奧繪（1894 年）（L873） | Pintura: Antonio Ferrigno / Wikimedia Commons — Domínio público | ✓ | ✓ |

源碼行佐證：版內 `gates.py`「images embedded + credits 5/5」PASS（SVG 層 5 處 `<image` + 出處串齊全），本收尾重跑 17/17（見 §3）。

### (b) 兩組配對題缺詞——全部恢復

| 組 | 恢復的詞（.text.md 行號） | .text.md 詞數 | print 對照 |
|---|---|---|---|
| P4 B 組（52–55） | `a taça`（L413） | 4 詞齊全（o rebaixamento / a rodada / o piloto / a taça） | `55. a taça` ✓ |
| P8 F 組（141–144） | `a taça`（L839）、`a vela`（L843） | 4 詞齊全（a taça / o 13º salário / a vela / o rebaixamento） | `141. a taça`、`143. a vela` ✓ |

答案附錄未動：150 條，1–149 與 P8 SVG 答案鍵逐鍵一致，150 為寫作題注（見 verify_fix2.log「appendix 1-149 keys == P8 SVG keys」PASS）。

### (c) P7 金句缺 2 處頁碼標註——全部恢復

金句區 8 條頁碼標註順序為 `1 / 1 / 2 / 3 / 4 / 5 / 6 / 3`（.text.md L719/725/737/761 等行），與 print 一致；其中恢復的兩處：

| 金句 | 恢復的標註（.text.md 行號） |
|---|---|
| 第 2 條 «o Palmeiras venceu o Estudiantes por 1 a 0» | `(Página 1)`（L725） |
| 第 8 條 «A árvore do Ibirapuera tem 57 metros» | `(Página 3)`（L761） |

print 側：`(Página 1)` ×2、`(Página 3)` ×2，計數一致。

### (d) P1 快訊缺 `O TETRA` 小標題——已恢復

`.text.md` L113 `O TETRA`（1×），print 側 1×；`EM POUCAS PALAVRAS` 第一項小標題齊全。

## 3. 門禁唯讀重跑（現盤 PDF/SVG，未重渲染；日誌在 `scratch-pt-zh-fix2/`）

| 門禁 | 結果 | 日誌 |
|---|---|---|
| `gates.py`（版內） | **17/17 PASS**，FAILURES: none | `gates-fix2-tw.log` |
| `tools/p8.py compare`（與 core-pt 比對） | **CLEAN**，150/150 noted，missing=[]，extra=0，keydiff=[] | `p8-compare-fix2-tw.log` / `.json` |
| `tools/occlusion_audit.py` | **0 flags**（自檢陽性對照通過，六類全觸發） | `occlusion-fix2-tw.log` / `.json` |
| `tools/freeze.py baseline` | **8/8** SVGs byte-identical | `freeze-baseline-fix2.log`（與簡體版共用一次重建） |
| `tools/freeze.py diff` | exit 0；新增 CJK **2935** 字（與 fix1 後數值一致）；新增 Latin 299 串（round2 已裁定：全部為講解層碎片，無新增葡語正文句） | `freeze-diff-fix2-tw.log` / `.json` |
| print/web 文字層一致 | 逐字相同（`cmp` 一致，各 102,674 B）；各 8 頁；TO-FILL 各 12 處 | `print-fix2-2026-w50-pt-zh-tw.txt` / `web-fix2-2026-w50-pt-zh-tw.txt` |
| P8 最小字號（PyMuPDF，web P8） | **10.125 pt**（≥ SOP §1.1 讓步下限 9.75 pt；最大 34.5 pt） | `p8fontsize-fix2.log` |
| 溢出掃查 `sweep_r2.py` | **0 flags** | `sweep-fix2-tw.log` |

## 4. 產物 SHA（fix2 未動印刷成品，print/web 與 KIT §3 一致）

| 文件 | 尺寸 | SHA-256 |
|---|---|---|
| print `A-Lucerna-VOL7.pdf` | 15,427,810 B（2026-11-30 21:24 UTC，fix1 版，未變） | `1688529fcbb7c35c1b4154760dc187d813e80d9a16f4b4bbf39f39dac3d57676` |
| web `2026-w50-pt-zh-tw.web.pdf` | 1,522,091 B（2026-11-30 23:27 UTC，fix1 版，未變） | `c26e98223066dc262e467c60eb7e1ae826817a398c61ac331ebbf79742f8002a` |
| `.text.md`（舊，865 行） | 35,063 B | `2353e53733a038664a7eee587cc06a2202a3f66abcf46bbe414638b86301f142` |
| `.text.md`（新，897 行，02:53 UTC） | 36,091 B | `3f04585868a024930f827dac80d63868834fcd9e7178ad40b34987d34d0c0cb0` |

## 5. 結論

M6 4 處子項（5 圖注 + 出處、3 配對詞、2 金句頁碼、`O TETRA`）逐項核驗全部恢復；門禁 8 項全部重跑通過；印刷成品未動。fix2（M6）收尾完成，待協調員按 SOP §8 安排第 3 輪全量校對（.text.md 再生不觸動印刷成品，重校以 .text.md 核對 + 門禁重跑為主）。**另注意：本版 round2 m1（ex.112 簡析措辭）本次未修，待另派 fix2——已於同日 08:53–11:05 UTC 由 m1 fix2 修復並收尾，見下文 §6–§7。**

---

## 6. m1 fix2（ex.112 答案簡析措辭，2026-12-01 08:53–11:05 UTC）——本追補

- 依據：本版 round2 唯一輕微問題 m1（`proofread-round2.md`）：ex.112 答案簡析「«quando» + 未來式 → 虛擬式未來式 «levantar»」與同組 ex.109–111 寫法不一致且「未來式」不精確；答案鍵 **B levantar 本身正確**。本追補即上文 §5 末「待另派 fix2」的那一項。
- 紅線遵守：只改本版與 `hidden_files/w50/scratch-pt-zh-tw-fix2/`；未改其他版、其他周；未 git add/commit/push、未跑 insert.py、未跑 lint --write、未手改 index.json；未直接 import 任何 `content*.py`（重建走版內 `run.py`）；Python 一律 `tools/venv/bin/python`；工作日誌均在 `scratch-pt-zh-tw-fix2/`，未用 /tmp；未動 M6/M7/M8 匯出器（只核驗 .text.md，不重做匯出）。
- 改動（僅一處，`content7.py:59`，mtime 2026-12-01 05:24 UTC）：
  - 舊：「`«quando» + 未來式 → 虛擬式未來式 «levantar»`」
  - 新：「`«quando» + 虛擬式未來式：levantar`」——與 ex.109「`«quando» + 虛擬式未來式：chegar`」、ex.110「`«se» + 虛擬式未來式：ganhar`」、ex.111「`«quem» + 虛擬式未來式：tiver`」同式；答案鍵仍為 `B`。
- 重渲染（修復方執行，`render-fix2m1b.log`）：渲染鎖 08:53:00Z 取鎖（`pt-zh-tw-fix2-m1`，pid 35771，兩次排隊等待後取到：cycle 1 讓給 `zh-cn-b-fix1-it`、cycle 2 讓給 `fr-ru-fix1`），`run.py` TOTAL **150**（A2 48 / B1 71 / B2 31，`ALL DONE`）、P8 練習結束 y=859.4、P8 答案結束 y=2413（與 fix1 相同），`render.py` + `webpdf.py`，`RENDER OK`，鎖已校驗釋放（11:05 UTC 核查：鎖現由 `es-pt-fix2` 持有，與本版無關，不碰）。

### (a) m1 三側核驗（本收尾獨立重跑，`verify_fix2m1b.py` → `verify-fix2m1b.log`，25 PASS / 0 FAIL）

| 側 | 新簡析「«quando» + 虛擬式未來式：levantar」 | 舊措辭「未來式 →」 | 備註 |
|---|---|---|---|
| print 文字層（`A-Lucerna-VOL7.pdf`，`print-fix2m1.txt`） | 1×（P8，`112. B — «quando» + 虛擬式未來式：levantar`） | 0× | ex.109–111 簡析各 1×，四條同式 ✓ |
| web 文字層（`2026-w50-pt-zh-tw.web.pdf`，`web-fix2m1.txt`） | 1× | 0× | 與 print 文字層逐字節相同（`cmp` 一致，各 102,658 B） |
| SVG（`svg/p8-avaliacao.svg`，字體分 run 合併後計） | 1×（`112. B — «quando» + …`） | 0× | ex.109–111 簡析各 1×；P7 題面只含題幹（`«Quando ___ a taça, o Maracanã canta.»`），答案簡析按設計只在 P8（ex.109–111 在 P7 亦無簡析，同式） |
| `.text.md` | 附錄 `112. B` 鍵正確；P7 題幹在位（L757） | 0× | 附錄按設計只給鍵、無簡析（見 FIX4-LOG §3），故 m1 不改 `.text.md` 內容：SHA 仍為 fix4 值 `f64eeb6d…`（37,009 B，979 行），正確未變 |

### (b) 門禁全量重跑（現盤 PDF/SVG，未重渲染；日誌在 `scratch-pt-zh-tw-fix2/`）

| 門禁 | 結果 | 日誌 |
|---|---|---|
| `gates.py`（版內） | **17/17 PASS**，FAILURES: none | `gates-fix2m1.log` |
| `tools/p8.py compare`（與 core-pt 比對） | **CLEAN**，150/150 noted，missing=[]，extra=0，keydiff=[] | `p8-compare-fix2m1.log` / `p8-compare-fix2m1.json`（08:09 的 `p8-compare-m1.json` 同結果） |
| `tools/occlusion_audit.py` | **0 flags**（自檢陽性對照通過，六類 BOXTITLE/COVER/EDGE/FOOTER/LINEX/TEXTX 全觸發） | `occlusion-fix2m1.log` / `.json` |
| `tools/boxtitle_check.py` | **0 DEFECT / 0 OBSERVE / 0 marginal**（29 titles，282 body lines） | `boxtitle-fix2m1.log` / `boxtitle-json/` |
| `tools/freeze.py baseline` | **8/8** SVGs byte-identical（核心重建一致） | `freeze-baseline-fix2m1.log` / `freeze-baseline-fix2m1/` |
| `tools/freeze.py diff` | exit 0；新增 CJK **2933**（見 (c) 解釋）；新增 Latin 299 串（與 fix1 後數值一致，全部為講解層碎片，無新增葡語正文句） | `freeze-diff-fix2m1.log` / `.json` |
| `check_final50.py` | **PASS**：各 8 頁，各版詞數相同（855/837/751/872/905/826/692/1745），multiset 相同，TO-FILL 12/12，P8 最小 **10.125 pt** | `check-final50-fix2m1.log` |
| 溢出掃查 `sweep_fix2m1.py` | **0 flags** | `sweep-fix2m1.log` |
| `check_edition.py`（修復方 08:09 跑） | **PASS**（CJK 全在表/家具/核心範圍內；繁體版無簡體專用字） | `check-edition-m1.log` |

### (c) freeze diff 新增 CJK 2933（較 fix1 後 2935 減 2）的解釋

減 2 恰為 m1 一處改動所致，用 `freeze.py` 自身的 `CJK_RE`（`[\u2e80-\u9fff\u3040-\u30ff\uac00-\ud7af\uff00-\uffef]`）逐字驗算：舊簡析含 CJK 9 字（`未來式` 3 + `虛擬式未來式` 6），新簡析含 CJK 7 字（`虛擬式未來式` 6 + 全形冒號 `：` 1），差 −2；2935 − 2 = **2933**，與實測一致。P8 單版新增 CJK 1531；其餘 7 版數值與 fix1 後一致，無其他 CJK 變動；新增 Latin 299 串與 fix1 後相同。

### (d) 產物 SHA（m1 重渲染後，.text.md 未變）

| 文件 | 尺寸 | SHA-256 |
|---|---|---|
| print `A-Lucerna-VOL7.pdf`（2026-12-01 08:56 UTC，m1 版） | 15,427,800 B | `2c34488dfb0bbd2959d061593e9f9c7193205595c2acc250fdde0d5d81b852bc` |
| web `2026-w50-pt-zh-tw.web.pdf`（2026-12-01 08:57 UTC，m1 版） | 1,522,079 B | `7a479721e8eb522a4fdf42085bb9792ac0db0142b8fe77b04b701f0b8c9a72c5` |
| `.text.md`（fix4 版，未變，979 行） | 37,009 B | `f64eeb6d52470bd971e57eb18de03cb8b5cab1530e39a1c49e47a2bd9956cbd4` |
| print（舊，fix1 版，已作廢） | 15,427,810 B | `1688529fcbb7c35c1b4154760dc187d813e80d9a16f4b4bbf39f39dac3d57676` |
| web（舊，fix1 版，已作廢） | 1,522,091 B | `c26e98223066dc262e467c60eb7e1ae826817a398c61ac331ebbf79742f8002a` |

註：`scratch-pt-zh-tw-fix2/2026-w50-pt-zh-tw.text.md.fix2-m1-pre`（36,091 B，08:10）是 m1 工作開始時備份的 fix2 時代舊版 `.text.md`（897 行），非 fix4 版；現盤 `.text.md` 以 §(d) SHA 為準。

## 7. 結論（m1 fix2）

m1（ex.112 答案簡析措辭）已在 print 文字層、web 文字層、P8 SVG 三側落地，ex.109–112 四條簡析現為同一寫法，答案鍵 B levantar 未變；`.text.md` 按設計不受影響（附錄只給鍵），SHA 與 fix4 一致；全部 9 項門禁重跑通過。**修完不等於定稿**：round3 由協調員另派（SOP §8 全量校對）。
