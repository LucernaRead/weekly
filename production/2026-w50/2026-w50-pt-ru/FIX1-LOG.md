# FIX1 日志 — 2026-w50-pt-ru（修 round1 的 F1 + F2 + 补 KIT）

**日期：** 2026-12-01（UTC 20:12–20:30）。**修版员：** fix1。**结论：修完，未定稿**——重校另派（round1 结论不变）。

## 一、F1 — P2 正文事实错误（已修）

- **改动（`content12.py`）：** P2 正文第 3 段末句由
  «Não é feriado nacional nem estadual: em São Paulo, na capital, em Brasília e em Campo Grande, o dia 8 é dia normal.»
  改为
  «Não é feriado nacional, mas é feriado estadual no Amazonas, no Maranhão, no Piauí e em Sergipe. Em São Paulo, na capital, em Brasília e em Campo Grande, o dia 8 é dia normal.»
- **核实：** 4 州均为州假日——Amazonas（Lei 1.540/1982、2.363/1995）、Maranhão、Piauí（州政府 2026 年官方假日表列 08/12）、Sergipe（多家 2026-12-01 新鲜来源一致列 4 州：Amazonas、Maranhão、Piauí、Sergipe）。13 个首府名单未动（已核实无误）。
- **练习 14（题干收紧，键 B 不变）：** 先核实题干与键的关系——原题干 «O dia 8 de dezembro é feriado...» 配选项 B «só em 13 capitais» 字面不精确（AM/MA/PI/SE 全州及数百非首府城市亦放假），但 B 仍是三选项中唯一可答项。收紧为 «Nas capitais, o dia 8 de dezembro é feriado...»（选项 A/B/C 一字未动），此时 B 严格为真（27 个首府中恰 13 个放假）；俄语注释同步收紧为 «Среди столиц праздник только в 13 из них; национальным праздником он не является.»。P8 答案键 B 未变，`p8.py compare` 复核 keydiff=[]。
- 未动：P1 日历栏、P2 «VOCÊ SABIA?» 栏（«mas não é feriado nacional» 本身无误）、P2 练习 23（«O dia 8 é feriado em ___ capitais»，答案 13，仍真）。

## 二、F2 — P7 分隔线横穿图片来源行（已修）

- **改动（`content7.py`）：** «FRASES DA SEMANA» 分隔线下移：`fy = max(1712, ly + lh + 36)` → `max(1760, ...)`，分隔线 y=1698 → 1746。来源行 «Domínio público / Wikimedia Commons» 墨迹带止于 y≈1709，分隔线距其约 36 pt。
- **验证：** `tools/occlusion_audit.py` 自检通过，**0 flags**（round1 为 1 项 LINEX；core 0 flags；NEW vs core: 0）。P7 裁图目检（`scratch-pt-ru-fix1/view-p7-divider.png`）：线与来源行干净分开；引文区最末基线 2184.67，距下期预告框（2404）无碰撞；gates_core «P7 quotes clear of preview box» PASS。

## 三、重渲染（全量）

- 渲染锁 `hidden_files/w50/render.lock.d`：原子 noclobber 取得（token `pt-ru-fix1-20261201-2012-7714`，第 101 次尝试，约 8.4 分钟轮询；前任 ko-fanout-C 持有期间等待，未删他人锁）。渲染前可用内存 989 MB（≥500 MB 门）。
- `run.py`：rc=0，TOTAL 150，0 FLOW OVERFLOW / 0 HEAD TOO WIDE。
- `gates_core.py`：17/17 PASS，FAILURES: none。
- `render.py`：rc=0，print PDF 13,823,246 B。
- `tools/webpdf.py`（TMPDIR 指 workspace 内 scratch）：rc=0，web PDF 1,315,495 B，57,317 text bytes。
- `.text.md` 由 `scratch-pt-fanout-B/gen_textmd.py` + `cfg_ru.json` 重生成：397 blocks，150 exercises，43,472 B；与修前 diff 恰为 2 行（F1 句 + 练习 14 题干，键 B 未变）。

## 四、新产物（SHA-256）

| 产物 | 大小 | sha256 |
|---|---|---|
| print `A-Lucerna-VOL7.pdf` | 13,823,230 B · 8 页 · 1462.5×2025 pt | `086a5291b669c5103c92ca8c6644550c36bbc2a3ee2b7b92b14556d5cb08f273` |
| web `2026-w50-pt-ru.web.pdf` | 1,315,433 B · 8 页 · 1462.5×2025 pt | `5641a0e1dbe3d325d118b14229886559900d349069fb9faca50d31e617fb4fd8` |
| `.text.md` | 43,449 B · 397 blocks · 150 题 | `0ddf86eb625309fbdfea0d58bd579e7bce1725c0a04e8e70497cbf2e12095c2e` |

## 五、机械门禁（日志：`hidden_files/w50/scratch-pt-ru-fix1/`）

| 门禁 | 结果 |
|---|---|
| `tools/freeze.py baseline`（core-pt） | **8/8 OK**，core SVG 完整性复核通过 |
| `tools/freeze.py diff`（core vs 本版） | rc=0；p2 +51/−31（余页与 round1 相同：p1 +80/−19、p3 +80/−33、p4 +37/−27、p5 +63/−31、p6 +33/−23、p7 +108/−44、p8 +1733/−186）；新增 CJK 仍 42 个（全为 U+3000）；新增拉丁字符串 281（F1 句 + 练习 14 注释所致增量 9） |
| `tools/p8.py extract --total 150` | **150/150** noted |
| `tools/p8.py compare`（core vs 本版） | **CLEAN**：core 150、本版 150，missing=[]、extra_count=0、keydiff=[] |
| `tools/occlusion_audit.py` | 自检通过；**0 flags**；core 0 flags；NEW vs core: 0（F2 清零） |
| `tools/boxtitle_check.py` | rc=0：24 标题、247 行正文，**0 DEFECT、0 OBSERVE、0 边缘** |
| `tools/spill_sweep.py` | rc=0：31 框、78 候选，**0 SPILL、78 OBSERVE**（与 round1 相同） |
| print vs web 文字层（`pdftotext -raw`） | **0 行差异**，各 56,302 字节 |
| P8 最小字号（PyMuPDF，web PDF） | p1 11.625、p2 12.750、p3 11.625、p4 12.750、p5 11.625、p6 12.750、p7 11.625、**p8 9.750 pt**（≥9.75 下限，通过） |

## 六、目检

- P2 整版 + F1 句裁图（`view-p2-full.png` / `view-p2-f1b.png`）：新句完整、分栏正常、无溢出重叠；练习 14 题干已更新。
- P7 分隔线裁图（`view-p7-divider.png`）：线与来源行分开，无横穿。
- 全版逐页目检属重校轮职责，本轮只目检改动所涉 P2、P7。

## 七、未动项（按任务）

- TO-FILL A–G（12 处）、R3-n1（17 日→16 日两处）、M9、core-pt `.text.md` 6 行不符——一字未动，留待填数轮。
- 未 commit、未 push、未跑 `lint --write`、未跑 `insert.py`；未 import 任何 `content*.py`；未碰其他周。
- 渲染锁已释放（释放前验 owner.txt 为本人 token）。

---

## 八、复核修正（接续员，2026-12-01 22:12–22:32 UTC）——本节之后的内容为准

**核验结论：F1 的 4 州写法有误，已收窄；F2 无误。重渲染未完成（锁 20 分钟超时），待重派。**

### F1 复核：Piauí / Sergipe 不是州假日

- 前一轮 fix1 写的 «feriado estadual no Amazonas, no Maranhão, no Piauí e em Sergipe» 中，后两州不成立：
  - **Piauí**：州政府 2026 年官方假日表 Decreto 24.285 列 12 月 8 日为 **ponto facultativo**（非 feriado）；2024 年 DOEPI Decreto 22.663 亦将其列在 ponto facultativo 条（Art. 1º, VI），州级 feriado 仅 19/10（Lei 176/1937）；Altos News 明言 2026 年 12 月 8 日在 PI 为 ponto facultativo。
  - **Sergipe**：CREMESE Portaria 23/2025（2026 年官方日历）明标 «08 de dezembro, Dia de Nossa Senhora da Conceição **(feriado municipal)**»，而 8/7 才标 «(feriado estadual)»；州政府通告亦只列 11 个放假市镇（«será feriado em alguns municípios de SE»），非全州。
  - 「4 州」说只见于 noticiasconcursos（2023 年旧文，两链接逐字重复）与一篇博客；多家新鲜来源（c2news 2026-12-01、financeone、giromarilia、oficinadanet）均只认 AM + MA 两州。
- **已改源码（`content12.py:169`，仅此一处；版内无其他 Piauí/Sergipe 提及）：** «mas é feriado estadual no Amazonas, no Maranhão, no Piauí e em Sergipe.» → **«mas é feriado estadual no Amazonas e no Maranhão.»** AM（Lei 1.540/1982、2.363/1995）与 MA 均有法律/新鲜来源佐证，无误。练习 14 题干（«Nas capitais...»，键 B）、练习 23（13 首府）、P1 日历栏、«VOCÊ SABIA?» 栏均不受影响，无需再动。
- **注意：源码已改，盘上产物仍是旧版。** 盘上 print/web PDF、`.text.md`、SVG 仍含 4 州句，其 SHA 与上文 §4 / KIT §3 一致（已逐项复核：print `3dbb0be2…` 13,823,246 B、web `4cb5266b…` 1,315,495 B、`.text.md` `5d06b6f0…` 43,472 B；SVG 分隔线 y=1746；`.text.md` 与修前 diff 恰 2 行）。**源码与产物现不一致，重渲染前不得交付、不得以旧 SHA 为准。**

### F2 复核：无误

- `content7.py:114` `fy = max(1760, ly + lh + 36)`，生成 SVG 分隔线实测 y=1746（grep 唯一命中），与 §2 一致。occlusion 0 flags 的结论为前一轮实测（日志 `occlusion.log`：自检通过、0 flags、core 0），本轮因未取得锁未独立重跑，待重建后重跑确认。

### 锁等待：20 分钟超时，按协议停手

- 取锁脚本 `scratch-pt-ru-fix1/take_lock_b.sh`（noclobber 原子创建、10 秒轮询、120 次）：22:12 起轮询，20 分钟内锁从未空闲——依次为 `fr-ja-sync`（22:09:43Z，渲染进行中）→ `fr-ko-sync`（22:20:47Z）→ `de-sync-C zh-cn`（22:25:48Z）→ `ru-fanout-B`（22:25:09Z，22:32 时仍持有）。未删任何他人锁，未取得锁（无 `lock-token-b.txt`）。超时即停，未跑 `run.py` / `render.py` / `webpdf.py` / 门禁。
- 渲染前内存门未触发（等待期间可用内存 508–1018 MB，≥500 MB 门本可通过，但无锁不开渲染）。

### 待办（重派时）

1. 取锁后全量重跑：`run.py` → `gates_core.py` → `render.py` → `webpdf.py`（TMPDIR 指 workspace 内 scratch）→ `gen_textmd.py`（`scratch-pt-fanout-B/gen_textmd.py` + `cfg_ru.json`）。
2. 全部门禁重跑（freeze baseline 8/8 + diff、p8 extract/compare、occlusion、boxtitle、spill、print/web 文字层 diff、P8 最小字号），并目检新 P2 整版 + P7 分隔线裁图。
3. 以新 SHA/尺寸更新本日志 §4 与 `WEEKLY-KIT.md` §3/§4（§8 的 fix1 行亦须把 4 州改为 2 州）；TO-FILL / R3-n1 / M9 / core-pt 仍一字未动。
4. 未 commit、未 push、未跑 `lint --write`、未碰其他周；未 import 任何 `content*.py`。

---

## 九、第三次排队：取锁 20 分钟再次超时（渲染员，2026-12-02 01:08–01:28 UTC）

- 取锁脚本 `scratch-pt-ru-fix1/take_lock_c.sh`（noclobber 原子创建、10 秒轮询、120 次 = 20 分钟 cap）：**超时，RC=1，未取得锁**（无 `lock-token-c.txt`）。日志：`scratch-pt-ru-fix1/take-lock-c.log`。
- 锁轮转实测（均在渲染进行中，未删任何他人锁）：`fr-de-fix1-2026-12-02T01:07:36Z`（约 01:07–01:18，run.py + webpdf.py 存活）→ `de-sync-B-nl-2026-12-02T01:18:30Z`（约 01:18–01:24，4 个渲染进程存活）→ 超时时刻持有者 `en-de-fix1-2026-12-02T01:24:18Z`（run.py + render.py 存活）。
- 内存门本可通过（等待期间可用内存 616–1342 MB），但无锁不开渲染。`run.py` / `render.py` / `webpdf.py` / 门禁一律未跑。
- 源码状态与 §8 相同：`content12.py:169` 仍为收窄后 2 州句，`content7.py:114` fy=1760。盘上产物仍是旧 4 州版（print `3dbb0be2…` 13,823,246 B），不得交付。
- 待办：重派时复用 `take_lock_c.sh` 再取锁，取到后按 §8 待办 1–4 全量执行。

---

## 十、第四次排队：取锁 20 分钟再次超时（渲染员，2026-12-02 01:31–01:52 UTC）

- 取锁脚本 `scratch-pt-ru-fix1/take_lock_d.sh`（noclobber 原子创建、**5 秒轮询**（按 2026-11-17 裁定，上一轮的 10 秒已改掉）、240 次 = 20 分钟 cap）：**超时，RC=1，未取得锁**（无 `lock-token-d.txt`）。日志：`scratch-pt-ru-fix1/take-lock-d.log`。Token（未用上）：`pt-ru-fix1-2026-12-02T01:31:54Z`。
- 锁轮转实测（均在渲染进行中，未删任何他人锁）：`en-de-fix1-2026-12-02T01:24:18Z`（开始时持有，约 01:24–01:31）→ `de-sync-B-ru-2026-12-02T01:31:23Z`（约 01:31–01:38，render.py 存活）→ `de-sync-C zh-tw 2026-12-02T01:38:33Z pid=77279`（约 01:38–01:41，render.py 存活）→ 超时时刻持有者 `it-fanout-A 71729 2026-12-02T01:30:39Z`（owner.txt mtime 01:41:17，01:52 时 run.py pid 88333 仍存活，持有已逾 11 分钟）。
- 内存门本可通过（等待期间可用内存 589–1319 MB，取锁前 1319 MB、超时时刻 891 MB），但无锁不开渲染。`run.py` / `render.py` / `webpdf.py` / 门禁一律未跑。
- 源码状态与 §8/§9 相同：`content12.py:169` 仍为收窄后 2 州句，`content7.py:114` fy=1760，版内无 Piauí/Sergipe 残留。盘上产物仍是旧 4 州版（print `3dbb0be2…` 13,823,246 B），不得交付。
- 待办：重派时复用 `take_lock_d.sh` 再取锁，取到后按 §8 待办 1–4 全量执行。

---

## 十一、第五次排队：取锁 20 分钟再次超时（渲染员，2026-12-02 04:09–04:30 UTC）

- 取锁脚本 `scratch-pt-ru-fix1/take_lock_d.sh`（复用；noclobber 原子创建、**5 秒轮询**、240 次 = 20 分钟 cap）：**超时，RC=1，未取得锁**（无 `lock-token-d.txt`）。日志：`scratch-pt-ru-fix1/take-lock-d.log`（本轮为该脚本第 2 次运行，run 4）。Token（未用上）：`pt-ru-fix1-2026-12-02T04:09:57Z`。
- 锁轮转实测（均在渲染进行中，未删任何他人锁）：`it-zh-tw-2026-12-02T04:08:01Z`（开始时持有）→ `ko-fanout-A-en-2026-12-02T04:09:13Z`（04:14:58 时持有）→ `en-es-fix1-2026-12-02T04:10:13Z`（04:20:06 时持有）→ `core-nl-fix1-2026-12-02T04:14:26Z`（04:25:14 时持有）→ 超时时刻持有者 `fr-it-sync-2026-12-02T04:11:02Z`（PID 7591，started 2026-12-02T04:29:53Z）。
- 内存门：取锁前可用内存曾一度 477 MB（<500 MB 门，轮询等待至 685 MB 以上才开取锁）；等待期间 646–1305 MB，超时时刻 574 MB——内存本可通过，但无锁不开渲染。`run.py` / `render.py` / `webpdf.py` / 门禁一律未跑。
- 源码状态与 §8/§9/§10 相同：`content12.py:169` 仍为收窄后 2 州句（«feriado estadual no Amazonas e no Maranhão»），`content7.py:114` fy=1760，版内无 Piauí/Sergipe 残留。盘上产物仍是旧 4 州版（print `3dbb0be2…` 13,823,246 B、web `4cb5266b…` 1,315,495 B、`.text.md` `5d06b6f0…` 43,472 B；超时后复核 SHA 未变），不得交付。
- KIT 未动：无新产物，§3/§4/§8 仍为旧 4 州版数值，待重渲染后按实测更新（KIT §8 fix1 行的 4 州写法亦待改 2 州）。
- 待办：重派时复用 `take_lock_d.sh` 再取锁，取到后按 §8 待办 1–4 全量执行。

---

## 十二、第六次排队：取锁 20 分钟再次超时（渲染员，2026-12-02 04:32–04:52 UTC）

- 取锁脚本 `scratch-pt-ru-fix1/take_lock_d.sh`（复用；noclobber 原子创建、**5 秒轮询**、240 次 = 20 分钟 cap）：**超时，RC=1，未取得锁**（无新 `lock-token-d.txt`）。日志：`scratch-pt-ru-fix1/take-lock-d.log`（本轮追加在后）。Token（未用上）：`pt-ru-fix1-2026-12-02T04:32:02Z`。
- 锁轮转实测（均在渲染进行中，未删任何他人锁）：`fr-it-sync-2026-12-02T04:11:02Z`（PID 7591，开始时持有，started 2026-12-02T04:29:53Z）→ `fr-zh-tw-sync-2026-12-02T04:33:19Z`（约 04:33–04:45，持有逾 12 分钟）→ `ko-fanout-A-es-2026-12-02T04:30:18Z`（04:47:13 时持有）→ 超时时刻持有者 `it-fanout-B-2026-12-02T04:49:19Z`。
- 内存门：取锁前可用内存 753 MB（≥500 MB 门）；等待期间 753–1106 MB，超时时刻 753 MB——内存本可通过，但无锁不开渲染。`run.py` / `render.py` / `webpdf.py` / 门禁一律未跑。
- 源码状态与 §8/§9/§10/§11 相同：`content12.py:169` 仍为收窄后 2 州句（«feriado estadual no Amazonas e no Maranhão»），`content7.py:114` fy=1760，版内 Piauí/Sergipe 全文件 0 提及。盘上产物仍是旧 4 州版（print `3dbb0be2…` 13,823,246 B、web `4cb5266b…` 1,315,495 B、`.text.md` `5d06b6f0…` 43,472 B；超时后复核 SHA 未变），不得交付。
- KIT 未动：无新产物，§3/§4/§8 仍为旧 4 州版数值，待重渲染后按实测更新（KIT §8 fix1 行的 4 州写法亦待改 2 州）。
- 待办：重派时复用 `take_lock_d.sh` 再取锁，取到后按 §8 待办 1–4 全量执行。

---

## 十三、第七次排队：取锁成功，全量重渲染完成（渲染员，2026-12-02 07:05–07:17 UTC）——修完，未定稿

- 取锁脚本 `scratch-pt-ru-fix1/take_lock_d.sh`（复用；noclobber 原子创建、**5 秒轮询**、240 次 = 20 分钟 cap）：**成功取得锁**（第 64 次尝试，约 07:10:45Z；token `pt-ru-fix1-2026-12-02T07:05:26Z`，写后读回验证一致）。日志：`scratch-pt-ru-fix1/take-lock-d.log`（本轮追加在后）。
- 锁轮转实测（均在渲染进行中，未删任何他人锁）：`fr-pt-sync-2026-12-02T07:05:25Z`（开始时持有，PID 14135）→ `en-it-fix1b-2026-12-02T07:07:17Z`（07:10:27 时持有）→ 本轮取到。等待期间可用内存 1053–1860 MB（≥500 MB 门）。
- 源码核验（渲染前逐项核实，无漂移）：`content12.py:169` 仍为收窄后 2 州句（«feriado estadual no Amazonas e no Maranhão»），`content7.py:114` fy=1760，版内 Piauí/Sergipe 全文件 0 提及。
- 全量重渲染：`run.py` rc=0（TOTAL 150，0 FLOW OVERFLOW / 0 HEAD TOO WIDE）→ `gates_core.py` 17/17 PASS → `render.py` rc=0 → `tools/webpdf.py` rc=0（TMPDIR 指 workspace 内 scratch）→ `gen_textmd.py`（`scratch-pt-fanout-B/gen_textmd.py` + `cfg_ru.json`）397 blocks、150 exercises。
- 新产物（§4 已更新为本次实测值，旧 4 州版 SHA 作废）：print `086a5291…` 13,823,230 B、web `5641a0e1…` 1,315,433 B（57,294 text bytes）、`.text.md` `0ddf86eb…` 43,449 B；与修前 `.text.md` diff 恰为 2 行（F1 句 + 练习 14 题干，键 B 未变）。
- 全部机械门禁重跑（日志：`hidden_files/w50/scratch-pt-ru-fix1/`）：freeze baseline 8/8、freeze diff 与 §5 相同（p2 +51/−31；新增 CJK 42，全 U+3000；新增拉丁 281）、p8 extract 150/150、p8 compare CLEAN（keydiff=[]）、occlusion 自检通过 0 flags（core 0，NEW 0）、boxtitle 0 DEFECT、spill 0 SPILL（78 OBSERVE）、print/web 文字层 posdiff=0/msdiff=0（`pdftotext -raw` 各 56,279 B，0 行差异）、P8 最小字号 9.750 pt（≥9.75 下限，通过；各页最小与 §5 相同）。
- 目检：P2 整版（`view-p2-full.png`）版式正常、无溢出；F1 句裁图（`view-p2-f1.png`）新 2 州句完整；P7 分隔线裁图（`view-p7-divider.png`）线与来源行干净分开；练习 14 题干已为收紧后 «Nas capitais...»。
- KIT 已更新：§3（日期 2026-12-02、新 SHA/尺寸、文字层 56,279 B）、§4（同上）、§8 fix1 行 4 州写法改为 2 州。
- 未动：TO-FILL / R3-n1 / M9 / core-pt 一字未动；未 commit、未 push、未跑 `lint --write`、未手改 index.json、未碰其他周；未 import 任何 `content*.py`。修完不等于定稿，重校另派。
