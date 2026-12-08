# Proofread round 1 — INDEPENDENT — 2026-w51-ru-es

- Proofreader: independent (fresh agent; did not build this edition, did not
  do the builder self-proofread). Date: 2026-12-07.
- Basis: the RENDERED product (8 cards, print PDF, web PDF, text export),
  not the builder's claims. Every number below was re-measured by me.
- Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-ru-es/`
- Core (FINAL, comparison only): `.../production/2026-w51/core-ru/`
- Scratch (my logs, scripts, crops):
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ru-es-dec07/`
- Builder self-proofread (`proofread-round1.md`) was read but nothing in it
  was taken on trust; its "ZERO findings" is NOT confirmed — see Issue 1.

## 0. Files re-verified (SHAs measured by me, all match the task brief)

| file | bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-ru-es.pdf` (print) | 17,001,866 | `4e2d8c7144969441868fb13fd3cbcda175c9fb64c0fd14ba580ec832f1ad717d` |
| `Lucerna-VOL8-ru-es-web.pdf` | 2,470,464 | `a6316ef753ad97f485bd427c42dab23e46a9707dbb5693d281756d69e5a66cd6` |
| `2026-w51-ru-es.text.md` | 65,766 | `231df7183307ace236a86dd454dd2c9b4bfe0a565aa4e5de07037c36f48a6091` |
| `ABSTRACT.txt` | 426 | `c5f1b4b5852f08ec5c45f8b45836d2c6862968299cf6b8ea5040141ea9d5739b` |

Core PDFs for comparison: print 17,000,656 B
`3ef3447b…03891b`, web 2,454,802 B `b977da43…f98b4`, text 70,218 B
`08dbef97…4b25` — all as in the core KIT.

## 1. Gates re-run by me (all in my scratch dir; nothing run in the edition dir)

| gate | result |
|---|---|
| `run.py` in scratch copy only (never in the edition dir) | rc=0, TOTAL **150**; A2 41 / B1 84 / B2 25; by page 10/18/18/18/18/18/12/38; by type Completar 54 / Opción múltiple 55 / Emparejamiento 20 / Frases 12 / Transformación 4 / Parafrasear 4 / Redacción 1; model essay 86 words; P8 Morozko SKIPPED (no room, same as core); P5-ex flow cursor 2594; P8-keys flow cursor 2275.34 |
| reproduction SVGs from the scratch copy vs shipped SVGs | **8/8 byte-identical**; shipped edition SVGs re-hashed after ALL my runs — unchanged |
| `freeze.py baseline` (edition sources → edition SVGs) | **8/8 byte-identical**, rc=0 |
| `freeze.py diff` core vs edition | rc=0; added CJK **only U+3000 ×51**; added Latin strings 386; **added Cyrillic 0**; removed strings all single-word fragments (see §2) |
| `p8.py extract --total 150` | **150/150 noted** |
| `p8.py compare --total 150` (the `--total 150` flag is required; without it the tool exits rc=2 — tool quirk, not a gate failure) | **CLEAN**: missing=[] extra=0 uncertain=[] keydiff=[] |
| `occlusion_audit.py` | selftest OK (all 6 classes fired on planted flags), **0 flags**; core control also 0 flags |
| `gates.py` (edition) | **17/17 PASS**, rc=0 (footer VOL.8, TO-FILL == 10, P1 top-strip gap 126.6px, collisions 0, page-frame crossings 0, P6 chart labels 0% coverage, gloss 21 items / 0 missing, P7 quotes 8/8, readers-corner disclosure, images 3/3, headline 42 chars ≤ 56) |
| `check_core.py` (edition) | GOLDEN 8, BAD 0, gloss fails 0, orphan line-starts [], same-baseline collisions 0 |
| `boxtitle_check.py` | see §3 (inherited, not a defect) |
| `spill_sweep.py` | **0 SPILL**, 205 OBSERVE; core control 0 SPILL, 226 OBSERVE — OBSERVE entries are tool candidates (e.g. text ABOVE a box), not spills |
| `dump_cjk.py` | only U+3000 separators (same set as core, plus bilingual-head separators) |
| `pdftotext` print vs web | **byte-identical, 111,960 B each** |
| P8 min font (PyMuPDF, both PDFs) | **9.75pt** (matches core) |

## 2. Freeze-diff adjudication (mine, from `diff-ru-es.json`)

- Added Cyrillic strings: **0**. No new Russian text was introduced.
- Removed Cyrillic strings: 458 entries, every one a single word/fragment:
  explanation-layer vocabulary (`Вставьте` ×11–12/page, `Пояснение`,
  `Составьте`, `Соедините`, `Перепишите`, `Перефразируйте`, `Сочинение`,
  `Ответы`, `Прочитайте`, `Посмотрите`, `Страница`, `Русская газета`
  footer fragments) plus wrap-split fragments of P8 key-note lines
  (`декабря` ×19, `глагол` ×11, `подлежащее` ×11 on P8). No removed
  string is a multi-word article sentence.
- Source diff edition vs core: changed lines match the KIT counts exactly
  (content12 127 / content34 138 / content56 156 / content7 88 /
  content8 102 / bslib4 13 / run.py 2 / render.py 4); `svglib.py`,
  `ru_textmd.py`, `check_core.py`, `dump_cjk.py` are **byte-identical** to
  the core. Only two `.para()` lines changed, both explanation layer:
  P1 word-of-the-week gloss sentence (`Соревнование за звание чемпиона.`
  → `Competición por el título de campeón.`) and the P7 `метель`
  etymology. No article body text changed.
- Conclusion: only the explanation layer changed. **PASS.**

## 3. P8 last baseline + P5 cursor (measured by me on the rendered product)

- **P8 last key baseline y = 2547.28** (`119. A — 11 de enero`, col 3,
  13pt), read from the P8 SVG and confirmed on the rendered card. Footer
  hline y=2596 → **48.7px clear**. Guide 2560: **inside**. Core's own P8
  last baseline is 2546.33 (same pattern). The flow cursor 2275.34 is the
  keys-flow cursor, NOT the last baseline (run-copy log: `P8 keys end col 3
  y 2275.34`). Pixel probe of the P8 card: lowest dark row 2546 — nothing
  below the last key line.
- **P5**: last ink baseline y = **2557.22** (ex. 82 body, `→ ___` line);
  ink bottom ≈2563; footer hline 2596 → **~33px clear**. Pixel probe of
  the P5 card (ex-column area): lowest dark row **2561**. The flow cursor
  2594 (`flow[P5-ex] ended col 2/3 y=2594`) is para-gap bookkeeping, not
  ink — **confirmed, not a defect**. (Core P5 ends higher, 2535.45: the
  Spanish exercise headers push this edition's last line ~22px lower;
  still 33px clear.)

## 4. Boxtitle overflow — verified, inherited, observe-do-not-fix is correct

- `boxtitle_check.py` self-run on the edition: 2 flags — P1 `[BODY]
  2026 ` +16.7px, P5 `[TITLE] КТО` +40.3px. Self-run on the core: the
  **same 2 flags with the same values**.
- My direct measurement (PIL ink boxes, not the tool's matching):
  P5 title runs are identical in edition and core — same x/y/size/ink
  (`ПРОСТОКВАШИНО` x=1475.6, `КТО` x=1735.0 and x=1853.3, y=738.5,
  24pt bold; last `КТО` ink ends **x=1902.3** in both); cream box right
  edge **1862.0** in both → overhang **+40.3px, identical**. P1 `2026 `
  ink end 1802.8 in both. The overflow is genuinely inherited from the
  frozen core, not introduced or worsened by the fan-out; fixing it here
  would change frozen Russian target geometry. **Observe, do not fix —
  correct call.**
- Tool quirk to note (not an edition defect): running `boxtitle_check.py`
  on the edition *with* `--core core-ru` prints the P5 title as
  `DEFECT … regression vs core (core -78.0px)`. That line is a
  cross-directory title-matching artifact — the direct measurement above
  proves the geometry is identical. The builder's adjudication (compare
  the two self-runs) was the right one.

## 5. D2 watch — no glyph touching

- `svglib.py` is byte-identical to the core, so this edition carries the
  D2 fix (unkerned run measurement; trailing-space runs advance by
  unkerned width).
- My independent scan: 129 same-baseline Cyrillic↔Latin adjacencies
  across all 8 SVGs. Tightest genuine gaps ≥ **+3.0px** (24pt); at small
  sizes (13–14.5pt answers, 17pt bylines) the tightest is **+4.0px**
  (`читаю Lucerna`, P8 §H).
- Two sub-pixel PIL artifacts needed visual adjudication: P3
  `XVIII → века` (−0.40px) and `— XXVI → зимний` (0.00px). Both are
  core Russian article text at byte-identical positions in the core.
  4× crops of the rendered P3 card show **clear visible gaps** in both,
  and a pixel probe finds 7px / 9px light runs between the words — the
  0.0/−0.4px numbers are PIL integer-getbbox rounding noise, not
  touching. **0 real defects.**

## 6. Model essay — byte-identical to the core

- `MODELO` extracted by AST from `content8.py`: **identical** in edition
  and core. **86 words** by whitespace split (85 excluding the `—`
  token), within the stated 80–100. Dates/weekdays inside the essay are
  internally consistent (Mon 14 work/read, Tue 15 derby, Wed gift prep,
  Thu 17 cinema, Fri VDNKh rink, Sat 19 tree, Sun 20 fair/gifts).

## 7. All 8 cards viewed by me

- **P1**: masthead + badge pairing; lead with TO-FILL (GP Final results);
  `О ЧЁМ ПИШУТ LOS MEDIOS` fits its cream box at 24pt; weather TO-FILL
  box; St Basil's photo + caption + credit; quiz 7–10; footer
  `Página 1 de 8`. Clean.
- **P2**: quest article, dates box, `А ВЫ?` box, rink pavilion photo +
  caption + credit, word cards with Spanish glosses, exercises 11–28.
  Clean.
- **P3**: Nutcracker article with TO-FILL inline, festival columns,
  `ГЛАВНОЕ — КОРОТКО` / `КАК ПРОВЕСТИ ВЕЧЕР` boxes, exercises 29–46.
  Clean.
- **P4**: Kornev/Ovechkin articles, First Channel Cup table (3 score
  TO-FILLs + `Итоги турнира [TO-FILL]`) and KHL table, closing para with
  2 TO-FILLs, exercises 47–64. Tables split across two columns but read
  cleanly. Clean.
- **P5**: cinema article, Yolki TO-FILL inline, `КИНО 17 ДЕКАБРЯ`,
  `ПРОСТОКВАШИНО: КТО ЕСТЬ КТО` (see §4), `ИГРЫ И «АЛИСА»` boxes,
  exercises 65–82. Clean.
- **P6**: palladium + genomes articles, `ЗА И ПРОТИВ` (qualified
  `примерно в 8 раз быстрее`), week box, calendar strip 14–20 with
  correct weekdays, chart 34/27/21/18% with bilingual practice-data
  disclaimer (Russian + Spanish append), exercises 83–100. Clean except
  Issue 1 (one wrong date in the palladium paragraph).
- **P7**: A2/B1/B2 columns, error clinic with Spanish notes, `метель`
  word box, letters box with two editor's examples + Spanish disclosure,
  8 quotes with Spanish translations + `(Страница N)` tags, next-week
  band. Clean. (Pushkin portrait band-crop with the top of the head cut
  is inherited from the core — core round-3 non-blocking observation,
  unchanged.)
- **P8**: test 113–150 + model essay + full answers 1–150. ANSWERS title
  does not overlap the right note
  (`Cada respuesta con una breve nota en español　✓ = redacción`).
  Clean except that the answers print the Issue-1 date nowhere (the
  palladium date appears only in the P6 article).

## 8. Required confirmations (all checked by me)

- **TO-FILL ×10 verbatim from core**: 10 in the text export, 10 in the
  SVGs, 10 in the core export. None filled; no result/score/box-office
  figure stated as fact anywhere.
- **Ex. 71 key unchanged**: `трилогия` in the text export, in the P8 SVG
  answers (`71. трилогия — трилогия = tres películas`), and
  `p8.py compare` keydiff=[].
- **P2 weather box verbatim**: `[TO-FILL: прогноз погоды в Москве на
  14–20 декабря — проверить перед печатью.]` — byte-identical string in
  `content12.py` of edition and core. No invented temperatures.
- **F-MAIL**: two editor's examples + Spanish disclosure carried over
  (`No ha llegado ninguna carta real: aquí hay ejemplos de la
  redacción. La promesa queda para el VOL.9.`); gates check PASS; no
  reader letter invented.
- **Spanish footer + `Página N de 8` on all 8 pages**: gates PASS; seen
  on all 8 cards.
- **No CJK except U+3000 separators**: `dump_cjk.py` + freeze diff agree.
- **ABSTRACT.txt**: Spanish, one line, practice framing (`…textos en
  ruso con explicaciones en español, niveles A2–B2, 150 ejercicios…`);
  every fact in it matches the issue (Championships 17–20 Dec,
  Nutcracker at the Bolshoi, three film premieres 17 Dec, Kornev's three
  Beijing golds, Ovechkin's Calgary goal, palladium AI, Christmas in
  Moscow).
- **All 150 keys in the answers section**: `p8.py extract` 150/150;
  text-export answers 1–150 read against their stems — all match.
- **No untranslated Russian explanation string remains**: 0 hits in SVG
  and text export for `Пояснение`, `Вставьте`, `Выберите`,
  `Сопоставьте`, `Составьте`, `Перепишите`, `Перефразируйте`,
  `Сочинение`, `Прочитайте`, `Посмотрите`, `Соедините`, `Дополните`.
  The only `Страница` hits are the intended `(Страница N)` page tags in
  the P7 quotes.
- **Weekdays re-checked with `date -d` (Europe/Moscow)**: 9 Wed, 10 Thu,
  11 Fri, 12 Sat, 13 Sun, 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri,
  19 Sat, 20 Sun, 30 Dec Wed, 11 Jan 2027 Mon — every weekday label in
  the issue is correct.

## 9. Fresh fact-check (mine, 2026-12-07; not the builder's or the core rounds')

Checked against fresh sources (FFKKR list via Sport-Express/RIA,
Sport-Express, Forbes, TSN/AP, Championat, mos.ru, classicalmusicnews.ru,
CNews/phys.org, Nature Communications, Vedomosti/Yuga.ru, moscowaer.ru,
Colady/StarHit, Take-Two/Rockstar coverage). All correct **except
Issue 1**:

- **Championships, Chelyabinsk 17–20 Dec**: 90 skaters — 18 women, 18 men,
  12 pairs, **15 duets**; Petrosyan, Trusova (Ignatova), Gumennik,
  Kondratyuk, Semenenko all in the preliminary list; **Valieva NOT in
  the list**. ✓
- **Kornev / Beijing short-course worlds 1–6 Dec**: Russia 16 medals
  (3-9-4), 4th place; Kornev 3 golds — 50 m fly 21.31 (championship
  record), 100 m free 44.66 (European record), 100 m medley 49.96
  (championship record, beat 9-time Olympic champion Dressel); 7 medals
  total (3-3-1); captain; Ministry of Sport best athlete of the year;
  World Aquatics best-swimmer nominee; anthem first time since 2019. ✓
- **Ovechkin**: 41, final NHL season; 21-game drought matching Gretzky's
  (30 Dec 1996 – 21 Feb 1997); goal 5 Dec in Calgary, Washington 10:3,
  1600th NHL game, 2nd goal of the season, 931st career goal; first
  goal of the season vs Seattle 12 Oct Moscow date (11 Oct local). ✓
- **First Channel Cup 9–13 Dec, VTB Arena**: 10 Dec 3×3 (19:30);
  11 Dec Belarus–Kazakhstan 16:00 + master-show 19:00; 12 Dec
  Russia 25–Belarus 15:30; 13 Dec Russia 25–Kazakhstan 15:30 + Match of
  Legends 18:30; 80 years of domestic hockey; 9 Dec adaptive-hockey
  match omitted from the table (editorial selection; header 9–13 Dec is
  the festival span). ✓
- **KHL**: 15 Dec Admiral–Amur 12:30, Sibir–SKA 15:30, Avangard–Barys
  16:30, Dynamo–Spartak 19:30; 16 Dec Ak Bars–Salavat Yulaev; 17 Dec
  Avangard–SKA. (Table omits Torpedo–Lada, Shanghai–Lokomotiv,
  Sochi–Metallurg — editorial selection.) ✓
- **Bolshoi Nutcracker from 17 Dec**: Grigorievich 1966, to 11 Jan,
  5,000–50,000 rub, part via auction, 4-seat set >1M rub last season,
  named tickets only via bolshoi.ru, passport check. ✓
- **Cinema 17 Dec**: Dune: Part Three (Villeneuve, after Dune Messiah;
  Russia 17 Dec), Zima v Prostokvashino (Andreasyan; Pankov,
  Okhlobystin, Priluchny, Moryak; **Matroskin voiced by Anton Tabakov**,
  son of Oleg Tabakov — confirmed against quizvibe/Wikipedia; the
  "Pavel Tabakov" reading of one listing is a misparse, Sharik is Pavel
  Derevyanko), Three Bogatyrs and the Swan Geese (Melnitsa, Fyodor
  Dmitriev; geese-swans kidnap children; win by cleverness); Yolki 13
  from 10 Dec; Cheburashka 3 on 1 Jan. ✓
- **Journey to Christmas**: quest on **34** venues, 11 Dec–10 Jan,
  traveller's passport + stamps (mos.ru; 35 was last season). ✓
- **Rosa Khutor**: season opening planned 18 Dec (Friday,
  weather-dependent), 105 km slopes, kids ≤13 free (ski-passes, rental,
  ski school) when booking a resort hotel, season to mid-April. ✓
- **VDNKh / rinks**: skating day 20 Dec 11:00–20:30; night sessions
  00:00–03:00 on 12/26 Dec, 6/23 Jan; North River Station rink open
  since 20 Nov. ✓
- **Richter Evenings**: 45th, 1–24 Dec, Pushkin Museum, Bashmet,
  Pompadour/rococo, 18 Dec evening. ✓
- **Pesnya Goda**: filmed 5 Dec at Megasport, 55 years, broadcast 1–2 Jan
  2027 on Rossiya 1. ✓
- **Moroz-express**: departures from Moscow 22–28 Dec 2026. ✓
- **GTA VI**: released 19 Nov 2026, PS5 + Xbox Series X|S. ✓
- **Palladium science**: Skoltech + Zelinsky Institute; 10 nmol/L
  (= 1 g in 1,000 tonnes of water); graph algorithm + neural net;
  ~8× faster on simulated spectra; ROC AUC 0.99; Pavel Gurevich. All
  correct — **except the publication date (Issue 1)**.
- **Spanish notes spot-checked** (glosses, verb pairs, grammar notes,
  clinic notes, quote translations, word etymology `метель ← мести`):
  all correct Spanish, consistent with the Russian; no mistranslation
  found. Free glosses (`трилогия` → `tres películas sobre un mismo
  mundo`, `телеверсия` → `una película para la televisión`) are
  legitimate learner paraphrases, not errors.

## 10. Issue (1)

### Issue 1 — P6 palladium paragraph: wrong journal publication date

- **File:line**: `content56.py:130` (identical line in `core-ru/
  content56.py:130` — the defect is in the frozen Russian target text,
  inherited by this fan-out, not introduced by it). Rendered text:
  `2026-w51-ru-es.text.md:469`; printed on the P6 card, col 1.
- **Text as printed**: «Работа вышла 2 декабря в журнале Nature
  Communications.»
- **Evidence**: the Nature Communications article page for the paper
  (DOI `10.1038/s41467-026-77431-1`, fetched 2026-12-07) states
  **“Published: 11 September 2026”**. 2 December 2026 is the date of
  the Skoltech press announcement and the news coverage (CNews,
  02 Dec 2026 13:19; phys.org, 02 Dec 2026 19:00) — not the journal
  publication date. The sentence as written attributes journal
  publication to 2 December, which is false by ~3 months. (The core's
  round 3 recorded “Nature Communications 2 Dec 2026” as verified; it
  checked the news stories, not the journal page — that is how this
  survived two prior rounds.)
- **Fix suggestion**: correct the clause in `core-ru/content56.py:130`
  (the fan-out must NOT be patched locally — the sentence is frozen
  Russian target text), e.g.:
  «О работе сообщили 2 декабря: она вышла в журнале Nature
  Communications 11 сентября.»
  or the shorter «Работа вышла в журнале Nature Communications
  11 сентября.» Then re-run the core, re-freeze, re-fan-out this
  edition, and re-proofread the full round per SOP §8 (loop rule).
  Layout risk is nil: P6-main flow ends at y=417 against bottom 1180,
  so a slightly longer clause has ample room; re-run the gates to
  confirm.
- **Scope**: one subordinate clause in one P6 sentence. The science in
  the paragraph (10 nmol/L, ~8×, Skoltech + Zelinsky) is correct, and
  no other date in the issue is affected.

## 11. Non-blocking observations (not defects)

1. **Dune world release date — source conflict, not a demonstrable
   error.** The issue says «В мире „Дюна" выходит 18 декабря». One
   source (sport24) lists the world date as 17 Dec, another
   (color-lines) as 18 Dec. The Russian date (17 Dec, the one that
   matters to this edition's readers) is unanimous. No change.
2. **P7 Pushkin portrait band-crop** (top of head cut) — inherited from
   the core; core round-3 observation, unchanged.
3. **P4 table omits the 9 Dec adaptive-hockey match** — editorial
   selection; the 9–13 Dec header is the festival span. Core round-3
   observation.
4. **Boxtitle tool quirk** — see §4: the cross-directory
   “regression vs core (core −78.0px)” line is a title-matching
   artifact; direct measurement proves identical geometry.
5. **P2 «до 13 лет — бесплатно»** vs source «до 13 лет включительно» —
   negligible wording (core round-3 observation); the fact (kids ≤13
   free with a hotel booking) is correct.

## 12. Standing-rule notes

- No commit, no push (parent handles insertion). No `.py` build source
  was edited. `run.py` was run only in a scratch copy; shipped SVGs
  re-hashed unchanged afterwards. Nothing under `production/2026-w50/`,
  `issues/`, `covers/`, or `hidden_files/w50/` was touched.

**Verdict: NOT FINAL — 1 issue.**
