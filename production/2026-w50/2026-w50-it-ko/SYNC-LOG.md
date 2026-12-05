# SYNC-LOG — W50 it-ko 同步归档（core-it fix9+fix10 → build 16）

- **版**：`2026-w50-it-ko`（目标语 it，读者母语 ko）
- **同步渲染**：2026-12-05 10:54:12–10:55:55Z（`render-C9-ko.log`）
- **版目录**：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-it-ko/`

## 归档说明（本文件来源与原因）

- **主源**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-sync-C/render-C9-ko.log`（6,435 B，ko 渲染全程日志）
- **辅源**：同一目录下 `WORK-LOG.md` 的 ko 相关条目（只摘与 ko 同步相关的行）
- **摘录时间**：2026-12-05 19:28 UTC
- **归档原因**：版内此前无 `SYNC-LOG.md`；上一任 KIT 刷新员按停手条件未建；`WORK-LOG.md` 的 ko 条目不完整（无 ko 渲染过程记录，只在复核条目中提及 ko 产物 SHA）。协调员已决定：授权以 render log 为主源归档。
- **本文件只摘录两源文件内容**，不改写、不编造缺失项；源记录未载的项目写明「源记录未载」，不补。
- **参照格式**：同目录 `SYNC-LOG.md`（it-zh-tw，6,550 B 完整版）。
- **未做事项**：只新建本文件；未改任何产品文件，未渲染，未 commit，未 push，未跑 lint，未碰推循环、锁、stash、其他周其他版，未动 `hidden_files/w50/ledger.md` 与 `run-log.md`。

## 同步依据（核心 build 16，fix9 + fix10）

- 核心 `core-it/` 为 build 16（fix9 + fix10；核心指纹见 `WEEKLY-KIT.md` 与 `proofread-round3.md` §1：print `0b566ad7d79ce468e81597f625bd155950bc10dddaafdf5cd9406666d8e4cfd1` 12,066,379 B；web `719354c1ad005ba953ad40637ebacd26b686498f67f8beb1fb918b44d547a41c` 1,067,157 B；text `90914e8432e379ddd32433da255cea74787aeeebf5c0c1f700464c9706f6b622` 44,032 B）。
- fix9：五句正文新句；fix10：Q18 题干加动词提示。WORK-LOG 10:53Z Step 0/1 源码复核：presepe 新句 ×1、Q18 `(andare)` ×1、旧裸题干 ×0、`due pareggi senza gol` ×1、`sogna la rimonta sulla Lazio capolista` ×1、`l'Italia scopre il girone di Euro 2028` ×1、`Ogni misura deve avere la sua copertura` ×1、Q18 键 `andiamo` 在位；三版（ko / zh-cn / zh-tw）全部一致，18/18 在位。未重跑 `apply_fix9fix10.py`。
- Q15 预检（WORK-LOG 11:09Z / 11:54Z / 12:37Z 条目，三版均）：重渲前 `.text.md` 均为 `"sospese in 14"`（L195）+ `"15. 14"`（L1047），`"sospese in 13"` ×0。

## 取锁（WORK-LOG 10:53Z 条目）

- 10:53:55Z 第 1 轮即取到锁（等锁 0 秒；启动时 `owner.txt` 已空，前锁主 `it-fr-fix1 pid 54855` 在 10:52–10:53 间释放并退出）。
- token：`it-sync-C-fix9fix10 2026-12-05T10:53:55Z pid=57232`；`owner.txt` 与 `mytoken-C9.txt` 逐字一致，已复核。
- 开始串行渲染：ko → zh-cn → zh-tw。

## 渲染（`render-C9-ko.log`，10:54:12–10:55:55Z）

- 内存门：`mem available 1154MB`（try 1）。
- **run.py rc=0**：TOTAL 150（A2 47 / B1 70 / B2 33；页分布 {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}；model words 91）。
- **render.py rc=0**：8 卡（p1-prima / p2-vita / p3-cultura / p4-sport / p5-giovani / p6-approfondimento / p7-lingua / p8-valutazione）+ print PDF 13,289,250 B。
- **webpdf.py rc=0**：8 页 from svg/；410 distinct chars；`La-Lucerna-VOL7-it-ko-web.pdf` 1,272,700 B，47,662 text bytes。
- **export .text.md rc=0**：`2026-w50-it-ko.text.md` 46,827 B，150 exercises，663 recorded strings；registry pages {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}。
- log 内无 FLOW OVERFLOW / TOO WIDE 警告记录。

## 校验（`render-C9-ko.log`）

### legacy 校验（6a / 18.20）

- SVG p6 `6ª`：1；SVG `7ª` files：0；SVG p2 `18.20`：3；SVG p2 `17.30`：0。

### verify fix9+fix10（text.md + print PDF，空白归一化；`verify_fix9fix10.py` rc=0，**VERIFY PASS**）

text.md 与 print PDF（8 页，38,501 字符）逐项一致：

| 检查项 | text.md | print PDF |
|---|---|---|
| `In molte piazze c'è anche il presepe, con le statuine e le luci.`（fix9 S1） | [OK] ×1（want 1） | [OK] ×1（want 1） |
| `due pareggi senza gol`（fix9 S2） | [OK] ×1（want 1） | [OK] ×1（want 1） |
| `La Roma, seconda a due punti, sogna la rimonta sulla Lazio capolista.`（fix9 S3） | [OK] ×1（want 1） | [OK] ×1（want 1） |
| `Domenica 6 dicembre, a Belfast, l'Italia scopre il girone di Euro 2028`（fix9 S4） | [OK] ×1（want 1） | [OK] ×1（want 1） |
| `Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti.`（fix9 S5） | [OK] ×1（want 1） | [OK] ×1（want 1） |
| `Noi ___ (andare) al mercatino di Bolzano.`（fix10 Q18 新题干） | [OK] ×1（want 1） | [OK] ×1（want 1） |
| `Noi ___ al mercatino di Bolzano.`（旧裸题干） | [OK] ×0（want 0） | [OK] ×0（want 0） |

另：p2 SVG `presepe` ×3（want 3）、`(andare)` ×1（want 1），均 [OK]。

（注：log 内各句以 50 字符截断显示，上表按 WORK-LOG 源码复核所载完整句补全句尾；计数与 [OK] 结论均引自 log 原文。）

## 新三产物（2026-12-05 10:54–10:55Z 渲染；post-sync SHA，引自 log 末尾）

| 产物 | 大小 | SHA-256 |
|------|------|---------|
| Print PDF `La-Lucerna-VOL7-it-ko.pdf` | 13,289,250 B | `acf80b64f4082e77bb8e7c7f47cc84ddfef33753a258ccf1a37e7b6d9451b89a` |
| Web PDF `La-Lucerna-VOL7-it-ko-web.pdf` | 1,272,700 B | `a03227d7104ef07b6bb9f9ccd8957a5f2c6027faf1cd531c8202ff747660a26c` |
| Text `2026-w50-it-ko.text.md` | 46,827 B，1329 行 | `184e5c926d6433cea1f209416fab18a68cb897ee03466b6961762390a6d88e42` |

- **现盘实测核对（归档员 2026-12-05 19:28 UTC，`sha256sum` + `stat` + `wc -l`）**：三产物 SHA 与上表逐字节一致，大小一致，text.md 1329 行一致。**核对通过，方建档。**
- WORK-LOG 后续复核条目（11:09Z / 11:54Z / 12:37Z / 13:17Z）所载 ko 三产物 SHA（print `acf80b64…` / web `a03227d7…` / text `184e5c92…`）与上表一致；其间 ko 产物未动。

## 门禁 / freeze / p8 / 卡目检

- **源记录未载**：`render-C9-ko.log` 与 `WORK-LOG.md` 的 ko 条目中均无 freeze baseline/diff、p8 extract/compare、occlusion、boxtitle、spill、print/web 文字层门禁及 8 卡目检的记录。本轮同步未在两源中留下上述门禁结果，不补记。
- （后补状态见下节 round3：round3 独立重跑门禁 G1–G9 全部通过、8 卡目检无问题，证据在 `proofread-round3.md` §3/§5，非本次同步源记录。）

## 同步后状态：round3 定稿

- **round3 独立全量校对已定稿：2026-12-05 19:17 UTC，0 项实质问题**（见 `proofread-round3.md` 结论；定稿针对现盘 10:55 产物，即本文件上表 SHA）。
- round3 §1 实测三产物 SHA 与本文件上表逐字节一致；§2 复核 fix9+fix10 的 6 处改动全部在成品中落地且与核心逐字一致；§3 门禁 G1–G9 全部通过（freeze 8/8、p8 CLEAN、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、文字层 47,662 B 逐页一致、P8 最小字号 9.75pt、答案 distinct 150）。
- round3 观察项 O6：`WEEKLY-KIT.md` 曾登记 fix1 04:09 的旧三产物 SHA 与核心 build 14 指纹，与现盘不符；KIT 已于 2026-12-05 19:26 UTC 按 round3 §1 实测值刷新（见 `WEEKLY-KIT.md` 补记）。O7：本文件即此前缺失的版内 SYNC-LOG。
- round2（04:20，针对 fix1 产物）的定稿结论因本次 10:55 重渲染、三产物 SHA 全部改变而过期；以 round3 为准。

## 结论

**同步完成（2026-12-05 10:55:55Z），verify_fix9fix10 VERIFY PASS，三产物 post-sync SHA 与现盘逐字节一致；round3 已于 2026-12-05 19:17 UTC 对现盘产物全量重校并定稿，0 项实质问题。**
