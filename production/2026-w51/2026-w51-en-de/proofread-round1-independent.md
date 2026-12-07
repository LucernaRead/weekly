# Independent proofread — round 1 — 2026-w51-en-de

**Edition:** 2026-w51-en-de (English target content, German reader explanations), Lucerna Weekly VOL.8, week 14–20 December 2026.
**Proofreader:** independent (did not build this edition). Every gate below was re-run by the proofreader; builder notes and gate logs were treated as claims only, never as proof.
**Date:** 2026-12-07.
**Core reference:** `production/2026-w51/core-en/` (FINAL, independent round 3, 0 issues).
**Same-pair reference:** `production/2026-w50/2026-w50-en-de/` (checked for the "Hinweis:" convention only).
**Scratch/logs:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-en-de-dec07/`

No edition source was edited. `run.py` / checks were run only in scratch copies, never in the edition directory. No commit, no push, no render lock.

## Files measured on disk

| File | Size (B) | SHA-256 (measured) | Expected | Match |
|---|---|---|---|---|
| `The-Lucerna-VOL8-en-de.pdf` (print) | 16,617,999 | `04ae335558402d30a826a87483d1a407c2cff23526ca3adccb0b828730bb51d5` | same | yes |
| `The-Lucerna-VOL8-en-de.web.pdf` (web) | 1,844,537 | `bae6193f6181c79450707e49f605eed65ac4847f622e7c1fd16d0da6f6c4d086` | same | yes |
| `2026-w51-en-de.text.md` | 52,023 | `1fa104ad8973f9940220076abeff6e5202037bb709a9a05bc1cf92886e02c0e5` | same | yes |
| `ABSTRACT.txt` | 451 | — | — | — |

Both PDFs: 8 pages each; page size 1462.5 x 2025 pts. Print vs web raw text byte-identical for en-de (46,188 B both), as for core. Core SHAs re-confirmed: print `70037e1d4d51f89da240c097c807522fb81c5b7eef8dfaaf0856db6181773783` (16,610,773 B), web `9884573bce1250382ffc38ef54c402bde00baeb7f467689131d74ab34e9f7b9c` (1,837,288 B).

## Gate 1 — SHA / sizes / pages: PASS

All three SHAs and sizes match exactly; 8 pages each PDF.

## Gate 2 — Freeze baseline + freeze diff: PASS

- Freeze baseline re-run on core with the repo venv (`tools/venv/bin/python`, Pillow 13.0.0, FreeType 2.14.3): **8/8 SVGs byte-identical**; core SVGs unchanged by the run.
- Edition reproduction: `run.py` run in a scratch copy (`ende-copy`): all 8 SVGs byte-identical to the shipped en-de SVGs; core-copy repro also 8/8.
- Freeze diff core → en-de: **+306 Latin strings** (German explanation/furniture only); added CJK only U+3000 (ideographic space) ×20 total (2/page, 7 on P7, 1 on P8). No article/stem/headline/key removed or altered.

## Gate 3 — P8 answers: PASS

- `p8.py extract`: set 74/150 (same as core).
- `p8.py compare`: **CLEAN**, missing=[], extra=0, **keydiff=[]**.
- Registry (own `dump_both.py`, one process per dir): **150/150**, n/page/level/key identical for all; only `type` (German labels) and `note` (German) differ.
- Ex. 71 key `accounts` unchanged. Q150 key kept in English ("open question — see the writing box; model text in the box"); only its note is German.
- All 150 registry keys present verbatim in the print PDF raw text.
- All 8 page-group boundary keys verified present on P8 in the rendered print PDF (the builder's parser reports 142/150 because these 8 glue to "— SEITE n —" separators; verified directly, not taken on trust): `1. Sunday`, `11. Friday`, `28. D`, `46. B`, `64. A`, `82. D`, `94. accessed`, `112. Monday`. The parser's 142/150 is a parser artifact, not a product defect.

## Gate 4 — Geometry: PASS

Run on a scratch SVG copy / scratch ende-copy:

- Occlusion audit: **0 flags**; selftest OK (all 6 planted classes fired).
- `boxtitle`: 22 titles, 206 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `spill_sweep`: 36 boxes, 156 candidates, **0 SPILL** (156 OBSERVE).

## Gate 5 — Facts (fresh sources, 2026-12-07): PASS

Every weekday+date pair in the edition was verified with `date -d` (Europe/London), 0 mismatches: Dec 6 Sun, Dec 7 Mon, Dec 10 Thu, Dec 11 Fri, Dec 12 Sat, Dec 13 Sun, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 25 Fri, Jan 1 2027 Fri, Jan 3 2027 Sun, Jan 4 Mon, Jan 5 Tue, Jan 6 Wed, Nov 19 Thu, Dec 1 Tue, Dec 4 Fri, Dec 5 Sat, Nov 5 Thu.

Factual claims re-checked against fresh web sources (not the builder's notes):

- **Man City verdict:** 958 pp; guilty 114/115; £830m+ misclassified sponsorship (commission: £830.69m), >£900m inflated revenues/costs; appeal lodged Oct 1; decision expected 2027; no punishment yet. Pearce/Soriano misled the commission; Khaldoon approved; Mansour unaware. "Points deduction of 40 to 50 points" is a real end-October report (Football Insider, widely repeated) and the edition frames it as a report, not a decided sanction. ✓
- **SPOTY:** six shortlist names exact (Amy Hunt, Harry Kane, Josh Kerr, Luke Littler, Rory McIlroy, Matt Weston); winner announced Sun Dec 13, live from Salford. Shortlist out Mon Dec 7 as stated. ✓
- **Woolworths breach:** Fri Dec 4, ~14m records, fields as stated, no card/bank/passwords, NZ unaffected, app/website restricted. ✓
- **Bank of England:** 4%, from 3.75% (Nov 5), 8–1 vote, first rise in 3+ years, decision Thu Dec 17 at noon; Reuters 64/65 expect hold + February rise. ✓
- **Meta accounts:** 1,536,000 total (1,059,000 IG + 477,000 FB), published Sun Dec 6, as of Nov 30; >750,000 at end of June; accounts, not people. ✓
- **Buffett:** died peacefully Tue Dec 1, aged 96; Abel CEO Jan 1 2026, from Edmonton; Howard chairman Sept 2026 (Sept 18); fortune >$150bn. ✓
- **GTA VI:** launched Thu Nov 19, PS5/Xbox, 32.5m pre-release units, $3.79bn day-one, 99 Metacritic; first-week 53m/$4.7bn correctly attributed as "one research firm estimated" (Alinea Analytics, Nov 27). ✓
- **Ashes 3rd Test:** Dec 17, Adelaide, Australia lead 2–0, eight-wicket wins in Perth/Brisbane, Cummins returns, Tongue in, Wood out; result correctly left TO-FILL (Australia won by 82 runs). ✓
- **Strictly:** final Sat Dec 19, BBC One; semi-final Sat Dec 12, 6:30pm; hosts Emma Willis/Josh Widdicombe/Johannes Radebe; judges Shirley Ballas/Craig Revel Horwood/Motsi Mabuse/Anton Du Beke. Christmas special Fri Dec 25, 5:20pm, BBC One — confirmed by BBC/Radio Times. ✓
- **Christmas No. 1:** counting week Fri Dec 18 → Thu Dec 24, 11:59pm; winner Fri Dec 25, BBC Radio 1, 1–3pm; 75th; first Christmas Day reveal since 2020; Wham! No. 1 in 2023 and 2024; Kylie won last year (XMAS); Olivia Rodrigo "take me home (4 christmas)", Elton John & CMAT "Step Into Christmas", James Blunt "Another Year", Lana Del Rey "Calico Christmas". ✓
- **Films:** Avengers: Doomsday UK Wed Dec 16 / US Fri Dec 18; Dune: Part Three Fri Dec 18 US, international rollout from Dec 16, previews/Insider screenings Mon Dec 14 and Tue Dec 15; RDJ as Doctor Doom; Villeneuve adapts Dune Messiah. ✓
- **Ireland women:** 2–0 Poland, 3–0 agg, Sat Dec 5, Aviva, qualify for 2027 WWC in Brazil. ✓
- **Mageean:** died Nov 1 2026, aged 34, European 1500m champion (Rome 2024), two-time Olympian; "died last month" correct for a Dec 7 press date. ✓
- **Euro 2028 draw:** Sun Dec 6, Belfast; Group B = loser Spain/France, Ireland, North Macedonia, Armenia. ✓
- **Matchweek 16 table:** Arsenal 31, Man City 27, Liverpool 25 after 14 games; Liverpool–Tottenham Sat Dec 19, 5:30pm; Arsenal–Man Utd Sun Dec 20, 4:30pm, Emirates, Matchweek 16. ✓
- **Darts:** Dec 11–Jan 3, Great Hall first time, ~180,000 fans, £5m fund, £1m winner, Littler vs Christian Kist opening night; R1 Dec 11–19. ✓
- **Energy:** cap +26% from Jan 1 2027, £1,723 → £2,166, £443 more, ~20m households; £100 Household Energy Payment, England council-tax bands A–D, from Jan 4 2027. Citizens Advice "£100 covers less than two weeks of winter energy use" verified verbatim (Citizens Advice press release). ✓
- **I'm a Celebrity:** final Mon Dec 7, 9pm, ITV1; finalists Rooney/Burrows/Francis; Rooney 1/10 favourite (biggest-ever, ~91%); no cash prize. ✓
- **Australia social-media ban:** anniversary Thu Dec 10 (ban in force Dec 10 2025); eSafety July survey: 81% of under-16s still using at least one age-restricted platform in March 2026, down from 86% before the ban. Proposed doubling of the maximum fine to A$99m verified (Reuters, Jun 29; FOI briefing: 30,000 → 60,000 penalty units = $49.5m → $99m). The A$109m figure in some reports belongs to a different, newer bill (Digital Duty of Care, Nov 26; up to 5% of global revenue or A$109m) and is not the minimum-age fine the edition cites. ✓
- **Schools:** most schools in England and Wales break up Fri Dec 18 and go back Mon Jan 4; Northern Ireland holiday Mon Dec 21–Fri Jan 1; Scotland back Tue Jan 5 or Wed Jan 6 (council-dependent). Edition hedges with "Check your own school". ✓
- **Weather / daylight:** Met Office — mild, wet and windy start to December, 15–16°C in sheltered spots on Tue Dec 1/2. Winter solstice Mon Dec 21. London shortest day under eight hours of daylight (~7h49m). White Christmas = one snowflake seen falling on Christmas Day (Met Office definition). ✓
- **Harry Potter HBO series:** premieres Fri Dec 25, two-episode debut (8:00am London), eight episodes, Dominic McLaughlin / Arabella Stanton / Alastair Stout. ✓
- **Woolworths dark-web seller / sample published Dec 7:** noted in the edition's breach coverage as reported; the 10.3m-records seller claim was in circulation at press time. No contradiction found. ✓

### "About 75%" — judged fair, NOT a defect

Fresh readings put the figure at ~80% (Dec 1, mid-Nov) and 77.7% (Dec 5, per core round 3). The edition hedges as "about 75%", and Q84's options (25% / 64% / 75%) make 75% the unambiguous key. Independently judged a fair approximation; leaving it untouched was correct.

## Gate 6 — Target content byte-identical to core: PASS

- `svglib.py`: identical (0 diff).
- `bslib4.py`: diff only footer text + "HINWEIS" label.
- `content*.py`: diffs only German explanation/furniture.
- Long rendered strings from core sources: 169 checked, 139 present verbatim in the en-de print PDF; the 30 missing are all explanation-layer (notes/glosses/instructions/captions/F-MAIL/grammar lines).
- Short strings: 351 checked, 106 missing — all explanation-layer (type labels, P8 notes, glosses).
- `.text.md` diff: 212 added / 210 removed lines, all explanation-layer; 81 long core lines, 69 present, 12 missing — all translated explanation items (captions, glosses, F-MAIL, writing prompt).
- Photo captions translated to German (Wembley, Rialto, Alexandra Palace, Mill Stream, Samuel Johnson, Reading Room) — fan-out design, consistent with the W50 en-de "Hinweis:" convention (verified: W50 en-de uses "Hinweis:").

## Gate 7 — P8-keys flow end: PASS (measured, not taken on trust)

The builder claimed y=2493. Independent measurement on the rendered P8 card: actual last answer baseline **y=2558.8** (cols 1–2) / 2556.0 (col 3), ink to ~2561; footer rule y=2596, footer text 2624. Core's own last baseline is ALSO 2558.8 — identical. The flow-log numbers (en-de 2493, core 2532) are flow cursors, not last baselines. Judged acceptable: inside the 2560 guide, 35px clear of the footer rule, visually complete (crop `crop-p8-lastlines.png` viewed). The measured 2558.8 is reported here honestly, not 2493.

## Gate 8 — D2 scan (glyph gaps at German/English junctions): PASS

Custom `d2_scan.py` (ink-gap measurement on cards). Flags were false positives: y=168 header "LEVEL A2 → headline" (dark green band counted as ink; crops show clean spacing), TO-FILL brackets (hug label by design). Footer U+3000 separators: 17/16/16px gaps on all 8 pages; word spaces 4–6px at 17pt; 1px gaps are intra-word letter gaps (normal). "Urteil. A verdict…" crop shows clean space. Footer crop clean. No defect.

## Gate 9 — TO-FILL / F-MAIL / red line / reader-facing / abstract: PASS

- **TO-FILL ×6:** verified boxed, verbatim, unfilled on cards — T1 jungle + T2 SPOTY (P1), T3 Strictly (P3), T4 Ashes + T5 Matchweek 16 (P4), T6 BoE (P6). No invented temperatures anywhere.
- **F-MAIL:** editor's example + disclosure carried over in German; no invented reader letter. P7 states plainly the example letter was written by the editors to show the form, that it is not a reader letter, and that no name/city is given because no real letter has arrived. Readers' Corner disclosure (VOL.7 promised real letters from VOL.8; none arrived by press time; real letters with name and city only, from VOL.9) carried over.
- **Red line:** no international politics found. Own grep on the print raw text: 0 hits for Ukraine/Russia/Putin/Trump/Gaza/Palestine/Israel/"Middle East".
- **Reader-facing:** no internal labels/codes/process language/week numbers in the rendered text — 0 hits for "2026-w51", "w51", "week 51", "sop", "proofread". "VOL.8" appears only as the printed volume in the masthead/footer (the paper's own identity, same as core). The word "covers" appears once as an answer-key verb (ex. 97), not a cover reference. P1 headline "GUILTY ON 114 CHARGES!" is free of the masthead name.
- **Abstract:** `ABSTRACT.txt` (451 B) is in German, with practice framing: "150 Englischübungen für Lernende der Stufen A2 bis B2, mit deutschen Erklärungen und Antworten auf Seite 8." Core abstract is the English equivalent. `.text.md` H1 `# The Lucerna · VOL.8 — 14–20 December 2026` matches the core export's H1 form (`# The Lucerna — English Weekly VOL.8 (2026-W51, 14–20 December 2026)`); the edition line "English text with German explanations" is present.

## Gate 10 — All 8 cards viewed: PASS

All 8 cards viewed in full (P1–P8 PNGs read): no overflow/overlap/cut-off/footer intrusion. Footers "Seite n von 8" on all 8 pages. P8 ANSWERS block ends above the footer. IN BRIEF box holds all 3 briefs; last line "million Woolworths shoppers. (p. 6)" inside the box. P8 Reading Room caption on one line.

### P5 photo two-letter sliver — acceptable non-defect

"CE." at the bottom-left edge of the Ally Pally photo (crop `crop-p5-sliver.png` viewed) is part of the public-domain source photo, barely visible. Same as core. Left untouched; acceptable.

## Known non-defects (recorded, not issues)

1. "About 75%" — fair approximation, hedged, key-unambiguous (see Gate 5).
2. P5 photo two-letter sliver — part of the PD source photo (see Gate 10).
3. P8-keys flow end measured y=2558.8, not the builder's 2493 — inside the guide, identical to core (see Gate 7).
4. Builder's parser reporting 142/150 P8 keys — parser artifact; all 150 verified present (see Gate 3).

## Issues

None. 0 issues found.

**Verdict: FINAL — 0 issues.**
