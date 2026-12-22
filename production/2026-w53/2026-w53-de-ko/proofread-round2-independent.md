FINAL

# Proofread round 2 (independent) — 2026-w53-de-ko VOL.10

Independent full round, suspicion perspective, on the rendered product
(8 cards viewed in full + P8 answers full-coverage crop
scratch-proof-de-ko/qc/ans-crop.png). Zero problems found.
No edition files modified, nothing published.

## Four SHA recomputed — all match the assignment / KIT
- text 46,115 B ad88aeadd85048e8d2207ebf1edbf2f7c604fad972a8160bd67c3a849b788e66
- print 668,589 B 13586bc099373d1541f6e1dfd3c70fde9f14f2f4d5707857707ff74acd05d2b0
- web 618,313 B 3f902acceb3dce1f458fa3664d27eceff1a5fd1d2ab9ef13e50b417cf9d96094
- ABSTRACT 425 B f30ed9bd28b85c03a0396836a97e3c618175bd128ba36df03ab1c144111c913c

## German core frozen
- freeze.py diff core-de → edition rc=0: added CJK 1,821 chars
  (Korean explanation layer only); added Latin 78 strings, every one
  adjudicated: gloss/vocab headwords split at Hangul boundaries
  (die Schanze:, der Brückentag:, · das Silber: 2, …), quoted phrases
  („Dinner for One“, „nicht“, „Doch!“, „weil“, „Yeah 27!“),
  toolbox headwords (28. Dezember =, beschlossen =, geplant =, …),
  VOL.10/VOL.11 and the TO-FILL 8 marker — no new German core text.
  Removed strings are the German explanation layer / furniture only
  (HINWEIS, ERKLÄRUNGEN AUF DEUTSCH, German bridges/glosses).
- Registry vs core: n/page/level/key/note identical 150/150;
  types 빈칸 채우기 55 / 객관식 52 / 문장 만들기 13 / 다시 쓰기 4 /
  참·거짓 가리기 8 / 단어와 뜻 연결하기 12 / 대화 5 / 글쓰기 1;
  levels A2 69 / B1 68 / B2 13; pages {1:10,2:18,3:18,4:18,5:18,
  6:18,7:12,8:38}. Q150 key/note frozen verbatim
  (offene Aufgabe / frei bewerten); no "no single correct answer"
  bridge in this core.
- p8.py compare CLEAN: noted 150/150 both, missing=[], extra=0,
  uncertain=[], keydiff=[]. P8 printed answers 1–150 all visible on
  the full-coverage crop, no footer intrusion; text.md answers agree
  (registry / print P8 / text three-way 150/150). MUSTER = 100 words.
- 8 Sätze der Woche verbatim in core articles; reader letter is the
  editor's example with disclosure, identical to core.

## Korean explanation layer P1–P8 read in full
- 해요체 consistent (bridges -세요, captions -예요/-어요, UND SIE
  여러분은요? … 독일어로 두 문장을 써 보세요! ×4); noun-phrase
  glosses mirror the core gloss style as in W52 de-ko. Native
  phrasing throughout; terminology consistent (면 for page, 점프대,
  휴대전화, 새해 전날 밤, 원형 = Grundform).
- No German/Chinese explanation residue: Han characters 0;
  HINWEIS / ERKLÄRUNGEN AUF DEUTSCH / TEXT AUF DEUTSCH grep 0;
  German remains only as headwords/quotes/core text.
- Gloss terms 40/40 present in the printed text (whitespace-
  normalized; stems verified in the articles, e.g. Schanzen,
  Dialekten, Kostüme, gebilligt). Qualifiers retained, e.g.
  der Glücksbringer: 행운을 가져다준다고 여기는 물건 (soll),
  der Feiertag: 거의 모두가 쉬는 날 (fast alle),
  der Entwurf: 아직 법이 아닌 초안 (noch kein Gesetz),
  P5 bridge 5면 기사를 천천히 다시 읽고… (langsam noch einmal).
- German decimal comma preserved inside Korean sentences:
  P7 clinic "14,60은 13,90보다 크므로 임금은 올라요."
- Furniture identical to W52 de-ko same slot (VOL.9→10, topic
  swapped): top strip 매주 한 번, 독일어 주간지 VOL.10
  여성 선수들은 네 점프대로, badge 본문은 독일어 해설은 한국어 —
  한국인 독자를 위한 판, footer + 제N면/총8면 on 8/8 pages,
  gloss prefix 해설 — (P2–P6, as core HINWEIS), 정답은 8면에 있어요,
  N면에서 더 보기, 이번 주의 숫자, P8 연습과 정답 / 기말 테스트 /
  모든 정답은 이 페이지 아래에 있어요, 선택:, MUSTER 모범 글
  (100단어), 모든 정답과 간단한 설명(1–8면). Type/instr/bridge
  phrasing matches the KIT Korean-column precedent section
  (채우기/계산하기/가리기/순서 맞추기/단어와 뜻 연결하기/다시 쓰기;
  알맞은 답을 고르세요 / 상자에서 골라 채우세요 / 참인지 거짓인지
  가려 보세요 / 단어를 순서대로 놓아 보세요! / N면 기사를 읽고… /
  위의 그래프를·일정을 읽고… / 비교급으로·알맞은 형태로 채우세요
  (원형은 괄호 안에 있어요)); P7 intro, sentences/clinic captions
  and defer frame verbatim per precedent.

## Fonts, seams, geometry
- pdffonts print: NotoSansCJKkr / NotoSerifCJKkr Regular+Bold only
  (plus Newsreader/UnifrakturMaguntia); web:
  LucernaNotoSansCJKKR / LucernaNotoSerifCJKKR only. No SC/TC/JP
  face anywhere; every font embedded/subset/ToUnicode = yes/yes/yes
  on both PDFs. KR glyph forms correct on all 8 cards.
- Seam scan bidirectional (Hangul↔Latin/digit/punctuation, SVG run
  coordinates, true-ink bearings): 285 junctions, minimum ink gap
  1.14 SVG units (0.86 pt) at P7 phrase captions (Hangul→period),
  none below the 0.5 pt gate.
- occlusion_audit.py self-run: selftest OK, 0 flags, NEW vs core 0.
  boxtitle_check: 32 titles, 489 body lines, 0 DEFECT/OBSERVE/
  marginal. spill_sweep: 0 SPILL / 117 OBSERVE. style_check rc=0
  (badges 141, mismatches none, P8 min font 9.75 pt).
  pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical 47,057 B (cmp clean);
  both PDFs 8 pages, 1462.5×2025 pt.

## Markers, excerpt, dates, abstract
- TO-FILL 10 markers verbatim, same order as core
  (3, 2, 7, 5, 1, 4, 4, 6, 9, 8 in reading order), none pre-written;
  defer marker verbatim inside the Korean sentence:
  마감까지 실제 독자 편지가 도착하지 않았어요
  [TO-FILL 8 · fällig vor VOL.11] — VOL.11에 실을게요.
  Counts: text.md 10, pdftotext print 10, web 10.
- .text.md internal-semantics grep all classes 0 (standalone
  serif/sans, colour codes, font names, SOP/proofread/lint/scratch/
  registry terms, FLOW OVERFLOW).
- Excerpt donor verbatim: weekly-direct
  issues/2026-w53/2026-w53-de-en frontmatter excerpt matches the
  KIT seed character for character and occurs in the edition text;
  exercises=150.
- Weekdays verified TZ='Europe/Berlin' date -d: 28 Dec Mon,
  29 Dec Tue, 31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun,
  5 Jan Tue, 6 Jan Wed, 8 Jan Fri (also 18 Dec Fri, 20 Dec Sun,
  27 Dec Sun) — all match print. Arithmetic recomputed:
  66,80−63=3,80; 14,60−13,90=70 Cent; chart 55/44/41;
  table 31/30/30/29 (gap 2); 393 je Quartal.
- ABSTRACT.txt: native Korean single line, no ASCII double quotes,
  150-문제 exercise frame (…을 소재로 한 연습 150문제, A2–B2 수준으로
  독일어 읽기를 배우는 한국어 독자를 위한 판), dates
  2026년 12월 28일–2027년 1월 3일, topics all from this issue,
  no "learn by reading the news" phrasing.

Scratch (logs, crops): /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-de-ko/
