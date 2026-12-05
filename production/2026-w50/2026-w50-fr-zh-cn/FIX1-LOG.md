# FIX1-LOG — W50 fr-zh-cn（proofread-round1 修复）

- 日期：2026-12-01；修复员：fr-zh-cn fix1。
- 依据：`proofread-round1.md`（第一轮校对，未定稿）。本日志只记录 fix1 的修复与重渲染；**修完不等于定稿，须另派 round2 全量校对**。

## 逐项修复（源码：`expl.py`，讲解层）

| 项 | 位置 | 改前 → 改后 | 状态 |
|---|---|---|---|
| B1（阻塞） | expl.py:135 `box_senat` | 法案回国民议会。 → 法案送交混合委员会。 | ✅ 已修，已印出验证（p6 SVG + 卡面） |
| B2（阻塞） | expl.py:270 `n_fill5f` | 去电影院看场电影 → 去 Futuroscope 看法国小姐晚会 | ✅ 已修（P8 Q72 注记） |
| B3（源码 latent） | expl.py:289 `n_gp3` | 四个时态：choisir → 四个不定式：choisir | ✅ 已修；Q99 不在 PRINT_NOTES，版面仍只印 "99. choisir"，全 SVG "四个时态" 0 处 |
| O-1 | expl.py:316 `n_read2` | 晚上出门去看灯光 → 下午出门去看灯光 | ✅ 已修（P8 Q126 注记） |
| O-2 | expl.py:47 `g4` / :114 `bridge_prevu` / :130 `sortir_note` / :134 `chart_note` / :179 `courrier_disclosure` | 去 g4 末句号；bridge_prevu 缩为"注｜prévu 预定，未实现　décidé 已定，结果已知。"；sortir_note 缩为"同周三场出游。"；chart_note 去末句号；courrier_disclosure"付印时尚未收到"→"付印时未收到" | ✅ 已修；重渲染后孤字标点 0 处（原 5 处） |

- 未动：P2 `date_7`「12月7日星期一 — 社保法案回国民议会」（正确用法，12 月 7 日新读确实回国民议会）；Q58 全文未动（通过项）。

## B4 定性：冻结核心正文，fix1 未动

三处 12 月 12 日场景文本均在冻结核心层，本版 `content7.py` / `content8.py` 与 `core-fr` 字节相同（`cmp` 验证）：

1. P8 阅读文（Q125–129）：`core-fr/content8.py:115` — "Samedi 12 décembre, la famille Martin reste à la maison le matin. … L'après-midi, ils vont voir les lumières de Lyon et donnent au Téléthon. …"
2. P8 范文（Q150）：`core-fr/content8.py:193` — "Samedi 12 décembre, je me suis levé tard : c'était le jour de Miss France et du derby PSG – Paris FC. … J'ai donné au 36 37. L'après-midi, nous avons marché jusqu'à la place Bellecour. J'ai vu les lumières, les lumignons, les étoiles. …"
3. P7 编者示例：`core-fr/content7.py:113` — "« Mon samedi 12 décembre : le matin, j'ai regardé les lumières de Lyon à la télévision ; l'après-midi, j'ai suivi le derby PSG – Paris FC ; le soir, j'ai regardé Miss France. » — Exemple de la rédaction…"

结论：属冻结核心正文，fan-out 员无权改动；报协调员做核心级裁决（改写为回忆/过去时，或把场景移至 12 月 5–6 日；范文须保持 80–100 词，现 97 词）。

## 重渲染

- 渲染锁：`render.lock.d/owner.txt`，fr-zh-cn-fix1-7274，2026-12-01T08:21:44Z 取到（轮询约 12 分钟，前任 es-ko-fix1 / fr-es-fix1-closeout），渲染后已释放。
- 渲染前：可用内存 1266MB（≥500MB 门），磁盘可用 53G。
- `run.py` 两次（B1–B3+O-1 后；O-2 五处缩短后）：均 RC=0，TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE。
- `render.py` RC=0；`tools/webpdf.py` RC=0；`.text.md` 由 `hidden_files/w50/scratch-fr/export_fr_w50.py` 重导（547 条目、150 题、1097 行，与旧版同行数）。
- 工作日志与门禁输出：`hidden_files/w50/scratch-fr-zh-cn-fix1/`（`run-fix1*.log`、`render-fix1.log`、`webpdf-fix1.log`、`export-fix1.log`、`run_gates.sh`、`gates-fix1.log` 及各门禁分日志）。

## 产物（fix1 后）

- 印刷 PDF：`La-Lucerna-VOL7-fr-zh-cn.pdf`，8 页，12,487,019 字节，SHA-256 `f3e8db025df957be2fc29c9c3ecd943ca0cf273a5a91f38d6dcecef4005b0f2d`
- 网页 PDF：`La-Lucerna-VOL7-fr-zh-cn-web.pdf`，8 页，1,500,486 字节（< 7 MB），SHA-256 `1d19e87de83063dcc59a4a5a7bcf34b645da36193ce7f956b9ca609b5656a40c`
- `.text.md`：`2026-w50-fr-zh-cn.text.md`，49,741 字节，SHA-256 `efa347abe2e8dd6d760c743f7abe6c1e3360f9550e38f78fdb860d83ea903d1f`
- 旧版指纹（round1 核验对象，已取代）：print `65da8a58…844c`（12,486,143 字节）、web `42361b64…acfb7`（1,499,070 字节）、.text.md `5ec5f8d4…466`（49,746 字节）。

## 门禁结果（fix1 重渲染后全跑，日志见 scratch-fr-zh-cn-fix1）

| 门禁 | 结果 |
|---|---|
| freeze baseline（8/8 SVG 字节一致） | ✅ 8/8 OK |
| freeze diff（核心 vs 本版） | ✅ 通过；新增 CJK 2631（round1 为 2637，-6 = 本轮改动净效果：B1 +2、B2 0、O-1 0、O-2 −8；`--strict-cjk` rc=1 属预期） |
| p8 extract | ✅ 121/150（joined 解析），与核心同一集合 |
| p8 compare | ✅ CLEAN（missing=[]，extra_count=0，keydiff=[150]） |
| occlusion_audit | ✅ 0 flags（自测通过，6 类 planted 均触发，干净对照静默） |
| boxtitle_check | ✅ 40 标题、384 正文行，0 DEFECT、0 OBSERVE、0 marginal（正文行由 388→384，O-2 缩短所致） |
| sweep_text_overflow | ✅ 0 flags |
| audit_freeze_diff v2 | ✅ PASS（326 条冻结字面零缺失，新增数字 token 0 个；round1 的 FAIL 系核心 SVG 陈旧，现核心 SVG 已与改回后源码一致） |
| print/web 文字层 | ✅ pdftotext 逐字节一致，各 43130 字符（round1 为 43124，+6 = B1 +2、B2 +12、O-2 −8） |
| P8 最小字号 | ✅ print 与 web 均为 11.25pt（896 spans），≥ 9.75pt 下限，= SOP §1.1 目标 |
| 孤字标点扫查 | ✅ 0 处（重渲染前 5 处） |
| 卡面目检（8 张） | ✅ 无溢出、无遮挡、无页脚侵入；P6 box_senat 新译注、P8 Q72/Q126 新注记在卡面确认 |

## 待办（非 fix1 职责）

- B4 核心级裁决（见上节）——协调员定夺后如需改核心，核心重建 + 各 fan-out 版重渲染。
- round2 全量校对（独立派单）：一整轮零问题方可定稿。
