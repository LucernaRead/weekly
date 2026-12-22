# WEEKLY-KIT — Die Lucerna · German Weekly VOL.10 · Korean (ko) explanations

- Target de, reader native ko, slug 2026-w53-de-ko, week 2026-12-28–2027-01-03,
  VOL.10, 8 pages, A2–B2, 150 exercises. First Korean-reader edition of W53;
  later ko-column editions follow the furniture/phrasing precedent recorded below.
- Fan-out of core-de FINAL (proofread-round4.md: FINAL). Core four SHA
  recomputed at start, all match core KIT §8:
  text 4a2d001aa25a089023b79f84dbe7ff300118ce18c1c34dcfe34705ca25e76cea (45,249 B);
  print 1fd0321b740509c5484196a0be937334e4f797861cdfb6c418ea6128c1834fcb (642,022 B);
  web bcec307289b085da0109e4fe798c421e0589bd4ccfac2b99dddf592f6e744c44 (328,233 B);
  ABSTRACT f70b5c26f4d0eae1411c6328e20c1c2c03839838436d8902195c03f2586457e2 (314 B).
  Core not modified. Seed for insert: exercises=150, excerpt (German,
  verbatim from donor 2026-w53-de-en frontmatter) «Am Montag springen die
  Frauen in Oberstdorf. Am 28. Dezember um 15.15 Uhr beginnt dort die
  Vierschanzentournee der Frauen — zum ersten Mal springen sie an allen
  vier Orten mit: Oberstdorf, Garmisch-Partenkirchen, Innsbruck und
  Bischofshofen.»
- TO-FILL 10 literal markers preserved verbatim, same order (core KIT §5:
  1 P4 Vierschanzentournee results 28 Dec–3 Jan; 2 P3 Sternsinger
  participation 29 Dec; 3 P1 Berlin "Yeah 27!" attendance 31 Dec;
  4 P4 darts round-3 27 Dec + darts final 3 Jan (two markers);
  5 P3 NEINhorn audience 3 Jan; 6 P4 Silvesterlauf 31 Dec;
  7 P3 Dinner for One ratings 31 Dec; 8 P7 reader letters before VOL.11
  (marker verbatim inside the Korean defer line); 9 P6 fireworks
  sales/PM 1 Jan). Grep: text.md 10, pdftotext print 10, web 10.
  Nothing pre-written.
- German core frozen: registry vs core n/page/level/key/note identical
  150/150 (checks.py in scratch); types translated only (빈칸 채우기 55 /
  객관식 52 / 문장 만들기 13 / 다시 쓰기 4 / 참·거짓 가리기 8 /
  단어와 뜻 연결하기 12 / 대화 5 / 글쓰기 1). P8 printed notes kept German,
  set equal to core (p8 compare CLEAN, keydiff []). No "no single correct
  answer" bridge exists in this core (grep-verified, as de-ja; Q150 key
  offene Aufgabe / note frei bewerten frozen verbatim).
- Explanation layer all Korean (native, 해요체 as W52 de-ko): bridges,
  glosses (해설 — ), vocab boxes, UND SIE prompts, instr/type labels,
  P7 intro/tb/phrase captions/clinic notes. Applied via scratch map.json
  (89 literal rules, 283 replacements, two-phase count-verified
  apply_map.py; build sources edited only via exec Python scripts).
- Fonts: svglib taken verbatim from W52 de-ko — KR face only
  (_kr_index, Noto Serif/Sans CJK KR, never SC/TC/JP), _D5_READER="cjk",
  CJK measurement kern-off (-kern), D2c per-glyph rounded advance,
  D2d Hangul↔Latin junction guard (_JUNCTION_GAP 1.2 units).
  pdffonts print: NotoSansCJKkr/NotoSerifCJKkr Regular+Bold only (plus
  Newsreader/UnifrakturMaguntia Latin); web: LucernaNotoSansCJKKR/
  LucernaNotoSerifCJKKR subsets only. Every font embedded/subset/
  ToUnicode = yes/yes/yes on both PDFs; no SC/TC/JP face anywhere.
- Images: core PD/CC0 set only, credits as core (assets/CREDITS.md).

## Korean-column precedent (for later W53 ko editions — copy verbatim)

Furniture (from W52 de-ko, VOL.9→10, topic swapped to this issue):
- Top strip: `WÖCHENTLICH AUF DEUTSCH　매주 한 번`
- Edition line: `독일어 주간지　VOL.10　<topic>` (this issue:
  여성 선수들은 네 점프대로)
- Tagline/badge: `본문은 독일어　해설은 한국어 — 한국인 독자를 위한 판`
- Footer: `Die Lucerna　독일어 주간지 VOL.10　본문은 독일어　해설은 한국어`
  + page line `제 {n} 면 / 총 {total} 면`
- Gloss prefix: `해설 — `
- Answers pointer: `정답은 8면에 있어요`; BLITZQUIZ caption
  `1면을 읽고 알맞은 답을 고르세요. 정답은 8면에 있어요.`
- More-on: `3면에서 더 보기` / `2면에서 더 보기.` (N면에서 더 보기)
- Data caption: `이번 주의 숫자`
- P8 band: `ÜBUNGEN & ANTWORTEN　연습과 정답` /
  `SCHLUSSTEST　기말 테스트　Alle Antworten unten auf dieser Seite　모든 정답은 이 페이지 아래에 있어요`
- Options: `선택:`; MUSTER label: `MUSTER　모범 글 (100단어)`;
  answers header: `ANTWORTEN　모든 정답과 간단한 설명(1–8면)`
- Type labels: 빈칸 채우기 / 객관식 / 문장 만들기 / 다시 쓰기 /
  참·거짓 가리기 / 단어와 뜻 연결하기 / 대화 / 글쓰기
- Instr labels: 채우기 (Ergänzen) / 계산하기 (Rechnen) / 가리기
  (Entscheiden) / 순서 맞추기 (Ordnen) / 단어와 뜻 연결하기
  (Ordnen Sie zu) / 다시 쓰기 (Umschreiben)
- Bridges: 알맞은 답을 고르세요. / 상자에서 골라 채우세요. /
  참인지 거짓인지 가려 보세요. / 단어를 순서대로 놓아 보세요! /
  N면 기사를 읽고 알맞은 답을 고르세요. / 위의 그래프를 읽고 알맞은
  답을 고르세요. / 위의 일정을 읽고 알맞은 답을 고르세요. /
  비교급으로 채우세요 (원형은 괄호 안에 있어요). / 알맞은 형태로
  채우세요 (원형은 괄호 안에 있어요). (원형 = Grundform)
- UND SIE frame: `여러분은요? … 독일어로 두 문장을 써 보세요!`
- P7 intro (verbatim W52): 이 면의 모든 내용은 독일어로 되어 있어요:
  수업, 예문, 연습 문제와 독자 편지예요. 해설은 짧고 쉬우며 각 단의
  읽기 수준에 맞춰져 있어요.
- P7 sentences caption: 이번 호 기사에서 그대로 가져왔어요 — 면 번호가
  함께 적혀 있어요
- Clinic caption: 학습자가 자주 하는 네 가지 실수 — 먼저 스스로 고치고
  나서 비교해 보세요
- Defer frame: 마감까지 실제 독자 편지가 도착하지 않았어요
  [TO-FILL n · fällig …] — VOL.11에 실을게요.
- ABSTRACT frame (W52): `Die Lucerna 독일어 주간지 VOL.10, <dates>:
  <topics>을 소재로 한 연습 150문제, A2–B2 수준으로 독일어 읽기를
  배우는 한국어 독자를 위한 판.` (exercise-frame phrasing; no
  "learn by reading the news" claim)
- Register 해요체 throughout; German headwords kept in glosses with
  Korean explanation after the colon; numbers keep German decimal
  comma inside Korean sentences (14,60은 …).

## Build reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-de-ko
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w53-de-ko.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> Die-Lucerna-VOL10-de-ko.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL10-de-ko.web.pdf
```

## Measurements / gates (final build, 2026-12-21)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1713, P1-quiz 2486, P2-ex 2247, P3-ex 2141,
  P4-ex 2347, P5-ex 2132 (col 2/3), P6-ex 2220, P7 col3 1543,
  P8-battery 1260, P8-keys 2171 (bottom 2560).
- verify.py rc=0: TOTAL 150, by page {1:10, 2:18, 3:18, 4:18, 5:18,
  6:18, 7:12, 8:38}, levels A2 69 / B1 68 / B2 13, numbering
  continuous, SVGs byte-identical on re-run, SOP 1.1 style audit True,
  P7 verbatim ≥2 each (phrase 1 = 3 incl. MUSTER), forbidden terms none
  (incl. HINWEIS / ERKLÄRUNGEN AUF DEUTSCH / CJK SC/TC/JP), real CJK on
  all 8 pages, headline 30/56, Korean footer + 제N면/총8면 8/8, top band
  no overlap, MUSTER 모범 글 (100단어) = 100 words, P8 min font 13.0
  units = 9.75 pt.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged. freeze.py diff core→edition rc=0: added CJK 1,821
  chars = Korean explanation layer (expected for ko reader, adjudicated
  per SOP: reader-language notes only); added Latin strings 78,
  adjudicated run fragments split at Hangul boundaries (German headwords
  in glosses, VOL.10, quoted phrases, punctuation) — no new German core
  text; removed strings are the German explanation layer only.
- p8.py compare: CLEAN, noted 150/150 both, missing=[], extra_count=0,
  uncertain=[], keydiff=[]. P8 min font 9.75 pt; last content bbox
  bottom 1971.7 pt / 2025 pt (web PDF, PyMuPDF), same as core. P8
  answers full-coverage crop viewed (scratch qc/ans-crop.png): notes
  1–150 all printed, no footer intrusion.
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags,
  NEW vs core 0. boxtitle_check.py: 32 titles, 489 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal. spill_sweep.py: 32 boxes, 117 candidates,
  0 SPILL / 117 OBSERVE. style_check.py rc=0 (badges 141, mismatches
  none). pdf_edge_scan.py rc=0: 8 pages, 0 TOUCH, 0 NEAR.
- checks.py (scratch): registry 150/150, n/page/level/key/note diffs all
  []; gloss terms 40/40 present in text (whitespace-normalized);
  TO-FILL 10; .text.md internal-semantics grep = 0 hits (no standalone
  serif/sans lines, colour codes, font names, build-log/registry
  fragments, SOP/proofread/lint/scratch terms).
- Seam scan (checks.py, bidirectional, whole book, character level):
  285 Hangul↔Latin/digit/punctuation junctions measured from SVG run
  coordinates with true-ink bearings; minimum ink gap 1.14 SVG units
  (0.86 pt) at P7 phrase captions (Hangul→period), none below the
  0.5 pt gate; D2d junction guard active in svglib.
- Dates/weekdays verified `TZ='Europe/Berlin' date -d`: 28 Dec Mon,
  29 Dec Tue, 31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 5 Jan Tue,
  6 Jan Wed, 8 Jan Fri — all match print + ABSTRACT.
- pdftotext print vs web byte-identical 47,057 B (cmp clean), 10
  TO-FILL each. Both PDFs 8 pages, 1462.5×2025 pt.
- Print PDF 668,589 B: raw 7,118,874 → flate q80 4,243,682 →
  font_dedup (4 KR families merged) 668,589; render mean-abs-diff
  raw vs final worst page 0.000230, mean 0.000070 (≤0.0005).
- Web PDF 618,313 B: webpdf raw 1,228,042 → flate q80 618,313; render
  diff worst page 0.000361, mean 0.000102 (≤0.0005). Text layer
  byte-identical to print.
- 8 cards viewed in full: no overflow/overlap/footer intrusion; KR
  glyph forms correct; badge/footer pairing visible every page;
  images credited as core.
- Render lock: claimed atomically (mkdir + owner.txt
  `w53-de-ko-builder pid=32968 2026-12-22T04:01:59Z`),
  MemAvailable 1,017,452 kB at claim (≥500 MB gate), released own lock
  only after verifying marker; foreign locks never touched.
- ABSTRACT.txt: Korean single line, no ASCII double quotes, 425 B.
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-de-ko/`
  (map.json, apply_map.py, checks.py, render_diff.py, qc/, stale-core/,
  fat/raw PDFs, gate logs).

## Files & SHA256

- 2026-w53-de-ko.text.md — 46,115 B — ad88aeadd85048e8d2207ebf1edbf2f7c604fad972a8160bd67c3a849b788e66
- Die-Lucerna-VOL10-de-ko.pdf — 668,589 B — 13586bc099373d1541f6e1dfd3c70fde9f14f2f4d5707857707ff74acd05d2b0
- Die-Lucerna-VOL10-de-ko.web.pdf — 618,313 B — 3f902acceb3dce1f458fa3664d27eceff1a5fd1d2ab9ef13e50b417cf9d96094
- ABSTRACT.txt — 425 B — f30ed9bd28b85c03a0396836a97e3c618175bd128ba36df03ab1c144111c913c

## Proofread

proofread-round1.md: builder self-check (not FINAL). Fresh full
independent round still required before FINAL (SOP §8.4).
No insert/commit/push; index.json and weekly-direct untouched.
