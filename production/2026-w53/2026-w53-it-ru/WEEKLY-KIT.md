# WEEKLY-KIT — 2026-w53-it-ru

## §1 Identity
- Edition: `2026-w53-it-ru` — Italian target, RUSSIAN readers.
- Volume: VOL.10. Issue: 28 dicembre 2026 – 3 gennaio 2027 (Monday 28
  December 2026 – Sunday 3 January 2027; weekdays verified with
  `date -d`, Europe/Rome: 28 Mon, 29 Tue, 30 Wed, 31 Thu Dec 2026;
  1 Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed Jan 2027; 16 Tue, 20 Sat Feb 2027).
- Source: `production/2026-w53/core-it/` (Italian core, round-6
  independent proofread FINAL, zero findings). Core four SHA verified
  at start, all match core KIT §8 / round-6 report: text
  `b1adebf286e73c7941daf43cd43a25237f9f4505dafe6c67d6769141dba2ff9a`
  (50,453 B), print
  `854822534111efea99811dcf87cfaf24dbffeb030595db6f3b42a2dbf24486bc`
  (449,679 B), web
  `a8111222f5dac4db590551f308f1c39c2d9691c3a6e25d3927216ee009282ec7`
  (371,943 B), ABSTRACT
  `f1ca415808d47b46749ebb68d26fcada3d843e2e0fd42e718ad0897d6f7c656f`
  (314 B).
- Target-language content (Italian articles, headlines, exercises,
  keys) is frozen from the core; the explanation layer (glosses,
  exercise instructions, captions, P8 answer notes, furniture) is in
  RUSSIAN, written natively (Russian date forms «31 декабря»,
  24-hour colon times «11:15», decimal comma, deadline form
  «по 31 декабря включительно», «единственно верного ответа нет»).
  TO-FILL markers: 11, preserved verbatim, same order, none
  pre-written. Reader-letters promise: editor's example printed with
  Russian disclosure, promise rolled to VOL.11, as in the core.
- Excerpt seed (it family, frontmatter verbatim, exercises=150):
  «Giovedì 31 dicembre l'Italia festeggia il Capodanno in piazza. A
  Palermo la Rai trasmette in diretta «L'anno che verrà», con Marco
  Liorni.» Recorded here only; this builder does not publish.
- Fan-out built 2026-12-21 by the it-ru fan-out builder. Not published.

## §2 Russian furniture source
- `tools/tables.py` has no `ru` furniture column (known); furniture
  follows the shipped W52 it-ru edition verbatim (VOL.9→VOL.10):
  masthead «ИТАЛЬЯНСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.10　CAPODANNO　CENONE
  SERIE A» (34/6.0), top strip «OGNI SETTIMANA IN ITALIANO　КАЖДУЮ
  НЕДЕЛЮ НА ИТАЛЬЯНСКОМ», footer «La Lucerna　ИТАЛЬЯНСКИЙ
  ЕЖЕНЕДЕЛЬНИК VOL.10　ТЕКСТЫ НА ИТАЛЬЯНСКОМ　ОБЪЯСНЕНИЯ НА
  РУССКОМ» + «Страница {n} из {total}», gloss prefix «Примечание — »,
  band names VITA　ПОВСЕДНЕВНАЯ ЖИЗНЬ / CULTURA　КУЛЬТУРА /
  SPORT　СПОРТ / GIOVANI　МОЛОДЁЖЬ / APPROFONDIMENTO　ПОДРОБНЕЕ /
  LINGUA　ЯЗЫК / VALUTAZIONE E RISPOSTE　ПРОВЕРКА И ОТВЕТЫ,
  «ESERCIZI　УПРАЖНЕНИЯ СТР. n», «Ответы на странице 8 · Ищите
  упражнение по номеру», «E TU?　А ВЫ?», «LA NOTIZIA　ГЛАВНАЯ
  НОВОСТЬ», «ADESSO TU　ТЕПЕРЬ ВЫ», «IN BREVE　КОРОТКО»,
  «QUIZ LAMPO　БЛИЦ-ВИКТОРИНА», «ERRORI TIPICI　ОШИБКИ»,
  «FRASI DELLA SETTIMANA　ФРАЗЫ НЕДЕЛИ», «LA PROSSIMA SETTIMANA
  НА СЛЕДУЮЩЕЙ НЕДЕЛЕ (VOL.11)», «RISPOSTE　ОТВЕТЫ — по страницам:
  найди свой номер», «Каждый ответ с кратким примечанием · ✓ =
  задание на письмо», «— СТРАНИЦА {n} —». Type labels (W52 it-ru):
  Дополните предложение 62, Выберите ответ 61, Соотнесите слова 12,
  Составьте предложения 7, Верно или неверно 3, Найдите ошибку 4,
  Письмо 1. Instr: Дополните / Соотнесите слова и определения /
  Составьте предложения / Верно или неверно / Исправьте / Напишите.
  Cross-checked against the finalized W53 de-ru/en-ru KIT furniture
  forms (same «Примечание»/«Страница n из 8»/«единственно верного
  ответа нет» conventions).

## §3 Build / reproduce
- Sources: `bslib4.py`, `svglib.py`, `run.py`, `content12.py`,
  `content34.py`, `content56.py`, `content7.py`, `content8.py`,
  `render.py`, `dump_reg.py`, `checks.py`, `assets/` (7 images +
  CREDITS.md + lucerna-moth.svg, licences as verified in the core).
- Translation applied via scratch `make_map.py` + `map.json` +
  `apply_map.py` (two-phase: verify all [old, new, count] on copies,
  abort writing nothing on any mismatch, then apply; 242 entries,
  473 replacements; old-string scope = the it-en sibling's map for
  the same core, plus instr «Scrivi»→«Напишите» and the P8 page
  separator), plus count-verified fix scripts (exec Python
  replacements only, never muse.write/edit on build sources):
  P6/P7 bridge shortening (flow), P1 IN BREVE brief shortening
  (occlusion LINEX), P4 match-right shortening, match-note
  «term —  definition» spacing compensation.
- Font routing: `svglib.py` `_D5_READER = "ru"` (sans Latin+Cyrillic
  in Noto Sans Medium/Bold) + en-ru Cyrillic-serif routing (serif
  Russian in Noto Serif, measured with the Medium face) + D2
  trailing-space / run-followed-by-run unkerned advance, plus the
  round-2 seam fix in `svglib.py` (`_seam_extras`): a serif space
  cluster touching Cyrillic (directly or through attached
  punctuation) is widened to 0.38em (extra capped at 2.0 px, so
  larger serif sizes keep proportions; clusters already that wide —
  the builder's compensating double spaces — get nothing), and a
  closing bracket/`»` after a Cyrillic run joins that run at render
  time (es-ru round-2 fix) so no extra-wide gap opens before it.
  Latin-only strings and the sans layer are untouched. `bslib4.py`
  W52 it-ru adaptations: P8-keys line-height clamp 1.08, match_set
  instruction wrapping. pdffonts: all fonts embedded, subset,
  ToUnicode (Newsreader/UnifrakturMaguntia/Noto Sans/Noto Serif +
  CJK SC faces for U+3000 separators).
- Built with `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
  only:
  1. `python run.py` — TOTAL 150, zero FLOW OVERFLOW / HEAD TOO
     WIDE / NOSPACE warnings.
  2. Claim render lock (`tools/render.lock.d/` + owner.txt, atomic
     mkdir, 5 s polling, available ≥500 MB; final render claimed
     after 3 tries, available 1247 MB), `python render.py`
     in the edition dir (8 cards + print PDF + web PDF via
     `tools/webpdf.py`), release own lock only.
  3. `tools/flate_to_jpeg.py --quality 80` on both PDFs (7 image
     streams swapped in each; text layer byte-identical pre/post;
     render mean-abs-diff at 72 dpi worst page print 0.000102, web
     0.000267; gate ≤0.0005).
  4. `python dump_reg.py` — registry.json to scratch +
     `2026-w53-it-ru.text.md` from SVG text.
  5. `python checks.py`; `tools/freeze.py baseline|diff`;
     `tools/p8.py extract|compare`; `tools/occlusion_audit.py`;
     `tools/boxtitle_check.py`; `tools/spill_sweep.py`;
     `tools/style_check.py`; `pdftotext` plain + `-layout` print
     vs web.
- `ABSTRACT.txt`: one line, Russian, practice framing («150
  упражнений по темам этой недели»), no ASCII double quotes.

## §4 Counts (registry, verified)
- TOTAL exercises: **150**. By page: P1 10, P2 18, P3 18, P4 18,
  P5 18, P6 18, P7 12, P8 38. By level: A2 46, B1 71, B2 33.
  Model text (P8 H): 88 words (80–100).
- Registry vs core registry: keys identical except ex. 150
  open-task label translated (never printed as a key); level/page
  identical for all 150; 26/150 notes identical to core
  (verb-formula notes, kept Italian per W52 it-ru precedent),
  124 translated into Russian.
- P8 answer minimum font 9.75 pt (PyMuPDF spans, answers region);
  last answer baseline 1900.4 pt on a 2025 pt page (real span
  origin, footer excluded), above the footer (1968 pt).

## §5 Per-page contents
- P1 PRIMA (A2, 10 ex.): Capodanno in piazza Thu 31 Dec; Rai 1
  «L'anno che verrà» from Palermo, Marco Liorni; Napoli/Roma/
  Genova/Sassari/Bologna concerts; Milano free with reservation,
  20.000 places; Torino Inalpi Arena; Canale 5 from Alghero;
  week calendar; Politeama PD photo; cenone mini-feature;
  IN BREVE. Ex. 1–10.
- P2 VITA (A2, 18 ex.): lenticchie/cotechino; Federconsumatori
  cenone €57,78 / €33,27, 32,5% cut a course; Tecnè/Federalberghi
  travel (19M all holidays, 91% stay in Italy; 10M Capodanno);
  botti bans (Treviso); saldi + Epifania/Lotteria Italia; ponti
  2027 box. Ex. 11–28.
- P3 CULTURA (A2→B1, 18 ex.): Fenice New Year concerts, Noseda;
  Umbria Jazz Winter Orvieto; cinema 31 Dec / 1 Jan, box office
  TO-FILL; Sanremo bridge. Ex. 29–46.
- P4 SPORT (B1, 18 ex.): Bormio Stelvio downhill/super-G 28–29
  Dec, results TO-FILL; volleyball Coppa Italia quarter-finals
  29–30 Dec; Serie A MD17 resumes Sat 2 Jan, all ten fixtures;
  Tuffo nel Tevere expected 1 Jan. Ex. 47–64.
- P5 GIOVANI (B1, 18 ex.): Sanremo 2027, 25 Campioni, songs
  secret until 16–20 Feb; New Year's Eve piazzas; Gen Z savings
  surveys (Acri-Ipsos Doxa; GenerationShip named in print).
  Ex. 65–82.
- P6 APPROFONDIMENTO (B2, 18 ex.): manovra 2027 — Senate 28–30
  Dec, 31 Dec deadline, esercizio provvisorio, vote outcomes
  TO-FILL; president's year-end message TO-FILL; real-data chart
  (single scale): cenone €57,78 / €33,27, travel €582 / €1.388.
  Ex. 83–100.
- P7 LINGUA (A2→B2, 12 ex.): dates/times, spero che +
  congiuntivo, periodo ipotetico; ERRORI TIPICI; LA PAROLA
  (il brindisi); LETTERE DEI LETTORI (editors' example — no real
  letter arrived, disclosure in Russian, promise rolled to
  VOL.11); FRASI DELLA SETTIMANA (8, verbatim from this issue);
  LA PROSSIMA SETTIMANA (VOL.11).
- P8 VALUTAZIONE E RISPOSTE (38 ex.): sections A–H, the week's
  test; RISPOSTE — all 150 answers with short Russian notes;
  150. ✓ model text (88 words).

## §6 Files — sizes and SHA-256
- Text `2026-w53-it-ru.text.md`: 58,742 B
  `252df2c4dd140cdd92e8c13565e9b1b8472c223b6926df94297ba7d29a8ce7f0`
- Print PDF `Lucerna-VOL10-it-ru.pdf`: 756,630 B
  `9924ba55f23b1756b315119a213bd2328023b10dfdac8dfe11d85ae8c116002b`
- Web PDF `Lucerna-VOL10-it-ru.web.pdf`: 675,703 B
  `f113c7753ef3be2a309743c636653dce0d426fe22f4073b1079cc16180f1ad5f`
- `ABSTRACT.txt`: 621 B
  `74ae8c33ab58fef23b89775bd873e5fed5fdf8a2640c7a2bc0e2243b4cc6c525`
- 8 SVGs in `svg/`, 8 cards (1950×2700 PNG) in `cards/`.

## §7 Gates (all re-passed 2026-12-22 after the round-2 seam fix; see FIX-LOG.md)
- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE /
  0 NOSPACE.
- `checks.py`: PASS (8 golden FRASI quotes with measured counts
  [1,1,2,2,1,1,1,1]; footer ×8; page lines 1–8 ×1; TO-FILL == 11;
  forbidden 2026-w53 / W53 / TODO / standalone "cover" all 0).
- Freeze baseline (self-reproduction): **8/8 byte-identical**;
  shipped core SVGs unchanged by the run.
- Freeze diff core-vs-edition: adjudicated — added CJK is only
  U+3000 (35, the bilingual-head separator); added strings are the
  Russian explanation layer (word-split serif runs inflate counts,
  esp. P8); removed strings are per-page identical to the builder
  run (seam fix removed nothing further), >60 chars only
  explanation layer (P1 caption/quiz instruction, P8 answer notes)
  plus the P6 «PROPOSTA ≠ LEGGE» line re-split by the ≠ run (text
  intact); no article text, headline, stem or key removed.
- `p8.py extract`: **150/150**. `p8.py compare`: **CLEAN,
  missing=[] extra=0 uncertain=[] keydiff=[]** (note-set equality
  with core).
- Occlusion audit: **0 flags** (selftest OK, all 6 planted
  classes fired, clean controls silent). Initial 6 LINEX on P1
  (IN BREVE overflow) fixed by shortening two briefs, rerun clean.
- Boxtitle check: **0 DEFECT**, 0 OBSERVE, 0 marginal (24 titles,
  280 body lines).
- Spill sweep: **0 SPILL** (29 boxes, 101 candidates, 101 OBSERVE
  — adjudicated: head/band texts near box edges, geometry as
  core).
- Style check rc=0: P8 min font 9.75 pt, paper #fbfaf6, badges
  141 (A2 43 / B1 68 / B2 30), mismatches none, CJK visible 0.
- pdftotext print vs web: plain **byte-identical** (59,908 B);
  `-layout` **byte-identical** (122,218 B). Both 8 pages,
  1462.5×2025 pt, embedded text layer.
- JPEG q80 re-encode: 7 image streams swapped in each PDF; text
  layer byte-identical pre/post both PDFs; render mean-abs-diff
  worst page print 0.000102, web 0.000267 (gate ≤0.0005).
- All 8 cards visually inspected page by page: no overflow,
  overlap, footer intrusion or caption/image mismatch. P8 seam
  audit after the round-2 fix: all 736 Cyrillic-seam space
  clusters in the 150 answer lines measured (glyph-bearing ink
  gaps) — 720 single-space seams now 5.08–6.77 px at answer size
  (min/median/max 5.08/5.94/6.77, was 3.31/4.17/5.00), 16
  double-space match-note seams unchanged at 7.17–7.82 px with no
  extra applied; flagged ex. 55/59/86/90/103/133/135/136 and
  tight ex. 101/138 all ≥5.21 px. All 150 answers also read at
  2× enlargement in 8 column crops (scratch-fix-it-ru/qc/):
  no glued or extra-wide seams. Fixes during self-proofread:
  P6/P7 bridge shortening (P7 Manzoni image restored), P1 IN
  BREVE shortening, P4 match-right shortening, match-note dash
  spacing; whole issue re-rendered after each fix round, gates
  above are final values.

## §8 TO-FILL (11 markers, 8 groups — stay printed and unfilled)
1. Rai «L'anno che verrà» full cast/scaletta, piazza crowds, TV
   ratings — P1 «CHI CANTA A PALERMO?» (2 markers) — after 31 Dec.
2. Cinema weekend box-office ranking — P3 and P5 (2 markers) —
   after 4 Jan.
3. Bormio downhill + super-G results — P4 — after 28/29 Dec.
4. Volleyball Coppa Italia semifinalists + SuperLega scores —
   P4 — after 30 Dec / 3 Jan.
5. Serie A MD17 ten scores + standings — P4 (article, fixtures
   box, programme line; 3 markers) — after 3 Jan.
6. Tuffo nel Tevere confirmation — P4 (printed «atteso») — 1 Jan.
7. Manovra Camera/Senate vote outcomes + Gazzetta Ufficiale —
   P6 — by 31 Dec.
8. President's year-end message time/words — P6 — 31 Dec evening.
Total printed TO-FILL occurrences: 11, as in the core, same order.
No result, cast, score, vote or lyric is pre-written anywhere.

## §9 Notes for the independent proofreader
- Explanation layer is Russian throughout; Italian remains only
  as target-language core text, quoted terms, gloss word lists
  and verb-form answer notes (e.g. «mangiare: noi mangiamo le
  lenticchie»), mirroring the W52 it-ru reference edition. Every
  gloss word occurs in its article (checked against the text
  export).
- Reader letters: no real letter arrived; P7 prints the editors'
  example with Russian disclosure, promise rolled to VOL.11.
- Builder self-proofread round 1 in `proofread-round1.md`
  (self-check only, not FINAL).
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-it-ru/`
  (make_map.py, map.json, apply_map.py, render_driver.sh, run/
  render/freeze/p8/occlusion/boxtitle/spill/style logs,
  registry.json, print/web raw+q80 PDFs, pdftotext outputs, qc/).
- Nothing published: no insert, commit, push or index.json change.
