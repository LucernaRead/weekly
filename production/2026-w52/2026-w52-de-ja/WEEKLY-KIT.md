# WEEKLY-KIT — Die Lucerna · German Weekly VOL.9 · Japanese (ja) explanations

- Target de, reader native ja, slug 2026-w52-de-ja, week 2026-12-21–2026-12-27,
  VOL.9, 8 pages, A2–B2, 150 exercises.
- Fan-out of core-de FINAL. Core four SHA recomputed at takeover and match dispatch:
  text e27a13ed94e0345bae5d9cda3cc24cf24700fd57c593828e15cc60acea6688b3 (44,627 B);
  print bd8ed9bc25dba0986ffa5af7bb1018a936f36d15c6c0adde4d206ef83833011a (602,160 B);
  web bdc708144bc23037cc1ee97a1b94b7b764a1b00280e4288c34c5f30a78527974 (312,986 B);
  ABSTRACT 4ba68580fa49c55ec44aacae436c970ce7bb1a26896cddce09bf80562f92cb71 (295 B).
  Core not modified. TO-FILL 10 literal markers preserved verbatim (core KIT §5:
  1 Bundesrat 18 Dec P6; 2 Handball-EM 20 Dec P4; 3 Bundesliga MD14 20 Dec P4;
  4 Darts 19./23. Dec P4; 5 Sportler des Jahres 20 Dec P4; 6 Deutschland singt
  attendance 23 Dec P1; 7 Heiligabend weather 24 Dec P2; 8 Jumanji box office
  28 Dec P3; 9 Christmas chart #1 28 Dec P5; 10 reader letters before VOL.10 P7).
  Grep: text.md 10, pdftotext print 10, web 10.
- Takeover note: predecessor builder was killed by drain after translating the
  explanation layer (map.json literal rules), gating (freeze baseline/diff, p8,
  occlusion, boxtitle, spill all green) and writing ABSTRACT, but before rendering.
  This takeover re-read the full text export, fixed four Japanese glosses
  (geheim 投票内容が分からないこと; P5 UND SIE あなたの若者言葉は何ですか;
  Wintersonnenwende 一年で夜が最も長い日; Fehlerklinik Euro scope
  硬貨などでは die Euros), rebuilt, re-gated, rendered and compressed.
- German core frozen: registry vs core n/page/level/key/note identical 150/150
  (checks.py); types translated only (穴埋め 55 / 選択問題 52 / 文の組み立て 13 /
  書き換え 4 / 正誤問題 8 / 組み合わせ 12 / 対話 5 / 作文 1). P8 printed notes
  kept German, set equal to core (p8 compare CLEAN, keydiff []).
- Explanation layer all Japanese: bridges, glosses (注 — ), vocab boxes, UND SIE,
  instr/type labels, P7 quote glosses + Fehlerklinik notes, furniture
  (ドイツ語週刊 VOL.9 ドイツが歌う / ドイツ語テキスト・日本語解説 /
  日本語話者向けエディション), footer ドイツ語テキスト　日本語解説 + N / 8 ページ.
  Sternsinger chalk kept as core fix-round-3 wording: 20 and 27 = new year 2027,
  stars = Star of Bethlehem. Euro clinic scope: no -s after numerals
  (ein Euro, fünf Euro); die Euros for coins etc.
- Fonts: svglib JP face only (_jp_index, Noto Serif/Sans CJK JP, never SC/TC/KR),
  CJK measurement with OpenType kern off (-kern) aligned to CairoSVG full-em
  advance (kern sample クリスマスマーケット kerned 198.8125 vs -kern 200.0 at
  size 20; ページ参照 99.59375 vs 100.0), kinsoku NO_START incl. small kana/ー.
  SVG families: Newsreader 1666, Noto Sans CJK JP 287, Noto Serif CJK JP 70,
  UnifrakturMaguntia 1. pdffonts print/web: Noto Sans/Serif CJK JP (jp) only.
- Images: core PD/CC0 set only, credits as core (assets/CREDITS.md).

## Build reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-de-ja
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w52-de-ja.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> Die-Lucerna-VOL9-de-ja.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL9-de-ja.web.pdf
```

Web q85 was pre-authorized for this edition if q80 render diff exceeded 0.0005;
q80 measured worst page 0.000332, so q80 kept and q85 not used.

## Measurements / gates (final build, 2026-12-14)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1841 (rule 1844, same as core, visually clear),
  P1-quiz 2486, P2-ex 2508, P3-ex 2141, P4-ex 2347, P5-ex 2132, P6-ex 2352,
  P7 col3 1484.0, P8-battery 1227, P8-keys 2327 (bottom 2560).
- verify.py rc=0: TOTAL 150, by page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18,
  7:12, 8:38}, numbering continuous, SVGs byte-identical on re-run, SOP 1.1
  style audit True, P7 verbatim ≥2 each (phrase 1 = 3 incl. MUSTER), forbidden
  terms none (incl. HINWEIS / ERKLÄRUNGEN AUF DEUTSCH), real CJK on all 8 pages,
  headline 25/56, Japanese footer + N/8ページ 8/8, top band no overlap,
  MUSTER 模範文 (100語) = 100 words, P8 min font 13.0 units = 9.75 pt.
- freeze.py baseline (predecessor, re-verified core integrity): 8/8 core SVGs
  byte-identical. freeze.py diff core→edition rc=0: added CJK 2,006 chars =
  Japanese explanation layer (expected for ja reader; --strict-cjk applies to
  zh/ja target editions, not here); added Latin strings 73, adjudicated run
  fragments split at CJK boundaries (German headwords in glosses, numbers,
  furniture) — no new German core text; removed strings are the German
  explanation layer only.
- p8.py compare: CLEAN, noted 150/150 both, missing=[] extra_count=0
  uncertain=[] keydiff=[]. P8 last content bbox bottom 1971.7 pt / 2025 pt,
  min font 9.75 pt (PyMuPDF, web PDF).
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags.
  boxtitle_check.py: 31 titles, 300 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
  spill_sweep.py: 32 boxes, 91 candidates, 0 SPILL / 91 OBSERVE.
- checks.py: registry 150/150, n/page/level/key/note diffs all [];
  kinsoku line-start hits []; non-euc_jp kanji in sources []; TO-FILL 10.
- Dates/weekdays verified `TZ='Europe/Berlin' date -d`: 21 Dec Mon, 23 Dec Wed,
  24 Dec Thu, 27 Dec Sun, 29 Dec Tue, 8 Jan 2027 Fri — all match print + ABSTRACT.
- pdftotext print vs web byte-identical 46,553 B (cmp clean), 10 TO-FILL each.
  Both PDFs 8 pages, 1462.5×2025 pt.
- Print PDF 730,427 B: raw 6,875,789 → flate q80 4,152,878 → font_dedup
  (4 CJKjp families merged) 730,427; render mean-abs-diff raw vs slim worst
  page 0.000087, mean 0.000044 (≤0.0005).
- Web PDF 613,983 B: webpdf raw 1,223,961 → flate q80 613,983; render diff
  worst page 0.000332, mean 0.000131 (≤0.0005; q85 pre-authorization unused).
- 8 cards viewed: no overflow/overlap/footer intrusion; JP glyph forms correct;
  P1 Advent wreath four flames visible matching caption; badge/footer pairing
  visible every page; images credited as core.
- Render lock (fix round): claimed atomically (mkdir + owner.txt
  `w52-fix-de-ja pid=1411509 2026-12-14T21:00:47.128112+00:00`) at 0.001 s
  tight poll after 15,358 polls, MemAvailable 1,592 MB at claim (≥500 MB
  gate), released own lock only after verifying marker; foreign locks
  never touched. (Takeover render: same protocol, MemAvailable 1,204 MB.)
- ABSTRACT.txt: Japanese single line, no ASCII double quotes, 391 B.
- Scratch `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-de-ja`
  cleaned after final gates (absolute path).

## Files & SHA256

- 2026-w52-de-ja.text.md — 45,548 B — 3485e3cc86288ab69baa9fc78245cbe636f45c72a1ed23edec4be762338e9e56
- Die-Lucerna-VOL9-de-ja.pdf — 730,427 B — 3df4e47a3a4d76562fa17d1f960745312acc9ce0e25a98f59db40b0699901ab8
- Die-Lucerna-VOL9-de-ja.web.pdf — 613,983 B — d7299db8ed7830231176fa5cafe6922f38392f299e6bfc2446a96a275541f30b
- ABSTRACT.txt — 391 B — c89720c37cce3106643add9573c9fdaef4e76678596a73d0f187996e9752985d

## Proofread

proofread-round1.md: builder self-check. proofread-round2-independent.md:
NOT FINAL (3 findings + 1 ambiguity). Fix round 2026-12-14 (FIX-LOG.md):
P6 原級→原形 (P4 原級 kept), P2 実家へ→家へ, P3 香辛料で温めたワイン→
香辛料入りの温かいワイン, P6 geheim 投票内容が分からないこと→
誰がどう投票したか分からないこと; same-class sweep clean; rebuilt,
all gates re-run green, re-rendered under render.lock.d (own lock,
MemAvailable 1,592 MB), q80 kept (worst render diff 0.000332 ≤0.0005;
q85 pre-authorized, unused), 8 cards viewed. Awaiting fresh independent
proofread. Not FINAL.
