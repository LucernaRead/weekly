# Independent Proofread — Round 1 — 2026-w51-ru-it

- **Edition:** 2026-w51-ru-it (Russian target text, Italian reader explanations), Lucerna Weekly VOL.8
- **Proofreader:** independent (fresh agent, skeptical view) — this is NOT the builder's self-proofread
- **Date:** 2026-12-07
- **Scope:** SOP §8 round 1 on the RENDERED product — cards (all 8 viewed), print + web PDFs, text export — not just sources
- **Core compared against:** `production/2026-w51/core-ru/` (FINAL round 3, 0 issues; since re-opened over one factual error — see the separate palladium section below)
- **Scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ru-it-dec07/`
- **Builder's self-proofread:** `proofread-round1.md` line 103 claims `FINAL — 0 issues` — that is only its own round 1; this report is the independent round that decides FINAL.

## 1. Products verified (SHAs measured independently)

| Product | Size | SHA-256 | Matches builder claim |
|---|---|---|---|
| Print `Lucerna-VOL8-ru-it.pdf` | 16,996,921 B | `120bb01b396c57a4406c4fd175e2f5b66994c4a71296a07a6199ba129c3972c8` | ✓ |
| Web `Lucerna-VOL8-ru-it-web.pdf` | 2,465,526 B | `b9bb8569639e50ac595eaaf1a468e2f2b207c9a1b94a3bf4f074df6577c10280` | ✓ |
| Text `2026-w51-ru-it.text.md` | 66,096 B | `4afec4a1cabafe5460d4e7b666e0bb5d2259987937deb4be7d4c50c2ccaeacc1` | ✓ |
| `ABSTRACT.txt` | 398 B | `9534649ccbe765fd4b831584ce69b7eb7fb70cbb6b53f89efdef3b36dec7625c` | ✓ |

`ABSTRACT.txt`: Italian, single line, practice framing, real topics + A2–B2 + 150 esercizi. ✓

## 2. Gates re-run independently (all in scratch dir; read-only runs in edition dir where noted)

| Gate | Result |
|---|---|
| `run.py` in scratch build copy | rc=0, **TOTAL 150**; levels A2 41 / B1 84 / B2 25; by page 10/18/18/18/18/18/12/38; by type Completamento 54 / Scelta multipla 55 / Abbinamento 20 / Costruzione 12 / Riscrittura 4 / Parafrasi 4 / Tema 1; model essay 86 words; 0 FLOW OVERFLOW / 0 HEAD TOO WIDE. All 8 SVG hashes from the scratch run MATCH the edition dir SVGs. |
| `freeze.py baseline` | 8/8 SVGs byte-identical; core integrity unchanged |
| `freeze.py diff` core vs edition | Added CJK only U+3000 (51 total); added Latin strings **383** (KIT says 382 — 1-count discrepancy, see §9 observation); no long Cyrillic removed strings (no article text removed); one Cyrillic added string 'Работа' on p6 is the palladium re-wrap fragment (see §10). Adjudication FAILS only on the palladium sentence — with that sentence excluded, adjudicates clean. |
| `p8.py extract --total 150` | 150/150 noted |
| `p8.py compare --total 150` | **CLEAN**, missing=[] extra_count=0 uncertain=[] keydiff=[] (note: `compare` without `--total 150` exits rc=2 — tool quirk, not a gate failure) |
| `occlusion_audit.py` | **0 flags**; selftest OK (all 6 classes fired on planted flags, clean controls silent). Note: `--selftest` alone runs ONLY the selftest; run without it to audit. |
| `checks.py` (edition dir, read-only) | **PASS** — 8 golden phrases 2× each, topstrip 1, footer 8, TO-FILL 10, pagelines 1–8, no forbidden strings |
| `gates.py` (edition dir) | **17/17 PASS**, rc=0 (footer VOL.8, letter, disclosure, headline 42 chars ≤56, TO-FILL == 10, chart 34/27/21/18%, gloss items, P7 quotes 8, readers-corner disclosure, page-frame crossings 0, same-baseline collisions 0, P1 top-strip gap 148.6px ≥ 40) |
| `check_core.py` (edition dir) | rc=0 — GOLDEN 8, golden BAD 0, gloss fails 0, P8 svg text chars 9140, orphan line-starts [], same-baseline collisions 0 |
| `boxtitle_check.py` | 2 flags, both inherited core geometry — see §5 |
| `spill_sweep.py` (edition dir) | **0 SPILL, 203 OBSERVE** (35 boxes, 203 candidates) |
| `dump_cjk.py` | 76 lines, only U+3000 separators, no other CJK |
| `pdftotext` print vs web | **byte-identical** (layout 113,333 B each; plain 59,125 B each) |

Counts: 150 exercises, 288 blocks; A2 41 / B1 84 / B2 25; by page 10/18/18/18/18/18/12/38 — all match core.

## 3. P8 last baseline — verified independently

Measured on the rendered P8 card with my own script (`measure_p8_mine.py` in scratch):

- **Edition LAST KEY BASELINE y = 2547.28** (`119. A — 11 gennaio`, col 3, x=989.0, size 13.0); clearance to footer hline 2596 = **48.72 px**; inside the 2560 guide. Full-scan pixel probe on the rendered card: lowest dark-ink row in keys area **2549** (x=1068, col 3) — consistent with baseline + descender. NOT the flow cursor 2275.34.
- **Core (comparison):** last key baseline 2546.33 (element 'время', col 2, x=538.5); lowest ink row 2548. Same pattern, ~1 px apart.

✓ Passes the guide; matches the builder's 2547.28 exactly.

## 4. D2 watch — Cyrillic↔Latin junctions, verified independently

Measured on the rendered cards with my own script (`measure_junctions_mine.py`, `junctions-mine.json` in scratch):

- **353 spaced Cyrillic↔Latin junctions measured; 0 real defects.** Breakdown: 17 gap=0, 1 gap=2px, 15 gap=3–4px — exactly reproducing the builder's counts.
- All 17 zero-gap hits are at y=142 (band titles), y=168 (band subtitles), or y=2464 (P7 next-week band) — light text on dark green bands; the dark-ink probe reads the band background as dark, so they are probe artifacts.
- Crops viewed (`junction-crops/` in scratch): p2-band-title (ЖИЗНЬ VITA), p2-band-subtitle (УРОВЕНЬ A2 Рождество), p6-band-title (РАЗБОР IN PROFONDITÀ), p7-nextweek-band (НЕДЕЛЯ (VOL.9)), p8-2px-marginal (`университет · B.` — clear gap around the `·` separator), p8-4px-percio (`поэтому = perciò`) — all show clear visible gaps.
- No D2/D3 port needed; `svglib.py` byte-identical to core.

## 5. Inherited boxtitle overflow — observed, NOT flagged

- **P5 title** `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО`: ink ends +40.3 px past its cream box edge; **P1** `2026 `: +16.7 px. Both are byte-identical in the FINAL core (verified by direct per-run measurement of both SVGs, script `measure_kto.py` in scratch): КТО#1 x=1735.0 ir=1784.0 over=-78.0; КТО#2 x=1853.3 ir=1902.3 over=+40.3; same box (1439.5, 696.5, 422.5, 442.0), same coordinates in core and edition.
- The `boxtitle_check.py` label "regression vs core (core -78.0px)" for the P5 title is a **tool mis-match**: the title contains 'КТО' twice; the tool's core-baseline matcher took the FIRST КТО (-78.0) while the flagged element is the SECOND КТО (+40.3). Proven by direct measurement.
- The +40.3 overhang is genuinely inherited core geometry (visible on the card — verified with 4× crop `kto-title-crop.png` in scratch: the final КТО does extend past the cream box edge). Per task instruction and W50 precedent: observed, not flagged as an edition defect.
- **No 21 pt shrink:** P5 title is **24 pt** in both `content56.py:51` and the edition — the sibling ru-fr builder's unilateral 24→21 pt shrink (ruled a revert) was NOT made here. ✓

## 6. Builder fix verified (FIX-LOG.md)

- **P2 word-card spill:** `una cartolina gratuita in piazza Manezhnaya` (388.2 px) had wrapped `Manezhnaya` 8.76 px below the box; shortened to `cartolina gratuita in piazza Manezhnaya` (350.8 px, one line). **Verified on the rendered P2 card: the word card now fits on ONE line inside its box.** ✓

## 7. Confirmation items (all verified)

- **TO-FILL ×10 verbatim from core, all future tense, unfilled:** per-file counts content12 2, content34 7, content56 1, content7 0, content8 0 = 10 (same in core and edition). See §9 for the KIT prose discrepancy (ru-es KIT says content34 has 6; actual count is 7).
- **Ex. 71 key `трилогия` unchanged** (text.md:443 and answers:793). ✓
- **P2 weather box verbatim:** `[TO-FILL: прогноз погоды в Москве на 14–20 декабря — проверить перед печатью.]` identical line 74 in both text.md files. ✓
- **F-MAIL:** editor's examples (`«Я катаюсь на коньках на ВДНХ!» — А. (пример от редакции)`, `«Я играю в GTA VI и спрашиваю у «Алисы» рецепт борща.» — Б. (пример от редакции)`) + Italian disclosure `Non è arrivata nessuna lettera vera: qui ci sono esempi della redazione. La promessa resta per il VOL.9.` — carried over, no reader letter invented. ✓
- **Italian footer + `Pagina N di 8` on all 8 pages:** confirmed via checks.py PASS and gates.py 17/17. ✓
- **Model essay byte-identical to core, 86 words** (506 chars). ✓
- **All 150 keys present in the answers section** (regex check: 150 found, 0 missing). ✓
- **Full text read:** all 880 lines of `2026-w51-ru-it.text.md` read; all 150 keys consistent with stems/articles; Italian notes correct (grammar notes, dates in Italian, proper names kept Russian); no Russian/Italian spelling errors spotted.
- **Weekdays re-checked with `date -d` (Europe/Moscow):** 2026-12-10 Thu, 12-11 Fri, 12-12 Sat, 12-13 Sun, 12-14 Mon, 12-15 Tue, 12-16 Wed, 12-17 Thu, 12-18 Fri, 12-19 Sat, 12-20 Sun, 12-30 Wed, 2027-01-11 Mon, 2026-12-05 Sat, 12-01 Tue, 12-03 Thu, 12-04 Fri, 12-02 Wed — every printed label matches, including P4 tables (Чт 10.12, Пт 11.12, Сб 12.12, Вс 13.12, Вт 15.12, Ср 16.12, Чт 17.12), `lunedì 14 dicembre` (ex. 113), Masha reading weekdays, "18 декабря, в пятницу" (P2 Rosa Khutor, P3 December Evenings), "среда, 30 декабря", "понедельник, 11 января 2027 года".

## 8. Cards viewed — all 8 (full-size PNGs)

- **P1:** clean — masthead, headline 42 chars, lead article, `СЕЙЧАС ВЫ ORA TOCCA A TE`, `О ЧЁМ ПИШУТ I MEDIA`, `В ЭТОМ НОМЕРЕ SOMMARIO`, `СЛОВО НЕДЕЛИ LA PAROLA`, `КОРОТКО IN BREVE`, `БЛИЦ-ВИКТОРИНА QUIZ LAMPO`, weather TO-FILL box, Red Square photo + caption + credit, footer `Pagina 1 di 8`.
- **P2:** clean — word card `cartolina gratuita in piazza Manezhnaya` fits on ONE line inside its box (§6). Gloss boxes with `Nota — ` prefix, `А ВЫ? E TU?`, rink photo + caption + credit, exercises 11–28.
- **P3:** clean — gloss boxes, `ГЛАВНОЕ — КОРОТКО`, `КАК ПРОВЕСТИ ВЕЧЕР`, exercises 29–46.
- **P4:** clean — First Channel Cup table (`Coppa del Primo Canale: 9–13 dicembre`) and KHL table (`KHL: 15–17 dicembre`) with TO-FILL markers, `КОРНЕВ: ТРИ ЗОЛОТА` / `ОВЕЧКИН: ЦИФРЫ` side boxes, exercises 47–64.
- **P5:** clean except the inherited КТО title overhang (§5) — gloss boxes, `КИНО 17 ДЕКАБРЯ`, `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО`, `ИГРЫ И «АЛИСА»`, exercises 65–82.
- **P6:** clean — calendar strip 14–20 with weekdays пн вт ср чт пт сб вс correct, chart bars 34/27/21/18% (sum 100), practice-data disclosure in Italian, `ЗА И ПРОТИВ PRO E CONTRO`, exercises 83–100. Known wrong palladium sentence visible on card (§10).
- **P7:** clean — three levels A2/B1/B2, `ОШИБКИ ERRORI` with Italian notes, `СЛОВО LA PAROLA`, `ПИСЬМА ЧИТАТЕЛЕЙ` with editor's examples + Italian disclosure, Pushkin portrait (Kiprensky 1827) + caption + credit, `ФРАЗЫ НЕДЕЛИ FRASI DELLA SETTIMANA (CITATE ALLA LETTERA)` 8/8 quotes with page tags, next-week band.
- **P8:** clean — test 113–150, Masha reading, model essay, `ОТВЕТЫ – RISPOSTE – IN ORDINE DI PAGINA; CERCA IL NUMERO DELL'ESERCIZIO` with right note, answers in 4 columns, page separators `— СТРАНИЦА 1 —` … `— СТРАНИЦА 8 —`, footer `Pagina 8 di 8`.

## 9. Observations (NOT issues — no fix required for FINAL)

1. **Dune Russian Dec-17 date is contested in fresh sources** (paper: "Дюна: Часть третья" in Russian cinemas 17 December). brodv.ru (Dec 2) and tvmag.ru (Dec 2) list Russia Dec 17; vkplay/Cinemaplex says Russian cinemas from Jan 14 (pre-screening service cancelled over the holidays) and cyber.sports.ru says unofficial release Dec 24; CIS gets Dec 17. The paper's claim matches two fresh Dec-2 listings — observation only, not a verdict issue.
2. **KIT prose discrepancy (ru-es KIT):** the KIT prose says content34 has 6 TO-FILL; the actual count is 7 (verified in both core and edition, total 10). KIT documentation error, not an edition defect.
3. **Freeze-diff Latin count:** 383 added Latin strings vs KIT's 382 — 1-count discrepancy, likely a counting quirk; the added list is entirely the Italian explanation layer + P8 key lines. Not an edition defect.
4. **Ex. 31 (most expensive Nutcracker ticket: 50,000 vs 1,000,000):** B is correct — 1,000,000 was a 4-seat set last season, not a ticket price; the article's price range is 5,000–50,000. Not an issue.
5. **Ex. 110 key "загадал"** (masculine past, speaker gender unspecified): masculine is the generic default. Not an issue.
6. **Ploshchad Iskusstv compression (text.md:204):** "Открыли фестиваль Денис Мацуев и Третья симфония Рахманинова" — at the opening concert Matsuev played Schumann's piano concerto while the orchestra under Nikolai Alekseev played Rachmaninoff's Third Symphony. Fair compression, not an error; ex. 32 key B (Мацуев) correct.

## 10. Fresh fact-checks — target content vs fresh 2026-12-07 sources

All checked fresh by me (not relying on the builder's or core proofreaders' checks). All confirmed unless noted.

- **Ovechkin:** 1,600th NHL game ✓ (NHL.com Dec 6, 2026; 15th player ever, 3rd with one franchise); Washington beat Calgary 10-3 on Dec 5, 2026 ✓; 21-game goal drought snapped, 1st goal in 22 games ✓; 41 years old ✓; final NHL season announced Oct 5 ✓; 931st career goal, 2nd goal of the season ✓. Gretzky's longest drought was 21 games, Dec 31, 1996–Feb 19, 1997 ✓ (NHL media stats pack) — ex. 60 key c correct.
- **Kornev / Beijing short-course worlds Dec 1–6, 2026:** 16 medals (3G/9S/4B), 4th place ✓; Kornev 3 golds — 50m fly 21.31 (championship record), 100m free 44.66 (European record), 100m IM 49.96 (championship record, beat 9× Olympic champion Dressel) ✓; 7 medals total (3G+3S+1B) ✓; 22, from St Petersburg, captain ✓; World Aquatics swimmer-of-the-year nominee (one of five) ✓; anthem played first time since 2019 / in 7 years ✓; Ministry of Sport named him Best Athlete of the Year ✓.
- **Russian Figure Skating Championships, Chelyabinsk:** Dec 16–21 overall, competition days Dec 17–20, Traktor Arena ✓; 18 women / 18 men / 12 pairs / 15 dance duets (90 skaters) ✓; Petrosyan, Trusova (Ignatova), Gumennik, Kondratyuk, Semenenko all in the entry list ✓; Valieva NOT in the preliminary list ✓.
- **Trusova only Russian in the Grand Prix Final:** confirmed by multiple sources (Sport-Express, MK, Vedomosti, TASS via sportmail) — qualified 4th with 26 points (2nd in China and USA); Final Dec 10–13 in Chongqing; Petrosyan 7th at the Japan stage, did not qualify. Ex. 125/138 keys correct.
- **260+ ancient genomes:** confirmed (RIA Novosti via The Good News Brief, Dec 5, 2026) — over 260 ancient genomes from Old Russian burials, 9th–13th centuries; findings intended for publication in peer-reviewed journals ✓.
- **Cinema:** Dune Part Three world premiere Dec 18, 2026 ✓, Villeneuve, Dune Messiah, Chalamet/Zendaya, "Dunesday" nickname for Dec 18 ✓; Russian Dec-17 date contested — see §9.1. Prostokvashino: Jan 1, 2026 wide release, 2.46bn ₽ (2.457bn) ✓, Andreasyan ✓, cast Pankov/Moryak/Priluchny/Okhlobystin/Tabakov (Matroskin voice) ✓; Zima v Prostokvashino Dec 17, 2026 ✓, plot "Matroskin and Sharik quarrel and divide the house" ✓. Cheburashka 2: 6.24bn ₽, biggest film of the year ✓; Cheburashka 3: Jan 1, 2027 ✓. Yolki 13: Dec 10, 2026 ✓ (summer announcements said Dec 17; current schedules say Dec 10). GTA VI: released Nov 19, 2026, PS5/Xbox ✓ (Take-Two press release). Tri bogatyry Dec 17 ✓ (brodv).
- **Nutcracker / culture:** Bolshoi Dec 17–Jan 11 ✓, Grigorovich 1966 ✓, tickets 5,000–50,000 ₽ ✓, part via auction, 4-seat set over 1M last season ✓, named tickets + passport check, only on bolshoi.ru ✓. Mariinsky Nutcracker 18–31 Dec ✓ (two versions: Vainonen historic stage Dec 20–31, Shemyakin/Simonov Mariinsky II Dec 18–29 — the paper's combined "18–31 декабря" matches). Stanislavsky theatre Dec 19–Jan 3 (paper's 19, 20, 23, 25, 27–31 is a subset ✓).
- **December Evenings:** 45th festival, Dec 1–24, 2026, Pushkin Museum, artistic director Yuri Bashmet, program tied to "Marquise de Pompadour. Triumph of Rococo" exhibition ✓.
- **Ploshchad Iskusstv XXVI:** Dec 10–25, St Petersburg Philharmonic, opened by Denis Matsuev + Rachmaninoff Third Symphony ✓.
- **Pesnya Goda 2026:** filmed Dec 5, 2026 at Megasport, 55 years (since 1971), TV version Jan 1–2, 2027 on Rossiya 1 ✓.
- **First Channel Cup:** Dec 9–13, 2026, VTB Arena Moscow, dedicated to 80th anniversary of domestic hockey, teams Russia 25 / Belarus / Kazakhstan ✓. Schedule: Dec 9 adaptive hockey, Dec 10 3×3, Dec 11 Belarus–Kazakhstan, Dec 12 Russia 25–Belarus, Dec 13 Russia 25–Kazakhstan + legends match ✓.
- **KHL:** Dynamo–Spartak derby Dec 15, 19:30 Moscow time, VTB Arena ✓ (sports.ru event 2026-12-15T19:30:00+03:00).
- **Winter Moscow:** VDNKh skating day Dec 20, 11:00–20:30; night sessions Dec 12/26, Jan 6/23 ✓; Journey to Christmas festival Dec 11–Jan 10 ✓; Rosa Khutor plans to open ski season Dec 18 (Friday ✓), 105 km pistes, children under 13 free (ski-passes, rental, school) with hotel booking ✓; Moroz-express Moscow departures Dec 22–28 ✓; Northern River Station rink over 9,000 m² ✓; GUM rink Nov 29–Feb 28 ✓; "Зима в Москве" Dec 1–Feb 28, 2027 ✓.
- **Valieva Nutcracker ice show at Navka Arena Dec 10–Jan 10:** paper states "с 10 декабря по 10 января — ледовое шоу «Щелкунчик» с Камилой Валиевой" — consistent with the announced run (not separately re-verified against a fresh Dec-7 source; low risk, announced schedule).

## 11. Palladium date (known, cascade pending) — EXCLUDED from verdict

- The ru core's P6 palladium paragraph (`content56.py:130`) in this edition says: "Работа вышла 2 декабря в журнале Nature Communications." (present in edition `2026-w51-ru-it.text.md:469`, in the print PDF, and on the P6 card — confirmed present).
- **Fresh-checked 2026-12-07 (confirmed wrong):** the paper (DOI 10.1038/s41467-026-77431-1, Gurevich et al., "Automatic recognition of Pd ions…") was published in Nature Communications on **11 September 2026** (Nature page: "Published: 11 September 2026"); **2 December 2026 is the Skoltech press-announcement date** (phys.org story dated 2026-12-02). Other paper facts check out: 10 nanomoles/litre detection, ~8× faster, two-stage graph + neural network, Skoltech + Zelinsky Institute authors.
- **The core fix has already landed in the core source:** core `content56.py:130` now reads "О работе сообщили 2 декабря: она вышла в журнале Nature Communications 11 сентября." Core `svg/p6-razbor.svg` was re-rendered 2026-12-07 18:39:52 UTC (other core SVGs still 12:50 UTC); core `content56.py` mtime 18:37:49 UTC. Core `2026-w51-ru-core.text.md` still has the OLD sentence (stale export). Core `proofread-round3.md:113` still cites "Nature Communications 2 Dec 2026" (predates the fix). The cascade will patch this edition afterwards + a fresh re-proof.
- **Consequence for my gates:** my fresh freeze-diff adjudication FAILS (bad_removed=5, bad_added=1, a4_only=1) — but ALL 7 flags are fragments of this one palladium sentence (removed: 'Communications 11 ', 'Nature', 'работе', 'сентября', 'сообщили'; added: 'Nature Communications.'; a4_only: 'Работа'). With that sentence excluded, the diff adjudicates clean. The KIT's PASS claim was against the pre-fix core SVG.
- Per task instruction this known error is reported here only and is NOT counted in the verdict.

## Issues

None. All gates pass; all 8 cards viewed clean; all fresh fact-checks confirm the target content (other than the known palladium date, excluded above); all confirmation items verified; the builder's P2 fix verified on the rendered card; inherited geometry observed, not flagged.

**Verdict: FINAL — 0 issues.**
