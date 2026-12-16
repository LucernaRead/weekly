# NOT FINAL — independent proofread round 1, 2026-w52-ru-ko

Independent proofreader (new, sceptical). Read-only except this report.
SOP + weekly-git AGENTS.md + brief-proofreader.md + WEEKLY-KIT.md +
builder proofread-round1.md read in full. Core: core-ru (FINAL).
Korean layer checked sentence-by-sentence against the core Russian
explanation layer (full source diff content12/34/56/7/8 + bslib4,
790 diff lines), not against the KIT's claims.

## Four SHA — all match the assignment and the KIT

- text `2026-w52-ru-ko.text.md` 72,208 B
  `fcda31ca76f2c24a27a1a586e8d0622b90f07dd0029b9e31c60f298a1e829139`
- print `Lucerna-VOL9-ru-ko.pdf` 886,036 B, 8 pp
  `4533eef679123a158941a3ebfa50fea4b4ab7cdcd25ea4d039f64f2001ceb363`
- web q85 `Lucerna-VOL9-ru-ko.web.pdf` 936,558 B, 8 pp
  `0f09f74d8a26452c41a156b89ba7988155e565eba2e063ee7422ab7d86529235`
- ABSTRACT.txt 580 B
  `16eb3aa6db1cdbca843a7cc5a4df190f1215c1cc1b87dd0f65e5550dbaa9f50d`

## Findings (fix + rebuild + full re-proofread required)

1. **P5, КОЗА/ОВЦА/БАРАН box — wrong Korean word.**
   Printed: `козёл — 수염소.` Core: `козёл — самец козы.`
   수염소 is not the word for a male goat; it must be **숫염소**
   (cf. the correct 숫양 for баран in the same box). Visible on the
   P5 card and in text.md. This alone blocks FINAL.
2. **Ex. 106 note (P8 answers + text.md) — Korean spacing.**
   Printed: `лингвист = 언어 학자`. Must be one word **언어학자**
   (the P7 bridge itself correctly writes 언어를 연구하는 학자).
3. **Ex. 147 note — mistranslation of the key word.**
   Stem `пить ___ чай (A. горячий · B. холодный)`, key A, note
   `따뜻한 차` (warm tea). горячий = **뜨거운**; 따뜻한 blurs exactly
   the горячий/холодный contrast the item tests.
4. **Ex. 128 note — ungrammatical Korean.**
   `коньки — напрокат` rendered `대여하는 스케이트` ("skates that
   rent [things] out"). Must be 대여 스케이트 / 빌리는 스케이트.
5. **Ex. 124 note — non-standard Korean adjective.**
   `нишевый, 니치한`. 니치한 is not standard Korean; the edition
   itself glosses 니шевый correctly elsewhere as 작은 집단을 위한
   (P7, ex. 105/107). Use that or 니셰비.
6. **P6 chart title, Korean half — dropped qualifier.**
   Russian `ОЛИВЬЕ НА ЧЕТВЕРЫХ: ЦЕНА ПО РЕЦЕПТУ, РУБЛИ` (for four
   people) → Korean only `레시피별 가격(루블)`; the 4인분 qualifier
   is lost in the Korean half.
7. **KIT inaccuracies (edition itself unaffected, KIT must be fixed).**
   (a) KIT claims каникулы = 신년 연휴 "at all 3 occurrences"; the
   paper has 4 (P1 gloss, P2 band, P2 words note 트리와 신년 연휴에
   관한 네 단어, P7 golden) plus ABSTRACT. All are correctly
   신년 연휴; no 겨울방학 anywhere — the count in the KIT is wrong.
   (b) KIT claims band subtitles keep Russian with Korean appended;
   P8 band subtitle drops the Russian entirely
   (`Большой тест недели + все ответы` → `이번 주의 큰 시험과 모든 정답`).
   Translation is faithful; the KIT description is not.

Ambiguity (not counted as a defect, coordinator to adjudicate):
каток is rendered 링크 throughout (P2 reader call, P2 caption
링크 파빌리온, ex. 132/148 notes 링크에 가요/가기). 링크 is the
short form of 아이스링크 in skating usage, but for A2/B1 learners
it also reads as "link"; 스케이트장 would be unambiguous. Likewise
ABSTRACT `크렘린 주 트리` (главная ёлка) — 주 트리 is understandable
but ambiguous with 주 = state/province.

## Checked and clean

- **8 cards viewed full-size + crops** (P3 marginal, P7 golden,
  P8 stems, P1 head): no badge/image overlap, no overflow, no
  footer collision; P1/P2 photos and P7/P8 Morozko illustration
  clear of text, captions match images and credits
  (Retired electrician CC0; Bilibin public domain). P3 box title
  `ГЛАВНОЕ — КОРОТКО 핵심만 짧게` reaches the box right edge
  (boxtitle marginal) but crop shows 게 fully inside, not clipped.
  Cyrillic word spacing is tight in small stems (e.g. P8 ex. 118
  каникулыначинаются, P7 Поезд Деда) but pixel-identical in the
  core-ru FINAL cards — core-inherited, family-adjudicated
  non-defect (cf. fr-ru run-log), not introduced by this fan-out.
- **Russian frozen**: source diff vs core confined to the
  explanation layer (glosses, titles, instructions, notes, footer);
  articles, headlines, stems, keys, match sets, golden quotes,
  model text byte-identical. One Russian removal only: P8 band
  subtitle (finding 7b). TO-FILL ×19 verbatim in text.md, SVG and
  extracted print text, none filled. Assets byte-identical to core
  (4/4 SHA-256 equal). First line of text.md:
  `# Lucerna 러시아어 주간지 VOL.9 · 새해 카운트다운 · 러시아어 텍스트 · 한국어 해설`.
- **Korean layer otherwise faithful**: no added facts, no dropped
  qualifiers found outside finding 6; golden-sentence short glosses
  (P7) faithfully render the core short glosses, not the quotes
  (e.g. Главная ёлка… → 장식은 12월 22일에 마쳐요 = core
  «Украшение закончат 22 декабря»), all 8 checked. 연휴 always
  신년 연휴, выходной 쉬는 날 vs праздник 공휴일 kept distinct.
  Register: 해요체 throughout, no 합니다/입니다 mixing; 여러분
  consistent. No Russian explanation remnants in text.md
  (Пояснение/Страница/Дополните/Выберите/Составьте etc. absent).
- **150 answers**: note-set extracted and checked item by item
  against stems/articles; keys unchanged from core. Dates, numbers,
  names agree (그리고로비치, 볼로그다, 첼랴빈스크, 로코모티프 대
  CSKA, 357/610/253루블, 65개 도시). Only the note-wording defects
  2–5 above. Weekdays verified with `date -d` (Europe/Moscow):
  21 Dec 2026 Mon, 25 Fri, 27 Sun, 31 Thu; 1 Jan 2027 Fri,
  7 Thu, 10 Sun, 11 Mon; 6 Feb 2027 Sat — all as printed.
- **ABSTRACT**: Korean, one line, no ASCII double quotes; contains
  Lucerna, 러시아어, VOL.9, 150개 연습 문제, A2–B2; facts match the
  issue (22/25 Dec trees, 28–30 Dec work, 31 Dec–10 Jan 11-day
  신년 연휴, Bolshoi Nutcracker, figure-skating nationals,
  Ded Moroz train, Vologda, two olivier calculations, word of the
  year 니셰비).
- **KIT spot-checks measured**: card PNG sizes 8/8 as KIT; levels
  A2 41 / B1 84 / B2 25 and types 54/55/20/12/4/4/1 recount from
  sources = 150; freeze diff added CJK 2,985 / Latin 75 as KIT.

## Gates re-run by me

- occlusion_audit.py svg: selftest OK, **0 flags**.
- boxtitle_check.py: 123 titles, 1,037 body lines, 0 DEFECT /
  0 OBSERVE / 1 marginal (P3, crop-verified not clipped).
- spill_sweep.py: 39 boxes, 256 candidates, **0 SPILL**.
- p8.py extract: noted set **150 of 150**; compare vs core:
  **CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[]**.
- freeze.py diff core-vs-edition: added CJK 2,985 chars (Korean
  layer), added Latin 75 strings (furniture/credits) — adjudicated
  as KIT; source diff proves no core text changed.
- check_core.py: golden 8 (8th P7 only), BAD 0, gloss fails 0,
  orphan line-starts [], same-baseline collisions 0.
- pdftotext print = web byte-identical, 66,050 B each, TO-FILL ×19.
- pdffonts: NotoSansCJKkr / NotoSerifCJKkr (KR layer), Noto Serif /
  Noto Sans (Cyrillic), Newsreader, UnifrakturMaguntia — no SC face.
- freeze baseline (self-reproduction in scratch): attempted by me,
  timed out at 280 s under load with no output (BASE_RC=124) —
  KIT's 8/8 claim not independently reproduced this round.

## Verdict

**NOT FINAL** — findings 1–6 in the edition (1 is a wrong word on
the printed page), finding 7 in the KIT. Fix, rebuild, re-gate,
then a fresh full independent round.
