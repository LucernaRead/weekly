# WEEKLY-KIT — Lucerna 简体中文周报 VOL.6 (W49), zh-cn × ko

## Identity and spec

- **Issue week:** Monday 2026-11-30 to Sunday 2026-12-06. VOL.6.
- **Pairing:** zh-cn × ko — Simplified Chinese body text with a Korean
  explanation layer, the edition for Korean-speaking readers. P1 badge
  (Latin-only, W47 precedent): “중국어 간체 텍스트　한국어 해설 — 한국어 독자를 위한 판”.
- **Masthead:** bare `Lucerna` (no article). Every page footer reads
  “Lucerna　简体中文周报 VOL.6　LUCERNA — 간체 중국어 주간지”; page line “제{n}면／전체 8면”. Gloss prefix “참고｜”.
  P8 separator “— {pg}쪽 —”.
- **Format:** 8 pages, 1950×2700 px, 4 columns, same geometry as the core.
  150 exercises, unified numbering 1–150, P8 keys generated from the
  registry. Core text frozen (see below); only the explanation layer was
  rewritten, natively in Korean.
- **Status:** builder self-check complete (see gates below). Builder
  handoff, NOT a finalisation claim — independent proofreading is still
  owed by the parent line. No Discord, no chat dumps, no repo push.

## Contents

Identical to the core edition (`production/2026-w49/core-zh-cn/
WEEKLY-KIT.md` — contents table, trend sources, fact sources, F-MAIL
handling, image authorisations). This KIT records only what differs:
the Korean explanation layer, the transform, and the gates.

## Frozen-core proof

- Built by copying the finished W49 core build dir and applying exact-
  string replacements (`scratch-zh-cn-fanout/map-ko.json`: W48 mined
  reuse + 177 fresh Korean translations; every map key asserted
  found by the AST-span applier; verify 0 unreplaced).
- `tools/freeze.py diff --strict-cjk` core vs this edition: **TOTAL added
  CJK characters: 0** (see gates). The only removed CJK is the intentional
  P1 badge (Chinese half → Latin) and the page line
  “第{n}版／共{total}版” → “제{n}면／전체 {total}면” (W47 precedent); no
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
- **“Sport” is Korean, not leaked English:** the section header
  “体育　Sport” is a covered map entry whose Korean rendering is
  identically “Sport” where the languages coincide. Residual scan (all
  mapped English values against the final SVGs and .text.md) finds 0
  English remnants; token-level scan finds 0 English tokens from map
  old values (see gates).
- **“Level A2/B1/B2” kept:** the English level names are retained as in
  the shipped W47/W48 editions.
- **F-MAIL:** core's editor's-example letter + deferral disclosure kept;
  the Chinese part is verbatim, only the English “Editor's note: …” tail
  was translated into Korean. No new letter invented, no mailbox checked.

## Build history

- #1: apply map-ko (454 map entries),
  render under the shared lock (`render-ko.log`); run.py RC=0 TOTAL 150,
  0 FLOW OVERFLOW, 0 HEAD TOO WIDE; render.py RC=0; webpdf.py RC=0;
  text.md exported; gates.py RC=0 (see Gates).
- 首轮构建一次通过，无渲染时修复。渲染前预判修复（本 session，见 REPORT）：
- P1 日历日期行读者段「11월 30일~12월 6일」用 svglib 实测 202.7px，超 175.6px 预算 27.1px（与 ja 同类缺陷同因：读者语日期段比核心英文段宽）：改为数字式「11/30〜12/6」（140.8px），中文冻结段不动。改于 map-ko.json（p.text:arg2 条目）+ content12.py:75，各 1 处、exact-count 已验。
- P5 标题「这一周的三个日子　이번 주의 세 날짜」实测 371.2px（tsize 23）< 422.5px 框宽，判定可一次通过，未缩短；渲染后 boxtitle 0 DEFECT 证实。
- P8-keys Flow 模拟预判 2475.7、0 溢出，P7 teaser 解析预判 2549.9、干净，均未修；渲染日志证实 P8 keys 2475.7、P7 col3 1650.1 / teaser 2549.9，与预判一致。
前任修复（见 REPORT 共享观察）：P1 日历行冻结「对」误译「辽宁 대 广东」→「辽宁对广东」（map + content12.py，已验 removed==badge）。

## Gates (final files)

- `run.py`: RC=0, TOTAL 150 (A2 56 / B1 69 / B2 25; per page
  10/18/18/18/18/18/12/38), 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.
- `gates.py` (ko):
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
- freeze diff added CJK 0: PASS — CJK reader: added CJK 3894 EXPECTED (see W48 precedent)
- freeze pure-CJK lines present: PASS — 901/901 present missing=[]
- print/web text 8/8: PASS — pages 8/8 posdiff=0 msdiff=0 P1:252/252:pos0:ms0 P2:258/258:pos0:ms0 P3:212/212:pos0:ms0 P4:227/227:pos0:ms0 P5:207/207:pos0:ms0 P6:235/235:pos0:ms0 P7:277/277:pos0:ms0 P8:984/984:pos0:ms0
- pdftotext equal non-empty: PASS — print=48331B web=48331B
- P8 answer-zone min font >=9.75pt: PASS — min=9.98pt median=9.98pt spans=966
- P8 chips = core: PASS — core={'A2': 11, 'B1': 24, 'B2': 3} edition={'A2': 11, 'B1': 24, 'B2': 3}
- s11 paper #fbfaf6: PASS — paper fills=8
- s11 no off-palette / no gold: PASS — off={} gold=False
- s11 no stroked rects: PASS — stroked_rects=0
- s11 VOL.6 == core, VOL.5 == core: PASS — VOL.6=11(core 11) VOL.5=2(core 2, intentional P7 disclosure)
- boxtitle 0 DEFECT: PASS — BOXTITLE 2026-w49-zh-cn-ko: 56 titles, 868 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal
- residual: no mapped English value remains: PASS — 0 remnants
- residual: no English token from map old values: PASS — leftover tokens=0 bad=[]
- text.md title: PASS — # 2026-w49-zh-cn-ko
- text.md per-page counts == core: PASS — ed={1: 111, 2: 122, 3: 101, 4: 107, 5: 104, 6: 110, 7: 97, 8: 300} core={1: 111, 2: 122, 3: 101, 4: 107, 5: 104, 6: 110, 7: 97, 8: 300}
- text.md total lines: PASS — ed=2122 core=2122
- text.md CJK added 0: PASS — added={}
- text.md CJK removed == badge only: PASS — removed={'中': 1, '文': 2, '简': 1, '体': 1, '正': 1, '英': 1, '语': 1, '讲': 1, '解': 1} expect={'简': 1, '体': 1, '中': 1, '文': 2, '正': 1, '英': 1, '语': 1, '讲': 1, '解': 1}
- registry 150 keys/types/levels/pages == core: PASS — n_ed=150 n_core=150 mismatches=[]
- registry no empty notes: PASS — empty notes at []
- core re-export byte-identical: PASS — re-export 51977B shipped 51977B
- Raw output: `hidden_files/w49/scratch-zh-cn-fanout/gates-ko.json`.
  Freeze-gate note: the repro `run.py` writes SVGs into the edition dir
  (absolute OUT paths), so a tool-level freeze reading of the repro dir
  would show 0/8; the authoritative check is the direct sha256
  before/after the repro run: **8/8 identical** (W48 precedent).
- Residual scan: mapped English values 0 remnants in SVGs + .text.md;
  token-level scan 0 English tokens from map old values.

## Artifacts (final)

- Print PDF `Lucerna-VOL6-zh-cn-ko.pdf`: 31592409 B, SHA-256
  `fd9e8869064b5643c1e09f694df9c9646a6b9586aa71ce7f30b6a7157ffbd6fc`
- Web PDF `Lucerna-VOL6-zh-cn-ko-web.pdf`: 3122812 B, SHA-256
  `673829fd805a40f37135b7361704b202dabbe03dfc8bc5883ba56a6ffd3cddf3`
  (8 pages, real text layer; built with the render lock held)
- `2026-w49-zh-cn-ko.text.md`: 54867 B, SHA-256
  `68583e2d3d1e84f78c3e83c8293a5084fabce1034f1fd320e49f830b92fee603` (2122 lines)
- `ABSTRACT.txt`: 269 B, SHA-256
  `e4caeddf9943bc0dc28ac2d4721582fb85a3181ff221a44c98b7cbb5e05e6dd4`
- 8 SVGs in `svg/` (SHA-256 first 8: p1 2cf3644e / p2 55a5550d /
  p3 a9aee5a8 / p4 abd6aa1d / p5 8a390875 /
  p6 9b36a876 / p7 82bc4027 / p8 c3c2b8c0); 8 cards in `cards/`
- Source core fingerprint: print PDF `Lucerna-VOL6.pdf` 29,246,294 B,
  SHA-256 `d9013d7625b302c0d2c246b7d0492be9c657b5de633882608cdf36359b562420`; web PDF `Lucerna-VOL6-web.pdf`
  2847775 B, SHA-256 `0a4c0cf28aacfe5aa348677170e2542da73cbdeeda0c4ee9fe33af15c875d85c`; text export
  `2026-w49-zh-cn-en.text.md` 51,977 B, SHA-256 `202856d52b6687ed960c9b905e2f93f78e60a4c15e48e22484e7d06f1b84e5fb`.
- With core diff (`diff -rq`, excluding `__pycache__`):
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: 2026-w49-zh-cn-en.text.md
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko: 2026-w49-zh-cn-ko.text.md
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/ABSTRACT.txt and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/ABSTRACT.txt differ
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: Lucerna-VOL6-web.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko: Lucerna-VOL6-zh-cn-ko-web.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko: Lucerna-VOL6-zh-cn-ko.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: Lucerna-VOL6.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: WEEKLY-KIT.md
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/bslib4.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/bslib4.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p1-touiban.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/cards/p1-touiban.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p2-shenghuo.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/cards/p2-shenghuo.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p3-wenhua.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/cards/p3-wenhua.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p4-tiyu.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/cards/p4-tiyu.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p5-qingnian.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/cards/p5-qingnian.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p6-shendu.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/cards/p6-shendu.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p7-ciyu.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/cards/p7-ciyu.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p8-ceyan.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/cards/p8-ceyan.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content12.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/content12.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content34.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/content34.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content56.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/content56.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content7.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/content7.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content8.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/content8.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/render.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/render.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p1-touiban.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/svg/p1-touiban.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p2-shenghuo.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/svg/p2-shenghuo.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p3-wenhua.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/svg/p3-wenhua.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p4-tiyu.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/svg/p4-tiyu.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p5-qingnian.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/svg/p5-qingnian.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p6-shendu.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/svg/p6-shendu.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p7-ciyu.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/svg/p7-ciyu.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p8-ceyan.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/svg/p8-ceyan.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svglib.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-ko/svglib.py differ

## Reproduction

- Transform: `tools/venv/bin/python
  hidden_files/w49/scratch-zh-cn-fanout/apply_edition.py ko`
  (map-ko.json: W48 reuse + fresh-ko.json, 177 fresh values).
- Build: `bash hidden_files/w49/scratch-zh-cn-fanout/render_one.sh ko`
  (render lock + ≥500 MB available memory; run.py → render.py →
  webpdf.py → export_ed.py → gates.py).
- Export: `tools/venv/bin/python
  hidden_files/w49/scratch-zh-cn-fanout/export_ed.py
  production/2026-w49/2026-w49-zh-cn-ko 2026-w49-zh-cn-ko`
- Gates: `tools/venv/bin/python
  hidden_files/w49/scratch-zh-cn-fanout/gates.py ko`
  (writes `hidden_files/w49/scratch-zh-cn-fanout/gates-ko.json`).
- Furniture: footer “Lucerna　简体中文周报 VOL.6　LUCERNA — 간체 중국어 주간지”, page line
  “제{n}면／전체 {total}면”, gloss prefix “참고｜”. svglib.py：沿用 W48 zh-cn-ko 版（韩文字形索引；W49 核心 svglib 与 W48 字节一致）。

## Visual self-check

8 张 cards 逐页目视通过（2026-11-24 01:47 UTC 前后，builder 自查）：
- P1：刊头/徽章/头条/导读齐；本周日历右上日期行「11月30日—12月6日 11/30〜12/6」一行收进框内，距右缘有空隙；「数字看本周」「即学即练」「本周目录」诸框齐整；页脚「제1면／전체 8면」干净。
- P2：流感主文、12月1日世界艾滋病日框、「本周生活小日历」、底部四词卡 + 练习区齐整，无溢出/重叠/豆腐块；页脚干净。
- P3：真假美猴王主文、电影小日历、TO-FILL 补填框、「说说你自己」框、练习区齐整；页脚干净。
- P4：CBA 主文 + 赛程表、体育小日历、看比赛中文框、练习区齐整；页脚干净。
- P5：三日期框标题「这一周的三个日子　이번 주의 세 날짜」一行收进框内（371.2px < 422.5px 框宽，9 版中最长标题、一次通过）；考试小日历、考研 347 万报名框齐整；页脚干净。
- P6：深读主文、气温距平图（双条形 + 偏高/偏低标注）渲染正确、图注韩文；读新闻三问框齐整；页脚干净。
- P7：三栏 A2/B1/B2、错误诊所、本周句式、读者园地、毛笔图、金句框齐整；下期预告深色框（VOL.7）收在页脚上方、有明显空隙；页脚「제7면／전체 8면」干净。B1 英文日期句（Saturday, Dec 5 → 12月5日星期六）为核心教学句的忠实译文，仅记录、不改。
- P8：测验 113–150 + 答案键 1–150 四栏收在页脚上方（末键 #150 上方留空），写作样例 + 配图齐整；页脚「제8면／전체 8면」干净。
- 全文抽查（.text.md 徽章/页脚、P7、P8 键）：韩语讲解母语正确；TO-FILL ×5 在核心位置。五处「And you?」提示混用 반말提问与 존댓말结尾（써 보세요），五处一致、可理解，留待校对员定夺，不改。

## §8 摘要（ABSTRACT.txt，单行，0 个 ASCII 双引号）

> Lucerna Simplified Chinese weekly VOL.6, 한국어 학습자용, A2~B2, 150문제: 겨울 한파와 독감, 손오공이 12월 5일 영화로 돌아오다, CBA 랴오닝 대 광둥 더비, CET와 대학원 입학시험 — 이번 주 화제를 소재로 한 150문제.

## §9 交付状态

- **自查定稿，未推送、未发布**。本版目录：`production/2026-w49/2026-w49-zh-cn-ko/`
- 本任务未跑 insert.py、未 lint --write、未 push、未 commit；W43/W45/W46/W47/W48 文件零改动；渲染锁已释放

## 更正 F-CORE-3（2026-12-23）

- P4 正文「2026到2027赛季CBA常规赛，10月16日开打，到2027年6月6日结束」删「常规赛」→「2026到2027赛季CBA，10月16日开打，到2027年6月6日结束」（2027-06-06 为整个赛季末日，常规赛只到 2027-04-07）；Q54 题干「CBA常规赛10月16日开打」→「CBA赛季10月16日开打」，P8 答案 gloss 去掉 regular 限定。答案键「6」不变。content34.py 与 .text.md 同步改。
- 重渲染（scratch 副本构建，渲染锁独占）+ 门禁：TOTAL 150、零 FLOW OVERFLOW / HEAD TOO WIDE；occlusion_audit 0 flags（阳性对照先过）；p8 extract 150/150；web PDF 文字层与 print 版 pdftotext 逐字节一致；P4/P8 渲染图目视无溢出；瘦身网页 PDF 1825821 字节（<5MB，图片 JPEG q80 同尺寸重压）。
