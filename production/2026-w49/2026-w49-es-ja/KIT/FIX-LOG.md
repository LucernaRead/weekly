# FIX-LOG — 2026-w49-es-ja

## 2026-12-23 独立校对 FAIL 修复轮（proof-es-ja.md F-01–F-03）

修源 3 处，整期重渲染（渲染锁协议：原子建 owner.txt + pid 读回确认，
只删自己的锁；渲染前可用内存实测 993 MB ≥ 500 MB 门；单进程单版），
门禁全跑。未 insert、未推送、核心未改。

- **F-01**（content8.py:65）P8 答案 135 简析成分错误：
  「主語＋動詞＋目的語」→「時が先、動詞は2番目（時間状語＋述語＋主語）」。
  El viernes（時間状語）+ empieza（述語）+ la jornada 15（主語）、无宾语，
  与 133/134「時が先、動詞は2番目」口径一致。注记变长后在答案栏内折行，
  无溢出。
- **F-02**（content12.py 目录行）P1 目录 Pág. 7 行标题与「A2→B2」徽章相贴：
  宽行标题字号 17 pt → 15.5 pt。实测标题宽 242.7 px → 221.2 px，
  与徽章墨迹间距约 0.7 px → 约 28 px。裁图复验墨迹分离（同规则的
  Pág. 5 行亦随之降至 15.5 pt）。
- **F-03**（content7.py:83）P7 框题末字出框：
  「ERRORES TÍPICOS　よくある間違い」23 pt（实测 410.7 px > 框内可用
  378.5 px）→「ERRORES TÍPICOS　よくある誤り」22 pt（370.8 px），
  框内完整、右缘余约 30 px。裁图复验通过。

### 门禁（修复轮实测，2026-12-23）

- `run.py` exit 0，FLOW OVERFLOW / HEAD TOO WIDE 0 件，TOTAL 150
  （A2 47 / B1 75 / B2 28，分版 10/18/18/18/18/18/12/38），MODELO 99 词。
- `render.py` exit 0：print 8,372,309 字节，web 907,116 字节
  （文字层 48,395 字节，<7 MB）。
- occlusion_audit.py：selftest OK，**0 flags**。
- p8.py extract：noted set = 150 of 150；compare vs 核心 **CLEAN**，
  missing=[]、extra=0、keydiff=[137, 138]（读者语翻译题键，预期）。
- print/web 文字层：pdftotext -layout 两版均 109,146 字节、逐字节相同，
  词多重集 diff 双向 0。两 PDF 均 8 页、1462.5×2025 pt。
- P8 最小字 10.12 pt（PyMuPDF，print/web 一致，850 spans）≥ 9.75 pt 下限。
- pdffonts：print/web 均为 Newsreader + UnifrakturMaguntia +
  Noto Serif/Sans CJK **JP only**，SC 0 件。
- text.md 重新导出（SVG 生产源）：47,795 字节 / 1,479 行
  （135 注记折行多 1 行）。TO-FILL 残留 0（SVG/text.md）。
- 8 版渲染图逐版目视：无溢出/重叠/压页脚/豆腐块；F-02/F-03 裁图复验通过。
- 门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w49/scratch-es-ja/`
  （run-fix.log、render-fix.log、extract-fix.log、occlusion-fix.log/json、
  p8extract-fix.log、p8compare-fix.log、gates-fix.log、crop-f02.png、
  crop-f03.png）。

### 新哈希（实测）

- `La-Lucerna-VOL6-es-ja.pdf`（print）：8,372,309 字节，
  SHA-256 `a4027eced83ba8c0301e329f6d57e2251c75a9cd09fa3263e7c3ea3b61e4eebc`
- `La-Lucerna-VOL6-es-ja-web.pdf`（web）：907,116 字节，
  SHA-256 `4164136c52ee59c26b3ad21faad73d34ae16baff2ac6b9a1edf000eef55b1030`
- `2026-w49-es-ja.text.md`：47,795 字节 / 1,479 行，
  SHA-256 `189e02440bf1ab2b7e6e790a25e28238ef7afd6a3cc478556969714167afacf2`
- `ABSTRACT.txt`：424 字节（未改），
  SHA-256 `ddf083226d4c35b1ae1a1f0cb1a8908e1328bbe0e3edf0ffba06e6ac96eeb5fe`

修后须从头再做一轮全量独立校对（SOP §8.4），本轮不自判定稿。
