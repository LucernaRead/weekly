# Proofread round 1 — builder self-check, 2026-w52-ru-ko

Builder self-check only. NOT independent, NOT FINAL.

## Scope checked

- Takeover audit: first builder's progress (translation map, build,
  gates) verified against core-ru FINAL + four SHA before continuing;
  credible, continued rather than redone.
- Full read of the Korean explanation layer: all 347 map entries
  (old → new) plus the exported text (`2026-w52-ru-ko.text.md`,
  150 exercises, 306 blocks) — glosses, bridges, bylines, captions,
  word lists, instructions, registry notes, P7 clinic/etymology/
  disclosure/golden glosses, P8 writing bridge and answers furniture,
  footer/page lines. No Russian explanation remnants
  (Пояснение/Страница/Ответы/Уровень/Фото: etc. absent from text.md).
- Defect classes: shortening — golden glosses and reader-call checked
  qualifier by qualifier (one drop found, fixed); added facts — none,
  every Korean line traces to its core gloss; first line — masthead
  Lucerna + 러시아어 주간지 + VOL.9 + 새해 카운트다운 theme present;
  box titles bilingual, boxtitle 0 DEFECT (1 marginal at box edge,
  card-checked, not clipped); KIT numbers all measured this build;
  CJK layer KR faces only (pdffonts), seams scanned (no Hangul
  directly against Cyrillic/Latin), grey right-edge notes NOTE_RIGHT.
- 연휴: 3 occurrences, all 신년 연휴 (P1 gloss, P2 band, P7 golden);
  выходной 쉬는 날 vs праздник 공휴일 kept distinct throughout.
  Person/register: 해요체 throughout, no 합니다/입니다 mixing.
- All 150 registry notes checked against keys: dates, numbers, names
  (볼로그다, 첼랴빈스크, 그리고로비치, 로코모티프 대 CSKA) and
  definitions agree with Russian stems/articles.
- Weekdays verified with `date -d` (Europe/Moscow): 21 Dec 2026
  Monday … 27 Sunday, 28 Monday, 30 Wednesday, 31 Thursday;
  1 Jan 2027 Friday, 7 Jan Thursday, 10 Jan Sunday, 11 Jan Monday,
  6 Feb 2027 Saturday. Printed dates/weekdays agree.
- Golden sentences 8 ×2 (8th P7 only, as core), BAD 0.
  TO-FILL ×19 verbatim in SVG, text.md and extracted print text.
- 8 cards viewed at full size: no overflow, overlap, clipped title
  or footer collision; P8 Morozko caption above footer rule.
- Mechanical gates: see WEEKLY-KIT.md §Gates (TOTAL 150 zero
  warnings; occlusion 0; p8 extract 150/150, compare CLEAN
  keydiff=[]; freeze baseline 8/8; pdftotext print = web identical;
  web q85 diff max 0.000190 after q80 0.000533 exceeded the guide).

## Findings (all fixed before final render, rebuilt + re-gated)

1. 그리예로비치 → 그리고로비치 (Grigorovich transliteration, ex. 30 note).
2. 명절 상 위의 올리비예 → 새해 상 위의 올리비예 (P2 word list).
3. `с наступающим` gloss 명절이 다가와요 → 곧 새해예요 (ex. 140 note).
4. P2 reader-call Korean had dropped the core qualifier
   (страница 7, «Письма читателей») — restored as VOL.10(7면 독자 편지).
5. Print PDF 3,782,949 B after flate q80 → font_dedup → 886,036 B.
   Web q80 render diff 0.000533 > 0.0005 → q85, max 0.000190.

No other defects found in the Korean layer. Russian core text was not
re-proofread here (core round-4 independent FINAL) and not modified.

## Verdict

Builder self-check complete; edition ready for independent proofread.
This round does not certify FINAL.
