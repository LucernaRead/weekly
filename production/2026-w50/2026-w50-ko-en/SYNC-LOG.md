# SYNC-LOG — 2026-W50 ko-en fix4b 同步

**版本：** 2026-w50-ko-en（韩语 × 英语）· VOL.7 · 刊期 2026-12-07–2026-12-13
**同步员：** fix4b 收尾 · **日期：** 2026-12-02（渲染 16:24–16:28 UTC，门禁 18:40–18:43 UTC）
**依据：** core-ko fix4（核心层事实修正）+ `FIX1-LOG.md`（f1 待同步项、m1 已修待渲染项）
**前任状态：** 上一任 16:29 UTC 被取消时死在 freeze baseline 复制进行中；渲染已完成（16:26–16:27），本轮不重做源码改动与渲染，只重跑门禁收尾。

## 一、同步内容（源码改动 3 处正文 + 1 处纯版式补偿）

以同步前快照 `textmd-prefix-sync.md` 与现行 `2026-w50-ko-en.text.md` 的 diff 为准，全版只变 3 行：

### 1. P2 B1 正文滑雪开业日期重写（core-ko fix4，核心层事实修正）— `content12.py:178`

- **改前：** `… 곤지암은 12월 둘째 주를 목표로 해요. 엘리시안강촌은 12월 4일을 목표로 했어요. 이미 문 연 곳도 있어요. 모나용평과 휘닉스파크는 11월 22일에, 하이원은 11월 24일에, 무주덕유산은 11월 27일에, 알펜시아는 11월 28일에 문을 열었어요. 웰리힐리는 12월 5일에 문을 열었어요. …`
- **改后：** `… 곤지암은 12월 둘째 주를 목표로 해요. 이미 문 연 곳도 있어요. 모나용평과 휘닉스파크는 11월 22일에, 하이원은 11월 24일에, 무주덕유산은 11월 27일에, 알펜시아와 엘리시안강촌은 11월 28일에, 웰리힐리는 12월 4일에 문을 열었어요. …`
- 含 FIX1-LOG f1：웰리힐리 12월 5일 → 12월 4일（2026–27 赛季 12월 4일周五开业；12월 5 日为上赛季开业日）；另 엘리시안강촌由“12월 4일目标”改为“11월 28일已与 알펜시아同日开业”。

### 2. P2 滑雪日历框（core-ko fix4，第二项）— `content12.py:186`

- **改前：** `12월 4일 — 엘리시안강촌 개장 목표`
- **改后：** `11월 28일 — 엘리시안강촌 개장`

### 3. P6 Note 行 확률 释义统一（fix1 round1 m1，本轮首次渲染）— `content56.py:148`

- **改前：** `전망 = outlook · 정점 = peak · 확률 = chance · 방심하다 = to drop your guard`
- **改后：** `전망 = outlook · 정점 = peak · 확률 = probability · 방심하다 = to drop your guard`
- 与 P2 Note 行（`content12.py:176`）`확률 = probability` 统一。

### 4. 纯版式补偿（文字未动）— `content56.py:150`

- “시험이 끝났다고…”段 `w 374→400`：fix1 m1 使 P6 Note 行由 2 行变 3 行（+30pt），曾把 P6-feature 顶出底边 28px（16:16 run1：`!! FLOW OVERFLOW [P6-feature] col 2 y=1080 need 128 bottom 1180`，末行 y=1308）；少折一行省 38px，终版 `flow[P6-feature] ended col 2/2 y=1092 (bottom 1180)`，无溢出。末行仍为完整短语“이상으로 대체돼요.”，非孤尾。

## 二、未动项

- 150 道练习的题干、答案键、题号均未动（P8 compare CLEAN，见 §四；无习题考查 웰리힐리/엘리시안강촌开业日）。
- P1、P3、P4、P5、P7、P8 正文零改动（freeze diff：6 页 added/removed 全为空）。
- 未直接 import content*.py（keycheck 用 runpy + `svglib.Page.save` 置空守卫，与既往脚本一致）；未 commit、未 push、未跑 `lint --write`、未碰其他周、未发 Discord。

## 三、残留旧串说明（均非漏改）

- `content12.py:258` 仍有 `12월 5일`：为 P1 练习选择题干扰项（`오크밸리는 언제 개장 예정이에요? A. 12월 4일 · B. 12월 11일 · C. 12월 5일`，正确答案 B），按设计保留，不得“修复”。
- `content56.py:148` 行尾注释内仍有 `'chance'`：仅为改动注释（`'chance' → 'probability'`），正文 0 处残留。

## 四、渲染记录（wait-and-render3.sh，锁 `ko-en-sync-fix4b-2026-12-02T1540Z`）

- 取锁：16:24:23Z（54×5s 轮询；取锁时可用内存 2145MB）；释放：16:28:00Z，build_rc=0。`run.py` / `dump_reg.py` / `render.py` / `webpdf.py` / `textmd.py` / `append_answers.py` 全部 rc=0。
- TOTAL 150；by level {'A2': 51, 'B1': 72, 'B2': 27}；by page {1: 10, 2: 18, 3: 18, 4: 18, 5: 18, 6: 18, 7: 12, 8: 38}；0 OVERFLOW。
- 中间过程：15:47 轮曾出 15:52 渲染（SHA `e8d3960c…` / `df434201…`），其 P6 仍带溢出，已被 16:26 渲染取代、作废；16:16 轮 `dump_reg.py` rc=120（磁盘配额瞬时满）后重试成功。最终产物 SHA 以 §五为准。

## 五、成品指纹（实测，2026-12-02 18:43 UTC 复验与 `wait-and-render3.log` 一致）

| 产物 | 字节 | SHA-256 |
|---|---|---|
| 印版 `Lucerna-VOL7-ko-en.pdf` | 67,486,489 | `8624f3d81481474baff556e9f860a042bf6f135e28719bdfd8a51053dbbf43eb` |
| 网版 `Lucerna-VOL7-ko-en-web.pdf` | 3,710,015（< 7 MB） | `1e620921283c02d02396a4c18c6585db61019c0807d8db2a860c24ba206d7733` |
| 文本导出 `2026-w50-ko-en.text.md` | 41,475 | `6fe8ab773a4ed4bb20fc5ca376a7e83ae26856bfe38849ef87789e0fd7cbfc77` |

- `.text.md`：546 项、1129 行（含 Answers 附录 150/150，按页分组）。
- 文字层：pdftotext 三模式印版与网版逐字节一致——default 50,439 / 50,439；-layout 102,784 / 102,784；-raw 49,415 / 49,415（`cmp` 全部 RC=0）。

## 六、门禁结果（`run-gates-sync.sh` 全量重跑，2026-12-02 18:40–18:43 UTC，`== ALL GATES SYNC DONE 2026-12-02T18:43:54Z`，全部 RC=0）

| # | 门禁 | 结果 |
|---|---|---|
| 1 | freeze baseline（源码重建 8 SVG 与 shipped SVG 逐字节比对） | **PASS 8/8**：p1 `c08505ab…`、p2 `4e91aa68…`、p3 `8e0fcfef…`、p4 `1bc4b7d3…`、p5 `42be0ff8…`、p6 `e4cd756b…`（新，含 w 补偿）、p7 `f4aa4c02…`、p8 `f7e9c80f…`；repointed 0；shipped SVG 未被重建写穿（8 文件重哈希确认） |
| 2 | freeze diff（同步前快照 → 现行 SVG） | **PASS**：仅 P2 + P6 有差分。P2：新增 `알펜시아와`、`11`、`28`、`,`，CJK 新增 `와` ×1（修正后韩语句内成分）；P6：仅 `= probability · ` / `= to drop your` / `guard` 三段（同一 gloss 行重排断行所致，latin +3）；其余 6 页零差分 |
| 3 | p8 extract | **PASS 150/150**（noted_set 1–150 全齐） |
| 4 | p8 compare（同步前 P8 → 现行 P8） | **PASS CLEAN**：missing []、extra []、keydiff []——P8 本轮未动 |
| 5 | p8 self-compare | **PASS CLEAN** |
| 6 | keycheck（三方：registry ↔ P8 印刷行） | **150 题键全对，编号连续**；11 处 note 差异见 §七裁定（非答案错） |
| 7 | occlusion audit（selftest 先过） | **PASS 0 flags** |
| 8 | boxtitle | **PASS 0 DEFECT**：95 titles、1062 body lines、0 OBSERVE、0 marginal |
| 9 | spill sweep | **PASS 0 SPILL**：53 boxes、397 candidates、397 OBSERVE |
| 10 | check_core / check_gloss | **rc=0 / 11 fails**：core gloss 0 失败、P7 短语 8/8 原文、orphan 0；gloss 11 fails 为 KIT §5 已裁定假阳性同集（见 §七） |
| 11 | f5 rendered option-line | **PASS**：1246 visual lines、190 MC options、split 0 |
| 12 | f8 .text.md token | **PASS**：51 call-site strings、0 missing、0 答案区泄漏 |
| 13 | P8 最小字号 | **PASS min 9.975pt**（门槛 9.75pt；P8 全 775 spans 最小 9.975pt；答案区 329 spans 最小/中位均为 9.975pt） |
| 14 | overflow sweep（右缘/底缘） | **PASS 0 flags** |
| 15 | pdftotext 三模式 print==web | **PASS**：default / -layout / -raw 三模式 `cmp` 全部 RC=0（字节数见 §五） |

门禁日志：`hidden_files/w50/scratch-ko-en-sync-fix4b/gates-sync.log`（本次全量）；16:28 run1 残件（`*-run1.json/log`）为同一结论的第二份记录，freeze baseline 一项当时被取消打断、本轮已补跑通过。

## 七、两处“数字异常”的裁定（均非缺陷，不改源码）

### keycheck 11 mismatches（题号 44、81、92、97、109、133、134、135、136、140、150）

- 10 题（除 150 外）：**键全对**，只差 note 尾部被 P8 行折断——P8 印刷行在栏内折行，keycheck 按 (栏, y) 拼行时把折到下一行的 note 尾部当成独立未解析行（unparsed 行现形：`Cheonggyecheon d`、`Dec 1`、`HanNeungGeom Level 3+`、`daily forecast`、`target` 等），故 registry 长 note 与 P8 截短 note 比对不上。属检查器拼行局限，非答案错；P8 本身经 compare CLEAN 证实与同步前逐字一致。
- 150 题：registry 键为开放题占位串 `(open task — model text below)`，P8 印 `✓`（写作题范文在 H 区、156 字 model text）；为既有登记-印刷表示差异，P8 未动，非本次引入。
- 结论：registry 150 题、P8 150 键、编号 1–150 连续、缺号 0；11 处均为表示层差异，接受。

### check_gloss 11 fails

- 与 KIT §5 fan-out 轮同一 11 行、同一假阳性集（指令行/词典形-屈折形/换行切分三类），本轮源码未动 gloss 逻辑，结论沿用：接受，不改。

## 八、与 KIT §5 旧 freeze HOLD 的关系

- KIT §5 的 freeze baseline HOLD（6/8，核心侧 P5/P6 题号残留）是核心 SVG 与 fan-out 重建之间的对照问题，**不适用于本次同步**：本次 baseline 是本版源码自重建 vs 本版 shipped SVG，8/8 通过。HOLD 事项本身仍待协调员定夺，本版不改源码。

## 九、下一步（不由本轮做）

- 按 FIX1-LOG 要求：由第 2 轮校对员从头做一轮全量校对（含 P6 Note 行改回 3 行后的版式目检；本次机械门禁已过，目检 8/8 仍待校对员做）。
- 之后由协调员入仓（insert.py / lint / commit / push），本轮不做。
