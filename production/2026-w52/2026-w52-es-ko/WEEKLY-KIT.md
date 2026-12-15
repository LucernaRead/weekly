# WEEKLY KIT — La Lucerna Spanish Weekly, VOL.9 (2026-W52, 21–27 Dec 2026)

Fan-out edition (target=es, reader=ko). 8 pages, 150 exercises, A2–B2.
Predecessor translated the Korean layer and gated the SVG; takeover
2026-12-15 verified progress, fixed décimo/presidir glosses (below),
rebuilt, re-gated, rendered and compressed. Round-2 independent proofread
(NOT FINAL: décimo per-share qualifier missing on amounts, And-you /
PARA SEGUIR qualifiers dropped, letters disclosure incomplete, P5 number
boxes, P7 phrasing) fixed 2026-12-15 in the Korean layer only, same-class
sweep edition-wide, re-rendered and re-gated; awaiting a fresh full
independent proofread round. Round-3 independent proofread
(NOT FINAL: golden-sentence-8 first amount unqualified, décimo count
19 vs measured 20, P3 PARA SEGUIR qualifier, P4 And-you acera/equipo,
letters disclosure al cierre) fixed 2026-12-15 in the Korean layer
only, same-class sweep edition-wide, re-rendered and re-gated;
awaiting a fresh full independent proofread round. No insert, no
commit, no push.
Spanish core frozen from core-es (independent proofread round 3 FINAL);
only the explanation layer is Korean (glosses, notes, furniture, answer
notes, instructions). TO-FILL slots and the 29-N proclamation wording are
verbatim; no party seats printed as official.

## Spec
- Masthead VOL.9, week of 21–27 December 2026. Pairing visible:
  본문은 스페인어　해설은 한국어 — 한국어 독자를 위한 판 (masthead) and footer
  La Lucerna　스페인어 주간지 VOL.9　텍스트는 스페인어　해설은 한국어 +
  제 N 면 / 총 8 면 on every page.
- Exercises 150; by page 10/18/18/18/18/18/12/38; by level A2 48 /
  B1 74 / B2 28; by type 문장 완성 47, 객관식 52, 단어 짝짓기 16,
  문장 만들기 7, 문장 바꾸기 6, 옳고 그름 판단 4, 빈칸 채우기 13,
  번역 4, 쓰기 1. P8 model text 89 words. P8 answers minimum font
  10.12pt; last answer baseline SVG y=2551.30, footer rule y=2596,
  clearance 44.70px.
- Contents identical to the core: P1 El Gordo Tue 22 9:00 Teatro Real;
  P2 Christmas at home (Nochebuena, OCU table +8.6%, Reyes letter);
  P3 «Corazonada» advert, markets, cinema; P4 La Liga matchday 17 and
  Christmas break, San Silvestre; P5 second-hand presents, surveys,
  Stranger Things vol. 2 Fri 25; P6 new Cortes Wed 23 10:00, 29-N
  proclamation status (not complete at 14 Dec close; no party seats
  printed as official), lottery odds and tax; P7 future simple /
  compartir + me gustaría / cuando + subjunctive, word of the week
  compartir, editor example letter + disclosure, 8 sentences quoted
  from this issue, VOL.10 preview; P8 assessment + all answers.
- Korean layer native-written; qualifiers preserved (décimo =
  복권 10분의 1 몫 한 장 at every gloss/note/amount — 20 visible places
  after the round-3 fix (SVG 몫 count P1 6 + P3 1 + P7 2 + P8 11 = 20;
  pdftotext whitespace-stripped 10분의1몫 also 20; incl. P1 LOS PREMIOS
  2nd/3rd/4th/5th/pedrea, P7 golden sentences 1 and 8 with both amounts
  qualified, answer notes Q8/Q86/Q88/Q96/Q127);
  presidir = 의회를 주재하다 / 연령 의장단이 주재, not 의장이 되다;
  fiesta = 공휴일, parón = 휴식기, 연휴 0 occurrences; survey
  denominators/institutions kept: 56% 고려 Milanuncios/Appinio,
  42.7% of 18–24 Shopfully/YouGov, 31% 구매의 어느 한 단계에서 AI / 73% 오프라인
  OBS, OCU 17종·7도시·11월 말·전국 단일 가격 아님, proclamación
  12월 14일 마감 때 아직 미완료, tax per-décimo 40,000 면세).

## TO-FILL (10 spots, verbatim from the core)
1. P1 El Gordo winning number and place of sale (SELAE, after Tue 22).
2. P2 king's message theme (Thu 24 21:00, Casa Real text only).
3. P2 OCU third price check before Nochebuena (with its date).
4. P3 Jumanji opening-weekend box office (distributor figures).
5. P4 matchday 17 results incl. Athletic–Betis (3 spots: article,
   results box, table note; LaLiga official).
6. P4 San Silvestre Salmantina results (Sun 27).
7. P6 29-N proclamation date and official publication (specialist
   fill task; this edition only mirrors the status).
8. P6 Congreso and Senado presidents (after Wed 23 sitting).
Counts: SVG 10, text.md 10, pdftotext print 10, web 10.

## Target identity (fan-out proof)
- Core four SHA-256 re-verified, all matched core KIT: text
  57d9c792bc17a8eaffed6ba498c9e71b91292115230386fb1b37d2d1b20ede5f
  (53,052 B), print
  b0b9ba23aa110bccb6ee51c4ec0d2f7c37c8cfc45970235587d2abbd894a9c57
  (2,429,198 B), web
  be76b5d67fc5e7172164686d1b8d77dd6e0e96989926e2cd90f0a84ef2927e86
  (711,879 B), ABSTRACT
  4d55d5eb1ba4064da3cf2415c33486a6e30af5c0bc7538f3248f7e995a1ae988
  (244 B).
- freeze.py baseline: core 8/8 SVG byte-identical, core integrity intact.
- freeze.py diff core→edition (round-3 fix): added CJK 3,695 chars =
  Korean explanation layer; added Latin strings 121, per-page sets
  identical to round 2, adjudicated as gloss-term fragments / P8
  reflow, no new Spanish core text.
- checks.py PASS: 8 golden sentences verbatim ×2 (body + P7), badge ×1,
  footer ×8, TO-FILL 10, Han ideographs 0, no internal labels,
  page lines 1–8 ×1 each.
- p8.py compare: CLEAN, 150/150 both, missing=[] extra=0,
  keydiff=[137,138] (reader-language translation keys; note-set equal).
- Junction scan (round-3 fix): 577 junctions, min gap 1.124px =
  0.843pt, below 0.5pt: 0 (D2 trailing-space fix + D2d guard, KR face).

## Build / repro commands
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-es-ko
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python checks.py
# render under tools/render.lock.d atomic mkdir + owner.txt, memory
# gate available >=500MB, tight poll, release only own lock:
# render.py does cards PNG, print raw -> flate_to_jpeg q80, webpdf.py
# web raw -> flate_to_jpeg q80; then font_dedup on print:
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py La-Lucerna-VOL9-es-ko.pdf <deduped.pdf>
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w52/core-es --core-svg production/2026-w52/core-es/svg --out <scratch>/freeze-base-takeover3
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w52/core-es/svg --edition-svg production/2026-w52/2026-w52-es-ko/svg --json <scratch>/freeze-diff-takeover3.json
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w52/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w52/2026-w52-es-ko/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w52/2026-w52-es-ko/svg --core production/2026-w52/core-es/svg --json <scratch>/occlusion-takeover3.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w52/2026-w52-es-ko --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2026-w52/2026-w52-es-ko --json-dir <scratch>
tools/venv/bin/python tools/style_check.py production/2026-w52/2026-w52-es-ko/La-Lucerna-VOL9-es-ko.pdf production/2026-w52/2026-w52-es-ko/svg
pdftotext La-Lucerna-VOL9-es-ko.pdf print.txt
pdftotext La-Lucerna-VOL9-es-ko-web.pdf web.txt   # byte-identical
```
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-es-ko/
(map.json, apply_map.py, fix_takeover3.py, render_takeover7.py, logs,
gate JSON, fat print/web PDFs). Round-2 fix scratch:
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fix-es-ko-r2/
(fix_r2.py counted replacements, render_driver_r2.py, gate JSON/logs,
fat PDFs). Round-3 fix scratch:
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fix-es-ko-r3/
(fix_r3.py counted replacements, render_driver_r3.py, gate JSON/logs,
fat PDFs).

## Measurements
- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; MODELO 89.
- occlusion_audit: selftest OK (6 planted classes), 0 flags,
  NEW vs core 0. boxtitle_check: 69 titles, 845 body lines, 0 DEFECT.
  spill_sweep: 38 boxes, 246 candidates, 0 SPILL.
- style_check rc=0: 8 pages, paper #fbfaf6, badges 138 mismatch 0;
  font minima P1/P3/P5/P7 11.62pt, P2/P4/P6 12.75pt, P8 10.12pt.
- Dates/weekdays verified `TZ='Europe/Madrid' date -d`: 21 Mon – 27 Sun,
  28 Mon, 31 Thu, 2027-01-05 Tue, 01-06 Wed, 2027-03-22 Mon.
- pdftotext print vs web byte-identical, 57,660 bytes. Both PDFs
  8 pages, 1462.5×2025 pt.
- Print PDF La-Lucerna-VOL9-es-ko.pdf: 528,734 B (raw 4,000,297 ->
  flate q80 3,423,409 -> font_dedup 528,734, 4 KR families merged);
  render mean-abs-diff fat vs final worst page 0.000056.
- Web PDF La-Lucerna-VOL9-es-ko-web.pdf: 648,954 B (webpdf raw 786,225
  -> flate_to_jpeg q80 648,954); render diff worst page 0.000148
  (≤0.0005 gate, q80 kept, q85 not needed), text layer byte-identical.
- pdffonts print/web: NotoSans/Serif CJK KR (kr) subsets only,
  0 SC/TC/JP faces; Latin Newsreader, masthead UnifrakturMaguntia;
  web Lucerna* subsets. Korean glyph forms verified on cards.
- 8 cards viewed (round-3 fix, 2026-12-15): no overflow/overlap/footer
  intrusion; badge P1 and footer pairing visible every page;
  images credited as core (PD Teatro Real 1890, book of hours,
  swan pen; editorial line illustrations P3/P5 labelled).
- Render lock: claimed atomically 2026-12-15T18:44:59Z after 12,923
  tight polls (avail 1587MB ≥500MB), render rc=0, own lock released.
  No other lock touched.
- text.md first line: # La Lucerna　스페인어 주간지 VOL.9, theme line
  with dates/150문제/A2–B2; 8 page sections with box titles in order.
- ABSTRACT.txt: Korean single line, no ASCII double quotes, 395 B.

## Files & SHA256
- 2026-w52-es-ko.text.md — 57,494 B — 025fa3f7c5bcf2b64ed1f1befb7965a90d451a3704cfc5499ae04f0c3dcfba0c
- La-Lucerna-VOL9-es-ko.pdf — 528,734 B — 50bfd7550f85dbc8b4ae4279b0687c81e72f8defd52f097148547f617aea55f7
- La-Lucerna-VOL9-es-ko-web.pdf — 648,954 B — c90fe4bb86080150e8d5226c686902b8982ac58131e2b3e51e3b57554ed8d160
- ABSTRACT.txt — 395 B — 8a2d8e3fb6f5c14557a0d1ff27e1c48fc8517bcfb9f154dca56f92e385be4b78

## Proofread
proofread-round1.md: builder self-check (not FINAL).
proofread-round2-independent.md: NOT FINAL (6 issue groups);
all fixed 2026-12-15 (Korean layer only) + same-class sweep,
re-rendered, re-gated.
proofread-round3-independent.md: NOT FINAL (5 items); all fixed
2026-12-15 (Korean layer only) + same-class sweep, re-rendered,
re-gated. Awaiting a fresh full independent proofread round;
not self-certified FINAL.
Not inserted/committed/pushed.
