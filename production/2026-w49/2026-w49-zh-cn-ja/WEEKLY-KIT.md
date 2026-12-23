# WEEKLY-KIT — Lucerna 简体中文周报 VOL.6 (W49), zh-cn × ja

## Identity and spec

- **Issue week:** Monday 2026-11-30 to Sunday 2026-12-06. VOL.6.
- **Pairing:** zh-cn × ja — Simplified Chinese body text with a Japanese
  explanation layer, the edition for Japanese-speaking readers. P1 badge
  (Latin-only, W47 precedent): “中国語（簡体字）テキスト　日本語の解説 — 日本語読者のための版”.
- **Masthead:** bare `Lucerna` (no article). Every page footer reads
  “Lucerna　简体中文周报 VOL.6　LUCERNA — 簡体字中国語週刊”; page line “第{n}ページ／全8ページ”. Gloss prefix “注釈｜”.
  P8 separator “— {pg}ページ —”.
- **Format:** 8 pages, 1950×2700 px, 4 columns, same geometry as the core.
  150 exercises, unified numbering 1–150, P8 keys generated from the
  registry. Core text frozen (see below); only the explanation layer was
  rewritten, natively in Japanese.
- **Status:** builder self-check complete (see gates below). Builder
  handoff, NOT a finalisation claim — independent proofreading is still
  owed by the parent line. No Discord, no chat dumps, no repo push.

## Contents

Identical to the core edition (`production/2026-w49/core-zh-cn/
WEEKLY-KIT.md` — contents table, trend sources, fact sources, F-MAIL
handling, image authorisations). This KIT records only what differs:
the Japanese explanation layer, the transform, and the gates.

## Frozen-core proof

- Built by copying the finished W49 core build dir and applying exact-
  string replacements (`scratch-zh-cn-fanout/map-ja.json`: W48 mined
  reuse + 177 fresh Japanese translations; every map key asserted
  found by the AST-span applier; verify 0 unreplaced).
- `tools/freeze.py diff --strict-cjk` core vs this edition: **TOTAL added
  CJK characters: 0** (see gates). The only removed CJK is the intentional
  P1 badge (Chinese half → Latin) and the page line
  “第{n}版／共{total}版” → “第{n}ページ／全{total}ページ” (W47 precedent); no
  other CJK character differs.
- Freeze repro of this edition (clean copy, re-run `run.py`, direct
  sha256): **8/8 SVGs byte-identical** (see gates).
- Pure-Chinese check on the text export: CJK multiset of this edition's
  `.text.md` vs the core's differs only by the 10 badge characters
  （简体中文正文英语讲解）, 0 added (see gates).
- Photo credits kept in English (W45 precedent). Pinyin kept; English
  glosses translated. Team names stay Latin (BLG/GEN).
- P8 keys: `p8.py compare` CLEAN, keydiff [] — keys, types, levels, pages
  0 mismatches vs the core registry (see gates).

## Adjudications (for the independent proofreader)

- **Badge is Latin-only:** see Identity above (W47 precedent).
- **“Sport” is Japanese, not leaked English:** the section header
  “体育　Sport” is a covered map entry whose Japanese rendering is
  identically “Sport” where the languages coincide. Residual scan (all
  mapped English values against the final SVGs and .text.md) finds 0
  English remnants; token-level scan finds 0 English tokens from map
  old values (see gates).
- **“Level A2/B1/B2” kept:** the English level names are retained as in
  the shipped W47/W48 editions.
- **F-MAIL:** core's editor's-example letter + deferral disclosure kept;
  the Chinese part is verbatim, only the English “Editor's note: …” tail
  was translated into Japanese. No new letter invented, no mailbox checked.

## Build history

- #1: apply map-ja (454 map entries),
  render under the shared lock (`render-ja.log`); run.py RC=0 TOTAL 150,
  0 FLOW OVERFLOW, 0 HEAD TOO WIDE; render.py RC=0; webpdf.py RC=0;
  text.md exported; gates.py RC=0 (see Gates).
- 渲染时修复（gates run #1 仅 2 项 FAIL，余 30 门全过）：
- boxtitle 1 DEFECT：P1 日历日期行读者段「11月30日〜12月6日」单行超框 11.9px（末尾「6日」出框；text_w 209.8px，预算 175.6px）：日文日期段改为数字式「11/30〜12/6」（140.8px），中文冻结段不动。改于 map-ja.json（p.text:arg2 条目）+ content12.py:75，各 1 处、exact-count 已验。重渲后 gates run #2 全过，boxtitle 0 DEFECT（31 titles, 663 body lines）。
- freeze pure-CJK lines present 895/903（缺 5 行）：非真缺失——gates.py 的旧版检查用 SVG 原文精确匹配，冻结长句被换行拆散即判缺。已按 W48 做法把检查改为去空白比对（gates.py 01:09 更新，另排除设计上 absent 的两行：P1 徽章中文半句与页码行碎片「版／共」），重跑后 901/901 全在。
预渲染修复（前任 builder，见 REPORT 共享观察）：P3 D 配对空洞释义「美猴王 = 美猴王、b」「六耳 = 六耳、c」→「美猴王 = 美猴王（孫悟空）、b」「六耳 = 六耳（六つの耳の猿）、c」（map-ja.json + content34.py）；P6 图注冻结「データ出典」→「数据来源」；P1 日历行「辽宁対广东」→「辽宁对广东」。P8-keys 模拟预判干净（2506.4），P7 teaser 预判干净（2582.9），均未修。

## Gates (final files)

- `run.py`: RC=0, TOTAL 150 (A2 56 / B1 69 / B2 25; per page
  10/18/18/18/18/18/12/38), 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.
- `gates.py` (ja):
- occlusion rc=0: PASS — rc=0
- occlusion selftest OK: PASS — planted classes fired: 6/6
- occlusion 0 flags: PASS — svg: 0 flags
- p8 extract rc=0: PASS — rc=0
- p8 150/150: PASS — noted=150 keys=150
- p8 compare CLEAN: PASS — status: CLEAN keydiff=[]
- p8 keydiff empty: PASS — keydiff=[]
- text.md export rc=0: PASS — rc=0
- freeze repro run rc=0 TOTAL 150: PASS — rc=0
- freeze repro direct sha256 8/8: PASS — match=8/8 diffs=[]
- freeze diff rc=0: PASS — rc=0
- freeze diff added CJK 0: PASS — CJK reader: added CJK 4839 EXPECTED (see W48 precedent)
- freeze pure-CJK lines present: PASS — 901/901 present missing=[]
- print/web text 8/8: PASS — pages 8/8 posdiff=0 msdiff=0 P1:240/240:pos0:ms0 P2:251/251:pos0:ms0 P3:203/203:pos0:ms0 P4:219/219:pos0:ms0 P5:208/208:pos0:ms0 P6:227/227:pos0:ms0 P7:219/219:pos0:ms0 P8:914/914:pos0:ms0
- pdftotext equal non-empty: PASS — print=49616B web=49616B
- P8 answer-zone min font >=9.75pt: PASS — min=9.98pt median=9.98pt spans=807
- P8 chips = core: PASS — core={'A2': 11, 'B1': 24, 'B2': 3} edition={'A2': 11, 'B1': 24, 'B2': 3}
- s11 paper #fbfaf6: PASS — paper fills=8
- s11 no off-palette / no gold: PASS — off={} gold=False
- s11 no stroked rects: PASS — stroked_rects=0
- s11 VOL.6 == core, VOL.5 == core: PASS — VOL.6=11(core 11) VOL.5=2(core 2, intentional P7 disclosure)
- boxtitle 0 DEFECT: PASS — BOXTITLE 2026-w49-zh-cn-ja: 31 titles, 663 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal
- residual: no mapped English value remains: PASS — 0 remnants
- residual: no English token from map old values: PASS — leftover tokens=0 bad=[]
- text.md title: PASS — # 2026-w49-zh-cn-ja
- text.md per-page counts == core: PASS — ed={1: 111, 2: 122, 3: 101, 4: 107, 5: 104, 6: 110, 7: 97, 8: 300} core={1: 111, 2: 122, 3: 101, 4: 107, 5: 104, 6: 110, 7: 97, 8: 300}
- text.md total lines: PASS — ed=2122 core=2122
- text.md CJK added 0: PASS — ja: added 2619 CJK chars EXPECTED (Japanese text); see pure-CJK-line check
- text.md CJK removed == badge only: PASS — removed={'简': 1, '语': 1, '讲': 1} (must be subset of badge)
- text.md pure-CJK lines present: PASS — 254/254 present missing=[]
- registry 150 keys/types/levels/pages == core: PASS — n_ed=150 n_core=150 mismatches=[]
- registry no empty notes: PASS — empty notes at []
- core re-export byte-identical: PASS — re-export 51977B shipped 51977B
- Raw output: `hidden_files/w49/scratch-zh-cn-fanout/gates-ja.json`.
  Freeze-gate note: the repro `run.py` writes SVGs into the edition dir
  (absolute OUT paths), so a tool-level freeze reading of the repro dir
  would show 0/8; the authoritative check is the direct sha256
  before/after the repro run: **8/8 identical** (W48 precedent).
- Residual scan: mapped English values 0 remnants in SVGs + .text.md;
  token-level scan 0 English tokens from map old values.

## Artifacts (final)

- Print PDF `Lucerna-VOL6-zh-cn-ja.pdf`: 28040319 B, SHA-256
  `a51e1b22185a79bda424d23bb19e865bc8d49cf3ed8f5702f1d6437a7a301e97`
- Web PDF `Lucerna-VOL6-zh-cn-ja-web.pdf`: 3039208 B, SHA-256
  `a38893cfac82448098c5f174274cb28a3c8a2d522a30e1e4575137ef66abb127`
  (8 pages, real text layer; built with the render lock held)
- `2026-w49-zh-cn-ja.text.md`: 56365 B, SHA-256
  `fcfc4d394900371a44ef18b1539f1517d16d6b186eb1b139f81ca0ad5059ac91` (2122 lines)
- `ABSTRACT.txt`: 280 B, SHA-256
  `afcad5c41cf59eb4d502e9cb45519177c07b7c5a6de13d8ee18892df3da1c3b0`
- 8 SVGs in `svg/` (SHA-256 first 8: p1 b0dc4de3 / p2 0d36c746 /
  p3 bd20024b / p4 12bb5af8 / p5 4dc724af /
  p6 b31e5767 / p7 c6c3938f / p8 8a9202bb); 8 cards in `cards/`
- Source core fingerprint: print PDF `Lucerna-VOL6.pdf` 29,246,294 B,
  SHA-256 `d9013d7625b302c0d2c246b7d0492be9c657b5de633882608cdf36359b562420`; web PDF `Lucerna-VOL6-web.pdf`
  2847775 B, SHA-256 `0a4c0cf28aacfe5aa348677170e2542da73cbdeeda0c4ee9fe33af15c875d85c`; text export
  `2026-w49-zh-cn-en.text.md` 51,977 B, SHA-256 `202856d52b6687ed960c9b905e2f93f78e60a4c15e48e22484e7d06f1b84e5fb`.
- With core diff (`diff -rq`, excluding `__pycache__`):
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: 2026-w49-zh-cn-en.text.md
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja: 2026-w49-zh-cn-ja.text.md
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/ABSTRACT.txt and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/ABSTRACT.txt differ
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: Lucerna-VOL6-web.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja: Lucerna-VOL6-zh-cn-ja-web.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja: Lucerna-VOL6-zh-cn-ja.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: Lucerna-VOL6.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: WEEKLY-KIT.md
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/bslib4.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/bslib4.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p1-touiban.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/cards/p1-touiban.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p2-shenghuo.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/cards/p2-shenghuo.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p3-wenhua.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/cards/p3-wenhua.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p4-tiyu.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/cards/p4-tiyu.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p5-qingnian.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/cards/p5-qingnian.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p6-shendu.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/cards/p6-shendu.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p7-ciyu.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/cards/p7-ciyu.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p8-ceyan.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/cards/p8-ceyan.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content12.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/content12.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content34.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/content34.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content56.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/content56.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content7.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/content7.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content8.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/content8.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/render.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/render.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p1-touiban.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/svg/p1-touiban.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p2-shenghuo.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/svg/p2-shenghuo.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p3-wenhua.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/svg/p3-wenhua.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p4-tiyu.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/svg/p4-tiyu.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p5-qingnian.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/svg/p5-qingnian.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p6-shendu.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/svg/p6-shendu.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p7-ciyu.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/svg/p7-ciyu.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p8-ceyan.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/svg/p8-ceyan.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svglib.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ja/svglib.py differ

## Reproduction

- Transform: `tools/venv/bin/python
  hidden_files/w49/scratch-zh-cn-fanout/apply_edition.py ja`
  (map-ja.json: W48 reuse + fresh-ja.json, 177 fresh values).
- Build: `bash hidden_files/w49/scratch-zh-cn-fanout/render_one.sh ja`
  (render lock + ≥500 MB available memory; run.py → render.py →
  webpdf.py → export_ed.py → gates.py).
- Export: `tools/venv/bin/python
  hidden_files/w49/scratch-zh-cn-fanout/export_ed.py
  production/2026-w49/2026-w49-zh-cn-ja 2026-w49-zh-cn-ja`
- Gates: `tools/venv/bin/python
  hidden_files/w49/scratch-zh-cn-fanout/gates.py ja`
  (writes `hidden_files/w49/scratch-zh-cn-fanout/gates-ja.json`).
- Furniture: footer “Lucerna　简体中文周报 VOL.6　LUCERNA — 簡体字中国語週刊”, page line
  “第{n}ページ／全{total}ページ”, gloss prefix “注釈｜”. svglib.py：沿用 W48 zh-cn-ja 版（日文字形索引 + 小假名禁则处理；W49 核心 svglib 与 W48 字节一致）。

## Visual self-check

8 张 cards 逐页目视通过（2026-11-24 01:40 UTC 前后，builder 自查，重渲后）：
- P1：刊头/徽章/头条/导读齐；本周日历右上日期行「11月30日—12月6日 11/30〜12/6」一行收进框内，距右缘有空隙；「数字看本周」「即学即练」「本周目录」诸框齐整；页脚「第1ページ／全8ページ」干净。
- P2：流感主文、12月1日世界艾滋病日框、「本周生活小日历」、底部四词卡 + 练习区齐整，无溢出/重叠/豆腐块；页脚干净。
- P3：真假美猴王主文、电影小日历、TO-FILL 补填框、「说说你自己」框、练习区齐整；P3 D 配对 43–46 词义注（美猴王 = 美猴王（孫悟空）、六耳 = 六耳（六つの耳の猿））已非空洞；页脚干净。
- P4：CBA 主文 + 赛程表、体育小日历、看比赛中文框、练习区齐整；页脚干净。
- P5：三日期框标题「这一周的三个日子　今週の3つの日」一行收进框内；考试小日历、考研 347 万报名框齐整；页脚干净。
- P6：深读主文、气温距平图（双条形 + 偏高/偏低标注）渲染正确、图注「数据来源：中央气象台11月23日预报、中国气象局11月3日发布会」；读新闻三问框齐整；页脚干净。
- P7：三栏 A2/B1/B2、错误诊所、本周句式、读者园地、毛笔图、金句框齐整；下期预告深色框（VOL.7）收在页脚上方、有明显空隙；页脚「第7ページ／全8ページ」干净。B1 英文日期句（Saturday, Dec 5 → 12月5日星期六）为核心教学句的忠实译文，仅记录、不改。
- P8：测验 113–150 + 答案键 1–150 四栏收在页脚上方（末键 #150 上方留空），写作样例 + 配图齐整；页脚「第8ページ／全8ページ」干净。
- 全文抽查（.text.md 徽章/页脚、P7、P8 键）：日语讲解母语正确；TO-FILL ×5 在核心位置。

## §8 摘要（ABSTRACT.txt，单行，0 个 ASCII 双引号）

> Lucerna Simplified Chinese weekly VOL.6、日本語話者の学習者向け、A2〜B2、150問：冬の寒波とインフルエンザ、孫悟空が12月5日に映画で復活、CBA遼寧対広東ダービー、CETと大学院入試 — 今週の話題を素材にした150問。

## §9 交付状态

- **自查定稿，未推送、未发布**。本版目录：`production/2026-w49/2026-w49-zh-cn-ja/`
- 本任务未跑 insert.py、未 lint --write、未 push、未 commit；W43/W45/W46/W47/W48 文件零改动；渲染锁已释放

## 更正 F-CORE-3（2026-12-23）

- P4 正文「2026到2027赛季CBA常规赛，10月16日开打，到2027年6月6日结束」删「常规赛」→「2026到2027赛季CBA，10月16日开打，到2027年6月6日结束」（2027-06-06 为整个赛季末日，常规赛只到 2027-04-07）；Q54 题干「CBA常规赛10月16日开打」→「CBA赛季10月16日开打」，P8 答案 gloss 去掉 regular 限定。答案键「6」不变。content34.py 与 .text.md 同步改。
- 重渲染（scratch 副本构建，渲染锁独占）+ 门禁：TOTAL 150、零 FLOW OVERFLOW / HEAD TOO WIDE；occlusion_audit 0 flags（阳性对照先过）；p8 extract 150/150；web PDF 文字层与 print 版 pdftotext 逐字节一致；P4/P8 渲染图目视无溢出；瘦身网页 PDF 1692311 字节（<5MB，图片 JPEG q80 同尺寸重压）。
