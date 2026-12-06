# WEEKLY KIT — The Lucerna English Weekly VOL.7 (2026-W50) · Reader Korean (ko)

Edition: `2026-w50-en-ko` (target English, reader Korean). Week 7–13 December
2026. VOL.7 (from `production/volumes.json`). 8 pages, 150 exercises, levels
A2–B2. Core `production/2026-w50/core-en/` finalized before fill-in (fix5;
print SHA `d7ae494e51476a95e45f412b02c474ab687463311cf5917c532fa7b6fbbeaf4d`).

English body text, numbers, facts and answer keys are frozen from the core —
only the explanation layer was written in Korean (glosses, notes, furniture,
answer notes, section instructions). TO-FILL items are kept verbatim.

## Deliverables

- Print PDF: `The-Lucerna-VOL7-en-ko.pdf`, 18,487,285 B, 8 pages, sha256
`186ff7a297ec7346f0c55c9c363874f0842401ab4362a34004302805578d024f`.
- Web PDF: `The-Lucerna-VOL7-en-ko.web.pdf`, 1,922,451 B, 8 pages, sha256
`a9251f956e67f0bd7115f49121cd695beffd56e2344c39a667117af8476dea37`
(< 7 MB; print=49470B web=49470B identical=True).
- Text: `2026-w50-en-ko.text.md`, 54,353 B, 1,333 lines, sha256
`7b5b7c299f5a29b4e83e12e1c7dae21681ced0ee5f0253b1aa73cbe3f34210c2`
(150 exercises, Answers appendix 1–150, exported from build sources).
- Cards: `cards/` P1–P8 PNG 1950×2700, 9,501,191 B total (8 files).
- ABSTRACT.txt: Korean, single line, no ASCII double quotes, 354 B, sha256
`c2e4b5449e234fa39a2cce992cba316cbe9b0fb778ddbe31746e9f4690712c6d`.
- Core fingerprint (verified untouched this round): print
`The-Lucerna-VOL7-en.pdf` 16,972,595 B sha256
`d7ae494e51476a95e45f412b02c474ab687463311cf5917c532fa7b6fbbeaf4d`; web
`The-Lucerna-VOL7-en.web.pdf` 1,741,679 B sha256
`70fe3cccc12881556a40bf06d5e58326a0aee7ba4d09acf18b02b2a71e68ae26`;
core text `2026-w50-en.text.md` 53,052 B sha256
`e253ba972730401b8c895e88e4fd523710ebd48854086937d04083c910f52f88`.

## Contents (frozen from core; see core WEEKLY-KIT.md for sources)

- P1 Front (A2) "Sunday Night, Britain Votes": SPOTY lead, Strictly
semi-final, jungle final; SEARCHES chart; contents; word of the week
"shortlist"; SPOTY trophy image; IN BRIEF; Lightning Quiz 4. Ex. 1–10.
- P2 Life (A2) "More Trains, More Seats — and Post It by Friday": new train
timetable, Royal Mail last posting dates, weather, schools break up;
Flying Scotsman image; DID YOU KNOW; AND YOU? (VOL.8); SAY IT strip.
Ex. 11–27.
- P3 Culture (A2→B1) "The Race for Christmas Number One": Xmas No.1 race,
Bake Off winner Moyin, cinema Wicked / Zootropolis 2; Christmas-tree cake
image; FIVE SENTENCES. Ex. 28–45.
- P4 Sport (B1) "France 40, South Africa 34 — and the Big Games": Nations
final, WWC 2035, Matchweek 15; White Horse Final 1923 image. Ex. 46–63.
- P5 Youth (B1) "Ally Pally Lights Up — and Two Dances to the Final": darts,
Strictly semi-final, Zootropolis 2; Alexandra Palace image. Ex. 64–81.
- P6 Deep Read (B2) "The Winter Bills — and the Reading Plan": energy bills
£2,166 +26%, curriculum / reading plan, Poundland administration; winter
chart; practice-bill box in col 3. Ex. 82–99.
- P7 Language in Hand (A2/B1/B2): words vote / chart; grammar present
simple / present perfect vs past simple / passive / second conditional;
8 golden sentences; 8 drills; 4 error-clinic items; toolbox; Readers'
Corner; NEXT WEEK VOL.8. Ex. 100–111.
- P8 Test (all levels): A cloze 8, B MCQ 9, C reading 4, D sentences 4,
E paraphrase 4, F matching 4, G dialogue 5, H writing 1 (model text
97 words). Answers 1–150 with short notes. Ex. 112–150.

## Measured quantification

- TOTAL exercises: **150** (registry continuous 1–150; by page
10/17/18/18/18/18/12/39, same as core).
- Flow end positions (this round's `run.py` re-run, 0 FLOW OVERFLOW /
HEAD TOO WIDE / BOX TITLE TOO WIDE): P1-headline 1743/1828; P1-countries 2264/2300; P1-quiz 2487/2560; P2-feature 875/1540; P2-ex 2231/2560; P3-main 2155/2560; P3-col3 1605/2560; P4-main 1279/2560; P4-col3 1739/2560; P5-main 1470/2560; P5-col3 1658/2560; P6-main 2442/2560; P6-col3 1288/2560; P7-main 1598/2560; P7-col3 1919/2560; P8-battery 1334/1555; P8-keys 2532/2560.
- P8 answers minimum font size: **answer-zone min=11.25pt median=11.25pt spans=380** (SOP §1.1 target 11.25pt; floor
9.75pt), measured from print-PDF spans on page 8 (answer zone) — same
method as core.
- P8 level chips vs core: core={'A2': 6, 'B1': 12, 'B2': 4} edition={'A2': 6, 'B1': 12, 'B2': 4}.

## Production history (this round)

- Fan-out-C (2026-12-01): explanation layer
translated from the core string inventory (`verify_maps.py`: 204 map keys
— 50 explanation strings + 154 P8 answer notes — all real core literals,
all 136 registry notes translated, 0 frozen-role collisions; key set
identical to fan-out-A). Furniture: footer `The Lucerna　영어 주간지 VOL.7　본문은 영어　해설은 한국어` (precedent: W50 de-ko furniture); gloss prefix `해설 — `; page `제 {n} 면 / 총 {total} 면`; P8 separator `— 제 {n} 면 —`; kicker spacing 19.2 (measured to match the core kicker width ≈1725px). No established `tables.py` furniture column for native `ko`; strings follow the shipped W50 ×KO editions.
- Fixes applied (explanation layer only, core English untouched; each fix
updated the map JSON and the built file by whole-literal replacement,
then the edition was fully rebuilt):
- No explanation-layer fixes beyond the map translation; first build passed all gates.
- `.text.md` exported from build sources (`export_text_fanout.py ko`):
54,353 B, registry cross-check vs core keydiff only [150]
(Q150 writing key "open question" translated, legitimate).

## Gates (all independently re-run this round on the final artifacts)

- `freeze.py baseline` (core self-reproduction, `freeze-baseline.log`):
**8/8 SVGs byte-identical**, shipped core SVGs unchanged.
- `freeze.py diff` core vs this edition (`gates/freeze-diff-ko.json`):
added CJK characters {'\u3000': 13, '매': 2, '주': 17, '한': 24, '번': 4, '영': 23, '어': 47, '권': 1, '에': 30, '서': 12, '지': 32, '금': 10, '화': 3, '제': 24, '가': 30, '되': 3, '는': 33, '일': 41, '읽': 11, '기': 78, '간': 13, '본': 9, '문': 25, '국': 10, '해': 28, '설': 21, '독': 3, '자': 15, '를': 16, '위': 7, '판': 1, '월': 15, '요': 52, '우': 34, '승': 7, '인': 7, '쇄': 1, '전': 3, '입': 5, '됩': 1, '니': 35, '다': 76, '헤': 1, '드': 11, '라': 4, '참': 6, '고': 30, '선': 6, '택': 4, '하': 28, '최': 3, '종': 1, '명': 2, '단': 21, '세': 35, '계': 4, '검': 3, '색': 3, '것': 2, '스': 13, '냅': 1, '사': 19, '진': 2, '말': 11, '관': 4, '심': 2, '도': 10, '루': 1, '동': 6, '안': 2, '변': 1, '합': 3, '상': 9, '대': 7, '적': 1, '이': 25, '며': 2, '정': 12, '확': 1, '횟': 1, '수': 13, '아': 10, '닙': 3, '쇼': 4, '트': 17, '리': 15, '면': 27, '을': 21, '답': 10, '르': 8, '은': 37, '쪽': 8, '있': 11, '습': 13, '총': 8, '차': 5, '시': 30, '표': 8, '앉': 1, '침': 1, '땅': 1, '의': 8, '얼': 1, '음': 2, '학': 5, '마': 6, '막': 3, '무': 2, '엇': 1, '할': 3, '건': 4, '장': 17, '갈': 1, '볼': 1, '크': 4, '카': 1, '부': 7, '칠': 1, '로': 20, '쓰': 22, '날': 3, '짜': 2, '방': 4, '법': 3, '호': 1, '찾': 1, '으': 7, '완': 6, '성': 5, '빈': 32, '칸': 32, '채': 32, '약': 5, '속': 4, '과': 11, '앞': 1, '연': 6, '결': 11, '많': 2, '팔': 3, '노': 2, '래': 3, '목': 3, '록': 2, '따': 1, '곡': 1, '터': 5, '넷': 1, '재': 4, '생': 3, '져': 4, '온': 4, '거': 6, '순': 6, '형': 7, '미': 3, '난': 2, '섯': 2, '누': 1, '구': 3, '디': 1, '슨': 1, '반': 2, '럭': 1, '비': 2, '점': 5, '작': 2, '실': 6, '뒤': 2, '경': 4, '회': 2, '열': 2, '소': 2, '끝': 2, '짧': 2, '살': 1, '숫': 2, '배': 1, '현': 3, '행': 2, '나': 2, '벽': 1, '례': 1, '격': 2, '내': 4, '야': 2, '돈': 1, '두': 2, '집': 4, '겨': 1, '울': 1, '청': 3, '뿐': 1, '때': 5, '까': 3, '투': 2, '람': 1, '공': 1, '씁': 5, '났': 2, '던': 1, '중': 3, '분': 2, '않': 2, '신': 3, '그': 1, '외': 1, '워': 1, '렇': 1, '게': 1, '쓸': 1, '넣': 1, '치': 5, '편': 10, '싣': 1, '겠': 1, '했': 2, '감': 2, '착': 3, '없': 2, '려': 2, '또': 1, '보': 7, '름': 2, '알': 1, '만': 1, '립': 1, '모': 3, '양': 1, '여': 2, '쓴': 1, '직': 1, '든': 1, '준': 5, '토': 6, '질': 1, '먼': 1, '저': 1, '좌': 1, '석': 1, '포': 1, '싱': 1, '글': 3, '림': 1, '퍼': 1, '럼': 1, '개': 4, '유': 1, '쫓': 1, '플': 1, '체': 2, '웃': 1, '너': 1, '파': 6, '운': 6, '오': 3, '릅': 2, '달': 1, '취': 1, '층': 1, '랜': 2, '평': 1, '년': 2, '와': 2, '함': 2, '께': 2, '태': 1, '액': 1, '칭': 4, '복': 2, '컵': 1, '팀': 1, '피': 1, '봉': 1, '교': 2, '납': 1, '들': 2, '갔': 1, '릭': 1, '틀': 1, '톰': 3, '맨': 1, '님': 1, '옵': 1, '불': 1, '규': 1, '칙': 1, '급': 1, '발': 1, '송': 1, '용': 2, '식': 1, '범': 1}, added Latin strings
160 — all Korean explanation layer (furniture,
glosses, instructions, answer notes). No article text removed.
`verify_maps.py`: 0 problems.
- `p8.py extract` (`gates/p8-extract-ko.json`): noted set
**85/150**.
`p8.py compare` vs core (`gates/p8-compare-ko.json`):
**EXTRA_ONLY**,
missing=[] extra=[1, 4, 6, 9, 19, 41, 71, 73, 90, 95, 100] keydiff=[150]
(Q150 key translated, see above).
- `occlusion_audit.py` (`gates/occlusion-ko.json`): selftest OK (6
planted classes fired, clean controls silent); **0 flags**,
core 0 flags, NEW vs core 0.
- Column-head / overflow sweep `sweep_en.py` (`gates/sweep-ko.json`,
text right edge >1890 or y>2690): **0 flags**.
- Boxtitle / cream-box true-ink check `boxtitle_check.py`: **0 DEFECT**
(all 20 box titles + body lines inside their boxes; any caption
shortening is recorded under Production history).
- Print/Web text layer: pages 8/8 posdiff=0 msdiff=0 P1:805/805:pos0:ms0 P2:877/877:pos0:ms0 P3:1016/1016:pos0:ms0 P4:836/836:pos0:ms0 P5:932/932:pos0:ms0 P6:1052/1052:pos0:ms0 P7:843/843:pos0:ms0 P8:1686/1686:pos0:ms0; print=49470B web=49470B identical=True.
- §1.1 SVG audit (in `gates/gates-ko.json`): off-palette={} gold=False stroked_rects=0 VOL.7=11(core 11) paper_fills=8 footer_dot=0.
- 8-card visual check (cards P1–P8, `gates/qc-ko/`): **8/8 pass** —
P1 top banner / masthead / Korean explanation line spacing clean, no
collision; no overflow, overlap or footer intrusion on any page.

## TO-FILL 4 items (core KIT, kept verbatim — fill before printing, never invent)

- T1 SPOTY: shortlist revealed Mon 2026-12-07; winner announced Sun
2026-12-13 evening. P1 box "THE WINNER — TO BE FILLED IN" (shortlist
names + winner). Korean box: "우승자는 인쇄 전에 기입됩니다".
- T2 Strictly semi-final list: out Sun 2026-12-06 evening (Musicals
Week results). P5 box "SEMI-FINAL LIST — TO BE FILLED IN".
- T3 I'm a Celebrity final: listings point to Mon 2026-12-07 9pm ITV1,
but ITV has NOT confirmed the date; winner also unknown. P1 box "THE
JUNGLE — TO BE FILLED IN" (date + winner). Re-verify at press time.
- T4 Matchweek 15 results: played 2026-12-12–14. P4 box "MATCHWEEK 15
— TO BE FILLED IN" (results only; fixtures are printed).
- Total 4, all marked in the issue with tags (verified in
`.text.md`: T1/T2/T3/T4 present, 4/4).

## Images (frozen from core; all public domain / CC0, Wikimedia Commons)

- P1 `spoty.jpg` — SPOTY trophy, silver TV camera. Public domain.
Parrot of Doom.
- P2 `scotsman.jpg` — Flying Scotsman steam train, 2005. Public domain.
Mjirlam.
- P3 `xmascake.jpg` — Christmas-tree cake. CC0. Sarah Stierch.
- P4 `whitehorse1923.jpg` — 1923 FA Cup Final crowd, Wembley ("White
Horse Final"). Public domain. Unknown author. (Reused from W49.)
- P5 `allypally.jpg` — Alexandra Palace, vintage postcard. Public
domain. Mark Crombie.
- P7 `johnson.jpg` — Samuel Johnson by Sir Joshua Reynolds, 1772.
Public domain. (Reused from W49.)
- P8 `readingroom.jpg` — Main Reading Room, Library of Congress. Public
domain. Carol M. Highsmith. (Reused from W49.)
- Masthead `lucerna-moth.svg` — vector moth brand mark (reused).

## Reproduce

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-en-ko
# under the render lock (see hidden_files/w50/render.lock.d/owner.txt),
# memory available >= 500 MB, TMPDIR under workspace scratch:
TMPDIR=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-C/tmp \
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/weekly-git/tools/webpdf.py svg/ The-Lucerna-VOL7-en-ko.web.pdf
# text export + gates (no lock needed):
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-C/export_text_fanout.py ko
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-fanout-C/gates_post.py ko
```

Logs: `hidden_files/w50/scratch-en-fanout-C/` — `build-ko.log`,
`lock-wait-ko.log`, `render-ko.log`, `webpdf-ko.log`, `freeze-baseline.log`,
`gates/gates-ko.json`, `gates/freeze-diff-ko.json`,
`gates/p8-extract-ko.json`, `gates/p8-compare-ko.json`,
`gates/occlusion-ko.json`, `gates/sweep-ko.json`.

## Sync: core-en fix6 (F1) — 2026-12-05

- F1 (P8 Q126 double-correct-answer) synced from core-en fix6; source was
  already in place, verified before render (`content8.py:52`, new stem, key B,
  Korean gloss `요금이 443파운드 오릅니다` kept). Full re-render + gates this round.
- Products: print PDF 18,487,301 B (`68fd072f…`), web PDF 1,922,473 B
  (`829f90d9…`), `.text.md` 54,368 B (`0d0674f0…`). Only `p8-test.svg`
  changed vs pre-sync (P1–P7 byte-identical).
- Gates ALL PASS: p8 compare EXTRA_ONLY ([150] translated Q150 label),
  freeze repro 8/8, print/web text identical (49,485 B), P8 answer min
  11.25pt, occlusion 0, boxtitle 0, spill 1 (known core-inherited P1
  +10.4px `Palace. (p. 5)`, not fixed), F1 five-layer verify 17/17
  (L3/L4 PDF checks fixed for extraction artifacts: `선택지:` label
  interleaved, Korean gloss spaces dropped in extraction), QC cards 8/8
  visual PASS.
- Detail: `SYNC-LOG.md`. Sync complete ≠ final; standalone full proofread
  still required before delivery. No re-proof assigned in this round.

## Status

- Not proofread as a standalone edition: this KIT records the fan-out
build + mechanical gates only. Standalone full proofread (one whole
round, zero findings) is still required before delivery. No insert,
no commit, no push, no Discord in this round.
