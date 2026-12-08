# Independent proofread — round 1 — 2026-w51-en-zh-tw

- **Edition:** 2026-w51-en-zh-tw (English target text, Traditional Chinese reader explanations), Lucerna Weekly VOL.8
- **Proofreader:** independent (fresh agent, round 1 per SOP §8). The builder's self-proofread (`proofread-round1.md`, claims CLEAN, 0 findings) was read but **not trusted** — every item below was re-verified independently on the rendered product (cards, PDFs, text export), not just on sources.
- **Date of proofread:** 2026-12-07 (all fresh fact-checks against 2026-12-07 sources).
- **Scope:** full SOP §8 round + the nine task items (P8 last baseline; keydiff=[150]; D2 watch; Traditional leakage; checks.py literals; full gates re-run; fresh target fact-check; all 8 cards viewed; confirmations).
- **Scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-en-zh-tw-dec07/` (run logs, freeze diffs, p8 extracts/compares, D2 crops, occlusion/checks logs).
- **Comparison baselines:** core-en (build 4 + post-build-4 source fixes for the two known errors; core PDFs still build-4) and sibling 2026-w51-en-zh-cn.

## 1. Product identity — SHAs measured on disk (not trusted from the builder)

| Product | Size | SHA-256 (measured) | Matches coordinator claim |
|---|---|---|---|
| `The-Lucerna-VOL8-en-zh-tw.pdf` (print) | 17,518,427 B | `1028d39efd08ac41147c8592e80c38a03ef3bc314defb6f7ead68ea1d5fff733` | yes |
| `The-Lucerna-VOL8-en-zh-tw.web.pdf` (web) | 2,127,078 B | `5c4307ef4edb8250735d16e0a33a7bdabd47567b9853992d194d7a40b5d01b90` | yes |
| `2026-w51-en-zh-tw.text.md` | 50,371 B | `123fb4dfdc9e962fb43f7bf62565381eb6d696b386b0aef9f41178cda1f9aaf3` | yes |
| `ABSTRACT.txt` | 338 B | `8c929b66769c69647c30b563e157fe1a89b777d251d26d27d147948d993d0ef9` | yes |

Both PDFs are 8 pages. ABSTRACT.txt is a single line (0 newlines), contains 0 ASCII `"`, uses practice framing, and contains `150` and `VOL.8`.

## 2. Gates re-run (all measured by me, 2026-12-07)

- **run.py** (scratch copy only, never in the edition dir): rc=0, zero warnings (grep for `overflow`/`too wide`/`warning` = 0), TOTAL 150, MODEL 99 words. MODEL word count by proper regex `[A-Za-z0-9]+…` = 99 (naive split gives 101 because of two standalone em-dash tokens) — within the 80–100 instruction; identical to the core model. Re-run SVGs are byte-identical to the edition SVGs; edition SVG hashes unchanged after the run (match `svg-sha256-before.txt` and the builder's `svg-sha256.txt`).
- **checks.py** (builder's, re-run): PASS — 8 golden sentences 2× each, badge 1, footer 8, forbidden `2026-w51`/`W51`/`TODO` 0, TO-FILL 6 = core 6, `cover` 2 = core 2, page lines 1 each (PAGELINE 1–8).
- **freeze.py diff vs build-4 core SVGs:** exactly reproduces the builder's numbers — added CJK 1,701 chars total (per page 138/164/129/118/122/132/310/588), 185 added Latin strings, explanation-layer only. **Vs current (fixed) core:** the ONLY additional differences are the two known en-core errors (P3 "open three days apart" vs "open two days apart"; P4 Tongue/Atkinson/Wood strings). Freeze baseline was NOT re-run against current core: core sources changed post-build-4 while shipped core SVGs are build-4, so a baseline re-run would fail on core-side state, not on this edition; build-4 SVGs preserved in `scratch-fix-core-en-dec07/svg-build4` were used instead.
- **p8.py** (with `--total 150`; without it the tool exits rc=2 — a tool quirk, not a gate failure): extract noted set 100/150, byte-identical to en-zh-cn's; compare vs core EXTRA_ONLY, missing=[], extra 26 `[1, 3, 4, 5, 7, 11, 12, 13, 14, 15, 19, 21, 31, 32, 33, 38, 41, 47, 49, 50, 52, 54, 64, 69, 89, 102]` (incl. [38, 41] match-set lefts), keydiff=[150]. Sibling en-zh-cn compare is IDENTICAL (same status, same extra 26, same keydiff=[150]). See §4 for adjudication.
- **Registry vs core:** 149/150 match, only Q150 differs. **SVG-level keys vs registry:** 150/150 present in the P8 SVG (my own whitespace-insensitive check). Levels A2 58 / B1 68 / B2 24; by page 10/17/18/18/18/18/12/39; types: 選擇題 45, 完成句子 33, 改寫 20, 詞語配對 20, 完形填空 8, 讀圖表 6, 補全金句 6, 對話 5, 改正錯誤 4, 條件句 1, 被動語態 1, 寫作 1. Three-way (b) pdftotext parse 142/150 with missing `[1, 11, 28, 46, 64, 82, 100, 112]` is a proven parse artifact (identical parse of core print gives the same list; page-separator/footer interleaving).
- **occlusion_audit.py:** 0 flags; selftest OK (all 6 planted classes fired).
- **boxtitle:** 0 DEFECT. **spill:** 0 SPILL.
- **pdftotext print vs web:** byte-identical with `-layout` (99,936 B each).

## 3. P8 last baseline (task item 1) — VERIFIED

Measured myself on the rendered P8 card (not the flow cursor): last answer baseline y=2558.78 (builder's 2558.8), last ink row 2561, footer rule y=2596, footer text baseline 2624 — **35 px clearance**. Identical in core and en-zh-cn (2558.78 / 2561). The flow cursor P8-keys 2571/2560 is the cursor, NOT the acceptance measure. No defect.

## 4. keydiff=[150] adjudication (task item 2) — VERIFIED, not a defect

- Q150's registry "key" is the writing exercise's explanation-layer label, which MUST be translated: the translated label `開放題——見寫作框；範文在框內` is present and correct (`text.md:1343`), and the printed P8 key matches the translated registry key.
- keydiff contains only 150; confirmed by my own p8 compare run.
- The en-zh-cn sibling has the identical keydiff=[150] (verified by running the sibling compare myself).
- The p8 compare extra 26 (incl. [38, 41] match-set lefts) is the same set in the sibling and is the expected explanation-layer extra set, not a missing-key defect: missing=[].

## 5. D2 watch (task item 3) — VERIFIED, no defect

My own re-scan with fresh code: 330 Latin↔CJK junctions; 30 read 0 px, 9 read 1 px, 60 read 2 px (builder claimed 59 at 2 px — a one-junction difference, immaterial). I viewed **all 39 tight crops at 4×** in three contact sheets (`d2_crops_mine_s0/s1/s2.png`): every junction shows distinct non-touching glyphs. Root causes of the 0 px readings were established by pixel-level analysis, not assumed: (a) dark-green bands make the luminance scan meaningless (kicker/level lines); (b) the split-at-run-boundary method miscounts when a glyph's ink reaches the boundary column. Cluster-gap re-measurement (row-restricted band, thresholds 160 and 100) gives true gaps: TO-FILL brackets 1–3 px (T4 tightest at 1 px), P8 notes 1–2 px, #21 NEXT WEEK 23 px — all ≥1 px, no touching glyph. 1 px = 0.75 pt, within the documented reduced-gap renderer characteristic. The builder's "scan artifact" explanation holds after looking. No defect.

## 6. Traditional Chinese correctness (task item 4) — VERIFIED

- Scan of `text.md`, `ABSTRACT.txt` and all 8 SVGs against a Simplified-only character set: CLEAN (only hit was 文, identical in both systems).
- The 19 hand-corrected OpenCC entries verified present in Traditional forms: 為/裡/拿著/想像/洩露/隱秘/統計週/平台/頁. No Simplified leakage in the explanation layer.

## 7. checks.py literals (task item 5) — VERIFIED

TO-FILL ×6 and `cover` ×2 are core-inherited literals with counts identical to core (TO-FILL 6 = core 6, `cover` 2 = core 2). Not flagged as defects.

## 8. Full text read, answer keys, dates

- Read all 1,343 lines of `2026-w51-en-zh-tw.text.md`. All 150 answer keys re-checked against stems; match-set lefts verified (P2 break up c / market d / solstice a / frost b; P3 blockbuster b / preview a / race d / catchphrase c; P4 urn c / draw a / aggregate b / rival d; P5 ban c / account b / comply d / treble a; P8-F verdict c / breach a / draw d / urn b).
- Q71 key `accounts` unchanged; Q80 key `Young people are going online.` (core round-2 fix F2) present; headline `THREE FINALS, TWELVE DAYS` (fix F1) present; TO-FILL T1–T6 present, boxed, unfilled, verbatim from core; P2 weather box verbatim, no invented temperatures; F-MAIL editor's example + disclosure carried over, no reader letter invented.
- Dates/weekdays verified with `date -d` (Europe/London): Dec 6 Sun, Dec 7 Mon, Dec 10 Thu, Dec 11 Fri, Dec 12 Sat, Dec 13 Sun, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 24 Thu, Dec 25 Fri, Jan 1 2027 Fri, Jan 3 2027 Sun, Jan 4 Mon, Jan 5 Tue, Jan 6 Wed — all match the paper.

## 9. Card visual review — all 8 cards viewed (task item 8)

No overflow, overlap, or wrong-column flow fragments on any card.

- **P1:** masthead/kicker/learners' line, TO-FILL T1/T2, gloss, TRY IT NOW, SEARCHES, IN THIS ISSUE, WORD OF THE WEEK, Wembley photo, THREE FINALS TWELVE DAYS, IN BRIEF, LIGHTNING QUIZ, footer 第1頁.
- **P2:** gloss box 譯註｜, AND YOU?, SAY IT band, exercises A–D, Mill Stream photo, footer 第2頁.
- **P3:** TO-FILL T3, COMING SOON, gloss, Rialto photo, THE CINEMA, FIVE SENTENCES, footer 第3頁.
- **P4:** TO-FILL T4/T5, Ashes urn collage, MATCHWEEK 16, ONE SCREEN TWO SCREENS, footer 第4頁.
- **P5:** Ally Pally photo (tiny `CE.` sliver at bottom-left edge is the known negligible core round-3 note — part of the PD source photo), THE BAN IN NUMBERS, SPEAK UP, THE TREBLE, AFTER THE DARTS, footer 第5頁.
- **P6:** TO-FILL T6, READ THE CHART, side boxes, 提示 ×2, footer 第6頁.
- **P7:** six gloss boxes with 譯註｜, 8 golden sentences with attributions, drills 100–107, error clinic 108–111, Johnson portrait, TOOLBOX, READERS' CORNER (Traditional rollover wording), example letter + disclosure, NEXT WEEK VOL.9, footer 第7頁.
- **P8:** cloze A, MC B, reading C, sentences D, paraphrase E, words F, dialogue G, writing H, MODEL text, Reading Room photo, ANSWERS block with `— 第N頁 —` separators, last key line 150 clear of footer, footer 第8頁.

## 10. Fresh fact-checks — target content vs fresh 2026-12-07 sources

Every target article fact below was checked against sources retrieved on 2026-12-07, not against the builder's or core proofreaders' checks. All pass unless noted.

### P1 — Man City (text.md:39–41)

- 958-page decision, guilty 114 of 115, published Sun Dec 6 — confirmed (football365; PSRwatch, updated 7 Dec 2026 15:10 UK).
- 2009–2018 nine seasons; £830.69m of sponsorship income found to be owner money disguised as sponsorship (of £949.94m booked, sponsors paid only £119.25m) — confirmed to the penny (football365; premreport).
- Chairman Khaldoon Al Mubarak sanctioned the scheme and gave evidence he knew to be untrue; CEO Ferran Soriano and board member Simon Pearce misled/lied to the commission; owner Sheikh Mansour found not to have known — confirmed (PSRwatch; football365).
- Appeal lodged Oct 1 — confirmed (City statement: "On the 1st of October, Manchester City Football Club lodged its comprehensive Appeal"; PSRwatch: "at 7pm on Thursday 1 October"). The decision itself was announced Tue Sep 29, so the Oct 1 appeal date is coherent — an earlier open observation about the timeline is resolved, no issue.
- "clear material errors" / "unsafe" — confirmed verbatim (City statement; premreport).
- Hearing due shortly, decision expected 2027, no punishment yet — confirmed (PSRwatch: "City's appeal is heard shortly, with the decision and then any punishment expected in 2027"; sanction decided later at a separate hearing, "no punishment can come before 2027").
- "Reports talk of a points deduction of 40 to 50 points — but that is only a report, not a decision" — confirmed (football365: "A report at the end of October revealed that Man City are 'increasingly likely to get a single-season points deduction of around 40 to 50 points should their appeal… fail'").

### P1 — I'm a Celebrity / SPOTY (text.md)

- I'm a Celebrity final Mon Dec 7, 9 pm ITV1; final three Rooney / Burrows / Francis; Rooney 1/10 biggest-ever favourite; no cash prize — all confirmed.
- SPOTY: six names exactly (Hunt, Kane, Kerr, Littler, McIlroy, Weston); Sun Dec 13, MediaCityUK Salford; shortlist announced Mon Dec 7 — all confirmed.

### P3 — Films (text.md:427)

- Avengers: Doomsday UK Wed Dec 16; Dune: Part Three Fri Dec 18; previews Dec 15; RDJ as Doctor Doom; Villeneuve adapts Dune Messiah — all confirmed (Screen Daily, Radio Times). Dec 16 → Dec 18 is **two** days apart — this confirms known core error #1 (see §11).

### P3 — Strictly / Christmas No. 1 (text.md:347, 359)

- Strictly final Sat Dec 19, 6:30 pm BBC One; hosts Willis / Widdicombe / Radebe; judges Ballas / Revel Horwood / Mabuse / Du Beke; semi-final Sat Dec 12; Christmas special Fri Dec 25, 5:20 pm; Glitterball by public vote — all confirmed.
- Christmas No. 1: counting week Dec 18–24, 11:59 pm; announced Dec 25, Radio 1 1–3 pm; first Christmas Day reveal since 2020; 75th; Wham! No. 1 in 2023 and 2024; Kylie last year's winner; Olivia Rodrigo "take me home (4 christmas)"; Elton John + CMAT "Step Into Christmas"; Lana Del Rey "Calico Christmas"; James Blunt "Another Year" (released Nov 27, Official Charts contender list) — all confirmed.
- "Wham!, … the bookmakers' favourite again": supported by bet365 8/15 (Dec 1), but OLBG's own table had Sam Fender 1/2 — the favourite varies by firm and date. **Checked, not flagged**: the claim is defensible as written (bet365 support exists) and the sentence is hedged by "Who will win? Nobody knows".

### P4 — Ashes (text.md:451, 459, 461)

- Cummins returns for the 3rd Test Dec 17, Adelaide; Australia lead 2-0; eight-wicket wins in Perth (2 days) and Brisbane; a draw retains the Ashes; 3rd Test Dec 17–21; two more Tests, Melbourne and Sydney — all confirmed.
- "Josh Tongue comes in, and Mark Wood is out with a knee injury" — **known core error #2** (see §11): Tongue replaced Gus Atkinson (single change); Wood was already ruled out for the rest of the series after Perth (Will Jacks came in for Wood in the 2nd-Test preview). Confirmed by fresh search (mrcricketuae, newkerala: "Josh Tongue replaces Gus Atkinson", "single change").
- The paper correctly leaves the 3rd-Test result TO-FILL (it went to press Dec 7; the result — Australia retaining by 82 runs — came later).
- Ireland women beat Poland 2-0 on Sat Dec 5, 3-0 on aggregate, qualify for the 2027 WWC in Brazil; goals Patten + Murphy; Mageean tribute (died last month, aged 34) — confirmed.
- Euro 2028 draw Sun Dec 6, Belfast; Group B = loser of Spain/France + Republic of Ireland + North Macedonia + Armenia — confirmed (UEFA official).
- Premier League table after 14 games: Arsenal 31, Man City 27, Liverpool 25 — confirmed exactly. Matchweek 16 Sat Dec 19–Mon Dec 21; Liverpool–Tottenham Sat Dec 19, 5:30 pm (Sky Sports; dave.sport; vavel); Arsenal–Man Utd Sun Dec 20, 4:30 pm (oddschecker) — all confirmed.

### P5 — Meta under-16 ban (text.md:565, 575)

- 1,536,000 accounts removed = 1,059,000 Instagram + 477,000 Facebook (as of Nov 30) — confirmed exactly (Meta compliance update, Dec 6; about.fb.com).
- Double the 750,000 reported at end of June — confirmed (same source: "more than 750,000 reported in our August 2026 update, which covered removals up to 30 June 2026").
- eSafety July survey: 81% of under-16s still using at least one restricted platform in March 2026, down from 86% before the ban — confirmed (eSafety July findings; ABC: "81% of surveyed teenagers were still using social media in March, three months after the restrictions began", "down from almost 86 percent beforehand").
- Ban anniversary Thu Dec 10 — confirmed (ban took effect Dec 10, 2025).
- "The government has proposed doubling the maximum fine … to A$99 million": **checked, not flagged**. A$99m is the under-16-ban penalty doubling ($49.5m → $99m, announced July 2026; iphoneincanada: "Australia Doubles Fines to $99 Million for Social Media Platforms"). The A$109m figure in recent reporting is a *different* law — the Digital Duty of Care Bill (Nov 24, 2026: fines up to A$109m or 5% of global revenue for duty-of-care breaches) — and does not contradict the paper's figure for the ban regime.

### P5 — GTA VI (text.md:567)

- Launched Thu Nov 19 on PlayStation 5 and Xbox; 32.5 million units sold before release; $3.79 billion day-one sales; 99 on Metacritic — confirmed (Take-Two/Rockstar release, Nov 20; gamingkaiju; gta-companion).
- "One research firm estimated about 53 million copies and $4.7 billion in the first week" — confirmed: Alinea Analytics (Rhys Elliott), published Nov 27 (psu.com; macobserver; totalgta). The paper correctly frames it as an estimate, not an official figure.

### P5 — Darts (text.md)

- Started Fri Dec 11 at Alexandra Palace; Great Hall for the first time (after 19 years in the West Hall); ~180,000 fans; £1m champion from a £5m fund; Littler vs Christian Kist on the opening night; R1 ends Sat Dec 19, R2 starts Sun Dec 20; final Sun Jan 3; "Littler has won two titles" (reigning two-time champion) — all confirmed (eventmasters; sportgate; ESPN; worldinsport).

### P2 — Schools / weather (text.md:197, 199, 205, 221)

- Schools: England/Wales break up Fri Dec 18, back Mon Jan 4; Northern Ireland holiday Mon Dec 21–Fri Jan 1; Scotland back Tue Jan 5 or Wed Jan 6 — confirmed (maxie.family; datetime.uk).
- "The Met Office says December starts mild, wet and windy, with temperatures several degrees above average" — confirmed verbatim from the Met Office's own Nov 30 article ("A mild, wet and windy start to December is expected across the UK"); 15–16°C early-December highs vs a ~8°C average support "several degrees above average" (Univ. of Reading experts). "The cold can come back quickly" and "too early to say" on a white Christmas match the Met Office long-range outlook (low confidence; colder interludes possible).
- Winter solstice Mon Dec 21; "In London, the shortest day has less than eight hours of daylight" — confirmed: London gets 7h 50m on Dec 21 (sunrise ~08:03–08:04, sunset ~15:53; datetime.uk; timeanddate).

### P6 — Woolworths / Bank of England / energy (text.md:671, 673, 679)

- Woolworths: breach disclosed Fri Dec 4; database holds ~14m Australian member/customer records; no credit-card details, bank details, passwords or government ID numbers; "Customers in New Zealand are not affected" — confirmed (Woolworths statement via cybersecurityhunter, compsmag, thenewyork.news: "the company says New Zealand customers are not affected"); KrimCo dark-web listing claims 10.3m records; sample published Dec 7, not verified by Woolworths; Everyday Rewards app and website restricted/offline — all confirmed (ia.acs.org.au; insurancebusinessmag).
- Bank of England: decision Thu Dec 17, 12 noon; Bank Rate 4%, raised from 3.75% on Nov 5 by 8 votes to 1, first rise in more than three years — confirmed (BoE; versusuk; kurums). "The markets lean towards a second rise, to 4.25%" — confirmed (~75–80% priced; versusuk 77.7%). "64 of the 65 economists in a Reuters poll expect the Bank to hold until February" — confirmed exactly (Reuters poll, Nov 11–13: "All but one of the 65 economists surveyed… said the BoE would leave the Bank Rate at 4.00%…"; "Bank of England to wait until February to next raise rates"). November inflation figures Wed Dec 16 — confirmed.
- Energy: price cap +26% from Jan 1, 2027; typical bill £1,723 → £2,166 (£443 more); £100 to ~20m households in England from Jan 4 — confirmed exactly (Ofgem press release, Nov 25; cieh: "councils asked to start paying this from 4th January"). "Citizens Advice says £100 covers less than two weeks of winter energy use for most households" — confirmed verbatim (Citizens Advice press release: "the government's £100 Household Energy Payment… will cover less than two weeks' worth of energy usage for most households this winter").

### P7 — Buffett / NEXT WEEK (text.md)

- Warren Buffett died Tue Dec 1, aged 96; stepped down as CEO end of 2025; chairman Sep 2026; successor Greg Abel, from Edmonton; fortune ~$150–160bn to foundations — confirmed (fool.com; capitaltimes.asia; tikr.com; baystreet.ca).
- NEXT WEEK: "the Harry Potter series on Christmas Day" — confirmed: ITV1 shows *Harry Potter and the Philosopher's Stone* at 3:10 pm on Fri Dec 25 (wheretowatch.tv; tvzoneuk; dvd-fever).

## 11. En core errors (known, cascade pending)

These two factual errors are carried from the pre-fix en core. They are already fixed in the core sources and will be cascaded to this edition with a fresh re-proof afterwards. They are **excluded** from the verdict count.

1. **P3 lede — "three days apart"** (`text.md:335`, `content34.py:17`). Avengers: Doomsday opens Wed Dec 16 (UK); Dune: Part Three opens Fri Dec 18 — **two** days apart. Fresh-checked 2026-12-07 (Screen Daily, Radio Times). Core source on disk already fixed to "two days apart". (The fixed core retains the trailing phrase "Two films, three days" — defensible: Dec 16/17/18 = three calendar days; not flagged.) Sibling en-zh-cn carries the same error.
2. **P4 — "Josh Tongue comes in, and Mark Wood is out with a knee injury"** (`text.md:451`, `content34.py:106`). Tongue replaced Gus Atkinson (single change); Wood was already ruled out for the rest of the series after Perth. Fresh-checked 2026-12-07 (mrcricketuae, newkerala: "Josh Tongue replaces Gus Atkinson", "single change"). Core source already fixed to "Josh Tongue comes in for Gus Atkinson. Mark Wood is out of the rest of the series with a knee injury." Sibling en-zh-cn carries the same error.

## Issues found (excluding the two known core errors)

None. Zero issues.

**Verdict: FINAL — 0 issues.**
