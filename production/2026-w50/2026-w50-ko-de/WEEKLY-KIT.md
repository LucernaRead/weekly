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
