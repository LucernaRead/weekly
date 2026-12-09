# WEEKLY-KIT — 2026-w51-zh-cn-pt

## Spec

- Slug: `2026-w51-zh-cn-pt` — target **zh-cn** (Simplified Chinese),
  reader **pt** (Portuguese, PT-PT: tu-forms, "telemóvel", "BI").
- VOL.8, issue week 2026-12-14–20 (Monday 2026-12-14 to Sunday 2026-12-20).
- Core: `production/2026-w51/core-zh-cn/` (round-3 FINAL, 0 issues).
- 8 pages, 150 exercises. Levels A2 60 / B1 64 / B2 26.
  By page: 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38.
  By type: 完成句子 69 / 单选 49 / 词汇配对 20 / 完形单选 11 / 写作 1.
- P8 answers minimum font: 13.3px = 9.98pt (core identical; SOP target,
  above the 9.75pt floor).

## Contents

- P1 头版 Top story: 《复仇者联盟5》12月16日内地首映，预售票房破1亿元；
  贺岁档；本周日历；目录；本周词 预售；快问快答 Q7–Q10.
- P2 生活 Life: 冰雪大世界开园在即，AI手机；词卡；Q11–Q28.
- P3 文化 Culture: 中餐申遗成功，星光大赏；Q29–Q46.
- P4 体育 Sport: 雪橇世界杯，CBA一周七赛日；Q47–Q64.
- P5 青年 Youth: 考研初试，这个周末；Q65–Q82.
- P6 深度 Deep read (B2): 考研人数：三连降后回升 (347万)；Q83–Q100.
- P7 词语 Language focus: 2026十大流行语 （词元/手搓/××友好型/…）；
  错误门诊；句型；读者角；本周短语；下期预告 VOL.9；Q101–Q112.
- P8 测验与答案 Test & keys: 大测试 Q113–Q150 + 全部答案 (150条，附葡语注释)
  + 写作范文 (150, 132字）.

## TO-FILL (3 — all kept byte-identical as press instructions)

1. P3 — Star Awards results (12月20日海口星光大赏）.
2. P4 — PMGC / PGC champions (esports finals ended Dec 13).
3. P5 — Post-exam reactions (考研初试 12月19–20日之后）.

W50 promises honoured in the core: 考研初试考完了 (P5+P6); 冰雪大世界开园
(P2, date still TBC as of Dec 7); 冬至 teaser only (Dec 22 is VOL.9);
readers' letters + best P8 writing (no real letter arrived; editor's example
+ disclosure, rolls to VOL.9).

## Translation scope

Only the explanation layer was translated into Portuguese; the core layer
(articles, headlines, stems, keys, facts, TO-FILL boxes, captions, model
text) is byte-identical to the core. Precedents: W50 zh-cn-pt, W51 zh-tw-pt.

- English explanation layer (glosses, notes, glosslines, instr, bylines,
  English paras, quotes, error-clinic lines, disclosure, P8 notes) → PT.
- Bilingual "Chinese / English" furniture (section heads, box titles, band
  titles/subs, keys head): Chinese part → PT, English part kept.
- Kept: target Chinese text, exercise type names （单选/完成句子/词汇配对/
  完形单选/写作）, captions, TO-FILL boxes (incl. printed English TO-FILL
  lines), letter text, next-week preview para, model text.
- instr values: "Fill in the blank"/"Fill in" → "Completar";
  "Match the words" → "Relacionar"; "Writing" → "Escrever".
  Gloss prefix "Notes｜" → "Notas｜".
  Footer right "第N版／共8版" → "Página N de 8".
  Footer left → "Lucerna　简体中文周报 VOL.8　简体中文正文　葡萄牙语讲解".
  Badge → "TEXTO EM CHINÊS SIMPLIFICADO　EXPLICAÇÕES EM PORTUGUÊS".
  P8 separator "— Page N —" → "— Página N —".
  P8 keys head right → "Todas as notas em português　✓ = a redação".
- Q150 key "(开放题，范文如下）" kept; only its note translated.
- English glossline numerals rendered in PT form
  ("347万, 40,000 more than 2026." → "3,47 milhões, mais 40.000 do que em
  2026."); stems/keys with 347万 kept elsewhere.
- D2 fix (core-ko's trailing-space run advanced by unkerned width) ported
  into this edition's `svglib.py` (line 529); re-rendered, all CJK↔Latin
  junctions re-measured (see Measurements). D3 NOT ported — no D3 needed.

## Build / repro commands

All with `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
from the edition directory
`/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-pt/`:

```
python run.py            # build SVGs (TOTAL 150, zero warnings)
python render.py         # cards + print PDF (under the render lock)
python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ Lucerna-VOL8.web.pdf
python <scratch>/export_text.py <edition-dir>   # 2026-w51-zh-cn-pt.text.md
```

Render lock: `tools/render.lock.d` + `owner.txt`, 5-s tight polls, never
touch another agent's lock. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-zh-cn-pt-dec08/`
(map.json 274 entries, apply_map.py, fix1.py, fix2.py, fix3.py, gates logs).

Build history: build 1 (8 HEAD TOO WIDE + P8 overflow) → fix1 → build 2
(zero warnings; 8 occlusion + 11 boxtitle regressions) → fix2 → build 3
(all gates green) → fix3 (2 missed English strings) → build 4 (final).

## Measurements (final build 4)

- run.py: TOTAL 150, zero warnings; P8 keys flow ends 2506.4 (core's number).
- Gates (run_gates3.sh): occlusion **0 flags**; boxtitle **0 DEFECT**
  (56 titles, 563 body lines); spill **0 SPILL** (36 boxes, 95 candidates);
  p8 compare **CLEAN** (keydiff=[]); freeze diff `--strict-cjk` rc=1,
  76 added CJK (footer furniture + line-wrap re-segmentation; every added
  CJK char covered by removed strings on all 8 pages after removing the
  footer string — same adjudicated pattern as zh-tw-pt's 29), Latin added
  516.
- Print PDF vs web PDF text layer: byte-identical, 97,674 B (layout).
  Web PDF 2,633,151 B < 7 MB.
- P8 true last baseline (SVG text max y, NOT flow cursor): **y=2537.12**
  ("chinês.", col 3, 13.3px); PDF cross-check 1902.8pt × 1.3333 = 2537.07.
  Footer at y=2624.0; 22.9 units clear of the 2560 content bottom.
  Flow cursor 2506.4 is NOT the baseline.
- Font minima (PyMuPDF, print PDF): whole-doc **9.98pt**, P8 **9.98pt**,
  P8 answers-zone **9.98pt** — matches core's 13.3px.
- Three-way key check: (a) registry keys vs core **150/150**;
  (b) printed keys parsed from the rendered print PDF **150/150** — all
  keys present (23 CJK-key lines differ only by a PDF text-extraction
  space artifact before "—"; Q150 is the open-task pattern:
  core prints "✓Open task — model in section F above", edition prints
  "✓Tarefa aberta — modelo acima, na secção F."); (c) key-in-article
  for 完成句子 **68/69** — Q112 `中式DNA觉醒` is split across SVG runs
  in the .text.md export (`中式`/`DNA`/`觉醒`); present in the article
  and in content7.py:57 identically in core and edition.
- D2 gap measurement: **562 spaced junctions, min 0px, exactly 1 below
  4px** — P8 y=600.3, 17.5pt, run `' '` → `'120~180'`. Verified identical
  in core (same runs, same x positions, byte-identical ink-column profile
  on both cards): the line `滑梯，你想去哈尔滨看什么？写 120~180 字。`
  is byte-identical in core and edition sources; the 0px reading is a
  measurement artifact of the CJK glyph ink filling its advance at the
  run boundary, not an eaten space and not a fan-out regression.
  All other spaced junctions ≥4px. **D3 not needed.**
- Visual: **8/8 cards viewed** (P1–P8 on build 3; P1 + P8 re-viewed on
  build 4 — the only pages fix3 changed; P2–P7 byte-identical inputs).
  No overflow, overlap, truncation, or footer intrusion. P7 attribution
  in-column, tight to the photo. P4 photo right-edge crop is
  core-identical.

## Proofread record

- Core: round-3 FINAL, 0 issues.
- Self proofread: `proofread-round1-self.md` — full read; 2 findings
  (Q71 English note, P1 "Press time" English note), both fixed in fix3
  and re-verified (gates 3 + re-render + re-view). NOT a FINAL
  certification; an independent proofreading round is the coordinator's job.
- Fixes: `FIX-LOG.md` (fix1 head/P8-note shortening, fix2 box-title /
  occlusion, fix3 two missed English strings).

## Files

- `content*.py`, `bslib4.py`, `svglib.py` (D2 ported), `run.py`,
  `render.py`, `render_pdf.py`, `dump_reg.py`, `assets/`
- `svg/` — 8 build-4 SVGs
- `cards/` — 8 build-4 PNGs (1950×2700)
- `Lucerna-VOL8.pdf` — print PDF, 21,387,709 B,
  sha256 `d0110f602640bbe0a220c8c6660dba281eeae9f84db8993a60b6acd77988bd83`
- `Lucerna-VOL8.web.pdf` — web PDF, 2,633,151 B,
  sha256 `a8d9929ea5ff9570e2ca24deb58bb3d4109b7fe39f8cc927d13517b36c646a3c`
- `2026-w51-zh-cn-pt.text.md` — 48,081 B, 3,878 lines,
  sha256 `b97a389889b7970d8d32602c93caf754efa0147625e1a287d9eb25a3ce780c2b`
- `ABSTRACT.txt` — 366 B, single line, Portuguese,
  sha256 `a6a03c39e3c652d408df6504544dadba90480208cc63c30a8cb6ec433bd801e7`
- `WEEKLY-KIT.md` (this file), `FIX-LOG.md`, `proofread-round1-self.md`

## Core SHAs (reference — core untouched)

- Print PDF 21,614,646 B,
  sha256 `937a40407b33cde86aef6f725150940f8a963c721f0356c600bf68b5faa6fd90`
- Web PDF 2,698,510 B,
  sha256 `630ff065d38a42d22e7e3b74f3f19c4d19b1b381b71e68c3e3da52294558a273`
- .text.md 46,462 B,
  sha256 `c0b80c3e19b4aeb04d1791ec073f1b947522eedc8978834dca55102ca86ee52b`
- ABSTRACT.txt
  sha256 `87f9567f32706ba6311a7d4efaacb1d53fab42051382afb71d1b0b8e1cc9c6f1`
