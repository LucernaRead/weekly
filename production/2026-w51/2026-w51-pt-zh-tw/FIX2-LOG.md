# FIX2-LOG — 2026-w51-pt-zh-tw (round-2 fix, 2026-12-08/09)

Fix agent scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-pt-zh-tw-r2-dec08/`
Source: `proofread-round2.md` (Verdict: NOT FINAL — 2 issues).
Method chosen per brief: Q98 key → plural `internações`; P1 `bolão` gloss item
deleted (option b — smallest change; option a would have added a sentence to
the tightly packed P1 headline flow and risked reflow).

## Fix 1 — Q98 答案键单复数错误（阻塞）

- **问题**：题干 `As ___ por covid-19 estão crescendo em dez estados.`
  （复数冠词 As + 复数动词 estão），键为单数 `internação`，填入成病句
  `As internação por covid-19 estão crescendo em dez estados.`。
  正文 P6 第一句即 `as internações … estão crescendo`。
- **根因**：核心 `core-pt/content56.py:234` 的 registry 条目键为单数，
  fan-out 原样继承。核心 FINAL，不 reopen、不动核心。
- **改动（仅本版 in-map）**：
  - `content56.py:234`：键 `internação` → `internações`；
    注释 `internação = 住院治療` → `internações = 住院治療`
    （繁体中文 gloss 本身无单复数之分，只改键形）。
  - fan-out map 同步（`scratch-fanout-pt-zh-tw-dec08/map.json`，Q98 note 条目
    new side）：`internação = 住院治療` → `internações = 住院治療`。
  - 重导 `2026-w51-pt-zh-tw.text.md`（FIX-LOG 的 Q150 修复版导出脚本）。
- **未动**：核心 `core-pt/content56.py:234` 原样；题干未改（复数正确）；
  词库框 `用表格裡的單字：internação · linhagem · adesão · reforço`
  （text.md:773）是词元 citation 形，单数正确，保持原样；
  P6 gloss 行 `internação — 住院治療 · …`（text.md:669）保持原样；
  Q150（text.md:1333）与家具 F1 未动。
- **验证**：新 key 与正文 P6 第一句 `as internações … estão crescendo`
  逐字一致；与 Q93 `As internações ___ (estar) …` 的复数用法一致。

## Fix 2 — P1 bridge gloss `bolão` 无处使用（minor，SOP §8.1）

- **问题**：`bolão` 在全版仅出现 1 次——P1 gloss 行（text.md:45、
  content12.py:41），正文与习题中均无；定义 `集體下注` 正确，但词无着落。
- **改动（选 b，删 gloss 项）**：
  - `content12.py:41` bridge 行删掉 `bolão — 集體下注 · ` 一项；
    现为 `… desconto — 從薪水中扣除的金額 · quina — 在 Mega 中猜中五個號碼。`
  - fan-out map 同步（`map.json` P1 bridge 条目 new side 与上同）。
- **未动**：核心 `core-pt/content12.py:41` 原样；P1 Mega 段落未加句子；
  同行 `quina` 保留（R2 已确认：quina 用于 P8 Q123 选项，gloss 有着落）。

## Deliberate deviation — keydiff=[98]（有意，非缺陷）

- 修后 `p8.py compare`（核心 vs 本版）：`CLEAN，missing=[]，extra=0，
  keydiff=[98]`。本版注记与核心注记差这一处，是 deliberate 的 in-map 更正：
  核心键单数 `internação` 是错的，本版键复数 `internações` 是对的；
  题干、正文、Q93 均已是复数，核心侧的单数键无法保留。
- 同一模式：ko-fr R2 已接受的 keydiff=[137,138,139]（法语译文差异）。
- 其余门须全绿（且已全绿，见下）；`p8.py extract` 仍 150/150，
  missing=[] extra=0。

## text.md diff 确认（修前 → 修后，逐行）

恰 2 行变化，其余全文逐字节不动：
- :45 bridge 行：删 `bolão — 集體下注 · `。
- :1229 答案行：`98. [B2] 完成句子 — internação (internação = 住院治療)`
  → `98. [B2] 完成句子 — internações (internações = 住院治療)`。
- 基线核验：修前用同一导出脚本重导 text.md，与修前文件逐字节相同
  （keydiff vs core 当时为 []），证明导出管线可复现。

## SVG 变化确认

- run.py 重跑后仅 p1-capa.svg 与 p8-avaliacao.svg 变化；
  p2–p7（含 p6）与修前逐字节相同（P6 题干未改，只改 registry 键，
  故 P6 SVG 不变；键只印在 P8 答案区）。

## 各门重跑结果（全部在 fix scratch，日志见 scratch）

- run.py：rc=0，TOTAL 150（A2 48 / B1 71 / B2 31；按页 10/18/18/18/18/18/12/38），
  0 FLOW OVERFLOW / 0 HEAD TOO WIDE。P8-keys 末行 y=2314（bottom 2560）。
- freeze baseline（core 重建）：8/8 byte-identical； shipped core SVG 未变。
- freeze diff（core → 本版）：每页 +60/+61/+76/+58/+70/+44/+99/+829，
  仅 P1 变化（+63→+60，bridge 删项）；新增 CJK 2,838（修前 2,842，−4 =
  集體下注）；adjudication PASS：0 无法解释（逐串可溯源至 map）。
  注：`--strict-cjk` 不作此版的通过/失败判据（读者层繁体中文是合法新增，
  与 R2 及 2026-12-08 23:41 UTC 裁定一致）；裁决方式为逐串 map 溯源。
- p8.py extract：150/150。compare：CLEAN，missing=[]，extra=0，
  keydiff=[98]（deliberate，见上）。
- occlusion_audit.py：先过阳性对照自检（6 类全触发，clean 对照静默），
  本版 0 flags。注：`--selftest` 只跑自检；正式审计另跑不带该旗标。
- pdftotext print vs web：plain 与 -layout 均逐字节一致（48,410 B 各）。
  两 PDF 均为 8 页，1462.5×2025 pt。
- P8 真末行：SVG 最大非页脚 `<text y>` = 2535.2 px；PDF span origins
  最大非页脚 = 1901.4 pt = 2535.2 px；页脚线 y=2596 px，净空 60.8 px
  （与 R2 修前实测一致）。P8 最小字号 10.125 pt（与核心一致）。
- 旧串清扫：`bolão` 在本版 sources / text.md / SVG / 双 PDF 文本层均为 0 处；
  单数 `internação = 住院治療` 同为 0 处；`internações` 在 text.md 与双 PDF
  文本层各 5 处；P8 SVG 印 `98. internações — internações = 住院治療`
  （y=1893.48）。
- 未动核验：核心 content56.py / content12.py SHA 与修前一致
  （`6ad41169…` / `fe346b36…`）；词库框、题干、P6 gloss、Q150 全未变。
- 渲染锁：排队等 fix-pt-ja-r3-dec08、fix-pt-fr-r3-dec08，00:02:24Z 拿到锁，
  render.py rc=0，webpdf.py rc=0，00:05:13Z 干净释放；未碰他人锁。

## 目检（改动所涉页面整卡 + 局部放大）

- P1 整卡：干净，无溢出/裁切；bridge 行以 `… quina — 在 Mega 中猜中五個號碼。`
  收尾，换行自然。
- P6 整卡：干净；Q98 题干 `As ___ por covid-19 estão crescendo em dez estados.`
  在位，词库框与 gloss 未变。
- P8 整卡：答案区完整至 150 行末行，`98. internações — internações = 住院治療`
  清晰，无截断，无页脚侵入。
- 局部放大：crop-p1-bridge.png、crop-p6-q98.png、crop-p8-q98.png（见 scratch）。

## SHA（修后新值）

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-pt-zh-tw.text.md` | 50,456 | `effde7701e083da5bf4ea1a0956ffb13db04c1f167f245db9307574f0b8b9532` |
| `Lucerna-VOL8.pdf` (print) | 11,122,006 | `ef68bdf456274e6aeda4ea33b0ce1145b473c23c6d907c315148c19114fd1aa5` |
| `Lucerna-VOL8.web.pdf` (web) | 1,426,760 | `a2bde5b5d5b843f6c086352633d6d0277ccd495de5df6191f5984771d8e10823` |
| `ABSTRACT.txt` | 490 | `df19859a1d7caa25c414105f986f26c567e2dab4b1ef6129e09426056cfac840`（不变） |

修前基准：text.md `32d224e7…` 50,481 B；print `4041a70f…` 11,122,557 B；
web `d98c0a8e…` 1,427,487 B；ABSTRACT 同上。

## 未做

无 git 操作；无发布；未碰其他版/核心；未删任何东西；未自我认证 FINAL——
按 SOP §8，仍须全新一轮独立校对。
