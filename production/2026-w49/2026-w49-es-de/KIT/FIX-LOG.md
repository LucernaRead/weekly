# FIX-LOG — 2026-w49-es-de

## 2026-12-23 独立校对 FAIL 修复轮（proof-es-de.md F-01–F-02）

修源 2 处，整期重渲染（渲染锁协议：原子建 owner.txt + pid 读回确认，
只删自己的锁；渲染前可用内存实测 944 MB ≥ 500 MB 门；单进程单版），
门禁全跑。未 insert、未推送、核心未改、西语正文与答案键未改。
观察项（P1 目录 Pág.7 间距、P3 框题、P4 配对越栏等）按派单不修。

- **F-01**（content8.py:65）P8 答案 135 简析成分错误：
  「Subjekt + Verb + Objekt」→「Zeitangabe zuerst, Verb an 2. Stelle,
  Subjekt danach」。El viernes（时间状语）+ empieza（动词第二位）+
  la jornada 15（后置主语）、无宾语，与 133「Zeit zuerst, Verb an
  2. Stelle」/134「Zeitangabe zuerst」口径一致。键不变；注记变长后在
  答案栏内折 2 行，无溢出（P8-keys 流终点 y=2472，底 2560）。
- **F-02**（content7.py:83-89）P7 框题德语副题溢出框外：
  「ERRORES TÍPICOS　Typische Fehler」整行 23 pt 实测 427.1 px >
  文本 x 至框右缘 400.5 px。西语栏题保持 23 pt，德语副题单独降至
  18.5 pt（全角空格分隔符保留），整行实测 387.5 px，完整落在浅底框
  内、右缘余约 13 px。裁图复验副题完整在框内；boxtitle_check 本框
  不再报警（仅剩 P3 观察项框题 +19.5 px，核心西语原题，按派单未修）。

### 门禁（修复轮实测，2026-12-23）

- `run.py` exit 0，FLOW OVERFLOW / HEAD TOO WIDE 0 件，TOTAL 150
  （A2 47 / B1 75 / B2 28，分版 10/18/18/18/18/18/12/38），MODELO 99 词。
- `render.py` exit 0：print 1,557,346 字节，web 423,264 字节
  （文字层 45,522 字节，<7 MB）。
- occlusion_audit.py：自检 OK，**0 flags**。
- p8.py extract：noted set = 150 of 150；compare vs 核心 **CLEAN**，
  missing=[]、extra=0、keydiff=[137, 138]（读者语翻译题键，预期）。
- freeze.py diff：新增 CJK 仅全角空格 U+3000 共 11 个，汉字新增 0。
- print/web 文字层：pdftotext -layout 两版均 102,952 字节、7,998 词，
  逐字节相同，词多重集 diff 双向 0。两 PDF 均 8 页。
- P8 最小字 10.12 pt（PyMuPDF，print/web 一致，403 spans）≥ 9.75 pt 下限。
- text.md 重新导出（SVG 生产源）：45,118 字节 / 1,470 行
  （135 注记折行多 1 行）。TO-FILL 0、汉字 0（print/web/text.md/ABSTRACT）。
- 8 版渲染图逐版目视：无新增溢出/重叠/压页脚/豆腐块；
  P7 框题、P8 答案 135 裁图复验通过。
- 门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w49/scratch-es-de/`
  （run-fix.log、render-fix.log、extract-fix.log、occlusion-fix.log/json、
  p8extract-fix.log、p8compare-fix.log、freeze-diff-fix.log、
  boxtitle-fix.log、gates-fix.log、crop-p7-boxtitle-fix.png、
  crop-p8-answer135-fix.png）。

### 新哈希（实测）

- `La-Lucerna-VOL6-es-de.pdf`（print）：1,557,346 字节，
  SHA-256 `32f6ceb1b9eb84ffc0f56b679491083c7f95a32d4230f21d41e42164a684c413`
- `La-Lucerna-VOL6-es-de-web.pdf`（web）：423,264 字节，
  SHA-256 `e3a705f52ed997406aa1be42489c358463ea551480809ff07fcc4fdb99aeb12b`
- `2026-w49-es-de.text.md`：45,118 字节 / 1,470 行，
  SHA-256 `ba4385b00f42cdb024c4f787a434b7c6c636fbebf63a5a9591535a3a37da187e`
- `ABSTRACT.txt`：446 字节（未改），
  SHA-256 `d05ec52dc0b96f6b448d03b42a0ba1b78e0c0ca2a8b8d0e913c2030a7dcaf4e6`
- SVG 仅 p7/p8 变化：p7 93,688 字节
  （`34236981ebddf03eaa4741f4ba2d9ed559f4094f37c29c0455c21caf39c6e775`）、
  p8 260,125 字节
  （`39544a7ec64d33a3c887dac8655a3cc5fcc6bd1919fbd5fa0192373a01a01c98`）；
  p1–p6 与修复前逐字节相同。

修后须从头再做一轮全量独立校对（SOP §8），本轮不自判定稿。
