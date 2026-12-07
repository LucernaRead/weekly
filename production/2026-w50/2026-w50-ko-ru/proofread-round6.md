# 2026-w50-ko-ru 校对报告 round6（post-B1/B2-fix re-proof）

- 版：2026-w50-ko-ru（韩语目标 · 俄语读者），刊期 2026-12-07–2026-12-13，VOL.7
- 校对日期：2026-12-07 UTC（fixB run-2 渲染 03:44 UTC 后）
- 方式：全量重校——B1/B2 逐项核实、round5 全部回归项核实、全部机械门禁独立重跑、150 题重推、P4 卡片目检
- **结论：定稿（FINAL）——零问题**
- 注：brief-proofread.md 不存在（briefs/ 下只有 brief-coordinator.md），本轮按任务书 + round5 报告 + SOP §8 执行。Round5 FINAL 授于 pre-fix 产物，已由本次重渲染作废；本轮从零重验。

## 校对产物（实测 SHA，与 fixB 基线逐字节一致）

| 产物 | 大小 | SHA-256（实测） |
|---|---|---|
| `Lucerna-VOL7-ko-ru.pdf`（印刷版） | 67,581,426 B | `54263483414d527c3c8019165d5aa9080ae5743e46ee43c4d4911a9850ab884c` |
| `Lucerna-VOL7-ko-ru-web.pdf`（网页版） | 3,813,281 B（< 7 MB） | `b9abb5f142d890d845db9ad9ad0a07f11a70434b536d8e651bc3297a61b7bedd` |
| `2026-w50-ko-ru.text.md` | 44,930 B，1,158 行 | `a5f02ef9f51bfd20e2f2f568d28060f3f5b974f63916d19324b98205b88bdf61` |
| core-ko 印刷版（对照） | 68,918,710 B | `de39456d1019b928296e0497d7cc1c24a7eba9be0e90d0cb1e505fcd8b049a16` |

## B1 —— 已修好 ✓

- 句子 "FC서울은 이미 일곱 번째 우승을 확정했어요." 已恢复进 P4 intro（content34.py:132，原位、2pm 同句之后）；源码 / print 文字层 / web 文字层 / .text.md:473 全在位。
- P7 quote（content7.py:123）「FC서울은 이미 일곱 번째 우승을 확정했어요」有逐字原文在位，俄译 "ФК «Сеул» уже обеспечил себе седьмой титул."；.text.md:995 亦在位。
- check_core：gloss fails 0，phrases all verbatim **True**，orphan 0。

## B2 —— 已修好 ✓

- content34.py:138 "ACL — 서울·대전 본선 진출권 확정；…"，:139 "광주 잔류 — 승강 플레이오프 뒤에 정해져요"（均为 1 行，box 无增长）；gloss 行 :141 原样保留（"진출권 = выход в следующий этап · 잔류 = сохранение места · …"）。
- print/web 文字层：진출권/잔류 各 1 命中；"직행"/"강등 팀" 0 命中；"진출권과" 全版源码 0 命中。
- check_core gloss 0；check_gloss 11 项 miss，与 round5 同集已知误报（指示行与屈折形）；无 orphan headword。

## 回归：round5 全部结论继续成立 ✓

- **F1**：content56.py:17 "장원영은 여섯 번째로 사회를 봤어요." 在位，"여섯" 全版 1 命中；Q71 键 6（registry + P8 文字层 "71. 6"）。
- **F2**："12월 18일까지" 5 处全在——:150 正文、:156 P6 日期框、:233 Q90 选项 A（NBSP 防断行）、registry note "до 18 декабря"、Answers 90. A；"12월 18일 이전" 全版 0 命中。
- **Final A**：:136 比分 대전 3-1 울산、강원 1-1 FC서울、전북 2-1 인천；:137 排名 서울 74、대전 59、울산 57、강원 55（50득점）、전북 55（49득점）、인천 52——与 round5 核实值逐字一致。Final B（제주 54、안양 53、포항 45、김천 44、부천 33、광주 29）与 :142–143 段落（대구 2-0 서울 이랜드、승강 PO 12-09/12-12）一致。
- **AAA Day-2**：:27 "2일 차 대상： 가수 TXT · 노래·뮤직 프론티어 CORTIS · 퍼포먼스 NMIXX · 배우 박지훈 · 여배우 김유정 · 남배우 변우석" 7 项全对，与 round5 核实一致。
- **ACL pending 行**：措辞未变——"울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요"（现为 :138 后半句）。Round5 已三方裁定其正确，本轮仅确认措辞逐字未动，不重议。
- **P4 溢出**：`FLOW OVERFLOW [P4-feature] col 2 y=1219` 与 fill 值相同（run-2 日志）；几何门 occlusion 0，卡片目检无重叠、无截断——仍为已知 cosmetic，不修。

## 机械门禁：独立重跑，28 个 RC=0，全部通过

脚本 `run-gates-round6.sh ru`（round5 复刻；中途一次 helper 脚本未拷贝导致 keycheck 误报失败，补拷后从 keycheck 续跑，全程见 `gates-round6-ru.log`），`ALL GATES round6-ru DONE 2026-12-07T04:21:53Z`。

| 门 | 结果 |
|---|---|
| freeze baseline（自源码重建 SVG） | 8/8 与盘上 SVG 逐字节一致 |
| freeze diff（round5 基线 → 本轮） | **仅 P4**：增 광주/잔류/진출권/일곱/번째/서울은/이미/우승을/확정했어요（+ "FC" 拉丁 token）；减 강등/직행/팀；P1/P2/P3/P5/P6/P7/P8 零变化 |
| p8.py extract / compare / self-compare | 150/150；CLEAN，keydiff=[]（两次） |
| keycheck（registry vs P8） | 11 处 [81, 130–139]，与 round5 同集已知 artefact |
| occlusion_audit | 0 flags（自测 planted 类全触发） |
| boxtitle_check | 98 标题、1,463 正文行，0 DEFECT / 0 OBSERVE / 0 marginal |
| spill_sweep | 53 框、479 候选，0 SPILL |
| check_core.py | gloss fails 0；P7 短语 8/8；orphan 0 |
| check_gloss.py | 11 项 miss，与 round5 同集误报 |
| f5_svgcheck | 190/190 选项整行在渲染 SVG 中，split 0 |
| f8_check2 | 51 处源码调用点全在场，0 缺失；答案键形行泄漏 0 |
| p8_fontsize | P8 最小 9.975pt（≥9.75pt 门） |
| sweep（overflow） | 0 flags |
| 文字层（print vs web） | 三模式逐字节一致（default 59,704 B、-layout 110,426 B、-raw 58,708 B） |
| 泄漏扫描 | TO-FILL / TODO / FIXME / VOL.6 / 2026-w49 / W49 全层 0；"채워요"/"인쇄 시점에" 全版 0 |
| product checks / check_p8d | PASS（web < 7 MB；registry 150；P5 65–82、P6 83–100 连续；.text.md 8 页；P8 D 头一次，C<D<E） |

## 150 题重推导

- registry 150 条连续 1–150；页分布 10/18/18/18/18/18/12/38（与 round5 同）。
- registry ↔ .text.md Answers：150/150 解析在位，仅 1 处出入——Q150 开放题（已知 artefact：registry 为 "(открытое задание — образец текста ниже)"，Answers 为范文标注）。Round5 的 7 项"缺失"为其解析脚本行尾 artefact，本轮解析器 150/150 全取到，结论一致。
- registry ↔ P8 原始键比对：147/150 逐字一致；仅 3 处已知提取 artefact——Q137/Q138 在 " — " 处截断（P8 卡片上全文在位）、Q150 开放题。
- 填入牵连：Q47–64（Final A/승강）与 Q65–82（AAA）逐题对原文，键全部正确；Q71（6）、Q90（A）见上。

## 卡片目检

- **P4（本轮重检）**：intro 含恢复句；Final A box 六行完整（比分/순위/GF 平局/ACL 待定/광주 잔류）；왜 gloss 框完整，왜 para 完整（"…동시에 시작해요."），"Пояснение — 결과 = результат" 框无重叠；Q47–64 清晰。Run-1 的重叠缺陷已消失。
- P5/P6/P8：freeze diff 证明自 round5 目检后零变化，round5 结论继续成立。

## 问题清单

**无。零问题。FINAL。**

非缺陷注记：
- P4 `FLOW OVERFLOW` 日志行残留为已知 cosmetic 警告（几何门已绿，不修）。
- 任务书称 ko-ru "仍无 WEEKLY-KIT.md"——实际情况：KIT 文件已存在（33,081 B，2026-12-05 建，373 行），故本轮未新建；但其中尚无 FIX-B 记录（KIT 维护缺口，非本版内容问题，不挡定稿；按任务书本轮不碰 KIT）。

## 工作文件

- scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-ru-round6/`（`run-gates-round6.sh`、`gates-round6-ru.log`、freeze/p8/keycheck/occlusion/boxtitle/spill 输出、print/web 三模式文本、`reg-vs-p8-textmd.txt`）
- 本轮未改任何源码、未 commit、未 push、未跑 `lint --write`、未碰 index.json 与 KIT。
