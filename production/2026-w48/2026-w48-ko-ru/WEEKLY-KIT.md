# WEEKLY-KIT — 2026-W48 ko-ru

- Slug: `2026-w48-ko-ru` (target Korean, reader Russian)
- Issue week: 2026-11-23 – 2026-11-29; VOL.5
- Source: `core-ko` (zh-cn reader edition), frozen Korean text, questions,
  answer keys, numbers, facts, dates word-for-word. Only the explanation
  layer was rewritten in Russian.
- Exercises: 150 total — by page 10/18/18/18/18/18/12/38; by level
  A2 51 / B1 72 / B2 27. Model text 173 characters (P8 H).

## Files

- Print PDF: `Lucerna-VOL5-KO-RU.pdf` — 58,335,591 B,
  SHA-256 `73faeb840961ab63dc0d3b4b714472a8a6c04c6abf01ace7b1a7c28a5df42712`
- Web PDF: `Lucerna-VOL5-KO-RU-web.pdf` — 4,268,291 B,
  SHA-256 `f4320e07c119a0462d81a0d10dbc5ac469461b3e04c577c7ae25076705315f50`
- Text: `2026-w48-ko-ru.text.md` — 39,496 B, 465 items,
  SHA-256 `d758c09e9ce7b2cb7e85a51beeb8debd9c4507561a12919ec4ea514d0e01c044`
  (465 vs 464 for the Latin editions is an export line-wrap artifact:
  ru page 1 has 146 lines = core's 146; the Korean-content sets are
  identical, 442 lines each — not a content difference)
- ABSTRACT.txt: one line, Russian, no ASCII double quotes.

## Gates (11/11 PASS, `gates_ko.py`, log `ru-gates-fix1.log` (fan-out fix re-render 2026-11-17))

- run.py exit 0, zero overflow (run6; P8-keys ends 2529, bottom 2540)
- occlusion_audit 0 flags
- p8.py extract 150/150; compare CLEAN, keydiff exactly [137, 138]
  (E1/E2 keys translated to Russian; E3/E4 keys stay Korean — the
  adjudicated mixed-direction design)
- freeze repro direct sha256 8/8; freeze diff added CJK 0
- print/web text-layer word-multiset diff 0 (8/8 pages, 4281 words each)
- P8 answer-zone min font 9.975pt (≥ 9.75pt; 864 spans)
- P8 level chips match core (A2 9 / B1 24 / B2 2)
- §1.1 audit: paper #fbfaf6, VOL.5, no gold/brick, no '·' in footer
  (footer uses full-width-space separators)
- leftover Chinese: skipped for reader ru (own CJK/Cyrillic rule);
  self-read grep for 译注/说明/练习/答案/注意/写两句/韩语 = 0 matches
- ko checks: P7 golden sentences counts equal core
  ([2, 5, 3, 3, 3, 2, 2, 2]); no bad line-start punctuation
- All 8 rendered cards visually inspected; zero findings.

## Layout decisions (Russian-specific)

- Gloss prefix `Пояснение — ` (W47 precedent). Two glosses tersened
  to hold the core's line counts: the P2 적기 gloss — items 적기
  "лучшее время"→"пик", 머무르다 "оставаться"→"стоять", and the
  string reordered with 적기 last: "평균 = среднее · 머무르다 =
  стоять · 투입하다 = вложить · 적기 = пик" (770.4px, 2 lines).
  "пик" (peak) is the terse gloss for 적기 (best time), consistent
  everywhere (P1 gloss, P2 gloss, P7 glossline all use "пик");
  "стоять" is idiomatic for temperature staying below 0°.
- The P6 공정성 gloss is 3 lines in honest Russian (1113px; even
  maximally tersened ~876px vs the 773px two-line capacity, so no text
  fix can reach 2 lines). Fix by layout, not by cutting meaning: gap
  override gap=5 for the 공정성 gloss box (content56.py). The 3-line
  box misses P6 col 1 by 4.7px with the default gap 12 (para ends
  1027, bottom 1180, box 145.675 + 12 = 1184.7); gap 5 lets it fit
  (1177.7 ≤ 1180). The following head jumps to col 2 regardless, so
  the rendered output is identical for any gap in 0..7. The full
  correct glosses are preserved ("공정성 = справедливость ·
  간주하다 = считаться · 박탈되다 = быть лишённым · 총동원 =
  мобилизация"), verified in the SVG.
- P8-keys fix (29px over in run1): each keys para costs 13.3 +
  lines×15.428 + 0.5 px (1-line ≈ 29px, 2-line ≈ 44px), and
  split=False column breaks consume lines saved in early columns, so
  tail-only shortening cannot move the break — 8 notes shortened,
  4 in the tail column and 4 in the early column: 29/114-note
  "Осенний фестиваль в Сеуле — до 29 ноября", 86-note
  "Землетрясение в Пхохане 2017: CSAT на неделю позже" (98 keeps the
  same note with the longer key "맞다", still 2 lines — accepted, it
  fits), 136-note "Место действия — 「에서」", 138-note
  "См. стр. 4", 140-note "См. раздел C, стр. 8", 97-note "Надеть
  умные очки — уже списывание", 24-note "Скидки на кимчжан — 64
  миллиарда вон", 41-note "Все 21 гора метеослужбы уже достигли
  пика", 87-note "Списывание с умных очков раскрыто в Ёнсе",
  92-note "Городской университет Сеула: запрет на 3 года".
  Run6: zero overflows, P8-keys ends 2529.
- P7 letter: Russian disclosure (editor's example + postponement to
  VOL.6 + "Пришлите своё письмо — два предложения по-корейски!").
  No new letter invented; no email checked.
- Key terms (W47-consistent): 수능 = CSAT, 한능검 = экзамен по
  истории, 김장 = кимчжан, 김치 = кимчхи. D-5 kept as D-5,
  D-day → D-데이 in Korean text, explained as D-день in Russian.

## Build notes

- Stack: `tools/venv/bin/python` (Pillow 13.0.0). run.py rc=0 (run6).
- Render lock: acquired 22:05 UTC after the coordinator cleared a
  wedged empty lock dir (21:34–22:05, no owner, no render process —
  recorded, never deleted by this builder). Pre-render available
  memory 810MB at lock check, 651MB at render start (≥ 500MB rule);
  render.py rc=0 (22:07), webpdf.py rc=0; lock released cleanly
  (owner.txt removed, then rmdir).
- Fonts (webpdf): Newsreader, Noto Sans (Cyrillic explanation
  layer), Noto Sans/Serif CJK KR, UnifrakturMaguntia — 622 distinct
  chars, no tofu.
- Known export quirk (family-wide, not ru-specific): the text.md
  exporter dedupes byte-identical strings, so the P7 clinic's 4th
  Russian line ("С конечной согласной употребляется 「은」.") —
  identical to the 2nd — is absent from the .text.md (2 of 3
  "С конечной…" lines exported; en/nl show the same 2). The PDF/SVG
  is complete: all 3 lines render on P7, verified visually and in
  the SVG. Not fixed: changing the exporter would change every
  edition's export; the printed edition is correct.
- Map-key lesson (from the build): a hand-typed P2 gloss override
  key used hanzi 平均 (U+5E73 U+5747) where the core has Hangul 평균
  (U+D3C9 U+ADE0) as the headword — fixed by copying the key
  programmatically from the core file. Korean headwords and Chinese
  glosses can render identically but differ in codepoints; never
  retype map keys.

## Fan-out fix (2026-11-17, PROOF-REPORT §2)

- D-ru-1: P2/P3 prompts ты → вы to match the `А вы?` box titles — `А ты? … ты хотел бы … Напиши … пришли нам.` → `А вы? … вы хотели бы … Напишите … пришлите нам.` (P3 likewise); P7 `Различай` → `Различайте`.
- D-ru-2: P3 box title `Календарь представлений` → `Календарь спектаклей`; PNG ink right 1394 vs box right 1411.5 (over −17.5px; was +14.5px).
- Re-render (fix1): lock acquired 02:04:04Z (avail 1077MB), render.py + webpdf.py rc=0; gates_ko.py 11/11 ALL OK (`ru-gates-fix1.log`, freeze 8/8, p8 150/150 CLEAN keydiff [137,138], P8 min font 9.975pt); png_title_scan 39 groups, 0 overhanging; 8-page visual (contact sheet + P3 title zoom) clean.
