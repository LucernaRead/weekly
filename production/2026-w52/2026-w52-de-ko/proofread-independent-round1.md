FINAL — independent proofread round 1, 2026-w52-de-ko (VOL.9), zero findings.

Scope (full round, skeptical, read-only except this report): SOP.md, repo
AGENTS.md, brief-proofreader.md, WEEKLY-KIT.md, builder proofread-round1.md,
trend-de.md, w51-promises.md (de section). All 8 rendered cards viewed
full-page; Korean explanation layer checked sentence-by-sentence against the
frozen German core (content12/34/56/7/8.py core-vs-edition diffs read in
full — every changed string is explanation-layer/furniture; no German core
text altered); all 150 answer notes compared core-vs-edition; ABSTRACT.txt
checked against the issue.

Content checks, all clean:
- Core frozen: registry page/level/key identical 150/150 except #150 key
  offene Aufgabe -> 자유 과제; numbering continuous 1..150; types/instr
  Korean throughout; P8 printed notes 150 = core 150.
- Euro/Pfand scope: Glühwein 4,60 Euro average with Pfand excluded stated in
  P3 gloss, P7 sentence gloss, ABSTRACT, notes 30/39/123; no -s after
  numerals, die Euros only for coins etc. (P7 Fehlerklinik).
- Sternsinger chalk 20*C+M+B+27: 20 and 27 = new year 2027, stars = Star of
  Bethlehem (P3, ABSTRACT). Adventskranz P1 caption matches printed crop:
  three violet + one pink candle, all four flames visible in card.
- Grundform = 원형 (P4 Komparativ bridge, P6 Grammatik bridge), never 원급.
- geheim (P6 gloss): 누가 어떻게 투표했는지 알 수 없는 — who voted how
  cannot be known; matches secret-ballot context (44 von 83, 39 eigene Sitze).
- Person/tense/qualifiers: UND SIE boxes uniformly 여러분은요? + polite
  endings; no 연휴 misuse (Feiertag = 공휴일, note 21); golden-sentence
  glosses (P7, 8/8) retain date/condition/scope (incl. 12월 31일까지
  신청하지 않으면 돈을 잃어요); shortened match/answer notes keep their
  discriminator; added scope words (약 1,000명, 약 100만 명, 4점 차이,
  보증금 제외) come from the articles, no added facts.
- Numbers rechecked: 36,5+33,8+29,7=100; 14,60-13,90=70 Cent;
  66,80-63=3,80; 2x25=50, 2x33=66, 5+5=10, 30-26=4, 131x3=393;
  3.539 Euro = 3,539유로; 556 Milliarden = 5,560억 유로; 16 Millionen =
  1,600만 개. Dates/weekdays Europe/Berlin date -d: 21 Dec Mon, 23 Wed,
  24 Thu, 25 Fri, 27 Sun, 29 Tue, 31 Thu, 1 Jan Fri, 8 Jan 2027 Fri —
  match print + ABSTRACT (12월 23일 수요일).
- Gloss headwords all occur in the German text (P1-P6 gloss boxes, vocab
  boxes P3/P5, toolbox P7). Furniture Korean on all 8 pages (독일어 주간지
  VOL.9 독일이 노래해요 / 본문은 독일어 해설은 한국어 / 제 N 면 / 총 8 면);
  P1 top line WÖCHENTLICH AUF DEUTSCH 매주 한 번 inside the band, no overlap.
- Images/credits as core (assets/CREDITS.md); captions match pictures
  (P1 Advent wreath, P3 Dresden Stallhof, P4 Kopfball, P7 Lesesaal,
  P8 Fußball 1905). TO-FILL 10 literal markers: text.md 10, print 10, web 10.

Gates re-run by proofreader (logs in hidden_files/w52/scratch-proof-de-ko-ind1/):
- verify.py rc=0: TOTAL 150, numbering continuous, SOP 1.1 style audit,
  MUSTER 모범 글 (100단어) = 100 words, P8 min font 13.0 units = 9.75 pt,
  Hangul on 8/8 pages, non-Hangul CJK none, SVGs byte-identical after run.
- p8.py compare rc=0: CLEAN, noted 150/150 both, missing=[] extra_count=0
  uncertain=[] keydiff=[150] (translated writing label only).
- occlusion_audit.py rc=0: selftest OK (6 planted classes fired), 0 flags,
  NEW vs core 0.
- boxtitle_check.py rc=0: 32 titles, 486 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal (box right edges clean, incl. P8 band subtitle).
- spill_sweep.py rc=0: 32 boxes, 113 candidates, 0 SPILL / 113 OBSERVE.
- freeze.py diff rc=0: added CJK 2,255 chars = Korean explanation layer;
  added Latin strings 226 adjudicated as run fragments split at CJK
  boundaries (German headwords in glosses, numbers, furniture) — source
  diffs confirm no new German core text.
- pdftotext print vs web byte-identical, 46,703 B each, TO-FILL 10 each;
  both PDFs 8 pages, 1462.5x2025 pt. pdffonts: KR face only
  (print NotoSansCJKkr/NotoSerifCJKkr, web LucernaNotoSansCJKKR/
  LucernaNotoSerifCJKKR; Latin Newsreader) — no SC/TC/JP face.
- CJK-Latin junctions on cards clean (D2 guard in svglib); Korean syllable
  line-breaks are the house wrap, no punctuation stranded at line start.

Four SHA recomputed, match KIT and dispatch exactly:
- 2026-w52-de-ko.text.md — 46,136 B — 0d8aec4d02cdfe448c839c4bd9343c914dc3bcfcd49359bc138b53c31d99cde4
- Die-Lucerna-VOL9-de-ko.pdf — 636,135 B — 499b63ad453b31aef3ce58e8a59e19f739204dae4a492f494027d1926cff813e
- Die-Lucerna-VOL9-de-ko.web.pdf — 615,976 B — 4ec40b532ff16e21733dc5b4b4bc0c65af6ee1386e7e108c9f9340d41a70e8a1
- ABSTRACT.txt — 511 B — acdf9ce6e9539ae16a26b1bf58ed3d21e71f50e11920306402e410987b3d7995

Retained observations (adjudicated non-defects): P7 intro Korean mirrors the
core/family wording with the colon list scoping "모든 내용" to lessons,
examples, exercises and reader letters; SCHLUSSTEST = 기말 테스트 matches
family renderings (Final test / 期末测验); ABSTRACT 네 언덕 점프 대회 is a
descriptive rendering of Vierschanzentournee.

Verdict: FINAL. Not inserted/committed/pushed by proofreader.
