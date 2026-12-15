# WEEKLY-KIT — 2026-w52-de-zh-tw (Die Lucerna VOL.9)

Target German, reader Traditional Chinese. Week 2026-12-21–2026-12-27.
Lead: Deutschland singt im Stadion. Built by fanout builder from core-de;
explanation layer authored natively in Traditional Chinese (Taiwan usage)
directly from the German core — not converted from Simplified, no OpenCC.
Not inserted/committed/pushed; awaiting independent proofread.

## Core (core-de FINAL, verified on disk)
- text `e27a13ed94e0345bae5d9cda3cc24cf24700fd57c593828e15cc60acea6688b3` 44,627B
- print `bd8ed9bc25dba0986ffa5af7bb1018a936f36d15c6c0adde4d206ef83833011a` 602,160B
- web `bdc708144bc23037cc1ee97a1b94b7b764a1b00280e4288c34c5f30a78527974` 312,986B
- ABSTRACT `4ba68580fa49c55ec44aacae436c970ce7bb1a26896cddce09bf80562f92cb71` 295B

## Edition deliverables (measured)
- text `b3c11df1c1d9667159a08b106e2f73e1c59280051f4af4563af95f3577111f85` 44,326B (`2026-w52-de-zh-tw.text.md`, 2,186 lines)
- print `ce162f83f034b642ee4197ec98bb176d3439be7c629efa3b5f741e5df8aecd8d` 869,323B (`Die-Lucerna-VOL9-de-zh-tw.pdf`, 8 pages)
- web `b1dbc8bb3bc8849995c36a82f772debe01e2217f16e294ff90f94882376e6429` 615,792B (`Die-Lucerna-VOL9-de-zh-tw.web.pdf`, 8 pages, text layer)
- ABSTRACT `2907b84dfe2db97a7edeb444368a5e3c9c1b81c80aa9cc2ea0d676303c7493ae` 411B (single line Traditional, no ASCII double quote)
- Sources content12/34/56/7/8.py + bslib4.py, assets/, 8 SVG, 8 cards,
  proofread-round1.md, SYNC-LOG.md, this KIT.

## Exercises (measured, registry vs core identical page/level/key 150/150)
TOTAL 150; by page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38};
levels A2 69 / B1 68 / B2 13; types 完形填空 55 / 選擇題 52 / 造句 13 /
詞語配對 12 / 判斷對錯 8 / 對話 5 / 改寫 4 / 寫作 1.
92 answer notes translated; pure-fact notes kept. Q150 key kept frozen
`offene Aufgabe` (note 自由評分） so keydiff is empty.

## Translation scope
Map 195 entries / 410 literal replacements (scratch map.json, exact-count
two-phase apply): furniture, footer/pageline, masthead badge
德語正文　繁體中文講解 — 給繁體中文讀者的版本， band subtitles, bridges/
instructions, gloss boxes （譯註｜), vocab second parts, 你呢？ boxes,
答案見第8版， type/instruction labels, P7 intro, toolbox after `=`,
reader-letter label/defer/invite, word-of-week, phrase second elements +
第N版 tags, clinic notes + 錯誤/正確， P8 band/選項：/MUSTER 範文（100詞）/
ANTWORTEN header/page separators, explanatory answer notes (reader number
formats: 4.60歐元， 3,539歐元， 36.5%, 5560億歐元； Grundform=原形；
geheim=誰投了什麼票，沒有人可以知道； Pfand=cup deposit refundable).
Frozen verbatim: German articles, stems/options, keys, MUSTER, captions,
box titles/items, chart/table rows, P7 lessons/examples, clinic sentences,
reader-letter body, teaser, P8 prompt, column heads.
TC font faces only (Noto Serif/Sans CJK TC in svglib, `_tc_index`,
`_D5_READER="cjk"`); pdffonts print+web: CJK tc faces only, no SC/JP/KR.

## TO-FILL (10, verbatim, nothing invented)
1 Bundesrat 18 Dec (P6); 2 Handball-EM 20 Dec (P4); 3 Bundesliga MD14
20 Dec (P4); 4 Darts 19./23. Dec (P4); 5 Sportler des Jahres 20 Dec (P4);
6 Deutschland singt attendance 23 Dec (P1); 7 Heiligabend weather 24 Dec
(P2); 8 Jumanji/Dunesday box office 28 Dec (P3); 9 Christmas chart #1
28 Dec (P5); 10 real reader letters before VOL.10 (P7, marker wraps in
text export).

## Gates (all rc=0, logs in scratch-fanout-de-zh-tw/)
- run.py TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE. Flow ends: P1-headline
  1841 (nominal 1828, as core, clear of rule 1844), P1-advent 2226/2300,
  P1-quiz 2486/2560, P2-ex 2275/2560, P3-ex 2141/2560, P4-main 850/1080,
  P4-ex 2347/2560, P5-main 993/1080, P5-ex 2132/2560, P6-main 1030/1080,
  P6-ex 2171/2560, P7 col3 1395.5, P8-battery 1227/1555, P8-keys 2248/2560.
- verify.py rc=0: numbering continuous, SVGs byte-identical after run,
  SOP 1.1 style audit True, P7 verbatim phrases ≥2, forbidden Simplified
  probes none, CJK all 8 pages, footer+pageline 8/8, badge present,
  MUSTER 100 words, P8 min font 13.0 units = 9.75pt.
- freeze baseline: 8/8 core SVGs byte-identical. freeze diff rc=0:
  added CJK 2,168 chars, added Latin 230 strings (reader layer).
- p8 compare CLEAN: core 150 noted, edition 150 noted, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit: selftest OK, 0 flags. boxtitle_check: 30 titles,
  291 body lines, 0 DEFECT/0 OBSERVE/0 marginal. spill_sweep: 32 boxes,
  99 candidates, 0 SPILL, 99 OBSERVE.
- pdftotext byte-identical: print-fat = print-final = web-raw = web-final
  (sha256 3df85df4… of extracted text).
- Render diff (50dpi gray, mean abs/255): print fat→final max 0.000013;
  web raw→final max 0.000194 — both ≤0.0005 at q80 (q85 not needed).
- P8 deepest text baseline y=2624.0 (SVG units); P8 min font 9.75pt.
- Cards P1–P8 visually inspected; two defects found/fixed (P6 DIE ZAHLEN
  label restored to "44 von 83"; byline Latin–CJK spacing), rebuilt and
  re-rendered. See proofread-round1.md.

## Build / repro
Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
dump_reg.py → verify.py → render.py (under render lock) →
tools/webpdf.py → tools/flate_to_jpeg.py --quality 80 (print+web) →
tools/font_dedup.py (print slim→869,323B; web slim→615,792B; q80 both, web render diff max 0.000194 ≤0.0005).
Render lock claims: 2026-12-14T23:40:14Z (avail 766MB, first cards/print),
2026-12-15T01:41:58Z (re-render after fixes; webpdf killed by exec
timeout), 2026-12-15T01:59:50Z avail 966MB (webpdf+flate, background).
Own lock released each time; others' locks never touched (one dead-holder
lock aged out/was cleared by its owner side).

## Known shortfalls
P8 answer font at 9.75pt floor (as core). P1 headline flow 1841 vs nominal
1828 (as core, visually clear). 10 TO-FILL results pending by press date.

## Fix round (PROOFREAD-R2 NOT FINAL, 2026-12-15)
Two P7 Traditional Chinese explanation wordings fixed in content7.py only;
German core frozen: intro 這一版屬於語言 → 這一版專講語言; clinic note
所以工資是上升 → 所以最低工資上升. Same-class sweep: 屬於 only that one
hit edition-wide; 是+上升/下降 only the clinic gloss definitions
(sinken 是下降，steigen 是上升， correct); no other copula-verb or
gehört mistranslation in the explanation layer; frozen German gehört/
steigt sentences untouched. Clean rebuild: SVG + text re-export
(2,186 lines), old cards/PDFs deleted, 8 cards + print + web re-rendered
under render lock claimed 2026-12-15T05:42:08Z (avail 1472MB, own lock
released). Gates re-run rc=0: TOTAL 150 no overflow warnings, verify.py,
occlusion 0 flags (0 NEW vs core), boxtitle 30/291 0 DEFECT/0 OBSERVE,
spill 32 boxes 0 SPILL/99 OBSERVE, p8 compare CLEAN 150=150 note-set
equal keydiff=[], pdftotext print=web byte-identical 44,972B
(sha256 8c94a7f0…), TO-FILL 1–10 each once, TC font faces only
(no SC/JP/KR), web q80 render diff max 0.000194. See FIX-R2.md.
Awaiting fresh independent proofread round for FINAL.
