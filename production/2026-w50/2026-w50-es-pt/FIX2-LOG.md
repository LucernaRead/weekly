# FIX2-LOG — W50 es-pt（round3 三处框题译文出框修复）

- 时间：2026-12-01 11:02–11:06 UTC。接续员接手前任 08:56 中断的任务；源码三处改动已由前任落盘（见 `scratch-es-pt-fix2/WORKLOG.md`），本轮直接从取锁继续，未改源码。
- 锁：`render.lock.d`，token `[es-pt-fix2 2026-12-01T11:02Z pid 10633]`，11:02:10Z 原子取锁（0 轮询，前任等锁时持有者已释放）；渲染前 `free -m` available 596MB（≥500MB 门槛）。
- 修法（只动讲解层葡语译文，西班牙语正文一字不动）：
  - F1 P1：`content12.py:52`，`f.box("LA SEMANA EN CIFRAS　Números", …)` → `f.box("LA SEMANA EN CIFRAS", …)`（去单字译文 `Números`；`EN CIFRAS` 对葡语读者透明）。
  - F2 P7：`content7.py:85`，`"ERRORES TÍPICOS　Erros comuns"` → `"ERRORES TÍPICOS　Erros"`（去 `comuns`）。
  - F3 P7：`content7.py:96`，`"LA PALABRA　A palavra da semana"` → `"LA PALABRA　A palavra"`（去 `da semana`）。
  - 未动：P5 `TIKTOK EN CIFRAS　Números`（`content56.py:24`，余量 +41.7px 未溢出）；P2 OBSERVE（核心同值 +102.5px，继承）；C-1 两处；Q75。
- 渲染：`run.py` rc=0（TOTAL 150，0 条 FLOW OVERFLOW / HEAD TOO WIDE，ALL DONE）→ `render.py` rc=0（8 页）→ `webpdf.py` 显式重跑 rc=0 → `dump_reg.py` rc=0（registry TOTAL 150，1–150 连续）→ `extract_text2_syncB.py`（绝对路径取 slug）重导 `.text.md`，与旧文件 diff 仅三处标题行（首次相对路径调用标题行为空 `# `，已弃用、未落盘）。
- 门禁（`scratch-es-pt-fix2/gates-fix2-pt.log` + `gates-fix2-pt.json`，对照 fix1 后核心 `core-es/svg`）：
  - `boxtitle_check.py` rc=0：**0 DEFECT**（30 titles，268 body lines），仅 1 OBSERVE（P2 +102.5px，核心同值，继承）。
  - `freeze.py diff` rc=0：新增 CJK 7（全角空格 U+3000）、新增 Latin 字符串 445（葡语讲解层）；无 fix2 相关串差分（P1/P7 变化仅限三处标题）。
  - `p8.py extract` 150/150；`p8.py compare` **CLEAN**（missing=[]、extra=[]、keydiff=[137, 138]，翻译题）。
  - `occlusion_audit.py` 自检 OK、**0 flags**；`sweep_text_overflow.py` 0 flags。
  - print/web PDF 文字层逐字节一致（48,457 字节）；P8 最小字号 10.125 pt（≥9.75 pt 下限）。
  - TO-FILL 22/22/22/22（SVG / .text.md / print / web）。
  - Q75：`jugar` 4 处（SVG），`jugando` 0 命中；C-1：旧短语 `el 16 y el 17` 四层 0 命中，新短语 `del 15 al 17` 各层 1 命中（与 C-1 基线一致：P1 换行拆为 `del 15 al` + `17.`）。
  - fix2 标题核验：三处旧题串 SVG/.text.md 均为 0 命中；新题串在 SVG 中为分段 `<text>` 元素（`>Erros<`、`>A palavra<` 在 p7，P1 标题单元素），故门禁脚本的字面整串计数为 0——以 `boxtitle_check.py` 0 DEFECT 与 `.text.md` diff 三行为准；P5 标题 `TIKTOK EN CIFRAS　Números` 在 .text.md 保留 1 处、SVG 中为分段元素，未动。
  - SVG 变化仅 P1（`39d51023…`→`37550b21…`）与 P7（`f530f3e9…`→`2c1c24e8…`），其余 6 页逐字节一致。
- 目检：三处框题裁图目视（`scratch-es-pt-fix2/qc-p1-title.png`、`qc-p7-f2.png`、`qc-p7-f3.png`），标题均在框内、留有余量；其余 5 页未变（SVG 逐字节一致），不重复目检。
- 锁已释放（本日志写完后释放，owner.txt 验 token 后删除）。
- 结论：三处 DEFECT 已清零，其余门禁全绿；修完不等于定稿，round4 由协调员另派。

## 最终文件（fix2 后实测值）

- `La-Lucerna-VOL7-es-pt.pdf`（print）：2,095,671 字节，
  SHA-256 88cee8cafae336da91bd23c4a813fdbfb4f428aa7152b812f41607dc7b4972e5
- `La-Lucerna-VOL7-es-pt-web.pdf`（web）：400,810 字节，
  SHA-256 d613b23ed92dc60a52336be57a5d43ff7cc8a46a40c3e9d54d1544540fb4b96e
- `2026-w50-es-pt.text.md`：47,399 字节，
  SHA-256 2a6b68143a609561c30a7ec106cca269b7652c5250fec0f52a1db45c5aec77ea
- SVG 哈希：P1 37550b213599551a、P2 488f2650d1b47048、P3 a222b749ea5eacee、
  P4 3d577a2b62078b69、P5 57d9bd4eeebabcdd、P6 f2ec04ffc7412adc、
  P7 2c1c24e88517c0bf、P8 6ba0a4a98a9bbe42（前 8 位；全值见 `gates-fix2-pt.json`）。
