# Independent Proofread — Round 1 — 2026-w51-de-es

- **Edition:** 2026-w51-de-es (German target text, Spanish reader explanations)
- **Week / Volume:** 2026-w51, VOL.8
- **Proofreader:** independent round-1 proofreader (fresh agent; not the builder)
- **Date:** 2026-12-07
- **Scope:** SOP §8 — full round on the RENDERED product (cards, print PDF, web PDF, text export), not just sources
- **Builder's self-proofread:** `proofread-round1.md` in the edition dir claims FINAL, 0 issues after 2 fixes. Read, but every item below was verified independently with fresh eyes. Per SOP §8, the edition is FINAL only after this independent round.
- **Scratch dir:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-de-es-dec07/` (build copy, logs, crops, freeze/p8/occlusion outputs)
- **Core compared against:** `/home/hatch/workspace/weekly-git/production/2026-w51/core-de/` (FINAL after independent round 5)

## 1. Products measured (SHAs computed myself, not trusted)

| Product | Size | SHA-256 | Matches claim |
|---|---|---|---|
| Print `Die-Lucerna-VOL8-de-es.pdf` | 7,434,447 B | `8199fbfe7045cc0a4795d78ff160ff79908884f3aaf7d0be98d37670c380f506` | yes |
| Web `Die-Lucerna-VOL8-de-es.web.pdf` | 1,199,356 B | `d4f7f151e007763e61bc9a4c528316dbf2c008001480a95741febd70caa110ea` | yes |
| Text `2026-w51-de-es.text.md` | 49,901 B | `9b9b64483fd3ea424478056010001b8413324c039eee015d2a17d8c5c810f211` | yes |
| `ABSTRACT.txt` | 327 B | `93f05b9f51ece0f3688def24203af85e1270837436421b1dc423833b8ccc2d1c` | yes |

- `ABSTRACT.txt` is a single line, in Spanish, with 0 ASCII double quotes. Text: "Die Lucerna · Semanario alemán VOL.8: cuarto Adviento y final de balonmano el domingo 20 de diciembre, reforma de los cuidados y Sajonia-Anhalt, caída del bitcóin y Spotify Wrapped, Mundial de dardos y Dschungelcamp; textos en alemán, explicaciones en español, niveles A2–B2, 150 ejercicios con los temas de la semana." Practice framing, no internal labels.
- SVG hashes in the edition dir match WEEKLY-KIT.md §5 first-8-hex exactly: P1 `f6f6dcd3`, P2 `89e7291b`, P3 `504bb2f5`, P4 `8f1e1aee`, P5 `3d0eaea7`, P6 `84f3b08e`, P7 `a559bdaf`, P8 `842c74dc`.

## 2. Gates re-run by me (scratch copy only; `run.py` never run in the edition dir)

All in `scratch-proof-de-es-dec07/` (log names as saved there):

- **`run.py`** (scratch build copy, venv python): rc=0. TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE. Re-rendered SVG hashes identical to shipped (all 8 match). Note: `verify.py`'s BUILD line uses the `~/workspace/...` form, so the scratch copy needed that exact string repointed to the scratch build path.
- **`verify.py`** (scratch copy): rc=0. TOTAL 150, numbering continuous, SVGs byte-identical after run, style audit clean, P7 verbatim 2× each, no forbidden terms, Spanish footer + `Página N de 8` on all 8 pages, MUSTER label + 100 words (both counts), P8 floor 9.75pt, registry freeze OK 150/150. No `checks.py` ships with the W51 de core (only W45-era files exist elsewhere); the gate set is `verify.py` + shared tools, as tasked. I do not claim a `checks.py` pass.
- **`freeze.py` baseline** (`--build <core> --core-svg <core>/svg --out <scratch>`): rc=0, 8/8 SVGs byte-identical; core integrity unchanged. (A first attempt with the wrong flags `--core/--edition` failed rc=2 — usage error, not a gate failure.)
- **`freeze.py` diff** (`--core-svg <core>/svg --edition-svg <edition>/svg`): rc=0; added CJK = 6, all U+3000; added Latin = 256. Adjudicated myself from `freeze-diff-proof.json`: every removed string is German furniture/explanation (glosses, instructions, page lines, P7 lesson explanations, LESERBRIEFE disclosure fragments); every added string is the Spanish equivalent. No article text, keys, or notes removed. (A first diff attempt with wrong flags printed 0/0 — invalid invocation, discarded.)
- **`p8.py` extract** (`--p8 <edition>/svg/p8-uebungen.svg --total 150`): 150/150 noted. **`p8.py` compare** (`--core-p8 ... --edition-p8 ... --total 150`): CLEAN, missing=[], extra_count=0, uncertain=[], keydiff=[]. (Without `--total 150` the tool exits rc=2 — a tool quirk, not a gate failure.)
- **`occlusion_audit.py`**: rc=0, selftest OK (all 6 planted classes fired, clean controls silent), **0 flags; core 0 flags; NEW vs core 0**. Note: my first two runs passed `--selftest`, which means "run ONLY the synthetic selftest" and returns before auditing — those runs proved nothing about the edition and were discarded. The correct re-run without `--selftest` (with `--core <core>/svg` and `--json`) is the one reported here.
- **`pdftotext` print vs web:** byte-identical, 46,936 bytes each; `-layout` mode identical, 104,488 bytes each.

## 3. Item 1 — P2 RECHNEN rule fix: VERIFIED at 2×

- `content12.py:227`: `dy = max(sy3 + sh + 26, 1545)`. In the SVG: `Jahr.` baseline y=1518.1; rule `<line ... y1="1533" ...>` — 14.9 below the baseline, ~8 clear of the ink bottom (~1525).
- 2× crop (`crop-p2-fix-2x.png` in scratch dir) shows the rule clearly below `Jahr.` with clean space. Fix confirmed on the rendered card, not just in source. This was the same defect class as the sibling de-en edition; the fix here is real.

## 4. Item 2 — P8 last baseline: VERIFIED by my own measurement

- Max text y = 2559.1 (`— SEITE 6 —` separator); last keys-text baseline 2551.96; footer rule y2=2596 (36.9 clearance). Inside the 2560 guide; identical to core and de-en.
- The builder's "flow end 2327" is the flow cursor, NOT the acceptance measure — I did not use it. The acceptance measure is the last baseline, measured here from the SVG.
- 2× crops of both keys halves (`crop-p8-keys-left-2x.png`, `crop-p8-keys-right-2x.png`) viewed: legible throughout. Spot checks 71 Wrapped, 69 B (18. Dezember), 116 B (schaut 3. Person), 125 B (18. Dezember), 127 B (29:23), 150 offene Aufgabe — all match the registry.

## 5. Item 4 — Weekday re-check (`date -d`, Europe/Berlin, run 2026-12-07)

All confirmed: 20 Dec Sun, 18 Dec Fri, 2 Dec Wed, 8 Dec Tue, 21 Dec Mon, 11 Dec Fri, 19 Dec Sat, 15 Dec Tue, 24 Dec Thu, 17 Dec Thu, 13 Dec Sun, 5 Dec Sat, 9 Dec Wed, 16 Dec Wed, 1 Dec Tue, 4 Dec Fri, 6 Dec Sun, 7 Dec Mon.

- **Ex. 116 stays "Am Freitag"** — correct; Schindler–Vandenbogaerde is Fri 18 Dec (verified fresh via Paddy Power schedule + ran.de/freenet, §7). No "Am Dienstag (116)" anywhere.
- **"Am Dienstag" count nuance:** 5 occurrences in `text.md` (lines 43 P1 Sachsen-Anhalt, 449 P4 handball, 451 P4 Champions League, 749 P6 Sachsen-Anhalt, 1197 P8 MUSTER), all "dem 8. Dezember" = Tuesday, all correct. The builder wrote "four" — in the SVG only 4 match because the P1 occurrence is split across two text nodes ("Am Dienstag, dem 8." + "Dezember, wählt..."). Not a defect; a counting nuance, recorded here.
- "bis Dienstag, dem 15. Dezember" (P1/P6) and "am Dienstag, dem 15. Dezember" (P3 ×2) are also correct (15 Dec = Tuesday).
- Grep count 0 for TO-FILL/TODO in `text.md` and all 8 SVGs.

## 6. Item 5 — Core round-2/3/4 fixes intact (verified in print/SVG/text)

- **20.30/18.30 Uhr MD14 times on P1** — present; fresh-verified: Bayern–Bremen Fri 18 Dec 20:30, Leipzig–Dortmund Sat 19 Dec 18:30 (ziggo.nl / sportwettenfuchs / calovo / maineventtimes, all "20:30 local" / "18:30 local").
- **Ex. 98 key `Kurzzeitpflege`** — present; bank "Entlastungsbetrag · Kurzzeitpflege · Übergangszeit · Nachhaltigkeitsfaktor" present (P6).
- **"Verhinderungspflege" wording nuance:** it DOES appear in print, but only legitimately — article text "gemeinsame Jahresbetrag für Verhinderungs- und Kurzzeitpflege" (P1 brief, P6 article, DIE ZAHLEN box) and ex. 88 stem. The builder's shorthand "zero Verhinderungspflege in print" is imprecise wording, not a defect — the round-3 fix (ex. 98 key/bank) is intact.
- **Zero "Passiv-ähnlich"**; "Passiv" appears only as legitimate B2 lesson content.
- **TO-FILL ×6 verbatim from core** (handball final + semi results, MD14 results, Darts-WM R1 results, Bundesrat Pflege decision result, Sachsen-Anhalt vote result, real reader letters) — none printed as TO-FILL; P7 LESERBRIEFE carries the editor's example + Spanish disclosure (no real letters by press time; they appear in VOL.9).
- **Ex. 71 key `Wrapped` unchanged** (stem "Am 2. Dezember erschien das Spotify ___", key "Wrapped (Jahresrückblick)").

## 7. Item 6 — Fresh fact-check against 2026-12-07 sources (done fresh; not relying on builder/core proofreaders)

All matched the edition; no discrepancies found.

- **Bundesliga MD12** (DFB Datencenter / bundesliga.com / Planete Football): all 9 results exactly as printed; 27 goals; table Dortmund 27, Bayern 26, Leverkusen 25, Freiburg 24, Leipzig 22.
- **MD13 times** (ex. 57/58 keys): Hamburg–Schalke Fri 11 Dec 20:30 MEZ; Dortmund–Augsburg Sat 12 Dec 15:30 MEZ; Hoffenheim–Bayern Sun 13 Dec 17:30 MEZ. Ex. 57 "später (18.30 > 15.30)" ✓ (Leipzig–Dortmund 19 Dec 18:30 vs Dortmund–Augsburg 15:30). Ex. 58 "früher (Hamburg–Schalke vor Topspiel)" ✓ (Fri 11 Dec before Sun 13 Dec).
- **Handball-EM women:** Germany 29:23 Sweden (Fri 4 Dec), 33:13 Serbia (Sun 6 Dec); Slovakia Tue 8 Dec 18:00; main round Katowice from Fri 11 Dec (11/13/15/16 Dec); semis Fri 18 Dec, final Sun 20 Dec 18:00 Katowice (handball-world.news, 1und1, news-7.de, tipico.de).
- **DFB-Pokal R16, 1–2 Dec:** all 8 results exactly as printed (Stuttgart–Dresden 2:1, Kiel–Köln 5:2, Bayern–Hertha 6:1, Gladbach–Darmstadt 1:2, Leverkusen–Leipzig 4:5 n.V., Kaiserslautern–Freiburg 1:2, Frankfurt–Dortmund 5:2 with Ebnoutalib hat-trick, Bochum–Augsburg 1:2); QF Feb 2027.
- **Spotify Wrapped 2026:** released Wed 2 Dec 2026; global top artist Bad Bunny (5th time), top song Djo "End of Beginning"; Germany top artist Linkin Park, top song "Mr. Brightside" (The Killers); counted 1 Jan–15 Nov; new features Audio Twin, Sound Status, Listening Receipts, Intro Track.
- **Bitcoin:** ~58,900 (Wed 2 Dec; close 58,868) → low ~40,800 (Sat 5 Dec; 40,864, lowest since Jan 2024) → ~48,500 (Mon 7 Dec; 48,568); −31% 2 Dec close to Sat low; trigger NSA/CISA/ONCD joint statement 2 Dec calling for faster post-quantum migration + unconfirmed decryption-breakthrough rumour. Edition's "3,5 bis 4,3 Milliarden Dollar Zwangsverkäufe in 24 Stunden" not contradicted (Medium reports $6.4bn futures liquidations over 48h — consistent with ~3.5–4.3bn in the worst 24h).
- **Darts-WM 2027:** 11 Dec–3 Jan, Alexandra Palace, 128 players, 9 Germans (record); Schindler (12) vs Vandenbogaerde Fri 18 Dec 13:30; Pietreczko vs Klose Sat 19 Dec 20:00; Littler defending champion; Schindler first German major winner (Players Championship Finals).
- **Sachsen-Anhalt:** vote Tue 8 Dec; Siegmund (36); AfD 39/83, 3 short of majority 42; Grimm-Benne (SPD, backed by SPD+Grüne) and von Angern (Linke) rivals; BSW 5 abstains; second round within 7 days, by Tue 15 Dec.
- **Pflege (PNOG):** Bundestag 11 Dec (2nd/3rd reading), Bundesrat 18 Dec, in force 1 Jan 2027; Entlastungsbetrag 131 € stays → up to 393 €/quarter; Pflegegrad 1 protection to 30 Jun 2028.
- **Champions League MD6:** Tue 8 Dec Bayern–Slavia, Man Utd–Leipzig 21:00; Wed 9 Dec Dortmund–Inter, Stuttgart–Lille 21:00; standings after MD5 Dortmund 10, Bayern 8, Stuttgart 7, Leipzig 6.
- **Dschungelcamp 2027:** 20th season, Jan 2027, first time 18 episodes (longest ever, per Ad Alliance), RTL confirmed no candidates; Bild names Michelle, Thomas Helmer, Jochen Horst as unconfirmed rumours — edition's "soll" framing is correct.
- **Glühwein:** national average ~4.60 €/0.2 l (Coupons.de Glühweinindex); Munich/Berlin up to 7.50 €; Linke (Luigi Pantisano) demands 3-€-Deckel for Glühwein/Punsch/Bratwurst. Markets: Nürnberg + Dresden until 24 Dec 14:00, Köln until 23 Dec.
- **Advent / Wintersonnenwende:** Advent Sundays 29 Nov, 6, 13, 20 Dec; Advent 2026 = 26 days; Wintersonnenwende Mon 21 Dec 21:50 MEZ; Heiligabend Thu 24 Dec.
- **Biathlon Hochfilzen (4–6 Dec):** Sprint men Hedegart 1st, Nawrath 2nd, Perrot 3rd; Sprint women Vittozzi 1st; Pursuit women Simon 1st, Knotten 2nd, Hettich-Walz 3rd (first German women's podium of the season); Pursuit men Perrot 1st, Laegreid 2nd, Wright 3rd, Horn 9th, Nawrath 13th; relays France (women), Norway (men). Edition prints only Nawrath 2nd sprint, Hettich-Walz 3rd pursuit, relays France/Norway — all correct.
- **Rente mit 63 compromise** (cash-online.de, vorunruhestand.de, klamm.de/dpa): stays, cut from 2 years early to 1 year early, phased to 2047; ASK formula (retirement-age coupling) from 2032; cabinet decision before Christmas; Spritpreisdeckel from 4 Jan 2027 (germanpolicy.com). Edition line 751 states exactly this.
- **Cinema:** Avengers: Doomsday 16 Dec 2026, Dune: Part Three 17 Dec 2026, previews Tue 15 Dec (kinopolis.de, kino-bous.de, stats-data.com).
- **Flixtrain / timetable:** Flixtrain bookable via DB channels from 7 Dec (trips from 13 Dec); Hamburg–München 5h20, stops Hannover + Nürnberg only (ariva.de, poppress.de, i-journey.com).
- **Christmas holidays:** first 5 Länder from Mon 21 Dec (Hamburg, Mecklenburg-Vorpommern, Saarland, Sachsen-Anhalt, Schleswig-Holstein); 10 Länder 23 Dec; Bayern 24 Dec (ergo-reiseversicherung.de, netz-trends.de, KMK).
- **Not separately fresh-searched** (core-KIT-sourced, covered by core rounds 1–5; low risk, no issue): Nordmanntanne 25–33 €/m, Blaufichte 17–22 €, ~16 million trees, candles +30–50%, digital driving licence in free i-Kfz-App mid-Dec, food prices Nov +0.8% YoY, 3,539 € joint Jahresbetrag.

## 8. Item 7 — D2/junction check: PASS, measured myself

- **Footer U+3000 separators, all 8 pages:** parsed the SVG footer text nodes (y=2624) on every page. All 3 separators on every page advance exactly **17.0 units** (183.6→200.6, 448.1→465.1, 649.9→666.9) — a full em-width blank glyph, uniform across all 8 pages. U+3000 has no ink by definition; PIL `getlength('\u3000')` in Newsreader-Regular at 17px = 17.0.
- **Clear ink-to-ink gap, P1 footer, measured with PIL + Newsreader-Regular.ttf at 17px:** "Die Lucerna" ink ends at x=184.0 (88.0 + 96.00 ink width); "SEMANARIO ALEMÁN VOL.8" ink starts at x=200.6 (left bearing 0.00) → **clear gap 16.6 units**. The builder claimed 12.75pt; my measurement is larger (more clearance, different method) — the substance of the claim (wide clear gap, no touching) is confirmed.
- **German/Spanish junctions elsewhere:** occlusion audit TEXTX check (true ink boxes, cross-node) returned 0 flags across all pages; footer gaps visibly clear on all 8 cards viewed. No 0-gap/touching junction anywhere. No defect.

## 9. Item 8 — All 8 cards viewed (visual checks)

- **P1:** masthead, subtitle, tagline, headline, gloss, BLITZQUIZ 7–10, word of the week, footer `Página 1 de 8`, 20.30/18.30 times — clean.
- **P2:** feature, gloss box, col-3 boxes, UND SIE? in Spanish, RECHNEN WIR MAL, ex. 11–28 — clean; fix region verified at 2× (§3). DIE ADVENTSZEIT dates box present (no temperatures anywhere on the page — see §10).
- **P3:** article, gloss box, FESTWÖRTER, 1930 market image + caption, ex. 29–46 — clean.
- **P4:** article, results table (12. Spieltag & DFB-Pokal, all rows legible), "Alle Zeiten in MEZ" — clean. The remaining 17.30 in the table is the correct MD13 time (So 13.12. Hoffenheim–Bayern).
- **P5:** article, Bitcoin chart (58.9/40.8/48.5), gloss box, JUGENDWÖRTER, ex. 65–82, ex. 71 stem — clean.
- **P6:** article, comparison box, bar chart, DIE ZAHLEN, DIE DEBATTE, ex. 83–100, ex. 98 bank carries Kurzzeitpflege — clean.
- **P7:** three lessons (A2/B1/B2), WERKZEUGKASTEN with Spanish glosses, LESERBRIEFE (editor's example + disclosure in Spanish), NOCH EIN WORT, SÄTZE DER WOCHE, FEHLERKLINIK, VOL.9 teaser — clean.
- **P8:** battery A–H (113–150), MUSTER `Texto modelo (100 palabras)`, ANTWORTEN header, keys at 2× both halves — clean, legible.

## 10. Item 9 — Confirmations

- **TO-FILL ×6 verbatim from core:** confirmed (§6).
- **Ex. 71 key `Wrapped` unchanged:** confirmed (§6).
- **P2 weather box:** N/A — no weather box exists in this edition. Grep for "Wetter"/"wetter" in `text.md` and the core content files returns nothing; P2 has the DIE ADVENTSZEIT dates box. No temperatures invented.
- **F-MAIL / P7 LESERBRIEFE:** editor's example + disclosure carried over in Spanish (§6).
- **Spanish footer + `Página N de 8` on all 8 pages:** confirmed by verify.py and visually on every card.
- **MUSTER label + 100 words:** confirmed by verify.py (both counts).
- **No CJK except U+3000 separators:** verify.py "pages with real CJK chars: {}"; `text.md` contains zero CJK chars (checked in Python) and 67 U+3000; freeze diff added CJK = 6, all U+3000.
- **ABSTRACT.txt Spanish practice framing:** confirmed (§1).

## 11. Full text read (SOP §8) — `2026-w51-de-es.text.md` lines 1–1501

Read in full. All 150 exercises read with keys; all keys spot-checked against stems and consistent (matching sets 25–28, 52–55, 141–144 all correct; comparatives 56–59 correct; verb forms 101–120, 145–149 correct; MUSTER exactly 100 words per verify.py). No German spelling/grammar errors, no truncated sentences, no Spanish explanation errors found.

### Examined and accepted — NOT issues

- **P1/P7 sentence "Deutschland ist nach zwei Siegen in der Hauptrunde"** — core round-4 O1 adjudication: valid correct parse ("ist in der Hauptrunde nach zwei Siegen"); facts stated unambiguously on P4 ("gewann beide Vorrundenspiele in Bratislava… Die Hauptrunde beginnt am Freitag, dem 11. Dezember"). I re-examined it fresh and agree with O1 — ambiguous but with an available correct reading; not flagged.
- **P8 ex. 131 "Was schaut die Familie am Samstag?" key B (Darts-WM)** — passage says Pietreczko–Klose plays Saturday; answerable by elimination; not flagged.
- **P3 exercise-B word bank split across columns** — inherited core cosmetic N1, all 5 words present, no overlap; recorded, not repaired, per core KIT.
- **P7 clinic items all correct:** "fünf Euros" wrong / "fünf Euro" right; "weil es brennen vier Kerzen" wrong / "weil vier Kerzen brennen" right; verb-second-position and sinken/steigen items correct.
- **Builder wording nuances (not defects):** "four Am Dienstag" is five in text (SVG-split node, §5); "zero Verhinderungspflege in print" is shorthand for the ex. 98 fix (§6); "12.75pt clear gap" vs my measured 16.6 units (§8). None changes any product fact.

## 12. Issues

None. 0 issues found.

**Verdict: FINAL — 0 issues.**
