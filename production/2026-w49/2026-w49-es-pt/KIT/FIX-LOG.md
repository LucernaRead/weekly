# FIX-LOG — W49 es-pt（La Lucerna VOL.6，西语目标 × 葡语读者）

## 2026-12-23 独立校对 FAIL 修复（proof-es-pt.md F-01 / F-02）

依据：`goals/lucernaread-social-media-operations/hidden_files/w49/proof-es-pt.md`
（独立校对 FAIL，2 项真缺陷，均葡语讲解层）。未 insert、未推送、未改核心、
未动西语正文与答案键。

### 修法（改源，逐处确认讲解层）

- **F-01**（`content8.py` 答案 135 简析）：`Sujeito + verbo + objeto` →
  `Tempo primeiro, verbo a seguir`（与 133 注法一致；该句 `El viernes` 为句首
  时间状语、主语后置 `la jornada 15`、无宾语）。键 `El viernes empieza la
  jornada 15.` 不变。
- **F-02**（`content7.py` 葡语讲解层 `subjuntivo` → `conjuntivo`，欧葡术语）：
  实测讲解层共 **6 处**——P7 B2 bridge 注 1 处、答案 109/110/111/112 简析
  4 处、P7 错误诊所注 1 处，逐处改。西语栏题 `B2　EL SUBJUNTIVO` 与西语
  正文 `va el subjuntivo` 是目标语本身，保留不动（全文 `subjuntivo` 仅剩
  此 2 处西语）。注：校对报告称「共 7 处」但逐项只列 6 处，源文件全文
  grep 讲解层亦为 6 处，无第 7 处可改。

### 重渲染

- 渲染锁协议（fan-out brief）：原子建 `render.lock.d/owner.txt`（pid 9062）
  读回确认，单进程单版，渲染后只删自己的锁，锁目录已空。
- 内存门：渲染前可用内存 1,264 MB（≥500 MB 门）。
- `run.py` exit 0，FLOW OVERFLOW / HEAD TOO WIDE 0 条；TOTAL 150
  （A2 47 / B1 75 / B2 28；分版 10/18/18/18/18/18/12/38）。
- `render.py` exit 0：8 版 cards（1950×2700）+ print PDF + web PDF
  （tools/webpdf.py）；`extract_text.py` 重新导出 text.md。
- 日志：`hidden_files/w49/scratch-es-pt/` 下 `*-fix.log`
  （run/render/extract/occlusion/p8extract/p8compare/freeze/gates）。

### 门禁（修复后实测，2026-12-23）

- occlusion_audit：自检 OK，**0 flags**。
- p8.py extract：noted set = **150 of 150**；compare：status CLEAN，
  missing=[]，extra_count=0，uncertain=[]，keydiff=[137, 138]
  （翻译题键随读者语，符合预期）。
- freeze.py diff：新增 CJK 仅全角空格 6 个，汉字 0；text.md 与 print
  文字层汉字 0、TO-FILL 0。
- print/web 文字层：pdftotext -layout 两版均 103,126 字节、8,117 词，
  词级多重集 diff 双向 0；web 420,161 字节 <7 MB 且带文字层。
- P8 最小字号：PyMuPDF 实测 print/web 均为 **10.12 pt**（≥9.75 pt 下限）；
  两 PDF 均 8 页，1462.5×2025 pt。
- 注册表键与核心逐键比对：仅 137/138/150 随读者语（同修复前）。
- 8 版渲染图逐版目视：无溢出/重叠/压页脚/豆腐块；P7 bridge 与错误诊所
  已为 `conjuntivo`，P8 答案 109–112 `conjuntivo`、135
  `Tempo primeiro, verbo a seguir`（折行正常，与相邻答案无接触）。

### 新哈希（实测）

- `La-Lucerna-VOL6-pt.pdf`（print，8 页）：1,551,432 字节，
  SHA-256 `30f6e5d79af42867bc3b47ee6a44ecf6e87188b251783cbd7e563ccd15b975d1`
- `La-Lucerna-VOL6-pt-web.pdf`（web，8 页）：420,161 字节，
  SHA-256 `96c95c0a167128872592420eacc91853a7d9034e01bce6167712e5c5d73f7a66`
- `2026-w49-es-pt.text.md`：45,382 字节，1,480 行，
  SHA-256 `fd208ff6cae6765f049ebd88387ceeb8f621e17fd64ebb66b2f21def52170ada`
- `ABSTRACT.txt`：442 字节（未改），
  SHA-256 `cab806cb26fe11ef92a814913dab14a56474ac9432da5beff78aa1e5466c425a`
- SVG 变更仅 P7/P8：P7 `d6a2717a…`、P8 `598d543b…`；P1–P6 与修复前一致。

修复后须从头再做一轮全量独立校对，零问题方可定稿（SOP §8）。
