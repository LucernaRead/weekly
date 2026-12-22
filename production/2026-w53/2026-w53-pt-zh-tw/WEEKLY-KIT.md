# WEEKLY-KIT — A Lucerna · 葡萄牙語週報 VOL.10 · 繁體中文講解 (pt-zh-tw)

- Target pt, reader native zh-tw, slug 2026-w53-pt-zh-tw, week
  2026-12-28–2027-01-03, VOL.10, 8 pages, A2–B2, 150 exercises.
  Fan-out of FINAL core `core-pt` (independent proofread round 6,
  FINAL, 0 findings). Build only; not published.
- Core four SHA recomputed at start, all match core KIT:
  text 2a171e7997822e59ec742ca0adf1e23e86430944f2145cd4ff1094a517ddaa91 (52,161 B);
  print e76e468194caca20554f454a088aa3859e19c84e320eac86629447c1166b5780 (880,475 B);
  web 008da2f65459a74bfb7a369ba1682163b584de6a8f222e0573d8e7c93b9dbf4e (382,043 B);
  ABSTRACT 244e9be1cb7442987d0c938e9ffae1dac9b8f21c18a2cbd97a76548c47eb3c40 (448 B).
  Core not modified.
- Reference editions: W53 `2026-w53-pt-zh-cn` slot inventory only
  (217 unique Han-bearing strings) + W52 `2026-w52-pt-zh-tw`
  furniture （葡萄牙語週報 VOL.10 / 葡萄牙語正文　繁體中文講解 /
  第N版／共8版 / 譯註｜). Excerpt for insert (donor pt-en
  frontmatter, verbatim): "Na quinta, 31, o Brasil vira o ano
  de branco, na areia. Em Copacabana, no Rio, são 13 palcos e mais
  de 70 shows gratuitos pela cidade." exercises=150.
- Portuguese core frozen: registry vs core 150/150, n/page/level/key
  diffs [] (dump_reg TSV), types translated only （完成句子 74 /
  單選 49 / 詞彙配對 12 / 造句 7 / 判斷對錯 3 / 改寫句子 4 /
  寫作 1), notes differing 143 (7 Portuguese formula notes kept).
  P8 compare CLEAN, note-set equal to core (150/150), keydiff [].
- Explanation layer authored natively in Traditional Chinese
  (Taiwan usage: 週報/影片/網路搜尋/實境秀/大學入學考/聖嬰現象/
  青年盃/路跑）, never converted from Simplified: gloss boxes
  （譯註｜), bridges, instr/type labels, E VOCÊ? prompts, captions +
  credits （照片：… — Wikimedia Commons, 公共領域/CC0),
  word-of-the-week, reader-letter label + disclosure, P8 answers
  head, all 150 answer notes, furniture and bilingual section bands
  (VIDA 生活 … AVALIAÇÃO E RESPOSTAS 練習與答案）. Chinese-note
  numbers drop the Portuguese thousands dot (1743雷亞爾,
  50063860分之一）; qualifiers and source limits kept
  （市政府預計約250萬人 / 獎金預計超過10億雷亞爾 /
  里約居首——是搜尋，不是預訂 / 網路搜尋、未預訂）.
  Match definitions, quotes + their glosses, model text and TO-FILL
  placeholders stay Portuguese, as in pt-en/pt-zh-cn slots.
  Simplified-only probe {} in SVG text; kana/hangul/cyrillic 0;
  Portuguese explanation residue (Nota — / As respostas estão /
  Leia o texto / Complete com / Foto: / Domínio público /
  Exemplo da redação / E você? / Ligue a palavra) 0.
- Fonts: svglib TC faces only for the reader layer (TTC index 3;
  han runs Serif TC 304 + Sans TC 278, non-TC 0; distinct CJK 457,
  all in TC cmap), Latin in Newsreader. pdffonts print/web:
  Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK TC embedded
  subsets only, no SC/JP/KR. CJK↔Latin junctions viewed on all
  8 cards: no overlap/tofu.
- Images: core PD/CC0 set only, credits as core; captions checked
  against crops (P1 Copacabana, P2 Ipanema/Leblon, P3 Terreiro do
  Paço 1662, P5 Washoe Theater, P7 Copacabana night, P8
  Copacabana 1927–1933).
- Applied via scratch `map.json` (193 literal rules incl. 5 svglib
  SC→TC face rules, 277 replacements) + `apply_map.py` (two-phase
  count-verified, abort-writes-nothing), plus 4 count-asserted
  kinsoku fixes. Build sources never edited with muse.write/edit.
  Scratch:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-pt-zh-tw/`
  (QC in qc/, no f-prefixed frames; stale pt-zh-cn artifacts moved
  to stale-pt-zh-cn-artifacts/, not deleted).

## Build reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-pt-zh-tw
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py
# render under tools/render.lock.d (atomic mkdir + owner.txt verified own,
# memory gate >=500MB; <scratch>/render_driver.sh)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print fat
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-fat.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> A-Lucerna-VOL10.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-fat> 2026-w53-pt-zh-tw.web.pdf
```

## Measurements / gates (final build, 2026-12-22)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE.
  By page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}, by
  level A2 47 / B1 72 / B2 31, model 90 words.
- Kinsoku visual-line scan of all 8 SVGs (pt-zh-cn scanner):
  0 flagged lines. (Column-segmented scan flags only frozen
  Portuguese "· B." option/gloss separators, 5 lines, adjudicated.)
- freeze.py baseline: 8/8 SVGs byte-identical, core integrity
  re-hash unchanged. freeze.py diff core→edition: added CJK
  3,014 chars = Traditional Chinese explanation layer; added
  Latin 304 strings adjudicated as run fragments split at CJK
  boundaries (same count as pt-zh-cn) — stems/keys identical,
  no new Portuguese core text; removed strings are the Portuguese
  explanation layer/captions/furniture only.
- p8.py compare --total 150: CLEAN, noted 150/150 both,
  missing=[], extra_count=0 uncertain=[] keydiff=[] (note-set
  equal to core). P8 min answer font 10.125 pt (both PDFs);
  last answer ink bottom 1915.8 pt, above the footer rule.
- occlusion_audit.py: selftest OK (6 planted classes fired),
  0 flags. boxtitle_check.py: 20 titles, 273 body lines,
  0 DEFECT / 0 OBSERVE. spill_sweep.py: 31 boxes,
  0 SPILL / 75 OBSERVE.
- .text.md complete (8 pages, 1039 lines, TO-FILL 14, Q150
  present); internal-semantics grep (serif/sans standalone lines,
  hex colours, font names, saved,/exercises so far/TOTAL
  exercises/MODEL/flow[, SOP/proofread/lint/scratch, W53/TODO/wrap):
  0 hits; duplicated long lines none.
- Dates/weekdays verified `TZ='America/Sao_Paulo' date -d`:
  28 Dec Mon, 29 Tue, 30 Wed, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun,
  4 Mon, 5 Tue, 11 Mon, 18 Mon — all match print.
- pdftotext print vs web byte-identical: plain 51,839 B, -layout
  105,910 B (cmp clean), 14 TO-FILL occurrences each (text.md
  also 14). Both PDFs 8 pages, 1462.5×2025 pt.
- Print PDF 1,225,963 B: fat 6,594,145 → flate q80 →
  font_dedup (4 CJK TC families merged) 1,225,963; render
  mean-abs-diff fat vs final worst page 0.000114 (≤0.0005).
- Web PDF 894,554 B: webpdf raw 1,833,764 → flate q80 894,554;
  render diff worst page 0.000370 (≤0.0005).
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  TC glyph forms correct; badge/footer pairing visible every
  page; images credited as core, captions match crops.
- Render lock: claimed atomically (mkdir + owner.txt
  `w53-pt-zh-tw-builder`) for the full render, MemAvailable
  1,162,936 kB at claim (≥500 MB gate), released own lock only
  after verifying marker.
- ABSTRACT.txt: Traditional Chinese single line, no ASCII double
  quotes, framework-compliant （以本週話題為素材的150道練習）,
  495 B.

## Files & SHA256

- 2026-w53-pt-zh-tw.text.md — 51,417 B — ea70e9a2401f08b46941a3472ed3ef2f5f4b08856ae35e9f45145e07df937882
- A-Lucerna-VOL10.pdf — 1,225,963 B — 951c65aa5c4a216c4d221d56716ed15a091d2175f7ccbc35ce86ed6177cadd27
- 2026-w53-pt-zh-tw.web.pdf — 894,554 B — 2830ffd84cfcede535de6c74b5de1335f8fad9b9b2b47c62da5ccac66611371c
- ABSTRACT.txt — 495 B — e430149e126e28c7c50c4cf200c962da3e76b88ab3840d4ca85aa3ced3207ae3

## TO-FILL (14 literal markers, carried verbatim from the core, 13 items as core KIT)

1. Mega da Virada drawn numbers/winners — P1 — after 1 Jan 11h.
2. Federal ponto facultativo start time 31/12 — P2.
3. Substitute act for Jorge & Mateus, Salvador — P3.
4. Lisbon metro minimum services / transport plan 31/12 — P3.
5. São Silvestre champions/times — P4 — after 31 Dec.
6. Copinha scores 2–3 Jan — P4.
7. Benfica × Sporting derby result — P4 — after 29 Dec.
8. VOL.9 leftovers: Intercontinental Cup final + Liga Portugal
   21/22/27 Dec (2 markers) — P4.
9. «Angry Birds 3» exact Brazil release date — P5.
10. Minimum-wage decree in Diário Oficial — P6.
11. STF judgment on 42-hour week — P6.
12. Official time/programme of 5 Jan inauguration — P6.
13. P4 note summary of 29/31 Dec and 2/3 Jan results — P4.

Grep-verified: text.md 14, pdftotext print 14, web 14
(occurrences). Nothing invented; reader-letters promise rolled
to VOL.11 with Traditional Chinese disclosure, as in the core.

## Proofread

proofread-round1.md: builder self-check (not FINAL). Awaiting
full independent proofread. Not inserted/committed/pushed;
index.json untouched.
