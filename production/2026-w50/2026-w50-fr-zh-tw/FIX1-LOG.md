# FIX1-LOG — 2026-w50-fr-zh-tw（法語 × 繁體中文）

- 修复员：fix1，2026-12-01（UTC 05:20–05:45 左右）
- 依据：本版 proofread-round1（2026-12-01 02:55）+ 三处核心级错误核查（D1/D2/L1）
- 工作日志：`hidden_files/w50/scratch-fr-zh-tw-fix1/`（run/render/webpdf/export 日志、各门禁日志与 JSON、改动点裁图）
- 红线遵守：未跑 insert.py、未 commit、未 push、未发 Discord、未跑 lint --write、未手改 index.json、未碰其他周/其他版；Q58 未动；渲染锁按规取用并释放。

## 一、改动（expl.py，4 处；其余源码未动）

### 1. Q126（proofread-round1 問題 2，次要版級）— 已改

- 位置：`expl.py:316`，`n_read2`（P8 RÉPONSES 答案注記 Q126）
- 改前：`126. B（晚上出門去看燈光）`
- 改后：`126. B（下午出門去看燈光）`
- 依据：P8 閱讀短文原文 `L'après-midi, ils vont voir les lumières de Lyon`（下午去看燈光）；答案字母 B 本身正确，只改中文注記一時段词。

### 2. D1 box_senat（核心級錯誤，本版存在）— 已改

- 位置：`expl.py:135`，`box_senat`（P6「LES PHRASES DES JOURNAUX」報刊短語框）
- 改前：`« Le texte part en commission mixte. » — 法案回國民議會。`
- 改后：`« Le texte part en commission mixte. » — 法案送交混合委員會。`
- 依据：法語原文方向是法案**送交**混合委員會（part en commission mixte），不是回國民議會；核心版 `expl.py:133` 自身釋義 `Le texte repart à l'Assemblée.` 方向就是错的（proofread-round1 第 76 行曾把它当作「核心既定釋義」排除，但核心釋義本身是错的）。本版用語与本版既有写法一致（`混合委員會`，见 `n_chart5`、`chart_note`、`g6`）。
- 注意：P2 議程表「12月7日星期一 — 社保法案回國民議會」是另一处、另一事实（社保法案 12 月 7 日回國民議會新讀），**未动**，仍在 p2 SVG 中。

### 3. D2 n_fill5f（核心級錯誤，本版存在）— 已改

- 位置：`expl.py:270`，`n_fill5f`（Q72 答案注記，P8）
- 改前：`72. aller（去電影院看場電影）`
- 改后：`72. aller（去 Futuroscope 看晚會）`
- 依据：題面 `Pour voir la soirée, on peut ___ au Futuroscope.`（答案 `aller`）；核心值 `Aller au cinéma` 是错的，应为 `Aller au Futuroscope`。本版 Futuroscope 保留法語專名（正文各处均如此），中文注記按本版写法譯為「去 Futuroscope 看晚會」。

### 4. L1 n_gp3（核心級錯誤，本版存在）— 已改

- 位置：`expl.py:289`，`n_gp3`（Q99 答案注記）
- 改前：`99. choisir（四個時態：choisir）`
- 改后：`99. choisir（四個不定式：choisir）`
- 依据：`gagner, voter, s'illuminer, choisir` 是四個**不定式**，不是四個時態；核心值 `quatre temps : choisir` 应为 `quatre infinitifs : choisir`。本版 `gp3` 栏头已写「四個不定式 — gagner, voter, s'illuminer, choisir.」，注記现与之一致。本注記不印出（P8 印出注記仍 121/150；SVG 中无此串，改前改后皆然），属数据层改正。

## 二、未改：Q58（proofread-round1 問題 1 是假問題）

- proofread-round1 指控 Q58 題幹、P4 辯論框、P8 答案注記与 P4 賽果表自相矛盾，建议同步核心 fix1 写法（Lille 取代 Marseille）。**该指控不成立，不执行。**
- Q58 正确：J11 馬賽主場 2–3 負於勒芒（多家報導明寫 « une semaine après son incroyable défaite contre Le Mans (2–3) »，proofread-round1 證據 2 自身亦承认）；題幹 « Marseille a perdu contre ___ , le promu. »、辯論框 « …après sa victoire à Marseille ? »、P8 注記 « 58. Le Mans（勒芒在客場擊敗了馬賽）» 均与 J11 事实一致。
- `content34.py:161`、`:193` 及 P8 Q58 注記**原样保留**，未做任何改动（SVG p4/p8 中 Q58 字串与改前一致）。

## 三、重渲染（run.py → render.py → webpdf.py；渲染锁 `fr-zh-tw-fix1-13321-1796102164`）

- 渲染前：磁盘 53G 可用、可用内存 644MB（>500MB 门槛）。
- 锁等待说明：05:15 锁在 fr-en-fix1b 手中（其渲染进程已被运行环境重启杀掉，owner.txt 残留）；05:25 锁转到 fr-it-fix1（活锁，其 run.py 在跑）；本任务轮询等待至锁释放后以 noclobber 原子创建取锁，读回验 token 一致；渲染完成后验 token 释放。未覆盖他人 live 锁，未无条件 rm（仅在 stale 判定下才可回收，本次未触发 stale 回收——锁是正常释放的）。
- `run.py` exit 0，零 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23）。P8 keys 流止于 col 3 y=2057.5，Atget 图落位于 y=2067.5（与改前相同）。
- `.text.md` 由 `export_fr_w50.py` 从源稿重导（547 条目、150 题、1097 行）；与改前 diff 仅 3 行（765/1081/1093），恰为 D1/D2/Q126 三处；n_gp3 不在 .text.md 中（与改前一致）。

## 四、重渲染后产物（新 SHA 与大小）

| 产物 | 改前 | 改后 |
|---|---|---|
| 印刷版 PDF `La-Lucerna-VOL7-fr-zh-tw.pdf` | 12,562,400 B，`69eb8fae574a9bf77d1eec1f9add7cb6a1a73c0ae0f879ae69a739e3e9ba3772` | **12,562,796 B，`7fc71d1953e88f9d200b17c8366b8d12a9304497d8f981ca56993090ae690287`** |
| 网页版 PDF `La-Lucerna-VOL7-fr-zh-tw-web.pdf` | 1,622,082 B，`db6bc3128205482d8be5462b0f4d68af4e70d49e61fc16d6cc23b7dff934b8f3` | **1,622,919 B，`a5b1f0c84380f02eea8ca1478231b5492906785d2f774bcd100c8a020b6a969f`** |
| `.text.md` | 49,735 B，`2857a2dbb0abe402b3aec3341cc8e6852cb4736d560887e495b529a73b9fcaff` | **49,742 B，`41083b16267dd83ad59f80a01928b5de827768700355b1b390365aa5a438a19a`** |

- SVG 变化范围：仅 p6（`abb75670b43c14495fcec2eaf2f148f968e590d5f400d52e689c4cbdd231f3c4`，原 `72632116…`）与 p8（`52b77322479623077fe73b9c5df0ff0ca64ac8e74c99443f3135870e0b37ee46`，原 `10e1ef3b…`）变化；p1–p5、p7 与改前字节相同。

## 五、门禁结果（全部重跑，输出见工作日志目录）

| 门禁 | 结果 |
|---|---|
| `run.py` | exit 0，TOTAL 150，零溢出警告 |
| `freeze.py baseline`（--build 本版） | **8/8** SVG 字节一致 |
| `freeze.py diff`（对 core-fr） | 新增 CJK **2633**（改前 2635；−2 = n_fill5f −4、box_senat +2）；新增 Latin 字串 259（不变） |
| `audit_freeze_diff.py` v2 | **FAIL（已裁定，预期内）**：仅 2 条冻结字面变化，恰为 Q58 两句，方向为核心 0 處／本版 1 處（本版保留 « victoire à Marseille » 与 « Marseille a perdu contre ___ »；核心 fix1 改為 Lille）；新增数字 token 0。裁定：本版 Q58 写法正确（J11），核心 Lille 改法错；此 FAIL 不是本版缺陷，不阻塞。 |
| `p8.py extract`（--total 150） | 印出注記 **121/150**（parse: joined，与改前相同） |
| `p8.py compare`（对核心 P8） | **CLEAN**，missing=[]，extra_count=0，keydiff=[150] |
| `occlusion_audit.py` | **0 flags**（自检 6 类阳性对照全部触发、干净对照静默） |
| `boxtitle_check.py` | 40 titles、388 body lines、**0 DEFECT、0 OBSERVE、0 marginal** |
| `sweep_text_overflow.py`（right>1890 或 y>2690） | **0 flags** |
| `post_gates.py`（print/web 文字层） | **ALL OK**：8/8 页 posdiff=0、msdiff=0；pdftotext 各 49,978 B、逐字节一致 |
| P8 最小字号（print/web） | min **11.25pt**、median 11.25pt、689 spans（≥ 9.75pt 下限） |
| P8 级别徽章计数 | core = edition = {A2: 16, B1: 15, B2: 7} |
| §1.1 SVG 审计 | paper=True、gold=[]、nearblack=[]、stroked_rects=0 |
| `probe_cjk.py` | 仅「冠」1 命中——已知探針假報（「冠」簡繁同形，KIT §六已记），非问题 |
| 改动点卡面目检 | P6 短語框裁图：« Le texte part en commission mixte. » — 法案送交混合委員會。无溢出；P8 答案区裁图：72. aller（去 Futuroscope 看晚會）、126. B（下午出門去看燈光）无溢出，Atget 图在位 |

## 六、待协调员 / 下轮校对注意

1. 本版仍须一整轮全量校对（SOP §8：改构建源码 → 整期重渲染 → 从头再做一轮全量校对，零问题才算定稿）。本 fix1 只修了指明的 4 处 + 驳回 Q58，不宣布定稿。
2. `audit_freeze_diff.py` v2 的 FAIL 会一直存在，直到核心 Q58 改回 Marseille（J11）写法；下轮校对见到此 FAIL 应按本日志裁定处理，不要再把 Q58 当作本版问题重提。
3. 核心版三处错误（D1/D2/L1）仍在 `core-fr/expl.py` 中（`box_senat`、`n_fill5f`、`n_gp3` 仍为错值）；其他 fan-out 版若从同一核心生成，同样带错，需各自核查。核心 fix 由核心线处理，本任务未动核心。
