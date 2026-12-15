# FIX LOG — 2026-w52-ko-ru round-2 independent proofread fixes (2026-12-14)

Source: `proofread-round2-independent.md` (NOT FINAL, 8 groups). Korean core
frozen, untouched; only the Russian explanation layer + ABSTRACT + KIT changed.
No insert / commit / push. TO-FILL 7 preserved verbatim. 150 exercises.
Fix script (count-verified, two-phase):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-ko-ru-fix2/fix_round2.py`
(23 literal replacements, all counts verified before writing).

## Fixes, group by group

1. **30주년 anniversary, not 30th edition** — Q6 note
   `SBS Gayo Daejeon в этом году — 30-й.` → `SBS Gayo Daejeon отмечает 30-летие.`;
   Q35 note `SBS Gayo Daejeon: 30-й по счёту.` → `SBS Gayo Daejeon: 30-летие.`
2. **65세 이상 = 65 and over (≥65)** — Q88 `Старше 65: 68,4% …` →
   `65 лет и старше: 68,4% госпитализированных.`; Q92 `Вакцинированы старше 65: 77,3%.`
   → `Вакцинированы 65 лет и старше: 77,3%.`; Q100 `Вакцинация: дети 65,6% < старше 65, 77,3%.`
   → `Прививки: дети 65,6% < 65 лет и старше, 77,3%.`
3. **지난 절기 (previous season) restored** — Q98
   `49-я неделя: больше чем вдвое выше пика сезона, 708.` →
   `49-я нед.: более чем вдвое выше пика прошлого сезона (708).`
4. **30-day window + reporting basis** — Q99
   `Смерти: подтверждение за 30 дней до смерти.` →
   `Отчёты: подтвержд. в течение 30 дней до смерти.`
5. **Denominator object restored** — Q90
   `7–12 лет: с подозрением 125,9 на 1 000 — максимум.` →
   `7–12 лет: с подозрением 125,9 на 1 000 амбулаторных пациентов — максимум.`
   (same phrase as Q89/Q95/Q127).
6. **Dropped qualifiers** — Q138 key `В этом году едят кашу из фасоли.` →
   `В этом году едят кашу из красной фасоли.`; P7 quote translation
   `В длинные выходные многие смотрят сериалы дома.` →
   `В рождественские длинные выходные многие дома смотрят сериалы залпом.`
   (크리스마스 + 몰아보기 restored).
7. **ABSTRACT** — `рынки Кванхвамуна` → `рынок Кванхвамуна` (singular market);
   `1 738 госпитализированных, максимум с января 2020 года.` →
   `1 738 госпитализированных — максимум после второй недели января 2020 года (тогда 1 956).`
   (core P6: highest since week 2 of Jan 2020, 1,956).
8. **Shortening scope** — Q78 `В ряде университетов каникулы с 21 дек.` →
   `В каком-то университете каникулы с 21 дек.` (어떤 대학, example, not many);
   P3 confirm box `Расскажем после двух вечеров. Время — в программе SBS.` →
   `О сцене двух вечеров расскажем после выступлений. Время эфира проверяйте по официальной программе SBS.`
   (무대 / 방송 시각 / 공식 restored; tense unchanged).
9. **KIT** — repro command `occlusion_audit.py --selftest <svg>` (selftest only)
   → `occlusion_audit.py <svg>` (real audit; selftest runs inside first);
   measurements/SHA updated to this build.

## Same-class sweep (whole explanation layer)

Searched all Russian strings for anniversary/ordinal, ≥ vs >, previous-season,
window vs point, denominator objects, dropped qualifiers, singular/plural
inflation, ABSTRACT caliber. Additional same-class fixes beyond the 8 groups:

- 팥죽 `кашу из фасоли` → `кашу из красной фасоли` at every remaining occurrence:
  Q12, Q17 notes, P7 quote translation (「올해는 팥죽을 먹는 해예요」), Q125 note;
  Q129 note reworded to one line: `Хаын во вторник ест кашу из красной фасоли.`
- 몰아보기 dropped in Q132 note: `Воскресенье: сериалы дома.` →
  `Воскресенье: сериалы залпом дома.`
- 신고 (reporting basis) dropped in Q91 note:
  `Смертей с положительным тестом: 86.` → `Сообщений о смертях с положит. тестом: 86.`
- `максимум с января 2020 года` in P7 notes Q110/Q111: stems say only
  `2020년 이래` (since 2020) → `максимум с 2020 года` / `Максимум с 2020 года.`
- Layout compensation (scope preserved): Q38 note
  `Рождественский рынок у реки Ханган — до 27 декабря.` →
  `Рождественский рынок на Хангане — до 27 декабря.` (one P8 key line saved,
  offsetting Q90's added line; P8 keys still end y=2531/2540).
- Post-fix grep clean: no `30-й`, `старше 65`, `пика сезона`,
  `за 30 дней до смерти`, `кашу из фасоли`, `В ряде университетов`,
  `рынки Кванхвамуна`, `максимум с января` anywhere in source/text/ABSTRACT.

## Rebuild

- `run.py` rc 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE;
  P3 col3 ends 1537 (exercise band starts 1620), P8 keys end y=2531 (bottom 2540).
- Render under lock `/home/hatch/workspace/weekly-git/tools/render.lock.d`
  (atomic mkdir + owner.txt, tight poll, claimed after 13,619 waits,
  MemAvailable 1,481MB ≥ 500MB; own lock released): print + web + 8 cards.
  q80 slimming both PDFs (no q85 needed): raster mean-abs diff raw→slimmed
  at 100dpi print max 0.000083, web max 0.000278 (both ≤0.0005);
  pdftotext raw = slimmed byte-identical for both.

## New four SHA

- text.md: 42,661 B
  `8d14ce649acd9c0eaf2361a4301b3776b04e33937ebd9a1043b3dc5d25569c16`
- print PDF: 768,423 B
  `f14e2f647f9a23b71f6586591555e238fe8191dd48e0e6b6df9a97e86a29fa3a`
- web PDF (q80): 1,373,238 B
  `211c2955bb8794900995b05ec1396cb3bc89f1c076d0e9f64c62f69cb42a6234`
- ABSTRACT.txt: 836 B, Russian single line, no ASCII double quotes
  `cae2b9ecb211a3f19ea12c1dab71776282905d39c2662fc6557837accf1e9dc7`

Core-ko FINAL four SHA unchanged (text cd5d8747… 39,888B; print 13fff154…
725,160B; web ac66fdc6… 1,494,217B; ABSTRACT 491789d0… 320B).

## Mechanical gates (all re-run)

- `freeze.py baseline`: 8/8 byte-identical, shipped core SVGs unchanged.
- `freeze.py diff`: added CJK = 59 (P7 15 + P8 44, Korean words quoted inside
  Russian notes; P1–P6 = 0) — same as before the fix.
- `p8.py compare`: CLEAN, note-set 150/150 equal, missing=[], extra=0,
  keydiff=[137, 138, 139]; Q140 RU→KO as previously reported.
- `occlusion_audit.py <svg>` (real run): selftest OK, **0 flags**.
- `boxtitle_check.py`: 102 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- `spill_sweep.py`: 52 boxes, 0 SPILL (375 OBSERVE).
- `check_core.py`: gloss fails 0; P7 quotes 8/8 verbatim; orphan 0; dates verified.
- `check_gloss.py`: 11 misses, same instruction/grammar-form false positives as core.
- pdftotext print = web byte-identical, 59,245 B (>0); 8 pages both PDFs.
- 150 exercises, numbering 1–150 continuous; TO-FILL exactly 7 (text.md + PDF).
- Fonts (pdffonts print/web): Noto Serif/Sans CJK KR + Noto Sans (Cyrillic) +
  Newsreader + UnifrakturMaguntia only, no SC face; Han = 0, U+FFFD = 0
  in text.md and PDF text.
- Band heads match core sections (Жизнь / Культура / Спорт / Молодёжь /
  Читаем внимательно / Язык / Экзамен и ответы).
- All 8 cards re-rendered and viewed: no overflow/overlap/footer intrusion;
  P3 confirm box, P7 quotes, P8 keys show the fixed Russian.

Not final: a fresh full independent proofreading round must pass with zero
findings before FINAL (SOP §8). No insert/commit/push performed.

---

# FIX LOG — round-3 independent proofread fixes (2026-12-14)

Source: `PROOFREAD-R3.md` (NOT FINAL, 6 groups). Korean core frozen,
untouched; only the Russian explanation layer + KIT changed (ABSTRACT
unchanged, SHA identical). No insert / commit / push. TO-FILL 7 preserved
verbatim. 150 exercises. Fix script (count-verified two-phase, 17 literal
replacements, all counts verified before writing):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-ko-ru-fix3/fix_round3.py`

## Fixes, group by group

1. **P2 geometry overflow** — Q25–28 instruction
   `Сопоставьте слово и пояснение` (ink to x≈1949, past RIGHT=1862) →
   short form `Соедините пары` (as P8). Measured on the re-rendered card:
   ink x 1637–1795, inside the text area (1862). P3/P4 keep the long form
   (3rd column, fits; verified on cards).
2. **P7 quotes, dropped qualifiers** — 독감 restored:
   `Госпитализированных: 1 738.` → `Госпитализированных с гриппом: 1 738.`;
   겨울 restored: `Каникулы начинаются…` →
   `Зимние каникулы начинаются в разные даты по школам.`
   Same class in notes (겨울방학 stems): Q68 and Q126
   `Каникулы: у каждой школы своя дата.` →
   `Зимние каникулы: у каждой школы своя дата.`; Q78
   `В каком-то университете каникулы с 21 дек.` →
   `В каком-то университете зимние каникулы с 21 дек.`
   Whole-edition каникулы sweep: every remaining occurrence now carries
   зимние/зимних where the Korean is 겨울방학 (gloss already had it);
   no bare `Каникулы:` remains in source or PDF text.
3. **Q63 note, 임시 restored** — `스키장=закрытие из-за тёплого декабря d` →
   `스키장=временное закрытие из-за тёплого декабря d` (consistent with the
   reopening-date TO-FILL).
4. **시상식 award sense** — P3 gloss `시상식 церемония` →
   `시상식 церемония награждения`; P3 band subtitle
   `Карта церемоний конца года` → `Карта премий конца года` (award sense,
   shorter than the original, band-safe); P5 teaser
   `Следующая неделя: последние церемонии, 29–31 декабря.` →
   `Следующая неделя: последние вечера церемоний награждения конца года, 29–31 декабря.`
   (연말 + 밤 + award sense all restored).
   Whole-edition церемони* sweep: the only other occurrences were the two
   Jisoo notes `музыкальную церемонию конца года`, whose Korean is
   연말 가요 축제 (year-end music festival, not 시상식) →
   `музыкальный фестиваль конца года` (P5 + P7 notes).
5. **And-you dropped qualifiers** — P2 크리스마스 restored:
   `Что будете делать в длинные выходные?` →
   `Что будете делать в рождественские длинные выходные?`;
   P3 무대 restored: `Что хотите увидеть в конце года?` →
   `Какую сцену хотите увидеть в конце года?`
   Same-class sweep of all And-you / quote / teaser short strings: P5
   And-you 이야기/싶은 restored (`Что посмотрите залпом…` →
   `Какую историю хотите посмотреть залпом в длинные выходные?`); P7 quote
   올해 restored (`SBS Gayo Daejeon впервые — два вечера.` →
   `SBS Gayo Daejeon в этом году впервые — два вечера.`, quote only — the
   Q139 key stem has no 올해 and is unchanged).
6. **P3 box title right edge** — `12월 문화 달력　Культура в декабре`
   (ink right x=1410 vs box edge 1411.5) →
   `12월 문화 달력　Культура декабря`. Measured on the re-rendered card:
   title ink x 1009–1389, box right edge 1411.5, padding 22.5px.

## Rebuild

- `run.py` rc 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE; P3 feature ends 1254/1560 (gloss wraps one more
  line), P2 col3 1216.6, P5 col3 1167.5, P8 keys still end y=2531/2540.
- Render under lock `/home/hatch/workspace/weekly-git/tools/render.lock.d`
  (atomic mkdir + owner.txt, tight poll, claimed after 42,704 waits,
  MemAvailable 1,286MB ≥ 500MB; own lock released): print + web + 8 cards.
  q80 slimming both PDFs (no q85 needed): raster mean-abs diff raw→slimmed
  at 100dpi print max 0.000083, web max 0.000278 (both ≤0.0005);
  pdftotext raw = slimmed byte-identical for both.

## New four SHA

- text.md: 42,859 B
  `697ee9ebad59eb45040503d6b31169f7b2756392005b8617f45f4c1f60c3e7ce`
- print PDF: 768,525 B
  `ff9238994942fac9fc74b4da0453d3f1fdc8c8b3eec994cc3d9002c6eb4c74e9`
- web PDF (q80): 1,373,311 B
  `7d4a4b03776b32a19877c8f9ef00f3ff23a3b59dc311a0f6b028f54fbf2ddcf8`
- ABSTRACT.txt: 836 B, unchanged (Russian single line, no ASCII double
  quotes) `cae2b9ecb211a3f19ea12c1dab71776282905d39c2662fc6557837accf1e9dc7`

Core-ko FINAL four SHA unchanged (text cd5d8747… 39,888B; print 13fff154…
725,160B; web ac66fdc6… 1,494,217B; ABSTRACT 491789d0… 320B).

## Mechanical gates (all re-run)

- `freeze.py baseline`: 8/8 byte-identical, shipped core SVGs unchanged.
- `freeze.py diff`: added CJK = 59 (P7 15 + P8 44, Korean words quoted
  inside Russian notes; P1–P6 = 0) — same as before the fix.
- `p8.py compare`: CLEAN — note-set 150/150 equal, missing=[], extra=0,
  keydiff=[137, 138, 139]; Q140 RU→KO as previously reported.
- `occlusion_audit.py <svg>` (real run, no `--selftest`): selftest OK,
  **0 flags**.
- `boxtitle_check.py`: 102 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- `spill_sweep.py`: 52 boxes, 0 SPILL (373 OBSERVE).
- `check_core.py`: gloss fails 0; P7 quotes 8/8 verbatim; orphan 0;
  dates verified. `check_gloss.py`: 11 misses, same instruction/grammar
  false positives as core.
- pdftotext print = web byte-identical, 59,468 B (>0); 8 pages both PDFs.
- 150 exercises, numbering 1–150 continuous; TO-FILL exactly 7
  (text.md + PDF text).
- Fonts (pdffonts print/web): Noto Serif/Sans CJK KR + Noto Sans
  (Cyrillic) + Newsreader + UnifrakturMaguntia only, no SC face;
  Han = 0, U+FFFD = 0 in text.md and PDF text.
- All 8 cards re-rendered and viewed: P2 instruction inside the text
  area, P3 box title padded, no overflow/overlap/footer intrusion;
  fixed Russian visible on P2/P3/P5/P7/P8.

Not final: a fresh full independent proofreading round must pass with zero
findings before FINAL (SOP §8). No insert/commit/push performed.
