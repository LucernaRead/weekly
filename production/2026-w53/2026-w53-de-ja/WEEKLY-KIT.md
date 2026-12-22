# WEEKLY-KIT — Die Lucerna · German Weekly VOL.10 · Japanese (ja) explanations

- Target de, reader native ja, slug 2026-w53-de-ja, week 2026-12-28–2027-01-03,
  VOL.10, 8 pages, A2–B2, 150 exercises.
- Fan-out of core-de FINAL (proofread-round4.md: FINAL). Core four SHA
  recomputed at start, all match core KIT §8:
  text 4a2d001aa25a089023b79f84dbe7ff300118ce18c1c34dcfe34705ca25e76cea (45,249 B);
  print 1fd0321b740509c5484196a0be937334e4f797861cdfb6c418ea6128c1834fcb (642,022 B);
  web bcec307289b085da0109e4fe798c421e0589bd4ccfac2b99dddf592f6e744c44 (328,233 B);
  ABSTRACT f70b5c26f4d0eae1411c6328e20c1c2c03839838436d8902195c03f2586457e2 (314 B).
  Core not modified. Seed for insert: exercises=150, excerpt (German,
  verbatim) «Am Montag springen die Frauen in Oberstdorf. Am 28. Dezember
  um 15.15 Uhr beginnt dort die Vierschanzentournee der Frauen — zum
  ersten Mal springen sie an allen vier Orten mit: Oberstdorf,
  Garmisch-Partenkirchen, Innsbruck und Bischofshofen.»
- TO-FILL 10 literal markers preserved verbatim, same order (core KIT §5:
  1 P4 Vierschanzentournee results 28 Dec–3 Jan; 2 P3 Sternsinger
  participation 29 Dec; 3 P1 Berlin "Yeah 27!" attendance 31 Dec;
  4 P4 darts round-3 27 Dec + darts final 3 Jan (two markers);
  5 P3 NEINhorn audience 3 Jan; 6 P4 Silvesterlauf 31 Dec;
  7 P3 Dinner for One ratings 31 Dec; 8 P7 reader letters before VOL.11
  (marker verbatim inside the Japanese defer line); 9 P6 fireworks
  sales/PM 1 Jan). Grep: text.md 10, pdftotext print 10, web 10.
  Nothing pre-written.
- German core frozen: registry vs core n/page/level/key/note identical
  150/150 (checks.py in scratch); types translated only (穴埋め 55 /
  選択問題 52 / 文の組み立て 13 / 書き換え 4 / 正誤問題 8 / 組み合わせ 12 /
  対話 5 / 作文 1). P8 printed notes kept German, set equal to core
  (p8 compare CLEAN, keydiff []). No "no single correct answer" bridge
  exists in this core (grep-verified; Q150 note frei bewerten frozen).
- Explanation layer all Japanese (native, 敬体 as W52 de-ja): bridges,
  glosses (注 — ), vocab boxes, UND SIE prompts, instr/type labels,
  P7 intro/tb/phrase captions/clinic notes, furniture inherited verbatim
  from W52 de-ja with VOL.9→10 (ドイツ語週刊 VOL.10 女性は4つのジャンプ台へ /
  ドイツ語テキスト・日本語解説 — 日本語話者向けエディション / footer
  ドイツ語テキスト　日本語解説 + N / 8 ページ / 答えは8ページ / Nページ参照 /
  選択: / MUSTER　模範文 (100語) / すべての答えと短い解説 (1–8ページ)).
  Applied via scratch map.json (142 literal rules, 311 replacements,
  two-phase count-verified apply_map.py).
- Fonts: svglib JP face only (_jp_index, Noto Serif/Sans CJK JP, never
  SC/TC/KR), _D5_READER="cjk", CJK measurement kern-off (-kern) aligned
  to CairoSVG full-em advance, kinsoku NO_START incl. small kana/ー.
  pdffonts print/web: Noto Sans/Serif CJK JP (jp) only, all
  embedded/subset/ToUnicode. Seam audit: Japanese↔Latin/digit joins
  checked on cards + P7 tb crop (qc/); "Es steht noch aus. =結果…"
  tight gap is the identical shipped W52 de-ja rendering (same SVG run
  coordinates), space present in source/text layer.
- Images: core PD/CC0 set only, credits as core (assets/CREDITS.md).

## Build reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-de-ja
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w53-de-ja.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> Die-Lucerna-VOL10-de-ja.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL10-de-ja.web.pdf
```

## Measurements / gates (final build, 2026-12-21)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1713, P1-quiz 2486, P2-ex 2278, P3-ex 2141,
  P4-main 1026, P4-ex 2347, P5-ex 2132 (col 2/3), P6-ex 2220,
  P7 col3 1543, P8-battery 1260, P8-keys 2171 (bottom 2560).
- verify.py rc=0: TOTAL 150, by page {1:10, 2:18, 3:18, 4:18, 5:18,
  6:18, 7:12, 8:38}, levels A2 69 / B1 68 / B2 13, numbering
  continuous, SVGs byte-identical on re-run, SOP 1.1 style audit True,
  P7 verbatim ≥2 each (phrase 1 = 3 incl. MUSTER), forbidden terms none
  (incl. HINWEIS / ERKLÄRUNGEN AUF DEUTSCH / CJK SC), real CJK on all
  8 pages, headline 30/56, Japanese footer + N/8ページ 8/8, top band no
  overlap, MUSTER 模範文 (100語) = 100 words, P8 min font 13.0 units =
  9.75 pt.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged. freeze.py diff core→edition rc=0: added CJK 2,006
  chars = Japanese explanation layer (expected for ja reader;
  --strict-cjk applies to zh/ja target editions, not here); added Latin
  strings 75, adjudicated run fragments split at CJK boundaries (German
  headwords in glosses, VOL.10, quoted phrases) — no new German core
  text; removed strings are the German explanation layer only.
- p8.py compare: CLEAN, noted 150/150 both, missing=[], extra_count=0,
  uncertain=[], keydiff=[]. P8 min font 9.75 pt; last content bbox
  bottom 1971.7 pt / 2025 pt (web PDF, PyMuPDF), same as core.
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags.
  boxtitle_check.py: 31 titles, 309 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep.py: 32 boxes, 0 SPILL / 89 OBSERVE.
  style_check.py rc=0 (badges 141, mismatches none).
  pdf_edge_scan.py rc=0: 8 pages, 0 TOUCH, 0 NEAR.
- checks.py: registry 150/150, n/page/level/key/note diffs all [];
  kinsoku run-start hits []; non-euc_jp CJK chars []; gloss terms
  39/39 present in text; TO-FILL 10.
- Dates/weekdays verified `TZ='Europe/Berlin' date -d`: 28 Dec Mon,
  29 Dec Tue, 31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 5 Jan Tue,
  6 Jan Wed, 8 Jan Fri — all match print + ABSTRACT.
- pdftotext print vs web byte-identical 47,123 B (cmp clean), 10
  TO-FILL each. Both PDFs 8 pages, 1462.5×2025 pt.
- Print PDF 779,119 B: raw 6,238,625 → flate q80 3,363,433 →
  font_dedup (4 CJKjp families merged) 779,119; render mean-abs-diff
  raw vs final worst page 0.000081, mean 0.000032 (≤0.0005).
- Web PDF 623,187 B: webpdf raw 1,232,916 → flate q80 623,187; render
  diff worst page 0.000370, mean 0.000112 (≤0.0005).
- 8 cards viewed in full: no overflow/overlap/footer intrusion; JP
  glyph forms correct; badge/footer pairing visible every page;
  images credited as core. P6 DIE ZAHLEN first row touches box edge —
  inherited core layout, unchanged.
- Render lock: claimed atomically (mkdir + owner.txt
  `w53-de-ja-builder pid=51131`) at attempt 16 of 5 s tight poll,
  MemAvailable 1,524,732 kB at claim (≥500 MB gate), released own lock
  only after verifying marker; foreign locks never touched.
- ABSTRACT.txt: Japanese single line, no ASCII double quotes, 474 B;
  exercise frame 今週の話題を素材にした150問の練習.
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-de-ja/`
  (map.json, apply_map.py, checks.py, qc/, stale-core/, fat/raw PDFs).

## Files & SHA256

- 2026-w53-de-ja.text.md — 46,099 B — 5492fc1429a17410c722ef7ce0b5230f8ef04f9e1a94f895ca20f57e2300c420
- Die-Lucerna-VOL10-de-ja.pdf — 779,119 B — f884586622ee4473cc297adaa9421a2fb7ca57f82eaf9b8a6f26fa6a8c5938b1
- Die-Lucerna-VOL10-de-ja.web.pdf — 623,187 B — e4aa1b2d3eee6acf425bdfa03b521602985c0909d2dacc7de3585cb52b2cb13f
- ABSTRACT.txt — 474 B — 5448aab2b554ff3af6c2a2652b85d199408e24337f8016794847522fe286e9c5

## Proofread

proofread-round1.md: builder self-check (not FINAL). Fresh full
independent round still required before FINAL (SOP §8.4). No
insert/commit/push; index.json and weekly-direct untouched.
