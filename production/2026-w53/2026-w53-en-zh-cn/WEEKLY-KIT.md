# WEEKLY KIT — The Lucerna 英语周报 VOL.10 · 简体中文讲解 (en-zh-cn)

- Target en, reader native zh-cn, slug 2026-w53-en-zh-cn, week 2026-12-28–2027-01-03,
VOL.10, 8 pages, A2–B2, 150 exercises (by page 10/17/18/18/18/18/12/39; A2 60 / B1 68 /
B2 22; types 选择题 45, 完成句子 33, 词语配对 20, 改写 16, 补全金句 8, 完形填空 8,
读图表 6, 对话 5, 改正错误 4, 换个说法 4, 写作 1). P8 model text 94 words.
- Fan-out of core-en (FINAL, independent round 6 zero problems). Core four SHA recomputed
before building, all match: text b3017ca033cb22ccaeb0e59f5b992ed4a7b33e01677950deab3a9e3f8852bb7a
(52,945 B); print eeff342733a754232d8f0cfebf7b26e3a52a5b651ffc0d3813238982a5a1d4f5 (805,937 B);
web b35354524bed46964e15b531fb5b1aca67c1bf5b4774795b21cba756af4d4432 (355,971 B);
ABSTRACT 9b8e281abf634a431165a3a0992ea775e7d008ba4f4da4d39189f23fec7f3b45 (467 B).
- English body frozen verbatim; only the explanation layer is Simplified Chinese,
native-written (map.json 193 entries / 340 replacements, count-verified two-phase apply;
plus 3 length fixes so the P8 printed-note set equals the core set exactly, 1 bridge
shortened to avoid an orphan line, cloze Q112 note and the P8 writing prompt translated).
Qualifiers kept throughout (约5:46 / 至少60小时 / 近十分之九 / 练习数据不是真实的搜索次数 /
2026年名单 / 截稿时未公布), person consistent （你）, golden sentences + attributions
（出自本期第N版）, AND YOU prompt, Readers' Corner promise + disclosure, VOL.11 preview
all in the Chinese layer as scoped. Kept in English (W52 en-zh-cn / W53 en-de precedent):
furniture headings, section heads, bylines, contents list, P7 teaching paragraphs, example
letter text, model text, TO-FILL boxes, chart labels, match right-hand definitions,
credit lines verbatim, arrow/match answer notes (language-neutral), Q150 key.
- Excerpt for insert (verbatim from published donor en-de/en-es frontmatter, exercises=150):
"On Thursday, December 31, four cities count down to midnight. Auckland goes first: lights
on the Sky Tower from 9 p.m., then fireworks at midnight, in summer."
- TO-FILL: 8 boxes verbatim T1–T8 (P1 T1/T2, P1 T7, P3 T2, P4 T1, P4 T6/T7, P4 T3/T4,
P5 T5, P6 T8). Grep: text.md 8, pdftotext print 8. No answer depends on them.
- Registry vs core: 150/150 match on (page, level, key); p8 keydiff=[].
- svglib.py: _D5_READER="cjk", SC faces only (Noto Serif/Sans CJK SC), -kern measurement,
Chinese kinsoku set and Latin→CJK junction pad ported from W53 en-ja / W52 en-zh-cn;
core D2 trailing-space fix kept. pdffonts: Newsreader + UnifrakturMaguntia + Noto
Sans/Serif CJK SC subsets only, no TC/JP/KR face; all emb/sub/uni yes.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-en-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py # TOTAL 150, MODEL 94, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
# render under render.lock.d atomic claim + memory gate (available >= 500 MB),
# release only own lock (scratch render_driver.sh):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py # cards/ + print PDF (raw)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py <print-raw> <print-q80> --quality 80
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> The-Lucerna-VOL10-en-zh-cn.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py <web-raw> The-Lucerna-VOL10-en-zh-cn.web.pdf --quality 80
```
Never edit the Python build sources with muse.write/edit — exec Python replacements only.
Translation map + gates logs: scratch-fanout-en-zh-cn/ (make_map.py, map.json, apply_map.py,
export_text.py, freeze-*.log, p8-compare.log, occlusion.log, boxtitle.log, spill.log,
render_driver.sh). text.md first line: masthead + VOL.10 + theme in Simplified Chinese.
Exporter filters build-log lines (P1–P7 saved / P8 TOTAL), flow tags, font names, colours,
anchors and wrap fragments: internal-semantics grep 0. ABSTRACT.txt Simplified Chinese,
single line, no ASCII double quotes.

## Measurements (final build, 2026-12-22)
- run.py: TOTAL 150, MODEL 94 words, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
Flow ends: P1-headline 1756/1828; P1-clocks 2195/2300; P1-quiz 2487/2560;
P2-feature col2 1303/1500; P2-ex col3 2075/2560; P3-main 2273; P4-main 2239;
P5-main 2396; P6-main 2496; P7-main 2334; P8-battery 1411/1555; P8-keys 2532/2560
(footer rule y=2596). P8 answer min font 11.25pt (PyMuPDF; whole-doc min also 11.25pt);
P8 last baseline y=1919.09pt / 2025pt, clear of footer.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity intact.
freeze.py diff core→edition: added CJK 2,156 chars (Simplified Chinese explanation
layer); removed strings verified as explanation layer/furniture/captions/rewrap
fragments only — no article text, stem, headline or key removed (long removed strings
audited item by item).
- p8.py compare vs core: CLEAN, noted set 73/150 = core 73, missing=[], extra_count=0,
uncertain=[], keydiff=[]. Chinese notes lengthened past the 12-character print threshold
where the core note is bare, so the printed set equals the core set exactly.
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags. boxtitle_check.py:
29 titles, 297 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal. spill_sweep.py: 45 boxes,
204 candidates, 0 SPILL, 204 OBSERVE.
- pdftotext print vs web byte-identical (50,863 B each); compression did not touch the
text layer. Print PDF 941,634 B (<1 MB): raw → flate q80 → font_dedup (Noto Sans/Serif
CJK SC subsets merged); render mean-abs-diff worst page 0.000102 (≤0.0005 at q80).
Web PDF 711,339 B: flate q80, render diff worst 0.000293 (≤0.0005).
- pdfinfo: both PDFs 8 pages, 1462.5 x 2025 pts.
- Golden sentences: all 8 occur exactly twice in text export (article + P7 list),
attributions 第1/2/3/4/5/6/1/3版. Weekdays verified with date -d (Europe/London):
Dec 21 Mon, 25 Fri, 26 Sat, 28 Mon, 29 Tue, 30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun,
4 Mon, 5 Tue. Adjacent duplicate words: none. Traditional-character scan: none.
- 8 cards viewed: masthead/kicker/badge fit （英语正文 简体中文讲解 pairing visible P1,
footer pairing every page), Chinese glosses/captions/notes clean, no overflow/overlap/
footer intrusion, CJK↔Latin junctions clean (no negative gaps), P8 keys end above the
footer rule, images correct (Sky Tower Auckland, English Bay postcard, Edinburgh Castle,
Alexandra Palace, Sydney summer sky with bridge at edge, Samuel Johnson).
- Render lock: claimed 2026-12-22T09:29Z with 0 waits, available 1,470 MB ≥ 500 MB,
owner.txt verified as this builder before render and before release, own lock released;
second claim for the P2 bridge fix likewise. No other agent's lock touched.

## Files & SHA256
- 2026-w53-en-zh-cn.text.md — 61,921 B — f8842327d6542e47878381e16f4aad3e932cb6e0eb68a83cb6a095b327c4be44
- The-Lucerna-VOL10-en-zh-cn.pdf — 941,634 B — 4bf3fec7ebde9be5deb6d7ac4dede8d2e7326b93c9cf304be563f6eab9377f18
- The-Lucerna-VOL10-en-zh-cn.web.pdf — 711,339 B — fcbc43d5f8bfce8ba1947fdae36c7a4cb75a8ca54aad9f544c5fe08871031c38
- ABSTRACT.txt — 495 B — 37924802da466d0807aeb4d28e8ec7b42ccecfa64f0819df1f389f9da2d9061d

## FIX log
2026-12-22 fix round (independent round 2 NOT FINAL, 5 defects, all export/note layer):
exporter (scratch export_text.py) now renders the P8 cloze/dialogue f-string stems with
registry numbers (112–119 / 145–149 + 等级：145–149 [A2]), emits the 8 golden-sentence
attributions （出自本期第1/2/3/4/5/6/1/3版） and drops the stray "P", keeps contents
p.2–p.8 refs + level badges, and skips the P8 answer-table code constants (field-name
residue page/n/key/type/改正错误/读图表 gone). Q33/Q49 notes translated in content34.py
（伦敦游行在1月1日下午1点开始 / 飞镖决赛在1月3日星期日举行， both >12 chars so the P8
printed-note set is unchanged). English body untouched; rebuilt SVGs 8/8 byte-identical,
so print/web PDF + ABSTRACT not re-rendered and their SHA above are unchanged (recomputed).
Gates re-run: internal-semantics classes 0, freeze baseline 8/8 + diff added CJK 2,156
(same as before), p8 compare CLEAN (73=73, keydiff=[]), occlusion 0 flags, registry vs
text.md answers 150/150.

## Proofread
proofread-round1.md: builder self-check (not FINAL). proofread-round2-independent.md:
NOT FINAL, 5 export/note-layer defects — all fixed 2026-12-22 (see FIX log), awaiting
independent re-proof.
No insert, no commit, no push, index.json untouched, weekly-direct untouched.
