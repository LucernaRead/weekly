# SYNC-LOG — 2026-W50 ko-es fix5 同步

**版本：** 2026-w50-ko-es（韩语 × 西班牙语）· VOL.7 · 刊期 2026-12-07–2026-12-13
**同步员：** sync-A · **日期：** 2026-12-05（渲染 13:38–14:01 UTC，门禁 14:02–14:22 UTC）
**依据：** core-ko fix5（`hidden_files/w50/scratch-ko-core-fix/FIX5-LOG.md`；核心三产物 print `de73bbd2…`/web `3c1dde0d…`/text `fb0181d8…`）
**范围：** 只同步 fix5 已在核心的改动，不校对、不自行发挥。未 commit、未 push、未跑 `lint --write`、未碰推循环 / stash / 其他周。

## 一、同步内容（源码 13 处改动 / 版）

| # | 项 | 位置 | 改前 → 改后 |
|---|---|---|---|
| 1 | M1 P1 日历 | content12.py:78–79 | 2차전并入 12일 项；13일 项只留 광주 김장 적기 |
| 2 | M1 P1 短讯 | content12.py:136 | 승강 플레이오프 2차전은 12월 13일 → 12월 12일 |
| 3 | 错字 | content12.py:202 | 서울 김장 적기 (지남) → (지난) |
| 4 | M2 Final B 比分 | content34.py:134 | 占位行 → “12월 5일 파이널B — 안양 1-0 광주, 제주 3-0 부천, 김천 4-1 포항” |
| 5 | M2 Final B 顺位 | content34.py:135（新增行） | “파이널B 최종 순위 — 제주 7위(54점), 안양 8위(53점), 포항 9위(45점), 김천 10위(44점), 부천 11위(33점), 광주 12위(29점)” |
| 6 | M1+M2 P4 正文 | content34.py:141 | 1차전场馆 → 서울 이랜드 홈구장；2차전 → 12월 12일 토요일 오후 2시；对手句 → 광주FC对서울 이랜드，대구FC 2-0 胜（12-05 16:30 목동），대구升K1 |
| 7 | M1 P4 赛程表 | content34.py:158 | 12월 13일 → 12월 12일 |
| 8 | M1 P4 日历框 | content34.py:177 | 승강 2차전: 12월 13일 → 12월 12일 |
| 9 | Q55 | content34.py | 键 13 → 12；注 “Promoción, vuelta el 12 de diciembre” |
| 10 | Q64 | content34.py | 选项 a “12월 13일, 광주월드컵경기장” → “12월 12일, 광주월드컵경기장”；注 “승강 2차전 = 12 dic., Estadio Mundialista de Gwangju a” |
| 11 | M1 P6 日期表 | content56.py:198 | 승강 2차전 — 12월 13일 → 12월 12일 |
| 12 | Q118 | content8.py | 选项 “(A. 9 · B. 13)” → “(A. 9 · B. 12)”；注 “Promoción, vuelta el 12 de diciembre”；键仍 B |
| 13 | （注） | — | Q55/Q64/Q118 三题的题干韩文不变，只改键与读者语注 |

改动方式：`scratch-ko-sync-A/apply_fix5.py` 精确替换（每处断言恰好命中 1 次；核心串逐字核对核心源码后写入）。改后源码 grep：`지남` 0、`승강`语境 13일 0、Final B 占位 0、`K리그2 팀의 홈구장` 0、`상대 팀 이름은 12월 5일` 0。

## 二、未动项（已核实）

- Final A 比分/顺位/ACL/강등仍占位（content34.py:136–137），AAA 本상仍占位（content56.py:27）——12 月 6 日晚填数轮的活，本轮不填。
- F5 冬令营框未动（content56.py:71，756개교 집계如旧）；滑雪场 A/B 已是 fix4 状态（content12.py:178  웰리힐리 12월 4일、엘리시안강촌 11월 28일；:186 框同），核实一致。
- 김장 13일合法项全留：P1 日历 13일 김장项、content12.py:172/:191/:204/:233/:254/:256/:287、content8.py Q113/114（A. 12 · B. 13）与 Q146 未动。

## 三、渲染记录（`wait-and-render-all.sh`，逐版取锁）

- 锁 `ko-sync-A-fix5-es-20261205T1348Z-pid-6410`：13:49:43Z（15×5s）取锁，可用内存 944MB；释放 13:56:55Z，build_rc=0。
- `run.py` / `dump_reg.py` / `render.py` / `webpdf.py` / `textmd.py` / `append_answers.py` 全部 rc=0；TOTAL 150（A2 51 / B1 72 / B2 27；by page 1:10 / 2:18 / 3:18 / 4:18 / 5:18 / 6:18 / 7:12 / 8:38）；0 FLOW OVERFLOW。
- 锁协议：noclobber 原子取锁、5 秒前台轮询、他人锁绝不碰；四版各取各的锁、逐版释放。

## 四、成品指纹（实测）

| 产物 | 字节 | SHA-256 |
|---|---|---|
| 印版 `Lucerna-VOL7-ko-es.pdf` | 67,493,763 | `016603778e76534843feb55ab861d214cfd621ed55d4c1973caf1bd9cc34ef92` |
| 网版 `Lucerna-VOL7-ko-es-web.pdf` | 3,719,582（< 7 MB） | `379be5b7265ef8d0cdd5f7ec4f41b0beb02ebd3b991d9778707ecd5e5fdb4037` |
| 文本导出 `2026-w50-ko-es.text.md` | 42,127 | `d7e59f8461ffac53b9324176ae10dc9913e55d674e2c81a83f3d0c72c712f6c5` |

- `.text.md`：546 项、1,131 行（含 Answers 附录 150/150，按页分组；同步前 1,129 行，+2 行 = Final B 框多 1 行 + 框内分隔空行 1 行）。与同步前 `.text.md` 的 diff 只有预期改动（12 处：P1 日历 2、短讯 1、错字 1、Final B 框 1→2 行、P4 正文 1、赛程表 1、日历框 1、Q64 选项 1、P6 日期 1、Q118 选项 1、Answers 附录 `55. 13 → 55. 12`），无其他行变化；标题行与同步前逐字一致。
- 文字层：pdftotext 三模式印版与网版逐字节一致——default 52,708 / 52,708；-layout 106,675 / 106,675；-raw 51,704 / 51,704（`cmp` 全部 RC=0）。
- 注册表复核：150 题连续；Q55 键 `12`、Q64 键 `a`、Q118 键 `B`，三题注均为 12 日（见 §一）。

## 五、门禁（`run-gates.sh es`，全部 RC=0；日志 `hidden_files/w50/scratch-ko-sync-A/gates-es.log`）

- PASS — freeze baseline：8/8 SVGs byte-identical。freeze diff：P1 +2/−1（13→12）、P2 +1/−1（지남→지난）、P3 0、P4 +52/−17（Final B 填数 + 段落重写）、P5 0、P6 +1/−1（13→12）、P7 0、P8 +4/−4（Q55/Q118）；Latin 新增 7 均为 fix5 内容（比分/顺位数字、FC、Q55/Q118 键与注），裁定接受。
- PASS — p8 extract 150/150；前后比对 CLEAN（missing=[]，keydiff=[55]，即 Q55 键 13→12；Q64 键仍 a、Q118 键仍 B）+ 自比对 CLEAN。
- PASS — keycheck（三方：注册表 vs P8 印刷行）：13（[44, 81, 92, 97, 109, 132, 133, 134, 135, 136, 138, 140, 150]，见 §5），全部是长注释在 P8 解析时被截断的 artifact（每对的键完全一致，无一涉及 55/64/118；ko-en 的 11 项与 fix4b `keycheck-sync.json` 逐项相同，证实为同步前即有的解析 artifact 类）。
- PASS — occlusion audit：selftest OK（六类全触发），0 flags。
- PASS — boxtitle：95 titles，1,111 body lines，1 marginal，0 DEFECT，0 OBSERVE。
- PASS — spill sweep：53 boxes，391 candidates，0 SPILL。
- PASS — check_core rc=0（gloss 0 失败）；check_gloss 11 fails，全部为核心 fix4 已裁定假阳性同类（讲解层译注后缀差异 / 指示语串），与 fix5 改动无关。
- PASS — f5_svgcheck：1,255 visual lines，190 个选项 0 split；f8_check2：51 call-site strings，0 missing，答案键形行 0 条。
- PASS — P8 最小字号 9.975pt（≥9.75pt 门槛；答案区 329 spans 最小 9.975pt、中位 9.975pt）。
- PASS — overflow sweep：0 flags。
- PASS — 四层核验 `verify_products.py`（源码 / SVG / 印版+网版文字层 / `.text.md`）：新串全层 present、旧串全层 0、合法 김장 13일全层保留、不改占位全层保留、SVG p5 65–82 / p6 83–100（无 1–18/19–36 残留）。注：首轮 verify 的 4 处 FAIL 是检查器 artifact（SVG 词级 `<text>` 元素与 pdftotext 分行导致长串子串匹配失败，内容本身在场；fix4 同步的 `verify_sync_v3.py` 已有同类先例），已把检查器改为去空白匹配后重跑，全 PASS。

## 六、遗留

- 本版尚未定稿（独立校对 round 2/重校是下一波的活，本轮只同步、不校对）。
- Final A / ACL / 강등 + AAA 本상仍占位，12 月 6 日晚填数轮再填。
- ko-es尚未入仓：生产目录成品已就绪，入仓（insert + `lint --write` + commit）由协调员安排，本轮不做。
