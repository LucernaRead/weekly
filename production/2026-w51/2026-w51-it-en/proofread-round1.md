# Proofread — round 1 (self, fan-out builder) — 2026-w51-it-en

Date: 2026-12-07. Scope: the full rendered edition (8 cards + both PDFs +
`.text.md` + ABSTRACT.txt), checked with fresh eyes against new sources —
not against the core's own notes. The Italian target-language content was
already FINAL in the core (round 3, 0 issues); this round re-checked the
facts independently anyway, and checked the English explanation layer, the
keys, the layout and the reader-facing surface for fan-out defects.

## Method
- All 150 exercise keys: `p8.py extract` 150/150 + `p8.py compare` CLEAN
  vs the core (`keydiff=[]`); every printed answer line on the P8 card
  read in the visual inspection.
- All 8 cards visually inspected at full resolution (cards/*.png).
- Dates verified with `date -d` (Europe/Rome): 1 Dec Tue, 3 Dec Thu,
  5 Dec Sat, 6 Dec Sun, 7 Dec Mon, 11 Dec Fri, 14 Dec Mon, 15 Dec Tue,
  16 Dec Wed, 17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 20 Dec Sun, 25 Dec Fri,
  7 Jan 2027 Thu, 16 Feb 2027 Tue, 20 Feb 2027 Sat — all match the text.
- Facts re-checked against fresh web sources (search, 2026-12-07):
  - Dunesday: both films open 18 Dec worldwide; in Italy 16 Dec
    (redazionezero.news, 1 Dec 2026). Italy Wed 16 / US Fri 18 — correct.
  - Sanremo 2027: 16–20 Feb 2027, De Martino host + artistic director;
    Sarà Sanremo Fri 11 Dec 2026, Rai 1, 21:30; 23 Big + Giovani winner =
    24 (Wikipedia, Eurovoix, Eurovisionworld, CHIARA magazine). One
    older source (italian-riviera.com, 44 days old) says 18 Dec for Sarà
    Sanremo; it is outvoted 4–1 and internally inconsistent, and 11 Dec
    is also what the core states — no change.
  - X Factor: Alex Fontana, 27, Secondigliano, Jake La Furia's team,
    «Vivian», Warner contract, final Thu 3 Dec at Unipol Forum Assago,
    7,500+; 2nd Mad-Dog, 3rd Patrizia Napolano, 4th Giacomo Calò
    (multiple sources incl. ANSA via memesita, Wikipedia) — correct.
  - Serie A MD14: Lazio 36 (11W 3D 0L, only unbeaten), Roma 33, Inter 33,
    Milan 33, Como 29, Frosinone 24; Bologna–Roma 1–0, Frosinone–Inter
    4–4, Monza–Como 2–0, Napoli–Lecce 0–1, Genoa–Torino 2–2,
    Lazio–Atalanta 2–2, Juventus–Udinese 4–0, Milan–Parma 1–0; MD14
    4–7 Dec, two games Mon 7 Dec 18:30/20:45 (Global Sports Archive,
    Football-Italia, myKhel, xGstats) — correct.
  - Manovra: approved 28 Oct, 157 articles, ~€26bn (government figure;
    the programme document says €23.5bn — the edition uses the
    government figure, as the core does); deficit 3.4% of GDP 2027;
    Irpef 33% to €55,000 (art. 9, 2027 only); forfettario €100,000
    pending EU approval; health fund €146.3bn; €2.5bn energy at Atreju;
    tredicesima detassata not in the manovra (The Italy Desk, Admiral
    Markets, Extraportale, Bullrun Post) — correct. Note: press coverage
    quotes the health-fund increment as +€2.4bn or +€3.4bn depending on
    the baseline year; the edition's +€3.4bn vs 2026 matches the
    government figure used by the core — no change.
  - Ballando: final Sat 19 Dec 2026; first semifinal Sat 5 Dec;
    Safroncik + Lini won it with 107 episode points + the 100-point
    bonus, top of the overall standings (tallkz, Wikipedia) — correct.
  - Caro Natale: €17.8bn +8.4%, gifts €9.2bn, avg €216 +6%, cenoni
    €74 +17%, panettone €5.49–13.99/kg, heating +26% (Facile.it /
    Consumerismo No Profit, EMG survey; Borsa Italiana/Radiocor) — correct.
  - Moretti box office: 144,028 presenze / €1,061,425 (weekend 3–6 Dec);
    Ficarra e Picone 142,325 / €1,062,022; Cinetel ranks by presenze
    since 1 Dec (ANSA, Cinecittà News, CineGuru) — correct.
  - Antonelli: 3rd at Abu Dhabi Sun 6 Dec, Verstappen won, Piastri 2nd;
    champion already secured in Mexico; youngest champion, first Italian
    since Ascari 1953 (auto361, Autosprint, livegp) — correct.
  - Tregua: passenger strikes banned 17 Dec (local) / 18 Dec (rail, air,
    road) → 7 Jan 2027 inclusive, legge 146/1990, CGSSE; autotrasporto
    merci strike Fri 18 Dec 24h (freight — outside the passenger truce)
    (pixidia, informatrieste, citynext) — correct.
- English layer checked: all heads/glosses/instructions read on the cards;
  no Italian left in the explanation layer (grep: `Nota — ` 0 in sources
  and `.text.md`); Vero o falso bodies stay Italian by design (the W50
  defect of translating the first body is not repeated); grammar labels
  keep Italian terms with only congiuntivo→subjunctive /
  condizionale→conditional translated.
- Reader-facing surface: no week codes, TODO, or standalone "cover" in
  the SVGs (checks.py); no internal labels on the cards; TO-FILL markers
  (8) stay boxed and unfilled.

## Issues found
None. Two fixes were already made during the build and are recorded in
FIX-LOG.md (P8 "Writing" key check; prefix-collision scoping of five
note replacements). No further fix was needed after the first full build:
all gates passed on the first run.

**Verdict: FINAL — 0 issues.**
