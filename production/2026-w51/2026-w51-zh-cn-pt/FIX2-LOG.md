# FIX2-LOG — 2026-w51-zh-cn-pt (F1 fix, 2026-12-08)

Fix agent for the coordinator-verified F1 defect: the fan-out map had
translated the furniture labels into Portuguese and dropped the Chinese
(text.md: "十个词，一张快照" 0×, "Dez palavras" 1×, "头条" 0×; P7 SVG
B2 head read "Dez palavras"). Consequence: Q110's key 快照 was no longer
derivable from the article prose. No commit, no push, no Discord.
Round-2 re-proofread follows separately (SOP §8).

## Defect (F1 — systematic, not one label)

- **Cause:** the map translated core Chinese labels into Portuguese and
  KEPT the English gloss, e.g. core "头条　Top story" became
  "A notícia principal　Top story". All 8 finished zh-cn siblings do the
  opposite: keep the Chinese label (target language) and translate the
  English gloss into the reader language, e.g. fr "头条　À la une",
  nl (post-fix) "十个词，一张快照　Een beeld".
- **Scope (systematic scan, not one spot):** a line-by-line CJK-loss
  scan of all 5 content files against core-zh-cn (every CJK run present
  in the core line but absent from the edition line; `scratch-fix-zh-cn-pt-f1-dec08/cjk_loss_scan.py`)
  found **117 lost CJK runs**. Every one was adjudicated against the 8
  finished siblings before fixing (see below).
- **Fix (in-map, `scratch-fix-zh-cn-pt-f1-dec08/fix_f1_labels.py`):**
  **89 replacements on 82 lines** across content12/34/56/7/8.py — restore
  the core Chinese segment(s) verbatim, translate the English gloss into
  Portuguese (reusing the map's own Portuguese wording where it
  translated the same meaning). `map.json` in
  `scratch-fanout-zh-cn-pt-dec08/` updated to match (41 entries; see the
  note below on the one sync correction). Coverage: section heads, box
  titles, band titles/subs (incl. "Level" reverted to verbatim — fr/de/
  it/es/nl/ko/ru all keep it), exercise heads, P8 section heads, the
  "答案见第8版" pointers, and the P7 readers'-corner note (`lcn`,
  content7.py:91 — all 8 siblings keep the Chinese note byte-identical
  and translate only the trailing "Editor's note:" sentence).
- **Two heads were too wide after the restore** (`head()` draws without
  wrapping, so this is a real overflow; measured with the edition's own
  `text_w`, sans bold, 422.5px column): the Portuguese glosses were
  shortened the way nl/de/it/es do it — "A2　流行语里的新词　Palavras
  novas" (424.6px) → "A2　流行语里的新词　Neologismos" (400.1px);
  "B2　十个词，一张快照　Uma imagem" (426.3px) → "B2　十个词，一张快照
  Imagem" (367.4px, mirrors nl "Een beeld" / de "Ein Bild"). All other
  restored heads measure ≤ 413.6px.
- **Occurrences after the fix:** text.md "十个词，一张快照" 1×,
  "Dez palavras" 0×, "头条" 1×; SVG text nodes "Dez palavras" 0,
  "Nível A2→B1/B1/B2" 0, "Filmes de Ano Novo" 0. Q110 key 快照 is in the
  P7 head and in the P1–P7 body (see key-in-article below).

## Adjudicated NOT F1 (left as-is, with sibling evidence)

- **content8.py:28 "347万"** (gloss numeral inside the English sentence
  "347万, 40,000 more than 2026."): split precedent — fr/it/es/ru/ja/ko
  keep "347万", de/nl localise it ("3,47 Mio." / "3,47 miljoen"). The pt
  "3,47 milhões, mais 40.000 do que em 2026." follows the de/nl pattern
  and mirrors the sibling line-86 translation the builder's fix3
  already blessed. Not a label; left alone. (This is the 1 remaining
  run in the post-fix CJK-loss scan: 117 → 1.)
- **content12.py:24 masthead badge** (fully Portuguese: "TEXTO EM
  CHINÊS SIMPLIFICADO　EXPLICAÇÕES EM PORTUGUÊS"): required by
  checks.py; the nl F1 precedent explicitly did NOT touch its fully
  Dutch badge. Left alone.
- **Footer** (`bslib4.py:72`): already correct —
  "Lucerna　简体中文周报 VOL.8　简体中文正文　葡萄牙语讲解".
- **Q39 / Q111 / Q112** keys not derivable from article prose: standing
  coordinator adjudication (same three core-inherited questions, same
  class as zh-cn-en round-2 O3; see `2026-w51-zh-cn-it/
  coordinator-adjudication-round2.md` — no adjudication file exists in
  this edition's own directory, the it file records the standing
  decision). NON-BLOCKING observations, not defects. Q112 is absent
  from the core body too; all three answers are in the printed P8 notes.
- **P4 luge photo's right edge crops the banner text ("var…"):** the
  core's own image frame, unchanged by translation (same observation as
  zh-cn-en round 1 and the builder's FIX-LOG).

## Map-sync correction (caught during this fix)

The sync script applied the 89 substring replacements to `map.json`
naively: the "Answers on page 8" entry's new value
("Respostas na página 8") contains its own old string, so the five
identical fix entries appended "　答案见第8版" five times. Caught on
review, corrected to the single correct value
"Respostas na página 8　答案见第8版", and verified 0 map entries still
contain a duplicated "　答案见第8版". The edition content files were
never affected (they were fixed by the line-anchored script, which
asserts exactly one occurrence per line).

## Rebuild (2026-12-08 ~22:56–23:02 UTC)

- `run.py`: rc=0, 0 HEAD TOO WIDE / FLOW OVERFLOW, TOTAL 150
  (A2 60 / B1 64 / B2 26; by page 10/18/18/18/18/18/12/38; by type
  完成句子 69 / 单选 49 / 词汇配对 20 / 完形单选 11 / 写作 1).
  P8 keys flow ends 2506.4 (unchanged from build 4). SVG output
  verified deterministic: a second `run.py` pass reproduces all 8 SVGs
  byte-identically.
- Registry re-dump (`dump_reg_f1.py` in this fix's scratch): 150
  entries, **byte-identical to the build-4 registry** (keys unchanged —
  the fix touched labels only).
- Render (lock waiter protocol, `render_driver_f1.sh` in this fix's
  scratch): driver start 23:00:46Z, memory 1305 MB available (≥500 MB
  gate); lock claimed immediately (previous holder had released);
  `render.py` rc=0 (23:01:59Z), `webpdf.py` rc=0 (23:02:52Z),
  `export_text.py` rc=0 (23:02:52Z); lock released by the driver's own
  trap. No other holder's lock was touched.
- `core-zh-cn` NOT touched (content files mtimes Dec 7; freeze baseline
  rc=0 proves the core still reproduces byte-identically).

## New artifacts (4 SHAs)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-zh-cn-pt.text.md` | 48,147 | `b1d4ae4783441b0329a1d03a25aa7cadf0ae1d96ba784a4c7d741de17b74b8a8` |
| `Lucerna-VOL8.pdf` (print) | 21,621,048 | `d8ec3de1995d9390a7b8fe792cf2f832b6ca7e9eeac9ef365ca20561a14a84c3` |
| `Lucerna-VOL8.web.pdf` (web) | 2,709,231 | `d113985cf5b83f5d0ddfb1890c8f246a416601b16d7134957782307ea720ab03` |
| `ABSTRACT.txt` (unchanged) | 366 | `a6a03c39e3c652d408df6504544dadba90480208cc63c30a8cb6ec433bd801e7` |

Print PDF is 233,619 B larger than build 4 (21,387,429) — restored CJK
label glyphs. Web PDF 2,709,231 B (< 7 MB). Text.md rebuilt from the new
SVGs (48,147 B, 3789 lines).

## Gates re-run on the rebuilt artifacts (all in this fix's scratch)

- **P8 equality** — `tools/p8.py compare` (core P8 vs edition P8):
  **CLEAN**, 150/150, missing=[] extra=[] keydiff=[].
- **Key-in-article** — inherited three-way check: (a) registry vs core
  150/150; (c) 完成句子 68/69 present in text.md, missing only Q112
  (adjudicated). Body-only re-check (P1–P7 sections, excluding the P8
  answers): **68/69, missing only Q112**; Q110 快照 present in the P7
  head and the body. (b) as inherited parses 0 keys (its split logic
  finds no "N. key" parts, so its 150/150 is vacuous) — re-checked
  directly against the printed PDF: **149/149 keys 1–149 present in the
  P8 PDF text**, Q150 open-task pattern ("150." + "Tarefa aberta")
  present.
- **Occlusion** — `tools/occlusion_audit.py`: selftest OK (all 6 planted
  classes fired, clean controls silent); **0 flags**.
- **Boxtitle** — `tools/boxtitle_check.py`: 56 titles, 574 body lines,
  **0 DEFECT, 0 OBSERVE, 0 marginal**.
- **Spill** — `tools/spill_sweep.py`: **0 SPILL**, 98 OBSERVE.
- **Freeze diff** (core → edition, `--strict-cjk`): rc=1, expected —
  added CJK 94 chars, **every one inside the footer furniture set**
  {简体中文正文　葡萄牙语讲解} (verified per added string in
  `freeze-diff-f1.json`); no other added CJK strings. Same adjudicated
  pattern as build 3 (footer furniture + re-segmentation). Full
  (non-strict) diff rc=0.
- **Text layer** — pdftotext print vs web **byte-identical** (45,988 B
  raw; 96,921 B with `-layout`, also identical).
- **P8 baseline** — last content baseline SVG y=2537.12 (PDF
  cross-check 2537.12), footer 2624.0; min font 9.98pt — identical to
  build 4.
- **Abstract** — `ABSTRACT.txt` single line, no ASCII double quotes,
  348 chars, Portuguese, Lucerna + chinês + A2–B2 + 150 exercises,
  real topics (Avengers presale, postgraduate exam, Harbin ice world,
  Chinese cuisine heritage bid, Star Awards).
- **D2 junction gaps** (`gap_measure.py`, fresh cards): 564 spaced
  junctions, 3 below 4px (all 0px). Two are new, both at the P8 band-sub
  '+' junctions (y=168.0) — **裁定 measurement artifact, not a defect**:
  the crop `qc-p8-bandsub.png` shows normal visible spaces around both
  '+' signs; the same '+' construction exists in the core line. The
  third (p8 y=600.3, ' ' -> '120~18') is identical to build 4, a
  core-identical artifact already adjudicated in the build-4 proofread.
- **Leakage scan** — SVG text nodes + text.md + ABSTRACT.txt: TODO /
  FIXME / 2026-w50 / 2026-w49 / "Dez palavras" / "Nível A2→B1/B1/B2" /
  "Filmes de Ano Novo" all **0**. TO-FILL only in the 3 core TO-FILL
  boxes (title + English press instruction, core-identical). VOL.6 /
  VOL.7 only inside the restored `lcn` note (core-identical).
- **Visual check** — all 8 rebuilt cards viewed: restored labels
  present and fitting on every page (P1 头条/贺岁档片单/即学即练/
  数字看本周/本周日历/本期目录/本周词/快讯/闪电问答; P2 生活 band +
  你知道吗/说说你自己/冰雪词语卡; P3 文化 band + 文化小日历/
  截稿前补填; P4 体育 band + 体育小日历/看比赛的中文/读赛程;
  P5 青年 band + 这一周的高频词/考前清单/考试小日历/时间与数字;
  P6 深读 band + 深读要点/读新闻三问/图表读数; P7 词语 band + three
  heads incl. "B2　十个词，一张快照　Imagem" + 易错诊所/本周句式/
  读者园地/本周金句/下期预告; P8 测验与答案 band + A–F heads +
  答案). No overflow, no overlap, no new defect found.

## No new defects

The re-run gates found **no new defects** beyond F1 fixed above.
Nothing else was changed in-map; nothing was silently passed over.

## Note for the coordinator / round-2 proofreader

- `WEEKLY-KIT.md` measurements (print/web PDF size + SHA, text.md SHA)
  still list the build-4 values; the current values are in the table
  above. The KIT was not edited in this fix round.
- Q39 / Q111 / Q112 are adjudicated non-blocking (see above); the
  edition directory holds no `coordinator-adjudication-round2.md` of
  its own — the standing decision is recorded in
  `2026-w51-zh-cn-it/coordinator-adjudication-round2.md`.
- Scratch for this fix:
  `hidden_files/w51/scratch-fix-zh-cn-pt-f1-dec08/` (cjk_loss_scan.py +
  before/after scans, fix_f1_labels.py, sync_map.py, measure_heads.py,
  run-f1.log, gates-f1.log, freeze-diff-f1.json, p8-compare-f1.json,
  registry-f1.json, three_way_check_f1.py + threeway-f1.log,
  render_driver_f1.sh + render-driver-f1.log, print/web-f1.txt,
  gap-f1.log, qc-p8-bandsub.png, svg-sha-*.txt).
