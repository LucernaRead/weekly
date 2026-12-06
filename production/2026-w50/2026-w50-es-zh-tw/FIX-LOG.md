# FIX-LOG — 2026-w50-es-zh-tw · round3 T1/T2 `.text.md` 換位修復

- **版**：`production/2026-w50/2026-w50-es-zh-tw/`（西班牙語目標 × 繁體中文讀者）
- **日期**：2026-12-01
- **依據**：`proofread-round3.md` §二 T1/T2；SOP（本地 commit 1462daca）
- **修復員**：textmd fix（僅修 `.text.md`，未重渲染、未取渲染鎖、未動 SVG/PDF/卡片/其他版）

## 問題

sync-C 輪換用 `scratch-es/extract_text2_w50.py` 重導 `.text.md` 時引入的兩處換位，
僅影響 `.text.md`（SVG、print/web PDF、渲染卡 8 頁全部正確）：

| # | 內容 | 舊位置（已發 `.text.md`） | 正確位置 |
|---|---|---|---|
| T1 | `16輪十場比賽（賽程，賽果待填）` | L764 單獨一行，落在 P4 正文末句與賽程表之間 | 與 P4 表頭同行 |
| T2 | `la mayoría absoluta es 176` | L1230 單獨一行，落在 P6 TO-FILL 框之後 | 與 P6 圖表標題同行 |

## 修法

用 fanout 導出器 `scratch-es-fanout-C/extract_text2_fanout.py` 從當前 SVG 重新導出
`.text.md`（未手工移行；重導即復位，round3 員已驗可復位，本次重導與 round3 的
`reexport.text.md` 逐字節相同，確定性已驗證）：

```sh
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
  /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-fanout-C/extract_text2_fanout.py \
  /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-es-zh-tw \
  2026-w50-es-zh-tw \
  /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-zh-tw-textmd-fix/reexport.text.md
```

## 核驗（`verify_fix.py`，ALL PASS，見 `verify_fix.log`）

- **首行**：仍為本版 slug `# 2026-w50-es-zh-tw`。
- **T1 復位**：新檔 L694
  `LA JORNADA 16　LOS DIEZ PARTIDOS　第16輪十場比賽（賽程，賽果待填）`；
  單獨一行 `16輪十場比賽（賽程，賽果待填）` 已消失；下一行即首場賽程 `VIE 11 · 21:00`。
- **T2 復位**：新檔 L1131
  `EL CONGRESO: 350 ESCAÑOS　la mayoría absoluta es 176`；
  單獨一行 `la mayoría absoluta es 176` 已消失；其後為 TO-FILL 結果框，
  再後為圖表標籤 `EL CONGRESO　escaños`（L1138）。
- **全文去空白比對**：舊檔 2,134 行 → 新檔 1,892 行（僅折行與節點間空格不同，
  fanout 導出器行切分所致）；去空白後字符總數同為 31,227，字符多重集完全相同；
  字符級序列 diff 僅 4 處非等價區，即兩段文字的各一次 insert + 一次 delete
  （T1 `16輪十場比賽（賽程，賽果待填）`、T2 `lamayoríaabsolutaes176`），
  除兩處換位外內容無增減。

## 文件身份（修復後）

| 文件 | 實測 |
|---|---|
| `2026-w50-es-zh-tw.text.md`（新） | SHA-256 `a88495a8e95f0c6f381e7da7671b773847ce3f47dcf9552b9ab9aaf98e4c2cf3`，45,663 B，1,892 行，首行 `# 2026-w50-es-zh-tw` |
| `2026-w50-es-zh-tw.text.md`（舊，已發） | SHA-256 `e248384860176a3eccf80381eba182737c17398603215fd036007eb6d4c14bba`，45,779 B，2,134 行；備份存於 `scratch-es-zh-tw-textmd-fix/2026-w50-es-zh-tw.text.md.old` |
| print PDF `La-Lucerna-VOL7-es-zh-tw.pdf` | 未動：SHA-256 `16dc774306db828984560e86225ca147c2388dfab10a211e9669e7d6f3cb701e`，3,951,262 B |
| web PDF `La-Lucerna-VOL7-es-zh-tw-web.pdf` | 未動：SHA-256 `6290e757d94b3bc76744d7257d344bb4a1825593eac8fa58183d7007e09a4016`，879,084 B |

## 其他

- WEEKLY-KIT.md §9 已更新為新 `.text.md` SHA/大小。
- D3（P3 導演歸屬）與 BREVES 溢出為已知填數輪項，本任務未動。
- 工作檔案：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-zh-tw-textmd-fix/`
  （`reexport.text.md`、`reexport.log`、`verify_fix.py`、`verify_fix.log`、
  `2026-w50-es-zh-tw.text.md.old`）。
- 修完待 round4 複驗。

---

## 2026-12-05 round5 T1/T2 回歸復位（`.text.md` 手工並回）

- **依據**：`proofread-round5.md` §二 T1/T2；es-sync-C round2 重校 WORK-LOG 缺陷總表
- **修復員**：textmd fix（僅修 `.text.md`，未重渲染、未取渲染鎖、未動源碼/SVG/雙 PDF/卡片/其他版、未 commit、未 push）
- **根因**：2026-12-01 上述 T1/T2 復位只改了 `.text.md`、未修導出器；本次 fix2+fix4 同步重渲染後重導 `.text.md`（1,892 行 → 2,137 行），手工復位被重導出覆蓋，兩處缺陷原樣復發（token diff 證實 T1 碎片移動約 50 token、T2 約 25 token）。

### 修法

手工並回表頭行（與 2026-12-01 復位行逐字同款，分隔符為全角空格 U+3000）：

- **T1**：改前 L753 `LA JORNADA 16` + L754 `LOS DIEZ PARTIDOS　第` + L767
  `16輪十場比賽（賽程，賽果待填）` → 新 L753
  `LA JORNADA 16　LOS DIEZ PARTIDOS　第16輪十場比賽（賽程，賽果待填）`；
  刪除改前 L767 單獨一行；其後即首場賽程 `VIE 11 · 21:00`。
- **T2**：改前 L1227 `EL CONGRESO: 350 ESCAÑOS` → 新 L1225
  `EL CONGRESO: 350 ESCAÑOS　la mayoría absoluta es 176`；
  刪除改前 L1233 單獨一行 `la mayoría absoluta es 176`；其後為 TO-FILL 結果框，
  再後為圖表標籤 `EL CONGRESO　escaños`（行號隨 T1 前移 2 行）。
- 其餘內容逐字節不變（行多重集差僅上述五行刪、兩行增，`verify_fix.py` 已驗）。

### 核驗（`verify_fix.py`，ALL PASS，見 `verify_fix.log`）

- **並回行在位**：T1 新 L753、T2 新 L1225 與 2026-12-01 復位行逐字一致；T2 行亦與 zh-cn L1134 同款。
- **碎片單獨行已消失**：`16輪十場比賽（賽程，賽果待填）`、`la mayoría absoluta es 176` 全文各僅 1 處（並回行內）。
- **其餘內容不變**：改前/改後行多重集差 = 刪 5 行、增 2 行（即本次修復本身）。
- **TO-FILL 仍 22 處**（17 × `[TO-FILL]` + 5 × `[TO-FILL — …]`），改前改後一致。
- **PDF 文字層為準**：print/web 雙 PDF P4 文字層均單行讀出
  `LA JORNADA 16 LOS DIEZ PARTIDOS 第16輪十場比賽（賽程，賽果待填）`，
  P6 文字層均單行讀出 `EL CONGRESO: 350 ESCAÑOS la mayoría absoluta es 176`；
  `.text.md` 兩處並回行與 PDF 行歸一化（全角空格→半角）一致。
- **PDF/SVG 未動**：print `4d309d87…`、web `2c461f01…`、P4 SVG `ea6418da58d6…`、
  P6 SVG `01a3e44cff45…` 均與 KIT §9 / round5 實測值一致。

### 文件身份（修復後）

| 文件 | 實測 |
|---|---|
| `2026-w50-es-zh-tw.text.md`（新） | SHA-256 `cac26ce8e41294627a3ff48743c3c0891bbc20dfaadeabd6b44bf4967b93daca`，45,932 B，2,134 行，首行 `# 2026-w50-es-zh-tw` |
| `2026-w50-es-zh-tw.text.md`（舊，同步重渲染後） | SHA-256 `e9568549e3dcb34e371bf56d95b4a4249d61d07987eeadc71102c6b376b3e07c`，45,929 B，2,137 行；備份存於 `scratch-es-ko-zh-tw-textmd-fix/2026-w50-es-zh-tw.text.md.before` |
| print PDF `La-Lucerna-VOL7-es-zh-tw.pdf` | 未動：SHA-256 `4d309d8760cfc8a87e9d100fb430e4505b2b003329b73fc5474e5f630760cefd`，3,951,509 B |
| web PDF `La-Lucerna-VOL7-es-zh-tw-web.pdf` | 未動：SHA-256 `2c461f012daf0ed4b2f648aa374358cf0a0077394908a243d1c08d08144effac`，879,597 B |

### 其他

- WEEKLY-KIT.md §9 已更新為新 `.text.md` SHA/大小/行數；§13 記本次修復。
- **警告：本次修復只改 `.text.md`，未修導出器。下次任何重導出（同步重渲染、重導腳本）都會再次丟失本修復、兩處缺陷原樣復發——重導出前須先修導出器節點順序（治本，另派任務；本輪不做）。**
- 修完不等於定稿：須另派第 6 輪全量校對，一整輪零問題方可定稿。
- 工作檔案：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-ko-zh-tw-textmd-fix/`
  （`fix_textmd.py`、`verify_fix.py`、`verify_fix.log`、`2026-w50-es-ko.text.md.before`、
  `2026-w50-es-zh-tw.text.md.before`、本日誌 `WORK-LOG.md`）。
