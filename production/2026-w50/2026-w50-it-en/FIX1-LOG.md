# FIX1-LOG — 2026-w50-it-en（round1 F1/F2/F3 修复重渲染）

- 日期：2026-12-05（UTC）；执行：it-en fix 重派员（fix1b）。
- 依据：proofread-round1.md（2026-12-05 02:00 UTC，NOT FINALIZED，3 项问题 F1/F2/F3）+ 任务 brief。
- 前提纠正（重要）：brief 称上一名 fix 员（c00feaec）“只做了定位、盘上无改动”，**与盘上实测不符**。`content8.py`、`content12.py`、`content34.py` 三文件 mtime 均为 **2026-12-05 01:58:55 UTC**（同一秒一次改动），内含 F1/F2/F3 的全部修正（见 §一），只是未渲染；现盘三产物仍是 01:43–01:44 的 7ª + 18.20 渲染。本次核验该三处改动逐字正确后**直接采用，未再改源码**；另 `content56.py:183` 源码已是 6ª（正确），亦未动。核心 `core-it` 一字未动（F3 的核心侧仍为 14，见 §四说明）。
- F1 源头定位（本次核实）：Q45 键在 **`content34.py:105–106`**，P3 D“Costruisci le frasi”Make sentences 练习，键为意大利语 `Santa Lucia è domenica 13 dicembre.`。**不在** `content8.py:131–136` 附录生成逻辑里——附录只打印 REG 的 key + note，不产键。`content34.py:70` 的 `Santa Lucia is on Sunday 13 December` 是 Q32 选择题的**英文 note**（讲解层，设计如此，未动）。同理 F2 键在 `content8.py:62`；`content12.py:59` 的 `The draw is in Belfast` 是填空题英文 note，未动。

## 一、改动清单（源码层；三处均系 01:58:55 前任改动，本次核验采用）

| # | 位置 | 改前（01:43 渲染态） | 改后 |
|---|---|---|---|
| F1 | `content34.py:105` Q45 Make sentences 键 | `Santa Lucia is on Sunday 13 December.` | `Santa Lucia è domenica 13 dicembre.` |
| F2 | `content8.py:62` Q134 Make sentences 键 | `The draw is in Belfast.` | `Il sorteggio è a Belfast.` |
| F3a | `content12.py:172` P2 段落 | `sospese in 14 …; restano aperte Emilia-Romagna, Lazio, Lombardia, Marche, Sardegna, Toscana e Basilicata. … si rientra giovedì 7 gennaio 2027.` | `sospese in 13 …; restano aperte Emilia-Romagna, Lazio, Lombardia, Marche, Molise, Sardegna, Toscana e Basilicata. Le vacanze … nella maggior parte delle regioni; si rientra giovedì 7 gennaio 2027, tranne in Sicilia dove si rientra venerdì 8 gennaio.` |
| F3b | `content12.py:233` Q15 键 + note | 键 `14`，note `… in 14 regions …` | 键 `13`，note `… in 13 regions …` |
| UEFA | `content56.py:183` | 源码已是 `6ª`（正确）；现盘 PDF 经核验仍印 `7ª`（pdftotext 计 `7ª con 9,214` ×1、`6ª` ×0），本次重渲染一并纠正 | 未改源码 |

- 核验（改前源码 grep）：全版 `.py` 中 `7ª` 0 处；`14 tra regioni` 0 处；`Santa Lucia is on` 仅 Q32 note 一处；`The draw is in Belfast` 仅填空题 note 一处。2027-01-08 为星期五（`TZ=Europe/Rome date -d`），与“venerdì 8 gennaio”一致。
- 未动：核心层、其他内容、TO-FILL 7 处、题量/分级/版式。未运行 `dump_reg.py`。

## 二、渲染

- 锁：token `it-en-fix1b-2026-12-05T04:08:19Z`。任务指定锁 `tools/render.lock.d` 与并行惯例锁 `hidden_files/w50/render.lock.d` **双锁同取**；04:08:19–04:32:55 轮询（5 秒），其间锁主轮转 it-ko-fix1 → it-sync-B-fr → it-ja-fix1b → it-sync-B-es → es-core-fix2 → de-ko-fix3b（双锁同持渲染至 04:27）→ 本轮 04:27:28 取 lock1、04:32:55 取 lock2。另：hidden_files 锁上原有前任 fix1 的 stale owner（`it-en-fix1-2026-12-05T01:59:14Z`，与本任务 scratch 内 `lock-token.txt` 逐字节相同、holder 已取消、无渲染进程），04:08:19 按本任务 lineage 回收后重取；**未删/改任何他人 owner.txt**。渲染前内存 available 1098MB（≥500MB 门）。
- `run.py` rc=0：TOTAL 150（A2 47 / B1 70 / B2 33；页分布 {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}；model words 91）；OVERFLOW / TOO WIDE 0 处。`render.py` rc=0（04:33:11–04:33:47）。`export_it_A.py en` rc=0，重导 `.text.md`（150 exercises，660 recorded strings）。
- SVG 变化（与渲染前 `svg-before.sha` 比对）：**仅 p2、p6、p8 变**，p1/p3/p4/p5/p7 逐字节相同。p6 新 hash `9c877635…` 与 2026-12-02 6ª 同步值逐字节相同（确定性重建旁证）。

## 三、三产物（2026-12-05 04:33 渲染）

| 产物 | 大小 | SHA-256 | 页 |
|---|---|---|---|
| Print PDF `La-Lucerna-VOL7-it-en.pdf` | 12,072,251 B | `8787a6230219177dd04347f9fefbcc7a2a8e5643a8e28299172e438b1f450f3d` | 8 |
| Web PDF `La-Lucerna-VOL7-it-en-web.pdf` | 1,072,866 B | `3e26d6247845af22528e4f728510a46116cf57a047f1fd597fdbcf1f7debe517` | 8 |
| Text `2026-w50-it-en.text.md` | 44,155 B，1323 行 | `15aeb365e683f3b7e876b5e2bf2f5dbcc52ad577c174d8d368291599d06d9be5` | — |
| Cards `cards/` P1–P8 PNG | 合计 6,885,131 B | 04:33 新渲 | — |

- 内容核验（源码 + SVG + `.text.md` + print/web 文字层五层）：`6ª con 9,214` 各 1 处、`7ª` 各 0 处；`18.20` 各 3 处；`sospese in 13`、`Molise`、`venerdì 8 gennaio` 各 1 处；`.text.md` 行 1041 `15. 13 — … in 13 regions …`、行 1103 `45. Santa Lucia è domenica 13 dicembre. — Soggetto + verbo + data`、行 1291 `134. Il sorteggio è a Belfast. — Soggetto + verbo + luogo`；SVG p2/p6/p8 同值各 1 处。
- 并行渲染注记：it-sync-A 于 04:19–04:21 亦从同一份 01:58:55 源码渲染过本版并更新过 KIT/SYNC-LOG（§七）；其 print/text 与本轮逐字节相同，web 差 6 B（`f1e55750…` 1,072,860 B）。本轮 04:33 渲染覆盖了盘上产物，KIT 的 web 行已按盘上现值（`3e26d624…` 1,072,866 B）更正；其余 KIT 值（print/text SHA、门禁数、cards 合计）与本轮实测一致，未动。

## 四、门禁结果（渲染后独立重跑，全绿；日志在 `hidden_files/w50/scratch-it-en-fix1/`）

解释器一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`；`freeze --out` 指本任务 scratch，绝未指版目录。

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline`（核心自复现） | **8/8 SVG byte-identical**，rc=0；核心 SVG 未动（8 文件重 hash 验过） |
| `freeze.py diff`（核心 vs 本版） | rc=0；新增 CJK 44 字（全 U+3000）；新增 Latin 串 **372**（round1 时 374：p8 −2，F1/F2 键改回意大利语；p2 +1，F3 段落与未修核心分叉；p6 −1，核心现为 6ª 与本版一致） |
| `p8.py extract --total 150` | 印出注记集 **150/150** |
| `p8.py compare`（对核心 P8） | **CLEAN**，missing=[]，extra=0，keydiff=**[15, 150]**（Q45/Q134 的 keydiff 已消失，F1/F2 得证；Q15 系本版 13 vs 核心未修的 14，属预期分叉；Q150 为已知信息性 open-task keydiff） |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全触发，干净对照静默）；**0 flags**，核心 0 flags，NEW vs core 0 |
| `boxtitle_check.py` | **0 DEFECT**，24 titles，208 body lines |
| `spill_sweep.py` | **0 SPILL**，29 boxes，62 candidates，62 OBSERVE |
| Print/Web 文字层 | 各 8 页；pdftotext 各 **44,784 B，逐字节相同**；PyMuPDF 逐页文本 identical（43,746 B）；`6ª` 各 1 处、`7ª` 各 0 处 |
| P8 最小字号（PyMuPDF 实测） | print 与 web 均为 **9.75pt**（P8 与整本最小值相同，恰为 SOP §1.1 下限，与核心同） |
| `.text.md` 答案 | distinct **150**，missing=[]，extra=[]（附录行切片复核；首版按 `split('RISPOSTE')` 切分误计 34，已作废） |

## 五、未做与收尾

- 未跑 `insert.py` / `node lint.mjs --write`，未 commit，未 push，未碰 rebase，未发 Discord，未动其他周、未动核心。
- **修完不等于定稿**：须另派 round2 独立全量校对一整轮零问题后才可定稿。WEEKLY-KIT.md 已同步更新交付物与门禁。
- 锁释放：验 token 一致后释放双锁（见 take-lock-fix1b.log 尾）。
