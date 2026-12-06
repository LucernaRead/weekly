# Proofread Round 1 — 2026-w50-ru-it (Russian target, Italian reader)

- **Edition:** 2026-w50-ru-it, VOL.7, issue week 2026-12-07 – 2026-12-13
- **Round date:** 2026-12-05 (UTC)
- **Proofreader:** independent round-1 agent (no source edits made in this round)
- **Artifacts checked (SHA-verified against the task brief before work started):**
  - print `Lucerna-VOL7-ru-it.pdf` — 20,537,986 B, 8 pages, SHA256 `e433b074f76043fd801d7a02f4781a8e358345a80a116c6165142c2e26cd4a4c`
  - web `Lucerna-VOL7-ru-it-web.pdf` — 2,826,098 B, SHA256 `5ee7200c9bf3bd90dd3df8f5b8e08356a228cd6ef347b76b3c1d0f488241d4a1`
  - `2026-w50-ru-it.text.md` — 64,691 B, 284 blocks, 150 exercises, SHA256 `8165ecb66f0a1afe0312b7cdfc10b94476704418020170dccead17217d924d2b`

## Conclusion: NOT FINALIZED — 1 finding

Per SOP §8, finalization requires a whole full round with zero findings. This round found **1 finding** (exercise 69, below). The fix + full re-render + a fresh full proofread round are required. Everything else in this round passed.

## Finding (blocks finalization)

### F-1 — Exercise 69 (P5, section A «ПОНИМАНИЕ») is defective

- **Question (text.md line 432):** «Какая песня была №1 в чарте „Яндекс Музыки"? A. „Новогодняя" · B. „Зима в сердце" · C. „Опять метель"» — key B («Inverno nel cuore»).
- **Problem (a) — not answerable from the article.** The P5 article lists the three songs («Новогодняя», «Зима в сердце», «Опять метель») with no ranking, so a reader following the instruction «read the article and answer» cannot derive #1 from it.
- **Problem (b) — wrong as a current-chart claim.** InterMedia's week-49 chart (30 Nov 2026, 19:30) has Yandex Music Top-20 #1 = «Династия» (Villian, madk1d); «Зима в сердце» is not in that Top-20.
- **Problem (c) — only historical support found.** UpSound states «Зима в сердце» «взлетел на № 1 топ-чарта Яндекс Музыки» at some earlier, undated point — a historical #1, not a dated current fact.
- **Fix direction (for the builder, not this round):** either rewrite ex 69 to something answerable from P5, or add the #1 fact to the article with a dated source and reword the question to match. No other exercise key is affected.

## 150-exercise audit — PASS

- Numbers 1–150 continuous, in order, no duplicates; all 150 keys consistent between exercise lines and the Answers appendix (ex 150 is the open essay pointing to the model text — fine).
- Model essay = 89 words (range 80–100). Chart percentages sum to 100 (32+28+22+18).
- TO-FILL markers = 8 (see TO-FILL section below).
- P8 answers cross-checked against the SVG text layer: all 150 present, keys match text.md.

## Dates / weekdays — PASS (verified with `date -d`, Europe/Moscow)

28.11 Sat, 29.11 Sun, 30.11 Mon, 04.12 Fri, 05.12 Sat, 06.12 Sun, 07.12 Mon, 10.12 Thu, 12.12 Sat, 13.12 Sun, 10.01.2027 Sun, 19.11 Thu, 24.11 Tue, 26.11 Thu — all match the text's claims (10 Dec = Thursday, 12 Dec = Saturday working day, 4 Dec = Friday, 6 Dec = Sunday).

## SVG-level checks — PASS

- **P7 golden quotes:** all 8 quotes appear exactly 2× (source page + P7) with Italian note + `(Страница N)` tag. Verified by joining word-by-word `<text>` elements (naive substring search fails because the SVG splits words and guillemets; the two quotes containing « » only match after joining). `gates.py`'s P7-quotes line reports `0 quotes; []` — vacuous (its regex doesn't match the quotes-tuple format; pre-existing defect, same in pt/nl logs). Quotes were verified manually instead.
- **content7.py:94 disc:** in Italian on P7 («Non sono arrivate lettere vere… La promessa passa al VOL.8.») — in place.
- **P1 gloss:** `Dall'inglese derby — squadre di una città.` is a single text element at y=1844.3; the old long version is absent. Crop-zoom of the card at that position confirms it renders on one line with the rule clear below it — no line through the text.
- Footer `Lucerna SETTIMANALE RUSSO VOL.7 TESTI IN RUSSO SPIEGAZIONI IN ITALIANO` on 8/8 pages; `Pagina N di 8` on all pages.
- CJK chars in P1 SVG are only the moth `<title>Lucerna 三色蛾</title>` metadata + U+3000 spaces — no visible CJK.
- No `2026-w50` / `ru-it` / `W50` / `SOP` / `proofread` strings in any SVG.
- TO-FILL per page: P1 3, P4 4, P6 1, total 8.

## Italian layer — PASS (no spelling errors found)

- All Italian strings extracted from the 8 SVGs (722/710/627/757/592/653/627/1285 text elements) and from text.md parentheses, and read through. No Italian spelling/accent errors found.
- Note: `tr_it.json` (referenced in WEEKLY-KIT.md) is not present as a file in the repo; the Italian layer was therefore verified from the rendered SVGs + text.md instead of from the map file. The 153-key count from the build log could not be re-checked against a file this round.
- Weak-but-not-wrong glosses (observations, not defects): ex 17/answer 17 «коньки — stivali con lama» («pattini» is the standard word — and the edition itself uses «pattini» in answer 128, «pattini a noleggio»); «чудо — qualcosa di difficile da spiegare»; «напрокат — per un po'».

## Mechanical gates — all independently re-run, PASS

Logged in `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ru-it-proof1/proof1-gates.log` (script `run_gates.sh` there).

1. `.text.md` re-export byte-identical (SHA matches delivered).
2. `freeze.py baseline` 8/8 SVGs byte-identical.
3. `freeze.py diff` + adjudicator rc=0.
4. `p8.py compare` CLEAN, 150/150, missing=[] extra=[] keydiff=[].
5. `occlusion_audit.py` selftest OK, **0 flags**.
6. `boxtitle_check.py` 0 DEFECT, 1 OBSERVE — P1 [BODY] over +16.7px right, text `2026 `, inherited from core (same +16.7px).
7. Text layer print=web=57,958 B, plain and layout identical, TO-FILL 8.
8. P8 min font 9.75pt (999 spans), max text y 1971.4pt on all 8 pages.
9. `pdf_edge_scan.py` 8 pages, 0 TOUCH, 0 NEAR (min distances ≥44.6pt).
10. `spill_sweep.py` 0 SPILL, 197 OBSERVE (35 boxes).
11. `gates.py` 17/17 PASS (P7-quotes line vacuous — see SVG section).
12. `verify_map.py` rc=0 per build log (map file itself absent from repo — see Italian layer note).
- Caveat: the background `run_gates.sh` died silently during §9 (edge scan) with no error output; §§9–12 were re-run manually in the foreground and passed.

## Card visual QA — all 8 cards viewed, clean

`cards/p1-pervaya.png` … `p8-test.png`: no overflow/overlap/blank page. P1 gloss one line with the rule clear of it (crop-zoom confirmed). P7 quotes/clinic (4 items)/Pushkin image/reader letter + Italian disclosure/preview box all present. P8 answers 1–150 + Morozko image present. P3 has a large mid-page white band (feature ends, exercises start lower) — inherited core layout, not an error.

## Fact verification (fresh sources, 2026-12-05) — PASS except F-1 and the notes below

| Claim in edition | Verification | Source |
|---|---|---|
| RPL 16th tour (28–30 Nov), all 7 played results: CSKA–Zenit 1:4 (Glushenkov double 40'/81'), Rubin–Akron 3:0, Baltika–Akhmat 1:0, Orenburg–Rodina 1:2, Rostov–Krasnodar 1:1, Krylia–Dynamo 0:0, Lokomotiv–Dynamo Mkh 2:1 (first home win of the season) | ✓ all match | Sport-Express, sports.ru, fclm.ru, the-sports.org |
| Table after 16 tours: Zenit 34 (11-1-4, 37–19), Dynamo 33, Krasnodar 28 | ✓ match | sports.ru / Sport-Express |
| Fakel–Spartak played 30 Nov, 0:0 | ✓ confirmed | Vedomosti, Sport-Express, Forbes, the-sports.org |
| «Спартак» — third, 30 pts after 15 games | True pre-match; live table now shows 31 pts after 16 games. Covered by TO-FILL 1, but the Dec-07 fill must also update the three dependent spots (P1 para, P4 para, P4 table row «30 очков (15 игр)» → 31 / 16 игр). No exercise key affected. | Sport-Express table |
| 17th tour schedule (4–6 Dec), all 8 fixtures + kickoff times; derby Spartak–Dynamo Sun 6 Dec 17:00, Lukoil Arena | ✓ match | sports.ru / Sport-Express / Forbes. Note: Dec-04 match already played (Dynamo Mkh–Krylia 1:2) — for the Dec-07 fill. |
| Trusova: GP Final Chongqing 10–13 Dec, only Russian, 26 pts, two silvers (China + USA/Skate America); rivals Shimada/Nakai/Chiba (Japan), Petrykina (Estonia), Gubanova (Georgia); men's final has no Russians (Dikidzhi 2nd reserve) | ✓ match | TASS, Metaratings, Sport-Express. One Sport-Express piece says 10–12 Dec; edition's «10–13» matches TASS/Metaratings wording — not a defect. |
| KHL: Spartak–CSKA 1:5, 26 Nov, Megasport; schedule Nov 30 CSKA–Shanghai Dragons, Dec 2 CSKA–Severstal + Avangard–Spartak, Dec 3 Metallurg–SKA, Dec 5 Avtomobilist–SKA | ✓ match | KHL / Sport-Express |
| «Ёлки 13»: premiere 10 Dec (moved from 17 Dec — edition explains the shift), 5 novellas, Kryzhovnikov showrunner (co-directors Dolmatovskaya/Korobeynikov/Fedotov), cast Burunov/Lyapina/Kalyuzhny, first part 2010 (16 years) | ✓ match | Kinopoisk / Rossiyskaya Gazeta / TASS |
| «Щелкунчик» (Navka): from 10 Dec, one month to 10 Jan 2027, Navka Arena, Valieva as Rat Queen (two casts with Sotnikova) | ✓ match | sports.ru (Navka quote) |
| «Щелкунчик» cast: Tarasova/Morozov, Stepanova/Bukin, Kondratyuk | Partly confirmed: Stepanova/Bukin + Kondratyuk confirmed in Navka's New Year shows (sports.ru headline); Tarasova/Morozov in this specific show **not independently confirmed** this round (they appear in Navka's «Орфей и Эвридика» per m-x.su). Observation only — no exercise key depends on it. | sports.ru, m-x.su |
| «Декабрьские вечера Рихтера»: 45th, 1–24 Dec, Pushkin Museum, Pompadour/rococo theme, Rameau/Couperin/Mozart/Debussy, Dec-12 evening «Театр маркизы де Помпадур» | ✓ match | Pushkin Museum / TASS |
| GTA VI: released 19 Nov 2026, PS5/Xbox Series X\|S only, no PC version announced | ✓ match | Rockstar / TASS / sports.ru |
| GTA VI soundtrack «на вершине чартов Billboard» | ✓ — «GTA VI: The Album» debuted #1 on Billboard 200 (165,000 units, week ending 26 Nov), first video-game soundtrack ever to top it | NPR (4 Dec 2026), Billboard via Mixmag/Shazoo |
| GTA VI «в топе поисковых запросов „Яндекса"» | Not independently confirmed this round. Observation only. | — |
| GigaChat 4: presented 26 Nov at AI Journey, multi-step tasks/tools | ✓ match | Sber / TASS |
| Yandex Pin: shown 24 Nov, 19,990 ₽, records conversations, meeting summaries; Alice «Действуй!» agent, beta gradual rollout | ✓ match | Yandex / TASS / Habr |
| Rinks: Gorky Park opens 4 Dec, 95th season, >18,000 m²; GUM rink 29 Nov–28 Feb, 9:00–23:30, free weekday morning sessions; Moskino cinema rink 5 Dec; VDNKh >20,000 m² from 24 Nov; Kolomenskoye 1.7 km longest; first 17 artificial park rinks; 35 park rinks total | ✓ all match | mos.ru, Park Gorky, GUM, Moskino |
| «Московские сезоны»: 35 venues 12 Dec–11 Jan, Revolution Square fair + ice slide, Tverskaya 8 m tree | ✓ match | mos.ru |
| St Petersburg fairs: 12 Dec 2026–10 Jan 2027, Manezhnaya/Dvortsovaya/Moskovskaya | ✓ match (multiple sources; one Tripster line saying 13 Dec is self-contradictory within that guide — treated as its error) | Tripster / SPb gov |
| «Город неравнодушных»: 5–6 Dec, Bolotnaya, Snow Factory pavilion | ✓ match | mos.ru |
| «Добрая ёлка»: from 1 Dec to 28 Feb, children 3–17, 5th season | ✓ match | dszn.ru (official) |
| «Домики добра»: centre from 1 Dec, districts from 11 Dec, to 28 Feb | ✓ match | russpass, mos.ru |
| 32 «Домика добра» (count) | **Not independently confirmed** this round (mos.ru Dec 2024 said «more than 30 sites»; SEAD district has 4). Not contradicted. Observation only — no exercise asks the count. | mos.ru, foreignaffairs.co.nz |
| «Зима в Простоквашино» + «Три богатыря и гуси-лебеди»: 17 Dec | ✓ match | Kinopoisk / TASS |
| Russian Figure Skating Championships 17–20 Dec, Chelyabinsk | ✓ match | FFKKR / Sport-Express |

## Minor observations (not defects; record, don't block)

- P1 «В ЭТОМ НОМЕРЕ»: «Стр. 8 Тест и все ответы все» — trailing «все» is the level label (P8 = all levels). **Confirmed inherited from core:** ru-en `content12.py:93` has `("Стр. 8", "Тест и все ответы", "все")`. Not a defect.
- Italian glosses weak but not wrong: ex 17 «коньки — stivali con lama» (standard word is «pattini»; the edition itself uses «pattini» in answer 128), «чудо — qualcosa di difficile da spiegare», «напрокат — per un po'».
- «Домики добра» count 32, GTA VI Yandex top searches, and Tarasova/Morozov in the «Щелкунчик» cast: not independently confirmed this round (see table) — observations, not findings.
- `gates.py` P7-quotes check is vacuous in all ru fan-out editions (regex doesn't match quotes-tuple format); quotes must be checked manually — done this round, all 8 verified 2×.

## TO-FILL — 8 items, verbatim placeholders (fill on 2026-12-07, never invent)

1. Fakel–Spartak 30.11 score — now known **0:0**; the fill must also update Spartak's points at three spots (P1 para, P4 para, P4 table row «30 очков (15 игр)» → 31 / 16 игр).
2. 17th-tour results + table after 17 tours. (Note: Dynamo Mkh–Krylia already played 4 Dec, 1:2.)
3. GP Final results → VOL.8.
4. «Ёлки 13» + «Щелкунчик» 10.12 box office/reviews → VOL.8.
5. «Московские сезоны» 35 venues from 12.12 — recheck date on mos.ru on production day (conflicting secondary sources; wording kept).
6. KHL table recheck in full.
7. Moscow weather 7–13.12.
8. «Город неравнодушных» outcome 5–6.12 — confirm 7.12.
9. (Core proofread round 1, M4) When item 2 is filled, four future-tense spots must switch to past — P1 subtitle, ex 4, ex 55, ex 64 (keys unchanged except ex 64 «начнётся» → «начался»).

## Next steps

1. Fix F-1 (ex 69): rewrite the question or add the dated #1 fact to the P5 article.
2. Full re-render of all three artifacts.
3. Fresh full proofread round (round 2) over the re-rendered artifacts — zero findings required for finalization.
4. TO-FILL items 1–8 filled on 2026-12-07 (item 9 tense switches with item 2).
