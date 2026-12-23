# WEEKLY-KIT — Lucerna 简体中文周报 VOL.6 (W49), zh-cn × es

## Identity and spec

- **Issue week:** Monday 2026-11-30 to Sunday 2026-12-06. VOL.6.
- **Pairing:** zh-cn × es — Simplified Chinese body text with a Spanish
  explanation layer, the edition for Spanish-speaking readers. P1 badge
  (Latin-only, W47 precedent): “TEXTO CHINO　EXPLICACIONES EN ESPAÑOL”.
- **Masthead:** bare `Lucerna` (no article). Every page footer reads
  “Lucerna　简体中文周报 VOL.6　LUCERNA — SEMANAL EN CHINO SIMPLIFICADO”; page line “Página {n} de 8”. Gloss prefix “Notas｜”.
  P8 separator “— Página {pg} —”.
- **Format:** 8 pages, 1950×2700 px, 4 columns, same geometry as the core.
  150 exercises, unified numbering 1–150, P8 keys generated from the
  registry. Core text frozen (see below); only the explanation layer was
  rewritten, natively in Spanish.
- **Status:** builder self-check complete (see gates below). Builder
  handoff, NOT a finalisation claim — independent proofreading is still
  owed by the parent line. No Discord, no chat dumps, no repo push.

## Contents

Identical to the core edition (`production/2026-w49/core-zh-cn/
WEEKLY-KIT.md` — contents table, trend sources, fact sources, F-MAIL
handling, image authorisations). This KIT records only what differs:
the Spanish explanation layer, the transform, and the gates.

## Frozen-core proof

- Built by copying the finished W49 core build dir and applying exact-
  string replacements (`scratch-zh-cn-fanout/map-es.json`: W48 mined
  reuse + 177 fresh Spanish translations; every map key asserted
  found by the AST-span applier; verify 0 unreplaced).
- `tools/freeze.py diff --strict-cjk` core vs this edition: **TOTAL added
  CJK characters: 0** (see gates). The only removed CJK is the intentional
  P1 badge (Chinese half → Latin) and the page line
  “第{n}版／共{total}版” → “Página {n} de {total}” (W47 precedent); no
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
- **“Sport” is Spanish, not leaked English:** the section header
  “体育　Sport” is a covered map entry whose Spanish rendering is
  identically “Sport” where the languages coincide. Residual scan (all
  mapped English values against the final SVGs and .text.md) finds 0
  English remnants; token-level scan finds 0 English tokens from map
  old values (see gates).
- **“Level A2/B1/B2” kept:** the English level names are retained as in
  the shipped W47/W48 editions.
- **F-MAIL:** core's editor's-example letter + deferral disclosure kept;
  the Chinese part is verbatim, only the English “Editor's note: …” tail
  was translated into Spanish. No new letter invented, no mailbox checked.

## Build history

- #1: apply map-es (459 map entries),
  render under the shared lock (`render-es.log`); run.py RC=0 TOTAL 150,
  0 FLOW OVERFLOW, 0 HEAD TOO WIDE; render.py RC=0; webpdf.py RC=0;
  text.md exported; gates.py RC=0 (see Gates).
- 构建史：#1 render 21:0x UTC 失败 RC=4：P8-keys FLOW OVERFLOW（keys flow 止于 2604.2，超底线 44.2px）+ P7-b2 HEAD TOO WIDE（「B2　预报与事实　Pronósticos y hechos」445.9px > 422.5px 栏宽）。根因：西班牙文 P8 答案注释比核心英文长——实测 16 条注释折 2 行（de 版 0 条），另 P7 B2 栏头过长。修复（map-es.json + content*.py 同步改，逐项断言计数）：(1) P7 B2 栏头改为「Previsión y hechos」（419.0px < 422.5px）；(2) 缩短 8 条 P8 注释、共消掉 11 个折行：#71/#127「3,47 millones se inscribieron en el examen de acceso al posgrado.」→「3,47 millones se inscribieron al posgrado.」；#91/#138「Más de 200.000 millones de metros cúbicos de gas asegurados.」→「Más de 200.000 millones de m³ de gas asegurados.」；#30/#124「Seis Orejas era hermano de Sun Wukong hace quinientos años.」→「Seis Orejas: hermano de Sun Wukong hace 500 años.」；#68→「Primera ronda del posgrado: 19–20 dic.」；#95→「N de China y NE: 1–3℃ por debajo de lo normal, 3–6 dic.」；#119→「CET escrito el 12 dic.; credencial el 1 dic.」；#122/#8→「Nieve: sobre todo NE, N de China y mesetas del O.」；#150→「Tarea abierta — modelo en la sección F (139 caracteres).」。修复前用 Flow 精确模拟校验：模拟复现 de 版 2475.7（与实测逐字节一致）与 es 版 5 处溢出；修复后模拟 keys flow 止于 2521.8、0 溢出。#2 render 一次通过：run.py RC=0 TOTAL 150，0 溢出；gates.py RC=0，FAILURES: none。另：首轮渲染曾被 21:25 UTC 环境重启打断（锁轮询 4/6 时被杀，未开始 run.py，无残留构建态），重起后锁空闲即一次通过。

## Gates (final files)

- `run.py`: RC=0, TOTAL 150 (A2 56 / B1 69 / B2 25; per page
  10/18/18/18/18/18/12/38), 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.
- `gates.py` (es):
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
- freeze diff added CJK 0: PASS — added CJK: 0
- print/web text 8/8: PASS — pages 8/8 posdiff=0 msdiff=0 P1:385/385:pos0:ms0 P2:356/356:pos0:ms0 P3:296/296:pos0:ms0 P4:318/318:pos0:ms0 P5:281/281:pos0:ms0 P6:332/332:pos0:ms0 P7:544/544:pos0:ms0 P8:1935/1935:pos0:ms0
- pdftotext equal non-empty: PASS — print=47965B web=47965B
- P8 answer-zone min font >=9.75pt: PASS — min=9.98pt median=9.98pt spans=335
- P8 chips = core: PASS — core={'A2': 11, 'B1': 24, 'B2': 3} edition={'A2': 11, 'B1': 24, 'B2': 3}
- s11 paper #fbfaf6: PASS — paper fills=8
- s11 no off-palette / no gold: PASS — off={} gold=False
- s11 no stroked rects: PASS — stroked_rects=0
- s11 VOL.6 == core, VOL.5 == core: PASS — VOL.6=11(core 11) VOL.5=2(core 2, intentional P7 disclosure)
- boxtitle 0 DEFECT: PASS — BOXTITLE 2026-w49-zh-cn-es: 52 titles, 528 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal
- residual: no mapped English value remains: PASS — 0 remnants
- residual: no English token from map old values: PASS — leftover tokens=0 bad=[]
- text.md title: PASS — # 2026-w49-zh-cn-es
- text.md per-page counts == core: PASS — ed={1: 111, 2: 122, 3: 101, 4: 107, 5: 104, 6: 110, 7: 97, 8: 300} core={1: 111, 2: 122, 3: 101, 4: 107, 5: 104, 6: 110, 7: 97, 8: 300}
- text.md total lines: PASS — ed=2122 core=2122
- text.md CJK added 0: PASS — added={}
- text.md CJK removed == badge only: PASS — removed={'中': 1, '文': 2, '简': 1, '体': 1, '正': 1, '英': 1, '语': 1, '讲': 1, '解': 1} expect={'简': 1, '体': 1, '中': 1, '文': 2, '正': 1, '英': 1, '语': 1, '讲': 1, '解': 1}
- registry 150 keys/types/levels/pages == core: PASS — n_ed=150 n_core=150 mismatches=[]
- registry no empty notes: PASS — empty notes at []
- core re-export byte-identical: PASS — re-export 51977B shipped 51977B
- Raw output: `hidden_files/w49/scratch-zh-cn-fanout/gates-es.json`.
  Freeze-gate note: the repro `run.py` writes SVGs into the edition dir
  (absolute OUT paths), so a tool-level freeze reading of the repro dir
  would show 0/8; the authoritative check is the direct sha256
  before/after the repro run: **8/8 identical** (W48 precedent).
- Residual scan: mapped English values 0 remnants in SVGs + .text.md;
  token-level scan 0 English tokens from map old values.

## Artifacts (final)

- Print PDF `Lucerna-VOL6-zh-cn-es.pdf`: 29240299 B, SHA-256
  `ad68a5299671a817eed2ffafb0781c0e4ae795d46f99436d0293bca0f50a9283`
- Web PDF `Lucerna-VOL6-zh-cn-es-web.pdf`: 2843901 B, SHA-256
  `58cf4cb0293798060ad8efbd618a97c32bb25660f62d26a27437363c191cff10`
  (8 pages, real text layer; built with the render lock held)
- `2026-w49-zh-cn-es.text.md`: 54331 B, SHA-256
  `32f779fe448e4431887db1d85a40a3991c1eab9d89aecdb9bf815c056cb89d61` (2122 lines)
- `ABSTRACT.txt`: 297 B, SHA-256
  `6f0f6f3c3b3fa368a6e617f7f26d2d37f1e363900a00616cf77fb12c341ff3cf`
- 8 SVGs in `svg/` (SHA-256 first 8: p1 fb8975bd / p2 d97c9cda /
  p3 c7b3387b / p4 a961bc9a / p5 2dfd838c /
  p6 4595faa5 / p7 c9df5eef / p8 564b3665); 8 cards in `cards/`
- Source core fingerprint: print PDF `Lucerna-VOL6.pdf` 29,246,294 B,
  SHA-256 `d9013d7625b302c0d2c246b7d0492be9c657b5de633882608cdf36359b562420`; web PDF `Lucerna-VOL6-web.pdf`
  2847775 B, SHA-256 `0a4c0cf28aacfe5aa348677170e2542da73cbdeeda0c4ee9fe33af15c875d85c`; text export
  `2026-w49-zh-cn-en.text.md` 51,977 B, SHA-256 `202856d52b6687ed960c9b905e2f93f78e60a4c15e48e22484e7d06f1b84e5fb`.
- With core diff (`diff -rq`, excluding `__pycache__`):
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: 2026-w49-zh-cn-en.text.md
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es: 2026-w49-zh-cn-es.text.md
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/ABSTRACT.txt and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/ABSTRACT.txt differ
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: Lucerna-VOL6-web.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es: Lucerna-VOL6-zh-cn-es-web.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es: Lucerna-VOL6-zh-cn-es.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: Lucerna-VOL6.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn: WEEKLY-KIT.md
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/bslib4.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/bslib4.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p1-touiban.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/cards/p1-touiban.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p2-shenghuo.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/cards/p2-shenghuo.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p3-wenhua.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/cards/p3-wenhua.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p4-tiyu.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/cards/p4-tiyu.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p5-qingnian.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/cards/p5-qingnian.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p6-shendu.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/cards/p6-shendu.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p7-ciyu.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/cards/p7-ciyu.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/cards/p8-ceyan.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/cards/p8-ceyan.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content12.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/content12.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content34.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/content34.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content56.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/content56.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content7.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/content7.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/content8.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/content8.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/render.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/render.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p1-touiban.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/svg/p1-touiban.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p2-shenghuo.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/svg/p2-shenghuo.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p3-wenhua.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/svg/p3-wenhua.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p4-tiyu.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/svg/p4-tiyu.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p5-qingnian.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/svg/p5-qingnian.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p6-shendu.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/svg/p6-shendu.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p7-ciyu.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/svg/p7-ciyu.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-zh-cn/svg/p8-ceyan.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-zh-cn-es/svg/p8-ceyan.svg differ

## Reproduction

- Transform: `tools/venv/bin/python
  hidden_files/w49/scratch-zh-cn-fanout/apply_edition.py es`
  (map-es.json: W48 reuse + fresh-es.json, 177 fresh values).
- Build: `bash hidden_files/w49/scratch-zh-cn-fanout/render_one.sh es`
  (render lock + ≥500 MB available memory; run.py → render.py →
  webpdf.py → export_ed.py → gates.py).
- Export: `tools/venv/bin/python
  hidden_files/w49/scratch-zh-cn-fanout/export_ed.py
  production/2026-w49/2026-w49-zh-cn-es 2026-w49-zh-cn-es`
- Gates: `tools/venv/bin/python
  hidden_files/w49/scratch-zh-cn-fanout/gates.py es`
  (writes `hidden_files/w49/scratch-zh-cn-fanout/gates-es.json`).
- Furniture: footer “Lucerna　简体中文周报 VOL.6　LUCERNA — SEMANAL EN CHINO SIMPLIFICADO”, page line
  “Página {n} de {total}”, gloss prefix “Notas｜”. svglib.py：与核心一致（`_D5_READER = "latin"`，未改）。

## Visual self-check

8 张 cards 逐页目视通过（2026-11-23 21:30 UTC 前后，builder 自查）：
P1 头版：masthead、badge「TEXTO CHINO　EXPLICACIONES EN ESPAÑOL」、头条、日历/数字/即学即练/目录/本周词、名画配图、闪电问答 7–10 均完整，无溢出、无重叠；页脚「Página 1 de 8」。
P2 生活：流感/供暖/艾滋病日三文 + 冬天词语卡 + 练习 11–28，无溢出；页脚「Página 2 de 8」。
P3 文化：真假美猴王 + 12 月电影档 + TO-FILL 栏（西班牙文）+ 练习 29–46；页脚「Página 3 de 8」。
P4 体育：CBA 赛程 + TO-FILL 栏（西班牙文）+ 练习 47–64；页脚「Página 4 de 8」。
P5 青年：P5 框标题「这一周的三个日子　Tres fechas」一行贴合框内，无溢出（boxtitle 0 DEFECT）；练习 65–82；页脚「Página 5 de 8」。
P6 深读：气温距平柱状图三条柱 + 西班牙文图注完整；练习 83–100；页脚「Página 6 de 8」。
P7 词语：B2 栏头已修为「B2　预报与事实　Previsión y hechos」，一行贴合（419.0px < 422.5px）；三栏 + 易错诊所 + 本周句式 + 读者园地（示例信 + VOL.7 顺延披露，西班牙文）+ 本周金句 + 下期预告 VOL.7；页脚「Página 7 de 8」。
P8 测验与答案：A–F 各节 + D 头「Leer, responder」一行贴合；keys flow 止于 2521.8（Flow 模拟值，p8-ceyan.svg 实测末行 #150 基线 y=2506.4 + 行距 = 2521.8，底线 2560，余 38.2px）；答案区 1–150 全数在版，最小字号 9.98pt；页脚「Página 8 de 8」。

## §8 摘要（ABSTRACT.txt，单行，0 个 ASCII 双引号）

> Lucerna Simplified Chinese weekly VOL.6 para hispanohablantes, A2 a B2, 150 ejercicios: ola de frío y gripe en invierno, el Rey Mono vuelve al cine el 5 de diciembre, derbi de la CBA Liaoning contra Guangdong, CET y examen de posgrado — 150 ejercicios con los temas de la semana como material.

## §9 交付状态

- **自查定稿，未推送、未发布**。本版目录：`production/2026-w49/2026-w49-zh-cn-es/`
- 本任务未跑 insert.py、未 lint --write、未 push、未 commit；W43/W45/W46/W47/W48 文件零改动；渲染锁已释放

## 更正 F-CORE-3（2026-12-23）

- P4 正文「2026到2027赛季CBA常规赛，10月16日开打，到2027年6月6日结束」删「常规赛」→「2026到2027赛季CBA，10月16日开打，到2027年6月6日结束」（2027-06-06 为整个赛季末日，常规赛只到 2027-04-07）；Q54 题干「CBA常规赛10月16日开打」→「CBA赛季10月16日开打」，P8 答案 gloss 去掉 regular 限定。答案键「6」不变。content34.py 与 .text.md 同步改。
- 重渲染（scratch 副本构建，渲染锁独占）+ 门禁：TOTAL 150、零 FLOW OVERFLOW / HEAD TOO WIDE；occlusion_audit 0 flags（阳性对照先过）；p8 extract 150/150；web PDF 文字层与 print 版 pdftotext 逐字节一致；P4/P8 渲染图目视无溢出；瘦身网页 PDF 1494026 字节（<5MB，图片 JPEG q80 同尺寸重压）。
