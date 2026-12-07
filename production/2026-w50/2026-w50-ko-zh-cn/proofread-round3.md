# proofread-round3 — 2026-w50-ko-zh-cn（韩语 × 简体中文）

- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对日期：2026-12-06/07（UTC），post-fill re-proof
- **结论：FINAL（定稿）—— 零 blocking issue。**
- 注：briefs/ 下无 brief-proofread.md（仅 brief-coordinator.md），本轮按任务书 + round2 + FILL-LOG 执行。

## 校对对象（SHAs 已重测，与 fill 基线一致）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| `Lucerna-VOL7-ko-zh-cn.pdf`（print） | 68,918,442 B | `c8b53628d13cd78e2180831d7ba261cf1865fa1ba421958df09214a93a2368ab` |
| `Lucerna-VOL7-ko-zh-cn-web.pdf`（web） | 3,994,518 B | `fe47989f7e548a6a7462469427f29644f790e6468975888a5f0011ec7f30ad16` |
| `2026-w50-ko-zh-cn.text.md` | 41,697 B，1,158 行 | `91218c2d4e24a48ac359c351b832404b6d49a51e1eefbd3d4720a640f8b9b3bf` |

**Core-copy identity 确认为正确，非缺陷**：print SHA 与 core-ko print（`c8b53628…`，现场重测）逐字节一致；8/8 SVG 与 core 逐字节一致；p7 Han 字符 231 = core 231。core-ko 本就带简体中文 gloss，zh-cn 差异仅在 Answers 附录。

## 逐项核实

**1. F1（Q71）✓**：P5 intro “장원영은 여섯 번째로 사회를 봤어요.”已恢复（content56.py:17）。Q71 stem 时态 봐요→봤어요**裁定正确**：12 月 6 日典礼相对 12 月 7–13 日刊期已是过去，与源句过去时一致；键仍为 6（registry、P8 答案栏 71. 6、Answers 三方一致）。

**2. F2（12월 18일까지）✓ 5/5 处**：正文 :150、P6 日期框 :156、Q90 选项 A :233、registry Q90 note（“随招首次合格者发表截至12月18日”）、p8 渲染注（:232，SVG 内 y=1722.76，13.3pt）全部到位；“12월 18일 이전”全版 0 残留；键 A 不变（Answers 90. A）。

**3. K League Final A ✓（fresh 重验）**：대전 3-1 울산、강원 1-1 FC서울、전북 2-1 인천；서울 74、대전 59、울산 57、강원 55（50득점）、전북 55（49득점）、인천 52——MT/StarNews/fourfourtwo/SPOTV/일간스포츠五源一致。

**4. AAA Day 2 ✓（fresh 重验）**：7 대상——TXT（歌手）、CORTIS ×2（歌曲·音乐先锋）、NMIXX（表演）、박지훈（演员）、김유정（女演员）、변우석（男演员）——Soompi/mydramalist/allkpop/kpopguidebook 四源一致。

**5. ACL 行（TOP PRIORITY）✓ 印刷的“pending”正确，brief 的预验证说法是错的**：2027-28 赛季韩国共 5 张 AFC 票（ACLE 直通 3 + PO 1 + ACL2 1）。SPOTV、일간스포츠、fourfourtwo 三家当日独立报道机制一致：联赛 1·2 名 + 杯赛冠军（联赛前四才占直通名额）→ ACLE 直通；基准 3 位 울산 ACLE PO、4 位 강원 ACL2；대전 夺冠则 울산 直通、강원 PO、전북 ACL2；강원 夺冠则 강원 直通、울산 PO、전북 ACL2；前四外球队夺冠则 서울·대전·울산 直通、강원 PO、전북无缘。因此 울산·강원 两队去向均未定。StarNews/MT 的“全部确定、강원 ACL2 已定”忽略了顺延规则，且其 AI 英译版自相矛盾（称 강원 与 전북 同取第 4 名、同获 ACL2 名额）。韩国杯决赛 2027-06-05 已确认（Wikipedia 2026-27 Korea Cup；SPOTV“내년 6월 5일”；跨年赛制，8 强 2027-05-19；Final A 球队仅 대전·강원 幸存于 8 强，16 强结果核实）。**不构成 blocking issue。**

**6. P4 overflow ✓ 化妆性而已**：왜 gloss 框 rect y=1180 h=86.225（止于 1266.2），练习卡片始于 y=1268，净空 1.8px；P4 卡片目检无重叠、无截断；occlusion 0。

**7. 全量重校 ✓**：freeze baseline 8/8；freeze diff 仅 P4/P5/P6/P8 变（P1/P2/P3/P7 零）；p8 compare keydiff=[]；keycheck 仅 1 处 [134] 已知 nominal（答注折行）；occlusion 0；boxtitle 0/95；spill 0/53；check_core 1 miss“진출권”为误报（词内出现 + gloss 在场）；check_gloss 16 项均为已知误报；F5 选项 190/190 split 0；F8 PASS；P8 最小字号 9.975pt；print/web 文字层三模式逐字节一致（50377/93827/49266）；leakage 0；registry 150 题连续，P5 65–82、P6 83–100。

**round2 遗留 ✓**：F3 占位句已清（“채워요/인쇄 시점에”0 残留）；F4 时态已在盘上修好（12 月 1–5 日专辑/电影均为过去时 발매됐어요/나왔어요/개봉했어요，Q81 范文句同步为过去时；无残留的过去日期现在时）。P4/P5/P6 卡片逐张目检干净；Q47–Q64、Q65–Q82 逐题重推与填入事实一致。

## 观察（不计缺陷）

- O1：FILL-LOG §1 引用的 ACL 行含“（2027년 6월 5일）”，实际印品行无该日期；行文本身正确，仅缺日期细节。
- O2：Q90 选项 A 渲染为“12월 18일 까지”（带空格），正文/日期框为“까지”连写；含义无歧义。

## 附：scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-zh-cn-round3/`（`gates-zh-cn.log`、freeze/p8/keycheck/occlusion/boxtitle/spill 输出、`run-gates-round3.sh`）
