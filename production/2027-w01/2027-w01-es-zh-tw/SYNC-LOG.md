# SYNC-LOG — 2027-w01 es-zh-tw fan-out (VOL.11)

- 核心：production/2027-w01/core-es（FINAL，獨立校對round3零問題）。
  核心四SHA建構前後核對一致（見WEEKLY-KIT），核心未動。
- 趨勢：hidden_files/w01/trend-es.md（核心建構者2026-12-28自研，原樣沿用）。
  星期以 Europe/Madrid `date -d` 核驗：2027-01-04週一至01-10週日、01-11週一。
- 方法：拷核心源與assets到版目錄；講解層以台灣繁體中文獨立原生撰寫
  （未參照、未轉換簡體中文版），經 scratch map.json（282條、559處、
  長串優先）+ apply_map.py 兩階段計數核驗套用；275個含中文串全覆蓋，
  簡體專用字掃描0。西語核心層（文章、標題、題幹、key、範文、圖注、
  TO-FILL）不變，例外僅137/138翻譯範文、139/140反譯題幹、150開放題註記
  改繁體。字體面 SC→TC（svglib endswith TC + Serif/Sans CJK TC）。
- 版面修正：fix1縮短P2五處框內註解（P2-feature溢出→1535/1540）；
  fix2 P5註解縮短、P2 trufa註解補回巧克力。均計數核驗、scratch重建重渲。
- 構建在 scratch 副本（build/）跑 run.py 與 render.py，成品複製回版目錄；
  未在版目錄跑 run.py。渲染鎖原子mkdir+owner.txt、記憶體門≥500MB前台輪詢，
  只釋自有鎖（兩次rc=0）。
- TO-FILL 11處原樣保留（P1x1、P3x1、P4x6、P6x3），無答案依賴之。
- 未insert、未commit、未push、未動index.json與weekly-direct。
- 核心命名副本與核心校對檔移至 scratch core-copies-backup/（未刪除）。
