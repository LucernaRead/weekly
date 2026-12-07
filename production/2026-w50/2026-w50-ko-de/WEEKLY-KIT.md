# WEEKLY-KIT — 2026-W50 Korean German edition (VOL.7)

- slug：`2026-w50-ko-de`（fan-out 版；读者语德语）
- 刊期：2026-12-07（周一）至 2026-12-13（周日）；VOL.7
- 8 页（1950×2700，4 栏），150 道练习（A2 51 / B1 72 / B2 27），题型：Satz ergänzen 48、Auswahl 52、Paare zuordnen 16、Lückentext 13、Sätze bilden 8、Umformen 4、Richtig oder falsch 4、Übersetzen 4、Schreiben 1
- 状态：**fan-out 自查完成（构建与门禁见 §5），未入仓、未发布**——入仓/lint/commit 由协调员做（本任务不跑 insert.py、不 push、不跑 lint --write；不提交任何东西）。**已定稿（proofread-round3.md，2026-12-05，结论：定稿——round2 唯一缺陷 R2-1 已清零，fix5 的 13 处改动全部在位，round1 的 M1 阻断问题已正确落地，机械门禁全绿，8 卡目检干净，零问题轮）。**（原句：建完 ≠ 定稿——各版 round1 独立校对另派。）
- 核心版：`production/2026-w50/core-ko/`（round4 定稿，零问题；本版只改讲解层，韩语正文、事实、数字、答案键 150 题一字未动）
- 本 KIT 新建于 2026-12-05 fix5 同步（此前本版无 KIT；fan-out 构建日志见 `hidden_files/w50/scratch-ko-fanout-A/` 的 `*-de-*.log`，本 KIT §5 只记录 fix5 同步门禁实测，不补写未经核实的初建门禁数字）

## §1 规格与结构

- 每版等级：P1 A2 / P2 A2 / P3 A2→B1 / P4 B1 / P5 B1 / P6 B2 / P7 A2·B1·B2 / P8 混合；编号连续 1–150，答案全部由注册表（REG）生成，P8 钥匙与正文同源
- 讲解层全部德语；韩语正文 Noto Serif CJK KR；读者可见内容无内部结构语义（无周次/语言代码/仓库链接/内部栏目名）
- 字体路由：`_D5_READER = "latin"`（讲解层 Newsreader，韩语正文 Noto Serif CJK KR）
- 报头：`Lucerna　KOREANISCHE WOCHENZEITUNG VOL.7　Koreanischer Text　Erklärungen auf Deutsch`；页码行：`Seite {n} von {total}`；译注前缀：`Anmerkung — `（以源码为准）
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

## §3 成品指纹（实测，2026-12-05 fix5 同步渲染后）

- 印版 `Lucerna-VOL7-ko-de.pdf`：67494860 字节，SHA-256 `d462cbd8d87ac6b0110e53820a0e3742bb0f6c44541cc6347bba88486865bbda`
- 网版 `Lucerna-VOL7-ko-de-web.pdf`：3721372 字节（< 7 MB），SHA-256 `00d68f222a52a038d107884e50e43d6edfd1849facc2fff789af2ede9a4479da`
- 文本导出 `2026-w50-ko-de.text.md`：42203 字节，SHA-256 `4539ebc90dd2ec3add0b06988994ed06acaca6f7e7adf25fcc0fb7c84c590561`；558 项、1153 行（含 Answers 附录 150/150，按页分组），标题 `Lucerna Koreanische Wochenzeitung VOL.7 — Freitag, 11. Dezember, und das Winterfest`（2026-12-05 textmd 导出修补后重导出，见 §7；印版/网版指纹未变）
- 文字层：pdftotext 印版 51924 字节，网版 51924 字节，逐字节一致（print==web；另 -layout 103788 / 103788、-raw 50919 / 50919，三模式全一致）
- P8 答案最小字号：min=9.975pt（门槛 9.75pt；P8 全 spans 最小 9.975pt，答案区 321 spans 最小 9.975pt、中位 9.975pt）

## §4 构建与复现

- 构建代码：`production/2026-w50/2026-w50-ko-de/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python check_core.py` / `python check_gloss.py`
  - 网版 PDF 只能用 `tools/webpdf.py svg Lucerna-VOL7-ko-de-web.pdf`
  - `.text.md` 用本版 `textmd.py` 从源码导出，绝不从 PDF 提取
  - 渲染锁：共享 `render.lock.d`（渲染前查内存 ≥500 MB，brief 规则）
- 渲染日志：TOTAL 150；by level {'A2': 51, 'B1': 72, 'B2': 27}；by page {1: 10, 2: 18, 3: 18, 4: 18, 5: 18, 6: 18, 7: 12, 8: 38}；by type {'Satz ergänzen': 48, 'Auswahl': 52, 'Paare zuordnen': 16, 'Umformen': 4, 'Sätze bilden': 8, 'Richtig oder falsch': 4, 'Lückentext': 13, 'Übersetzen': 4, 'Schreiben': 1}；0 OVERFLOW
- **fix5 同步渲染（2026-12-05 13:44–13:49 UTC，`hidden_files/w50/scratch-ko-sync-A/wait-and-render-all.sh`，锁 `ko-sync-A-fix5-de-20261205T1344Z`，13:44:15Z 取锁，1×5s 轮询，内存 1620MB，13:48:32Z 释放）**：run.py / dump_reg.py / render.py / webpdf.py / textmd.py / append_answers.py 全部 rc=0；TOTAL 150，0 OVERFLOW。13 处源码改动（M1 13→12、M2 Final B、错字）+ 门禁全绿（见 SYNC-LOG.md §五）；产物 SHA 见 §3。Q55/Q64/Q118 逐题复核：键 12 / a / B，注均为 12 日。

## §5 门禁（fix5 同步重测，2026-12-05 14:08–14:13 UTC；日志 `hidden_files/w50/scratch-ko-sync-A/gates-de.log`）

- PASS — freeze baseline：8/8 SVGs byte-identical。freeze diff：P1 +2/−1（13→12）、P2 +1/−1（지남→지난）、P3 0、P4 +91/−20（Final B 填数 + 段落重写）、P5 0、P6 +1/−1（13→12）、P7 0、P8 +4/−4（Q55/Q118）；Latin 新增 7 均为 fix5 内容，裁定接受
- PASS — p8 extract 150/150；前后比对 CLEAN（missing=[]，keydiff=[55]，即 Q55 键 13→12）+ 自比对 CLEAN
- PASS — keycheck（三方：注册表 vs P8 印刷行）：3 mismatches [81, 138, 150]，全部是长注释在 P8 解析时被截断的 artifact（键完全一致，无一涉及 55/64/118）
- PASS — occlusion audit：selftest OK（六类全触发），0 flags
- PASS — boxtitle：95 titles，1,117 body lines，0 DEFECT，0 OBSERVE
- PASS — spill sweep：53 boxes，390 candidates，0 SPILL
- PASS — check_core rc=0（gloss 0 失败）；check_gloss 11 fails，全部为核心 fix4 已裁定假阳性同类（讲解层译注后缀差异 / 指示语串），与 fix5 改动无关
- PASS — f5_svgcheck：1,250 visual lines，190 个选项 0 split；f8_check2：51 call-site strings，0 missing，答案键形行 0 条
- PASS — P8 min font 9.975pt ≥ 9.75pt（答案区 321 spans）
- PASS — overflow sweep：0 flags
- PASS — 四层核验 `verify_products.py`（源码 / SVG / 印版+网版文字层 / `.text.md`）：新串全层 present、旧串全层 0、合法 김장 13일全层保留、不改占位全层保留、SVG p5 65–82 / p6 83–100（无 1–18/19–36 残留）
- PASS — 文字层三模式印版与网版逐字节一致（default 51924 / -layout 103788 / -raw 50919）；.text.md 546 项、1131 行，diff 只有 12 处预期改动

## §6 顺延与说明（沿用核心 KIT TO-FILL，不编造）

- 读者来信：截稿前未收到真实来信与 8 版优秀作文，P7 刊编辑部示例信 + 顺延披露，承诺顺延至 VOL.8
- 高考答案 12-01 17:00 确定、K 联赛决赛 12-05–06 赛果：见核心 KIT TO-FILL，印版按交稿日如实写为预定（예정），不写赛果；Final A / ACL / 강등 + AAA 本상仍占位，12 月 6 日晚填数轮再填

## §7 textmd.py 导出修补（2026-12-05，ko textmd-fix；日志见 scratch-ko-textmd-fix/FIX-LOG.md）

- 缺陷（ko-de round1 F2 / sync-A round2 R2-1 同类）：`textmd.py` 全局去重吞掉了跨页重复的小节标题，已发 `.text.md` 的 P8 缺 "D 문장 만들기"（Q133–136 错归 C 下），P3/P4/P5 的 A/B/C/D 重复标题亦缺失；印版 PDF 与 P8 SVG 本有 D 标题，错只在导出层。
- 修法（sync-C 同一补丁，`scratch-ko-sync-c/patch_textmd.py`）：`head()` 收集的标题按（页，标题）去重；本版 `textmd.py` 副本 md5 `47888bfc…` → `b6efd893…`（与 sync-C 三版修后一致）。
- 重导出：旧工具逐字节复现已发文件（基线已验）；新工具唯一增量为恢复的 11 个标题（+22 行），其余 0 行变化。`.text.md` 42,037 字节 / 1,131 行 / SHA `e79b21ba…` → 42,203 字节 / 1,153 行 / SHA `4539ebc9…`（558 项；§3 原写 546 项系 fix5 后未更新的旧数，旧工具实测 547 项）。P8 核查通过：D 出现一次、C<D<E、Q133–136 在 D 下、8 个 P8 标题各一次。
- 未做：未渲染（印版/网版 PDF、SVG、cards 未动）、未改源码内容、未 commit、未 push、未跑 lint --write。定稿与否由另派 round3 独立校对裁决。

## core fix6 + evening-fill 同步 (2026-12-06/07, sync agent; 渲染 2026-12-07 02:47–03:02 UTC, 门禁 03:04:45Z)

- 依据：core-ko print `c8b53628d13cd78e` (68,918,442 B), web `0ef3f23088b6c821`, text `533ab23c354fcdbc`。同步内容与核心逐字一致：fix6 时态修正（E1–E5：발매됐어요/나왔어요/개봉했어요；Q67/Q73/Q81 stems，键不变，Q81 键文本本身改）、P5 标题「인기상과 본상이 정해졌어요」、AAA 본상 box（Day-1 대상 + Day-2 대상：TXT/CORTIS/NMIXX/박지훈/김유정/변우석；fix6b 压缩 + trims：去 Disney+ 句、EXO/HUI 短语）、Final A 填数（대전 3-1 울산，강원 1-1 FC서울，전북 2-1 인천；서울 74，대전 59，울산 57，강원 55 (50 GF)，전북 55 (49 GF)，인천 52）、ACL pending 行（서울·대전 본선 직행 확정；울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요；pass-2 trim 去日期）、강등 pending 行、F1 恢复句「장원영은 여섯 번째로 사회를 봤어요」+ Q71 봤어요、F2「12월 18일까지」（正文/日期 box/Q90 选项 A；Q90 注：bis zum 18. Dez.）。
- 先前修正存活（渲染后 grep 核实）：fix5 同步（Final B、Q55/Q64/Q118 键与注）全在；textmd.py D-标题修补未动；content12/7/8 未动。
- 产物：印版 `Lucerna-VOL7-ko-de.pdf` 67494448 字节，SHA-256 `a67419ff479b83eec5a8daed261493d45fa6d5ca176e3cb296ce028d9912c801`；网版 `Lucerna-VOL7-ko-de-web.pdf` 3722983 字节（< 7 MB），SHA-256 `6ad7c0c21f91910eacf141bfdacbdb8fb6f5f98ea4f52458e38dbcc9338a42be`；文本导出 `2026-w50-ko-de.text.md` 42446 字节 / 1158 行 / 560 项 + Answers 附录 150/150，SHA-256 `00af53ea66850bfa580b24fac4ab2a0b66b06d87e2c1d5d7ad924ad49396b696`。文字层 pdftotext 印版==网版三模式逐字节一致（default/-layout/-raw：52144/104989/51158）。
- 门禁（`hidden_files/w50/scratch-ko-sync-dec06/run-gates-sync.sh de`，gates-de.log，全绿 RC=0）：freeze diff 仅 P3/P4/P5/P6/P8 变化 {P3(2,6) P4(51,27) P5(45,33) P6(3,5) P8(2,2)}（P1/P2/P7 零）；p8 compare CLEAN，keydiff=[81]（预期 Q81 键改）；keycheck mismatches [81, 138, 150]（均为注截断/换行/开放题等既有 artefact 类，韩文键文本本身一致；Q81 亦仅注截断）；occlusion 0；boxtitle defects 0（102 titles）；spill 0；check_core 0 miss；check_gloss 11 miss（既有假阳性集）；F5 SVG 8/8 OK；F8 缺失 0；P8 min font 9.975pt；sweep 0；leakage 0；P8-D 核查通过。
- 说明：run.py 各版均有 1 条 `FLOW OVERFLOW [P4-feature] y=1181 need 98`（与核心 fill pass-2 相同：末列 gloss box 被 clamp 在 y=1180，end y 恒为 1278；occlusion 0 为准，无重叠、无截断）。印版大小因既有 assets 而异（ko-de/es 全分辨率原图约 67.5 MB；ko-en/fr/it/nl/pt 瘦身后约 8.9 MB；ko-ja 14.4 MB）——渲染忠实嵌入既有 assets，本轮未动 assets。未 commit、未 push、未跑 lint --write；定稿与否由独立重校裁决。

## FIX-B (B1/B2) 同步 (2026-12-06/07, sync-B agent; 渲染 2026-12-07 04:23:08 UTC, 门禁 04:58:43Z)

- 依据：core-ko FIX-B print `de39456d1019b928` (68,918,710 B), web `8b81430867502656`, text `81ffe41d0213b0b2`。同步内容与核心逐字一致（content34.py 仅 3 处）：B1 P4 intro 恢复句「FC서울은 이미 일곱 번째 우승을 확정했어요.」（P7 引文 content7.py:123 的唯一原文来源，本版引文本就存在）；B2a :138 ACL tuple「본선 직행 확정」→「본선 진출권 확정」；B2b :139 강등 tuple（最终 1 行式）「강등 팀 — 승강 플레이오프 뒤에 정해져요」→「광주 잔류 — 승강 플레이오프 뒤에 정해져요」（2 行式未用——fix run 1 已证其 +27px 压坏 ru P4）。其余源码未动。
- 产物：印版 `Lucerna-VOL7-ko-de.pdf` 67494724 字节，SHA-256 `ab031124e7f7159d38769b6d624b70036380ba32ef038a00ed8034442960110b`；网版 `Lucerna-VOL7-ko-de-web.pdf` 3723265 字节（< 7 MB），SHA-256 `c6166a8add082e6d05de011840459ffcd0d4331a3908cd0651df1ab3fe3b17f2`；文本导出 `2026-w50-ko-de.text.md` 42512 字节 / 1158 行 / 560 项 + Answers 附录 150/150，SHA-256 `bb2bd4e64ed7005d7834a33d103e0465ce324a45a83876b671a4a79e07576894`。文字层 pdftotext 印版==网版三模式逐字节一致（default/-layout/-raw：52210/105142/51224）。
- 门禁（`hidden_files/w50/scratch-ko-syncB-dec06/run-gates-syncB.sh de`，gates-de.log，全绿 RC=0）：full freeze diff vs pre-8-sync prefix: P1/P2/P7 zero; P3(2,6), P5(45,33), P6(3,5), P8(2,2) exactly the 8-sync deltas; P4 combined (53,22) consistent with FIXB-LOG §4 (B1 + ACL nets vs the prefix, visible syncB additions 광주/잔류/진출권/FC, removals 강등/팀); p8 compare CLEAN keydiff=[81] (8-sync Q81 change), self-compare CLEAN keydiff=[]；keycheck mismatches 3 [81, 138, 150]（与 8-sync 集完全一致，均为注截断/换行/开放题等既有 artefact 类，韩文键文本本身一致）；occlusion 0；boxtitle defects 0（102 titles）；spill 0；check_core gloss 0 失败、phrases verbatim True、orphan 0；check_gloss 11 miss（8-sync 既有名义值）；F5 SVG 8/8 OK；F8 缺失 0；P8 min font 9.975pt；sweep 0；leakage 0；P8-D 核查通过。
- 说明：run.py 有 1 条 `FLOW OVERFLOW [P4-feature] y=1181 need 98`（与核心 FIX-B run 2 相同：末列 gloss box 被 clamp 在 y=1180；occlusion 0 为准，无重叠、无截断）。本次重渲染使 8-sync 产物上所授 FINAL（如有）失效，须独立重校。未 commit、未 push、未跑 lint --write；定稿与否由独立重校裁决。
