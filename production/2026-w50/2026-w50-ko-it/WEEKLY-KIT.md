# WEEKLY-KIT — 2026-W50 Korean Italian edition (VOL.7)

- slug：`2026-w50-ko-it`（fan-out 版；读者语意大利语）
- 刊期：2026-12-07（周一）至 2026-12-13（周日）；VOL.7
- 8 页（1950×2700，4 栏），150 道练习（A2 51 / B1 72 / B2 27），题型：Completare 48、Scelta multipla 52、Abbinare 16、Testo con buchi 13、Formare frasi 8、Trasformare 4、Vero o falso 4、Tradurre 4、Scrivere 1
- 状态：**已定稿**：round2（2026-12-05 07:11，零问题，胖产物）→ 其后 core-ko fix5 + ko-sync-B + slim #5 重渲染 → **round3（2026-12-05 17:48，零问题）与 round4（2026-12-05 17:53，零问题）两轮独立验证均定稿**（旧注“须 round2 从头全量校对（另派）”已过期）。**fan-out 自查完成（构建与门禁见 §5），未入仓、未发布**——入仓/lint/commit 由协调员做（本任务不跑 insert.py、不 push、不跑 lint --write；不提交任何东西）。**fix1 已落地（2026-12-05 07:00–07:05 UTC 重渲染，门禁全绿，8 卡目检通过；见 FIX1-LOG.md）。**
- 核心版：`production/2026-w50/core-ko/`（round7 定稿，fix5 落地；核心 print 指纹 `de73bbd2…` 68,918,938 B，盘上复核 2026-12-05；依据 `core-ko/proofread-round7.md`，结论定稿 pre-fill、零缺陷。旧值“round4 定稿，fix3 落地”已过期，2026-12-05 订正。本版只改讲解层，韩语正文、事实、数字、答案键 150 题一字未动）
- 源核心指纹（实测，core-ko fix5，2026-12-05 13:02–13:07 UTC 重渲染）：印版 `Lucerna-VOL7.pdf` 68918938 字节，SHA-256 `de73bbd23385499c6902197b4c71ba0c2961de9ecc3d40af1613c9428f5f259d`；网版 `Lucerna-VOL7-web.pdf` 3993121 字节，SHA-256 `3c1dde0d54f5aa345171f7acc373f225c375c6524b1037cdd18a4615868cbf67`；文本导出 `2026-w50-ko-zh-cn.text.md` 39205 字节，SHA-256 `9083b8c0225c6413f1ecb5310361a295fa4146d407b933a01fa5e7e64f7b1b0f`，558 项、1135 行（fix3 时期旧值：印版 68917765 字节 `f201ae4511fefc3ebfe81446977f3a6aa061c0880bc0d3d1f9ab5f2f648f1eb1`；网版 3989834 字节 `bef21ea618747e00e4a273a1e06a287ed154f324e75930a1a6afe7ef4422698f`；文本 37879 字节 `48609dc1caa6c74a4cfa0401f12d118b9673d2503b0f8bd015e265b0e8d6c289`，515 项、1049 行）

## §1 规格与结构

- 每版等级：P1 A2 / P2 A2 / P3 A2→B1 / P4 B1 / P5 B1 / P6 B2 / P7 A2·B1·B2 / P8 混合；编号连续 1–150，答案全部由注册表（REG）生成，P8 钥匙与正文同源
- 讲解层全部意大利语；韩语正文 Noto Serif CJK KR；读者可见内容无内部结构语义（无周次/语言代码/仓库链接/内部栏目名）
- 报头：`Lucerna　KOREAN WEEKLY VOL.7　Korean text　Italian explanations`（刊头韩文行与核心一致）；页脚：`Lucerna　SETTIMANALE COREANO VOL.7　Testo in coreano　Spiegazioni in italiano`；页码行：`Pagina {n} di 8`；译注前缀：`Nota — `
- 图片沿用核心的 6 张公版图，署名不变（见核心 KIT §Images 与 `assets/CREDITS.md`）

## §2 每版内容

（与核心版一致，见核心 KIT §Per-page contents；讲解层译文见本版各页，韩语正文、数字、事实未动。）

| 页 | 栏目 | 等级 | 题数 |
|---|---|---|---|
| P1 | 표지 | A2 | 10 |
| P2 | 생활 | A2 | 18 |
| P3 | 문화 | A2→B1 | 18 |
| P4 | 스포츠 | B1 | 18 |
| P5 | 청년 | B1 | 18 |
| P6 | 깊이 읽기 | B2 | 18 |
| P7 | 말 공부 | A2→B2 | 12 |
| P8 | 시험과 답 | 混合 | 38 |

## §3 成品指纹（实测，瘦身后重渲染 2026-12-05 17:24–17:28 UTC，第 5 次尝试；瘦身前 fix1 版见 FIX1-LOG.md §3）

- 印版 `Lucerna-VOL7-ko-it.pdf`：8905214 字节，SHA-256 `a09ae18c91a5d3c582c93d2b483e1a5530917196c0db69bb4b29825d02cf5388`（与 15:01 sync-b 重渲染逐字节相同；瘦身前 fix1 版 67481036 字节，`405352c0…`）
- 网版 `Lucerna-VOL7-ko-it-web.pdf`：3169733 字节（< 7 MB），SHA-256 `3dd464679718e02c1a17dd883dda8b21f9ee8ff2a90afedb645ab36d27d53fce`（15:01 sync-b 版 3169731 字节，`9e5786a7…`；差 2 B，文字层逐字节相同，见下）
- 文本导出 `2026-w50-ko-it.text.md`：42310 字节，SHA-256 `0e93e481341f4ae097d4c7c3246f869ec8e0b970a87fcdf9f382b1cff3807f15`（与 15:01 sync-b 版逐字节相同；瘦身前 fix1 版 41910 字节，`600df816…`）；558 项、1153 行（含 Answers 附录 150/150，按页分组），标题 `# VOL.7 · Korean text · Italian explanations`
- 文字层：pdftotext 印版 52713 字节，网版 52713 字节，逐字节一致（print==web；另 -layout 103073 / 103073、-raw 51683 / 51683，三模式全一致；三模式 md5 与 15:45 刷新的新基线一致：default `2eac6d35…`、layout `94c05ae8…`、raw `1739d683…`）
- P8 答案最小字号：min=9.975pt（门槛 9.75pt；P8 全 775 spans 最小 9.975pt）
- 瘦身后重渲染门禁（2026-12-05 17:28–17:31 UTC 全绿，见 `scratch-ko-it-slim/gates-slim.json`）：freeze baseline 8/8；p8 extract 150/150、p8 compare CLEAN（keydiff=[137,138,139]，与 fix1/round2 相同，既有项）；occlusion 0 flags；boxtitle 0 DEFECT（95 titles，1110 body lines）；spill 0 SPILL（53 boxes，390 candidates，390 OBSERVE）；check_core rc=0（gloss fails 0、P7 短语 8/8 原文、orphan 0）；check_gloss rc=0（gloss fails 11，与 fix1 相同，既有项）；print/web PyMuPDF 逐页 8/8 相同（83144 字节）；SVG 8/8 与瘦身前逐字节相同；cards p1–p3 与 10:31 前卡逐字节相同（渲染差 0）；插仓 commit 预估 3,692,810 B ≤ 5,000,000 B。SVG 指纹见 `scratch-ko-it-slim/svg-after.sha`。

## §4 构建与复现

- 构建代码：`production/2026-w50/2026-w50-ko-it/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python check_core.py` / `python check_gloss.py`
  - 网版 PDF 只能用 `tools/webpdf.py svg Lucerna-VOL7-ko-it-web.pdf`
  - `.text.md` 用本版 `textmd.py` 从源码导出，绝不从 PDF 提取；Answers 附录用 `hidden_files/w50/scratch-ko-fanout-B2/append_answers_b2.py`（registry 150 项）
  - 渲染锁：共享 `render.lock.d`（token `ko-fanout-B2-it-2026-12-05T01:06:58Z`，01:07:03Z 取锁，可用内存 2608MB，01:12:30Z 读回验证后释放）；渲染前查内存 ≥500 MB（brief 规则）
- 渲染日志：TOTAL 150；by level {'A2': 51, 'B1': 72, 'B2': 27}；by page {1: 10, 2: 18, 3: 18, 4: 18, 5: 18, 6: 18, 7: 12, 8: 38}；by type {'Completare': 48, 'Scelta multipla': 52, 'Abbinare': 16, 'Trasformare': 4, 'Formare frasi': 8, 'Vero o falso': 4, 'Testo con buchi': 13, 'Tradurre': 4, 'Scrivere': 1}；model chars: 156；0 OVERFLOW。Flow 末端：P1 headline 1706/1828、quiz 2491/2540；P2 ex 2309/2580；P3 ex 2113/2580；P4 ex 2053/2580；P5 ex 2284/2580；P6 feature 1062/1180、ex 2224/2580；P7 a2 1181、b1 1187、b2 1214、teaser 2544.7；P8 ex 531/1252、keys 2442/2540、photo 864.82
- **fix3 同步（2026-12-02 21:36 内容改动 → 21:40–21:42 全量重建，`run-it-3.log`）**：讲解层答案简析缩短 28 处（`fix_b2.py`，见 `scratch-ko-fanout-B2/fix-it.log`；例 Q11/Q114 kimjang 各城日期简析、Q128/Q64 升降级附加赛注、Q97 概率注），韩语正文、题干、答案键未动；重建后 freeze baseline 8/8（源码重跑与出厂 SVG 逐字节一致）。
- **fix1（2026-12-05 07:00–07:05 UTC 全量重建，见 FIX1-LOG.md）**：只改 round1 R1-1 一处——`content56.py:236` Q92 注 `Dal 2027: storia coreana = livello 3+ storia coreana` → `Dal 2027: storia coreana = HanNeungGeom livello 3+`（题键 A 不变）；`dump_reg.py` 同步刷新 registry.json Q92 note；`run.py` → `render.py` → `webpdf.py` → `textmd.py` → `append_answers_b2.py` 全 rc=0，TOTAL 150，0 溢出警告；仅 p8 SVG 变化，其余 7 张逐字节不变。渲染锁 token `ko-it-fix1-2026-12-05T07:00:49Z`（07:00:54Z 取锁，07:05:25Z 验 token 后释放；单锁 `hidden_files/w50/render.lock.d`），渲染前内存 available 1579MB。

## §5 门禁（构建方全校，最终 SVG 与最终渲染成品）

- PASS — freeze baseline：8/8 SVGs byte-identical（首轮 2026-12-02 21:42，`gates-it-1st.log`；接续独立重跑 2026-12-05 01:34–01:41，`gates-it.log`，10 步全 rc=0）
- PASS — freeze diff：CJK 净增 12（P7 월/일 ×1：诊所注引用定稿例句「12월 11일」；P8 净增 10：讲解层词表引用的韩语原词，如 정시/수시/청어 等——均为讲解层内引用韩语原文，非新增韩语正文，与 ko-en 先例 +6 同类，裁定接受；Latin +429 为整层意大利语讲解，按构造预期）
- PASS — p8 extract 150/150；compare CLEAN（missing=[] extra=0 keydiff=[137, 138, 139]，翻译题豁免，W49 ko-en 先例）
- PASS — occlusion 0 flags（selftest OK，6 类全触发，干净对照静默）
- PASS — boxtitle 0 DEFECT（95 titles，1110 body lines，0 OBSERVE，0 marginal；fix1 后 1063 body lines）
- PASS — spill 0 SPILL（53 boxes，390 candidates，0 SPILL，390 OBSERVE；fix1 后 399 candidates，399 OBSERVE）
- PASS — sweep（右缘）0 flags
- PASS — check_core rc=0（gloss 0 失败；P7 短语 8/8 原文；orphan 0；日期全验）
- PASS — check_gloss 11 fails，全部为 ko-en KIT §5 已裁定假阳性同集：同一 3 个韩语串（'다음 주'、'방청 신청'、'사회를 보다'）仅因意大利语译注后缀不同而在集合比对中显为“新增”；属 instruction-line / 词典形-屈折形 / 换行切分类假阳性
- PASS — print PDF 存在（8905214 B；fix1 版 67481029 B）；web PDF 存在 <7MB（3169733 B；fix1 版 3710008 B）；web 文字层非空（52713 B；fix1 版 52494 B）；print/web 文本逐字节一致（三模式，见 §3）
- PASS — P8 min font 9.975pt ≥ 9.75pt
- PASS — text.md 导出 rc=0；558 项 + Answers 附录 150/150（`append_answers_b2.py`，registry 150 项 fresh；补后 1153 行；fix1 版 546 项、1129 行）；标题 `# VOL.7 · Korean text · Italian explanations`
- PASS — 目检 8/8（slim #5 卡片 2026-12-05 17:27，round4 独立目检见 proofread-round4.md §7；fix1 时最终渲染 01:07–01:12 UTC 的 cards/ 亦 8/8 通过）：逐页读完，无溢出、重叠、压页脚、豆腐块
  - P1：刊头、头条、Venerdì in cifre 框、Esercizi subito、图书馆照片+图注、In breve、Quiz lampo——干净
  - P2：Aperture sci 框 / Giorni del kimjang 框、Calendario della stagione del kimchi 四城卡、练习——干净
  - P3：Calendario culturale 框、灯节照片、练习——干净
  - P4：Il calendario del calcio di dicembre 四格表、K 리그 달력 框、20 世纪初美国足球队照片、练习——干净
  - P5：Giovani in numeri 框、AAA/回归、练习——干净
  - P6：Dicembre e gennaio 概率表、练习——干净
  - P7：Q102 三选项完整三行；诊所注「을/은」正确；金句 8 条原文；读者园地 + 下期预告——干净
  - P8：答案 1–150 齐全，末行远在页脚之上；范文 + 滑雪照片——干净
- **slim #5 + round4 门禁全校（slim 门禁 2026-12-05 17:28–17:31 UTC，见 `scratch-ko-it-slim/gates-slim.json`；round4 独立重跑 17:34–18:3x UTC，见 `scratch-it-pt-ko-it-round3-1/gates-slim.json`；最终 SVG 与最终渲染成品）**：freeze baseline 8/8；freeze diff CJK +12 / Latin +429（与 fix1/round2 同值）；p8 extract 150/150、compare CLEAN（keydiff=[137, 138, 139]）；occlusion 0 flags；boxtitle 0 DEFECT（95 titles，1110 lines；fix1 后 1063 lines）；spill 0 SPILL（53 boxes，390 candidates；fix1 后 399 candidates）；check_core rc=0（gloss 0、P7 短语 8/8、orphan 0）；check_gloss 11 fails（已裁定假阳性同集，无新 fails）；print/web 文字层三模式逐字节一致（default 52713 / -layout 103073 / -raw 51683；fix1 后 raw 52492 / -layout 102731 / -raw 51450）；P8 min font 9.975pt；.text.md Answers 150/150；泄漏扫描 0；8 卡目检通过（round4 §7；fix1 时 P8 答案区 92. A 新注卡片上肉眼可读）。

- P8 翻译题（Q137–139）：键为中文范文答案，本版改为意大利语范文译文（translation-exempt，`p8.py compare` keydiff ⊆ {137, 138, 139}）；Q140 键为韩语句子（不变）
- 构建记录：本版构建码 2026-12-02 齐；fix3 简析缩短后 21:40–21:42 全量重建（run-it-3.log TOTAL 150、0 溢出）；渲染 01:07–01:12 UTC。门禁日志在 `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-fanout-B2/`（`gates-it-1st.log` 首轮、`gates-it.log` 接续独立重跑、`render-it.log`、`webpdf-it.log`、`textmd-it.log`、`append-it.log`、`p8fontsize-it.log`、`lock-wait-it.log`）。

## §6 顺延与说明（沿用核心 KIT TO-FILL，不编造）

- 读者来信：截稿前未收到真实来信与 8 版优秀作文，P7 刊编辑部示例信 + 顺延披露（Nota — 说明），承诺顺延至 VOL.8
- 高考答案 12-01 17:00 确定、K 联赛决赛 12-05–06 赛果：见核心 KIT TO-FILL，印版按交稿日如实写为预定（예정），不写赛果

## core fix6 + evening-fill 同步 (2026-12-06/07, sync agent; 渲染 2026-12-07 02:47–03:02 UTC, 门禁 03:14:42Z)

- 依据：core-ko print `c8b53628d13cd78e` (68,918,442 B), web `0ef3f23088b6c821`, text `533ab23c354fcdbc`。同步内容与核心逐字一致：fix6 时态修正（E1–E5：발매됐어요/나왔어요/개봉했어요；Q67/Q73/Q81 stems，键不变，Q81 键文本本身改）、P5 标题「인기상과 본상이 정해졌어요」、AAA 본상 box（Day-1 대상 + Day-2 대상：TXT/CORTIS/NMIXX/박지훈/김유정/변우석；fix6b 压缩 + trims：去 Disney+ 句、EXO/HUI 短语）、Final A 填数（대전 3-1 울산，강원 1-1 FC서울，전북 2-1 인천；서울 74，대전 59，울산 57，강원 55 (50 GF)，전북 55 (49 GF)，인천 52）、ACL pending 行（서울·대전 본선 직행 확정；울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요；pass-2 trim 去日期）、강등 pending 行、F1 恢复句「장원영은 여섯 번째로 사회를 봤어요」+ Q71 봤어요、F2「12월 18일까지」（正文/日期 box/Q90 选项 A；Q90 注：entro il 18 dicembre）。
- 先前修正存活（渲染后 grep 核实）：fix5 同步（Final B、Q55/Q64/Q118 键与注）全在；textmd.py D-标题修补未动；content12/7/8 未动。
- 产物：印版 `Lucerna-VOL7-ko-it.pdf` 8904964 字节，SHA-256 `d2a361e3fb4de1a97a944e8852c472c42e568c1a07716f49fc8dacc1806c1cb3`；网版 `Lucerna-VOL7-ko-it-web.pdf` 3171586 字节（< 7 MB），SHA-256 `237886c2663f9ddcf7e3fac866c53f9204ca3c5befafd2df5f1cab3935e34dd196ad7cfb30aeae3fe75cc`；文本导出 `2026-w50-ko-it.text.md` 42553 字节 / 1158 行 / 560 项 + Answers 附录 150/150，SHA-256 `6d80eeff9fc5d5bbe2dd2f028f2ca08a724376e19af89fda9a48ba36a853ba0c`。文字层 pdftotext 印版==网版三模式逐字节一致（default/-layout/-raw：52942/104199/51921）。
- 门禁（`hidden_files/w50/scratch-ko-sync-dec06/run-gates-sync.sh it`，gates-it.log，全绿 RC=0）：freeze diff 仅 P3/P4/P5/P6/P8 变化 {P3(2,6) P4(51,27) P5(45,33) P6(3,5) P8(2,2)}（P1/P2/P7 零）；p8 compare CLEAN，keydiff=[81]（预期 Q81 键改）；keycheck mismatches [81, 82, 134, 135, 138, 139, 150]（均为注截断/换行/开放题等既有 artefact 类，韩文键文本本身一致；Q81 亦仅注截断）；occlusion 0；boxtitle defects 0（102 titles）；spill 0；check_core 0 miss；check_gloss 11 miss（既有假阳性集）；F5 SVG 8/8 OK；F8 缺失 0；P8 min font 9.975pt；sweep 0；leakage 0；P8-D 核查通过。
- 说明：run.py 各版均有 1 条 `FLOW OVERFLOW [P4-feature] y=1181 need 98`（与核心 fill pass-2 相同：末列 gloss box 被 clamp 在 y=1180，end y 恒为 1278；occlusion 0 为准，无重叠、无截断）。印版大小因既有 assets 而异（ko-de/es 全分辨率原图约 67.5 MB；ko-en/fr/it/nl/pt 瘦身后约 8.9 MB；ko-ja 14.4 MB）——渲染忠实嵌入既有 assets，本轮未动 assets。未 commit、未 push、未跑 lint --write；定稿与否由独立重校裁决。

## FIX-B (B1/B2) 同步 (2026-12-06/07, sync-B agent; 渲染 2026-12-07 04:43:56 UTC, 门禁 05:09:05Z)

- 依据：core-ko FIX-B print `de39456d1019b928` (68,918,710 B), web `8b81430867502656`, text `81ffe41d0213b0b2`。同步内容与核心逐字一致（content34.py 仅 3 处）：B1 P4 intro 恢复句「FC서울은 이미 일곱 번째 우승을 확정했어요.」（P7 引文 content7.py:123 的唯一原文来源，本版引文本就存在）；B2a :138 ACL tuple「본선 직행 확정」→「본선 진출권 확정」；B2b :139 강등 tuple（最终 1 行式）「강등 팀 — 승강 플레이오프 뒤에 정해져요」→「광주 잔류 — 승강 플레이오프 뒤에 정해져요」（2 行式未用——fix run 1 已证其 +27px 压坏 ru P4）。其余源码未动。
- 产物：印版 `Lucerna-VOL7-ko-it.pdf` 8905244 字节，SHA-256 `4c204732ea1722e0ffd5aad3d40d8559455378b70cdc75540def4046d959a8c7`；网版 `Lucerna-VOL7-ko-it-web.pdf` 3171861 字节（< 7 MB），SHA-256 `5a78d55b2e3c7f2fef607b63b3a428ffd5b41227723720a2a24f86814620f09b`；文本导出 `2026-w50-ko-it.text.md` 42619 字节 / 1158 行 / 560 项 + Answers 附录 150/150，SHA-256 `cbe0659bf27907e193f995e3ab6e113bfd0dc13d8f42f3d35f21ee474ae5130c`。文字层 pdftotext 印版==网版三模式逐字节一致（default/-layout/-raw：53008/104356/51987）。
- 门禁（`hidden_files/w50/scratch-ko-syncB-dec06/run-gates-syncB.sh it`，gates-it.log，全绿 RC=0）：freeze baseline prefix deleted by another agent before gates (see SYNC-LOG) — substitute P4-only SVG text check PASS (9/9): B1/B2a/B2b new strings on P4 only, old strings absent everywhere, P7 quote count 1; prefix p8 compare skipped, self-compare CLEAN keydiff=[]；keycheck mismatches 7 [81, 82, 134, 135, 138, 139, 150]（与 8-sync 集完全一致，均为注截断/换行/开放题等既有 artefact 类，韩文键文本本身一致）；occlusion 0；boxtitle defects 0（102 titles）；spill 0；check_core gloss 0 失败、phrases verbatim True、orphan 0；check_gloss 11 miss（8-sync 既有名义值）；F5 SVG 8/8 OK；F8 缺失 0；P8 min font 9.975pt；sweep 0；leakage 0；P8-D 核查通过。
- 说明：run.py 有 1 条 `FLOW OVERFLOW [P4-feature] y=1181 need 98`（与核心 FIX-B run 2 相同：末列 gloss box 被 clamp 在 y=1180；occlusion 0 为准，无重叠、无截断）。本次重渲染使 8-sync 产物上所授 FINAL（如有）失效，须独立重校。未 commit、未 push、未跑 lint --write；定稿与否由独立重校裁决。
