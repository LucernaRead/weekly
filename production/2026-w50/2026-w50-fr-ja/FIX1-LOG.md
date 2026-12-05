# FIX1-LOG — 2026-w50-fr-ja（2026-12-01）

- 版：法语目标语 × 日语读者版，VOL.7，刊期 2026-12-07–2026-12-13。
- 修正来源：round1 校对三处讲解层错误（expl.py），前任已改源码并核验，本轮接续渲染与门禁。
- Q58 未动：Marseille 写法正确（已裁决），不在本轮修正范围内。

## 源码修正（expl.py，diff vs expl.py.before 恰好 3 行，旧文句全卷 0 残留）

| 键 | 行 | 改前 | 改后 |
|---|---|---|---|
| `box_senat` | :133 | 法案は下院に戻ります。 | 法案は混合委員会に送られます。 |
| `n_fill5f` | :297 | 映画に行く | フュチュロスコープに行く |
| `n_gp3` | :316 | 四つの時制：choisir | 四つの不定形：choisir |

## 渲染（2026-12-01 08:46–08:50 UTC）

- 取锁：`take-lock.sh` 第 99 次尝试 08:46:23Z 取到（前任 08:08–08:28 超时后，本轮 08:29:51 起轮询；期间锁主 es-c1-sync-B → zh-cn-b-fix1-it → zh-cn-b-fix1-pt；取锁前内存 available 1008MB > 500MB 门）。
- `run.py` RC=0：TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23），零 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE。
- `render.py` RC=0：8 卡 + 印刷 PDF。
- `tools/webpdf.py` RC=0：8 页，541 distinct chars。
- `.text.md` 重导（`scratch-fr/export_fr_w50.py`，ja 头 `Le Lucerna　フランス語週刊 VOL.7` / `2026年12月7日–13日の週　150問　A2–B2　本文はフランス語　解説は日本語`）：547 条目、150 题；与旧版 diff 恰好 2 行（box_senat、n_fill5f 的 P8 答案注记 Q72）。

## 新产物（旧版 02:24 已替换）

| 产物 | 字节 | SHA-256 |
|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-fr-ja.pdf` | 16,653,044 | `eb0e06e23a8be9ef5d646ec8af3f7c814c2ce0f9f55a9c447743371de411fcac` |
| 网页 PDF `La-Lucerna-VOL7-fr-ja-web.pdf` | 1,581,977 | `9dca47aae48b86d4235046116e9b756b4a57fc9f17a43332103f34a30bab6008` |
| `.text.md` `2026-w50-fr-ja.text.md` | 51,869 | `7889f39dfca9839009378dcf4071bee06ebd13f0031fc81d74ea1b0c6cb80db7` |

旧版：print `d4d73155…e193a43`（16,651,270 B）、web `f15f759a…05383a`（1,579,696 B）、.text.md `9908307a…8975f8f`（51,836 B）。

## 变化面核实（与旧版 SVG 逐行 diff）

- 仅 P6、P8 两页变化，其余 6 页 SVG 字节一致。
- P6：恰好 1 行——box_senat 旧句 → 新句（同坐标、同字号）。
- P8：仅 Q72 答案注记重排——`（映画に行く）` → `（フュチュロス / コープに行く）`，同两行内后续题号 x 坐标顺移，无溢出。
- n_gp3 说明：`n_gp3` 是 P7 练习 99 的答案注记（`content7.py:77`）；P7 只印题干、P8 只印 `PRINT_NOTES` 121 题注记（`content8.py:14,206`，99 不在其中），故该键在任何一页都不印出——源码已改对，但本轮无可见版面变化。属既有设计（KIT §六 PRINT_NOTES 口径），非本轮引入；留待 round2 裁定是否需调整。

## 门禁（全绿，输出在 `hidden_files/w50/scratch-fr-ja-fix1/`）

- `freeze.py baseline`：**8/8** SVG 字节一致（复现性验证；P6 `ceda29caff2389431ae167e9077c7d48d861f7085d05e4c2de2779346ae6da4e`、P8 `7059ad18c9ae9817bf201d03895d5ac6f443745447a029b1da1082224db8521d`，其余 6 页与旧版相同）。
- `freeze.py diff`（对 core-fr）：新增 CJK 3568 → **3579**（+11，三处修复的净增量；P1–P5 与旧值逐行一致，P6 +4、P8 +7）；新增 Latin strings 294（旧 295，重排合并 1 条）；`audit_freeze_diff.py`（v2）：**PASS**（冻结字面变更 0、新增数字 token 0）。
- `freeze.py diff --strict-cjk`：rc=1（预期：讲解层即 CJK，由 audit-freeze 裁定）。
- `p8.py extract`：印出注记 **121/150**（parse: joined），注记集与旧版一致。
- `p8.py compare`（对核心版 P8）：**CLEAN**，noted=121，missing=[]，extra_count=0，keydiff=[150]。
- `occlusion_audit.py`：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- `boxtitle_check.py`：41 titles、403 body lines、**0 DEFECT / 0 OBSERVE / 0 marginal**。
- `sweep_text_overflow.py`：**0 flags**。
- `probe_cjk.py`：**CLEAN**，0 hits。
- `post_gates.py`：**ALL OK**——print/web 文字层 8/8 逐 token 一致（posdiff=0、msdiff=0）；`pdftotext` 印刷版/网页版均为 **52,353 B** 且逐字节一致；P8 答案区最小字号 print/web 均为 **11.25pt**（≥ 9.75pt 下限，spans=675）；P8 级别徽章与核心版一致（A2 16 / B1 15 / B2 7）；§1.1 样式审计 clean。
- 8 版卡面目视：**零问题**。P6 修复句在「LES PHRASES DES JOURNAUX」框内完整无溢出；P8 Q72 注记重排后无重叠；其余 6 页与旧版逐字节一致，目视无变化。

## 目视观察（fix1 引入的变化之外，留待 round2 裁定，不改源码）

- P2 底部左栏有一行孤立的 `D LES MOTS` 栏头，其下无内容（D 节 22–25 题的匹配内容在第 4 栏）。P2 SVG 与旧版逐字节一致，属既有版式，非本轮引入。

## 锁

- 渲染锁 08:46:23Z 取到，工作结束后校验 owner（`fr-ja-fix1-20860-1796113799`）后释放；未删他人锁、未碰他人 owner.txt。

## 待办

- 本 FIX1-LOG 与 WEEKLY-KIT.md 已更新；定稿须另派 round2 全量校对一整轮零问题。
