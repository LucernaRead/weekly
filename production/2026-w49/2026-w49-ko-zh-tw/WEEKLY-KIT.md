# WEEKLY-KIT — 2026-W49 Korean Traditional Chinese edition (VOL.6)

- slug：`2026-w49-ko-zh-tw`（fan-out 版；读者语繁体中文）
- 刊期：2026-11-30（周一）至 2026-12-06（周日）；VOL.6
- 8 页（1950×2700，4 栏），150 道练习（A2 51 / B1 72 / B2 27），题型：完成句子 48、单选 52、词汇配对 16、完形单选 13、造句 8、句型转换 4、判断 4、翻译 4、写作 1
- 状态：**fan-out 自查定稿（渲染与门禁见 §5），未入仓、未发布**——入仓/lint/commit 由协调员做（本任务不跑 insert.py、不 push；不提交任何东西）
- 核心版：`production/2026-w49/core-ko/`（已定稿，四轮独立校对通过；本版只改讲解层，韩语正文、事实、数字、答案键 150 题一字未动）
- 源核心指纹（实测）：印版 `Lucerna-VOL6.pdf` 75123566 字节，SHA-256 `ad721fa7001ef54429898b95f9f67e210d1c134661e618f3ab0b5d614300b47e`；网版 `Lucerna-VOL6-web.pdf` 3934779 字节，SHA-256 `d9df8e2b69bf8c2541e9e7e3124af8b03834e4d63ff823d364e36313218e817e`；文本导出 `2026-w49-ko-zh-cn.text.md` 36840 字节，SHA-256 `4e19ba707d9b6b2a945a67b89549dd254d36cb2c8458ec6610309c7f832b195f`

## §1 规格与结构

- 每版等级：P1 A2 / P2 A2 / P3 A2→B1 / P4 B1 / P5 B1 / P6 B2 / P7 A2·B1·B2 / P8 混合；编号连续 1–150，答案全部由注册表（REG）生成，P8 钥匙与正文同源
- 讲解层全部繁体中文；全版 CJK（韩语正文 + 繁体中文讲解层）用 Noto Serif/Sans CJK TC（SOP §1.1 按字形选；TC 字体含 Hangul，韩语正文无 tofu）；读者可见内容无内部结构语义（无周次/语言代码/仓库链接/内部栏目名）
- 字体路由：`_D5_READER = "cjk"`；CJK 变体 TC：`svglib.py` 用 `_tc_index` + 家族名 `"Noto Serif/Sans CJK TC"`（2026-11-24 修正：独立校对第 1 轮 F-zh-tw-1，原 KR 路由 pdffonts 印版 TC=0/KR=31；修正后印版/网版均为 TC=31、KR=0、SC=0）
- 报头：`Lucerna　韓語週報 VOL.6　正文韓語　講解繁體中文`；页码行：`第 {n} 版 / 共 {total} 版`；译注前缀：`譯注｜`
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

## §3 成品指纹（实测）

- 印版 `Lucerna-VOL6-ko-zh-tw.pdf`：75170944 字节，SHA-256 `dc94b8ac6bbe6f478bc22d38da38a3f7abdd694967c805466927179e2e3dcbb1`
- 网版 `Lucerna-VOL6-ko-zh-tw-web.pdf`：4033028 字节（< 7 MB），SHA-256 `0a5defe4b172deeb08fec8ddfc77dbf5a7c5e789900a479fa1345f71a0f1829e`
- 文本导出 `2026-w49-ko-zh-tw.text.md`：36887 字节，SHA-256 `698ff59bd0412a91de59c10501357e25d10057b1d6225d7ae9d041fa4d05d40c`；468 条，标题 `VOL.6 · Korean text · Traditional Chinese explanations`
- 文字层：pdftotext 印版 51613 字节，网版 51613 字节（print/web 词多重集一致，见 §5）
- 字体（pdffonts 实测，修正后）：印版 TC=31、KR=0、SC=0；网版 TC=31、KR=0、SC=0；印版文字层简体独有字 0 个，繁体标记 說讀對發問間達還義習聽爾齐全；Hangul 10065 字
- P8 答案最小字号：min=9.98pt（门槛 9.75pt）

## §4 构建与复现

- 构建代码：`production/2026-w49/2026-w49-ko-zh-tw/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python check_core.py` / `python check_gloss.py`
  - 网版 PDF 只能用 `tools/webpdf.py svg Lucerna-VOL6-ko-zh-tw-web.pdf`
  - `.text.md` 用本版 `textmd.py` 从源码导出，绝不从 PDF 提取
  - 翻译映射：`scratch-ko-fanout/map-zh-tw.json`（W48 复用 73 条 + 本周新译 149 条；韩语正文、题干、答案、金句、范文与核心逐字一致，只重写讲解层）
  - 渲染锁：共享 `render.lock.d`（见渲染日志 `scratch-ko-fanout/render-zh-tw.log`）；渲染前查内存 ≥1500MB（brief 规则）；锁获取 + 渲染 + 释放同一前台会话，释放时只删自己的 owner.txt
- 渲染日志：TOTAL 150；by level {'A2': 51, 'B1': 72, 'B2': 27}；by page {1: 10, 2: 18, 3: 18, 4: 18, 5: 18, 6: 18, 7: 12, 8: 38}；by type {'填空': 48, '單選': 52, '配對': 16, '句型轉換': 4, '造句': 8, '是非': 4, '克漏字': 13, '翻譯': 4, '寫作': 1}
- 字体修正重渲染日志（2026-11-24）：`scratch-ko-fix/run-ko-zh-tw-fix.log` / `render-ko-zh-tw-fix.log` / `webpdf-ko-zh-tw-fix.log` / `textmd-ko-zh-tw-fix.log`（共享锁 `render.lock.d`，06:28:55Z 获取，渲染前可用内存 3207MB）

## §5 门禁（构建方全校）

- PASS — check_core rc=0 (rc=0)
- PASS — gloss fails 0 (gloss fails: 0)
- PASS — phrases all verbatim (verbatim: True)
- PASS — orphan issues 0 (orphan issues: 0)
- PASS — check_gloss rc=0 (rc=0)
- PASS — check_gloss fails == core (10 adjudicated false positives) (ed=10 core=10 identical=True)
- PASS — p8 extract rc=0 (rc=0)
- PASS — p8 150/150 (noted=150)
- PASS — p8 compare CLEAN (status: CLEAN keydiff=[137, 138, 139])
- PASS — keydiff only 137-139 (keydiff=[137, 138, 139])
- PASS — occlusion rc=0 (rc=0)
- PASS — occlusion 0 flags (svg: 0 flags)
- PASS — boxtitle 0 DEFECT (0 DEFECT)
- PASS — freeze rc=0 (rc=0)
- PASS — freeze direct sha256 8/8 (core integrity: shipped core SVGs unchanged by the run (8 files re-hashed))
- PASS — frozen Korean text (Hangul words per page == core) (8/8 pages identical)
- PASS — print PDF exists (75170944 B)
- PASS — web PDF exists <7MB (4033028 B)
- PASS — web text layer non-empty (51613 B)
- PASS — print/web text multiset equal (print 5805 words, web 5805 words)
- PASS — P8 min font >=9.75pt (min=9.98pt)
- PASS — 150 keys identical to core (diffs=['137', '138', '139'] translation-exempt=['137', '138', '139'] bad=[] n_ed=150)
- PASS — text.md export rc=0 (rc=0 )
- PASS — text.md exists (36887 B)
- PASS — text.md item count == core 468 (items=468 (core 468))
- PASS — text.md title (# VOL.6 · Korean text · Traditional Chinese explanations)
- PASS — paper #fbfaf6 ()
- PASS — no gold #f7f1e2 ()
- PASS — VOL.6 in footer, no VOL.5 ()
- PASS — residual scan: zero simplified-only chars in <text> (0 hits)
- PASS — residual scan: no other-language fresh value (0 hits)
- PASS — render log TOTAL 150 (TOTAL=150)
- PASS — render log by level A2 51 / B1 72 / B2 27 (by level={'A2': 51, 'B1': 72, 'B2': 27})

- P8 E 翻译题（Q137–139）：键为中文范文答案，本版改为繁体中文范文译文（translation-exempt，`p8.py compare` keydiff ⊆ {137, 138, 139}）；Q140 键为韩语句子（不变），题干改为繁体中文句子
- 译注 override：W48 复用的 `全部`（`All`/`Alle`/… 单词）会被 `textmd.is_prose` 滤掉，导致 `.text.md` 少 1 条（W48 ko-en 即 464 vs 核心 467）；本版改用 `全部`（见 `build_map.py` OVERRIDES），`.text.md` 468 条与核心一致
- 字体修正（2026-11-24，独立校对第 1 轮 F-zh-tw-1 后）：`svglib.py` 5 行 KR→TC（`_kr_index`→`_tc_index`，家族名 `CJK KR`→`CJK TC`；与核心 diff 仅此 5 行），重渲染印版+网版+`.text.md`；门禁重跑 34/34 PASS（`scratch-ko-fix/gates-zh-tw-fix.log`，exit 0）；旧指纹：印版 75163274 B / `4dc0b3e8f0e65319f645f6959a8ac2f61cc2aa47666917c8f9e67c72a33cc0f5`，网版 4034088 B / `04d9b50c45f064f2217b30a9e81eb8cc9403f02b8398353c8684b019ac175805`；gates-guard 耶誕城假阳性未触发（frozen Korean text 8/8 页一致）
- 目检（2026-11-24，修正后重渲染版）：P1/P7/P8 全页 + P7 易錯診所 200dpi 放大——韩语正文无 tofu、无乱码、无溢出；讲解层繁体字形（易錯診所、本週句式、讀者園地）正常；P8 答案区留白正常，key 61 保留 파이널A（上位6隊爭奪ACL出場權）。

## §6 顺延与说明（沿用核心 KIT TO-FILL，不编造）

- 读者来信：截稿前未收到真实来信与 8 版优秀作文，P7 刊编辑部示例信 + 顺延披露（譯注｜说明），承诺顺延至 VOL.7
- 高考答案 12-01 17:00 确定、K 联赛决赛 12-05–06 赛果：见核心 KIT TO-FILL，印版按交稿日如实写为预定（예정），不写赛果
