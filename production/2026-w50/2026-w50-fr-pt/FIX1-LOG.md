# W50 fr-pt FIX1 日志（2026-12-01）

- 版次：2026-w50，VOL 7，fr-pt（法语正文 × 葡萄牙语讲解）
- 依据：`proofread-round1.md`（2026-12-01，结论未定稿，5 项 F1–F5）
- 执行：fix1 员，2026-12-01 08:23–08:43 UTC
- **状态：源码 5 项已全部修复并核实；重渲染已完成（2026-12-01 13:37–13:39 UTC，第 4 轮接续员取锁成功）——新 print PDF SHA `56162409…`、web PDF `dc48ac6d…`、.text.md `497766a1…`；全部门禁重跑全绿（见 §五、§七）。修完不等于定稿，定稿须另派 round2 全量校对。**

## 一、源码修复（5/5，全部已核实）

| 项 | 位置 | 改前 | 改后 | 核实 |
|---|---|---|---|---|
| F1（严重，P6 已印出） | `expl.py:133` `box_senat` | `O texto volta à Assembleia.` | `O texto vai para a comissão mista.` | grep 确认；`expl.py:47` g6（`o texto volta à Assembleia`，nouvelle lecture 语境正确）与 `:118` date_7（`a Sécu volta à Assembleia`）**均未动** |
| F2（严重，P8 答案 72 已印出） | `expl.py:297` `n_fill5f` | `Ir ao cinema` | `Ir ao Futuroscope` | grep 确认；题干 `content56.py:46` 地点 Futuroscope 一致 |
| F3（中等，潜在未印出） | `expl.py:316` `n_gp3` | `quatro tempos: choisir` | `quatro infinitivos: choisir` | grep 确认；P7 gp3 讲解本身已正确 |
| F4（严重，P1 已印出） | `expl.py:18` `badge` + `tools/tables.json` `columns.pt.badge_template` | `… — A EDIÇÃO PARA OS LEITORES DE LÍNGUA PORTUGUESA` | `… — A EDIÇÃO PARA OS LEITORES PORTUGUESES` | 见下节 |
| F5（轻微，P6 已印出） | `expl.py:74` `head_lire` | `LIRE LE CALENDRIER　HORÁRIO` | `LIRE LE CALENDRIER　CALENDÁRIO` | grep 确认 |

- Q58：按任务裁决通过，**绝未列为问题、绝未动**（J11 Marseille 2–3 Le Mans，2026-11-22，Vercruysse 90e+5 绝杀）。
- 未动其他任何文件：`content*.py`、`bslib4.py`、`svglib.py`、`run.py`、`render.py`、其余 expl 键均未改；未 commit、未 push、未跑 insert.py、未跑 lint --write、未手改 index.json、未碰其他周、未发 Discord。

## 二、F4 badge 修法与实测

- 修法：缩短尾句。`A EDIÇÃO PARA OS LEITORES DE LÍNGUA PORTUGUESA` → `A EDIÇÃO PARA OS LEITORES PORTUGUESES`（删 `DE LÍNGUA`，省 9 字符）。
- 实测（Newsreader-Regular 16pt，PIL getlength，居中 x=975，`content12.py:34`）：
  - 改前宽度 930.4px，右缘 **1440.2**（= 报告值；侧栏左缘 1439.5，末字 A x 1435.9–1448.0 被盖）。
  - 改后宽度 842.5px，右缘 **1396.3**，省 87.9px，低于侧栏左缘 43.2px 余量。
- 同步改动：`tools/tables.json` 仅 `columns.pt.badge_template` 一条（原始 U+3000 字符保留，文件其余字节未动；pt footer、其余各语 badge 均已核对未变）。改前已备份至 `hidden_files/w50/scratch-fr-pt-fix1/tables.json.bak`。其余 fr 各版右缘 1072.5–1433.0 均未溢出，**未动其他版**。
- 待验：重渲染后须在 P1 卡面目检确认末字 `A` 完整可见，并实测 SVG 中 badge 文本右缘。

## 三、渲染锁轮询记录（未取到锁）

- 锁：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/render.lock.d/owner.txt`
- 08:23:52 首次查：`fr-zh-cn-fix1-7274 2026-12-01T08:21:44Z`（仅 2 分钟，不 stale）
- 轮询中所见换手：08:25 `[es-c1-sync-B 2026-12-01T08:25Z pid 13133]` → 08:30:42 `de-core-fix2` → 08:37:40 `zh-cn-b-fix1-it-19257` → 08:40:57 `zh-cn-b-fix1-pt-27385`（08:43:23 仍持有）
- 15 分钟轮询（08:25–08:40）+ 2.5 分钟续轮询至 20 分钟超时（08:43:23），锁始终有人持有；无一刻空闲，未满足 stale 条件（>30 分钟且无渲染进程），故未强行取锁。
- 磁盘：`df` 97G 已用 / 53G 可用；内存：可用 957MB（08:23）/ 1524MB（08:36），渲染内存门（≥500MB）当时满足，但未进入渲染。

## 四、待办（续派时按此执行）

1. 取锁（noclobber 原子创建 owner.txt，标记 `fr-pt-fix1`；释放前读 owner.txt 校验是自己的标记）。
2. 渲染前查 `free -m`（可用 <500MB 则等待）；`run.py` 全量 → `render.py` → `webpdf.py`（绝不单跑 content8.py）。
3. 重导 `.text.md`：用 `hidden_files/w50/scratch-fr/export_fr_w50.py`（见 `scratch-fr-fanout-B/reexport_all.sh`，pt 标题 `Le Lucerna　SEMANÁRIO FRANCÊS VOL.7`、副标题 `Semana de 7–13 de dezembro de 2026　150 exercícios　A2–B2　Textos em francês　Explicações em português`），diff 核对仅改动处变化。
4. 全部门禁：freeze 8/8（对 core-fr）、p8 extract/compare CLEAN、occlusion 0、栏头扫查 `sweep_fr.py` 0、print/web 文字层逐字节一致、P8 ≥9.75pt（目标 11.25pt）、8 卡目检（重点 P1 刊头 badge 末字完整、P6 F1、P8 答案 72）。
5. 更新本日志与 KIT §四指纹（新 PDF SHA、.text.md SHA、SVG SHA），然后**另派 round2 全量校对**（SOP §8.4）。

## 六、续跑取锁记录（2026-12-01 11:02–11:22 UTC，接续员）

- 10 秒轮询 120 次（20 分钟）始终有人持有，未取到锁，按规则停手；未渲染、未改任何产物。
- 换手：es-pt-fix2 → en-fanout-B-nl → en-fanout-B-ru → es-c1-syncA → pt-fanout-B → es-c1-syncC（超时时仍持有）。无一满足 stale 条件，未强行取锁。
- 内存 available 560–1258MB，渲染门满足，但未进入渲染。源码五项 11:02 复核仍在位，旧文句 0 残留。
- 状态文件：`hidden_files/w50/scratch-fr-pt-fix1/STATUS-fix1.md`；轮询日志 `acquire2.log`。

## 五、门禁结果

- 本轮重渲染后全部门禁重跑，全绿（2026-12-01 13:42–13:43 UTC，日志 `hidden_files/w50/scratch-fr-pt-fix1/gates-fix1.log`）：
  - freeze baseline（core-fr 重跑）：**8/8** SVG 逐字节一致，core 完整性复核通过。
  - freeze diff（core vs 本版）：rc=0；新增拉丁串 472（均为葡萄牙语讲解层）、移除 445（法语讲解层/家具串）；新增 CJK 40 个，全为 U+3000 全角空格分隔符。F1/F2/F4/F5 的新文句均在新增串中（`— O texto vai para a comissão mista.`、`72. aller (Ir ao`、`CALENDÁRIO`、`EXPLICAÇÕES EM PORTUGUÊS — A EDIÇÃO PARA OS LEITORES PORTUGUESES`）；F3 新文句不在印出串中（见 §七）。
  - p8 compare（对 core-fr P8）：**CLEAN**，noted 121/121，missing=[]、extra=0；keydiff=[150]（写作题键：core 法语 `Question ouverte — …` vs 本版葡语 `Pergunta aberta — …`，讲解层译文，预期差异，非门禁失败）。
  - occlusion_audit：自检 OK（6 类阳性对照全触发），本版 **0 flags**。
  - boxtitle_check：40 titles、278 body lines，**0 DEFECT、0 OBSERVE**。
  - spill_sweep：33 boxes、112 candidates，**0 SPILL**（112 OBSERVE，均非溢出）。
  - print/web 文字层：pdftotext 各 **50,739 字节，逐字节一致**。
  - P8 最小字号：**11.25pt**（PyMuPDF 实测 print PDF 第 8 页 505 spans，达 SOP §1.1 目标值）。
- 唯一构建警告：`HEAD TOO WIDE [P6-ex]: LIRE LE CALENDRIER　CALENDÁRIO`（F5 改长所致）。裁定为非缺陷：实测栏头右缘 528.1px，距右侧 B1-83 芯片（x=538.5）留 10.4px，下划线止于 510.5；P6 卡面目检文字完整、无重叠、无截断。

## 七、FIX1 重渲染与门禁（2026-12-01 13:37–13:43 UTC，接续员第 4 轮）

- 取锁：前台 5 秒紧轮询，13:34:29 起，32 次尝试后 13:37:08 取到（前任持有者 de-core-fix3，13:34:03–13:37:08）；token `fr-pt-fix1-round4-5650-20261201T133429Z`，轮询日志 `acquire4.log`。渲染前内存 available 1206MB（≥500MB 门）、磁盘 52G 可用。
- 渲染：`run.py` rc=0（150 题，A2 52 / B1 75 / B2 23；除上条 HEAD TOO WIDE 外零警告）→ `render.py` rc=0 → `webpdf.py` rc=0（50,739 text bytes）。日志 `render-fix1.log`。
- 重导 `.text.md`：`scratch-fr/export_fr_w50.py`，diff 恰 4 行——F4 badge、F5 栏头、F1 box_senat、F2 答案 72；F3 不在 .text.md 导出范围内（其注记在 P8 按长度规则不印出，见下）。
- 新成品指纹：print PDF **11,030,617 字节** SHA-256 `561624093752d719e2fdda29f6210590d6bd02f6e8bf3ef6999c8ab8cf31a138`；web PDF **1,131,901 字节** SHA-256 `dc48ac6d26eb700cb8dfc62c100d4d28aa6ccf0884dfcf441627f43e799b1adc`；`.text.md` **50,447 字节** SHA-256 `497766a1608a8ef4daa547ac97aa0967967b4e4b91dcd5321d4cf724589eadfc`。SVG SHA 仅 p1/p6/p8 变（F4/F1+F5/F2 各在其页），p2–p5、p7 与 round1 逐字节相同。
- F3 核实：`n_gp3` 注记按 `content8.py` 印出规则（P7 题、注记 >10 字符、`PRINT_NOTES` 未含 99 号）不印出——P8 印为 `99. choisir` 无注记，与邻题 97/98 的印出形态一致；新旧文句在全部 SVG 与 PDF 文字层中均为 0 残留。源码 `expl.py:316` 已修，登记表一致。
- P1 卡面目检：badge 末字 `S`（PORTUGUESES）完整可见，SVG 实测右缘 1396.3px、距侧栏左缘 1439.5 有 43.2px 余量；P6 卡面目检：F1 新句在 LES PHRASES DES JOURNAUX 框内完整，F5 栏头完整无重叠。
- 释放锁：13:41:49 验 owner.txt 仍为本轮 token 后删除（未碰他人锁）。未 commit、未 push、未跑 lint --write、未手改 index.json、未碰其他周。
- **待办：另派 round2 全量校对（SOP §8.4）；定稿前本版不入仓。**
