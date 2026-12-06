# Proofread — Round 1 — 2026-w50-en-ru

**Edition:** `2026-w50-en-ru` (target English, reader Russian) · VOL.7 · week 7–13 December 2026
**Repo commit:** 1462daca (local; no fetch — tunnel down)
**Print PDF:** `The-Lucerna-VOL7-en-ru.pdf` 17,131,196 B · sha256 `33d84300…`
**Web PDF:** `The-Lucerna-VOL7-en-ru.web.pdf` 1,836,947 B · sha256 `4afe0871…`
**Proofreader:** independent round 1 (full proofread, on the rendered artifacts)
**Date:** 2026-12-01
**Scratch:** `hidden_files/w50/scratch-en-ru-round1/` (`logs-b/`, `gates-b/` — this round's own runs)

## Conclusion: NOT FINALIZED / 未定稿

**5 hard defects** (2 P1 layout, 2 wrong Russian words printed on P8, 1 wrong gender in the
`.text.md` answers appendix) + 4 minor Russian-layer polish items. All are fixable in the
fix round; after the fix the edition needs a full re-render and a fresh proofread round
(the P1 fixes touch the masthead area, the P8 fixes touch the answers zone).

Nothing else failed: all 150 answer keys re-derived and correct, all dates/weekdays verified
with `date -d`, ~30 facts re-checked against fresh public sources, all 8 cards read visually,
`.text.md` body checked against the print text layer, all mechanical gates re-run independently.

## Hard defects

### 1. P1 top line — "английскомWEEK" (no space)
- **Where:** P1 masthead top line, y≈92, right-hand segment:
  `… Настоящая жизнь — на английскомWEEK OF DECEMBER 7 TO DECEMBER 13, 2026`.
- **Evidence:** visible on the rendered card `p1-front.png` (the Russian word runs into
  `WEEK`); the print PDF text layer itself holds it as one token, `на английскомWEEK…`.
  KIT measurement: ink gap 2 px where a real word space in this line measures 11 px.
  My own column-ink scan of the card: real word spaces in this line are 10–24 px;
  the junction gap is letter-scale (2 px), i.e. no word space at all.
- **Fix:** re-space the slots (shorten the Russian tagline or move the English date block
  right) so a real space appears between `английском` and `WEEK`. P1 only.

### 2. P1 sub-kicker — "АНГЛИЙСКИЙТЕКСТ" (no space)
- **Where:** P1 sub-kicker under the masthead, y≈372:
  `АНГЛИЙСКИЙТЕКСТ　ПОЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ`.
- **Evidence:** visible on the rendered card (the two words are joined); KIT measurement:
  ink gap 4 px where a real word space in this line measures 19 px. The source string
  separates the words with U+3000 (ideographic space), which renders at ~0 width in this
  font — the freeze diff shows 9 added U+3000 characters across the edition (2 on P1).
- **Fix:** same as (1): re-space the slots or replace the U+3000 separators with a real
  space / shorter tagline. P1 only; P2–P8 footers are clean (verified on all 8 cards).

### 3. P8 answer 38 note — wrong Russian word, IN PRINT
- **Where:** P8 ANSWERS, "— Страница 3 —": `38. b (Диаграмма b)`. Also in `.text.md`
  appendix line 1109: `38. [A2] Подберите слова — b (Диаграмма b)`.
- **Why wrong:** "Диаграмма" is a data chart / diagram. The word here is the music chart
  (the P3 article gloss itself says: `a chart = список самых продаваемых песен`).
  Correct Russian: **"Чарт"** (or "Хит-парад"), i.e. `38. b (Чарт b)`.
- **Fix:** change the note in the registry (`content8.py` / registry) so print and
  `.text.md` both read `Чарт`.

### 4. P8 answer 148 note — wrong Russian gloss, IN PRINT
- **Where:** P8 ANSWERS, "— Страница 8 —": `148. stamps (stamps = письма)`. Also in
  `.text.md` appendix line 1329: `148. [A2] Диалог — stamps (stamps = письма)`.
- **Why wrong:** "stamps" = postage stamps = **"марки"**, not "письма" (letters).
  The dialogue is about buying Christmas stamps at the post office.
  Correct: `148. stamps (stamps = марки)`.
- **Fix:** change the note in the registry so print and `.text.md` both read `марки`.

### 5. Answers appendix Q31 note — wrong gender, `.text.md` ONLY (not in print)
- **Where:** `.text.md` appendix line 1095:
  `31. [B1] Выбор ответа — C (Мойин выиграла Bake Off 24 ноября)`.
- **Why wrong:** Moyin Odeniran is male ("He beat Tom Whittaker…", "Mr Odeniran" in the
  sources; the P3 article says "He beat Tom Whittaker and Mo Mahir").
  Correct: **"Мойин выиграл"**.
- **Scope:** the printed P8 shows only `31. C` with no note (verified: no `выиграла` /
  `Мойин` in either PDF text layer or `svg/p8-test.svg`), so the print is clean.
  The `.text.md` is a deliverable (site body text), so this still counts as a defect.
- **Fix:** change the registry note to `выиграл`.

## Minor Russian-layer polish (observations, not hard defects)

6. **P2 gloss unnatural:** `a timetable = список времени поездов` — natural Russian is
   **"расписание поездов"** (which is exactly what the Q24 answer note itself uses:
   `24. c (Расписание c)`). Suggest aligning the gloss to `расписание`.
7. **Answer notes leave English words untranslated, inconsistently:** Q40 `Stream a`,
   Q41 `Showstopper c`, Q75 `Treble b`, Q76 `Checkout d`, Q77 `Glitterball a` — vs.
   translated notes elsewhere (e.g. Q38–39, Q56–59). Either translate them
   (e.g. `Прослушивание`, `Шоу-стоппер`…) or leave as-is deliberately; at minimum make
   the choice consistent within one answers block.
8. **Q106 note awkward:** `whether = if (для того, чего мы не знаем)` — the parenthetical
   is hard to parse. Suggest `whether = if (не знаем, будет ли…)`, or drop the
   parenthetical.
9. **Q74 note format differs:** `74. c (защищать)` carries no letter inside the
   parentheses, unlike Q24–27 etc. (`24. c (Расписание c)`); and Q77 prints with no
   parenthetical at all in print (`77. a`) while the appendix has `(Glitterball a)`.
   Cosmetic inconsistency only.

## Mechanical gates (all re-run independently this round)

| Gate | Result |
|---|---|
| freeze baseline (core repro) | **8/8 SVGs byte-identical**; shipped core SVGs unchanged by the run |
| freeze diff core-en → en-ru | p1 +138/−19, p2 +159/−28, p3 +110/−23, p4 +111/−24, p5 +102/−24, p6 +108/−23, p7 +284/−46, p8 +359/−75. Total **151 added Latin strings — all fragments of the Russian explanation layer** (gloss prefixes like `. — a chart = `, grammar labels, P8 note fragments); no English article text removed or changed. Added CJK: 9 × U+3000 (see defect 2) |
| p8 extract | noted **74/150** (same set as core) |
| p8 compare | **CLEAN**, keydiff=[150] (legitimate: Q150 is an open writing question, key re-aimed at the reader's language) |
| occlusion audit | selftest OK (all 6 planted classes fired, clean controls silent); edition **0 flags**, core 0 flags, NEW vs core **0** |
| boxtitle check | 20 titles, 352 body lines, **0 DEFECT**, 0 OBSERVE, 0 marginal |
| spill sweep en-ru | **1 SPILL** — P1 `Palace. (p. 5)` +10.4 px below IN BRIEF box (box bottom 2290.0, text y=2300.4); 181 OBSERVE |
| spill sweep core-en | **1 SPILL, identical** — same text, same +10.4 px, same box. Core-inherited, adjudicated (see below) |
| print/web text layers | **8/8 pages token-multiset identical** |
| P8 minimum font | **11.25 pt** (target ≥ 11.25 pt); no spans ≤ 10 pt |
| `.text.md` vs print text layer | Token multiset: only export metadata differs (file header lines, `## Page Pn` headings, `EXERCISE:`/`MATCH:` export labels). All article/exercise content present. The 119 long lines not found verbatim are 3 header lines + 116 `EXERCISE:`/`MATCH:` lines, whose mismatch is the export label + interleaved level chips / Russian instruction labels in the PDF reading order — no content missing. P1 defect (1) shows up here too: the PDF text layer holds `английскомWEEK` as one token |
| Answers appendix | 150 parsed, numbers continuous 1–150; all 150 numbers present in the printed P8 answers zone |

## Visual check (all 8 cards read)

- **P1:** defects 1 and 2 confirmed visually; IN BRIEF spill visible — the line
  `Palace. (p. 5)` sits just below the cream box edge, fully legible, nothing clipped.
  Word-of-the-week box complete (`…only the final names are on it.`), not clipped.
  Footer `Страница 1 из 8`. LIGHTNING QUIZ 7–10 correct.
- **P2–P8:** clean — no overflow, no overlap, no footer intrusion; footers
  `Страница 2 из 8` … `Страница 8 из 8`; all exercises 11–150 present with correct
  numbering; all images present with PD/CC0 captions (per KIT).
- **P8:** answers zone dense but complete; defects 3 and 4 visible in print
  (`38. b (Диаграмма b)`, `148. stamps (stamps = письма)`); Q31 prints as bare `31. C`.

## What was verified (scope)

- **150/150 answers re-derived from the questions** — all keys correct, including all five
  matching sets (P2 24–27 c/a/b/d; P3 38–41 b/d/a/c; P4 56–59 b/d/c/a; P5 74–77 c/b/d/a;
  P8 141–144 c/d/b/a), cloze 112–119, dialogue 145–149, MCQ distribution.
- **All date–weekday pairs** verified with `date -d` under `TZ=Europe/London` (Dec 7 Mon,
  Dec 13 Sun, Dec 12 Sat, Dec 6 Sun, Dec 11 Fri, Dec 18 Fri, Dec 21 Mon, Dec 23 Wed,
  Dec 25 Fri, Dec 24 Thu, Dec 14 Mon, Jan 4 2027 Mon, Jan 5 Tue, Jan 6 Wed, Jan 1 Fri,
  Jan 3 Sun, Nov 27 Fri, Nov 24 Tue, Nov 29 Sun, Nov 28 Sat, Nov 30 Mon, Nov 25 Wed,
  Nov 21 Sat, Nov 6 Fri, Nov 23 Mon, Dec 1 Tue, Dec 19 Sat).
- **~30 facts re-checked against fresh public sources** (2026-11-28 – 2026-12-01):
  SPOTY (Sun Dec 13 17:45 Salford, BBC One + iPlayer; 5 of 9 awards public vote;
  shortlist Mon Dec 7; Men's Footballer nominees Bellingham/Kane/Mbappé/Rodri/Yamal;
  voting closed 9 a.m. Fri Nov 27; Kane won the 2026 Ballon d'Or); Nations final
  France 40–34 South Africa, Nov 29 Twickenham, 20–3 HT, Attissogbe 85th-minute winner
  from an uncontested scrum, 4 tries each, France to world No. 1, plus all six
  finals-weekend scores; WWC 2035 (confirmed Mon Nov 23 Extraordinary FIFA Congress,
  sole "All Together" bid by acclamation, 4.3/5, 48 teams, 19–22 stadiums in 16 cities,
  first UK World Cup since 1966; 2031 USA/Mexico/Costa Rica/Jamaica); Ofgem cap
  (announced Wed Nov 25, +26% £1,723→£2,166 (+£443), Jan 1–Mar 31 2027, £100 payment
  to ~20m households bands A–D in England, announced Nov 29); Poundland administration
  (Wed Nov 25, AlixPartners, ~600 stores, ~11,000 jobs at risk, shops open);
  Bake Off (Moyin Odeniran 22, Loughton, series 17 final Tue Nov 24, beat Tom Whittaker
  and Mo Mahir, citrus cake / nine crème brûlée doughnuts / British-landscapes
  showstopper, political economy student at King's College London, earned a first);
  Zootropolis 2 (UK £6m from 618 cinemas, +67% on 2016's £3.6m; global $497.2m in
  3 days / $556m over 5 days, biggest animated opening ever); Wicked: For Good
  (£7.7m second weekend Nov 28–30, £32.1m total, opened Nov 21); Royal Mail last
  posting dates (2nd Class Fri Dec 18, Tracked 48 Sat Dec 19, 1st Class/Tracked 24
  Mon Dec 21, Special Delivery Wed Dec 23, no collections/deliveries Dec 25–28);
  Strictly semi-final (Sat Dec 12, S24E23 18:30; hosts Emma Willis/Josh Widdicombe/
  Johannes Radebe; two new routines; results Sun Dec 13; Musicals Week Dec 5;
  semi-final list out Sun Dec 6; Blackpool Nov 21; Cach Mercer & Maddie Ingoldsby
  39/40 Jive to "Mambo No. 5", joint top with Tabby Stoecker Charleston and John
  Nellis Viennese Waltz; Lacey Turner favourite, Tabby Stoecker second);
  I'm a Celebrity (series 26 from Mon Nov 16 9 p.m. ITV1, 11 campmates + Leigh Francis
  joined ep. 3 Wed Nov 18, AJ Odudu returned, first eviction Mon Nov 30, final listed
  Mon Dec 7 9 p.m. but ITV has NOT confirmed, Ade Adepitan first wheelchair user);
  Josh Kerr mile WR 3:42.66 (London Diamond League Jul 18 2026, beat El Guerrouj
  3:43.13, 1999); Amy Hunt four golds at the Europeans in Birmingham; Matt Weston
  double Olympic gold Milano-Cortina 2026; McIlroy won the Masters 2026 second year
  running (Apr 12, beat Scheffler by one); Christmas No. 1 (75th, chart week
  Fri Dec 18–11:59 p.m. Thu Dec 24, revealed Christmas Day Fri Dec 25 on BBC Radio 1
  Official Chart 1–3 p.m., first Christmas Day reveal since 2020; Rodrigo
  "take me home (4 christmas)" debuted No. 8, 13th UK Top 10, released Fri Nov 6;
  Elton John & CMAT "Step Into Christmas"; Sam Fender cover = John Lewis advert
  "Gloria and Pickles" soundtrack; James Blunt "Another Year" out Nov 27; Jamie Miller
  contender; Hawkstone Farmers Choir; Wham! "Last Christmas" favourite; Kylie "XMAS"
  won 2025 taking the crown from Wham!); darts draw (made Mon Nov 30, Littler v Kist,
  128 players, £5m fund, £1m winner, Dec 11–Jan 3, Great Hall first time after
  19 years in the West Hall; Littler won the 2026 final 7–1 v van Veen, 2025 7–3 v
  van Gerwen; third straight would be first since Phil Taylor; no play Dec 24–26 or
  New Year's Eve); trains (DfT announced Nov 30, new timetable Sun Dec 13, 700,000+
  extra seats/week, 2,000+ services, Southeastern 1,100/week, Northern ~70/week
  mostly Sundays +16,000 seats Manchester–Liverpool–Sheffield, Chiltern ~60,000
  seats/week, two trains/hour London–West Midlands, timetable changes twice a year);
  curriculum (unveiled Mon Nov 30, Education Secretary Lucy Powell, first major
  revision in over a decade, daily reading-for-pleasure primary / regular secondary,
  statutory Year 8 reading check, halve the reading disadvantage gap by 2035,
  ≥80% meeting the expected standard vs 75% in 2026, £650,000 National Year of
  Reading → permanent National Reading Movement, reading enjoyment rose 2026 first
  time in five years, compulsory citizenship from primary, oracy assessment at end
  of primary, new vocational GCSEs from 2029, England only); Matchweek 15 (all 10
  fixtures + kickoff times exact); schools break up Fri Dec 18, back Mon Jan 4
  (England/Wales), NI Dec 21–Jan 1, Scotland back Tue Jan 5 / Wed Jan 6.
- **Arithmetic:** P6 practice bill 80+63=143, ×12=1,716, 26% ≈ £37, →£180;
  P2 700,000/7=100,000/day; P3 6.0/3.6=1.667 → 67% more; P6 £443/£1,723=25.7% ≈ 26%;
  P8 model text counted = 97 words (target 80–100).
- **Cross-references:** P1 IN THIS ISSUE titles/levels/pages match the real pages;
  IN BRIEF "(p. 4)/(p. 4)/(p. 5)" correct; "Page 5 has the dancers/darts",
  "page 1 has the votes" correct; P2/P3/P8 VOL.8 promises mutually consistent;
  P7 NEXT WEEK VOL.8 dates (Strictly final Sat Dec 19, counting week opens Fri Dec 18,
  schools break up Fri Dec 18) consistent.
- **Golden Sentences (P7):** all 8 verified verbatim against the issue text
  (P1, P2, P3×2, P4, P5, P6×2).
- **Readers' Corner promise chain:** W49 en-ru P7 says "VOL.5 promised real letters from
  VOL.6. No letters arrived by press time… Real letters… will appear here from VOL.7"
  — so the W50 statement "VOL.6 обещал настоящие письма начиная с VOL.7" is accurate.
- **Russian explanation layer reviewed in full:** all other glosses/notes correct
  (including Q66 "Литтлер выиграл", Q69 "«Зверополис 2» собрал", Q33 "«Злая» собрала",
  P7 grammar notes, Readers' Corner text).
- **ABSTRACT.txt:** Russian, single line, no ASCII double quotes, 498 B.
- **No defects in:** English core text, all 150 answer keys, dates/weekdays, arithmetic,
  cross-references, golden sentences, images/captions, ABSTRACT, VOL.7 numbering,
  week dates.

## Known / adjudicated items (not defects)

- **P1 IN BRIEF spill** (gate table above): core-inherited, identical value and place in
  core-en; per task instruction it goes on the fill-in round checklist and does not
  block finalization. The line is fully legible; nothing is clipped or overlapped.
- **keydiff Q150:** legitimate — Q150 is an open writing question; the printed key is
  re-aimed at the reader's language. p8 compare verdict CLEAN.
- **TO-FILL T1–T4** (SPOTY shortlist/winner, Strictly semi-final list, jungle final
  date/winner, Matchweek 15 results): present 4/4, marked, untouched — press-time
  fills, not defects.
- **`.text.md` Answers appendix vs printed P8:** the appendix carries the full registry
  notes for all 150; the printed P8 carries a noted subset (74/150). By design, not a
  mismatch. Only the keys must agree — they do.
- **Caveat (not a defect):** the £2.6bn total cost and the £274 median winter-bill rise
  on P6 come from the core KIT's 2026-11-30 sourcing. This round re-verified the cap
  figures (£1,723→£2,166, +£443, +26%), the £100 payment, ~20m households, bands A–D
  in England, and the Nov 29 announcement, but did not separately re-verify £2.6bn /
  £274 against a fresh source. The £2.6bn is consistent with ~26m households × £100
  across the England + Scotland/Wales schemes.

## Fix-round checklist (for the coordinator)

1. P1 top line: give `английском` a real space before `WEEK` (defect 1).
2. P1 sub-kicker: give `АНГЛИЙСКИЙ` a real space before `ТЕКСТ` (defect 2).
   Both are P1-only; P2–P8 are clean.
3. Registry note Q38: `Диаграмма` → `Чарт` (defect 3).
4. Registry note Q148: `stamps = письма` → `stamps = марки` (defect 4).
5. Registry note Q31: `Мойин выиграла` → `Мойин выиграл` (defect 5).
6. Polish items 6–9 (optional, same fix round): P2 gloss `список времени поездов` →
   `расписание поездов`; translate or consistently leave the English words in the Q40/
   Q41/Q75/Q76/Q77 notes; reword the Q106 note; align the Q74 note format.
7. P1 IN BRIEF spill (`Palace. (p. 5)` +10.4 px) — fill-in round checklist item
   (core-inherited, not blocking).
8. After the fix: full re-render + fresh proofread round (masthead and answers zone
   both change).
