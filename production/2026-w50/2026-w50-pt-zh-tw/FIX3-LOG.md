# FIX3-LOG — 2026-w50-pt-zh-tw（M7：`.text.md` 匯出丟表格/時間線/目錄標籤格）

- 版：`2026-w50-pt-zh-tw`（pt 核心 × 繁體中文讀者），VOL.7，刊期 2026-12-07–2026-12-13
- 修復員：pt-zh-tw fix3，2026-12-01 UTC
- 依據：簡體版 `proofread-round3.md` §1 M7（中等 1 項，5 處子項；該報告已核實繁體版有完全相同的同類丟失）。印刷成品（print/web PDF）round3 零問題，問題只在交付物 `.text.md`；本次未動印品、未重渲染
- 紅線遵守：只在 `production/2026-w50/` 與 `hidden_files/w50/scratch-pt-zh-cn-fix3/` 內工作；未重渲染、未改 `.text.md` 以外任何版文件、未跑 insert.py、未 commit、未 push、未發 Discord、未跑 lint --write、未手改 index.json、未取渲染鎖；未直接 import 任何 `content*.py`（ regeneration 走 fix2 同款 `export_textmd_fix3.py`，`runpy` 執行版內 content 文件對 stub bslib4）；工作日誌均在 `hidden_files/w50/scratch-pt-zh-cn-fix3/`，未用 /tmp
- 簡體版同修：見 §6（兩版新舊 SHA/字節數/行數/diff）與 §3 各表末行；簡體版目錄另存一份內容相同的 `FIX3-LOG.md`（僅版名、SHA、圖注文字為簡體）

## 1. 根因（已核實，三條機理，同一導出器）

共享導出工具 `production/2026-w50/core-ko/textmd.py`（fix2 版）。先在 scratch 複現：對 fix2 後 `.text.md`（897 行，SHA `08e1adfb…`）逐項核對 M7 的 5 組——Pág. 0×、SEG 7/TER 8/SEX 18/DOM 13 0×、Sáb 28.11/Sáb 05.12 0×、31 AGO./DEZ./PLN 0×，而 print 文字層與 core-pt `.text.md` 均有。機理：

1. **準入丟格（a/b/d 三組）**：P1 目錄、P2 日歷、P4 賽程表、P6 時間線均以模塊級元組列表（`som`/`times`/`rows`/`steps`）存放、循環逐格印出，導出器只走模塊級記錄分支的 `is_prose(short_ok=True)`。短標籤格全被該測試攔下：`Pág. 2`（6 字 < 7）、徽章 `A2`/`B1`/`B2`/`todos`（無空格短串）、`SEG 7`（5 字）、`Sáb 28.11`（`á` 斷開 `[a-zA-Z]{3}`）、`Libertadores`/`Brasileirão`（單字無空格）、`31 AGO.`/`R$ 120`（數字開頭被 letter-led guard 攔）、`4,93%`/`2,3%`/`7,4%`/`DEZ.`（短、無空格）。診斷腳本 `diagnose.py` 逐一列出：`som` 丟 14/21、`times` 丟 4/8、`rows` 丟 6/24、`steps` 丟 6/12。
2. **全局去重吃格（c 組）**：通過準入的格（`Qua 02.12`、`Dom 06.12`、`Fórmula 1`）在全局 `seen` 裡只留首份——同一日期/賽事合法地標注多行（賽程表 8 行裡 `Brasileirão` ×3、`Fórmula 1` ×3、`Qua 02.12` ×2、`Dom 06.12` ×2），後出現的行被當重複丟掉。`Libertadores` 全文 11×（core 版 13×）即由此而来。
3. **斜槓守衛誤殺（e 組）**：P6 圖表 Fonte 行是 `p.para` 直接調用，本應被採集，但 `is_prose` 的 D7 守衛 `\S/\S` 把 `PLN 24/2026` 裡的 `4/2` 當成路徑（`assets/x` 類）整行拒掉。全版唯一數字夾斜槓串就是這一處（`grep "[0-9]/[0-9]" content*.py` 僅此一行）。

## 2. 修法（修共享工具本身，非手工貼補）

改 `production/2026-w50/core-ko/textmd.py`（fix2 的修復保留未動）：

- **`is_cell(s)`（新增）**：模塊級列表裡元組/列表行的每個字符串元素即一個已印出的標籤格——行結構本身就是“已印出”的證據，準入只用寬松測試（長度 ≥ 2 + 路徑/代碼守衛）。短標籤、單字格、數字開頭值至此全部準入。
- **按行保留（`collect()` 模塊級分支重構）**：列表值按頂層元素分行；元組/列表行走 `is_cell` 並標記 `is_cell=True`，去重循環裡與 `.ex`/`.match_set` 同理——每行保留一份，不進全局 `seen`（同一日期/賽事可合法標注多行）。非行元素（`semana`/`facts`/`doms` 整句）與 Dict 值保持 fix2 舊路（`is_prose(short_ok=True)` + 全局去重），不動。
- **`_path_slash(s)`（D7 守衛收緊）**：斜槓僅當字母貼著它時才算路徑（`assets/x`、`e/ou` 仍拒）；數字夾斜槓（`24/2026`、`1/2`）是印出的內容，放行。`is_prose` 與 `is_exercise_prose` 共用此守衛。
- 再生腳本 `scratch-pt-zh-cn-fix3/export_textmd_fix3.py`（fix2 腳本原樣複制，僅改頭注）：正文走修好的共享導出器 + `## Answers` 附錄走練習登記表（與 fix2 同款流程）。兩版再生命令與參數見 §6。
- 影響面核查：改動只放寬“行內格子”與“數字斜槓”兩處；其餘採集/去重邏輯逐行未動。再生後 diff 為純新增（§3），無刪行、無重複行。


## 3. M7 逐項核驗（`verify_fix3.py` → `verify_fix3.log`，140 PASS / 0 FAIL，兩版）

新 `.text.md` 兩版均為 **971 行**（舊 897 行；diff **+74 行、−0 行**，純新增 = 37 個恢復格 ×（行 + 空行）；無刪行）。以下行號兩版相同（兩版正文結構一致，僅講解層字形不同）。

### (a) P1 目錄 `Pág. N` + 難度徽章——7 行全部恢復

| 行 | 內容 | print |
|---|---|---|
| L81 / L85 | `Pág. 2` / `A2` | ✓（print `Pág.` 7×） |
| L87 / L91 | `Pág. 3` / `A2→B1` | ✓ |
| L93 / L97 | `Pág. 4` / `B1` | ✓ |
| L99 / L103 | `Pág. 5` / `B1` | ✓ |
| L105 / L109 | `Pág. 6` / `B2` | ✓ |
| L111 / L115 | `Pág. 7` / `A2→B2` | ✓ |
| L117 / L121 | `Pág. 8` / `todos` | ✓ |

順序與印品一致（頁碼—標題—徽章逐行交錯）。zh-tw 同。

### (b) P2 金錢日歷 4 個日期標籤——全部恢復

| 標籤 | 行號 | print |
|---|---|---|
| `SEG 7` | L209 | ✓ |
| `TER 8` | L213 | ✓ |
| `SEX 18` | L217 | ✓ |
| `DOM 13` | L221 | ✓ |

zh-tw 同（行號相同）。

### (c) P4 足球賽程表 10 格——全部恢復（另見 §5 注）

| 賽程行 | 恢復的格（行號） | .text.md 現計數 |
|---|---|---|
| 行 1 | `Sáb 28.11`（L401）、`Libertadores`（L403） | `Sáb 28.11` 1×；`Libertadores` 全文 11×→**12×** |
| 行 2 | `Brasileirão`（L409） | `Brasileirão` 全文 2×→**5×** |
| 行 3 | `Qua 02.12`（L413）、`Brasileirão`（L415） | `Qua 02.12` 1×→**2×** |
| 行 4 | `Qua 02.12`（L419）、`Brasileirão`（L421） | 同上 |
| 行 5 | `Sex 04.12`（L425，已在位）、`Fórmula 1`（L427，已在位 1 份） | — |
| 行 6 | `Sáb 05.12`（L431）、`Fórmula 1`（L433） | `Sáb 05.12` 0×→**1×**（純信息損失已補）；`Fórmula 1` 全文 4×→**6×** |
| 行 7 | `Dom 06.12`（L437）、`Fórmula 1`（L439） | `Dom 06.12` 1×→**2×** |
| 行 8 | `Dom 06.12`（L443）、`Copa do Brasil`（L445，已在位 1 份） | — |

10 格計數：`Sáb 28.11` ×1、`Libertadores` ×1、`Brasileirão` ×3、`Qua 02.12` 第 2 行 ×1、`Sáb 05.12` ×1、`Fórmula 1` ×2、`Dom 06.12` 第 2 行 ×1。zh-tw 同（行號相同）。

### (d) P6 時間線 6 個標籤——全部恢復

| 標籤 | 行號 | print |
|---|---|---|
| `31 AGO.` | L611 | ✓ |
| `4,93%` | L615 | ✓ |
| `2,3%` | L619 | ✓ |
| `R$ 120` | L623 | ✓ |
| `7,4%` | L627 | ✓ |
| `DEZ.` | L631 | ✓ |

zh-tw 同（行號相同）。注：全文計數 4,93% 2×→3×、2,3% 2×→3×、R$ 120 6×→7×、7,4% 5×→6×——正文句與練習題裡的同值不受影響，時間線標籤各 +1 份在位。

### (e) P6 圖表 Fonte 行（含 `PLN 24/2026`）——已恢復

- `.text.md` L647：`Fonte: projeto de Orçamento de 2027 (PLN 24/2026), enviado em 31 de agosto de 2026.`（`PLN` 全文 0×→**1×**；純信息損失已補）
- print 側同一行在位 ✓。zh-tw 同（L647）。

## 4. M6 回歸核驗（全部在位，計數與 FIX2-LOG 一致）

| 子項 | 新行號/計數 | FIX2-LOG 舊值 |
|---|---|---|
| `O TETRA` | L141，1×（行號因 TOC +28 行後移，內容不變） | L113，1× |
| `a taça` | 12×（P4 B 組 L469、P8 F 組 L913） | 12× |
| `a vela` | 14×（P8 F 組 L917） | 14× |
| 5 圖注 + 出處行 | L129、305、543、751、947（出處行隨行在位） | L101、269、487、677、873 |
| P7 金句頁碼標注 | 8 條順序 1/1/2/3/4/5/6/3（L793、799、805、811、817、823、829、835） | 同順序 |
| P4 B 組 4 詞 / P8 F 組 4 詞 | 齊全（`o rebaixamento`/`a rodada`/`o piloto`/`a taça`；`a taça`/`o 13º salário`/`a vela`/`o rebaixamento`） | 齊全 |
| 附錄 Answers | 150 條（L955 起），1–149 與 P8 SVG 答案鍵逐鍵一致（`p8.py extract` 比對，mismatches=[]），150 為寫作題注 `✓ …` | 同 |


## 5. 同機理附帶恢復與 core 版計數差異說明

- **圖表年份格（同機理，非 M7 列舉）**：P6 柱狀圖年份標籤 `2026`（L641）、`2027`（L643）隨同一修法恢復——二者是 `sal` 行的第 0 格，印品上有、core-pt `.text.md` 亦有（L701/705）。diff 裡除 M7 的 34 格 + Fonte 行 1 格外，僅此 2 格，無其他新增。
- **賽程表 `Copa do Brasil` 格**：未新增——該格在 fix2 版已以 1 份在位（L445，行 8 唯一出現），本次按行保留仍為 1 份，無重複。
- **`Libertadores` 12× vs core 版 13×**：差 1 份不是本版丟失。core 的第 13 份是 P7 金句 gloss `O tetra da Libertadores.`（core-pt `content7.py:116` 記錄第 2 元）；簡/繁版同一位置的 gloss 是講解層中文（`解放者杯第四冠。`/`解放者盃第四冠。`），印品亦無此葡語串。本版 12× = 印品文字層 12× = 源碼字面 12 處，齊全。
- **`Brasileirão` 5× / `Fórmula 1` 6× vs core 版 6×/7×**：各差 1 份，均不是本版丟失——core 多出的 1 份来自 core 獨有的行：`Brasileirão` 是 P7 金句 gloss `A última rodada do Brasileirão. (Página 4)`（簡/繁版同位置 gloss 為中文 `巴甲最後一輪。`）；`Fórmula 1` 是 core 獨有的詞匯邊欄行 `Nota — cair — … piloto — quem dirige o carro de Fórmula 1 …`（簡/繁版 `content34.py` 無此串；本版同義配對詞 `quem dirige o carro de Fórmula 1` 在 L477 在位）。本版計數 = 印品 = 源碼，齊全。
- **未修項**：round3 §2 兩項核心級問題（R3-n1 複仇者 17→16 日；core-pt `.text.md` 6 行錯配）按任務書不列為本版問題，本次未動，由填數輪統一處理。

## 6. 產物 SHA（fix3 未動印刷成品，print/web 與 FIX2-LOG 一致）

再生命令（`export_textmd_fix3.py`，`tools/venv/bin/python`）：

- cn：`export_textmd_fix3.py /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-zh-cn 2026-w50-pt-zh-cn "写作" "A Lucerna 葡萄牙语周报 VOL.7（2026-W50，2026年12月7–13日）"`（簡體版原命令，照錄）
- tw：`export_textmd_fix3.py /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-zh-tw 2026-w50-pt-zh-tw "寫作" "A Lucerna 葡萄牙語週報 VOL.7（2026-W50，2026年12月7–13日）"`

再生前舊版已備份至 `hidden_files/w50/scratch-pt-zh-cn-fix3/2026-w50-pt-zh-{cn,tw}.text.md.orig`。

| 文件 | 尺寸 | 行數 | SHA-256 |
|---|---|---|---|
| cn print `A-Lucerna-VOL7.pdf`（未變） | 15,370,112 B | — | `82101c28fbeaddc16dab87a2ac11d1adac573dafa49480e381f05cf2f578962f` |
| cn web `2026-w50-pt-zh-cn.web.pdf`（未變） | 1,415,084 B | — | `fa7775f09856cdd2dc32ae994bb41303ac31144d46d168d6c6233716a5587dc9` |
| cn `.text.md`（舊，fix2） | 36,097 B | 897 | `08e1adfb938ac777f19f8ec79a03e4bde4eb01d2ae06cbbb3122c84988cd6372` |
| cn `.text.md`（新，fix3） | 36,497 B | 971 | `46aebc3fde1fd198f50c208a127992dea1d8cfd057151f3237888d8888a5274a` |
| tw print `A-Lucerna-VOL7.pdf`（未變） | 15,427,810 B | — | `1688529fcbb7c35c1b4154760dc187d813e80d9a16f4b4bbf39f39dac3d57676` |
| tw web `2026-w50-pt-zh-tw.web.pdf`（未變） | 1,522,091 B | — | `c26e98223066dc262e467c60eb7e1ae826817a398c61ac331ebbf79742f8002a` |
| tw `.text.md`（舊，fix2） | 36,091 B | 897 | `3f04585868a024930f827dac80d63868834fcd9e7178ad40b34987d34d0c0cb0` |
| tw `.text.md`（新，fix3） | 36,491 B | 971 | `0a14101d41365a3f8d5e0c8a381765702e026b80ba6d845d6bd1bccd34623c47` |

兩版 diff 均為 **+74 行、−0 行**（純新增）；新增內容逐行核對見 §3–§5，無刪行、無重複行。zh-tw 版 M7 五組恢復計數與行號與簡體版完全相同（§3 各表；verify 日誌兩版各 70 PASS）。

## 7. 結論

M7 5 組子項（P1 目錄 7 行頁碼 + 徽章、P2 日歷 4 日期標籤、P4 賽程表 10 格、P6 時間線 6 標籤、P6 圖表 Fonte 行含 `PLN 24/2026`）逐項核驗全部恢復在位，`Sáb 05.12` 與 `PLN 24/2026` 兩處純信息損失已補；M6 全部回歸無回退；附錄 150 條與 P8 SVG 逐鍵一致；印刷成品未動。fix3 完成，待協調員按 SOP §8 安排第 4 輪全量校對（重點複核本日誌 §3 的 5 個子項 + M6 回歸）。
