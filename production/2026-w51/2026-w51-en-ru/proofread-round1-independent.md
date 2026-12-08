# Proofread — Round 1 (independent) — Lucerna Weekly W51, edition 2026-w51-en-ru (VOL.8)

- **Edition:** 2026-w51-en-ru — English target text, Russian reader explanations
- **Proofreader:** independent round 1; did not build this edition and did not do the builder's self-proofread
- **Date of proofread:** 2026-12-07 (press time; all fact checks re-run against fresh web search on this date)
- **Files checked (rendered product, not just sources):**

| File | Size | SHA-256 (measured on disk) |
|---|---|---|
| `The-Lucerna-VOL8-en-ru.pdf` (print) | 16,788,895 B | `d48998069ebc8b8f9521d80962a7ea33618b92c271d9301b48841e152daf7309` ✓ |
| `The-Lucerna-VOL8-en-ru.web.pdf` (web) | 1,950,736 B | `8be07072c3ddc6e5f9647c7efe2f909cf3ad3731ddc6708a8f83d073100c69c8` ✓ |
| `2026-w51-en-ru.text.md` | 57,951 B | `7cda94089a6d6552f1626ba770c3d2aada7ea04cbb3e0d8237062966db002787` ✓ |
| `ABSTRACT.txt` (Russian) | 566 B | `8516c63887003bc15466eda94a6ed4abb4639a9f1aeae49792de91ec57ee8491` ✓ |

  All four match the claimed values exactly. Core reference for comparison: `production/2026-w51/core-en/` — **note: the core on disk is mid-fix (build 6 in progress)**, so its text already carries partial fixes and is not the baseline this edition was built from. Where a core comparison depends on the baseline, this is stated.
- **Method:** full fresh round from scratch on the RENDERED product — read the text export end to end, viewed all 8 rendered page cards, re-ran every gate myself in a scratch copy (never `run.py` in the edition dir), re-measured the P8 baseline and the Latin↔Cyrillic junction gaps on the PNG cards, parsed the printed P8 keys from the rendered PDF, and re-verified every dated/factual claim against fresh 2026-12-07 web search. Builder and core-proofreader claims were not taken on trust. Scratch: `hidden_files/w51/scratch-proof-en-ru-dec07/` (build copy, freeze outputs, gap measurements, crops).
- **Scope note:** the three known en-core errors (E1/E2/E3) are reported in a separate section at the end and do **not** count toward the verdict, per the task instruction. The verdict below is on everything else.

## 1. Gates — all re-run by me, all green

- **run.py (scratch copy):** TOTAL 150, MODEL 99 words, no FLOW OVERFLOW / HEAD TOO WIDE. By page 10/17/18/18/18/18/12/39; A2 58 / B1 68 / B2 24. Reproduced SVGs byte-identical to the shipped edition SVGs (all 8 hashes match the KIT freeze values — no write-through into the edition dir; final hash check after all work: all 8 still match).
- **freeze.py baseline:** 8/8 SVGs byte-identical, core integrity unchanged.
- **freeze.py diff (core → edition):** +9 CJK chars, all U+3000 (separators); added Latin 151 (KIT said 148 — the difference is the core on disk having moved to build 6, not an edition defect). Removed strings adjudicated: all English furniture / instructions / captions / notes replaced by Russian (e.g. "Page 1 of 8" → "Страница 1 из 8", "Note:" → "Прим.:"); no target article text removed. One removed P4 fragment ("Atkinson. Mark Wood is out of the") is a reflow fragment of the E2 sentence reflecting the core's mid-fix state.
- **p8.py extract --total 150:** noted set 74/150. **p8.py compare --total 150: CLEAN**, missing=[], extra=0, keydiff=[]. (Note: `p8.py compare` without `--total 150` exits rc=2 — a tool quirk, not a gate failure.)
- **occlusion_audit.py:** selftest OK (all 6 planted classes fired), **0 flags**.
- **boxtitle_check.py:** **0 DEFECT** (22 titles, 355 body lines).
- **spill_sweep.py:** **0 SPILL**, 201 OBSERVE.
- **Print vs web extracted text:** byte-identical (105,159 B with `-layout`; 51,029 B raw). Web PDF carries a real text layer.
- **checks.py:** does **not** exist in core-en, en-ru, or `tools/` — reported as absent, not claimed as a pass.

## 2. Three-way key check (my own script)

- **(a) Edition registry vs core registry:** 150/150 match (page, level, key).
- **(b) Printed keys vs registry:** 150/150 verbatim. Note on method: a first pass using `pdftotext -layout` parsed only 131/150 — the `-layout` reader interleaves the P8 answer columns and glues 19 keys to the `— Страница N —` separator lines. Re-running the check on raw-mode `pdftotext` output with the separator lines stripped finds all 150 `N. <key>` strings verbatim. The 131/150 was a parser artifact, not a print defect.
- **(c) Key-in-article:** all Complete-the-sentence key words appear in the article text, 150 checked, 0 missing.
- **Q150:** key kept in English ("open question — see the writing box; model text in the box"), note in Russian. Correct.

## 3. P8 last baseline — measured on the rendered card

- Last printed key baseline on the P8 card: **y = 2558.78** (SVG: last answer texts "December 15.", "£2 166) · 87. D (…", at y=2558.78; footer text at y=2624). PNG cross-check: lowest ink row above the footer band is y=2560, consistent with a 2558.78 baseline.
- Guide is 2560: **inside the guide**. Identical to the core's own P8 last baseline (2558.78). The flow cursor (y=2512) is not the baseline and was not used.

## 4. D2 watch — Latin↔Cyrillic junction gaps (measured on the rendered cards)

- **The edition does NOT carry the ko D2 fix.** `svglib.py` in en-ru is byte-identical to core-en's: only the older D1 fix (leading-space handling) plus the 2026-11-11 fix2. The ko core's `Page.text()` advances trailing-space runs by **unkerned** width (sum of per-char advances), because CairoSVG strips trailing whitespace and draws without the raqm kerning PIL measured; this edition still advances by kerned width.
- **Measurement (my own script, corrected):** 155 Latin↔Cyrillic junctions measured on the PNG cards. True ink gaps: minimum **1 px at 5 junctions**, 8 at 2 px, the rest ≥ 3 px (normal spaces 4–9 px).
- **Correction to the builder's numbers:** the builder's script reported 11 junctions at 0–1 px. The 0 px readings are a **measurement artifact**, not real gaps: the Noto Sans CJK "→" glyph has a negative left bearing (its ink starts 1–5 px left of its x-origin), and the builder's L/R scan anchors at the boundary x, so it mistakes the arrow's own ink for the left glyph's ink and reports 0. Re-measuring as the empty run between the two ink masses gives true gaps of 2–3 px at those 9 arrow junctions. I verified this with pixel-column profiles (e.g. Q98 "(die→": 3 empty columns between the "e" ink and the "→" ink) and 5× crops.
- **The 5 true 1 px junctions** (all P8 answer-key notes, 15 pt; `cards/p8-test.png` + `svg/p8-test.svg`):
  - Q60, y=2195.3, bx=690.5 — "(win → won)"
  - Q18, y=2299.0, bx=319.4 — "(go → will go)"
  - Q37, y=2461.3, bx=457.2 — "(be → is)"
  - Q146, y=2407.0, bx=1634.5 — "(start = фильм начинается)"
  - Q149, y=2446.0, bx=1606.5 — "(tonight = сегодня вечером)"
- **Adjudication:** the space advance **is present in the layout** at all five (next run x = previous run x + kerned width including the ~3.7-unit space; verified geometrically for all 11 tight junctions — the shortfall is the kerned-vs-unkerned difference of 1.5–4.4 units at 15 pt plus the right glyph's small/negative left bearing). The glyphs do **not** touch — there is one white pixel column between the ink masses — and no word is misread (the tokens are a symbol/Cyrillic vs Latin, unambiguous). The task's D2 bar is "glyph-touching or 0-gap"; measured correctly, there is **no 0-gap junction and no touching** in this edition. The core renders the identical 9 "(word →" junctions with the same mechanism and magnitude, and its round-3 independent proofread (which did not measure gaps) gave FINAL.
- **Observation (not counted as an issue):** at 15 pt the missing D2 fix shrinks these five spaces to a hairline that is not visible at print size — the reader sees "win→", "go→", "be→", "=фильм", "=сегодня" as joined tokens. **Recommendation:** apply the ko D2 fix (trailing-space runs advance by unkerned width) to `svglib.py` before the cascade re-render that clears E1–E3, then re-measure; the fix is proven in the ko core and is a pipeline change, not an edition-content fix, so it does not block this edition's verdict.

## 5. Visual check — all 8 cards viewed

Each card viewed in full. Layout is clean throughout: no flow fragment in the wrong column, no overlap, no truncated text, no missing image, no orphaned heading. Per-page notes:

- **P1 (front):** Masthead, VOL.8, week Dec 14–20, 2026. "GUILTY ON 114 CHARGES!" City article in 3 columns; TO-FILL T1 (jungle) and T2 (SPOTY) boxes present; "THREE FINALS, TWELVE DAYS" (F1 fix present); Wembley 1924 photo with Russian caption; Searches of the Week; In This Issue; Lightning Quiz Q7–10; footer "Страница 1 из 8".
- **P2 (life):** Schools article; weather box verbatim from core (see §7); Mill Stream Amersham image with Russian caption; DID YOU KNOW?; AND YOU? (Russian question); SAY IT phrase box; exercises A–D (Q11–27). Q21 "Mon, Dec 21" for the solstice — Dec 21 is a Monday (verified with `date -d`).
- **P3 (culture):** Two Films article; TO-FILL T3 (Strictly) box; Rialto 1923 photo; COMING SOON / THE CINEMA / FIVE SENTENCES boxes; exercises A (28–33), B, C (38–41), D (42–45). The E1 errors are visible in the lede and closing (see known-errors section); the THE CINEMA box itself states the dates correctly with no "three days" claim.
- **P4 (sport):** Ashes article; TO-FILL T4 (third Test) and T5 (Matchweek 16) boxes; WHY ADELAIDE? box (carries E3); Ashes urn 1924 collage; MATCHWEEK 16 box (Sat Dec 19 Liverpool–Tottenham 17:30; Sun Dec 20 Arsenal–Man Utd 16:30; table Arsenal 31, Man City 27, Liverpool 25); exercises A (46–51), B (52–54), C (56–59), D (60–63). Q49's "3–0" distractor is the aggregate, deliberate per core round 3.
- **P5 (youth):** Australia ban + GTA VI + darts articles; Alexandra Palace photo (Mark Crombie) with Russian caption; THE BAN IN NUMBERS box; exercises A (64–69), B (70–73), C (74–77), D (78–81). Q80 key reads "are going online" — F2 fix present.
- **P6 (deep):** Woolworths breach + Bank of England + energy + Buffett; TO-FILL T6 (Bank) box; READ THE CHART box; note on numbers ("figures as published in December 2026… six results will be filled in"); exercises A (82–87), B (88–93), C (94–99).
- **P7 (lang):** WORDS (verdict, breach), GRAMMAR (have done, two tenses, passive, if + would), GOLDEN SENTENCES (all 8, with page attributions — P3's carries E1), THE DRILLS (Q100–107, Q102 stem carries E1), ERROR CLINIC (Q108–111), THE TOOLBOX, READERS' CORNER + AN EXAMPLE LETTER (editor-written, disclosed — see §7), NEXT WEEK VOL.9 (solstice Mon, Christmas Day Fri, Harry Potter Dec 25, darts final Sun Jan 3 — all verified); Samuel Johnson portrait (Reynolds 1772).
- **P8 (test):** CLOZE (Maya story, Q112–119), MULTIPLE CHOICE (Q120–132), READING (Tom story), SENTENCES (Q133–136), PARAPHRASE (Q137–140), WORDS (Q141–144: verdict=c, breach=a, draw=d, urn=b), DIALOGUE (Q145–149), WRITING Q150 with MODEL text (99 words), Library of Congress reading-room photo, ANSWERS block with all 150 keys + Russian notes grouped by page (Страница 1–8).

## 6. Facts — fresh-checked against 2026-12-07 sources

Every target-article fact re-checked; all check out except E1–E3 (separate section). Headline results:

- **Man City:** guilty 114 of 115, 958-page verdict published Sun Dec 6, £830.69m disguised sponsorship, "more than £900m" inflated revenues/reduced costs, 40–50 point deduction report (late Oct), appeal lodged Oct 1, decision expected 2027, no sanctions yet; owner Sheikh Mansour found not to have known; Khaldoon/Soriano/Pearce found to have misled.
- **Strictly:** final Sat Dec 19, 6:30pm BBC One; semi Sat Dec 12; hosts Emma Willis, Josh Widdicombe, Johannes Radebe; judges Ballas, Revel Horwood, Mabuse, Du Beke; Christmas special Fri Dec 25, 5:20pm.
- **I'm a Celebrity:** final Mon Dec 7, 9pm ITV1; finalists Wayne Rooney, Chloe Burrows, Leigh Francis; Rooney 1/10 biggest-ever favourite; no cash prize.
- **SPOTY:** shortlist Mon Dec 7, six names Amy Hunt, Harry Kane, Josh Kerr, Luke Littler, Rory McIlroy, Matt Weston; winner Sun Dec 13 live from Salford.
- **Woolworths:** breach disclosed Fri Dec 4, ~14m records (names, DOB, addresses, emails, phones, Everyday Rewards numbers; no cards/bank/passwords/IDs); Everyday Rewards app/website restricted; dark-web seller claims 10.3m, sample published Dec 7, unverified. "Customers in New Zealand are not affected" accepted (database framed as Australian records).
- **Bank of England:** decision Thu Dec 17, 12 noon; Bank Rate 4%, raised from 3.75% Nov 5 by 8–1, first rise in >3 years; Reuters poll 64 of 65 expect hold until February; markets ~80% for a Dec hike — the edition's chart says "about 75%", hedged with "about", accepted. November CPI out Wed Dec 16.
- **Energy:** price cap +26% from Jan 1, 2027; typical bill £1,723 → £2,166 (+£443); £100 to ~20m households in England from Jan 4; Citizens Advice: £100 covers less than two weeks' winter energy use.
- **Buffett:** died peacefully Tue Dec 1, aged 96; Abel CEO since Jan 1, 2026; Howard Buffett chairman from Sept 18, 2026, Warren chairman emeritus; fortune to charitable foundations; Berkshire ~$1T; Abel from Edmonton.
- **GTA VI:** launched Thu Nov 19 on PS5/Xbox; 32.5m units pre-release; $3.79bn day-one retail sales (Take-Two 8-K Nov 20); Metacritic 99; biggest entertainment launch in history; "one research firm" estimate ~53m copies / $4.7bn first week (Nov 27) — correctly attributed.
- **Australia under-16 ban:** anniversary Thu Dec 10; Meta removed 1,536,000 accounts (1,059,000 Instagram + 477,000 Facebook) per Dec 6 update, up from 750,000+ (Aug update, through June 30); eSafety July survey: 81% of under-16s still using at least one platform, down from 86%. "Proposed doubling … to A$99 million" supported (legislation introduced to double to A$99m; the A$109.2m figure elsewhere attaches to a different penalty stream).
- **Darts:** World Championship Dec 11–Jan 3, Great Hall first time, ~180,000 fans expected, £5m fund, £1m winner, Littler vs Kist opener, R1 ends Sat Dec 19, R2 starts Sun Dec 20, final Sun Jan 3.
- **Ireland:** women beat Poland 2–0 Sat Dec 5, 3–0 aggregate, qualify for 2027 Women's World Cup in Brazil; Ciara Mageean died Nov 2026; Alex Dunne first Irish F2 champion in Abu Dhabi, rival Tsolov crashed at turn one; Euro 2028 draw Sun Dec 6 Belfast, Group B = loser Spain/France, Republic of Ireland, North Macedonia, Armenia.
- **Premier League:** after 14 games Arsenal 31, Man City 27, Liverpool 25; Matchweek 16 Sat Dec 19–Mon Dec 21; Liverpool–Tottenham Sat 17:30; Arsenal–Man Utd Sun 16:30; Chelsea–Aston Villa Mon Dec 21 20:00.
- **Christmas Number One:** 75th; counting week Fri Dec 18–Thu Dec 24, 11:59pm; announced Christmas Day on BBC Radio 1, 1–3pm; first Christmas Day reveal since 2020; Wham! "Last Christmas" No. 1 in 2023 and 2024; Kylie Minogue last year's winner (XMAS); contenders (Olivia Rodrigo "take me home (4 christmas)", Elton John & CMAT "Step Into Christmas", James Blunt "Another Year", Lana Del Rey "Calico Christmas") all match Official Charts.
- **Dune previews** Tue Dec 15, 6pm (IMAX 70mm insider screenings). **Harry Potter** HBO series premieres Christmas Day Dec 25, first two episodes. **UK school dates:** break up Fri Dec 18, back Mon Jan 4; NI Dec 21–Jan 1; Scotland back Tue Jan 5 / Wed Jan 6. **"THREE FINALS, TWELVE DAYS":** Dec 7 → Dec 19 = 12 days, correct.
- **P2 Met Office outlook (soft claim, now fresh-verified):** Met Office, Nov 30, 2026 — "A mild, wet and windy start to December is expected across the UK" — matches the edition's "December starts mild, wet and windy". "First cold snap of December" (weekend Dec 5–6, frost, snow in places) is consistent with the Met Office's midweek turn to colder, frosty conditions and snow over the Scottish mountains.
- **Adelaide 50,000 (soft claim, now fresh-verified):** Adelaide Oval capacity ~53,500; day-one crowd 56,000 and day-three crowd 53,696 reported; "Fifty thousand fans are expected" is a fair round expectation.
- **Weekday re-checks (`date -d`, Europe/London):** Dec 16 Wed, Dec 18 Fri, Dec 17 Thu, Dec 21 Mon, Dec 7 Mon, Dec 13 Sun, Dec 19 Sat, Dec 15 Tue, Dec 4 Fri, Dec 8 Tue — all as printed.
- **P2 D matching exercise:** resolved, not a defect — 4 terms × 4 definitions, keys 24–27 = c/d/a/b, all correct (the text export's ordering made it look like 5 terms).
- **Russian explanation layer spot-checked and correct:** glosses for verdict/guilty, break up/market/solstice, blockbuster/preview/race, urn/draw/aggregate, ban/account/comply, breach/database/dark web, P7 words + grammar boxes (present perfect / past simple / passive / second conditional), P8 answer notes, P7 Readers' Corner + example-letter disclosure.

## 7. Confirmations (all verified)

- **TO-FILL ×6 verbatim from core:** T1 jungle (text.md line 53), T2 SPOTY (line 47), T3 Strictly (line 341), T4 third Test (line 455), T5 Matchweek 16 (line 463), T6 Bank (line 677) — identical wording to the core, boxed, nothing stated as fact.
- **Ex. 71 key unchanged:** "accounts" (text.md line 1185; printed key 71 = "accounts").
- **P2 weather box verbatim:** text.md line 197 == core line 195, word for word; no invented temperatures ("several degrees above average", no numbers).
- **F-MAIL / Readers' Corner:** editor's example + disclosure carried over (text.md lines 911–919; core lines 909–917) — Russian framing translated, the example letter verbatim in English, no reader letter invented.
- **Russian footer + `Страница N из 8` on all 8 pages:** confirmed in the print PDF text ("Страница 1 из 8" … "Страница 8 из 8", in order) and in the P8 SVG (footer texts at y=2624).
- **No CJK except U+3000 separators:** text.md 0 CJK ideographs, 59× U+3000; all 8 SVGs 0 CJK ideographs except the moth logo "三色蛾" in p1-front.svg — shared furniture, also present in core p1. ABSTRACT.txt 0 CJK.
- **ABSTRACT.txt is Russian practice framing:** themes + "150 упражнений по английскому по темам этой недели для уровней A2–B2, с пояснениями на русском и ответами на странице 8" — correct, and it carries no E1 occurrence (see below).

## 8. Notes (verified, not issues)

- **"Defending champion Luke Littler opened the first night against Christian Kist" (P5):** pairing is from the Nov 30 draw and tradition says the defending champion headlines opening night; sources say "expected", the paper states it flatly. Reasonable, not a defect.
- **"About 75%" market pricing (P6 chart + Q84):** fresh readings at press time ran 77.7% (Dec 5) to "more than 80%" (Reuters via FT). A moving market-implied probability, hedged with "about", and Q84's options (25%/64%/75%) make 75% the unambiguous intended key. Not an issue.
- **3rd Test outcome now known:** the Test has since been played (Australia won by 82 runs, retained the Ashes). The paper went to press Dec 7 and correctly leaves the result TO-FILL (T4) — correct handling at press time, not a defect.
- **D2 observation:** see §4 — five 1 px junctions, space advance present, no touching; pipeline fix recommended for the cascade re-render, not counted as an issue.

## En core errors (known, cascade pending)

These three errors come from the en core and are already flagged; they are reported here with fresh verification and exact locations in **this** edition, and are **not** counted in the verdict. The cascade + a further re-proof clears them afterwards.

### E1 — "three days" (4 occurrences in this edition)

**Fresh verification:** Avengers: Doomsday opens UK **Wed Dec 16**; Dune: Part Three opens UK **Fri Dec 18** — **two** days apart (Radio Times, Screen Daily). Weekdays re-checked with `date -d` (Europe/London): Dec 16 Wed, Dec 18 Fri. "Three days" is wrong in every occurrence.

1. `2026-w51-en-ru.text.md:335` — P3 lede: "Two of the biggest films of the year open **three days apart**." Also present in the rendered P3 card (`cards/p3-culture.png`, `svg/p3-culture.svg`).
   **Fix:** "open **two days apart**."
2. `2026-w51-en-ru.text.md:335` — P3 closing (same line, second occurrence): "**Two films, three days** — and one very busy cinema." Also in the rendered P3 card.
   **Fix:** "**Two films, two days** — and one very busy cinema."
3. `2026-w51-en-ru.text.md:845` — P7 golden sentence: "“**Two films, three days** — and one very busy cinema.”" Also in the rendered P7 card (`svg/p7-lang.svg`).
   **Fix:** "“**Two films, two days** — and one very busy cinema.”"
4. `2026-w51-en-ru.text.md:877` — Q102 stem: "EXERCISE: “Two ___, **three days** — and one very busy cinema.”" Also in the rendered P7 card (THE DRILLS, Q102).
   **Fix:** "“Two ___, **two days** — and one very busy cinema.”" (Key 102 "films" is unaffected.)
- **ABSTRACT.txt: clean.** The Russian abstract does not mention the films' gap at all; it says "три финала за двенадцать дней" (the F1-fixed wording, correct). The fifth expected occurrence is **absent** in this edition — 4 occurrences, not 5.

### E2 — Tongue / Wood (1 occurrence)

- `2026-w51-en-ru.text.md:451` — P4 article: "England have made one change: **Josh Tongue comes in, and Mark Wood is out with a knee injury**." Also in the rendered P4 card (`cards/p4-sport.png`, `svg/p4-sport.svg`).
- **Fresh verification:** Tongue replaced **Gus Atkinson** (England's only change for the 3rd Test); Wood was already ruled out for the rest of the series after Perth (missed Brisbane; **Will Jacks** came in for Wood in the 2nd Test). Confirmed by multiple sources (ECB via IANS, TNT Sports, The Roar). The sentence as printed is wrong on both halves.
- **Fix:** "England have made one change: **Josh Tongue comes in for Gus Atkinson**. Mark Wood is still out — he was ruled out for the rest of the series after Perth." Note: the core on disk (mid-fix build 6, line 449) now reads "Josh Tongue comes in for Gus Atkinson. Mark Wood is out of the rest of the series with a knee injury." — that still presents Wood's absence as part of this change; the cascade fix should use the "still out / already ruled out" wording, not just swap the name.

### E3 — "under lights" (1 occurrence)

- `2026-w51-en-ru.text.md:469` — P4 WHY ADELAIDE? box: "The third Test is played **under lights** — and the evening session is the hardest time to bat." Also in the rendered P4 card (`svg/p4-sport.svg`, 1× "under lights").
- **Fresh verification:** the Dec 17–21, 2026 third Ashes Test at Adelaide Oval is a **day Test, red ball** — first ball 10:30am AEDT, all sessions in daylight. Cricket Australia: "Eight of Australia's past ten Tests in Adelaide have been played with a pink ball. This Ashes bout will be only the third time since 2015 that a red Kookaburra will be employed at the ground." The day-night Test of this series was the 2nd Test at the Gabba (Dec 4–8). The box as printed is wrong.
- **Fix:** "The third Test is a **day Test with a red ball** — play starts at 10:30 in the morning, and the whole day is played in daylight. Five days, one urn, everything to play for." (Drop the evening-session sentence.)

**Verdict: FINAL — 0 issues.**
