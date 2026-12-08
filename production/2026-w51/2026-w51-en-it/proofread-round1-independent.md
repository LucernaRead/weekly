# Independent proofread — round 1 — 2026-w51-en-it

- **Edition:** 2026-w51-en-it (target=en, native=it)
- **Proofer:** independent proofreader (fresh agent, skeptical view)
- **Date:** 2026-12-07
- **Scope:** full SOP §8 round on the rendered product (SOP: `goals/lucernaread-social-media-operations/hidden_files/w51/SOP-2026-w51.md`)
- **Method:** every builder claim re-measured independently; all gates re-run in a scratch copy of the edition (never in the edition dir); all 8 cards viewed at full scale; every date/weekday, figure and name fact-checked against live sources.
- **Gate logs:** `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-en-it-dec07/`

## 1. SHAs and sizes measured on disk (all match the builder's claims exactly)

| File | Size (B) | sha256 |
|---|---|---|
| `The-Lucerna-VOL8-en-it.pdf` (print) | 16,615,044 | `d785ad01b46793f2f5f29e4ba8da312c43c47778ea3cb205b540991091958d8e` |
| `The-Lucerna-VOL8-en-it.web.pdf` (web) | 1,841,559 | `a43874d336ddf11987223c3447173ec77fe84b973f09040c5c201ce21c75f75d` |
| `2026-w51-en-it.text.md` | 51,778 | `b113b1e9188e608f98d5f47957597d97869fb4527667b1ca1d349405a1c356da` |
| `ABSTRACT.txt` | 409 | `4105029358df5de749821ef0f6644bcff3cce01126fdf8107e3a64c45668e495` |

`ABSTRACT.txt`: 1 line, Italian, names VOL.8, no ASCII double quotes. No SHA/size mismatch — no issue here.

## 2. Gates re-run independently

| Gate | Result |
|---|---|
| `run.py` re-run (scratch copy) | rc=0, zero warnings; flow ends match builder exactly (P8-keys 2532/2560, TOTAL 150, MODEL 99). Log: `run-ind.log` |
| Freeze reproduction (my re-run SVGs vs shipped SVGs) | **8/8 byte-identical**. Logs: `repro-svg.sha256`, `freeze-ind.log` |
| `tools/p8.py compare` core vs edition P8 | rc=0, **EXTRA_ONLY, missing=[], extra=[41], keydiff=[150]**. Log: `p8-compare-ind.log/json` |
| P8 extract | **75/150 noted**. Log: `p8-extract-ind.log/json` |
| `pdftotext` print vs web | **Byte-identical, 46,555 B** (plain; 101,617 B with `-layout`, also identical). Files: `print.txt`, `web.txt` |
| `tools/freeze.py diff` core vs edition | rc=0; every added/removed string is explanation-layer / furniture / P8 key-note translation. Added CJK is only U+3000 ideographic spaces (9 total, 1–2/page). Log: `freeze-diff-ind.log/json`, `freeze-strings-ind.txt` |
| `.text.md` diff vs core | **408 changed lines, all reviewed** — every change is furniture, gloss, instruction, type name, or registry note; no article paragraph, stem, key, caption, chart figure, or model-text line changed. File: `diff-core-vs-it.txt` |
| `tools/occlusion_audit.py` | Selftest OK, **0 flags on edition, 0 NEW vs core**. Log: `occlusion-ind.log/json` |
| Three-way key check (a) registry vs core | **149/150 keys identical**; only Q150 differs (translated open-question label). Type diffs are all expected Italian type-name translations. Logs: `dump-reg-it-ind.log`, `dump-reg-core-ind.log`, `registry-it-ind.json`, `registry-core-ind.json` |
| Three-way key check (b) registry vs P8-SVG printed keys | **150/150 exact** (my own para-aware SVG parse v3: 4 columns x=88/538.5/989/1439.5, sequential scan for `N. ` markers). Logs: `parse_p8_ind3.py/log`, `printed-keys-ind.json`. Builder's claim verified: the naive PDF-text parse glues page-group headers to adjacent entries and yields only 133/150 (missing group-first entries 1, 11, 28, 46, 64, 82, 88, 100, 112, e.g. `b (brina b) — PAGINA 3 — 28. D`); it is not usable, the para-aware SVG parse is the correct one |
| Three-way key check (c) key-in-article | 31 Complete-the-sentence keys checked, **0 missing**. Numbering continuous 1–150. Counts match KIT: by page 10/17/18/18/18/18/12/39; A2 58 / B1 68 / B2 24 |
| P8 measurements (from SVG, confirmed visually) | Min font **15.0 units = 11.25 pt**; **max answer baseline y=2558.78**; footer hline y=2596 → **37.2 px clean gap**. Confirmed on P8 bottom crop `/tmp/p8-answers-bottom.png` |
| TO-FILL T1–T6 | Each exactly once, verbatim, boxed, unfilled |
| Residue scan | No `Note: ` / `Page N of 8` English residue; `Pagina N di 8` once per page. Raw-SVG `W51` hits are base64 image noise; `cover` hits are the English verb "covers" in target content. VOL.8/VOL.9 mentions are legitimate reader-facing issue references |
| Model text | Byte-identical to core. Naive split count 101 words vs builder's MODEL 99 — the difference is two standalone em-dash tokens; consistent with the builder's counter, not an issue. H WRITING says 80–100 words |
| F-MAIL | P7 Readers' Corner promise + disclosure in Italian; example-letter body stays English, signed "— A reader, somewhere in the world." — no reader letter invented |
| Politics | No international politics in content (Australia ban / Woolworths / Bank of England are domestic stories for their countries; target is English) |

## 3. Visual inspection — all 8 cards viewed at full scale

- **P1–P6: clean.** No overflow, overlap, cut-off, or footer intrusion.
- **P7: Issue 1** (see §6).
- **P8: clean.** Battery Q112–150, model text, ANSWERS block, footer gap confirmed visually.

## 4. Fact-check against live sources (all verified 2026-12-07)

**Weekdays via `date -d` (Europe/London), all match the edition:** Dec 6 2026 Sunday; Dec 7 Monday; Dec 10 Thursday; Dec 13 Sunday; Dec 16 Wednesday; Dec 17 Thursday; Dec 18 Friday; Dec 19 Saturday; Dec 20 Sunday; Dec 21 Monday; Dec 24 Thursday; Dec 25 Friday; Nov 19 Thursday; Dec 1 Tuesday; Jan 5 2027 Tuesday; Jan 6 2027 Wednesday. (Dec 5 2026 is Saturday — Ireland–Poland match day.)

**Figures, names and dates, each checked against live sources:**
- **Man City:** guilty 114/115, 958-page verdict published Sun Dec 6, 2009–2018, >£900m inflated, ~£830m disguised Abu Dhabi sponsorship, Pearce/Soriano misled commission, Al Mubarak sanctioned scheme, Sheikh Mansour unaware, appeal lodged Oct 1, heard shortly / decision 2027. ("40 to 50 points deduction" is hedged in the paper as "Reports talk of" — not directly confirmed, but hedged.)
- **Woolworths:** disclosed Fri Dec 4, ~14M records, names/DOB/addresses/emails/phones/Everyday Rewards numbers, no card/bank/passwords, NZ unaffected, app/website restricted, dark-web seller 'KrimCo' 10.3M records, sample published Dec 7 unverified.
- **Buffett:** died peacefully Tue Dec 1 aged 96, Greg Abel CEO since Jan 1 2026, chairman Sept 2026 (Howard Buffett), Abel from Edmonton, fortune ~$150–160B to foundations, "Oracle of Omaha", textile-mill origin.
- **GTA VI:** launched Thu Nov 19 2026, $3.79B day-one retail sales (Take-Two, announced Nov 20), 32.5M units pre-release, Metacritic 99, PS5/Xbox, Leonida, 53M copies / $4.7B first week (Alinea).
- **Australia under-16 ban:** law took effect Dec 10 2025, first anniversary Dec 10 2026; Meta removed 1,536,000 (1,059,000 Instagram + 477,000 Facebook), announced Sun Dec 6; 750,000 reported end-June 2026; eSafety July study 81% still using ≥1 restricted platform in March 2026, down from ~86%. A$99m is the *proposed doubled* maximum (current A$49.5m) — arithmetic consistent.
- **Bank of England:** Bank Rate 4.00% raised from 3.75% Nov 5, 8–1 vote, first rise in >3 years; decision Thu Dec 17 at 12 noon; markets ~80% chance of rise to 4.25%; Reuters poll 64 of 65 expect hold until February. Paper says "about 75%" — core round 3 adjudicated it a fair approximation; Q84's options (25/64/75%) make C correct regardless. Energy price cap +26% from January confirmed (Ofgem).
- **Strictly:** final Sat Dec 19 6:30pm BBC One; semi Sat Dec 12 (two dances each, results Sun Dec 13); Christmas special Fri Dec 25 5:20pm; hosts Emma Willis, Josh Widdicombe, Johannes Radebe (first three-host series); judges Ballas, Revel Horwood, Mabuse, Du Beke; Glitterball by public vote.
- **SPOTY:** six shortlist — Amy Hunt, Harry Kane, Josh Kerr, Luke Littler, Rory McIlroy, Matt Weston; winner Sun Dec 13 live from Salford (MediaCityUK), 5:45–7:15pm, hosts Logan/Scott/Balding.
- **Ashes:** 3rd Test starts Wed Dec 17 Adelaide; Australia lead 2–0 after eight-wicket wins in Perth and Brisbane; draw keeps Ashes; Cummins returns after back injury; England's one change is Josh Tongue in for Gus Atkinson. (See observation in §5 on the Wood sentence.)
- **Alex Dunne:** 2026 F2 champion, Abu Dhabi feature race Sun Dec 6; rival Nikola Tsolov crashed out on lap 1 (collision with Mari Boya at Turn 1); Dunne is Ireland's first F2 champion.
- **Ireland women:** beat Poland 2–0 Sat Dec 5 (Patten 44, Murphy 68), 3–0 on aggregate, qualified for 2027 Women's World Cup in Brazil.
- **Ciara Mageean:** died Sun Nov 1 2026 aged 34, European 1500m champion (Rome 2024); "died last month" is correct from a Dec 7 issue.
- **Euro 2028 draw:** Sun Dec 6, Belfast; Group B — loser of Spain/France, Republic of Ireland, North Macedonia, Armenia.
- **I'm a Celebrity:** final Mon Dec 7, 9pm ITV1; finalists Wayne Rooney, Chloe Burrows, Leigh Francis; Rooney favourite "about 1 to 10" (William Hill 1/10).
- **World Darts Championship:** starts Fri Dec 11 at Alexandra Palace (Great Hall), Littler defending vs Christian Kist, 128 players, £5M fund / £1M winner, final Sun Jan 3, ~180,000 total attendance; first round runs to Sat Dec 19, second round starts Sun Dec 20.
- **Films:** Avengers: Doomsday UK Wed Dec 16, US Fri Dec 18; Dune: Part Three Fri Dec 18; previews Tue Dec 15 (IMAX 70mm); Robert Downey Jr. as Doctor Doom; Villeneuve adapts Dune Messiah; Fantastic Four and X-Men in Doomsday.
- **Christmas Number One:** 75th, counting week Fri Dec 18–Thu Dec 24 11:59pm, winner announced Christmas Day Fri Dec 25, BBC Radio 1 The Official Chart with Jack Saunders 1–3pm, first Christmas Day reveal since 2020, Wham! No.1 2023/2024, Kylie last year.
- **Schools:** England/Wales break up Fri Dec 18, back Mon Jan 4; Scotland back Tue Jan 5 (Glasgow/North Lanarkshire) or Wed Jan 6 (Edinburgh); Northern Ireland closure Mon Dec 21–Fri Jan 1.
- **Solstice:** Mon Dec 21, 20:50 UTC; London 7h 49–50m daylight (<8h), sunset ~3:53pm, earliest sunset ~3:51pm around Dec 12.
- **Premier League:** table after 14 games — Arsenal 31, Manchester City 27, Liverpool 25 (exact match, multiple sources). Matchweek 16 Sat Dec 19–Mon Dec 21; Liverpool v Tottenham Sat Dec 19 5:30pm; Arsenal v Manchester United Sun Dec 20 4:30pm.
- **Energy:** price cap +26% from Jan 1 2027, typical bill £1,723 → £2,166 (+£443); Government £100 payment to ~20M households in England (bands A–D), payments start Jan 4 2027; Citizens Advice: £100 covers "less than two weeks' worth of energy usage for most households this winter" (press release, 23 Nov 2026).

No factual error found in the target content or in the Italian explanation layer.

## 5. Adjudications verified (all hold)

- **extra=[41]:** Italian `tormentone c` = 12 chars, so it prints; core `catchphrase c` = 13, so it does not. Arithmetic confirmed; acceptance stands.
- **keydiff=[150]:** translated Q150 open-question label, identical to the W50 en-it precedent (`2026-w50-en-it.text.md` line 1333). Acceptance stands.
- **Q58 `punteggio b` = 11 chars; Q106 `would + verb` = 12 chars** — both present and correct in the final build (the build-3 gate-driven fix holds).
- **Q71 key `accounts` unchanged; Q80 has no "still"** — both verified.
- **"24 key notes shortened in build 2 (454 chars)":** not independently re-derivable from surviving artifacts (no list in `build2.log`; shortening was via map.json edits). The product invariant it was meant to achieve IS verified (p8 compare missing=[] / extra=[41] only; all 32 notes ≤12 chars print, none hidden leaks). Noted as an unverifiable process claim, not a product defect.
- **P6 note "The six results above will be filled in before printing":** resolved — "six results" is the six TO-FILL boxes (T1–T6), all of which appear earlier in reading order than the note; adjudicated in core `proofread-round3.md` line 28. Not an issue, despite the READ THE CHART box listing seven items.
- **Observation (not an issue, not counted):** the Ashes sentence "England have made one change: Josh Tongue comes in, and Mark Wood is out with a knee injury." Its literal claims are all true (one XI change; Tongue in for Atkinson; Wood out of the series with a left-knee injury recurrence), but the juxtaposition can be read as Tongue replacing Wood, which is not the case. It is core text, passed core round 3 FINAL, and not literally false; I do not raise it as a defect.

## 6. Issues

### Issue 1 (blocking) — P7: 8th golden sentence has no attribution under it; its attribution is a stray fragment at the top of the drills column

**Evidence:**
- `svg/p7-lang.svg`: the 8th golden sentence `“The race is open — and the songs are already playing.”` sits in the middle column (x=538.5) at y=2509.92–2543.29, with **no attribution line below it**. The other 7 golden sentences each have `—— From page N of this issue.` directly underneath.
- `svg/p7-lang.svg`: the missing attribution `—— From page 3 of this issue.` appears as a **stray fragment at x=989.0, y=219.0** — the top of the drills column, floating alone above `THE DRILLS`. Full count on P7: 7 attributions in the middle column (x=538.5, y=1618.78–2457.82) + 1 stray at x=989.0, y=219.0.
- `svg/p7-lang.svg` vs `core-en/svg/p7-lang.svg`: core P7 has all 8 attributions in the middle column, the last at y=2532.21. The Italian column runs ~65 px longer than core, so the 8th attribution flowed past the column bottom and the flow engine placed it at the top of the next column.
- `2026-w51-en-it.text.md:865-867`: the quote (line 865) and its attribution (line 867, `—— From page 3 of this issue.`) are both present in the text export — the text layer is right, the rendered P7 is wrong.
- Confirmed visually on full-scale crops `/tmp/p7-drills-top.png` and `/tmp/p7-golden-bottom.png`.
- The occlusion audit (0 flags) and freeze diff cannot catch this displacement; only visual checks catch it. The builder's self-proofread (`proofread-round1.md`, 0 defects) missed it.

**Fix required:** shorten/reflow the P7 golden-sentences column so the 8th attribution stays with its quote in the middle column (and remove the stray fragment above THE DRILLS), then re-render P7 and re-proofread the full round per SOP §8 rule 4.

## 7. Limitations (stated honestly, not issues)

- **No render.py re-execution:** the render lock was held by agent `fix-zh-tw-nl-dec07` (pid 54603, started 2026-12-07T17:29:40Z) at the time of this proofread, so PNG/PDF reproducibility was not re-run. The listed gates (run.py, freeze, p8, occlusion, pdftotext, three-way) were all re-run; SVG reproduction is 8/8 byte-identical and PDF extracted text matches the SVGs.
- **Git state:** `git status` in `weekly-git` shows `production/2026-w51/core-en/` and `production/2026-w51/2026-w51-en-it/` as untracked (`??`) — pre-existing state. I made no modifications to any edition source file; this report file is the only file I wrote in the edition dir, as ordered by the task.

## 8. Summary

One blocking defect, on P7 only. Everything else in this round passes: all four SHAs/sizes match the builder's claims exactly; all re-run gates pass (run.py rc=0, freeze 8/8, p8 compare EXTRA_ONLY with missing=[] / extra=[41] / keydiff=[150], extract 75/150, pdftotext print vs web byte-identical, occlusion 0 flags, three-way key check 149/150 + 150/150 + 0 missing); all dates, figures and names fact-checked against live sources with no errors; P1–P6 and P8 visually clean.

**Verdict: NOT FINAL — 1 issue.**
