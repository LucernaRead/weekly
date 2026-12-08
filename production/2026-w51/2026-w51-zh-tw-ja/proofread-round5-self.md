# W51 2026-w51-zh-tw-ja Build 9 — 自校對報告 Round 5 (self)

- 版本：build 9（Hi-Life 10 股機制 cascade fix + KIT §5 MCQ key balance 修正，基於 build 8；build 8 經 round 4 獨立校對 NOT FINAL，2 issues）
- 校對者：cascade fix agent（自校對；獨立校對為協調員另派）
- 範圍：SOP §8 全輪自校對，從頭重驗；重點為 round 4 的兩個 issues
- 校對方式：不 commit / push / lint / Discord；只改本版文件（見 FIX-LOG build 9）

## 0. 結論先行

**Verdict: SELF-PROOFREAD PASS — 0 issues.** Round 4 的兩個 issues 均已修復並驗證；其餘全部重驗通過（SHA、兩處 build 8 修復、冬至、D2、全部 gate、150 題 key、算術、8 張卡片目檢）。

---

## 1. Issue 1 — KIT §5 MCQ key balance 已修正（文件性）

- `WEEKLY-KIT.md` MCQ 行現為 **A 27 / B 25 / C 27**（原 A 27 / B 27 / C 25）。
- 獨立重數：直接解析全部 `content*.py` 的 `ex()` 單選/完形單選 key（79 題）：A 27 / B 25 / C 27；分檔 content12 A4/B5/C3、content34 A5/B6/C5、content56 A6/B5/C7、content7 A2/B2/C2、content8 A10/B7/C10。與 round 4 的 registry 重數一致，與 core build 9/10 的 KIT 一致。
- 無讀者面影響；數字已改，無其他 KIT 數字受影響（題量 150、題型分布不變）。

## 2. Issue 2 — Hi-Life 10 股機制已修正（讀者面事實錯誤）

來源再驗（本輪獨立查證，不只信簡報）：applealmond.com/posts/334947（2026-12-08 刊）——第一重登錄序號抽：台積電股票 1 張（2 名）+ 現金 10,000 元（20 名），登錄 2026/12/9–2027/2/17，2027/2/19 15:00 統一抽出；第二重開卡立即抽：台積電股票 10 股（300 名），「與登錄序號抽出的整張台積電股票是不同獎項」，開卡即揭曉、無須登錄、與 2 月 19 日無關。CTEE 2026-12-03、blocktempo、marketersgo、vocus 均 corroborate 此一區分。

### 2.1 三處修正（對照 core build 10，round-8 proofread FINAL）

| 位置 | Build 8（錯） | Build 9（對） |
|---|---|---|
| `content56.py:32` para | 登錄序號可以抽 1 張及 10 股（300 名） | 登錄序號抽台積電股票 1 張（2 名，約 231 萬元）及現金 1 萬元（20 名），2027 年 2 月 19 日開獎；開卡立即抽台積電股票 10 股（300 名），當場揭曉。 |
| `content56.py:34` gloss | シリアル番号を登録すると 1 株と 10 株が当たる。抽選は 2027 年 2 月 19 日。 | シリアル番号を登録すると台積電株 1 株（2 名）と現金 1 万元（20 名）が当たる。抽選は 2027 年 2 月 19 日。カードを開くとすぐに台積電株 10 株（300 名）が当たる。 |
| `content56.py:121–129` fiche | 二獎：台積電 10 股，300 名／開獎：2027 年 2 月 19 日（5 行，box 470） | 頭獎：台積電股票 1 張，2 名／現金獎：1 萬元，20 名／二獎：台積電 10 股，300 名，開卡立即抽／登錄抽開獎：2027 年 2 月 19 日（6 行，box 470→570，與 core build 10 同高） |

- Para 與 fiche 行與 core build 10 **逐字相同**（程式比對驗證）；gloss 為日文對譯，機制切分與 core 一致。
- 舊錯字串已清零（全版 `.py` 來源）：「登錄序號可以抽」0×、「及 10 股（300 名）」0×、「と 10 株（300 名）が当たる」0×、「二獎：台積電 10 股，300 名」（無後綴）0×、「開獎：2027 年 2 月 19 日」0×。
- 計數（text.md 匯出，`tr -d '\n'` 後）：現金 1 萬元 ×1、現金 1 万元 ×1、登錄抽開獎：2027 年 2 月 19 日 ×1、開卡立即抽台積電股票 10 股（300 名），當場揭曉 ×1、カードを開くとすぐに台積電株 10 株（300 名）が当たる ×1。兩份 PDF 文字層：登錄抽開獎 ×1、開卡立即抽 ×1（註：print PDF 的「現金 1 萬元」以 `-layout` 計為 0，係換行切在「及現／金 1 萬元」之間——fiche 行「現金獎：1 萬元，20 名」在兩份 PDF 第 512 行完整存在，卡片目檢亦清晰可見；非缺字）。
- Fiche 下方日文灰字行（「福袋：249 元、10 万袋。頭賞は台積電株 1 株（2 名）。抽選は 2027 年 2 月 19 日。」）未改：它只提頭獎與 2 月 19 日登錄抽開獎，未重複此錯誤；與 core build 10 未改其英文灰字行（"Draw Feb 19, 2027."）一致。

### 2.2 未受影響的題目（已驗證，不須改）

- **Ex. 70**（P5 B1 單選「福袋頭獎是什麼？」）：key **C** 台積電股票 1 張不變；選項 A「10 股台積電」仍為有效干擾項（10 股是真實獎品但非頭獎），B「10 萬元」金額亦非真實獎額，仍為有效干擾項。
- **Ex. 76**（P5 B1 完成句子「福袋 2027 年___開獎。」）：key **2 月 19 日**不變（登錄抽獎確為 2 月 19 日開獎）；`content56.py:68` note「福袋の抽選は 2027 年 2 月 19 日。」未動。
- **Para :33**（序號登錄 12 月 9 日到 2027 年 2 月 17 日，2027 年 2 月 19 日開獎）未動；P8 相關 key（完形單選 231 元錯、單選限量十萬袋、填空 249）均不涉 10 股機制，未動。

### 2.3 P5 cascade lesson — 日文 notes/gloss 全版 grep

Grepped 全部 `content*.py` 的日文 notes/gloss 找 10 股機制、Hi-Life 日期、冬至、黑面琵鷺：

- 10 股機制載體只有上述三處（para、gloss、fiche）+ ex. 70 選項 A（干擾項，正確保留）+ P7 金句「福袋一袋 249 元，頭獎是台積電股票」（標題引用，無機制表述，正確）。P8 福袋三題（完形 231 元、單選限量、填空 249）無機制表述。**無其他 stale 日文表述。**
- Hi-Life 日期：開賣 12 月 1 日 ×3（para、gloss、fiche）、登錄 12 月 9 日–2 月 17 日、開獎 2 月 19 日，均正確；WTT 12 月 9 日（`content34.py:160`）是另一正確事實，未動。
- 冬至、黑面琵鷺見 §3。

## 3. 三處 earlier core fixes 驗證 intact

- **冬至 12 月 22 日**：`content7.py:141` 仍為「冬至 12 月 22 日、平安夜 8 年最大滿月 12 月 24 日」；全版 `.py`/`.md`/`.txt` 來源 grep `12月21日` 0×；text.md 匯出「冬至 12 月 22 日」×1。**平安夜滿月 12 月 24 日未動**（正確）。
- **Hi-Life 福袋 12 月 1 日開賣**：text.md「12 月 1 日開賣」×1；「12 月 9 日開賣」0×。
- **黑面琵鷺四分之一**：text.md「四分之一」×5、「三分之一」恰好 ×2（兩個 MCQ 干擾項：P6 ex. 90 選項 B、P8 ex. 128 選項 B）；日文「約 4 分の 1」×4、「3 分の 1」0×。P6 para/gloss/fiche、ex. 90 key C、ex. 97 fill-in key、P8 ex. 128 key C 均未動。
- **Build 6 D2 修復**：legend ✓ ink 止於 x=1716、`=` 起於 x=1731，閾值 150 時 15 px、180/200 時 14 px 間隙（見 §5）；P2 50 嵐段尾「都已經漲過了。」、P3 段尾「年底最密集的一週。」（SVG 座標已驗，見 FIX-LOG build 9）。

## 4. SHA / 尺寸 — build 9

| 檔案 | 大小 | SHA-256 |
|---|---|---|
| Print PDF `Lucerna-VOL8-zh-tw-ja.pdf` | 14,841,656 B | `5432e7ea527720975bc42bcb30966097b911745ad335fcd06fe254e4a1538dd1` |
| Web PDF `Lucerna-VOL8-zh-tw-ja-web.pdf` | 2,596,140 B | `d16483d5c17cd9d9965100780666b36d51cdafdc65784a968089d89d50e79bb6` |
| text.md `2026-w51-zh-tw-ja.text.md` | 61,302 B | `cf2ab1a11b8ba0c90afcd88d499df47bdb3faf950e90f350f9057c70408acad6` |
| ABSTRACT.txt | 351 B | `3f0a41b7fc59a0070af9c8ed4e002a6c7c7252bce76e931a311d3d676d724267`（未變） |

- 8 個 SVG hash：僅 p5 變動（`cc2f4183ec9b95b511e586ec9515e2537b1464f20e931ab083770ab66acac144`，原 `f43df9dc…`）；p1–p4/p6–p8 byte-identical（hash 見 KIT §5）。Render 後 hash 不變。
- Cards：僅 p5 變動（1,457,163 B，原 1,413,797）；p1–p4/p6–p8 byte-identical sizes。
- 兩份 PDF 皆 8 頁、1462.5×2025 pt；`pdftotext -layout` 輸出 byte-identical（98,120 bytes 各，原 97,446——增長來自 P5 新增長文）。

## 5. 全部 Gate — 本輪從頭重跑，全部通過

- **run.py**：TOTAL **150**（A2 44 / B1 74 / B2 32；各頁 10/18/18/18/18/18/12/38；題型 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1）；0 FLOW OVERFLOW / HEAD TOO WIDE。P5-main ends y=2011（bottom 2560）。Log：`run-build9.log`。
- **checks.py**：本版**有** checks.py，已跑，**PASS** rc=0（8 個短語各 2×；SIMP_ONLY_HITS []；chart dots exact）。Log：`checks-build9.log`。
- **freeze.py baseline**：**8/8 SVG byte-identical**（由來源重現）；core SVG 未變。Log：`freeze-baseline9.log`。
- **freeze.py diff vs core build 10**（`--strict-cjk`）：rc=1（日文 fan-out 預期），adjudicated PASS — 新增 CJK 4,366 字（build 8：4,352；+14 為新 gloss 的日文：現金 1 万元、カードを開くとすぐに…等）；新增 Latin 37 條（與 build 8 相同）；kana-dominated。JSON：`freeze-diff9.json`。
- **SVG hash diff vs build 8**：僅 p5 變動；p1–p4/p6–p8 byte-identical。
- **p8.py extract**：**150/150**；與 core build 10（`core-zh-tw/svg/p8-test.svg`）比對：**CLEAN，missing=[]，extra_count=0，keydiff=[]**。
- **occlusion_audit.py**：selftest OK，**0 flags**。
- **boxtitle_check.py**：24 titles、1,100 body lines（原 1,091；+9 為 P5 新增長文），**0 DEFECT、0 OBSERVE、0 marginal**。
- **spill_sweep.py**：42 boxes、157 candidates，**0 SPILL、157 OBSERVE**（原 161；delta 全為 P5 重排：para 增長推後「話題性更強。」637.9→710.8、gloss 重排、讀懂了嗎 head 1152.3→1277.5；其餘頁 OBSERVE 集合不變——正規化後逐項比對 round 4 集合，差異僅 P5 區）。
- **D2 scan**（沿用 round-4 的 `d2_scan_r4.py`）：586 組 intended-space pairs；12 flags（round 4：11 flags）。11 個與 round 4 完全相同（4 個 gap-0 P8 flags + 7 個 NOINK，皆為 round 4 已裁決的量測假象）。**新增 1 個**：`('p5-youth', 1903.5, 'A. ', '啟德雙子匯', 'NOINK')`——ex. 67 選項重排後落入掃描窗；已用卡片像素實測裁決：'A.' ink 止於 x=593、'啟' ink 起於 x=601，閾值 150/180/200 皆為 **7 px 真實間隙**，非缺陷（同 round 4 NOINK 裁決類別；裁切圖 `crop-p5-d2-1903.png`）。
- **D2 legend**：✓ ink 止於 x=1716、`=` 起於 x=1731（閾值 150：15 px；180/200：14 px）。
- **P8 最後 baseline**（由 PDF span origins 實測，非 flow cursor）：最後 key y 2557.28 px × 0.75 = **1917.96 pt**；footer baseline 1968 pt；**餘量 50.04 pt**（與 build 7/8 完全相同）。字體最小值 [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75]；0 spans 低於 9.75 pt。
- **Render**（lock 內，見 §6）：render.py RC=0；webpdf.py RC=0（WROTE 2,596,140 bytes, 54,654 text bytes）；export RC=0。

## 6. Render lock

- 13:04:13Z claimed（agent `fix-zh-tw-ja-10share-dec08`，holder pid 37178，一個存活的 sleeper；可用記憶體 886 MB ≥ 500 MB）。等候期間鎖先後由 `fix-zh-tw-ru-10share-dec08`（rendering）、`cascade-zh-tw-pt-b7-dec08`、`fix-zh-tw-nl-10share-dec08`（rendering）持有；從未碰他人鎖。等候驅動曾因 owner.txt 格式（`pid=NNNN` vs `pid NNNN`）停掉一次，已修復解析後重起——該驅動只做 polling，未持有鎖。
- Render 鏈（render.py + webpdf.py + export + SHA + P8 baseline + D2 measure）13:04:33–13:05:50Z 跑完；13:05:50Z 驗 owner.txt 仍為 pid 37178 後釋放。13:05:51Z 鎖即由 `fix-zh-tw-en-10share-dec08`（pid 44135）接手——我的釋放有效。

## 7. 全文通讀 — diff round + 卡片目檢

- `.text.md` diff vs build 8（`diff-textmd-8-9.txt`）：**僅** P5 三處改動（para 重排、gloss 重排、fiche 新增現金獎行 + 二獎後綴 + 登錄抽開獎改名）；無其他文字變動。
- Spot-verified while reading：ex. 70 key C、ex. 76 key 2月19日、ex. 90 key C、ex. 128 key C、ex. 96 key 8、ex. 114 key A、ex. 134 key 20；算術 249+249=498、10×5=50、500−400=100；TO-FILL ×1（P2 weather box）；無內部標籤。
- 8 張渲染卡片逐張看過（見 §8）。

## 8. 8 張渲染卡片 — 逐張目檢通過

`cards/*.png`（1950×2700）全數看過，無溢出、重疊、截斷、頁尾侵入：

- **P1**：乾淨，未變（byte-identical）。
- **P2**：乾淨，未變；50 嵐段尾「都已經漲過了。」、TO-FILL 天氣盒完整。
- **P3**：乾淨，未變；莫內圖說完整。
- **P4**：乾淨，未變；時間軸完整。
- **P5**：**修正處逐字可見**——para「登錄序號抽台積電股票 1 張（2 名，約 231 萬元）及現金 1 萬元（20 名），2027 年 2 月 19 日開獎；開卡立即抽台積電股票 10 股（300 名），當場揭曉。」；gloss「シリアル番号を登録すると台積電株 1 株（2 名）と現金 1 万元（20 名）が当たる。抽選は 2027 年 2 月 19 日。カードを開くとすぐに台積電株 10 株（300 名）が当たる。」；fiche 六行「開賣：12 月 1 日」「限量：10 萬袋」「頭獎：台積電股票 1 張，2 名」「現金獎：1 萬元，20 名」「二獎：台積電 10 股，300 名，開卡立即抽」「登錄抽開獎：2027 年 2 月 19 日」，加大後的 fiche 盒下方留白充足、無溢出；ex. 67 選項「A. 啟德雙子匯」間隙清晰；習題 65–82 齊全。版式乾淨。
- **P6**：乾淨；黑面琵鷺「全球約四分之一」✓、ex. 90 選項 B「三分之一」仍為干擾項、時間軸完整。
- **P7**：乾淨；下期預告「冬至 12 月 22 日、平安夜 8 年最大滿月 12 月 24 日」✓；金句「福袋一袋 249 元，頭獎是台積電股票」為標題引用、無機制表述 ✓。
- **P8**：乾淨；legend「注釈はすべて日本語 ✓ = 作文のモデル」間隙清晰；keys `70. C` / `76. 2月19日` / `90. C` / `128. C` / `97. 四` 皆正確；keys 在頁尾之上、餘量充足。

## 9. Scratch 與可重現性

本輪全部 log 與中間檔存於 `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-zh-tw-ja-10share-dec08/`：`run-build9.log`、`checks-build9.log`、`freeze-baseline9/`、`freeze-baseline9.log`、`freeze-diff9.json` / `freeze-diff9.log`、`p8-extract9.log`、`p8-compare9.log`、`occlusion9.log`、`boxtitle9.log`、`spill9.log` / `spill9-obs.txt` / `spill9-obs-norm.txt` / `spill-r4-obs-norm.txt`、`d2-scan9.log` / `d2_scan_r4.py`、`d2-measure9.log`、`p8-baseline9.log`、`render-build9.log`、`webpdf-build9.log`、`export-build9.log`、`render-driver9.log`、`wait_claim_lock.sh` / `wait_claim_lock.log`、`locked_render_driver.sh`、`svg-hashes-build8.txt` / `svg-hashes-build9.txt` / `svg-hashes-after-render.txt`、`shas-build9.txt`、`textmd-build9.md`、`diff-textmd-8-9.txt`、`print9.txt` / `web9.txt`、`crop-p5-d2-1903.png`、`d2_measure.py`、`p8_baseline.py`。

**Verdict: SELF-PROOFREAD PASS — 0 issues.**
