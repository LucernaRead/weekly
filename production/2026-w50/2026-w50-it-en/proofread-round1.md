# Proofread — Round 1 — W50 it-en

- **Edition:** 2026-w50 it-en (target Italian, reader native English)
- **Issue period:** 2026-12-07 – 2026-12-13
- **Reviewer:** independent proofreader, round 1 (skeptical stance)
- **Reviewed deliverable:** 2026-12-02 19:23 render (see hashes below)
- **Report written:** 2026-12-05 ~02:00 UTC
- **Verdict: NOT FINALIZED** — 3 findings (see §1). Proofread-until-zero gate not met.

## 0. READ THIS FIRST — what was reviewed vs what is on disk now, and a reversed ruling

### 0.1 The deliverable under review is no longer on disk

This round reviewed the **2026-12-02 19:23 render** (print PDF `60001704…`, web PDF `fc97c6d7…`, text `51a34e94…`). All gates, the full-text read, and the fact checks in this report were done on that deliverable, **before** it was replaced on disk. During this proofread (2026-12-05 ~01:40–01:47 UTC) the edition was re-rendered by concurrent work (fix8/sync-B) and partly by my own `freeze.py baseline` run, which wrote through to the real edition directory (the tool's repointing does not cover this build's OUT path spellings; see tools README lesson 11). Current on-disk state (verified 2026-12-05 01:49 UTC):

- print PDF `e170f593…` (12,072,230 B), web PDF `c55fe52a…` (1,072,846 B), text `f8092306…` (44,091 B) — all the **7ª + 18.20 render**, byte-identical to the pre-sync (fan-out A) render.
- Only line 711 of the text differs between the Dec 2 deliverable and the current disk state (6ª → 7ª); all other findings in this report (Q45, Q134, school 14) carry over unchanged.

### 0.2 Coordinator ruling on the UEFA ranking was REVERSED during this round

- The task as received said **7ª is correct, 6ª wrong**. On that basis I had recorded a finding against the Dec 2 edition's `6ª`.
- **Final ruling (coordinator, 2026-12-05 01:50 UTC): 6ª is correct, 7ª is wrong.** Decisive evidence: UEFA official "Association club coefficients – 2026/27 season (EPS)": England 10.500, Portugal 9.900, Belgium 9.600, Germany 9.571, Türkiye 9.500, **Italy 9.214, 6th**, Spain 9.125; the five-year table (Spain 87.743) is self-consistent with 9.125. The "7th" table (England 10.708, Spain 9.281) is a live tracker that pre-counts bonus points not yet formally awarded.
- I independently corroborated the final ruling: uefa.com's own EPS snippet plus livescore.com / football-italia.net / euroranking.net all give the same official table (England 10.500 … Italy 9.214 6th … Spain 9.125).
- **Consequence: my earlier draft finding "6ª wrong" is WITHDRAWN. The Dec 2 deliverable's 6ª is CORRECT and passes (§2). The current on-disk 7ª render is WRONG under the final ruling; the 6ª sync is in transit. A fresh full proofread round on the settled render is required before this edition can be called final — the 6ª item will then pass again, while the 3 findings below still need fixing.**

## 1. Findings (3) — all must be fixed before finalization

### F1 — Q45 answer key is in English, not Italian
- **Where:** P8 answers appendix, "– PAGINA 3 –": `45. Santa Lucia is on Sunday 13 December. – Soggetto + verbo + data`
- **Evidence:** the exercise (P3, D "Costruisci le frasi", B1 45) builds an Italian sentence: `Santa Lucia / è / domenica 13 dicembre → ___`. Core answers `45. Santa Lucia è domenica 13 dicembre.` (core `.text.md` line 1525). The edition key answers in English.
- **Fix:** key must read `45. Santa Lucia è domenica 13 dicembre.` (same defect class as F2; check all "Make sentences" keys are in Italian).

### F2 — Q134 answer key is in English, not Italian
- **Where:** P8 answers appendix, "– PAGINA 8 –": `134. The draw is in Belfast. – Soggetto + verbo + luogo`
- **Evidence:** the exercise (P8, D 134) builds an Italian sentence: `il sorteggio / è / a Belfast → ___`. Core answers `134. Il sorteggio è a Belfast.` (core `.text.md` line 1624).
- **Fix:** key must read `134. Il sorteggio è a Belfast.`

### F3 — P2 school closures: "14" is wrong; should be 13, and the open-regions list is missing one region
- **Where:** P2, middle column: `Lunedì 7 dicembre le lezioni sono sospese in 14 tra regioni e province autonome; restano aperte Emilia-Romagna, Lazio, Lombardia, Marche, Sardegna, Toscana e Basilicata.` The same wrong number is carried into Q15 (stem: `Lunedì 7 dicembre non si va a scuola in __ tra regioni e province autonome`; key: `15. 14 – On Monday 7 December there is no school in 14 regions and autonomous provinces`).
- **Evidence:** every source found agrees the split is **8 open / 13 suspended** (21 regions + autonomous provinces total), not 7 open / 14 suspended:
  - informazionescuola.it (Ministry table summary): open on 7 Dec — Emilia-Romagna, Lombardia, Lazio, Toscana, Marche, **Molise**, Sardegna, Basilicata (8); suspended — Abruzzo, Calabria, Campania, Friuli-Venezia Giulia, Liguria, Piemonte, Puglia, Sicilia, Umbria, Valle d'Aosta, Veneto + Trento + Bolzano (13).
  - gomamma.it / ascuolaoggi.com: also 8 open / 13 suspended, but with Bolzano open and **Molise** suspended instead — the two source families disagree on whether Molise or Bolzano is the 8th open region, but **both** give 13 suspended and 8 open. The paper's 14/7 is wrong under either version.
  - Christmas holidays (same paragraph) check out: holidays start 23 Dec in most regions, return Thu 7 Jan 2027 (tecnicadellascuola.it, gomamma.it).
- **Fix:** correct the count to **13** and the open list (add the missing 8th region — Molise per the Ministry-table summary, or Bolzano per the other sources; verify against the Ministry table before choosing), and correct Q15 stem/key to 13.
- **Minor note (same paragraph):** `si rientra giovedì 7 gennaio 2027` is stated flatly, but Sicily returns Fri 8 Jan (tecnicadellascuola.it, gomamma.it). Consider qualifying ("nella maggior parte delle regioni").

## 2. Named checks — both PASS on the Dec 2 deliverable

### P6 UEFA ranking — PASS (6ª correct, final ruling)
- Dec 2 edition prints `Nel ranking stagionale l'Italia è 6ª con 9,214 punti.` (text line 711).
- Corroborated by UEFA official EPS table (see §0.2) and by the box title `L'Italia insegue il quinto posto`, which only makes sense from 6th (chasing the 5th place = the extra Champions League spot). The "7th" table is a live tracker pre-counting unawarded bonus points.
- ⚠️ Current disk state prints 7ª (concurrent re-render) — wrong under the final ruling; 6ª sync in transit. Not a finding against the Dec 2 deliverable.

### P2 Gubbio lighting time — PASS (18.20 correct)
- Edition prints 18.20 in all 3 places (P2 article, Gubbio band, LO SAPEVI box) — verified in source, SVG, `.text.md`, and print/web text layers.
- Corroborated: Comune di Gubbio official programme (updated 2026-11-27): ceremony from 16:45, show 17:15, first Vatican link 17:50, **second link for the lightings 18.20**; Bebe Vio Grandis lights it; first-ever simultaneous lighting with St Peter's Square; 46th lighting; lights until 10 Jan 2027. 17.30 is the ceremony start time in older/secondary listings, not the lighting moment.

## 3. Gates (SOP §8) — item by item

All runs 2026-12-05 ~01:30–01:50 UTC, Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`, scratch `scratch-it-en-round1/`. "Dec 2 state" = the deliverable under review; "current disk" = the 7ª re-render that replaced it mid-round.

| Gate | Result | Notes |
|---|---|---|
| freeze.py baseline (core) | 7/8, rc=1 — **p2 DIFF** | p1, p3–p8 OK. Core shipped p2 SVG (`2b704ea8…`) vs reproduced (`dddac2c6…`): core source `content12.py` already had 18.20 ×3 (fix8 landed in source) while shipped core SVG still had 17.30 ×3 — core mid-fix, unrendered. Core SVGs verified unchanged by that run. |
| freeze.py diff (core vs edition) | rc=0 | Added CJK 44, all U+3000 full-width spaces. Added Latin 374 total (p1 24, p2 36, p3 32, p4 28, p5 29, p6 28, p7 46, p8 151). 374 vs pre-sync 370 = exactly the 4 strings differing then (3× 17.30/18.20 + 1× 7ª/6ª). |
| p8.py extract (edition P8) | 150/150 noted, rc=0 | |
| p8.py compare (core vs edition, --total 150) | CLEAN except keydiff [45, 134, 150], rc=0 | Q150 keydiff is informational (core `✓` vs edition `(open task, model text below)`). Q45/Q134 keydiffs are real findings F1/F2. missing=[], extra=0. |
| occlusion_audit.py | 0 flags, rc=0 | Selftest OK (all 6 planted classes fired, clean controls silent); core 0 flags; NEW vs core 0. |
| boxtitle_check.py | 0 DEFECT, rc=0 | 24 titles, 208 body lines. |
| spill_sweep.py | 0 SPILL, rc=0 | 29 boxes, 62 candidates, 62 OBSERVE. |
| Print/web text layer | PASS | Both 8 pages; pdftotext outputs 44,719 B each, byte-identical; both say 7ª and 18.20 ×3, 17.30 ×0 (checked on the current render — the Dec 2 pair was `60001704…` / `fc97c6d7…`). |
| P8 minimum font size | PASS — 9.75 pt | PyMuPDF on current PDFs (P8 SVG unchanged across renders, hash `d783e9ee…`, so the measurement is valid for the Dec 2 render too): print P8 min 9.75 pt, web P8 min 9.75 pt; whole-doc min 9.75 pt in both. Exactly at the SOP §1.1 floor (target 11.25 pt). |
| `.text.md` answers appendix | 150 distinct, missing=[], extra=[] | Per SYNC-LOG attestation and p8 extract. |
| 150-question check | PASS (except F1/F2 keys) | All 150 re-derived line by line against the text during the full read. Arithmetic spot-checks: Q85 35−33=2 ✓, Q86 33+32=65 ✓. Matchings Q25–28, Q52–55, Q141–144 all consistent. Q150 model text: exactly 91 words (claimed 91; task range 80–100) ✓. |
| Red-line scan | PASS | No international politics. English edition carries no US news (Euro 2028, Scala, Sanremo, Serie A, manovra — all Italian). |
| TO-FILL | 7 places, 5 items — registered only | See §6. |

## 4. Fact-check summary (fresh web search, 2026-12-05; no old conclusions reused)

**Verified and correct in the edition:**
- Serie A MD13 (27–29 Nov): all 8 played results — Venezia–Bologna 0–0, Frosinone–Parma 3–0, Torino–Lazio 1–2, Inter–Genoa 4–0, Udinese–Fiorentina 1–0, Sassuolo–Napoli 0–0, Roma–Monza 4–0, Como–Juventus 3–0; Mon 30 Nov: Lecce–Atalanta 1–2, Cagliari–Milan 0–1 (the two TO-FILL items; now known). P4 table (Lazio 35, Roma 33, Inter 32, Como 29, Milan 27, Frosinone 23, Juventus 21) is correct as an after-8-matches snapshot — Milan was on 27 before beating Cagliari (30 in the full table).
- Serie A MD15 fixtures (11–14 Dec): all 10 match exactly (Udinese–Frosinone Fri 11 Dec 20.45; Cagliari–Venezia Sat 12 15.00; Lecce–Sassuolo 18.00; Como–Bologna 20.45; Lazio–Roma Sun 13 12.30; Inter–Torino 15.00; Parma–Fiorentina 18.00; Napoli–Milan 20.45; Atalanta–Genoa Mon 14 18.30; Juventus–Monza 20.45).
- Coppa Italia R16: Inter–Genoa Tue 1 Dec, Como–Cremonese Wed 2 Dec, Juventus–Sassuolo Thu 3 Dec; single leg, straight to penalties ✓ (inter.it, settecalcio.it).
- UCL MD5 (24–25 Nov): Como–AEK Athens 1–0, Man City–Napoli 2–2, Inter–Stuttgart 2–0, PSG–Roma 2–2; standings Como 3rd 12, Inter 12th 9, Roma 25th 5, Napoli 28th 4 ✓. MD6 on 8–9 Dec ✓.
- Euro 2028 draw: Sun 6 Dec 2026, Belfast ICC, 18:00 CET; 54 teams; 12 groups (six of five, six of four); Pot 1 exactly England, Portugal, France, Germany, Spain, Belgium, Netherlands, Norway, Greece, Italy, Denmark, Croatia (the 11 teams the paper lists Italy avoiding); 12 group winners + 8 best runners-up qualify; final 9 Jun–9 Jul 2028; qualifiers Mar–Nov 2027 ✓.
- La Scala Prima, 7 Dec 2026, 18:00: Verdi `Otello`; Myung-Whun Chung conducting (debut as music director); Damiano Michieletto directing (debut at an opening night); Brian Jagde / Eleonora Buratto / Luca Salsi (Jago); Rai 1 live from 17:45, Rai Radio 3 from 18:00; Under-30 preview Fri 4 Dec 18:00; Prima Diffusa 30 Nov–7 Dec, ~40 venues in Milan; 7 Dec 1976 first televised Prima was also `Otello` ✓.
- Sarà Sanremo, Fri 11 Dec 2026, 21:30, Rai 1, Teatro del Casinò: six finalists Florinda (`Senza 'e te`), Petit (`Sei tu`), Santamarea (`Tutto questo mare dentro`), Lens (`Che scemo`), Nausica e l'Inganno (`Ancora`), Primogenito (`Ho già le mie battaglie`); winner chosen by the music commission chaired by artistic director Stefano De Martino, no televoto; winner becomes the 24th Big of Sanremo 2027; other 23 Big announced the same evening; Sanremo 2027 16–20 Feb at Teatro Ariston ✓.
- Manovra 2027: ~26 billion euro; 157 articles; DPB sent to Brussels 15 Oct (growth +0.8%, deficit 3.4% of GDP in 2027 — confirmed, documenti.camera.it / regione.emilia-romagna.it); Council of Ministers approved 28 Oct; 6,558 amendments presented; ~700 segnalati; art. 9 Irpef 33% bracket extended to €55,000 (from €50,000) for 2027 only; forfettario up to €100,000 pending EU approval; Fondo sanitario €146.3 bn, +€3.4 bn; commission votes from 3–4 Dec; closure in commission by 16 Dec; Chamber floor 18 Dec; final approval expected 30–31 Dec ✓. Note: a government adviser is quoted saying the government text contains no condono; the paper lists "il condono edilizio" among "I nodi?" (issues under debate, alongside pensions/health/rottamazione) — acceptable as written.
- Gubbio tree: see §2 (18.20 confirmed).
- BookCity Milano: 15th edition, 23–29 Nov, closed Sun 29 Nov at Teatro Franco Parenti with Samantha Harvey and Paolo Giordano; 537 curated events; next edition 22–28 Nov 2027 ✓.
- Torino Film Festival: 44th edition, 24 Nov–2 Dec 2026, three competitions (feature / documentary / short) ✓ (winners are TO-FILL).
- Christmas markets: Bolzano 112 stalls, Piazza Walther, from 27 Nov ✓; Trento 20 Nov, Aosta 21 Nov, Verona 20 Nov, Milan Duomo and Rome Piazza Navona from 1 Dec ✓.
- Cinema: `Avengers: Doomsday` and `Dune – Parte Tre` both in Italian cinemas Wed 16 Dec 2026 ✓ ("Dunesday").
- Monza–Fiorentina 3–0 (MD12) ✓ (result confirmed; scorer details not independently verified, see below).

**Not independently verified (no contrary evidence found; listed for honesty, not as findings):** TotoFestival figures (quasi 16,000 schedine; Emma 30.7% / Alfa 22.8% / Jalisse 22.5% — game data, not publicly checkable); Monza–Fiorentina scorer details (Varela 45' pen, 51'; Robinson 59'); Gubbio "8.500 metri di cavi"; 1976 Kleiber/Zeffirelli names (the 1976 televised `Otello` itself is confirmed); Santa Lucia Syracuse details (pontificale 10.30, procession from 15.00, silver simulacrum 1599, cuccìa/arancine customs); the 10 Dec deadline for relatori/government amendments.

## 5. Date / weekday table (TZ='Europe/Rome', `date -d`, checked 2026-12-05)

All dates claimed in the edition match their weekdays:

| Date | Weekday | Where claimed |
|---|---|---|
| 2026-12-06 | Sunday | P1 draw; Q1/Q7 |
| 2026-12-07 | Monday | P1/P2/P3 Scala Prima; Sant'Ambrogio; school; Gubbio |
| 2026-12-08 | Tuesday | Immacolata; Q11/Q21/Q120/Q130 |
| 2026-12-09 | Wednesday | Manovra resumes; Q4 |
| 2026-12-10 | Thursday | UCL/Europa/Conference League; amendment deadline |
| 2026-12-11 | Friday | Sarà Sanremo; Udinese–Frosinone |
| 2026-12-12 | Saturday | Serie A MD15 |
| 2026-12-13 | Sunday | Derby Lazio–Roma; Santa Lucia; Q5/Q23/Q32/Q45/Q51/Q139 |
| 2026-11-27 | Friday | Gubbio programme update; Bolzano market opens |
| 2026-11-29 | Sunday | MD13; BookCity closes |
| 2026-11-30 | Monday | Lecce–Atalanta / Cagliari–Milan; Prima Diffusa starts |
| 2026-12-01 | Tuesday | Coppa Inter–Genoa; Duomo/Navona markets open; Q91/Q117 |
| 2026-12-02 | Wednesday | Coppa Como–Cremonese; TFF closes |
| 2026-12-03 | Thursday | Coppa Juventus–Sassuolo; commission votes |
| 2026-12-04 | Friday | Under-30 preview; commission votes |
| 2026-11-23 | Monday | MD12 closes (Monza–Fiorentina) |
| 2026-12-16 | Wednesday | Commission closure; Avengers/Dune in cinemas |
| 2026-12-18 | Friday | Chamber floor (manovra) |
| 2026-12-30 | Wednesday | Final approval window (30–31 Dec) |
| 2026-12-31 | Thursday | Final approval window |
| 2026-10-15 | Thursday | DPB sent to Brussels |
| 2026-10-28 | Wednesday | Council of Ministers approves the bill |
| 2026-11-20 | Friday | Trento/Verona markets open |
| 2026-11-21 | Saturday | Aosta market opens |
| 2027-01-07 | Thursday | School return |
| 2027-02-16 | Tuesday | Sanremo 2027 opens |
| 2027-02-20 | Saturday | Sanremo 2027 closes |
| 2027-11-22 | Monday | Next BookCity opens |
| 2027-11-28 | Sunday | Next BookCity closes |
| 1976-12-07 | Tuesday | (weekday not claimed in the text; the 1976 Prima date itself is correct) |

## 6. TO-FILL register (7 places, 5 items — registered only, not filled)

| # | Place | Item | Status / now known (for the fixer, not filled here) |
|---|---|---|---|
| 1 | P1, text lines 43/45 (2 places) | Euro 2028 group drawn for Italy | Draw was Sun 6 Dec 18:00, Belfast (verified) |
| 2 | P3, line 309 | Torino Film Festival winners (three competitions) | Festival closed 2 Dec (verified) |
| 3 | P4, lines 401/431 (2 places) | Serie A MD13 Monday matches: Lecce–Atalanta, Cagliari–Milan | Verified: Lecce–Atalanta 1–2, Cagliari–Milan 0–1 |
| 4 | P4, line 407 | Coppa Italia R16 results | Verified: Inter–Genoa 1–0, Como–Cremonese 0–2, Juventus–Sassuolo 2–1 |
| 5 | P5, line 535 | Sarà Sanremo winner + the 23 Big | Final Fri 11 Dec 21:30 (verified) |

## 7. 8-card visual check (all 8 PNGs in `cards/` viewed one by one)

Viewed 2026-12-05 ~01:55–02:00 UTC. State note: p1–p6 on disk are the Dec 5 01:41–01:42 re-render (7ª), p7–p8 still Dec 2; layout is identical to the Dec 2 deliverable except the single character on p6, so the check is meaningful for layout.

| Card | File | Result |
|---|---|---|
| P1 | p1-prima.png | Clean. Masthead, headline band, 3 columns, week-at-a-glance rail, photo + caption, quiz strip. No overflow/overlap/covered text. |
| P2 | p2-vita.png | Clean. Article columns, Gubbio band, LO SAPEVI / E TU boxes, exercises. No overflow/overlap. (Text carries F3's wrong "14" — content, not layout.) |
| P3 | p3-cultura.png | Clean. Verdi portrait + caption, IL PROGRAMMA / E TU boxes, exercises. No overflow/overlap. |
| P4 | p4-sport.png | Clean. Standings box, fixtures table (alternating rows, all legible), exercises. No overflow/overlap. |
| P5 | p5-giovani.png | Clean. Mina photo + caption, IL PIANO DELLA SETTIMANA box, I GIOVANI IN NUMERI / E TU boxes, exercises. No overflow/overlap. |
| P6 | p6-approfondimento.png | Layout clean; bar chart legible, boxes aligned, no overflow/overlap. **Content note: the IL RANKING UEFA box visibly prints 7ª — wrong under the final ruling (§0.2); the Dec 2 deliverable printed 6ª (correct).** |
| P7 | p7-lingua.png | Clean. Three grammar columns, Manzoni portrait, ERRORI TIPICI / LA PAROLA / LETTERE boxes, FRASI DELLA SETTIMANA, VOL.8 band. No overflow/overlap. |
| P8 | p8-valutazione.png | Dense but clean. 4-column answers appendix fully legible; F1/F2 English keys visible in the appendix (45, 134) and F3's "15. 14" in the PAGINA 2 column. No overflow/overlap/covered text. |

**Visual verdict: 8/8 clean for layout.** No geometric defect found by eye (consistent with occlusion_audit 0 flags, boxtitle 0 DEFECT, spill_sweep 0 SPILL).

## 8. Three products — SHAs and sizes

### 8.1 The deliverable under review (2026-12-02 19:23 render; no longer on disk — hashes from WEEKLY-KIT.md / SYNC-LOG.md)

| Product | Size | SHA-256 | Pages |
|---|---|---|---|
| Print PDF `La-Lucerna-VOL7-it-en.pdf` | 12,072,229 B | `600017047919bcbfa82ca84ee779254cb0444baab649aa7918ea2f56020deda2` | 8 |
| Web PDF `La-Lucerna-VOL7-it-en-web.pdf` | 1,072,841 B | `fc97c6d7e3b683adef1dd1b048bd80abc7df267e07088e2b679bc92a17283ab6` | 8 |
| Text `2026-w50-it-en.text.md` | 44,091 B (1323 lines) | `51a34e94efe58d295322f0bac95ebdf4e27627a41e869dbb2dc8a95f44ad270c` | — |

Registry (per KIT): 150 exercises, page distribution {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}; levels A2 47 / B1 70 / B2 33; model words 91.

### 8.2 Current on-disk state (measured 2026-12-05 01:49 UTC — the 7ª re-render)

| Product | Size | SHA-256 | Pages |
|---|---|---|---|
| Print PDF | 12,072,230 B | `e170f5935ac27ef36ee8e872a42264e26438d9fb18c64a1e2db56ba7c469a6dc` | 8 |
| Web PDF | 1,072,846 B | `c55fe52a6784b8125991adc96fd67bb15a6beaccee9988e1125304860d0f3e8b` | 8 |
| Text | 44,091 B | `f8092306aa17a657fdfd52e3bb0301e46c6f4c4f7cb1626bfd2985839c731708` | — |

## 9. Recommendation

1. Fix F1 (Q45 key → Italian), F2 (Q134 key → Italian), F3 (school 13, open list + Q15 key).
2. Complete the 6ª sync so the on-disk render matches the final UEFA ruling (the Dec 2 deliverable was already correct on this point).
3. **Fresh full proofread round on the settled render before this edition can be called final** — per repo AGENTS.md, an edition may only be added once it has passed one full independent proofreading round with zero findings and a geometry-overlap audit with zero flags. This round found 3 findings; it does not pass.
4. Incident note for the coordinator: my `freeze.py baseline` runs wrote through to the real edition directory (repointing does not cover this build's OUT path spellings). The Dec 2 deliverable was replaced on disk partly by that and mostly by concurrent fix8/sync-B re-rendering. Proofread rounds should be run against a frozen copy, or the freeze tool's repointing should be fixed, so the reviewed artifact cannot change mid-round.

