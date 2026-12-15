# WEEKLY KIT — The Lucerna 英语周报 VOL.9 · 简体中文讲解 (en-zh-cn)

- Target en, reader native zh-cn, slug 2026-w52-en-zh-cn, week 2026-12-21–2026-12-27,
VOL.9, 8 pages, A2–B2, 150 exercises (by page 10/17/18/18/18/18/12/39; A2 60 / B1 68 /
B2 22; types 选择题 45, 完成句子 33, 词语配对 20, 改写 16, 补全金句 8, 完形填空 8,
读图表 6, 对话 5, 改正错误 4, 换个说法 4, 写作 1). P8 model text 90 words.
- Fan-out of core-en (FINAL, proofread-round3-independent.md, whole round zero findings).
Core four SHA recomputed at takeover, all match: text
0702756b7cf4418dfeab9ecb0c56eaefc08895d8bf378987cf8bc659cd68b92b (55,236 B); print
cdeebdc794403d52300f8b0656f23dc3b3ef601694216250f323bf26bd1196de (802,322 B); web
90f8080cc02392cb4fd13b3d2f36fd5057a5e6d59241170b0b2a6353d803af8c (352,405 B); ABSTRACT
73979a9c80d230695a3e69ac2bb3b2b5415763cab523e45122f11e238a434ff3 (439 B).
- Takeover: predecessor builder was drained after translation + gates (cards/PDFs/KIT
missing). This builder verified its work (run.py re-run, 8 SVGs byte-identical to
predecessor's), rendered, compressed, viewed 8 cards, wrote this KIT. No re-translation.
- English body frozen (Boxing Day England/Australia/New Zealand/Canada, no US lead);
only the explanation layer is Simplified Chinese, native-written (map.json 163 entries,
count-verified two-phase apply; note strings also occurring in frozen English text were
anchored to exact quoted literals). Qualifiers kept throughout (约/练习数据/不是真实的
搜索次数）, person consistent （你）, golden sentences + attributions, AND YOU prompt,
Readers' Corner promise + disclosure, VOL.10 preview all in Chinese layer as scoped.
- TO-FILL: 7 markers verbatim — P1, P1, P3,
P4, P4, P5, P5.
Grep: text.md 7, pdftotext print 7. No answer depends on them.
- Registry vs core: 150/150 match on (page, level, key); keydiff=[].
- svglib.py: _D5_READER="cjk", SC faces, -kern CJK measurement + Chinese kinsoku ported
from W52 fr-zh-cn; core D1/D2 leading/trailing-space fixes kept.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-en-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py # TOTAL 150, zero warnings
# render under render.lock.d atomic claim + memory gate (available >= 500 MB),
# release only own lock (scratch render_takeover.py):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py # cards/ + print PDF (raw)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py <print-raw> <print-q80> --quality 80
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> The-Lucerna-VOL9-en-zh-cn.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py <web-raw> The-Lucerna-VOL9-en-zh-cn.web.pdf --quality 80
```
Never edit the Python build sources with muse.write/edit — exec Python replacements only.
Translation map + gates logs: scratch-fanout-en-zh-cn/ (map.json, apply_map.py,
export_text_fanout.py, freeze-*.log, p8-compare.log, occlusion.log, boxtitle.log,
spill.log, render-takeover.log, render_diff.py). text.md first line: masthead + VOL.9 +
theme in Simplified Chinese. ABSTRACT.txt Simplified Chinese, single line, no ASCII
double quotes.

## Measurements (final build, 2026-12-15)
- run.py: TOTAL 150, MODEL 90 words, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings;
re-run at takeover reproduced all 8 SVGs byte-identical. Flow ends: P1-headline
1828/1828; P1-quiz 2517/2560; P8-battery 1269/1555; P8-keys 2512/2560 (footer rule
y=2596). P8 answer min font 11.25pt (PyMuPDF; p1–p5/p7 11.62, p6 12.75); P8 last
content bbox bottom 1971.7pt / 2025pt.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity intact. freeze.py
diff core→edition: added CJK 1,979 chars (Simplified Chinese explanation layer);
removed strings verified item by item as explanation layer/furniture/captions/rewrap
fragments only — no article text, stem, headline or key removed.
- p8.py compare vs core: CLEAN, noted set 75/150 = core 75, missing=[], extra_count=0,
uncertain=[], keydiff=[]. Eight answer notes lengthened past the 12-character print
threshold so the printed note set equals the core set exactly.
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags. boxtitle_check.py:
22 titles, 242 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal. spill_sweep.py: 36 boxes,
151 candidates, 0 SPILL, 151 OBSERVE.
- pdftotext print vs web byte-identical (45,047 B each, sha256 527a6c96…), also identical
to raw print/web text — compression did not touch the text layer.
- Print PDF 939,566 B (<1 MB): raw 5,843,461 B → flate q80 2,246,622 B → font_dedup
(Noto Sans/Serif CJK SC subsets merged) 939,566 B; render mean-abs-diff worst page
0.000187 (≤0.0005 at q80).
- Web PDF 667,992 B: raw 1,584,634 B → flate q80 667,992 B; render diff worst page
0.000293 (≤0.0005 at q80, no q85 needed).
- pdfinfo: both PDFs 8 pages, 1462.5 x 2025 pts.
- pdffonts: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC embedded subsets
(reader layer SC face, Latin in Newsreader; web = Lucerna* renamed subsets); all
emb/sub/uni yes; no tofu on cards. CJK↔Latin junctions checked on all 8 cards: no
negative gaps, no space-gluing anomalies beyond the masthead VOL. line.
- Golden sentences: all 8 occur exactly twice in text export (article + P7 list),
attributions 第1/2/3/3/4/5/6/1版. Weekdays verified with date -d (Europe/London):
21 Mon, 22 Tue, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu, Jan 3 Sun, Jan 5 Tue.
- 8 cards viewed at takeover: masthead/kicker/badge fit （英语正文 简体中文讲解 pairing
visible P1, footer pairing every page), Chinese glosses/captions/notes clean, box
titles aligned, box right edges inside page, no overflow/overlap/footer intrusion,
P8 keys end above footer rule, images correct (Sydney, Stonehenge, Rialto Montreal,
Wembley 1923, Alexandra Palace, Johnson).
- Render lock: claimed 2026-12-15T13:34:36Z after long contention (~60 pollers),
available 1,093 MB ≥ 500 MB; render+webpdf+flate+font_dedup in one claim, own lock
released. Earlier claims by other builders not touched, except one incident: at
11:33Z this builder removed a >30-min dead-pid stale lock (ja-pt, pid 2645) but another
builder had already replaced it seconds earlier (tofill-sweep w50-ru-de), so that fresh
lock was removed in error; es-ru claimed immediately after. Reported to coordinator.

## Files & SHA256
- 2026-w52-en-zh-cn.text.md — 55,200 B — c3e8e93413f8b86defa240613be550ee7b96787d2527c973cbabe56ef029976e
- The-Lucerna-VOL9-en-zh-cn.pdf — 939,566 B — a104685054fbcca5cfddb3b96d0e43b708bbd1287ecf2af6667cdcc0d8148ae6
- The-Lucerna-VOL9-en-zh-cn.web.pdf — 667,992 B — f347f7454f7dee3a7ba1a9ab45a0905ea0d529d0b0e0db3cb7afb9531af155d4
- ABSTRACT.txt — 411 B — b99582c031edc4f21dd47e1fd7459923138b8909fb06b916312db0de98f498d4

## Proofread
proofread-round1.md: builder self-check (not FINAL), plus takeover card/PDF inspection
recorded above. Awaiting independent proofread. No insert, no commit, no push,
index.json untouched, weekly-direct untouched.
