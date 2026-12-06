# FIX1-LOG — 2026-w50-it-nl

Edition：`2026-w50-it-nl`（目标语 it，读者母语 nl）。刊期 2026-12-07–2026-12-13，VOL.7。
Fix1 修复 KIT「待修问题」两项（KIT 发现，round1 前修）。修完 ≠ 定稿：仍须另派独立全量校对一整轮零问题才算定稿。

## 修复内容（源码已落地，本轮复核在位）

1. **P8 答案键恢复意大利语原键**（冻结违规修复）：
   - `content34.py:105`：Q45 键 `Santa Lucia è domenica 13 dicembre.`
   - `content8.py:62`：Q134 键 `Il sorteggio è a Belfast.`
   - 同句在 Scegli/Completa 注解处的荷兰语译文未动（Q32 注解 `Santa Lucia is op zondag 13 december`、Q5 注解 `De loting is in Belfast` 仍为荷兰语，正确）。
2. **配对题指引缩短为 `Koppel woorden`**（P4 TEXTX 溢出修复）：
   - `content12.py:269`、`content34.py:211`、`content8.py:86` 三处均为 `instr="Koppel woorden"`。
   - `map_it.py:326`（scratch-it-fanout-B）已同步改短：`'instr="Abbina le parole"': 'instr="Koppel woorden"'`。
3. **未动**：38 条动词范式注解原样留意大利语，留 round1 裁定（与 it-pt 裁定相同）。

## 渲染（第二轮重派，锁协议 45 分钟 cap）

- 第一轮（2026-12-02 10:18–10:38 UTC）：20 分钟 cap 到时停手，未取锁、未渲染。
- 第二轮：10:40:13Z 启动锁等待（token `it-nl-fix1-render-2026-12-02T1038Z`，5 秒轮询）；
  锁流转 fr-it-sync-q117 → ja-fr-fix1 → fr-zh-cn-sync-q117，**10:47:35Z 取锁**；
  内存可用 1249MB（>500MB 门），磁盘 150G 已用 105G、可用 45G。
- 渲染：版目录内 `run.py`（SVG，150 题：A2 47 / B1 70 / B2 33；页分布 {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}），
  再 `render.py`（cards PNG + print PDF + webpdf.py web PDF）。未直接 import content*.py；未 commit/push，未跑 lint --write，未碰其他周。
- 锁于门禁完成后释放（释放前验 owner.txt 仍为本 token）。

## 新产物（fix1 后，旧版 2026-12-02 04:56–57 已替换）

- Print PDF：`La-Lucerna-VOL7-it-nl.pdf`，12,070,894 B，8 页，sha256
  `bf7a383df4a42bca9e019066831a25ee2b6223de568c03fa2127de439d5db94b`
- Web PDF：`La-Lucerna-VOL7-it-nl-web.pdf`，1,071,515 B，8 页，sha256
  `2e6298f21d2278b6f74d69568ded02086d8b2417fc3d5240fe98c2355666c1a9`
- Text：`2026-w50-it-nl.text.md`，44,610 B，1323 行，sha256
  `2fede336c2e777612a6e76bef7dccadc98c4fc57d29ae1c7cbcf9410a5c99ac4`
  （fix1 后 07:21 重导，渲染未改源码，SHA 与渲染前一致）
- Cards：`cards/` P1–P8 PNG 1950×2700，共 6,933,558 B。
- SVG sha256（门禁实测）：p1 `199aae3ab0a85ff6184b70eb26e02f235090d51fa863674f359b8a263ddfc13a`、
  p2 `5d39052aad1f38104e60d6d3370bd1423f7396043ea1b4993a20a81acf31e88d`、
  p3 `9239c2c42f267b1a694784b35e83a47ac91dace5514be8447c08941e503dda7f`、
  p4 `917a8a84ae61b1a57f1a8e1b82db06b63313a57ed9882272ae975593e2184a9d`、
  p5 `fb130333a8842a43902fac35cd741adc7cac7f8d6675df4cb66311f2197a8330`、
  p6 `f3cc0b560b8a5cf59e7f042f430237332e7cfad9177d9d213796faa8425117de`、
  p7 `d26e3a3e8d7198b4232cecad07adedcc76bfd22809565dba24859449ca2397c3`、
  p8 `47ea7a009f59c606685219da7b2f0c4e8cbe60404562dbe4f59394815fe51027`。
  仅 p2、p4、p8 变（fix1 改动所及：P2/P4 指引、P8 两键）；p1、p3、p5、p6、p7 与修前一致。

## 新产物核对（fix1 在位）

- Print 与 web 全文：`Koppel woorden` 各 3 处，长版 `Koppel woorden aan definities` 各 0 处。
- P8：`45. Santa Lucia è domenica 13 dicembre. — Soggetto + verbo + data`、
  `134. Il sorteggio è a Belfast. — Soggetto + verbo + luogo`。
- .text.md 与新产物一致：`Koppel woorden` 3 处、长版 0 处；Q45/Q134 意大利语键在位；
  RISPOSTE 附录 1–150 齐全（distinct 150，missing=[]，extra=[]）；
  RISPOSTE 184 行中 19 行与 print 文本逐行比对未命中，逐项核查均为 P8 综合题题干
  （填空线/选项换行所致，题干词与答案键均在 P8 文本内，非缺失）。

## 机械门禁（渲染后全量重跑，`scratch-it-nl-fix1/gates-nl-fix1.log`、`gates-nl.json`）

- `freeze.py baseline`：**8/8 SVG byte-identical**，核心 SVG 未动（`freeze-baseline-nl.json`）。
- `freeze.py diff` 核心 vs 本版：rc=0；新增 CJK 36 字，全为 U+3000（家具分隔符）；
  新增 Latin 串 372 条，均为荷兰语讲解层（工具按 CJK 版口径一律标 unexpected，属口径标注）。
- `p8.py extract`：150/150 noted。`p8.py compare` vs 核心：**CLEAN**，missing=[]，extra=[]，
  keydiff=[150]——与 it-pt 相同，属 Scrittura 注解改向（Q150 键 `(open opdracht) — Voorbeeld in kader H (91 woorden)`，
  核心该键为空），信息性，非回归；45、134 已消除。
- `occlusion_audit.py`：自检 OK（6 类 planted 全触发）；**0 flags**，核心 0 flags，NEW vs core 0——P4 TEXTX 已消除。
- `boxtitle_check.py`：**0 DEFECT**，24 titles，209 body lines。
- `spill_sweep.py`：**0 SPILL**，29 boxes，62 candidates，62 OBSERVE。
- Print/Web 文字层：各 8 页，各 **45,382 B，逐字节相同**（pdftotext；PyMuPDF 逐页 sort 文本亦相同）。
- P8 最小字号：print 与 web 均为 **9.75pt**（PyMuPDF 实测，恰为 SOP §1.1 下限，与核心同）。

## 待 round1 裁定

- 38 条动词范式注解原样留意大利语（未动）。
- P8 最小字号 9.75pt（下限值，与核心同）。
- 本版未定稿：修完 ≠ 定稿，须另派独立全量校对一整轮零问题。

---

# FIX1b — 2026-12-05 · R2-1（P5 E TU 指令句漏译）

版：`production/2026-w50/2026-w50-it-nl/`（目标语 it，读者母语 nl；刊期 2026-12-07–2026-12-13，VOL.7）。
执行：it-nl fix1 员，2026-12-05 10:41 UTC 起。依据：`proofread-round2.md`（结论未定稿，唯一问题 R2-1）。
注：本轮 scratch 目录为 `hidden_files/w50/scratch-it-nl-fix1b/`——`scratch-it-nl-fix1/` 已是
2026-12-02 fix1 的存档目录（上文），为不覆盖其门禁记录，本轮另建 fix1b 目录。

## 改动（仅一处内容改动；答案键不动）

根因核实：渲染路径直接读版内 `content*.py`（P2/P3/P4 的荷兰语 etvous 串已在源码内，
`content12.py:200`、`content34.py:47/153`）；共享 `map_it.py` 是生成期工具，
fanout 时把意大利语串替换为荷兰语写入源码——nl 段缺 P5 这一条，
故 `content56.py:48` 仍留意大利原文。只改源码处不能过 adjudicate（反向
map 还原不到核心），只补 map 不能改版面；两处都改：

| 位置 | 改动 |
|---|---|
| `content56.py:48`（版内硬编码源码，P5 E TU 框） | `E tu? Quale giovane cantante ti piace di più? Scrivi due frasi in italiano.` → `E tu? Quale giovane cantante ti piace di più? Schrijf twee zinnen in het Italiaans.`（提问句意大利语题面不动，只译指令句） |
| 共享 map `hidden_files/w50/scratch-it-fanout-B/map_it.py:472`（新增，nl 段 etvous 块末，P5 位置） | `"E tu? Quale giovane cantante ti piace di più? Scrivi due frasi in italiano.": "E tu? Quale giovane cantante ti piace di più? Schrijf twee zinnen in het Italiaans."` |

- map 改动仅此一条目；pt 段（:263）、ru 段（:679）及其他语言段一字未动。
- 改前核验（源码 .py/.md）：旧意大利语句仅 `content56.py:48` 与待重生成的
  `.text.md:567` 两处；新荷兰语句在 `content56.py:48` 在位，其余 3 条 etvous
  荷兰语句未动。核心 `core-it/content56.py:48` 仍为意大利原文（冻结核心，未动）。
- adjudicate 预检（渲染前，源码级）：`adjudicate_it_B.py nl` **PASS**（反向
  map 后与核心逐字节一致）。
- 附带发现（不在本版核对范围，报协调员）：round2 报告称 ru 段“只有 3 条
  etvous 译文、缺 P5 这条”，但现盘共享 map 的 ru 段已有第 4 条（:679，
  `…Напишите два предложения по-итальянски.`，与 675–677 的 `Напиши` 人称不一）——
  疑为 ru-fix 员后续补入；it-ru 版是否存在仍按 KIT（仓内无该版）为准，本轮未展开核实。

## 渲染记录

- 取锁：goals 侧 `hidden_files/w50/render.lock.d`，token `it-nl-fix1 2026-12-05T10:42:39Z pid=44115`，
  10:42:39Z 起 5 秒轮询，10:49:08Z 取到（前 holder `zh-cn-sync-A-20261205-1016-pid38871` →
  `zh-cn-pt-fix1-20261205T1057Z-pid48612` → `zh-cn-sync-A-fr-gates-20261205-1048-pid51074` 依次释放；
  未清任何 stale 锁）。渲染前可用内存 1003MB（≥500MB 门）。
- 渲染 10:49:14–10:50:01Z：`run.py` rc=0、TOTAL 150、零 OVERFLOW；`render.py` rc=0（print + web 双出）；
  `export_it_B.py nl` rc=0。`verify_fix1.py` 全过：新荷兰语句在 p5 SVG / `.text.md` / print PDF
  文字层各 ×1，旧意大利语句各 ×0；其余 3 条 etvous 荷兰语句各 ×1 未动；`6ª` 排名句 ×1、`18.20` ×3、`7ª` ×0。
- 仅 p5 SVG 变（`fb130333…` → `e1523e8d…`），其余 7 张 SVG 与渲染前逐字节相同（presync/postsync 对比）。
- 锁于门禁完成后验 token 一致释放（`release-lock-fix1.sh`，10:50 后；锁目录留空，未删目录）。

## 门禁（渲染后全部独立重跑，全绿；日志在 `hidden_files/w50/scratch-it-nl-fix1b/`）

| 门禁 | 结果 |
|---|---|
| freeze baseline | **8/8 SVG byte-identical**（build-copy 已删，省盘） |
| freeze diff（core build 16 SVG vs 本版） | rc=0；新增 CJK 36 字（全为 U+3000 家具分隔符）；新增 Latin 串 374（讲解层；较 fix9+fix10 轮的 372 多 2，系本轮荷兰语句换行分段所致，逐项核对仅 P5 一处 etvous 换串：added `di più? Schrijf twee zinnen in het` / removed `di più? Scrivi due frasi in italiano.`）；核心修正串 added/removed `17.30`/`7ª`/`18.20`/`6ª` 均为 0 |
| 冻结裁决 `adjudicate_it_B.py` | **PASS**（渲染前源码级预检亦 PASS） |
| p8 extract | **150/150**（noted set 1–150） |
| p8 compare vs 核心 | **CLEAN**，missing=[]、extra=[]、keydiff=[150]（Q150 注解改向，信息性，与 build 11 同） |
| occlusion_audit | 自检 OK（6 类 planted 全触发）；**0 flags** |
| boxtitle_check | **0 DEFECT**（24 titles，210 body lines；较前轮 209 多 1 行，系 P5 荷兰语句多折一行） |
| spill_sweep | **0 SPILL**（29 boxes，64 candidates，64 OBSERVE） |
| sweep_it_B（溢出扫查） | **0 flags** |
| print/web 文字层 | 各 8 页，PyMuPDF 逐页 sort 文本相同；pdftotext 各 **45,770 B，逐字节相同**（前轮 45,762 B，+8 B 为新荷兰语句更长所致） |
| P8 最小字号 | print 与 web 均为 **9.75pt**（keys-zone 与整页最小值同，恰为 SOP §1.1 下限） |
| .text.md 答案 | 1323 行，numbered 行 300、distinct 150 |

## 目检（8 卡逐张，P5 重点复检）

- P5（重点）：E TU? 框印 `E tu? Quale giovane cantante ti piace di più? Schrijf twee zinnen in het Italiaans.`，
  提问句意大利语、指令句荷兰语，3 行收在框内，无溢出/重叠；Sanremo 六进一、Mina 图 + 出处正常；练习区完整。
- P1：干净，无溢出；`IL GIRONE (TO-FILL)` 为核心原有占位。
- P2：presepe 句在位、Q18 题干 `(andare)` 在位、`18.20` 三处在位、E TU 荷兰语在位；无溢出。
- P3：干净，无溢出；Verdi 图 + 出处；E TU 荷兰语在位；Torino TO-FILL 为核心原有占位。
- P4：三处 fix9 补入均在位（pareggi / rimonta / girone）、`Koppel woorden` 短版在位、E TU 荷兰语在位；
  classifica + 15 轮赛程表 + 练习区完整；无溢出。
- P6：copertura 句在位、UEFA 框 `è 6ª con 9,214 punti` 在框内、图表 + 练习区完整；无溢出。
- P7：三级语言点、ERRORI TIPICI、LA PAROLA、读者来信、下期预告均正常；Manzoni 图 + 出处；无溢出。
- P8：150 题题面 + 全部答案与简析完整（Q45/Q134 意大利语原键在位，Q150 范文 91 词）；Vermeer 图 + 出处；无溢出。

## 最终文件

| 文件 | 字节 | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL7-it-nl.pdf`（print） | 12,071,143 | `bf4349caf87eb198aa2c4b7300e53ad7833b49ae18efcd8489f39caab8feb986` |
| `La-Lucerna-VOL7-it-nl-web.pdf`（web） | 1,071,768 | `1dc3a79e2b249ab430a39acd6be066f2faed09a786ae208ee2f6245bb496bd93` |
| `2026-w50-it-nl.text.md` | 44,979（1323 行） | `02bc55a92a26dcf20432bb93886f1d0d58059c23f2f091d91cfde0003360cbb6` |
| `cards/` | 6,985,927 B | — |

- SVG 8 张：仅 p5 变（`fb130333…` → `e1523e8d…`），其余 7 张与 fix9+fix10 轮逐字节相同。

## 注

- 修完 ≠ 定稿：round3 全量校由协调员另派。
- 本轮未跑 insert.py，未 commit，未 push，未发 Discord；未跑 `node lint.mjs --write`，
  未手改 index.json；未动其他周、其他 it 版。
- 日志：`hidden_files/w50/scratch-it-nl-fix1b/`。
