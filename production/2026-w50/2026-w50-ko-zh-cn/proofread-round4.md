# proofread-round4 — 2026-w50-ko-zh-cn（韩语 × 简体中文）

- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对日期：2026-12-07（UTC），post-FIX-B re-proof（round3 FINAL 因重渲作废，本轮从头重校）
- **结论：FINAL（定稿）—— 零 blocking issue。**
- 注：briefs/ 下无 brief-proofread.md（仅 brief-coordinator.md），本轮按任务书 + round3 + FIXB-LOG + SOP §8 执行。

## 校对对象（SHAs 已重测，与 FIX-B 基线逐字节一致）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| `Lucerna-VOL7-ko-zh-cn.pdf`（print） | 68,918,710 B | `de39456d1019b928296e0497d7cc1c24a7eba9be0e90d0cb1e505fcd8b049a16` |
| `Lucerna-VOL7-ko-zh-cn-web.pdf`（web） | 3,994,789 B | `a1b91cd933c2b8fa95cfc125160fe3e00d250b608f17cc6dd7aaccaa87b160c8` |
| `2026-w50-ko-zh-cn.text.md` | 41,763 B，1,158 行 | `1f898e595ad464d5f8d5d6070e944a06122abd5384ac5d61f969da67ef46c5c6` |

**Core-copy identity 确认为正确，非缺陷**：print SHA = core-ko print SHA（现场重测 `de39456d…`）；8/8 SVG 与 core 逐字节一致（`diff -rq` 0 差异）；p7 Han 字符 231 = core 231；译注 gloss 见于 P1–P6 SVG。

## B1/B2 修复核实

**1. B1 ✓**：P4 intro 恢复句 "FC서울은 이미 일곱 번째 우승을 확정했어요."（content34.py:132，.text.md :473）；P7 quote 恢复 verbatim 源（content7.py:123，.text.md :995）；check_core "phrases all verbatim" **True**（8 句全过，含 p4 恢复句）。

**2. B2 ✓**：:138 "서울·대전 본선 진출권 확정"、:139 "광주 잔류 — 승강 플레이오프 뒤에 정해져요"（.text.md :485/:487 同文）；check_core gloss fails **0**；check_gloss 15 项，均为 round3 已知的 nominal 误报；orphan issues **0**；"진출권과" 0 残留。

## 回归核实（round3 已验项）

**3. F1（Q71）✓**：P5 intro "장원영은 여섯 번째로 사회를 봤어요."（content56.py:17）；registry Q71 key **6**；P8 compare keydiff=[]。

**4. F2（12월 18일까지）✓ 5/5 处**：正文 :751、P6 日期框 :763、Q90 选项 A :843、registry Q90 note、p8 渲染注——全部到位；"12월 18일 이전" 全版 0 残留；键 A 不变（registry Q90 key A）。

**5. K League Final A ✓**：P4 box 逐字核对——대전 3-1 울산、강원 1-1 FC서울、전북 2-1 인천；서울 74、대전 59、울산 57、강원 55（50득점）、전북 55（49득점）、인천 52；与 round3 五源核实一致。

**6. AAA Day 2 ✓**：7 대상全数在 P5（TXT 歌手、CORTIS ×2 歌曲·音乐先锋、NMIXX 表演、박지훈 演员、김유정 女演员、변우석 男演员）；FIX-B freeze diff 证实 P5 与 round3 已验产品逐字节相同（本次重渲只动了 P4），round3 四源核实继续有效。

**7. ACL 行 ✓ 措辞未变（除 B2 本身）**：:485 "울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요" 与 round3 一字不差；唯一改动是 B2 的 "본선 직행"→"본선 진출권"（同义，SPOTV/fourfourtwo 已验）。round3 三轮裁定（pending 正确）继续有效，不重议。

**8. P4 overflow ✓ 化妆性而已**：FLOW OVERFLOW y=1181，与 fill 值相同；P4 卡片全幅目检——intro 恢复句、ACL/광주两行 box、两处译注框、왜 段完整、12월 일정 strip、Q47–64 均无重叠、无截断；occlusion 0。

## 全量重校（gates 全绿，EXIT=0）

freeze baseline **8/8**；freeze diff vs fill：仅 P4/P5/P6/P8 变（P1/P2/P3/P7 零，与 round3 模式一致）；p8 compare **CLEAN**，keydiff=[]（vs fill 前缀与自比对双清）；keycheck 仅 1 处 [134] 已知 nominal；occlusion **0**；boxtitle **0/95**；spill **0/53**；check_core gloss **0** / phrases True / orphan 0；check_gloss 15（nominal）；F5 选项 190/190 split 0；F8 缺失 0；P8 最小字号 9.975pt；sweep 0；print/web 文字层三模式逐字节一致（50443/93971/49332）；leakage 0；registry 150 题连续，P5 65–82、P6 83–100；check_p8d PASS；.text.md 8 页。

## 观察（不计缺陷，沿用 round3）

- O1：ACL 行无"（2027년 6월 5일）"日期细节；行文本身正确。
- O2：Q90 选项 A 渲染为"12월 18일 까지"（带空格），正文/日期框为"까지"连写；含义无歧义。

## 附：scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-zh-cn-round4/`（`gates-zh-cn.log`、freeze/p8/keycheck/occlusion/boxtitle/spill 输出、`run-gates-round4.sh`）
