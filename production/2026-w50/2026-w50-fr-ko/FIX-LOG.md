# Q63 n_photo2 注记修复日志 — 2026-w50 fr-ko（VOL.7）

- 修复员：fr-ko Q63 fix 员（父线任务）；任务时间 2026-12-04 23:22 EST（2026-12-05 04:22 UTC）起。
- 依据：fr-ko proofread-round4（2026-12-02，唯一问题 = Q63）+ `SYNC-LOG.md`（fix4 同步）；SOP 本地版 commit 1462daca。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-q63-fix/`（`build-ko.log`、`gates-ko.log`、`verify-q63-ko-pre.log`、`freeze-diff-ko.json`、`probe-cjk-ko.log`、`sha-before.txt`）。
- 本日志只针对 Q63。修完 ≠ 定稿：定稿须另派 round 重校（SOP §8.4）。
- 备注：`ledger.md` 1640 行将本版记为「重新确认定稿」（系前任无重渲染修复后的登记）；本轮为源码已改、产物待渲染的续作，重渲染后仍须 fresh round 重校，定稿与否由协调员裁定，本日志不宣布定稿。

## 0. 源码状态：进场时已是改后状态，本轮一行未改

- Q63 源码修复已由前任修复员完成（2026-12-02 ~13:35–13:45 UTC，第十五任恢复协调员派出；其日志 `hidden_files/w50/scratch-fr-ko-fix-nphoto2/FIX-LOG.md`，KIT §十二）：`expl.py:261` `n_photo2` 由「죄네 감독의 영화 « Changer l'eau des fleurs »」改为「학생들이 투표했다」。前任只改源码、未重渲染。
- 本轮进场核实（只读 `verify_q63.py`，AST 解析 + 文本 grep，未 import 任何 `content*.py`）：`expl.py:261` `n_photo2` = 「학생들이 투표했다」，正确；旧值「죄네 감독의 영화 « Changer l'eau des fleurs »」全卷只剩 2 处——`:232 n_vf5` 与 `:313 n_mcq_b7`，均为 Q30/Q123 的正确 Jeunet 注记，绝不动。
- 核心：`core-fr/expl.py:275` `n_photo2` = "Les élèves ont voté"，正确；本轮未改核心。
- Q63 题干：`content56.py:27-28`「Ydriss a été éliminé... A. par le public B. par les élèves C. par les professeurs」，键 B；正文 `content56.py:19`「les élèves ont voté, quatre voix contre deux, en faveur de Brieuc」。
- Q63 不在 P8 `PRINT_NOTES`（121/150）内：P8 只印裸键 `63. B`；`63. B（` 五层（源码/SVG/print/web/.text.md）计数均为 0。读者面零影响，缺陷只在源码层。
- 未动项：Q117（`jeudi 26`，4 处）与 Q119（`mercredi 18`）均在位；`mercredi 26` 全卷 0 残留。未做 fix4 同步（SYNC-LOG 已记，已完成）；fr-zh-cn B4 已知接受项未动。

## 1. 渲染锁

- 只用 `/home/hatch/workspace/weekly-git/tools/render.lock.d`（noclobber `owner.txt` 取锁、读回验 token、5 秒紧轮询、20 分钟 cap、验 token 释放；未用 goals 侧 `hidden_files/w50/render.lock.d`）。
- token `fr-q63-fix-ko 2026-12-05T04:45:52Z pid-64907`；attempt 1 即取到（2026-12-05T04:45:52Z）；2026-12-05T04:50:02Z 验 token 释放。
- 渲染前可用内存 1093MB（≥500MB 门）；磁盘 93G/150G。

## 2. 重渲染（2026-12-05T04:45:56–04:48:23Z）

- `run.py` rc=0：TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23），零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`。
- `render.py` rc=0：8 卡全出，print PDF 13,391,685 B。
- `webpdf.py` rc=0：web PDF 1,438,375 B，51,527 text bytes。
- `.text.md` 重导出 rc=0：diff 0 行（与旧版逐行一致），547 条目、150 题。
- SVG 8/8 重渲染前后逐字节一致（与渲染前快照 SHA 相同）。

## 3. 三产物（新 SHA/大小）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| 印刷版 `La-Lucerna-VOL7-fr-ko.pdf` | 13,391,685 B | `19db7248376d0175277954ef7a5d9f05220984e079e52f52644290522a15aa81` |
| 网页版 `La-Lucerna-VOL7-fr-ko-web.pdf` | 1,438,375 B | `01576e317bf77e7c5092976340f6871adeab75423c9d0456e0bf6910dfefb6a9` |
| `.text.md` `2026-w50-fr-ko.text.md` | 51,161 B | `a8ce70c8079145adf2f4b05f26f2423a1d7fe80ba7239f4404c38385876513d4` |

- 印刷版与 `.text.md` 与渲染前逐字节相同（SHA 不变）。
- 网页版较渲染前 +11 B（1,438,364 → 1,438,375），SHA 变：fontTools 每次生成随机 6 字符子集前缀所致（与 fr-zh-tw Q63 前例相同）；文字层逐字节一致（print/web 各 51,527 B），非内容变化。

## 4. 门禁总表（全部实测，全绿）

| 门禁 | 结果 |
|---|---|
| freeze baseline（--out scratch） | 8/8 SVG 字节一致；核心 SVG 完整性 OK |
| freeze diff 对核心版 | CJK +2,866（与 round4/sync 相同）；拉丁串 277（round4/sync 为 266；+11 全在 P8，见下注） |
| freeze diff 渲染前 vs 渲染后 | 8 页全部 0 变化（+0/-0 字符串） |
| p8 extract | 121/150（parse: joined） |
| p8 compare（对核心版 P8） | CLEAN，missing=[]，extra_count=0，keydiff=[150]（Q150 自由写作，已知接受项） |
| occlusion_audit | 0 flags（自检 6 类阳性对照全触发） |
| boxtitle_check | 48 titles，567 body lines，0 DEFECT，0 OBSERVE |
| spill_sweep | 0 SPILL（33 盒、153 候选，均为 OBSERVE） |
| sweep（right>1890 或 y>2690） | 0 flags |
| probe_cjk | 3 hits「三」「色」「蛾」——已知假报，见下注 |
| print/web 文字层（整文档） | layout 各 105,961 B 一致；无 layout 各 51,527 B 一致 |
| print/web 文字层（逐页，1–8 页） | 8/8 IDENTICAL |
| P8 最小字号（PyMuPDF） | print/web 均为 min 11.25pt，<11.25: 0，<9.75: 0 |
| .text.md 附录 | distinct 150（1–150 无缺失），TO-FILL 0 |
| Q63 五层核验（verify_q63.py） | 全 OK：源码层新值 1 处、旧值 2 处（n_vf5 + n_mcq_b7）；SVG/print/web/.text.md 层新值 0、旧值 2（SVG 层旧值计 1 为脚本伪影——SVG 文本被切分为相邻 text 元素，片段已核对，Q123 题干与注记在位）、裸键 `63. B` 各 1、`63. B（` 0；Q63 题干 Ydriss 五层各 1；Q117/Q119 在位 |

- 注 1：freeze diff 拉丁串 266 → 277 的 +11 全在 P8，新增 11 串、移除 12 串均为核心侧改动——core-fr fix5（Téléthon 日期错位，`content8.py:115/:193` 改写；核心 P8 SVG 于 2026-12-05 04:36Z 重渲染）所致；本版 P8 SVG 逐字节未变。fix5 向 fanout 的同步由协调员另派，不属本轮 Q63 范围，本轮未动。
- 注 2：probe_cjk 3 hits 为已知假报——「三色蛾」是刊头飞蛾品牌字，位于共享 `assets/lucerna-moth.svg` 的 `<title>Lucerna 三色蛾</title>`（SVG 元数据，不渲染、不进文字层）；核心版 P1 SVG 同样含 1 处；KIT §四已裁定假报，与 C 组 ko 裁定一致。韩语讲解层无汉字漏入。

## 5. 卡片目检（8/8，印刷版渲染卡）

- P1：版头、橄榄球队 1920 年照片、预算、QUIZ 10 题，干净。
- P2：F8 新句（340 euros，Cofidis / CSA）完整无溢出；Bruegel 图；日期表；P2 底部孤立 `D LES MOTS` 栏头为 round4 已知既有版式，未动。
- P3：Méliès 图；Q30 Jeunet 项在位；干净。
- P4：Q58 及比分表在位；干净。
- P5（Q63 所在页）：Q63 题干完整「Ydriss a été éliminé... A. par le public B. par les élèves C. par les professeurs」，无溢出/重叠；Chéret 海报、ACHETER MALIN、LE CINÉMA DU MERCREDI 均干净。
- P6：F7 新句（annulée par le Sénat, défendue par les députés）完整无溢出；日历表在位；干净。
- P7：Q99 注记、Littré 图注、读者来信（编辑部例文标注）在位；干净。
- P8：`63. B` 裸键在位（答案区第 5 页块「62. B … 63. B 64. B …」）；Q117/Q119 均为「C. jeudi 26」；干净。
- 目检结论：8 卡零问题。另见一项（非本轮范围，未动）：P8 C LECTURE 短文与 MODÈLE 范文仍载旧 Téléthon 写法（12 月 12 日下午「donnent au Téléthon」/「J'ai donné au 36 37」）——即核心 fix5 待同步内容，见 §4 注 1，须协调员另派 fanout 同步。

## 6. 未做

- 未改源码（本轮 0 行）；未改核心；未 commit / push / rebase / lint --write / insert.py / 手改 index.json；未运行 `dump_reg.py`；未 import 任何 `content*.py`；未写 /tmp；未重做 fix4 同步；未动 fr-zh-cn B4。
