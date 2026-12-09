# WEEKLY KIT — W51 Korean edition for Russian readers (VOL.8), issue week 2026-12-14 – 2026-12-20

**Status:** fan-out built, rendered, all gates green; self-proofread round 1
returned **0 findings** (2026-12-08, see `proofread-round1-self.md`); **not final**
— independent proofread follows. No commit, no push (per brief; parent handles those).

**Core:** `core-ko` FINAL — proofread round 3 verdict "FINAL — 0 issues"
(2026-12-07). This edition translates the core's Chinese explanations into
Russian; all Korean text is frozen from the core.

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`,
  olive `#46581f`, goose-yellow `#f6e08e`; Noto Serif CJK KR (Korean), Newsreader
  (Latin); no gold / red-brown / near-black.
- Masthead: `Lucerna` (UnifrakturMaguntia) — Korean has no article, so no article
  is added (SOP §1).
- 8-page ladder (§4): P1 표지 / P2 생활 / P3 문화 / P4 스포츠 / P5 청년 /
  P6 깊이 읽기 / P7 말 공부 / P8 시험과 답.
- 150 exercises, unified continuous numbering, P8 answers generated from the
  registry (§5). P8 writing key prints as `150. ✓ …` by design (header:
  "带 ✓ 的为范文题" — frozen in Chinese, as in the core).
- Images: Public Domain / CC0 only (§6), every licence re-verified by the core
  via the Wikimedia Commons API on 2026-12-07 (see core `assets/CREDITS.md`).
- Print PDF: CairoSVG full render (55 MB class: CairoSVG stores images as
  FlateDecode raw pixels; JPEG passthrough runs only via `tools/run_build.py`,
  not in the KIT procedure — not a defect, do not rebuild for size alone).
  Web PDF: `tools/webpdf.py`, text layer present (pdftotext bytes > 0,
  byte-identical to print).
- Footer: `Lucerna　КОРЕЙСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.8　Корейский текст　Пояснения на русском`.
  Page line: `Страница {n} из 8`.
- P8 page separator kept in Korean (`— 제{pg}면 —`), ko-family convention —
  all 7 sibling ko fan-outs (en/es/fr/it/ja/nl/pt) kept it.

## Per-page contents

- **P1 표지 (A2, 10 ex.)** — Lead: 「LG 공장이 멈췄어요」 (LG Energy Solution
  cyberattack confirmed Sun Dec 6 dawn; all production pre-emptively halted; 7 of
  15 facilities resumed by Mon Dec 7 afternoon; 8 more preparing sequential
  resumption; LG CNS-managed cloud also showed intrusion suspicion; customers
  Tesla/GM). Numbers box (15 / 7 / 48.2 / 3.7 / 16). Week calendar Dec 14–20
  (Second Signal ep. 4–5, two films Dec 16, rink opens Dec 18, Unhyeongung
  Dongji Dec 19–20). Contents box. Word of the week 「재가동」. Quick quiz 7–10.
- **P2 생활 (A2, 18 ex.)** — Flu spreading fast (suspected-patient rate 48.2
  per 1,000 outpatients, 6 weeks rising, 3.7× epidemic threshold; hospitalisations
  1,356, 5 weeks rising; ages 7–12 highest at 110.4; 65% of inpatients 65+).
  Year-end tax preview ends Dec 18; free flu shots until Apr 30, 2027. Date strip
  Dec 18 / 19 / 20 / 22. Exercises 11–28.
- **P3 문화 (A2→B1, 18 ex.)** — Seoul winter: Seoul Lantern Festival Dec 11–
  Jan 31 (52 days), rink opens Dec 18 (1,000 won), DDP media facade Dec 17–31,
  K-dance finals Dec 19, winter sleep contest Dec 20. Drama '두번째 시그널'
  (tvN Mon–Tue 22:00, 8 episodes; ep. 4–5 Dec 14–15). Two films open Dec 16
  (Avengers: Doomsday, Dune: Part Three; both 12+, ~150 min). Jeon Do-yeon wins
  Blue Dragon best actress for 「가능한 사랑」; Oscar shortlist Dec 15 (local
  time). Culture calendar box. Exercises 29–46.
- **P4 스포츠 (B1, 18 ex.)** — FC Seoul first title in 10 years (74 points,
  22W 8D 8L; 7 in Best 11; Kim Gi-dong coach of the year; Son Jun-beom young
  player). MVP Lee Dong-gyeong (Ulsan HD, 13 goals 13 assists). Relegation
  playoff: leg 1 Dec 9 (Seoul E-Land home, 19:00), leg 2 Dec 12 (Gwangju World
  Cup Stadium, 14:00) — **result TO-FILL, see below**. KBO stove league: Kim
  Tae-gun stays with KIA (3 years, 2.5 bn won). Final standings boxes,
  football calendar strip. Exercises 47–64.
- **P5 청년 (B1, 18 ex.)** — New songs & concerts: Jungkook feat. 'Love Is
  Blind' (Dec 3, 18:00; 6 hours standing recording; YouTube Korea #1 Dec 6),
  'Afterglow' + 'NOISE IN BLUE' Dec 14, Chu's Christmas single Dec 8. Year-end
  concerts Dec 18–20 (DAY6 'The Present' at KSPO Dome; 'MIDNIGHT EXPRESS
  2026-2027' at Olympic Hall; Wave to Earth at Korea University). SBS Gayo
  Daejeon Dec 24–25 (30th anniversary, first two-day edition, 44 acts; audience
  applications closed Dec 2, 23:59) — **results go to VOL.9**. Hanyang
  exam-cheating case (Nov 29). 2027 New Year fortune searches surge.
  Exercises 65–82.
- **P6 깊이 읽기 (B2, 18 ex.)** — If batteries stop, what stops? LG supply
  chain, 825-trillion-won 2027 budget (passed Dec 2; +4.1 trillion vs
  government draft), November exports record $121.6 bn, CPI +2.7% y/y.
  Anti-stock-price-suppression law (PBR < 0.8; from Jan 2028). Drone-case
  appeal: 23 years (first trial 30). Table: 15 facilities / 7 resumed / 8
  preparing. Exercises 83–100.
- **P7 말 공부 (A2→B2, 12 ex.)** — Grammar: -(으)면 (condition), -기 전에 /
  -은 후에 (order), -는 바람에 (unexpected cause). Error clinic (4 items).
  Construction of the week 「~아야/어야 해요」. Reader letters: **no genuine
  letters arrived** — editor's example printed with disclosure; carried to
  VOL.9. Phrases of the week (8 verbatim quotes). Next-week teaser (VOL.9).
  Exercises 101–112.
- **P8 시험과 답 (mixed, 38 ex.)** — Week timetable (113–120), daily problems
  (121–126), 2027 budget (127–128), sentence building (133–136), translation
  (137–140; 137–139 model answers in Russian, 140 key stays Korean), vocab
  matching F (141–144), school life G (145–149), writing H (150, model text
  151 chars). Answers block 1–150 with short Russian notes.

## TO-FILL (inherited from the core)

1. **Relegation playoff result (Dec 9 / Dec 12).** P4 box carries the honest
   Korean placeholder 「승강 플레이오프 결과는 인쇄 시점에 채워요」 (results
   filled at print time). The P4 exercises do not depend on the result.
2. **VOL.9 carry-overs (not TO-FILL for this issue):** SBS Gayo Daejeon results
   (Dec 24–25), Christmas, Dongji Dec 22, genuine reader letters / best P8
   writing. P7 teaser + P5 "next week" box already point readers to VOL.9.

## Translation scope (fan-out)

- 232-entry `map.json` (see scratch `build_map_ru.py`): every Chinese
  explanation string → Russian; all Korean strings untouched.
- Type names: 单选→"Выбор ответа", 完成句子→"Дополните предложение",
  填空→"Заполните", 造句→"Составьте предложение", 词汇配对→"Подберите слова",
  句型转换→"Преобразуйте предложение", 改写→"Перепишите",
  判断→"Верно или неверно", 翻译→"Перевод", 写作→"Письмо",
  完形单选→"Выбор с пропуском", 把词和说明配对→"Подберите слово к описанию",
  把词和释义配对→"Слова и определения" (shortened, see FIX-LOG F6).
- Gloss prefix `Прим. — `; exercise instruction headers in Russian (15);
  match-note heads in Russian (7); footer as above.
- Q137–139 keys → Russian model answers (registry keydiff vs core: only
  [137, 138, 139]). Q140 key stays Korean (RU→KO direction). Q150 key frozen
  in Chinese `(开放题，范文如下）` by design.
- U+3000 count: core 134 → edition 125 (−9: nine strings whose Korean head +
  separator became pure Russian).

## Build / repro commands

All paths absolute under `/home/hatch/workspace/`. Scratch:
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-ko-ru-dec08/`.
Edition dir: `weekly-git/production/2026-w51/2026-w51-ko-ru/`.
Python: `weekly-git/tools/venv/bin/python`.

- Build: `cd <edition> && python run.py` (detached; ~4–6 min under load).
- Registry: `python dump_reg.py` (detached; writes scratch `registry.json`).
- Text export: `python <scratch>/export_text_fanout.py`.
- Gates: `tools/freeze.py baseline/diff`, `tools/p8.py extract/compare`,
  `tools/occlusion_audit.py`, `tools/boxtitle_check.py`,
  `tools/spill_sweep.py`, `<scratch>/three_way_check.py`,
  `<scratch>/checks_ko_ru.py`.
- Render (shared lock `tools/render.lock.d/`, 5 s foreground poll, 480 attempts;
  memory gate ≥500 MB available; never touch another holder's lock):
  `sh <scratch>/render_driver.sh` (render.py + webpdf.py, releases lock after).
- Never hand-edit edition `.py`/`.md` with write/edit tools: all text changes
  go through count-verified fix scripts in the scratch dir (see FIX-LOG).

## Measurements (build 4, final)

- TOTAL 150 (A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38);
  model chars 151. Build log: **0 FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE**.
- P8-keys flow ends y=2487 (bottom 2540); **P8 true last baseline 2518.2**
  (PDF span origins, p. 8; flow cursor 2487 understates it by 31 px).
  **P8 answer min font 9.975 pt** (PDF points; requirement ≥ 9.75).
- P7 col3 ends 1747.3, photo ends 1631.8, teaser ends 2489.3 (footer band clear).
- Freeze baseline: **8/8 SVGs byte-identical**; freeze diff adjudicated
  (added CJK 24 chars = Korean words quoted in Russian key notes — proper names,
  drama title, verb forms — all referents in core Korean text; added Latin 46 =
  Russian translation text).
- P8: extract 150/150; compare **CLEAN**, keydiff [137, 138, 139].
- Three-way: (a) registry vs core 147/150 (diff 137–139 only); (b) printed keys
  in PDF answers block 149/149, Q150 frozen; (c) key-in-article 150/150.
- Occlusion audit: **0 flags** (selftest OK). Boxtitle: **0 DEFECT**
  (126 titles, 1291 body lines). Spill sweep: **0 SPILL** (56 boxes,
  459 candidates, all OBSERVE).
- Self-checks (`checks_ko_ru.py`): gloss fails 0; P7 phrases 8/8 verbatim;
  orphan issues 0; all dates/weekdays verified (issue Mon Dec 14 – Sun Dec 20).
- pdftotext print vs web: **byte-identical** (110,412 bytes, `-layout`).
- D2/D3: CJK↔Latin junctions crop-checked (P1 footer, P3 box title, P8 F header
  + H example line) — spacing correct, no collisions.
- Visual: all 8 rendered cards viewed (overflow, overlap, truncation, footer
  intrusion, P7 attribution/quote placement) — clean.

## Proofread record

- Core round 3 (2026-12-07): FINAL — 0 issues.
- This edition, self round 1 (2026-12-08, `proofread-round1-self.md`):
  all 266 Cyrillic lines in the text export reviewed + all 8 cards viewed —
  **0 language findings**. **Not final** — independent proofread follows.

## Files (build 4, final)

- Print PDF `Lucerna-VOL8.pdf`: 53,750,175 bytes,
  SHA-256 `038a98e38ac2deca537313ce761096207db107e4d757bde740657f7d3186b952`
- Web PDF `Lucerna-VOL8-web.pdf`: 2,349,465 bytes,
  SHA-256 `4ca69a940888d2781435cbf41b0d1107bfbfc18eb30533009860f4ff1c57bbd6`
- Text `2026-w51-ko-ru.text.md`: 65,236 bytes, 150 exercises,
  SHA-256 `8a30755ad2d31b5d79d86d1a324cfc33cd379ecbf7948df130ac82cb31fa9511`
- `ABSTRACT.txt`: 607 bytes,
  SHA-256 `67f5817b6c1f924462bed40ebd0f5df34f79e5d54c04184237beebf56b932ee6`
- `WEEKLY-KIT.md` (this file), `FIX-LOG.md`, `proofread-round1-self.md`,
  `2026-w51-ko-ru.json` (boxtitle), `registry.json` (scratch).
