# 2026-w50-ko-ru 校对报告 round5（post-fill re-proof）

- 版：2026-w50-ko-ru（韩语目标 · 俄语读者），刊期 2026-12-07–2026-12-13，VOL.7
- 校对日期：2026-12-07 UTC（fill pass-2 渲染 02:29 UTC 后）
- 方式：全量校对——round4 的 F1/F2 逐项核实、填入事实新鲜来源再核实、全部机械门禁独立重跑、150 题三方重推、P4/P5/P6/P8 卡片目检
- **结论：定稿（FINAL）——零问题**
- 注：brief-proofread.md 不存在（briefs/ 下只有 brief-coordinator.md），本轮按任务书 + round4 报告 + SOP §8 执行。

## 校对产物（实测 SHA，与 fill 基线逐字节一致）

| 产物 | 大小 | SHA-256（实测） |
|---|---|---|
| `Lucerna-VOL7-ko-ru.pdf`（印刷版） | 67,581,160 B | `4629c416d780dd23…` 全 `4629c416d780dd23394db4e475670497275eafaff6fc1894a4da15583a0569f3` |
| `Lucerna-VOL7-ko-ru-web.pdf`（网页版） | 3,812,999 B（< 7 MB） | `16be85cb9645ac3ecae746bf383d9ed8b53934171f122cdd167821d79a5c457a` |
| `2026-w50-ko-ru.text.md` | 44,864 B，1,158 行 | `ab310dff87d7e180775b004e512eb304e885f86648a36a160ce4ccbab8c4dec2` |
| core-ko 印刷版（对照） | 68,918,442 B | `c8b53628d13cd78e…` 与 fill 基线一致 |

## F1（round4 高）—— 已修好 ✓

- 句子 "장원영은 여섯 번째로 사회를 봤어요." 已恢复进 P5 intro（content56.py:17），源码 / print P5 文字层 / web / .text.md 全在位；"여섯" 全版 1 命中，即该句。Q71 可从纸面推出，键 6 不变（registry n=71 key "6"）。
- Q71 题干时态 봐요→봤어요（:104）**裁定正确**：12-06 主持在印期 12-07 已是过去事，与恢复的正文原句时态一致；键不受影响。另：SeolNotes 新鲜检索亦证实 "hosting AAA for a sixth straight year"。

## F2（round4 中）—— 已修好 ✓（5 处全改）

- 正文 :150 "12월 18일까지 나와요"、P6 日期框 :156 "12월 18일까지 — 수시 최초 합격자 발표"、Q90 选项 A :233 "12월 18일\u00A0까지"（NBSP 为防断行，非间距错误）、registry note "до 18 декабря" 本就正确、Answers 90. 项俄语答注 "до 18 декабря" 正确。键 A 不变。
- "12월 18일 이전" 全版源码 + registry + .text.md 0 命中。P6 卡片目检三处均在位。

## 填入事实：新鲜来源再核实

- **Final A ✓**：대전 3-1 울산、강원 1-1 FC서울、전북 2-1 인천；서울 74、대전 59、울산 57、강원 55（50득점）、전북 55（49득점）、인천 52。StarNews/MT/fourfourtwo/일간스포츠/mksports 五源一致。Final B（제주 54、안양 53、포항 45、김천 44、부천 33、광주 29）亦与 fourfourtwo 一致。
- **AAA Day-2 ✓**：7 대상全对——가수 TXT、노래·뮤직 프론티어 CORTIS（"REDRED"）、퍼포먼스 NMIXX、배우 박지훈、여배우 김유정、남배우 변우석。Soompi/mydramalist/kpopguidebook/hit-channel/seolnotes 五源一致。
- **ACL 行——裁定：fill agent 正确，brief 的预核实说法是错的，不构成问题**。StarNews 原文自相矛盾：同一篇先称 "all determined: 울산 PO、강원 ACL2"，后又写 강원与 전북**两人同取 4위**、同得 ACL2。fourfourtwo 明言 "아시아 무대 진출권의 주인은 아직 모두 가려지지 않았다"、"5위 전북, 코리아컵 결과 기다린다"；일간스포츠列出三情景完整推演：대전夺冠→서울·대전·울산直通、강원 PO、전북 ACL2；강원夺冠→서울·대전·강원直通、울산 PO、전북 ACL2；4위外夺冠→서울·대전·울산直通、강원 PO、전북无缘——"울산 PO + 강원 ACL2"在任一情景下都不成立。纸面句 "울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요" 正确。코리아컵决赛日 2027-06-05 经 일간스포츠核实无误（纸面未印该日期，无错误）。
- **강등/대구 ✓**：대구 2-0 서울 이랜드（12-05，목동），1년 만에 K리그1 복귀；승강 PO 1차전 12-09 수요일 19:00 목동、2차전 12-12 토요일 14:00 광주——OSEN/fourfourtwo/서울경제一致，日期星期经 `date -d` 核实。

## P4 溢出注记——纯 cosmetic，非缺陷

- `FLOW OVERFLOW [P4-feature] need 98` 日志行仍在，但几何实测：왜 gloss box rect x=989 y=1180 h=86.2（止于 1266.2），练习卡片起于 y=1268，净空 1.8px；occlusion 0；P4 卡片目检 gloss 框完整、无重叠、无截断。日志行是 _fit() clamp 的副产品（end y 恒为 bottom+98），与视觉无关，不修。

## 机械门禁：独立重跑，28 个 RC=0，全部通过

脚本 `run-gates-round5.sh ru`（round4 复刻，前缀快照改读 fill pass-2 `svg-prefix-fill-ru`），`ALL GATES round5-ru DONE 2026-12-07T02:49:02Z`。

| 门 | 结果 |
|---|---|
| freeze baseline（自源码重建 SVG） | 8/8 与盘上 SVG 逐字节一致 |
| freeze diff（fill 前 → fill 后） | 仅 P4/P5/P6 变化（填入改动）；P1/P2/P3/P7/P8 零变化 |
| p8.py extract / compare / self-compare | 150/150；CLEAN，keydiff=[]（两次） |
| keycheck（registry vs P8） | 11 处 [81, 130–139]，与 round4 同集已知 artefact |
| occlusion_audit | 0 flags（自测 planted 类全触发） |
| boxtitle_check | 98 标题、1,463 正文行，0 DEFECT / 0 OBSERVE / 0 marginal |
| spill_sweep | 53 框、479 候选，0 SPILL |
| check_core.py | gloss fails 0；P7 短语 8/8；orphan 0 |
| check_gloss.py | 11 项 miss，与 round1–4 同集误报（指示行与屈折形） |
| f5_svgcheck | 190/190 选项整行在渲染 SVG 中，split 0 |
| f8_check2 | 51 处源码调用点全在场，0 缺失；答案键形行泄漏 0 |
| p8_fontsize | P8 最小 9.975pt（≥9.75pt 门） |
| sweep（overflow） | 0 flags |
| 文字层（print vs web） | 三模式逐字节一致（default 59,638 B、-layout 110,282 B、-raw 58,642 B） |
| 泄漏扫描 | TO-FILL / TODO / FIXME / VOL.6 / 2026-w49 / W49 全层 0；"채워요"/"인쇄 시점에" 全版 0 |
| product checks / check_p8d | PASS（web < 7 MB；registry 150；P5 65–82、P6 83–100 连续；.text.md 8 页；P8 D 头一次，C<D<E） |

## 150 题重推导

- registry 150 条连续 1–150；页分布 10/18/18/18/18/18/12/38。
- registry ↔ .text.md Answers：150/150 在位。7 项"缺失"为本轮解析脚本行尾 artefact（各页末项，卡片上肉眼确认在位）；仅 Q150 一处表面出入（开放题，P8 印 "✓"，已知 artefact）。
- registry ↔ P8 原始键比对：147/150 逐字一致；仅 3 处已知提取 artefact——Q137/Q138 在 " — " 处截断（P8 卡片上全文在位："137. 11 декабря — пятница." / "138. Лучшее время для кимчжана в Канныне — 12 декабря."）、Q150 开放题。
- 填入牵连抽查：Q47–64（Final A 日期/比分/승강 일정/대관식）与 Q65–82（AAA 场地/수상자/날짜）逐题对原文，键全部正确；Q71（6）、Q90（A）见上。

## 卡片目检

- P4：Final A box 六行完整（比分/순위/GF 平局/ACL 待定/강등待定）；intro 已改 "최종 순위가 정해졌어요"；왜 gloss 框完整，无重叠；Q47–64 清晰。
- P5：标题 "인기상과 본상이 정해졌어요"；intro 含恢复句；본상 box Day-1 + Day-2 两行完整；Q65–82 清晰，无溢出。
- P6：日期框 + 正文 + Q90 三处 "까지" 在位；表格 50%/40%/10% 与正文一致；Q83–100 清晰。
- P8：答案栏 71. 6 / 90. A / 49. A（4:1）/ 53. 6 / 54. 9 在位；Q113–150 题面与答案栏清晰；H 写作范文 156 字标注在位。
- P1/P2/P3/P7：freeze diff 证明自 round4 目检后零变化，round4 结论继续成立。

## 问题清单

**无。零问题。FINAL。**

非缺陷注记：P4 `FLOW OVERFLOW` 日志行残留为已知 cosmetic 警告（几何门已绿，不修）；ko-ru 仍无 WEEKLY-KIT.md（round3 已记，入仓前另派补建，不挡定稿）。

## 工作文件

- scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-ru-round5/`（`run-gates-round5.sh`、`gates-round5-ru.log`、freeze/p8/keycheck/occlusion/boxtitle/spill 输出、print/web 三模式文本、`reg-vs-p8-textmd.txt`）
- 本轮未改任何源码、未 commit、未 push、未跑 `lint --write`。
