# WEEKLY KIT — The Lucerna 英語週報 VOL.10 · 繁體中文講解 (en-zh-tw)

- Target en, reader native zh-tw, slug 2026-w53-en-zh-tw, week 2026-12-28–2027-01-03,
VOL.10, 8 pages, A2–B2, 150 exercises (by page 10/17/18/18/18/18/12/39; A2 60 / B1 68 /
B2 22; types 選擇題 45, 完成句子 33, 詞語配對 20, 改寫 16, 補全金句 8, 完形填空 8,
讀圖表 6, 對話 5, 改正錯誤 4, 換個說法 4, 寫作 1). P8 model text 94 words.
- Fan-out of core-en (FINAL, independent round 6 zero problems). Core four SHA recomputed
before building, all match: text b3017ca033cb22ccaeb0e59f5b992ed4a7b33e01677950deab3a9e3f8852bb7a
(52,945 B); print eeff342733a754232d8f0cfebf7b26e3a52a5b651ffc0d3813238982a5a1d4f5 (805,937 B);
web b35354524bed46964e15b531fb5b1aca67c1bf5b4774795b21cba756af4d4432 (355,971 B);
ABSTRACT 9b8e281abf634a431165a3a0992ea775e7d008ba4f4da4d39189f23fec7f3b45 (467 B).
- English body frozen verbatim; only the explanation layer is Traditional Chinese,
native-written in Taiwan usage from the English core (not converted from the Simplified
edition): map.json 187 entries / 334 replacements, count-verified two-phase apply, plus
5 answer notes lengthened past the 12-character print threshold so the P8 printed-note
set equals the core set exactly. Qualifiers kept throughout （約在清晨5:46 / 至少60小時 /
近十分之九 / 練習資料不是真實搜尋次數 / 授勳數字來自2026年名單，該名單於2025年12月公布 /
約1772年繪 / 截稿時）, person consistent （你）, golden sentences + attributions
（出自本期第N版）, AND YOU prompt, Readers' Corner promise + disclosure, P8 writing
prompt all in the Traditional Chinese layer as scoped. Kept in English (W52 en-zh-tw /
W53 en-zh-cn precedent): furniture headings, section heads, bylines, contents list, P7
teaching paragraphs, example letter text, model text, TO-FILL boxes, chart labels,
match right-hand definitions, credit lines verbatim, arrow/match answer notes
(language-neutral). Q150 key translated （開放題——見寫作框；範文在框內， W52 en-zh-tw
precedent), hence p8 keydiff=[150].
- Excerpt for insert (verbatim from published donor en-de frontmatter, exercises=150):
"On Thursday, December 31, four cities count down to midnight. Auckland goes first: lights
on the Sky Tower from 9 p.m., then fireworks at midnight, in summer."
- TO-FILL: 8 boxes verbatim T1–T8 (P1 T1/T2, P1 T7, P3 T2, P4 T1, P4 T6/T7, P4 T3/T4,
P5 T5, P6 T8). Grep: text.md 8, pdftotext print 8. No answer depends on them.
- Registry vs core: 150/150, page/level distribution identical; p8 keydiff=[150] only.
- svglib.py: ported from W53 en-ja (-kern measurement, Latin→CJK junction pad, kinsoku
machinery, D2 trailing-space fix kept), TC faces only (Noto Serif/Sans CJK TC, index 3),
_D5_READER="cjk", Chinese kinsoku set. SVG families: Newsreader, UnifrakturMaguntia,
Noto Serif/Sans CJK TC only. pdffonts print+web: TC subsets only, no SC/JP/KR face,
all emb/sub/uni yes. All 463 CJK characters in the SVGs are in both TC cmaps
(non-TC hanzi 0); simplified-character probe {} in text.md and ABSTRACT.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-en-zh-tw
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py # TOTAL 150, MODEL 94, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
# render under render.lock.d atomic claim + memory gate (available >= 500 MB),
# release only own lock (scratch render_driver.sh):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py # cards/ + print PDF (raw)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py <print-raw> <print-q80> --quality 80
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> The-Lucerna-VOL10-en-zh-tw.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py <web-raw> The-Lucerna-VOL10-en-zh-tw.web.pdf --quality 80
```
Never edit the Python build sources with muse.write/edit — exec Python replacements only.
Translation map + gates logs: scratch-fanout-en-zh-tw/ (port.py, make_map.py, map.json,
apply_map.py, export_text.py, qc_checks.py, qc/, render_driver.sh). text.md first line:
masthead + VOL.10 + theme in Traditional Chinese. Exporter (W53 en-zh-cn clean method)
filters build-log lines (P1–P7 saved / P8 TOTAL / MODEL), flow tags, font names, colours,
anchors and wrap fragments, renders the P8 cloze/dialogue stems with registry numbers
(112–119 / 145–149 + 級別：145–149 [A2]), emits the 8 golden-sentence attributions and
keeps contents p.2–p.8 refs + level badges, and skips the P8 answer-table code constants:
internal-semantics grep 0. ABSTRACT.txt Traditional Chinese, single line, no ASCII
double quotes, framework: date + topics + The Lucerna 英語週報 VOL.10 + A2–B2分級 +
150道以本週話題為素材的練習 + 繁體中文講解 + 學英語 + 答案在第8版.

## Measurements (final build, 2026-12-22)
- run.py: TOTAL 150, MODEL 94 words, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
Flow ends: P1-headline 1756/1828; P1-clocks 2195/2300; P1-quiz 2487/2560;
P2-feature col2 1303/1500; P2-ex col3 2104/2560; P3-main 2273; P4-main 2239;
P5-main 2396; P6-main 2496; P7-main 2367; P8-battery 1476/1555; P8-keys 2493/2560
(footer rule y=2596). P8 answer min font 11.25pt (PyMuPDF; whole-doc min also 11.25pt);
P8 last baseline y=1919.09pt / 2025pt, clear of the footer.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity intact.
freeze.py diff core→edition: added CJK 2,134 chars (Traditional Chinese explanation
layer); removed strings verified as explanation layer/furniture/captions/rewrap
fragments only — no article text, stem, headline or key removed (long removed strings
audited item by item).
- p8.py compare vs core: CLEAN, noted set 73/150 = core 73, missing=[], extra_count=0,
uncertain=[], keydiff=[150] (translated Q150 key, W52 precedent).
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags. boxtitle_check.py:
29 titles, 293 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal. spill_sweep.py: 45 boxes,
206 candidates, 0 SPILL, 206 OBSERVE. Kinsoku line-start/end flags 0 (line-level
reconstruction of SVG text runs).
- pdftotext print vs web byte-identical (50,964 B each); compression did not touch the
text layer. Print PDF 1,039,315 B: raw 5,951,221 B → flate q80 → font_dedup (Noto
Sans/Serif CJK TC subsets merged); render mean-abs-diff worst page 0.000304
(≤0.0005 at q80). Web PDF 780,391 B: raw 1,682,916 B → flate q80, render diff worst
0.000294 (≤0.0005).
- pdfinfo: both PDFs 8 pages, 1462.5 x 2025 pts.
- Golden sentences: all 8 occur exactly twice in text export (article + P7 list),
attributions 第1/2/3/4/5/6/1/3版. Weekdays verified with date -d (Europe/London):
Dec 21 Mon, 25 Fri, 26 Sat, 28 Mon, 29 Tue, 30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun,
4 Mon, 5 Tue. Simplified-character probe: none. US-news framing: none.
- 8 cards viewed: masthead/kicker/badge fit （英語正文　繁體中文講解 pairing visible P1,
footer pairing every page), Traditional Chinese glosses/captions/notes clean, no
overflow/overlap/footer intrusion, CJK↔Latin junctions clean, P8 keys end above the
footer rule, images correct (Sky Tower Auckland, English Bay postcard, Edinburgh Castle,
Alexandra Palace, Sydney summer sky with bridge at edge, Samuel Johnson).
- Render lock: claimed 2026-12-22T10:49Z with 0 waits, available 1,257 MB ≥ 500 MB,
owner.txt verified as this builder before render and before release, own lock released;
second claim for the P8 note-length fix likewise (available 1,577 MB). No other agent's
lock touched.

## Files & SHA256
- 2026-w53-en-zh-tw.text.md — 62,094 B — d398b3e7d676380e531559e315830ed02ec813b218ae8b0e33d5dbca9099709d
- The-Lucerna-VOL10-en-zh-tw.pdf — 1,039,315 B — bb27206bf295da0ae8ec7604fdbefe6a7c572bf0b6de489bd24de7d2b860fc4b
- The-Lucerna-VOL10-en-zh-tw.web.pdf — 780,391 B — 17d6440e1b50d8791362a3f0843611f16bd5bcd055723f2d774ef0e8d6e1ddff
- ABSTRACT.txt — 518 B — 4049dec3ceaadfdbedfa76744e625af88bb9f4cf20c1f5c63512aa42c1ce37a7

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofreading.
No insert, no commit, no push, index.json untouched, weekly-direct untouched.
