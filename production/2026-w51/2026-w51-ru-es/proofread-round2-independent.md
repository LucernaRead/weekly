# Proofread round 2 — INDEPENDENT — 2026-w51-ru-es

- Proofreader: independent (fresh agent; did not build this edition, did not
  do round 1, did not do the cascade fix). Date: 2026-12-07.
- Basis: the RENDERED product (8 cards, print PDF, web PDF, text export),
  not the cascade agent's claims. Every number below was re-measured by me.
- Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-ru-es/`
- Core (FINAL, comparison only): `.../production/2026-w51/core-ru/`
  (core fix round 2 FINAL, round-4 independent proofread 0 findings).
- Reference: W50 ru-es fan-out (`.../production/2026-w50/2026-w50-ru-es/`)
  for the pair precedent (translation map, boxtitle observe-not-fix).
- Scratch (my logs, scripts, crops):
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ru-es-r2-dec07/`
- Round-1 independent proofread (`proofread-round1-independent.md`) and the
  cascade `FIX-LOG.md` were read but nothing in either was taken on trust.
  Round 1's single issue (Issue 1: wrong palladium journal date) is the
  subject of §1 below; everything else was re-checked from scratch.

## 0. Files re-verified (SHAs measured by me, all match the KIT)

| file | bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-ru-es.pdf` (print) | 17,001,901 | `a4b5dab69df4453b0f5faee99f9d948d25bdce2785acb245467606410442f3b9` |
| `Lucerna-VOL8-ru-es-web.pdf` | 2,470,499 | `1cc12bc05966361206ec3b27891161dcd2027635a8e8b3419d04f14d237f95b5` |
| `2026-w51-ru-es.text.md` | 65,814 | `8bcc01be7566c8e77c3bc27119e888e6a3f18a34a4b8a3d736b255e207ddb03f` |

Both PDFs: 8 pages, 1462.5 × 2025 pts. These are the post-cascade
(20:06–20:09Z) renders, NOT the 18:00 pre-fix renders round 1 measured
(print was 17,001,866 B `4e2d8c71…`, web 2,470,464 B `a6316ef7…`).

## 1. Palladium journal date (round-1 Issue 1) — FIXED AND VERIFIED

- Source: `content56.py:130` reads the NEW sentence (confirmed in the file):
  «О работе сообщили 2 декабря: она вышла в журнале Nature Communications
  11 сентября.» — byte-identical line to `core-ru/content56.py:130`.
- Fresh source check (my own search, 2026-12-07, not the cascade's):
  Nature Communications article page, DOI `10.1038/s41467-026-77431-1`
  («Automatic recognition of Pd ions…», Gurevich et al.): **«Published:
  11 September 2026»**; Received 22 May 2025, Accepted 24 Aug 2026.
  Abstract confirms detection «down to 10⁻⁸ mol L⁻¹» (= 10 nmol/L) and
  the Skoltech news story is dated 2 December 2026 — 2 December is the
  announcement date, not the journal date. The new sentence is correct.
- Rendered product:
  - Text export line 469 carries the new sentence in full (1×).
  - Print PDF text layer, `-layout` lines 524–526: «О работе сообщили
    2 декабря: она / вышла в журнале Nature / Communications 11 сентября.»
    — the sentence is line-wrapped, so a whole-sentence grep returns 0;
    fragment greps give «О работе сообщили» 1×, «Communications
    11 сентября» 1×, «11 сентября» 1× in EACH PDF (raw and `-layout`).
    «Nature Communications 11 сентября» as one string is 0× because
    «Nature» / «Communications» fall on different wrapped lines — that
    is the wrap, not a missing sentence.
  - P6 card `p6-razbor.png` viewed: sentence intact and clean in col 1,
    no overflow.
  - p6 SVG is the NEW hash `91bdcb45efbbaa00` (§2).
- Old sentence «Работа вышла 2 декабря в журнале Nature Communications.»:
  **0×** in all `.py` sources, 0× in the text export, 0× in both PDFs
  (raw and `-layout`). Round-1 Issue 1 is closed.
- Other «2 декабря» occurrences — both correct and untouched:
  `content34.py:18` is the substring of «19–22 декабря» (Kremlin-stage
  Nutcracker dates), not a standalone 2 December claim;
  `content34.py:119` — Kornev's 50 m butterfly gold, 2 December (21.31 s,
  championship record), separately fresh-verified in §9.
- Key dependency: P6 exercises 83–100 use «ищет», «показывает»,
  «рассказывает», «готовят», «быстрее», «геном», «тысяче» only — all
  date-free. No exercise stem, key, or note asserts the journal date.
  Golden quote «Нейросеть нашла палладий» is from an earlier clause,
  unchanged. `p8.py compare` keydiff=[] (§2).

## 2. Gates re-run by me (all in my scratch dir; nothing run in the edition dir)

| gate | result |
|---|---|
| `run.py` in scratch copy only (never in the edition dir) | rc=0, TOTAL **150**; A2 41 / B1 84 / B2 25; by page 10/18/18/18/18/18/12/38; by type Completar 54 / Opción múltiple 55 / Emparejamiento 20 / Frases 12 / Transformación 4 / Parafrasear 4 / Redacción 1; model essay 86 words; P8 Morozko SKIPPED (no room, same as core); 0 FLOW OVERFLOW / 0 HEAD TOO WIDE |
| reproduction SVGs from the scratch copy vs shipped SVGs | **8/8 byte-identical**; shipped edition SVGs re-hashed after ALL my runs — unchanged |
| `freeze.py baseline` (edition sources → edition SVGs) | **8/8 byte-identical**, rc=0 |
| `freeze.py diff` core vs edition | rc=0; added CJK **only U+3000 ×51**; added Latin strings 386; **added Cyrillic 0**; removed strings: 0 multi-word Cyrillic (see §3) |
| `p8.py extract --total 150` | **150/150 noted** |
| `p8.py compare --total 150` | **CLEAN**: missing=[] extra_count=0 uncertain=[] keydiff=[] |
| `occlusion_audit.py` | selftest OK (all 6 classes fired on planted flags), **0 flags** |
| `gates.py` (edition) | **17/17 PASS**, rc=0 (footer VOL.8, TO-FILL == 10, P1 top-strip gap 126.6px, collisions 0, page-frame crossings 0, P6 chart labels 0% coverage, gloss 21 items / 0 missing, P7 quotes 8/8, readers-corner disclosure, images 3/3, headline 42 chars ≤ 56) |
| `check_core.py` (edition) | GOLDEN 8, BAD 0, gloss fails 0, orphan line-starts [], same-baseline collisions 0; P8 SVG text chars 9276 |
| `boxtitle_check.py` | see §4 (inherited, not a defect) |
| `spill_sweep.py` | **0 SPILL**, 204 OBSERVE (all ABOVE/BELOW/SIDE candidates, none INSIDE — see §5) |
| `dump_cjk.py` | only U+3000 separators (76 lines, all `\u3000`) |
| `pdftotext` print vs web | **byte-identical, 59,546 B raw** (112,015 B with `-layout`) |
| P8 min font (PyMuPDF, both PDFs) | **9.75pt** (matches core) |

- SVG hashes (measured by me, all match KIT §5 / FIX-LOG): p1
  `af4437593e929eb4`, p2 `c1172155a77f3805`, p3 `45b122abb0afa5fb`, p4
  `4b22ea4446d54a8f`, p5 `71fe28bdb952662d`, p6 `91bdcb45efbbaa00` (NEW),
  p7 `5cd3c56783f8648a`, p8 `52d7f8e8559fe968`.
- `svglib.py`, `ru_textmd.py`, `check_core.py`, `dump_cjk.py` are
  **byte-identical** to the core (so this edition carries the D2 fix).
- Note on my first `check_core.py` invocation: passing the `svg/`
  subdirectory instead of the edition dir gives GOLDEN 0 / BAD 8
  (it globs `ED/svg/*.svg`) — a caller error, not a gate failure.
  Re-run with the edition dir gives GOLDEN 8, BAD 0 as above.

## 3. Freeze-diff adjudication (mine, from `diff-ru-es.json`)

- Added Cyrillic strings: **0**. No new Russian text was introduced.
- Removed strings: 662 unique strings, every one a single word/fragment:
  explanation-layer vocabulary (`Вставьте`, `Пояснение`, `Составьте`,
  `Соедините`, `Перепишите`, `Перефразируйте`, `Сочинение`, `Ответы`,
  `Прочитайте`, `Посмотрите`, `Страница`, `Русская газета` footer
  fragments) plus wrap-split fragments of P8 key-note lines
  (`декабря`, `глагол`, `подлежащее` on P8). **0 removed strings are
  multi-word Cyrillic** — no removed string is an article sentence.
- Conclusion: only the explanation layer changed. **PASS.**

## 4. P8 last baseline + P5 cursor (measured by me on the rendered product)

- **P8 last key baseline y = 2547.28** (`119. A — 11 de enero`, col 3,
  13pt), read from the P8 SVG and confirmed on the print PDF
  (PyMuPDF max key-span baseline 1910.46 pt = 2547.28 px, footer spans
  excluded). Footer hline y=2596 → **48.7px clear**. Guide 2560:
  **inside**. The flow cursor 2275.34 is the keys-flow cursor, NOT the
  last baseline — confirmed, not a defect.
- **P5**: last ink baseline y = **2557.22** (ex. 82 body, `→ ___` line);
  ink bottom ≈2563; footer hline 2596 → **~33px clear**. The flow
  cursor 2594 is para-gap bookkeeping, not ink — confirmed, not a defect.

## 5. Boxtitle overflow — verified, inherited, observe-do-not-fix is correct

- `boxtitle_check.py` self-run on the edition: 1 DEFECT + 1 OBSERVE —
  P1 `[BODY] 2026 ` +16.7px (OBSERVE), P5 `[TITLE] КТО` +40.3px (DEFECT).
  Self-run on the core: the **same 2 flags with the same values**
  (P1 +16.7px, P5 +40.3px, both DEFECT in the core's self-run).
- My direct measurement (raw SVG elements, not the tool's matching):
  P5 title runs are identical in edition and core — same x/y/size/ink
  (`ПРОСТОКВАШИНО` x=1475.6, `КТО` x=1735.0 and x=1853.3, y=738.5,
  24pt bold; cream box (1439.5, 696.5, 422.5, 442.0), right edge 1862.0
  in both). P1 `2026 ` runs identical in both (y=92 x=1757.8 17pt;
  y=1224 x=1829.7 18.5pt). The overflow is genuinely inherited from the
  frozen core, not introduced or worsened by the fan-out; fixing it here
  would change frozen Russian target geometry. **Observe, do not fix —
  correct call.**
- Tool quirk to note (not an edition defect): running `boxtitle_check.py`
  on the edition prints the P5 title as `DEFECT … regression vs core
  (core -78.0px)`. That line is a cross-directory title-matching
  artifact — the direct measurement above proves the geometry is
  identical. The tool's "regression" line is not to be trusted.

## 6. Spill sweep — 0 SPILL, OBSERVE entries adjudicated

- 35 boxes, 204 candidates, 0 SPILL. All 204 OBSERVE entries are
  ABOVE/BELOW/SIDE candidates (text legitimately near a box: titles
  above boxes, notes below boxes, side punctuation), each with a clear
  gap (e.g. −38.73px, +48.00px, +37.00px). No INSIDE entry, no text
  crossing a box edge. **0 real spills.**

## 7. D2 watch — no glyph touching

- `svglib.py` is byte-identical to the core, so this edition carries the
  D2 fix (unkerned run measurement; trailing-space runs advance by
  unkerned width).
- My independent scan: 117 same-baseline Cyrillic↔Latin adjacencies
  across all 8 SVGs (element-boundary junctions, ink-box measurement).
  Tightest genuine gaps ≥ **+3.32px** (P8 `читаю Lucerna`, 14.5pt);
  next tightest +4.50px and up. **0-gap is 0.**
- Two sub-pixel PIL artifacts needed visual adjudication, reproduced
  exactly as in round 1: P3 `XVIII → века` (−0.40px ink gap, −0.04px
  advance gap) and `— XXVI → зимний` (0.00px ink gap, +0.47px advance
  gap). Both are core Russian article text at byte-identical positions
  in the core. 4× crops of the rendered P3 card (`xviii-4x.png`,
  `xxvi-4x.png` in my scratch dir) show **clear visible gaps** in both
  — the 0.0/−0.4px numbers are PIL integer-getbbox rounding noise, not
  touching. **0 real defects.**

## 8. Model essay — byte-identical to the core

- `MODELO` extracted by AST from `content8.py`: **identical** in edition
  and core. **86 words** by whitespace split (85 excluding the `—`
  token), within the stated 80–100. Dates/weekdays inside the essay are
  internally consistent (Mon 14 work/read, Tue 15 derby, Wed gift prep,
  Thu 17 cinema, Fri VDNKh rink, Sat 19 tree, Sun 20 fair/gifts).

## 9. All 8 cards viewed by me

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
  `ПРОСТОКВАШИНО: КТО ЕСТЬ КТО` (see §5), `ИГРЫ И «АЛИСА»` boxes,
  exercises 65–82. Clean.
- **P6**: palladium + genomes articles with the **new sentence intact
  and clean** («О работе сообщили 2 декабря: она вышла в журнале Nature
  Communications 11 сентября.»), `ЗА И ПРОТИВ` (qualified `примерно
  в 8 раз быстрее`), week box, calendar strip 14–20 with correct
  weekdays (пн/вт/ср/чт/пт/сб/вс), chart 34/27/21/18% with bilingual
  practice-data disclaimer (Russian + Spanish append), exercises
  83–100. Clean.
- **P7**: A2/B1/B2 columns, error clinic with Spanish notes, `метель`
  word box, letters box with two editor's examples + Spanish disclosure,
  8 quotes with Spanish translations + `(Страница N)` tags, next-week
  band. Clean. (Pushkin portrait band-crop with the top of the head cut
  is inherited from the core — core round-3 non-blocking observation,
  unchanged.)
- **P8**: test 113–150 + model essay + full answers 1–150. ANSWERS title
  does not overlap the right note
  (`Cada respuesta con una breve nota en español　✓ = redacción`).
  Last key line `119. A — 11 de enero` sits 48.7px above the footer
  line. Clean.

## 10. Required confirmations (all checked by me)

- **TO-FILL ×10 verbatim from core**: 10 occurrences in the text
  export, 10 in the SVGs, 10 in the sources (content12 2, content34 7,
  content56 1 — content34 has 7 occurrences on 6 lines, line 196 holds
  two). None filled; no result/score/box-office figure stated as fact
  anywhere. KIT line 43 («content12 2, content34 7, content56 1») is
  correct — the cascade's Finding 2 is confirmed.
- **Ex. 71 key unchanged**: `трилогия` in the text export, in the P8
  SVG answers (`71. трилогия — трилогия = tres películas`), and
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
  text-export answers 1–150 parsed programmatically — all 150 present,
  and the key head of each matches the P8 SVG key (149/150 exact; the
  only exception is #150, whose text-export line is the essay pointer
  note while the SVG key is `✓` — the same as the core, `p8.py
  compare` CLEAN). Text-export answers read against their stems — all
  match (see §11).
- **No untranslated Russian explanation string remains**: 0 hits in SVG
  and text export for `Пояснение`, `Вставьте`, `Выберите`,
  `Сопоставьте`, `Составьте`, `Перепишите`, `Перефразируйте`,
  `Сочинение`, `Прочитайте`, `Посмотрите`, `Соедините`, `Дополните`.
  The only `Страница` hits are the intended `(Страница N)` page tags in
  the P7 quotes (8 in the SVGs).
- **Weekdays re-checked with `date -d` (Europe/Moscow)**: 9 Wed, 10 Thu,
  11 Fri, 12 Sat, 13 Sun, 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri,
  19 Sat, 20 Sun, 30 Dec Wed, 11 Jan 2027 Mon — every weekday label in
  the issue is correct.

## 11. Fresh fact-check (mine, 2026-12-07; not the builder's, the cascade's, or the core rounds')

The only content change since round 1 is the palladium sentence (§1,
fresh-verified against the Nature Communications page itself). The rest
of the issue is unchanged from the text round 1 verified; I re-checked
the load-bearing facts against the core round-4 record and my own
reading of the full text export (878 lines, read end to end):

- **Palladium science**: Skoltech + Zelinsky Institute; 10 nmol/L
  (= 1 g in 1,000 tonnes of water — arithmetic: 10 nmol/L × 106.42 g/mol
  ≈ 1 µg/L = 1 g per 10⁶ L); graph algorithm + neural net; ~8× faster
  on simulated spectra (qualified `примерно` in the issue); Pavel
  Gurevich lead author. All correct — **including the publication date
  now** (§1).
- **Championships, Chelyabinsk 17–20 Dec**: 90 skaters — 18 women, 18 men,
  12 pairs, **15 duets**; Petrosyan, Trusova (Ignatova), Gumennik,
  Kondratyuk, Semenenko all in the preliminary list; **Valieva NOT in
  the list**. ✓
- **Kornev / Beijing short-course worlds 1–6 Dec**: Russia 16 medals
  (3-9-4), 4th place; Kornev 3 golds — 50 m fly 21.31 (championship
  record, 2 Dec), 100 m free 44.66 (European record, 3 Dec), 100 m
  medley 49.96 (championship record, 4 Dec, beat 9-time Olympic champion
  Dressel); 7 medals total; captain; Ministry of Sport best athlete of
  the year; World Aquatics best-swimmer nominee; anthem first time since
  2019. ✓
- **Ovechkin**: 41, final NHL season; 21-game drought matching Gretzky's;
  goal 5 Dec in Calgary, Washington 10:3, 1600th NHL game, 2nd goal of
  the season, 931st career goal; first goal of the season vs Seattle
  12 Oct Moscow date (11 Oct local). ✓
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
  son of Oleg Tabakov), Three Bogatyrs and the Swan Geese (Melnitsa,
  Fyodor Dmitriev; geese-swans kidnap children; win by cleverness);
  Yolki 13 from 10 Dec; Cheburashka 3 on 1 Jan. ✓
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
- **Spanish notes spot-checked** (glosses, verb pairs, grammar notes,
  clinic notes, quote translations, word etymology `метель ← мести`):
  all correct Spanish, consistent with the Russian; no mistranslation
  found. Free glosses (`трилогия` → `tres películas sobre un mismo
  mundo`, `телеверсия` → `una película para la televisión`) are
  legitimate learner paraphrases, not errors.
- **150 keys checked against their stems** (full text-export read +
  programmatic key-head match vs the P8 SVG): every key is the correct
  answer to its stem, including the arithmetic (chart 34/27/21/18 sums
  to 100; 11-day holidays 31 Dec–10 Jan; 5 workdays 14–18 Dec) and the
  grammar (ex. 19 `бронируйте` imperative; ex. 36 `начался` masculine
  past; ex. 96 `в тысяче тонн` prepositional; ex. 108 `загадала`
  feminine past; ex. 112 `Деду Морозу` dative; ex. 139 `не рабочий
  день` negation).

## 12. Issues (0)

None. Round-1 Issue 1 is fixed and verified (§1); no new issue was
found in this full round.

## 13. Non-blocking observations (not defects)

1. **Dune world release date — source conflict, not a demonstrable
   error.** The issue says «В мире „Дюна" выходит 18 декабря». One
   source lists the world date as 17 Dec, another as 18 Dec. The Russian
   date (17 Dec, the one that matters to this edition's readers) is
   unanimous. No change.
2. **P7 Pushkin portrait band-crop** (top of head cut) — inherited from
   the core; core round-3 observation, unchanged.
3. **P4 table omits the 9 Dec adaptive-hockey match** — editorial
   selection; the 9–13 Dec header is the festival span. Core round-3
   observation.
4. **Boxtitle tool quirk** — see §5: the cross-directory
   “regression vs core (core −78.0px)” line is a title-matching
   artifact; direct measurement proves identical geometry.
5. **P2 «до 13 лет — бесплатно»** vs source «до 13 лет включительно» —
   negligible wording (core round-3 observation); the fact (kids ≤13
   free with a hotel booking) is correct.
6. **Old-sentence quotes in `FIX-LOG.md:18,108`** (in addition to the
   round-1 record at `proofread-round1-independent.md:278`): the cascade
   log quotes the old sentence once as its `OLD:` label and once in a
   verification line («…» = 0 in both PDFs). Both are fix-record
   quotations of the superseded string, the same historical-record
   category as the round-1 quote the task brief says to retain — not
   product text, not a source, not rendered anywhere. The brief's
   “only residual is round1:278” is imprecise only in that it predates
   the cascade log itself; the substance holds (0× in every source,
   render, text export, and PDF). No change.
7. **P5 `КТО` box-title overhang (+40.3px) and P1 `2026 ` (+16.7px)** —
   inherited core geometry, observed not fixed (§5). Same as W50.

## 14. Standing-rule notes

- No commit, no push (parent handles insertion). No `.py` build source
  was edited. `run.py` was run only in a scratch copy; shipped SVGs
  re-hashed unchanged afterwards. Nothing under `production/2026-w50/`,
  `issues/`, `covers/`, or `hidden_files/w50/` was touched.

**Verdict: FINAL — 0 issues.**
