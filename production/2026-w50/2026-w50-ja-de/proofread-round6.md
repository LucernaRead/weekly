# 校对报告 — Lucerna Weekly 2026-W50 日语 × 德语读者版（第 6 轮）

- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对员：第 6 轮独立校对，2026-12-07
- 校对对象：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-ja-de/`（M1 修后重渲染产物）
- 依据：`/home/hatch/workspace/weekly-git/SOP.md` §8（proofread-until-zero）、round5 §M1、M1-FIX-LOG
- **结论：定稿（FINAL — 0 个问题）**

---

## §1 三产物核实（与任务书基线逐项一致，产品未变）

| 产物 | SHA-256 | 字节 | 与基线 |
|---|---|---|---|
| print PDF `Lucerna-VOL7-JA-DE.pdf` | `edc598e67e1330547cd973157365bc9f9a6de6d878fa59d6d7b3c4625e2fc36b` | 19,437,391 | 一致 |
| web PDF `Lucerna-VOL7-JA-DE-web.pdf` | `30481f4dba9c017a4cbbde87cf385fa2dd99b8f884746685339cfe5a6d5e966c` | 2,371,207（< 7 MB） | 一致 |
| `.text.md` `2026-w50-ja-de.text.md` | `c2c6eedfc8bcac4b70e0cf4a57f777c7d486a926bfaf0835274eef7d22f64583` | 53,784 | 一致 |

核心对照（core-ja）：print `c74bb15531f5ca1a873eb7e51dbb3a0966dfed22c5c1bc9226937a2b30064f6c`（19,578,412 B）、web `6f80eda619e216fc488d04bebbdb39d99a6fb447a4ca5aea1296885f349a878d`、text `a3bc85ac6f34b575eb734bf384cb61e3eef20feb9129e514ece82e6e70889e50`——三项均与基线一致（注：zh-cn 版 web PDF `769241cf…` 与 core web 差 7 字节，系 M1 日志已说明的字体子集 zlib 非确定性，print/text 逐字节相同，不属本版）。

---

## 一、M1 核验（round5 的 1 个问题已修，全 5 层在位）

| 位置 | 现状（过去形） | 层 |
|---|---|---|
| a. P1 头条第 1 段 `content12.py:40` | `発表されました` ×3（含 11 月 5 日提名句） | 源码/SVG/print/web/text.md |
| b. P1 头条第 3 段 `:42` | `1日の夜7時に発表されました` | 同上 |
| c. P1 右下小框 `:127` | `夜7時に発表されました`，下接ベスト 10 全 10 語 | 同上 |
| d. P7 B1 导语 `content7.py:33` | `12月1日に、両方が発表されました` | 同上 |
| e. P1 封面横幅 `:27` | 标题 `12月1日に発表！` + 副行 `東京會舘で発表されました` | 同上 |
| f. P5 导语 `content56.py:17` | `開かれました` / `ありました` | 同上 |
| :76 趋势框 `content12.py:76` | `31組が挑んだ` | 同上 |
| P1 练习 Q1 `:54` / Q3 `:58` / Q7 `:151` | 题干均 `発表されました`，键不变（1 / 7 / A） | 同上 |
| P7 今週のフレーズ `:116` | 引句 `発表されました` + 德译 `Der große Schlagwort-Preis wurde am Dienstag, 1. Dezember, verkündet.` | 同上 |
| P8 答案附录 Q1/Q7 | 德语注释 `wurde am 1. Dezember verkündet` ×2 | text.md ×2、p8 SVG ×2、print ×2 |

计数总账（text.md / print PDF / SVG 合并文本三处一致）：`発表されました` ×10、`挑んだ` ×1、`wurde am 1. Dezember verkündet` ×2、旧未来形 `wird am 1. Dezember verkündet` ×0。

**KEEPERS 仍为未来形（不改，全部核实）**：`:64` 今年の漢字练习、`content7.py:123` 今年の漢字引句（德译 `wird am 14. Dezember verkündet`）、`:173` slot-6 冬奖（12 月 10 日）、`content56.py:133` 同句复述。text.md 残留 `発表されます` 恰为此 4 处。

**时态一致性全版扫查**：text.md 剩余 `されます` 10 处逐一核对——冬奖 12 月 10 日支给、紅白 12 月 31 日放送、FNS 第 2 夜 12 月 9 日、GP 决赛 12 月 10–12 日、J1 赛季 2027 年 6 月 6 日终了等，全部指向 12 月 9 日及以后的未来事件；`開かれます` ×2 均为 GP 决赛（12 月 10 日）；`決まります` 仅败者复活 12 月 20 日。无其他“结果已印、措辞仍未来”的矛盾。

---

## 二、其余核验

### 1. TO-FILL 恰为 2 处

slot 6 冬奖平均额（`content12.py:173`，12 月 10 日）与 M-1 敗者復活（`content56.py:20` 桥接，12 月 20 日）；`verify-fill.py` problems=0；旧空白串源码 0 处。

### 2. 150 题重推（全对）

`run.py` TOTAL 150（A2 48 / B1 75 / B2 27；Ausfüllen 50、Auswahl 51、Zuordnen 12、Satz bilden 8、Richtig/Falsch 11、Lückentext 13、Übersetzen 4、Schreiben 1），与 round5 分布一致；`ex_audit.py` 逐题清单 1–150 连续，Q1/Q3/Q7 键 1/7/A 未变；p8 extract 150/150；p8 compare vs core CLEAN（keydiff [137–140] 翻译答案，预期），self CLEAN（[]）。自 round5 起除 M1 串外无源码改动（freeze diff 构成与同步基线相同，见 §三），round5 的逐题重推结论继续有效。

### 3. 机械门禁独立重跑（本轮 scratch：`scratch-ja-de-round6-dec06/`，`run-gates-r6.sh de`，EXIT=0）

| 门禁 | 本轮重跑结果 |
|---|---|
| ex_audit / run.py | TOTAL 150（分布同上） |
| freeze baseline | 8/8 OK（SVG 由源码重建，逐页 hash 一致） |
| freeze diff vs core | CJK 13 / Latin 408，与同步基线构成一致 |
| p8 extract / compare | 150/150；vs core CLEAN [137–140]；self CLEAN [] |
| occlusion_audit | 自检 OK（六类阳性全触发），0 flags |
| ja-core-checks | BARE 2（同 round5），KINSOKU 0 |
| bandscan / sweep | OK / 0 flags |
| wrap-check | R4 0 remaining（28/28） |
| lines | 1164 |
| pdf-check | print=web 逐页，P8 spans 778，min 9.975 pt，0 below 9.75 |
| boxtitle | 0 DEFECT（44 titles / 522 lines） |
| spill | 0 SPILL（36 boxes / 125 OBSERVE） |
| verify_fanout de | problems=0 |
| verify-fill | problems=0 |
| pdftotext 三模式 | print=web 逐字节一致（51575 / 100773 / 50573） |

### 4. 目检（改动卡片 P1/P5/P7/P8 逐版看图）

- P1：横幅副行过去形与头条“大賞は『りくりゅう』”不再矛盾；趋势框“31組が挑んだ”在位；Q1/Q3/Q7 题干过去形、Q6 汉字 keeper 未来形；版面干净，无溢出/遮挡。
- P5：导语“開かれました…ありました”在位；TO-FILL 桥接在位；版面干净。
- P7：B1 导语过去形；フレーズ栏引句 + 德译 `wurde … verkündet` 在位；汉字 keeper 未来形 + `wird … verkündet` 在位；诊所 `Die Zeitangabe steht am Satzanfang.`、句型 `einwerfen.` 在位；版面干净。
- P8：答案附录 Q1/Q7 德语注释 `wurde am 1. Dezember verkündet`、Q6 `wird am 14. Dezember verkündet` 在位；Q150 范文 175 字；版面干净。
- 红线扫描：无国际政治；德语层无中文残留；ABSTRACT.txt（德语）主题与事实一致。

---

## 三、观察（非问题，记入档）

- **O1（继承，round1–5 同项，协调员已裁决接受）**：家具与 tables.py 不符（gloss 前缀 `Anm. — `、P8 分隔符 `— Seite {n} —`）。成品沿用 W49 ja-de 已出版家具，家族内一致。
- **O2（Q133 题干时态，pre-existing，round4 已接受）**：P8 D 节组词碎片 `見ます` vs 同页 C/H 节 `見ました`，未改，不计入问题。
- **O3**：Q50 干扰项 B `219.02点` 为 AFP 误报的シン・ジア总分（官方 220.84），作干扰项无害（round5 同项）。

---

## 四、结论

**定稿。** M1 的 6 处 + :76 + 3 处练习题干 + P7 引句及德译 + P8 答案注释，全部在源码/SVG/print/web/text.md 五层改成过去形，键不变；KEEPERS 4 处仍为未来形；全版时态扫查无新增矛盾；TO-FILL 恰为应留 2 处；150 题全对；全部机械门禁独立重跑全绿；改动卡片 4 版目检干净。

只读核验：未改任何版文件、未重渲染、未跑 insert.py、未 commit、未 push、未跑 lint --write、未手改 index.json、未取渲染锁；门禁输出写在本轮 scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-de-round6-dec06/`。
