# FIX1-LOG — W50 it-ko（round1 D1–D6 修复，重渲染 2026-12-05）

- **版**：`2026-w50-it-ko`（目标语 it，读者母语 ko），刊期 2026-12-07–2026-12-13，VOL.7
- **修复员**：it-ko fix 员（fix1）。**修完 ≠ 定稿**：须另派 round2 完整一轮全量校对零问题才算定稿。
- **依据**：`proofread-round1.md`（2026-12-05 01:54 核验，6 项）+ 协调员 01:50 最终裁定（6ª 正确）
- **纪律**：只修 D2–D5，不动其他内容，不动核心；无 commit、无 push、无 rebase、无 lint --write、无 insert.py、无 Discord；未运行 dump_reg.py；freeze --out 指到 goals scratch，未指版目录。

## 0. 源码状态（到手即是已修状态）

到手时 `content*.py`（mtime 2026-12-05 01:52 UTC）已含 D1–D5 全部源码修正——为上一任 fix1 attempt（01:52–01:55）所做，该 attempt 只等到渲染锁（先被 fix8 占用，后被 it-en-fix1 占用）即中断，未渲染。本次核验在位后**未改任何源码**，只重渲染：

| 项 | 源码位置 | 核验结果 |
|---|---|---|
| D1 | `content56.py:184` | 已是 `6ª`（`7ª con 9,214` 在 `content*.py` 中 0 处） |
| D2 | `content12.py:176`、`content7.py:116–117` | 已是 `나흘` ×3（`나흐` 在 `content*.py` 中 0 处） |
| D3 | `content56.py:12`、`content56.py:49/55` | 已是 `젊은이` / `젊은` ×2（`젖은` 在 `content*.py` 中 0 处） |
| D4 | `content12.py:15` | 已是 `매주 이탈리아어로`（`이탈리아인이 읽는` 在 `content*.py` 中 0 处） |
| D5 | `content8.py` A 节（Q117–119，REG note 字段） | 已是韩语讲解：117 `두오모 성탄 시장은 12월 1일에 열어요.`、118 `사라 산레모 결승은 12월 11일이에요.`、119 `예산안 수정안은 약 6,558건이에요.` |

`bslib4.py:23–24` 核实：`f.ex(level, typ, key, note, body…)` 的第 4 个位置参数即 REG `note`，P8 附录 `content8.py:133` 按 `{n}. {key} — {note}` 印出，故改 note 即补讲解。

## 1. 渲染（2026-12-05 04:07–04:09 UTC）

- 锁：`/home/hatch/workspace/weekly-git/tools/render.lock.d`，noclobber 取锁、读回验 token，一次即得（`it-ko-fix1-2026-12-05T04:07:51Z`），5 秒轮询；渲染前 `free -m` available 1633MB（≥500MB 门）；用后验 token 释放。**未碰** goals 侧 `render.lock.d`（当时 holder 为 `it-en-fix1-2026-12-05T01:59:14Z`，未删未改）；tools 锁释放后随即被 `it-sync-B-fr` 取走。
- 脚本：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-ko-fix1/render-fix1b.sh`，日志同目录 `render-fix1b.log`（上一任的 `render-fix1.sh` 未用：它指 goals 锁、120 秒轮询，与本次 brief 不符，原样保留）。
- 步骤：`run.py` rc=0（150 题，分布 {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，A2 47 / B1 70 / B2 33，model words 91）→ `render.py` rc=0 → `webpdf.py` rc=0（410 distinct chars）→ `export_it_c.py ko` rc=0（.text.md 46,466 B，150 题，663 recorded strings）。
- 渲染后核验（SVG + .text.md + print PDF 文字层）：P6 `6ª con 9,214` 各 1 处、`7ª con 9,214` 0 处；`나흐`/`젖은` 在 svg 中 0 文件；`나흘` 3 处、`젊은` 2 处；P1 masthead `매주 이탈리아어로` 在 p1 SVG 与 print P1 文字层均在位，旧译 0 处；.text.md 附录 117–119 已为韩语（见 §2）。

## 2. 三产物新 SHA-256 与大小（渲染 2026-12-05 04:08–04:09 UTC）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `La-Lucerna-VOL7-it-ko.pdf` | 13,289,030 B，8 页 | `5d6cdc496362c9e104f382fbc84a1a3dfb6e5190cd273ec9239f1102a50824b6` |
| web PDF `La-Lucerna-VOL7-it-ko-web.pdf` | 1,272,492 B，8 页 | `8b55c97642fa742f44f037a87b41e88f0ce47d62ca60a278baa8228a8588358d` |
| 文本 `2026-w50-it-ko.text.md` | 46,466 B，1329 行 | `6409f6ec44d67e76cdc78ec92bb33dac08f57088491be4d1c4d0719f316659af` |

旧值（round1）：print 13,288,879 B `62ee2c9c…`；web 1,272,043 B `d09ff5e8…`；text 46,478 B `c6eb47fc…`。Cards 合计 7,235,024 B。

核心对照（fix8 build 14，渲染 2026-12-05 01:53–01:54 UTC；本次实测，未动）：print 12,066,158 B `b9bfeab416e5bb2e6b0efef4dbbadda07249eb1143675ce7c52c9d72a27a0004`；web 1,066,915 B `ec381be1c72b654491afe3e117e87a9f382556683f3027c65acc545d4a906579`；text 43,671 B `28116515eb36ac196ab388497e31cc9073b194d74ca595867d5ff367903062d9`。

## 3. 门禁结果（全部独立重跑，输出在 goals scratch `scratch-it-ko-fix1/`）

| # | 门禁 | 结果 |
|---|---|---|
| G1 | freeze.py baseline（核心自复现） | **8/8**，8 张 SVG 逐字节相同（另逐一 sha256 复核：p1–p8 全 OK；核心 SVG 渲染前后未变）。**D6 已回 8/8**：核心源码自 fix8 build 14 渲染后未动。 |
| G1b | freeze.py diff（核心 vs 本版） | rc=0；新增 CJK 2981 字（round1 为 2949，+32 恰为 D5 三条韩语讲解所致；D2/D3 为等长替换、D4 译文缩短不增字），新增 Latin 串 240（与 round1 实测一致，全部为讲解层引用）。 |
| G2 | p8.py extract | **150/150 noted** |
| G3 | p8.py compare vs 核心 | **CLEAN**，missing=[]，extra=0，keydiff=[150]（Q150 指向模范答案，信息性；与 round1 同）。注：`--core-dir/--target ko` 形式会找不存在的 `p8-siheom.svg` 而报错，改用 `--core-p8/--edition-p8` 显式路径跑通。 |
| G4 | occlusion_audit.py | 自检 OK（6 类 planted 全触发，干净对照静默）；**本版 0 flags，核心 0，NEW vs 核心 0** |
| G5 | boxtitle_check.py | **0 DEFECT**，32 titles，310 body lines，0 OBSERVE |
| G6 | spill_sweep.py | **0 SPILL**，29 boxes，131 candidates，131 OBSERVE |
| G7 | print/web 文字层逐页一致 | 8 页逐字节相同：p1 4970、p2 5119、p3 4909、p4 4630、p5 4113、p6 4967、p7 4966、p8 13610 B；合计 47,284 B（round1 为 47,295 B，-11 B 为 D4 译文缩短 + D5 韩语讲解替换所致） |
| G8 | P8 最小字号 | print 与 web 均为 **9.75pt**（PyMuPDF 实测，恰为 §1.1 下限，与核心同） |
| G9 | .text.md 答案附录 | distinct 150，missing=[]，extra=[]；全文 `^\d+\. ` 共 300 行 |

门禁脚本与日志：`gates-fix1.sh` / `gates-fix1.log`（`p8-compare` 的 `--total` 漏参首跑报错后已用显式路径重跑，见本文件 G3 注；其余 rc 均为工具真实返回值——注意 gates 脚本里经管道的 `rc=$?` 取的是 tail 的返回值，不作工具结论）。

### 附：冻结裁决 adjudicate（不在本次门禁清单内，额外重跑，供参考）

- 用新鲜的 `freeze-diff-ko.json`（本次生成）重跑 `adjudicate_it_c.py ko` → **Layer B（渲染串）0 未解释 / 0 未解释，干净**；**Layer A（源码字面） flagged 12 条**， verdict FAIL（rc=1），日志 `adjudicate-ko-fix1.log`。
- 12 条逐一核对，**全部恰为本次 D2–D5 的修正本身**：REMOVED 3 条为 117–119 的意大利语旧 note（核心原文）；ADDED 9 条为 `GIOVANI　젊은이`、`OGNI SETTIMANA IN ITALIANO　매주　이탈리아어로`、117–119 三条韩语讲解、`어떤 젊은 가수가…`、나흘 ×3。原因：裁决池（`tables_ko.py` SEG/EVOUS_EXTRA、`furniture_it_c.py` FURN['ko'] band_titles）仍存旧的错误字面（나흐/젖은/旧 masthead），未随修正更新——池过期，不是内容缺陷。
- 处理：**未改池**。改池属共享 fan-out 工具改动（同池亦服务 it-ja/it-zh-cn/it-zh-tw 的同类 D5 缺口），超出本次 brief（只修 D2–D5 + 所列门禁）与本次定稿口径；留待协调员决定是否由 fan-out 侧统一更新池（NOTES 补 117–119 三条、SEG/EVOUS_EXTRA 与 band_titles 跟进新字面）后再重跑。注意：用默认旧 `freeze-diff-ko.json`（12-01）跑会得到另一份 FAIL（报的仍是已不存在的 나흐/젖은旧串），须以本次新鲜 JSON 为准。

## 4. 卡片目检（8 张全看，重点为 6 处修复点）

- P1：masthead 副标 `매주 이탈리아어로` 在位，无溢出/重叠。
- P2：해설 `…하루 휴가를 내서 나흘을 쉬는 것.` 在位；Gubbio 三处 `18.20` 均在位；无溢出/重叠。
- P5：版头 `GIOVANI　젊은이`、E TU `어떤 젊은 가수가 가장 좋아요?` 在位；无溢出/重叠（中部留白同 round1 O5，未动）。
- P6：`Nel ranking stagionale l'Italia è 6ª con 9,214 punti.` 在位，与框标题 `L'Italia insegue il quinto posto` 自洽；无溢出/重叠。
- P7：FRASI `토요일부터 화요일까지 나흘 휴가.` / `하루 휴가를 내서 나흘을 쉬어요.` 在位；无溢出/重叠。
- P8：RISPOSTE 附录 117 `두오모 성탄 시장은 12월 1일에 열어요.`、118 `사라 산레모 결승은 12월 11일이에요.`、119 `예산안 수정안은 약 6,558건이에요.` 在位；附录三栏完整，无溢出/重叠。
- P3、P4 未改源码，仅确认重渲染后版面与 round1 一致（无新增溢出/重叠）；TO-FILL 7 处原样保留。

## 5. D1/D6 复核结论

- **D1（P6 6ª）**：修好。只重渲染，源码未动；成品 P6、SVG、.text.md、print/web 文字层四处一致为 `6ª con 9,214`，`7ª` 0 处。
- **D6（freeze baseline）**：已回 **8/8**。核心侧 fix8 build 14 已渲染落地且其后核心源码未动，本版重渲染后 freeze baseline 8 张全同；无核心侧残留原因。
- D2–D5 均已在成品中核验在位（SVG + 卡片目检 + .text.md）。

## 6. 待 round2

- 本版仍**未定稿**：须另派独立全量校对一整轮零问题。
- round1 观察项 O1–O6 未动（O6 KIT 核心指纹过期问题：本次已在 WEEKLY-KIT.md 中把核心指纹更新为 build 14 实测值）。
