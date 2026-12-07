# 校对报告 round5 — 2026-w50-ko-zh-tw（目标语韩语 × 读者繁體中文）

- **结论：定稿 FINAL — 零阻塞问题。** B1、B2 均已修复并核实；round4 全部通过项无回归；全量门禁绿。
- **校对日期：** 2026-12-07（UTC）；独立校对 round5（post-FIX-B 重校）。
- **基线 SHA（实测，与 FIX-B 给定值逐字一致）：** print 68,962,402 B `bd3d822662b4dbc1…`；web 4,090,456 B `6ddce0ecd11f5ce2…`；text 41,880 B / 1,158 行 `c31e27d86dddca8f…`。core-ko print 68,918,710 B `de39456d1019b928…` 亦一致。

---

## 1. B1 已修复并核实 ✓

- content34.py:132 引言段恢复「FC서울은 이미 일곱 번째 우승을 확정했어요.」（text.md:473 亦在位）。
- P7 金句 content7.py:123「FC서울은 이미 일곱 번째 우승을 확정했어요」逐字来源恢复。
- check_core：**phrases all verbatim: True**（round4 为 False）。

## 2. B2 已修复并核实 ✓

- content34.py:138「서울·대전 본선 진출권 확정」、:139「광주 잔류 — 승강 플레이오프 뒤에 정해져요」—— 진출권/잔류 均恢复正文用法。
- check_core：**gloss fails 0**（round4 为 1）；check_gloss misses **15**（round4 为 16，新增的 '진출권' 消失）；orphan issues **0**。
- Gloss 行 :141 未动，8 张 SVG 全部与 core 不同（`diff -rq` 8/8 differ）；CJK 计数 83/173/129/105/141/103/231/1385，与 round4 相同。

## 3. 回归检查（round4 通过项全部复核）✓

- **F1：** content56.py:17「장원영은 여섯 번째로 사회를 봤어요。」在位；Q71 键 6 不变。
- **F2：**「12월 18일까지」五处全在（正文:150、P6 日期框:156、Q90 选项 A、registry note、P8 注析）；「12월 18일 이전」全版 0 残留；Q90 键 A 不变。
- **Final A：** 대전 3-1 울산、강원 1-1 FC서울、전북 2-1 인천；서울 74、대전 59、울산 57、강원 55（50득점）、전북 55（49득점）、인천 52（text.md:481/483）。
- **AAA Day 2：** 7 대상齐全（TXT · CORTIS×2 · NMIXX · 박지훈 · 김유정 · 변우석，text.md:625）。
- **ACL：** 印文「울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요」与 round4 裁决措辞**逐字未变**（text.md:485），未重议。
- **P4 溢出：** 仅 cosmetic；occlusion 0；P4 卡片目检（`card-4-4.png`，自印刷版 PDF 渲染）无重叠、无截断、无断行；恢复句、ACL 框、광주 잔류、gloss 行均在位，왜 段完整。

## 4. 全量重校

- **练习重推：** Q47–64 逐题对 P4 新正文重推（日期/比分/2골/우승 확정/동시 시작均有据），键与 registry 及 P8 答案栏一致；Q65–82、Q88–92、Q113–150 沿用 round4（p8 keydiff=[] 证明未变）。150 题键全部通过。
- **门禁（本轮独立重跑，`gates-zh-tw.log`，EXIT=0）：** freeze baseline 8/8；freeze diff 与 round4 逐页比对——P1/P2/P3/P5/P6/P7/P8 **逐字节相同**，仅 P4 变化，新增 token 恰为 광주/잔류/진출권、删除恰为 강등/팀；p8 compare CLEAN，keydiff=[]（含 self）；keycheck 1 处（Q134 注析缺失，已知 artefact，与 round4 相同）；occlusion **0**；boxtitle 0 DEFECT / 0 OBSERVE；spill **0**（436 observes，与 round4 逐项相同）；f5/f8 通过；P8 最小字号 9.975pt；print/web 文字层三模式逐字节相同（50398/93516/49305 B）；泄漏 0；registry 150 条连续；web 4.09 MB < 7 MB；P8-D 检查通过。
- **非阻塞备注（沿用 round4，不构成缺陷）：** N1 ACL 行无日期（印文准确）；N2 P4 FLOW OVERFLOW 日志行仍在，cosmetic；N3 Q134 注析缺失、P8 最小字号 9.975pt。

---

## 5. 工作底稿

- Scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-zh-tw-round5/`（`run-gates-round5.sh`、`gates-zh-tw.log`、`freeze-diff-zh-tw.json`、`card-4-4.png`）
- 未做：无 commit、无 push、无 `lint --write`、无 index.json 改动。
