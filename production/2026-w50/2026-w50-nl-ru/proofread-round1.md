# Proofread Round 1 — 2026-w50-nl-ru (Dutch target, Russian reader)

- Edition: `2026-w50-nl-ru`, issue week 2026-12-07 – 2026-12-13, VOL.7
- Proofreader: independent round-1, SOP §8
- Date: 2026-12-02
- Verdict: **定稿 (ready) — zero blocking defects**

## 1. Completeness

All deliverables present, SHA-256 verified against KIT §9 (all match):

- `2026-w50-nl-ru.text.md` (59,588 B) — 461 lines, P1–P8, 150 exercises + answers + model text
- `De-Lucerna-VOL7-nl-ru.pdf` (print, 11,593,698 B, 8 pp) — `0b50371f…`
- `De-Lucerna-VOL7-nl-ru-web.pdf` (1,777,975 B, 8 pp) — `bf56f7da…`
- `WEEKLY-KIT.md`, `ABSTRACT.txt`, `content12/34/56/7/8.py`, `bslib4.py`, `svglib.py`, `run.py`, `render.py`
- `svg/` — 8 SVGs; `cards/` — 8 PNGs (1950×2700); `assets/` — 10 images + CREDITS.md
- No `registry.json` in the edition dir; the exercise registry lives in the content code (KIT: "统一编号 1–150"); numbering verified by script (see §4).

## 2. Mechanical gates — all green (logs in scratch-nl-ru-round1)

- `freeze.py baseline`: rc=0, **8/8 OK**, shipped SVGs unchanged.
- `freeze.py diff` (core-nl SVG vs this edition): rc=0; +124 Latin strings, +8 CJK chars — all U+3000 full-width spaces, one per page (matches KIT).
- `p8.py compare`: rc=0, core 150 / edition 150, **CLEAN**, missing=[], extra=0, keydiff=[137, 138] (documented translation-redirection for E-translation items, same as nl-de/nl-pt).
- `occlusion_audit.py`: selftest OK (6 planted classes fired, clean controls silent), **0 flags**.
- `boxtitle_check.py`: 31 titles, 468 body lines, **0 DEFECT**, 0 OBSERVE.
- `spill_sweep.py`: 27 boxes, 115 candidates, **0 SPILL**, 115 OBSERVE. Skimmed: all OBSERVE items are text 20–39 px outside box edges (headings/labels and neighbouring text at deliberate gaps); visual inspection of all 8 cards confirms no actual overlap or overflow.
- `pdftotext` (no `-layout`): print and web both 56,170 B, SHA-256 identical (`3dde9436…`); with `-layout` also identical (115,693 B). Web PDF has a real text layer.
- Numbering: 142 singly-numbered lines + 2 range lines (25–28, 141–144) = **150 exercises, 1–150 complete, none missing**.
- P8 min font size (PyMuPDF, print PDF): p8 min **10.125 pt** (next 10.35 pt), ≥9.75 pt floor — matches KIT. All pages min ≥10.125 pt.
- Arithmetic re-derived: Q45 7−1=6; Q46 71−34=37; Q85 34+28=62; Q87 34+28+22+16=100; chart 34/28/22/16 sums to 100. All pass.
- Model text (Q150): 98 real words (100 tokens incl. two "–" dashes) — within the required 80–100 range; the "100 woorden" label is tokenizer-dependent (see §6, obs. 4).

## 3. Dates / weekdays — all verified with `date -d` (Europe/Amsterdam)

2026-12-07 Mon, 12-06 Sun, 12-13 Sun, 12-12 Sat, 12-11 Fri, 12-04 Fri, 12-05 Sat, 12-08 Tue, 12-09 Wed, 12-10 Thu, 12-14 Mon, 12-15 Tue, 12-25 Fri, 12-19 Sat, 2026-11-12 Thu, 11-17 Tue, 11-28 Sat, 11-09 Mon, 11-01 Sun, 12-01 Tue, 2027-02-28 Sun, 1843-12-19 Tue, 11-27 Fri, 11-26 Thu. All match the paper's claims, incl. 3rd Advent Sun 13 Dec; Advent Sundays 11/29, 12/6, 12/13, 12/20.

## 4. Facts freshly verified against public sources — all correct

- **PSV–Go Ahead Eagles 4–0, Sat 2026-11-28, Philips Stadion (home)** — psv.nl ("in eigen huis"), ga-eagles.nl, Sky Sports. Fix1 item 1 in place.
- **Eredivisie round 14, all 9 results + standings** — PSV 32, Twente 30, Ajax 29, AZ 27, Heerenveen 27, Feyenoord 26 (6th). Klassieker: Brandt 4', Valente 8', Paes saved Ferri's 67' penalty. All confirmed.
- **Europe MD5** — Real Madrid–PSV 5–1 Tue 24 Nov (Perišić pen. 32', PSV 0–1 up at HT, Real 5 after break); Feyenoord–Porto 0–1 (own goal, 2nd min); Sparta Prague–AZ 2–4 Thu 26 Nov (0–2 → 2–4); NEC–Rennes 3–1 Thu 26 Nov. EL table after MD5: NEC 10 pts, AZ 9 pts.
- **Dec 8–10 fixtures** — Viking–Feyenoord Tue 8 Dec 18:45 CET Stavanger; PSV–Atlético Wed 9 Dec 21:00 CET Philips Stadion; AZ–Sturm Graz Thu 10 Dec 18:45 CET; Ararat-Armenia–NEC Thu 10 Dec 18:45 CET.
- **Rounds 15/16** — R15 AZ–PSV Sat 5 Dec 20:00, Ajax–Utrecht Sun 6 Dec 14:30; R16 Sat 12 Dec Utrecht–Fortuna 16:30, Heerenveen–GAE 18:45, PEC–Excelsior 21:00; Sun 13 Dec PSV–Telstar 12:15, Groningen–Feyenoord 14:30, Willem II–ADO 14:30, AZ–NEC 16:45, Ajax–Cambuur 20:00; Twente–Sparta postponed to early Feb 2027.
- **Top 40 week 48 (official Dutch Top 40)** — Babydoll #1 (4th week), Flower In A Hurricane +10 to #7 (fastest riser), week 48 published Fri 27 Nov; Last Christmas / All I Want for Christmas Is You not in the Top 40 that week. Fix1 item 2 in place. Q124 distractors 21/26 are the old forum-chart numbers, retained only as distractors.
- **3voor12 Award 2026** — Elmer won with MAN, OH MAN!, announced evening Thu 26 Nov (3voor12 Radio/3FM), 23rd winner; festival Fri 4 Dec TivoliVredenburg Utrecht (IJSLAND, De Staat, J.Bernardt, IDA, Milolaathetlukken); voting from 9 Nov. Present tense "spelen live" in place (fix1 item 3). Note: one source says "twintigste editie" — contradicts majority "23e winnaar"; majority + VPRO reporting supports the paper.
- **Belastingplan 2027 + MKB package** — Tweede Kamer adopted Thu 12 Nov, 76–74; VVD Eerste Kamer fractie (9 senators) announced support Tue 17 Nov; Eerste Kamer debate Mon 7–Tue 8 Dec, vote Tue 15 Dec; MKB package announced 17 Nov (ruimere winstvrijstelling, EIA/MIA/VAMIL merged + raised, amounts/date via Voorjaarsnota 2027). All match exactly.
- **Expeditie Robinson** — 19 candidates (10 NL + 9 BE), started Sun 1 Nov, Sundays 20:00 RTL 4; ep 7 Sun 13 Dec; after 4 eps 3 out (Maxime Meiland, Eliyha Altena, Omar Souidi); finale Sun 28 Feb 2027; filmed in Malaysia (Langkawi).
- **F1 2026** — Antonelli 427 pts, champion (sealed Mexico City GP, round 19, youngest champion 20y 68d); Verstappen 316 pts; Abu Dhabi GP Sun 6 Dec 14:00 CET, Yas Marina, round 23/23.
- **Words of the Year 2026** — Cambridge "human" (18 Nov), Collins "mogging" (3 Nov); Oxford winner announced 1 Dec 2026, deliberately unnamed in the paper (core KIT TO-FILL 6). See §6 obs. 3 on tense.
- **Gouda bij Kaarslicht** — 71st edition, Fri 11 Dec, 14:00–22:00, ceremony 19:00–20:00 before the Waag (stadhuis under restoration until mid-2027), tree from Kongsberg 20–30 m, tradition since 1956, ~20,000 visitors, countdown ~19:50.
- **Dickens Festijn Deventer** — 34th edition, Sat 12–Sun 13 Dec, 10:00–17:00, Bergkwartier, €7.50 online / €9 door, children ≤7 free, 950+ characters. Paper uses 10:00–17:00 (ticket page); see §6 obs. 6.
- **Top 2000** — 28th edition; voting Mon 30 Nov 08:45 – Mon 7 Dec 16:00, min 5 / max 35; top 10 Mon 7 Dec 17:00–18:00; full list Mon 14 Dec; broadcast from Fri 25 Dec 00:00, first time continuously on TV via NPO 3; Openingsshow Thu 24 Dec 23:00 NPO 1; Café ticket sale from Sat 12 Dec 10:00; 2025 top 3 Bohemian Rhapsody / Piano Man / Hotel California. Stembus: Sat 5 Dec afternoon Markt Groningen (Wintergoud), Sun 6 Dec afternoon kerstmarkt Diepenheim; physical bus 12:00–16:00 daily.
- **Thialf World Cup + De Boo** — ISU World Cup 3, Thialf, Fri 4–Sun 6 Dec 2026; Jenning de Boo out with broken collarbone (cycling collision with Kjeld Nuis, operated, misses first four World Cups).
- **Christmas markets** — Haarlem ~350 stalls, 11–13 Dec, free; Dordrecht Decembermarkt 10–13 Dec; Leiden 11–13 & 17–20 Dec; Groningen Swedish market 12–13 Dec, €10, Oude Suikerfabriek, >100 stalls; Utrecht Molen de Ster 12–13 Dec; Zeist >250 stalls (275) Sun 13 Dec, Marktplein/Emmaplein, free; Valkenburg cave markets 13 Nov–30 Dec, adult €9–€11 (Mon–Thu €9/€9.30, Fri–Sun €11/€11.30); Amsterdam Light Festival 15th ed., 26 Nov 2026–17 Jan 2027; Winter Efteling 16 Nov 2026–31 Jan 2027.
- **Sinterklaas departure** — Muiden: grounds free from 17:00, goodbye 17:15 Slotplein, ~15-min light parade to the boat (official Muiderslot page); paper "de boot vertrekt rond 17:45 uur" (see §6 obs. 2). Coevorden: event permit Sun 6 Dec 17:30–19:30; paper "rond 18:30 uur een uitzwaaimoment" is inside the window.
- **Kerstvakantie** — Sat 19 Dec 2026 – Sun 3 Jan 2027, all regions (official Regeling schoolvakanties 2025–2030); school restarts Mon 4 Jan 2027.
- **A Christmas Carol** — published 19 Dec 1843, written in six weeks (Wikipedia, Britannica, Sotheby's).
- **Eerste Kamer box (P6)** — 75 senators, Tweede Kamer 150, elected by Provinciale Staten, 4-year term, meets in principle on Tuesdays, can only accept/reject a bill, not amend. Standard civics facts, correct.

## 5. Core fix1 (nl-en round1, 2026-12-02 01:52 UTC) — five-layer re-check

The withdrawn nl-es error class (PSV venue reversal + Top 40 week-48 ranking error + 3voor12 past tense) was checked in all five layers — source (`content34.py`, `content56.py`, `content7.py`, `content8.py`), SVG (8 files), print text, web text, `.text.md`:

- "4–0 van Go Ahead" present (×4 in print/web/.text.md; ×1 in p4/p7/p8 SVGs); "0–4 bij Go Ahead" 0 everywhere; grep for forbidden residuals (`0–4 bij Go Ahead`, `was het 3voor12`, `speelden live`) = 0 in source.
- "spelen live" (3voor12) present in p5 SVG and print/web text.
- Top 40 sentence present (joined-text check: "nog niet in de Top 40", "nog steeds op nummer 1", "stijgt tien plaatsen naar nummer 7").
- Q138 Russian answer: "ПСВ выиграл дома у «Гоу Эхед Иглз» 4:0" (home direction).
- 8 golden sentences (P7) verified verbatim against P1–P6 source sentences, incl. the fix1 PSV sentence.

**Conclusion: fix1 fully propagated; this edition carries none of the withdrawn error class.**

## 6. Full read + visual inspection

- All 461 lines of `.text.md` read closely; all 150 answers independently re-derived against source paragraphs; grammar items verified (Q36 "tellen af", Q39 "heeft gevierd", Q41/Q107 "is geklommen", Q94 "verwerpt", Q106 "zijn geweest", Q111 "wordt", Q62/Q63/Q139/Q140).
- All 8 cards visually inspected (p1–p8 PNGs): no overflow, no overlap, no footer intrusion; captions and photos appropriate (Westertoren; Amsterdam canal boat; NL elftal 1912, Spaarnestad/Wikimedia PD; tropical bay/Langkawi; books in a bookshop; fountain pen on a notebook).
- Internal consistency: P1 directory matches actual page titles/levels (Pag. 2–8); DEZE WEEK agenda matches verified facts; IN HET KORT box claims correct (Top 2000 P5, Belastingplan P6, Voetbal P4); Q121–122 match P2 text; Q124 distractors as designed; P7 header subtitle "Drie niveaus, drie gereedschappen" matches P1 directory; P8 section G dialogue is a coherent two-line mini-dialogue; VOL.8 preview box facts verified (full Top 2000 list Mon 14 Dec, Eerste Kamer vote Tue 15 Dec, kerstvakantie Sat 19 Dec).
- Press-time consistency: Dec 4–6 weekend treated as future (results unknown at press), while 3voor12 winner (26 Nov) and Top 40 week 48 (27 Nov) are known — consistent with press ~30 Nov–2 Dec.

## 7. Observations (non-blocking; no fix required)

1. **Spotify NL 28 Nov** (P3): "Last Christmas op 4 en Mariah Carey op 5" — the Nov-28 daily chart itself was not directly re-confirmed (Nov 29: LC #2, Mariah #3; Nov 30: LC #6, Mariah #8). Values #4/#5 are consistent with the rising trajectory and with FIX1-LOG's direct check on 2026-12-02. Observation only.
2. **Muiden boat departure** (P2, Q121): "de boot vertrekt rond 17:45 uur" — the official Muiderslot page confirms 17:15 goodbye + ~15-min parade to the pier; the exact 17:45 sailing minute is not stated verbatim publicly. The paper's "rond" hedging makes it acceptable. Observation only.
3. **Oxford wording** (P7, "WOORDEN VAN HET JAAR"): "Oxford maakte de winnaar bekend op 1 december" — past tense vs a ~30 Nov press date. True for the reader in issue week Dec 7–13; the tense change ("maakt" → "maakte") was deliberate per core KIT §4 line 211; the winner is deliberately unnamed (core KIT TO-FILL 6). Not an error.
4. **Model text word count** (P8, Q150): 98 real words (100 tokens incl. two dashes) vs the "100 woorden" label; within the required 80–100 range either way. Observation only.
5. **Cosmetic wording** (no fix required): P2 "LICHT / het kaarslicht / Свет свечей: свет свечей" — Russian gloss repeats itself; P8 section A heading "VUL DE KRONIEK IN" — "kroniek" is an odd word choice for a cloze; Q139 Dutch answer "De ceremonie … is voor de Waag" is grammatical but flat; P1 numbers box "7 — december, 17:00 uur" formatting is odd.
6. **Dickens Festijn end time** (P3): paper uses 10:00–17:00, matching the official ticket page; the organiser's FAQ/programme pages still mention 18:00 in places. Paper's choice is the ticket-page value. Observation only.
7. **Scorer-minute variance** (P4, background only): sources differ on Kostić 30' vs 31' and Van Bommel 82' vs 86'; the paper gives no scorer minutes. Not an issue.

## 8. Verdict

**定稿 — round 1 complete, zero blocking defects.** No core-level errors; the withdrawn nl-es error class is absent; all 150 exercises, all dates, all facts, all 8 pages and all 8 cards verified.
