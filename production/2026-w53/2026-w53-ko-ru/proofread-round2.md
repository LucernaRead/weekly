# Proofread round 2 — independent, 2026-w53-ko-ru (VOL.10)

**Verdict: NOT FINAL** — 4 Russian explanation-layer problems below.
Everything else in the full round passed (details after the list).
No files changed by this round except this report; no insert/commit.

Method: SOP read in full; WEEKLY-KIT.md, SYNC-LOG.md and builder
round 1 read but not trusted; all 8 rendered cards viewed; Russian
layer read page by page in text.md + SVG text nodes + P8 answer
notes extracted in reading order; enlarged crops of P7 clinic, P8
notes, P1 «В цифрах» box, P3 «Календарь» box, P6 flu head (scratch
`scratch-proof-ko-ru/qc/`, no f-prefix names); mechanical gates
re-run by me; dates re-checked with `date -d` (Asia/Seoul).

## Problems (all Russian layer only; Korean frozen text untouched)

1. **P7 «Строки недели (дословно)» + P8 Q138 key — mistranslation.**
   Printed: «Дом ттоккука — лунный Новый год.»
   Korean: 「떡국의 본자리는 설날이에요」 — 본자리 is "proper place",
   not "house/home"; the core's own gloss is 年糕汤的本位是春节.
   The section is labelled (дословно) = literal, so a metaphorical
   «Дом» is wrong here, and Q138 is a sanctioned translation key
   (keydiff), so the key must model the accurate rendering.
   Fix: «Настоящее место ттоккука — лунный Новый год.» (cf. the
   edition's own correct notes 13/125: «Ттоккук — для лунного
   Нового года»).

2. **P7 «Строки недели (дословно)» + P8 Q126 note — dropped word,
   meaning changed.**
   Printed: «Записи у каждого свои.»
   Korean: 「기록 방식은 사람마다 달라요」 = the *way* of keeping
   records differs per person (core: 记录方式因人而异). 방식 is
   dropped, turning "methods differ" into "records are one's own".
   Fix: «Способ ведения записей у каждого свой.» in both places.

3. **P7 pattern note — un-Russian phrasing.**
   Printed: «Конструкция -기 전에: "перед тем как", действие первым.»
   «действие первым» is not a Russian sentence (первым has nothing
   to attach to) and does not teach the order.
   Fix: «…: "перед тем как"; первым выполняется действие.»

4. **P2 gloss — wrong equivalent.**
   Printed: «평년 средний год» (in «전망 прогноз, 평년 средний год,
   장갑 перчатки, 챙기다 готовить»).
   평년 is the normal/climatological year (core gloss: 常年), used
   in the article as "warmer than normal" (평년보다 높을 확률 40%).
   «средний год» does not mean that in Russian.
   Fix: «평년 обычный год» (or «климатическая норма» if it fits the
   19px two-line gloss box).

Minor, not counted above but worth fixing in the same pass:
P7 quote «Главный приз объявят в прямом эфире в тот вечер» drops
결과 (results) from 「대상 결과는 그 밤 생방송에서 나와요」 under the
(дословно) label — «Результаты главного приза объявят…» is exact.
P2 gloss «떡국 суп» is generic where the core has 年糕汤; «суп
ттоккук» fits the same space.

## Four SHA — recomputed, all match the builder's

- text.md 42,573 B
  `a84c880da84ea7070b2ff7bec6ad62e80c8f2ade7feaab6171add13965f47bce`
- print PDF 827,099 B
  `ece07ed72ad353bf6d02dae6a8050c109a74f9a023c93fb9372a96d71aa88e85`
- web PDF 1,402,625 B
  `17d0f41ac1e20b585f18d15600e53a3223c244dda2f1f2009b07ec1dc6d74636`
- ABSTRACT.txt 856 B
  `0c8b3ccd30d598054fee8286579b3ee69a9c4ed5e80d31988d3e5a364e754020`

## Mechanical gates — re-run by me, all green

- `occlusion_audit.py svg`: selftest fired, **0 flags**.
- `boxtitle_check.py`: 77 titles, 1010 body lines, **0 DEFECT /
  0 OBSERVE / 0 marginal**.
- `spill_sweep.py`: 53 boxes, **0 SPILL** (388 OBSERVE, same
  adjudicated non-spill set as builder).
- `p8.py compare` vs core: **CLEAN**, 150/150 noted both sides,
  missing=[], extra=0, keydiff=[137, 138, 139] exactly.
- `freeze.py diff` vs core-ko: added CJK = **5** total, all P7
  (날/에/기/번/전, each verified in situ inside Russian clinic /
  pattern notes); every other page added CJK 0. Korean core text
  otherwise byte-frozen; removed CJK is the Chinese layer.
- `check_core.py`: gloss fails 0, P7 quotes 8/8 verbatim, orphan 0.
  `check_gloss.py`: gloss fails 0.
- `style_check.py`: 8 pages; min font P1–P4/P7 11.62pt, P5–P6
  12.75pt, P8 9.98pt (≥9.75 floor); badges 138 (A2 44/B1 70/B2 24),
  no mismatches; fills outside §1.1 palette are exactly the core's
  moth/chart colours (fill set byte-identical to core-ko).
- `pdf_edge_scan.py`: 8 pages, **0 TOUCH, 0 NEAR**.
- pdftotext print = web byte-identical, 56,930 B (>0); both 8 pages.
- pdffonts (print + web): Noto Sans (Cyrillic/Latin), Noto Serif/Sans
  CJK **KR only**, Newsreader, UnifrakturMaguntia — **no SC face**;
  Han ideographs in text.md = 0, U+FFFD = 0.

## Content checks that passed

- **Russian layer, page by page**: case/aspect/prepositions clean
  apart from items 1–4; Russian date/time/number style consistent
  (31 декабря, 20:50, 10 700 / 28 000 / 210 000 with NBSP, decimal
  comma 48,6 / 20,1); «единственно верного ответа нет» present at
  Q150 (split across lines, intact); «по 31 декабря включительно»
  at Q92, plus «по 3 января включительно» Q107 and «24 декабря —
  3 января включительно» Q108 — all correct inclusive usage.
  No Chinese explanation residue anywhere (Han = 0).
- **Furniture vs 2026-w52-ko-ru**: foot line, page line, gloss
  prefix «Пояснение — », «Один номер в неделю» verbatim; only
  VOL.9→VOL.10 changed (checked in SVG text nodes, 8/8 pages).
- **Cyrillic seams**: full-book node scan (no double spaces, no
  space-before-punctuation, no swallowed parenthesis/dash) plus
  enlarged crops — P7 clinic Cyrillic↔Hangul seams (은/번/가/날),
  pattern dash «-기 전에», P8 all 150 notes incl. «-에», «-회»,
  «-부터 -까지»: no abutment, no extra space, no eaten punctuation.
- **Layout adaptations**: gloss 19px (bslib4.py:231) — every gloss
  box 2 lines, no overflow on any card; P6 flu head 24px
  (content56.py:148 vs core 25px), Korean head text unchanged,
  fits its column; P1 «В цифрах» and P3 «Календарь» box titles
  semantically match their boxes (숫자로 보는 이번 주 / 연말 문화
  달력) and sit inside the box edge on the rendered cards.
- **Answers 1–150**: every key + Russian note re-checked against
  stems/articles/chart (incl. chart arithmetic 210k−115k=95k,
  210+115+105=430k; wage +380; 40/40/20). Q137–139 Russian keys
  checked word by word (Q138 is problem 1); Q140 RU→KO stem
  «С пятницы по воскресенье — три дня выходных.» with Korean key
  금요일부터 일요일까지 사흘 연휴예요 — correct direction and key.
  Numbering continuous 1–150, page distribution 10/18×5/12/38.
- **TO-FILL**: exactly 14, same strings in same order as core,
  none pre-filled, no answer depends on any of them (all 150 keys
  derivable from printed text).
- **Images**: 6 printed, hashes match sunrise/ddp/concert/basket/
  rink1893/ski; `assets/flu.jpg` (30,138 B) is **not** embedded in
  any SVG and does not appear on any card — builder's claim verified.
- **ABSTRACT**: Russian, single line, no ASCII double quotes,
  practice framing «150 упражнений по темам этой недели», facts
  match the issue (33 strikes, 7:31, 37 groups, 10 700, 10%).
- **Excerpt seed**: 「12월 31일 목요일 밤, 보신각 종이 울려요. 자정에
  서른세 번 울려요. 1월 1일 금요일 아침에는 첫 해가 떠요.」 present
  verbatim in text.md and core; exercises = 150.
- **Dates/weekdays** (`TZ=Asia/Seoul date -d`): 2026-12-24 Thu,
  25 Fri, 26 Sat, 28 Mon, 29 Tue, 30 Wed, 31 Thu; 2027-01-01 Fri,
  02 Sat, 03 Sun, 09 Sat, 10 Sun, 15 Fri; 2027-02-04 Thu, 02-07 Sun
  — all as printed.
- **Reader surfaces**: no internal semantics (0 hits for 译注 /
  VOL.9 / 2026-w52 / ko-zh-cn / TODO / FIXME / SOP / proofread /
  occlusion / core-ko); pairing badge visible in every foot line
  (КОРЕЙСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.10 · Корейский текст · Пояснения на
  русском · Страница N из 8).
- **8 cards viewed**: no overflow, overlap, truncation, wrong
  image/caption, or footer intrusion on any page.

## Conclusion

NOT FINAL solely for problems 1–4 (Russian layer; three are
one-line wording fixes, one gloss word). After fixing, re-render
and a fresh full independent round is required per SOP §8 — the
fix touches P2/P7/P8, so gloss fit (19px box) and P8 note fit
must be re-verified on the rendered cards, and the four SHA will
change.
