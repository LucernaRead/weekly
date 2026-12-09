# Proofread — round 2 (independent) — W51 nl-pt, VOL.8

- Agent: independent proofreader (R2), 2026-12-09 ~02:10–03:15 UTC
- Scope: full independent re-verification from scratch. SHAs first, then build
  re-run in a scratch copy, all gates re-run with the shared tools, own D2 and
  three-way scripts, all 150 answers re-checked, full read of text.md, all 8
  cards viewed, P7 attributions re-verified, facts/dates re-checked against
  live sources. Kinsoku sweep: NOT applicable (pt reader, no Japanese text).
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-pt-r2-dec08/`
  (run-r2.log, freeze-*, p8-*, occlusion-r2, boxtitle-r2, spill-r2, d2_r2.py,
  threeway_r2.py, p8_measure_r2.py, print.txt / print-layout.txt / web.txt /
  web-layout.txt, registry-ed-r2.json / registry-core-r2.json)
- Render lock: held by `fanout-nl-zh-tw-dec08` for the whole round. I never
  claimed it and never ran render.py. `run.py` was re-run only inside my
  scratch copy of the edition dir. The edition dir itself was not modified
  except for this report.

## 1. SHA verification (all four match exactly)

| File | Bytes | SHA-256 | Match |
|---|---|---|---|
| `2026-w51-nl-pt.text.md` | 56,870 | `50afee2fd2f941258b7c4d98b8145f010df0575116b41b0e7f38dee5b7105320` | yes |
| `Lucerna-VOL8.pdf` (print) | 20,279,833 | `81756e150670ff649439c649d036d337d97fb3ead8f7654926180f2ee47ac6ee` | yes |
| `Lucerna-VOL8.web.pdf` | 1,566,406 | `dc34caea3d0e386b2b8f9f3c49ce622871423991e8e8d0b09ecd04f543a48176` | yes |
| `ABSTRACT.txt` | 582 | `3325e89dd3018148227b8fd58b9dd23fdb706509bc8876bbb538e08ccf9c1841` | yes |

## 2. Build re-run (scratch copy, `run.py` rc=0)

- TOTAL 150 (A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38;
  model essay 98 words — recount confirmed 98). Zero `!!`.
- Reproduced SVGs byte-identical to shipped edition SVGs, 8/8.
- Flow ends match the builder's run5 log (P8-keys 2551/2560; P7-a2 1539,
  b1 1312, b2 1279, col3 1976.0; P8 photo placed, ends 1253.8).

## 3. Gates re-run (shared tools, repo venv)

- `freeze.py baseline` (core-nl reproduction): **8/8 byte-identical**,
  core SVGs re-hashed unchanged afterwards. rc=0.
- `freeze.py diff` (core-nl vs edition): rc=0. Per page +/− strings
  47/73, 54/76, 38/59, 40/66, 50/76, 46/69, 60/148, 193/793.
  Added CJK total **9, all U+3000** (2/1/1/1/1/1/1/1 per page).
  Added Latin strings 460 (expected fan-out translation).
- CJK inventory of edition SVGs (own scan): only U+3000 separators plus
  the 3 moth-title ideographs 三色蛾 on P1 (non-rendered `<title>`,
  byte-identical to core). No other CJK anywhere.
- `p8.py extract`: noted set **150/150**. `p8.py compare`: **CLEAN**,
  missing=[] extra_count=0 uncertain=[] keydiff=[137, 138]. rc=0.
- `occlusion_audit.py` (real run, selftest OK, all 6 planted classes
  fired): **0 flags**. rc=0.
- `boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** — P4 title
  `SPEELRONDE 16: NOG ONBEKEND` +40.5 px. Re-ran on core-nl: the same
  item is a DEFECT +40.5 px in core itself. Inherited, confirmed.
- `spill_sweep.py`: **1 SPILL, 73 OBSERVE** — the SPILL is P2
  `lijnnummers IC, ICD en S.` +7.77 px below the WIST JE DAT? box.
  Re-ran on core-nl: identical 1 SPILL, same text, same +7.77 px,
  same coordinates. Inherited, confirmed. (rc=1 is the tool's
  SPILL-found exit code, expected.)
- `pdftotext` print vs web: **byte-identical** both ways —
  `-layout` 117,933 B each (813 non-empty lines), no-layout 54,407 B
  each (md5 `810a4f55e471d06ddeb008ca94ba2e04` both). Both PDFs 8 pages.
  Text layer present in web PDF.
- Final render is run5: print PDF mtime 2026-12-09 01:58:33 UTC, web PDF
  01:58:48 UTC; SVGs 01:49 UTC. Stale strings absent from print text
  (`Uma forma de memorizar`, `NEERLANDÊS A SÉRIO, TODA A SEMANA`,
  `Os grandes acontecimentos da semana`, `O gráfico (dados de treino)`,
  `A semana em números` all 0×); new strings present (`Lembrar`,
  `Os grandes eventos`, `Gráfico (treino)`, `Palavra da semana`).
- Q105: `content7.py:37` reads `wij + zullen: zullen horen` (ASCII `:`);
  fullwidth colon `：` count **0** in all 7 build sources and in text.md.
- Model essay recount: **98 words** (within the 80–100 requirement).

## 4. D2 junctions — own independent method (PyMuPDF span bboxes on the print PDF)

Method differs from the builder's: gap = PT span x0 − Dutch span x1 in
PDF points (1em = 0.75 × font size). A collapsed junction would read ~0.

| Junction | Gap (PDF pt) | 1em | Result |
|---|---|---|---|
| P1 top line (letter-spaced) | 14.10 | 12.75 | ok |
| P1 agenda subtitle | 12.77 | 14.25 | ok |
| P1 stats box title | 16.20 | 17.25 | ok |
| P1 kicker | 12.24 | 12.75 | ok |
| P1 byline | 10.85 | 12.75 | ok |
| P2 mnemonic box title | 16.16 | 17.25 | ok |
| P6 chart title | 17.82 | 18.00 | ok |
| P7 HET WOORD title | 15.71 | 17.25 | ok |
| P8 keys header | 17.96 | 18.75 | ok |

**9/9 junctions ≈1em, 0 eaten.** Note: the builder's SVG figure of 64.64
for the P1 top line is inflated — their `text_w` ignores the 1.7
letter-spacing; the true rendered gap is 14.1 pt (≈1.1em, measured above
from the PDF spans: Dutch last word ends 769.2 pt, PT starts 783.3 pt).
Their conclusion (not eaten) is correct; the number was not the true gap.
(The pdftotext rendering of that line shows letter-spacing artefacts —
`NEER LANDÊ S A S ÉRI OWEEK` — an extraction artefact only; the card
shows a clear gap.)

## 5. Three-way — own script (`threeway_r2.py`, fresh registry dumps)

- (a) Registry keydiff vs core: **[137, 138, 150]** only (137/138 are the
  two translated translation keys; 150 is the registry-only writing
  placeholder). PASS.
- (b) Printed keys in print PDF answers block: **149/149 in the no-layout
  extraction**. In the `-layout` extraction it reads 148/149 with Q140
  missing — confirmed as a column-interleaving artefact, NOT a defect:
  the no-layout text has the full key at lines 2811–2813
  (`140. De Eerste Kamer kan het Belastingplan alleen aannemen of
  verwerpen, niet wijzigen. — Três verbos: aannemen / verwerpen /
  wijzigen`), while `-layout` splits it across two lines with the
  neighbouring column's text interleaved between the halves.
- (c) Token-aware key-in-article for the 64 sentence-completion keys
  (first token, whole-token, page-aware, corpus = text.md before the
  Answers appendix): **60/64**. Missing are exactly the 4 adjudicated
  core-design exceptions — Q45 `34` (cross-page: `de 34e editie` is a P2
  fact), Q46 `1981` (arithmetic 2000−19), Q59 `scoorde` (grammar form,
  past of `scoren`), Q85 `70` (arithmetic 41+29). **No other key is
  missing from the article prose.**

## 6. P8 measurements (own, SVG + PDF agree)

- Last key baseline **2551.3** (SVG max y and PDF span origin agree;
  bottom 2560, **8.7 px spare**). Last key: `38. stembus — stembus =
  autocarro do voto`. No key is clipped; the last line sits visibly clear
  of the footer rule on the card.
- Min answer font **10.12 pt** (floor 9.75 pt).
- The 5 spans below the footer line (y>1947 pt) are the footer text
  itself (`De Lucerna`, `SEMANÁRIO NEERLANDÊS VOL.8`,
  `TEXTO EM NEERLANDÊS`, `EXPLICAÇÕES EM PORTUGUÊS`, `Página 8 de 8`).

## 7. Full read of text.md + all 150 answers re-checked

- All 150 answers re-verified against their exercise, the article, and
  (where numeric) recomputation. No wrong answer found. Spot list:
  Q7–10 B/B/A/B; Q11–14 B/B/A/A; Q15–24 keys match P2 (incl. Q22 9,5;
  Q23 35; Q24 3); Q25–28 matching b/a/d/c; Q29–33 all B; Q34–38
  lijst/lichtkunstwerken/tijdslot/afscheid/stembus; Q39–42 perfectum
  heeft geschreven/gewerkt/gestaan/hebben meegezongen; Q43–46
  28/19/34/1981; Q47–51 B/A/B/A/B; Q52–56 word-bank words; Q57–60
  won/maakte/scoorde/reed; Q61–64 Waar/Niet waar/Waar/Waar; Q65–69
  B/C/B/B/A; Q70–75 dj's/line-up/streamen/reünie/doneren/overleven;
  Q76–79 gaan + infinitive at end; Q80–82 Waar/Niet waar/Waar;
  Q83–87 chart 41/29/70/12/100 (41+29+18+12=100 ✓); Q88–92 B/B/B/B/A;
  Q93–96 minimumleeftijd/identificatieplicht/helmplicht/leverancier;
  Q97–100 sentence formation (word order correct); Q101–104
  fatbike/lijnnummer/B/C; Q105–108 zullen/zal/zal/C (Q105 ASCII colon);
  Q109–112 geldt/weet/kies je/B; Q113–120 B/A/A/A/B/B/A/A; Q121–128 all B
  except Q124 A, Q127 B; Q129–132 B/B/C/B; Q133–136 sentence formation
  (time-before-place order correct); Q137–140 translations match the
  cited articles; Q141–144 matching c/a/d/b; Q145–149 B/A/B/B/B;
  Q150 open writing task with 98-word model.
- Dutch grammar spot-checks: `scoorde` (weak `scoren`), `reed`
  (`rijden`), `heeft geschreven/gewerkt/gestaan`, `hebben meegezongen`,
  `zullen/zal` agreement, `als`-clause verb-first order, `gaan` +
  infinitive final position — all correct.
- Portuguese layer: European Portuguese throughout (`tu` forms,
  `comboio`, `época`, `Amesterdão`, `Neerlandês`); no Brazilian forms
  spotted; gloss notes match the article terms they gloss.
- Cross-references: P1 `IN DEZE EDITIE` page/level rows match the
  edition; P2 `Let op` points to p.5 Glazen Huis ✓; P3 `(pagina 2)` ✓;
  P4 `(pagina 6)` in P1 article ✓; P6 `(pagina 1)` ✓; P7 VOLGENDE WEEK
  promises (Top 2000 list, Eerste Kamer vote, speelronde 16 results,
  letters, best p.8 texts) match KIT §8 TO-FILL.

## 8. Facts and dates — re-checked against live sources

- Weekdays (Europe/Amsterdam, `date -d`): 7 Dec Mon, 13 Dec Sun,
  14 Dec Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri, 19 Dec Sat,
  20 Dec Sun, 24 Dec Thu, 3 Jan 2027 Sun, 4 Jan 2027 Mon, 28 Feb 2027 Sun,
  4 Dec Fri, 8 Dec Tue, 2 Dec Wed, 11 Dec Fri, 6 Dec Sun — all match the
  edition's weekday claims.
- VVD Eerste Kamer: 9 senators; the faction decided Tuesday morning
  (17 Nov) to vote for the Belastingplan; supporting parties hold 34 of
  75 seats, 43 with VVD (Wikipedia / fiscaalvanmorgen 18 Nov 2026).
  Tweede Kamer 76–74 sums to 150 ✓.
- Dickens Festijn: 34th edition, 12–13 Dec 2026, Bergkwartier, 950+
  characters, 10:00–17:00, €7.50 online / €9 door, children ≤7 free,
  time-slot tickets (dickensfestijn.nl).
- Serious Request 2026: Arnhem, Markt, 18–24 Dec, DJs Barend van Deelen /
  Wijnand Speelman / Nellie Benner, 24 h/day radio, Brandwonden Stichting,
  new children's burn centre in Beverwijk; first 14 artists incl. Antoon,
  Froukje, Jan Smit, Don Diablo, De Staat, MEAU; full line-up 8 Dec
  (Wikipedia / NPO 3FM).
- Intersolve: Woudenberg, discovered Wed evening 2 Dec, platform offline
  ~22:00, >800 brands, >80% of Dutch gift cards, personal data stolen
  (amount unknown), customers informed directly, balances safe, restart
  earliest after Mon 7 Dec, new shielded environment (NOS/ID.nl/
  businesswise, Dec 2026).
- Top 2000: 28th edition; voting Mon 30 Nov–Mon 7 Dec 16:00; top 10
  announced Mon 7 Dec 17:00–18:00; full list Mon 14 Dec; broadcast from
  Thu 24 Dec 23:00 (Openingsshow, NPO 1), continuous via NPO 3;
  «Bohemian Rhapsody» #1 for the 22nd time in 2025 (2026 top 10, announced
  after press time, is correctly deferred to VOL.9).
- Words of the year: Oxford `slopaganda` announced Tue 1 Dec 2026
  (low-quality AI-generated propaganda, spread online); Cambridge `human`;
  Collins `mogging`.
- Eredivisie round 15: AZ–PSV 1–2 (Mijnans 0–1, Meerdink 90+1, winner
  98th min), Willem II–Feyenoord 1–0 (Haen), Ajax–Utrecht 4–0 (Arokodare
  ×2), Telstar–Groningen 1–1, Sparta–NEC 0–3, Fortuna–PEC 0–0,
  Heerenveen–Cambuur 2–1, ADO–Excelsior cancelled; standings PSV 35,
  Ajax 32, Twente 30, Heerenveen 30, AZ 27, Feyenoord 26; Feyenoord 9
  official matches without a win.
- F1 Abu Dhabi, Sun 6 Dec: Verstappen won (5th win of season, 76th
  career win), Piastri 2nd, Antonelli 3rd and champion with 442 points,
  Verstappen 2nd with 341.
- Fatbike: decided Fri 4 Dec 2026 by minister Vincent Karremans; min age
  14; separate category on 3 criteria (tyre width, weight, saddle),
  2 of 3 = fatbike; RUG research; ID obligation from 14; fatbike-free
  zones; implementation 2.5–3 years; helmet obligation under 18 from
  1 Sep 2027 (separate track).
- Traffic deaths 2025: 759 (CBS).
- Spotify Wrapped 2026 (2 Dec): Lil Kleine #1, Frenna 2, Ronnie Flex 3;
  album F*CK KLEINE #1; «I Just Might» (Bruno Mars) top song;
  «Moët Dat Nou» top Dutch song (34.7M streams); 22 Dutch in top 50
  (two more than last year); Michael Jackson #7 Gen-Z comeback; no Dutch
  woman in artist top 10; average 108 min/day.
- Expeditie Robinson 2026: 19 candidates, started Sun 1 Nov on RTL 4
  20:00, Malaysia; ep 7 Sun 13 Dec, ep 8 Sun 20 Dec, finale (ep 18)
  Sun 28 Feb 2027; five out after six episodes: Maxime Meiland,
  Eliyha Altena, Omar Souidi, Denice Dest, Pauline Slangen.
- NS timetable 2027: from Sun 13 Dec 2026; line numbers IC/ICD/S;
  IC6 Leeuwarden–Den Haag; ~20,000 extra km/week; direct
  Groningen–Rotterdam via HSL; Amsterdam–Enschede direct returns in
  rush hour.
- Jeroen Kramer: 70, stopped Fri 4 Dec 2026 after 20+ years (2005–2026;
  AD: "na bijna 21 jaar" — so P7's "na 21 jaar" and P3's "ruim twintig
  jaar" are both right); «Het is mooi geweest» + «Adios»; three
  Sinterklazen (Bram van der Vlugt, Stefan de Walle, Gijs Naber); now
  focuses on music; Merel Westrik called it «pepernoten-pensioen».
- No factual error found in any cluster checked.

## 9. Cards viewed (all 8, 1950×2700 PNGs from the final render)

- **P1 — CLEAN.** Top line clear of date line; headline band, agenda box,
  stats box, `HET WOORD VAN DE WEEK` gloss all inside their boxes;
  Binnenhof photo + caption + credit correct; BLIKSEMQUIZ 7–10 present;
  footer correct. Observation (inherited core design, not a defect): the
  headline-band second line runs two teasers together.
- **P2 — CLEAN** except the inherited SPILL (see §3): the line
  `lijnnummers IC, ICD en S.` sits 7.77 px below its box's bottom edge,
  fully legible, overlapping nothing. Westertoren photo + caption +
  credit correct; four word boxes fit; exercises 11–28 present.
- **P3 — CLEAN.** Gracht photo + caption correct; `TOP 2000 IN CIJFERS`
  box fits; exercises 29–46 present. Observation (inherited core layout):
  the B word-bank wraps so `stembus` sits at the top of the next column.
- **P4 — CLEAN** except the inherited boxtitle OBSERVE (see §3): the
  `SPEELRONDE 16: NOG ONBEKEND` title overhangs its box's right edge by
  40.5 px onto white paper, overlapping nothing. Elftal 1912 photo +
  caption correct; exercises 47–64 present.
- **P5 — CLEAN.** `ZO DOE JE MEE`, `JONGEREN IN CIJFERS`, `EN JIJ?`
  boxes fit; island photo + caption correct; exercises 65–82 present.
- **P6 — CLEAN.** Chart box `DE GRAFIEK　Gráfico (treino)` fits; bars +
  numbers 41/29/18/12 + `OEFENDATA` caption + `Dados de treino` note fit;
  `DE FATBIKE IN DRIE KENMERKEN` box fits; Fietsen photo + caption
  correct; exercises 83–100 present. Observation (inherited core layout):
  the C word-bank wraps, last words at the top of the next column.
- **P7 — CLEAN.** A2 Decemberwoorden, B1 zullen + infinitief, B2
  als-zinnen, PAS OP! (3 errors, all with corrections), HET WOORD box
  fits, BRIEVEN VAN LEZERS (Joris example letter + disclosure + VOL.9
  promise), boeken photo + caption; golden sentences fully visible with
  free space above the VOLGENDE WEEK box; exercises 101–112 present.
- **P8 — CLEAN.** Sections A–H present; H writing task + model essay
  (98 words) + pen photo + caption, photo placed, caption clear of the
  ANTWOORDEN rule; answers block: all 150 keys present, last key
  `38. stembus` clear of the footer; footer `Página 8 de 8` correct.

## 10. P7 attributions — re-verified line by line (verbatim in source page + on P7)

1. «Sybrand Buma haalt de deadline van donderdag 17 december niet.»
   (Pagina 1) ✓ — P1 article, verbatim.
2. «Het kabinet van D66, VVD en CDA heeft geen meerderheid in de Tweede Kamer.»
   (Pagina 1) ✓ — P1 article, verbatim.
3. «Zaterdag 19 december begint de kerstvakantie.» (Pagina 2) ✓ — P2, verbatim.
4. «Zondag 13 december gaat de nieuwe dienstregeling van NS in.»
   (Pagina 2) ✓ — P2, verbatim.
5. «Maandag 14 december is het zover: dan hoor je de hele Top 2000-lijst — alle 2000 liedjes.»
   (Pagina 3) ✓ — P3, verbatim.
6. «Speelronde 17 is volgend weekend, van vrijdag 18 tot zondag 20 december — de laatste volledige ronde vóór de winterstop.»
   (Pagina 4) ✓ — P4, verbatim.
7. «Vrijdag 18 december begint het: 3FM Serious Request.» (Pagina 5) ✓ — P5, verbatim.
8. «De Eerste Kamer kan een wetsvoorstel alleen aannemen of verwerpen — niet wijzigen.»
   (Pagina 6) ✓ — P6, verbatim.

Verified programmatically: each sentence occurs verbatim in its source
page's SVG and in the P7 SVG. 8/8 verbatim, pages correct.

## 11. ABSTRACT.txt

Portuguese, single line, no ASCII double quotes. All facts check out
(Buma deadline 17 Dec / advice ~15 Jan; Top 2000 full list Mon 14 Dec;
round 17 last before winter break; Serious Request from the Glazen Huis
in Arnhem; fatbike min age 14; Senate votes Tue 15 Dec; 150 exercises
A2–B2; answers p.8). VOL.8 correct.

## 12. Observations (not issues — no fix required)

1. The builder's claimed whitespace-stripped md5 `99c1a9df…` (FIX-LOG/KIT)
   does not reproduce under any normalisation I tried (layout files:
   `a59f0961…`; no-layout: `1cc290a0…`); the string appears nowhere in the
   builder's scratch logs. Substantive gate unaffected — print vs web text
   is byte-identical, which is strictly stronger. Log-hygiene note only.
2. The builder's D2 figure 64.64 for the P1 top line is inflated (their
   `text_w` ignores the 1.7 letter-spacing); the true rendered gap is
   14.1 pt (≈1.1em) per my independent PDF-span measurement. Their
   conclusion (not eaten) stands.
3. Inherited core-design observations, visible on the cards but not
   defects: P1 headline-band second line runs two teasers together;
   P3/P6 word-bank wraps put the last word(s) at the top of the next
   column. Same in core-nl by construction (identical Dutch strings and
   column widths).

## 13. Inherited items (confirmed, non-blocking, core design)

- P2 SPILL +7.77 px (`lijnnummers IC, ICD en S.`) — identical in core-nl.
- P4 boxtitle OBSERVE +40.5 px (`SPEELRONDE 16: NOG ONBEKEND`) — a DEFECT
  in core-nl itself; the edition inherits it unchanged.
- Three-way (c) exceptions Q45/Q46/Q59/Q85 — core design (see §5).
- Keydiff [137, 138] + registry-only Q150 — translation design.
- 5 TO-FILL inherited from core (KIT §8, VOL.9) — not filled, as instructed.
- P1 moth-title ideographs 三色蛾 — non-rendered `<title>`, byte-identical
  to core.
- No stray core files remain in the edition dir (verified: no `nl-nl`,
  `De-Lucerna`, or core proofread files).

## Verdict

**Verdict: FINAL — 0 issues.**
