**Verdict: FINAL — 0 issues.**

## Baselines re-measured (exact match)

- Print PDF `De-Lucerna-VOL7-nl-it.pdf`: SHA-256 `46433e6e2895b78da221ca742a33740d6742a5bd236a55c562c0765ff27e907c`, 11,375,200 B.
- Web PDF `De-Lucerna-VOL7-nl-it-web.pdf`: SHA-256 `478567d5c0c17f8f6252a85e613e26c544e455f084414feb784b6fcf7ba5d192`, 1,627,526 B.
- Text `2026-w50-nl-it.text.md`: SHA-256 `1e70cc5acc8d44191fc4a894c9fe67ef0811d60a34989d58c629a0ee247265c1`, 49,944 B, 461 lines.

## B1 resolved: 12:00–16:00 is correct; the sentence stands

Read in full from primary sources, 7 Dec 2026:

- **Middelburg announcement, wijzijndestad.com, 24 Nov 2026:** "De bus staat die middag van 12.00 tot 16.00 uur bij de ijsbaan op de Markt." And: "Stemmen voor de 28e editie van de Top 2000 kan van 30 november om 08.45 uur tot 7 december om 16.00 uur."
- **Same site, eyewitness report, 1 Dec 2026:** "Vanaf 16.00 uur draaide Ruud de Wild vanuit de bus naast de ijsbaan." The bus stayed on as a broadcast studio from 16:00 (his slot runs 16:00–18:00).
- **JFK, quoted in UpcomingSounds blog, 30 Nov 2026:** "Volgens JFK staat de bus tussen 12.00 en 18.00 uur op deze plekken: … zaterdag 5 december bij Wintergoud Groningen en zondag 6 december op de kerstmarkt in Diepenheim." That is the bus's presence/live-radio window, not the voting window.
- **NPO press release, 30 Nov 2026:** online voting "tot maandag 7 december 16.00 uur"; live programmes from the bus all week; Diepenheim market itself runs 11:00–16:00 on 6 Dec.

So: (a) vote **at** the bus 12:00–16:00; (b) bus present/broadcasting until 18:00; (c) online voting until Mon 7 Dec 16:00. The 12:00–18:00 figure is (b), misread as (a). P1 is correct — no defect.

## Gates (all green)

- `run.py`: TOTAL **150** (A2 48, B1 71, B2 31).
- `freeze.py` baseline: rc=0, **8/8 SVGs byte-identical**; diff adjudicated — added strings are Italian reader-layer glosses/furniture only; no Dutch target sentence removed on pp. 1–7; p. 8 removals are core answer-notes re-laid with Italian glosses; added CJK is U+3000 spacers only.
- `p8.py` compare: **CLEAN**, 150/150 noted both; keydiff 137/138 is the translation key in Italian (edition) vs Chinese (core) — correct by reader language.
- Occlusion audit: **0 flags**; boxtitle: **0 DEFECT, 0 OBSERVE**; spill sweep: **0 SPILL** (52 OBSERVE are same-flow items, non-defects by design).
- Print vs web text (`pdftotext -layout`): **byte-identical**, 108,150 B each.
- Cards p1–p8 eyeballed: no overflow, overlap, or footer intrusion.

## Full read-through and fresh fact checks

Read all 461 lines; exercises 1–150 continuous; spot-checked answers correct (arithmetic #45 7−1=6, #46 71−34=37, #83–87 chart 34+28+22+16=100; grammar "tellen… af", "heeft gevierd", "is geklommen", "zijn geweest", "wordt ontstoken"; translations #137–140; matching sets #25–28, #141–144).

Verified fresh 7 Dec: all weekday claims; Feyenoord–Ajax 1–1; Real Madrid–PSV 5–1; NEC–Rennes 3–1, Sparta Prague–AZ 2–4, NEC 10 / AZ 9 pts; Eredivisie round 14 all nine scores and the table (PSV 32, Twente 30, Ajax 29); round 16 fixtures, incl. Twente–Sparta postponed to 6/7 Feb 2027; Viking–Feyenoord Tue 8 Dec 18:45, PSV–Atlético Wed 9 Dec 21:00, AZ–Sturm Graz and Ararat-Armenia–NEC Thu 10 Dec 18:45; F1 pre-Abu Dhabi 427/316 with the finale unknown at press time; Elmer 23rd 3voor12 winner; Robinson 19 candidates, ep. 7 Sun 13 Dec, finale 28 Feb 2027; Belastingplan 76–74, debate 7–8 Dec, vote 15 Dec, VVD 9 senators; Top 40 week 48 — Babydoll #1 (4th week), Flower In A Hurricane +10 to #7, Last Christmas / Mariah not yet in the Top 40; de Boo's broken collarbone, missed Thialf 4–6 Dec; Gouda bij Kaarslicht 71st, 11 Dec 14:00–22:00, ceremony 19:00–20:00, countdown ~19:50, Kongsberg tree 20–30 m, since 1956, ~20,000 visitors; Dickens Festijn 34th, 12–13 Dec, 10:00–17:00, €7.50/€9, ≤7 free; words of the year — Cambridge "human", Collins "mogging", Oxford announced 1 Dec (no winner named); Christmas markets (Haarlem ~350 stalls free 11–13 Dec; Dordrecht 10–13 Dec; Leiden 11–13 & 17–20 Dec; Swedish market Groningen 12–13 Dec €10; Molen de Ster 12–13 Dec; Zeist 275+ stalls; Valkenburg caves till 30 Dec, €9.30/€11.30; Amsterdam Light Festival till 17 Jan; Winter Efteling till 31 Jan); *A Christmas Carol* published 19 Dec 1843, written in six weeks.

## Non-blocking notes (not defects)

- P2: Muiden boat "rond 17:45 uur" — official goodbye 17:15 plus ~15-min parade gives ~17:30–17:45; "rond" covers it.
- P3: Spotify 28 Nov daily positions (Last Christmas #4, Mariah #5) not re-verified to the exact day, but consistent with surrounding charts (week to 3 Dec: #5/#7; daily 4 Dec: #3/#4).

## Issues found: 0
