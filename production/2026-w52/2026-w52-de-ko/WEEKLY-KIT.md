# WEEKLY-KIT — Die Lucerna · German Weekly VOL.9 · Korean (ko) explanations

- Target de, reader native ko, slug 2026-w52-de-ko, week 2026-12-21–2026-12-27,
  VOL.9, 8 pages, A2–B2, 150 exercises.
- Fan-out of core-de. Core four SHA verified at takeover:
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
- Takeover note: predecessor builder was killed by restart drain after
  translating the explanation layer, gating and rendering cards, but before
  KIT/proofread/SYNC and final compression. This takeover re-read
  SOP/AGENTS/brief, verified existing progress, viewed 8 cards, fixed two
  Korean glosses (geheim 누가 어떻게 투표했는지 알 수 없는; Fehlerklinik Euro
  scope 동전 등을 말할 때는 die Euros), rebuilt, re-gated, re-rendered and
  compressed.
- German core frozen: registry n/page/level/key identical 150/150 except
  #150 key translated (offene Aufgabe -> 자유 과제); types/notes Korean
  (빈칸 채우기 55 / 객관식 52 / 문장 만들기 13 / 다시 쓰기 4 / 참·거짓 가리기 8 /
  단어와 뜻 연결하기 12 / 대화 5 / 글쓰기 1). P8 printed note set 150 = core 150.
- Explanation layer all Korean: bridges, glosses (해설 — ), vocab boxes,
  UND SIE, instr/type labels, P7 quote glosses + Fehlerklinik notes,
  furniture (독일어 주간지 VOL.9 독일이 노래해요 / 본문은 독일어 해설은 한국어 /
  한국인 독자를 위한 판), footer 본문은 독일어 해설은 한국어 + 제N면/총8면.
  Euro/Pfand: Glühwein 4,60 Euro average, Pfand excluded (P3 gloss, P7,
  ABSTRACT, notes 30/39/123); no -s after numerals, die Euros for coins etc.
  Sternsinger chalk: 20 and 27 = new year 2027, stars = Star of Bethlehem.
  Adventskranz caption matches printed crop (three violet + one pink candle,
  all four lit). Grundform = 원형 (P4/P6 bridges).
- Fonts: KR face only (Noto Serif/Sans CJK KR, never SC/TC/JP). pdffonts
  print: NotoSansCJKkr/NotoSerifCJKkr Regular+Bold only; web:
  LucernaNotoSansCJKKR/LucernaNotoSerifCJKKR subsets only. Latin Newsreader.
- Images: core PD/CC0 set only, credits as core (assets/CREDITS.md).

## Build reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-de-ko
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w52-de-ko.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> Die-Lucerna-VOL9-de-ko.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL9-de-ko.web.pdf
```

Web q85 was pre-authorized for this edition if q80 render diff exceeded
0.0005; q80 measured worst page 0.000335 (36 dpi mean-abs-diff), so q80
kept and q85 not used (q85 candidate 623,842 B measured in scratch only).

## Measurements / gates (final build, 2026-12-15)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1841, P1-quiz 2486, P2-ex 2508, P3-ex 2141,
  P4-ex 2347, P5-ex 2132, P6-ex 2171, P7 col3 1484.0, P8-battery 1227,
  P8-keys 2216 (bottom 2560).
- verify.py rc=0: TOTAL 150, numbering continuous, SOP 1.1 style audit,
  headline 25/56, Korean footer + 제N면/총8면 8/8, top band no overlap,
  MUSTER 모범 글 (100단어) = 100 words, P8 min font 13.0 units = 9.75 pt,
  non-Hangul CJK none.
- freeze.py baseline (predecessor): 8/8 core SVGs byte-identical.
  freeze.py diff core->edition rc=0: added CJK 2,255 chars = Korean
  explanation layer (expected for ko reader); added Latin strings 226,
  adjudicated run fragments split at CJK boundaries (German headwords in
  glosses, numbers, furniture) — no new German core text; removed strings
  are the German explanation layer only.
- p8.py compare: CLEAN, noted 150/150 both, missing=[] extra_count=0
  uncertain=[] keydiff=[150] (translated writing label only).
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags,
  NEW vs core 0. boxtitle_check.py: 32 titles, 486 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal. spill_sweep.py: 32 boxes, 113 candidates,
  0 SPILL / 113 OBSERVE.
- Dates/weekdays verified Europe/Berlin: 21 Dec Mon, 23 Dec Wed, 24 Dec Thu,
  27 Dec Sun, 29 Dec Tue, 8 Jan 2027 Fri — match print + ABSTRACT.
- pdftotext print vs web byte-identical 46,703 B (cmp clean), 10 TO-FILL
  each. Both PDFs 8 pages, 1462.5x2025 pt.
- Print PDF 636,135 B: raw 6,519,174 -> flate q80 3,796,263 -> font_dedup
  (4 KR families merged) 636,135.
- Web PDF 615,976 B: webpdf raw 1,225,954 -> flate q80 615,976; render
  diff worst page 0.000335, pages [0.000192, 0, 0.000334, 0.000335, 0, 0,
  0.000058, 0.000034] (<=0.0005; q85 pre-authorization unused).
- 8 cards viewed full-page: no overflow/overlap/footer intrusion; KR glyph
  forms correct; P1 Advent wreath four flames visible matching caption;
  badge/footer pairing visible every page; images credited as core.
- Render lock: claimed atomically (mkdir + owner.txt
  `w52-de-ko-takeover2 pid=175239 2026-12-15T08:16:01Z`) after tight
  polling, MemAvailable 1,515 MB at claim (>=500 MB gate), own lock only
  released. Earlier claim pid=126715 avail=527 MB rendered cards then died
  in print assembly; its dead own lock was removed after pid check.
- ABSTRACT.txt: Korean single line, no ASCII double quotes, 511 B.

## Files & SHA256

- 2026-w52-de-ko.text.md — 46,136 B — 0d8aec4d02cdfe448c839c4bd9343c914dc3bcfcd49359bc138b53c31d99cde4
- Die-Lucerna-VOL9-de-ko.pdf — 636,135 B — 499b63ad453b31aef3ce58e8a59e19f739204dae4a492f494027d1926cff813e
- Die-Lucerna-VOL9-de-ko.web.pdf — 615,976 B — 4ec40b532ff16e21733dc5b4b4bc0c65af6ee1386e7e108c9f9340d41a70e8a1
- ABSTRACT.txt — 511 B — acdf9ce6e9539ae16a26b1bf58ed3d21e71f50e11920306402e410987b3d7995

## Proofread

proofread-round1.md: builder self-check (2 Korean gloss fixes above, all
gates re-run green, 8 cards viewed). Not FINAL; awaiting independent
proofread. Not inserted/committed/pushed.
