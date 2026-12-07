# 校对报告 round4 — 2026-w50-ko-zh-tw（目标语韩语 × 读者繁體中文）

- **结论：未定稿 — 2 项阻塞问题**，均为 evening fill 引入的 core 层回归（F1/F2 已修好，填数事实全部新鲜核实正确）。
- **校对日期：** 2026-12-07（UTC）；独立校对 round4。
- **基线 SHA（实测，与任务给定 fill 基线逐字一致）：** print 68,962,130 B `2c4a11c639b4c2e7…`；web 4,090,179 B `fd3c313f09d1e951…`；text 41,814 B / 1,158 行 `a0798de3fac898f8…`。core-ko 新 print `c8b53628d13cd78e…`（68,918,442 B）亦核实一致。

---

## 1. 已核实通过

- **F1：** P5 引言段恢复「장원영은 여섯 번째로 사회를 봤어요.」（content56.py:17；P5 SVG 与卡片在位）。Q71 题干 봐요→봤어요——**裁决：正确**（12/6 典礼已结束，与源句时态一致；键 6 不变，registry Q71 key `6`）。
- **F2：** 五处全改「12월 18일까지」（正文:150、P6 日期框:156、Q90 选项 A、registry note、p8 小字注析）；「12월 18일 이전」全版 0 残留；键 A 不变。
- **Final A 填数（新鲜核实，fourfourtwo / MT / 일간스포츠 Dec 6 三源一致）：** 대전 3-1 울산、강원 1-1 FC서울、전북 2-1 인천；서울 74、대전 59、울산 57、강원 55（50득점）、전북 55（49득점）、인천 52。✓
- **AAA Day 2（新鲜核实，Soompi / mydramalist / allkpop 一致）：** 7 대상 TXT · CORTIS×2（노래·뮤직 프론티어）· NMIXX · 박지훈 · 김유정 · 변우석，框内 7 项齐全。✓
- **ACL（TOP PRIORITY 裁决：fill agent 正确，brief 预核实说法错误）：** fourfourtwo「서울·대전만 코리아컵 결과와 관계없이 ACLE 본선 직행 확정」；일간스포츠列举全部情形——「울산 PO + 강원 ACL2」与任一情形都不符（대전夺冠→울산直通/강원 PO/전북 ACL2；강원夺冠→강원直通/울산 PO/전북 ACL2；非前四夺冠→울산直通/강원 PO）。MT 同文「강원 ACL2 확정」与该情形分析矛盾，属孤证。印文「울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요」正确。**코리아컵 결승 2027년 6월 5日亦核实**（Wikipedia 2026-27 코리아컵赛程 + 일간스포츠：8강 5/19、결승 6/5）——任务所疑日期无误。
- **P4 溢出注：仅 cosmetic。** 왜 gloss 框 rect y=1180 h=86.2（止于 1266.2），练习卡始于 1268，1.8px 间隙；occlusion 0；P4 卡片目检无重叠、无截断。FLOW OVERFLOW 日志行可留。
- **Gloss：** 8 张 SVG 全部与 core 不同（`diff -rq` 8/8 differ）；CJK 计数 83/173/129/105/141/103/231/1385（P8 较 round3 少 1 字，系 Q90 注析删「在」所致，一致）。
- **门禁（本轮独立重跑，`gates-zh-tw.log`，EXIT=0）：** freeze baseline 8/8；diff 仅 P4/P5/P6/P8（P1/P2/P3/P7 零变化；新增 latin 均为填数内容 ACL/FC/CORTIS/NMIXX/TXT）；p8 compare CLEAN，keydiff=[]；keycheck 1 处（Q134 注析缺失，已知 artefact）；occlusion 0；boxtitle 0 DEFECT；spill 0（436 OBSERVE 均为正距离近邻）；f5/f8 通过；P8 最小字号 9.975pt；print/web 文字层三模式逐字节相同（50332/93373/49239 B）；泄漏 0；registry 150 条连续；web 4.09 MB < 7 MB。
- **练习重推：** Q47–64（P4，逐题对正文重推，键与 registry 及 P8 答案栏一致）、Q65–82（P5，Q71 现有依据，键 6）、Q88–92（P6，Q90 键 A）、Q113–150 沿用 round3（p8 keydiff=[] 证明未变）。150 题键全部通过（除下述两项所涉的 P7 引文与 gloss 外）。
- **卡片目检：** P4/P5/P6/P8 逐张看过（`card-4/5/6/8.png`，自印刷版 PDF 渲染），填数框、AAA 框、日期框、Q71/Q90 均在位，无溢出、无重叠、无断行。

---

## 2. 阻塞问题（2 项）

### B1 P7 金句失去逐字原文依据 — fill 修剪删句

- `apply_trim.py` 的 trim-intro-fcseoul 删了引言段句「FC서울은 이미 일곱 번째 우승을 확정했어요.」（理由「7th title in 대관식 para below」）。
- 该句是 P7 金句「FC서울은 이미 일곱 번째 우승을 확정했어요」（content7.py:123，标注 4면）的**唯一逐字来源**；现全版仅存于 P7 引文本身（text.md:995）。大冠式段只以拆句表达同一事实（「통산 일곱 번째 우승이에요。33라운드에 이미 우승을 확정했어요。」），不构成逐字引文。
- 实测：check_core「phrases all verbatim: False」（round3 为 True）。
- 修复：恢复该句（约 1 行空间，P4 已溢出——须另找空间），或把 P7 金句改成大冠式段中的逐字句。Core 层，须重渲染、重校。

### B2 P4 gloss「진출권 / 잔류」成孤儿 — intro 改写删词

- Fill 把引言段末句改成「최종 순위가 정해졌어요.」，删掉了 진출권/잔류在正文中的唯一出现；现 P4 SVG 中 진출권仅存于 gloss 行本身（「譯注｜진출권」元素），잔류亦仅存于 gloss 行（check_core 因元素切分只报 진출권，实质两者皆孤儿）。
- 实测：check_core gloss fails 1（round3 为 0）；check_gloss misses 16（round3 为 15，新增正是 '진출권'）。
- 注：FILL-LOG §7 称此为假阳性（「renders inside '진출권과'」）是误判——「진출권과」在全版不存在。
- 修复：删 gloss 行中 진출권/잔류两项，或在正文恢复一处用法。Core 层。

---

## 3. 非阻塞备注

- **N1：** FILL-LOG 称 ACL 行含「（2027년 6월 5일）」，实际印文无日期；印文无日期仍准确，不构成缺陷（日志与产品不符，仅此记录）。
- **N2：** P4 FLOW OVERFLOW 日志行仍在，cosmetic（见 §1）。
- **N3：** Q134 注析缺失、P8 最小字号 9.975pt——沿用已知 artefact，非本轮新问题。

---

## 4. 修复要求（SOP §8.4）

1. 修 B1、B2（core 层：content34.py 引言段/gloss、content7.py 金句二选一）。
2. 修复后重渲染印刷版与网页版，更新 KIT SHA。
3. 重新做一整轮全量校对，零问题方可定稿。本轮报告不作为定稿依据。

---

## 5. 工作底稿

- Scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-zh-tw-round4/`（`run-gates-round4.sh`、`gates-zh-tw.log`、`freeze-diff-zh-tw.json`、`card-4/5/6/8.png`）
- 未做：无 commit、无 push、无 `lint --write`、无 index.json 改动。
