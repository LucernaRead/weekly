# Independent proofread — round 1 — 2026-w51-en-pt

- Edition: `2026-w51-en-pt` (English target, Portuguese reader explanations), VOL.8, week 14–20 December 2026
- Proofreader: independent round 1 (SOP §8), 2026-12-07
- Scope: the rendered product — cards (`cards/*.png`), print + web PDFs, text export, `ABSTRACT.txt` — not just the sources. The builder's self-proofread (`proofread-round1.md`) claims 0 defects / 0 fixes; every claim below was re-measured independently.
- Core for comparison: `production/2026-w51/core-en/` (FINAL).
- Scratch: `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-en-pt-dec07/`

## Product SHAs (measured, match the claimed values)

| Product | Size | SHA-256 |
|---|---|---|
| `The-Lucerna-VOL8-en-pt.pdf` (print) | 16,620,301 B | `f49b02dfc31840f20e8d8e75b2f5198bddd55d6e95dfd26a5a97abaa1dbf052e` |
| `The-Lucerna-VOL8-en-pt.web.pdf` (web) | 1,846,825 B | `37d830334360347a595ca29d9a6203b68fa3744f8884cfc887ef0f9f66595e61` |
| `2026-w51-en-pt.text.md` | 52,146 B | `10dee51844fcd1cf410960d552946daef093fd197e5b4544a4b30cd66f144775` |
| `ABSTRACT.txt` | 446 B | `615c418e65dd27b22af22511cdb1574b9a6e3dd8a9e13c399559d64dc1be5266` |

## Gates re-run (all pass)

All gates were re-run by me in a scratch copy (`scratch-proof-en-pt-dec07/run-copy`); `run.py` was never run in the edition dir. Edition SVG hashes verified unchanged after the run (KIT §5 first-16-char hashes match on all 8 pages).

| Gate | Result |
|---|---|
| `run.py` | TOTAL 150; by page 10/17/18/18/18/18/12/39; A2 58 / B1 68 / B2 24; no FLOW OVERFLOW / HEAD TOO WIDE warnings |
| `freeze.py` baseline (core self-reproduction) | 8/8 SVGs byte-identical |
| `freeze.py` diff (core vs edition) | rc=0; added CJK only U+3000 ×9 (p1 2, p2–p8 1 each); added Latin **278** — see §"Latin count" below |
| `p8.py extract` (edition P8, `--total 150`) | noted set 76/150 |
| `p8.py compare` (core vs edition, `--total 150`) | EXTRA_ONLY, missing=[], extra=[38, 41], keydiff=[150] |
| `occlusion_audit.py` | selftest OK (all 6 planted classes fired), **0 flags** |
| `boxtitle_check.py` | 22 titles, 194 body lines, **0 DEFECT**, 0 OBSERVE, 0 marginal |
| `spill_sweep.py` | 36 boxes, 154 candidates, **0 SPILL**, 154 OBSERVE |
| `pdftotext` print vs web | byte-identical, 46,593 B; `-layout` also byte-identical |

Note: running `dump_reg.py` in my run-copy overwrote the builder's `scratch-fanout-en-pt-dec07/registry.json` (its output path is hardcoded to the builder's scratch dir; content identical since sources identical). Harmless, recorded here. `p8.py compare` without `--total 150` exits rc=2 — tool quirk, not a gate failure.

## Verification item 1 — P8 last baseline (measured, not the flow cursor)

True last baseline (max-y of 15pt answers-flow text in `p8-test.svg`): **2558.78**. The builder's "2493" was the flow cursor, not the last baseline. 2558.78 is identical in core-en, en-es, en-de and en-zh-cn (all 2558.78). Footer rule line at y=2596; guide bottom 2560. The last baseline sits 1.22 units above the 2560 guide and 37.22 above the footer rule. The bottom-most lines are in columns 1–2 (keys 88–91, "previews started on December 15."); the last column's last line ("150. pergunta aberta: texto modelo no quadro…") ends at y≈2465.5. **Not a defect** — matches core and all siblings exactly.

## Verification item 2 — p8 compare adjudications (verified)

- Edition registry: Q38 key 'b', note **'êxito b' (7 chars)**; Q41 key 'c', note **'bordão c' (8 chars)**; Q71 key **'accounts'** unchanged; Q100 note 'verdict = a decisão de um tribunal' (33 chars); Q150 key 'pergunta aberta: texto modelo no quadro', note 'avalia-se pelo conteúdo'.
- Core registry: Q38 'blockbuster b' (13 chars), Q41 'catchphrase c' (13 chars) — both >12 chars so do not print under the ≤12-char P8 note rule. Q71 'accounts'; Q150 'open question — see the writing box; model text in the box'.
- Registry keydiff vs core = **[150] only** (verified by direct diff of both `registry.json` files).
- In the edition P8 SVG, "38. b (êxito b)" and "41. c (bordão c)" print; in the core P8 SVG, "38. b" and "41. c" print bare ("38. b · 39. a (preview a) · 40. d (race d) · 41. c · 42. Wham!").
- en-es sibling confirms the same adjudication: `p8.py compare` EXTRA_ONLY extra=[38, 41], keydiff=[150]; its notes 'taquillazo b' (11) / 'latiguillo c' (12).
- **Both adjudications verified as correct.**

## Verification item 3 — Q92 parse artifact (verified)

- Raw `pdftotext` shows `"92.\n\nBuffett's successor is…"` identically in the edition print PDF, the edition web PDF, and the core print PDF; the answers list prints "92. B" in all three.
- My own PyMuPDF parse of the P8 answers zone found 146/150 numbers with `"N. "`; the 5 missing (7, 15, 79, 107, 138) are all present but split across a line break ("7. \nC", "15. \nMonday", "79. \nLittler…", "107. \nwere", "138. \nSay…") — pure parse artifacts.
- SVG answers-flow parse: **all 150 keys present with correct values** (0 missing).
- **Confirmed: parse artifact, not a defect.**

## Verification item 4 — gates

See the gates table above. All pass as claimed.

## Verification item 5 — D2 glyph gaps (my own independent script)

- `gap_scan2.py` (PyMuPDF rawdict, word-boundary gaps on the print PDF): **0 word pairs with gap < 1.5pt across all 8 pages**; 1113 EN/PT junction pairs measured, min gap 2.73pt (normal space at 11.25pt answers font), max 20.55pt (letter-spaced furniture). No touching/0-gap junction. D2 clean — confirms the builder's 23-junction claim (3.65–11.66 SVG units ≈ 2.74–8.75pt).
- First naive scan (`gap_scan.py`, adjacent-char gaps) was useless — 40,944 false hits because space chars have zero-width bboxes and kerned letters abut at 0.0; superseded by `gap_scan2.py`. Do not reuse `gap_scan.py`.
- 6 first-pass NOT FOUNDs all confirmed legitimate:
  - "has/have +" / "be +" end a line, "particípio" starts the next (P7 SVG: "has/have + past participle", "be + particípio", "particípio passado" on next line).
  - Q100's long note does not print on P8 in either edition (both show "100. verdict" bare; note 33 chars PT / 35 chars EN > 12).
  - "113." / "150. pergunta aberta:" end the line with continuation following (confirmed in SVG and PDF gap scan).
  - Resolved a confusion: edition P7 contains "verdict = a decisão de um" (Portuguese gloss, wrapped across lines) AND the target-content sentence "verdict = the decision of a court or a…" (font-size 23.5 exercise stem, correctly kept English); core has both strings (gloss + target sentence). No explanation-layer leak.

### Latin count: 278 mine vs 275 builder — resolved, no leak

Per-page added Latin: p1 19, p2 29, p3 26, p4 27, p5 24, p6 25, p7 53, p8 75 = **278**. The 3 extra strings vs the builder's 275 are English re-wrap fragments of the two known-error sentences, not new content:

- p3: `'open three days apart. Avengers:'` — the core wraps the lede differently (core p3 SVG has no contiguous "open three days apart" string; the sentence exists verbatim in the core).
- p4: `'change: Josh Tongue comes in, and'` + `'Mark Wood is out with a knee injury.'` — the core wraps the same sentence differently (core p4 SVG: "change: Josh Tongue comes in for Gus" — the core has since been fixed; see "En core errors" below).

Every other added Latin string is Portuguese explanation layer (glosses, instructions, answer notes, furniture "Página N de 8", "SEMANÁRIO INGLÊS VOL.8", exercise-type labels "Preencher" ×31, "Reescrever" ×16, "Ligar as palavras" ×5, "Corrigir" ×4) or P8 answer-flow text (English answer words with Portuguese notes). **No untranslated English explanation string, no content leak.**

## Verification item 6 — fresh fact-check of the target content (fresh 2026-12-07 sources)

All target-article facts were fresh-checked against sources retrieved 2026-12-07 (not the builder's or core proofreaders' checks). Confirmed unless noted:

- **Weekdays** (verified via `date -d`, Europe/London): Dec 6 Sun, Dec 7 Mon, Dec 10 Thu, Dec 11 Fri, Dec 12 Sat, Dec 13 Sun, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 24 Thu, Dec 25 Fri, Jan 1 2027 Fri, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue, Jan 6 Wed — all paper usages correct.
- **Man City verdict**: guilty 114/115, 958-page decision published Sun Dec 6, 2026; >£900m inflated revenues/costs 2009–2018; £830.69m owner money disguised as sponsorship; Al Mubarak sanctioned the scheme and gave evidence he knew to be untrue; Soriano and Pearce misled the commission; Mansour found not to know; appeal lodged Oct 1 ("clear material errors", "unsafe"); hearing due shortly, decision expected 2027; no punishment decided yet; reports of a 40–50 point deduction (report only). ✓
- **Ireland women**: beat Poland 2–0 Sat Dec 5, 2026 at Aviva, 3–0 agg, qualify for 2027 WWC in Brazil. **Ciara Mageean died Sun 1 Nov 2026, aged 34** — paper's "died last month, aged 34" correct. **Euro 2028 qualifying draw Sun Dec 6, 2026, Belfast**: Group B = loser of Spain/France Nations League QF, Republic of Ireland, North Macedonia, Armenia — paper's "against one of Spain or France, plus North Macedonia and Armenia" correct. ✓
- **Alex Dunne**: 2026 F2 champion, Abu Dhabi finale Sun Dec 6, 2026; rival Nikola Tsolov retired on the opening lap (Turn 1 contact); Dunne finished 2nd after a 5-second track-limits penalty; first Irish F2 champion. Paper's "after his rival crashed on the first lap" is a fair summary. ✓
- **Premier League**: after 14 games Arsenal 31, Man City 27, Liverpool 25. **MW16**: Liverpool–Tottenham Sat Dec 19 17:30; Arsenal–Man Utd Sun Dec 20 16:30; MW16 Sat Dec 19–Mon Dec 21. ✓
- **Ashes results**: Australia won in Perth by eight wickets (inside two days) and in Brisbane by eight wickets (inside four days) — "Australia lead 2–0 after eight-wicket wins in Perth and Brisbane" correct. Cummins out with a back injury, expected back for Adelaide. ✓
- **Strictly**: final Sat Dec 19, 6:30pm BBC One, live from Elstree; semi-final Sat Dec 12 (each couple two new routines); hosts Emma Willis, Josh Widdicombe, Johannes Radebe; judges Shirley Ballas, Craig Revel Horwood, Motsi Mabuse, Anton Du Beke; Glitterball decided by public vote; Christmas special Fri Dec 25, 5:20pm. ✓
- **SPOTY**: shortlist exactly Amy Hunt, Harry Kane, Josh Kerr, Luke Littler, Rory McIlroy, Matt Weston; winner Sun Dec 13, live from MediaCityUK Salford, BBC One. ✓
- **I'm a Celebrity**: final Mon Dec 7, 9pm–10:40pm ITV1; finalists Wayne Rooney, Chloe Burrows, Leigh Francis; Rooney 1/10 with William Hill, biggest-ever favourite in show history; no cash prize. ✓
- **Christmas Number One**: 75th (first 1952); counting week Fri Dec 18–Thu Dec 24, closes 11:59pm Dec 24; announced Christmas Day Fri Dec 25 on BBC Radio 1, 1–3pm; first Christmas Day reveal since 2020; Kylie Minogue won 2025 with "XMAS"; Wham! "Last Christmas" No.1 in 2023 and 2024; contenders match paper (Wham! favourite, Olivia Rodrigo "take me home (4 christmas)", Elton John + CMAT "Step Into Christmas", James Blunt "Another Year", Lana Del Rey "Calico Christmas"). ✓
- **Australia under-16 ban**: ban effective Dec 10, 2025; first anniversary Thu Dec 10, 2026; Meta announced Sun Dec 6, 2026 it removed 1,536,000 accounts (1,059,000 IG + 477,000 FB) through Nov 30, 2026; "double the 750,000 it reported at the end of June" — August update reported "more than 750,000" (756,000) through June 30, so 1,536,000 ≈ 2×; eSafety July survey: 81% (81.5%) of under-16s still using at least one age-restricted platform in March 2026, down from 86% (85.9%). ✓
- **A$99m fine — resolved**: the paper says "The government has proposed doubling the maximum fine for companies that do not comply – to A$99 million." The under-16 ban's own maximum penalty (A$49.5m) was doubled to A$99m (reported ~July 2026, "Australia Doubles Fines to $99 Million for Social Media Platforms"). The newer A$109m / 5%-of-global-revenue figure belongs to the separate Digital Duty of Care Bill (passed late Nov 2026, about harmful content/addictive design), not the age-ban penalty. The paper's figure is the correct one for the sentence as written. ✓
- **GTA VI**: launched Thu Nov 19, 2026 (PS5/Xbox); Take-Two Nov 20, 2026: 32.5m units sold pre-release (record), $3.79bn day-one retail sales (biggest entertainment launch in history), Metacritic 99; Alinea Analytics (Rhys Elliott, Nov 27) estimated about 53 million copies and $4.7 billion in the first week — paper correctly attributes it as one research firm's estimate. Canadian police forces (Toronto, Calgary, Edmonton) posted GTA-style videos/images at launch. ✓
- **Darts**: World Championship Fri Dec 11, 2026–Sun Jan 3, 2027, Alexandra Palace Great Hall for the first time, ~180,000 fans expected, £5m prize fund / £1m winner; Littler (defending champion, top seed) vs Christian Kist opening night Fri Dec 11; R1 played Dec 11–19 (ends Sat Dec 19), R2 starts Sun Dec 20; final Sun Jan 3, 8pm. ✓
- **Woolworths breach**: disclosed Fri Dec 4, 2026; customer database ~14m Australian records; fields names, DOB, addresses, emails, phone numbers, Everyday Rewards card numbers; no credit-card/bank/password/ID details; NZ customers not affected; Everyday Rewards app/website taken offline; dark-web seller 'KrimCo' claims 10.3m records for sale, sample published Mon Dec 7, Woolworths has not verified it. Paper's "It may be the biggest data breach in Australian history" is a hedged "may be" (sources call it one of Australia's worst) — not an error. ✓
- **Bank of England**: decision Thu Dec 17, 12 noon; Bank Rate 4%, raised from 3.75% on Nov 5, 2026 by 8–1, first rise in more than three years; 64 of 65 economists in Reuters poll expect a hold in December and a rise in February; markets ~77.7–80% chance of a rise to 4.25% (paper's "about 75%" is a fair approximation); November CPI out Wed Dec 16. ✓
- **Energy**: Ofgem cap +26% from Jan 1, 2027: typical Direct Debit household £1,723 → £2,166 a year, +£443, cap runs Jan 1–Mar 31, 2027; £100 Household Energy Payment to ~20m households in England (council tax bands A–D), councils pay from Jan 4, 2027; Citizens Advice: £100 "will be swallowed up in less than two weeks" / "cover less than two weeks' worth of energy use" — paper's attribution correct. ✓
- **Buffett**: died Tue Dec 1, 2026, aged 96, peacefully; Greg Abel CEO since Jan 1, 2026, from Edmonton, Alberta; Buffett gave up chairmanship Sep 18, 2026, son Howard Buffett took over as chairman; built Berkshire from a struggling textile mill into a company worth about $1 trillion; fortune about $150–160 billion; fortune to charitable foundations via children as trustees, shares distributed by 2034 — paper's "will go to charitable foundations – not to his children" is a fair summary. ✓
- **School holidays**: England/Wales break up Fri Dec 18, back Mon Jan 4; Northern Ireland closure Mon Dec 21–Fri Jan 1; Scotland back Tue Jan 5 or Wed Jan 6 (council-dependent). ✓
- **Dune previews**: previews start Tue Dec 15, 2026 (Insider Screenings Dec 15, 6pm; IMAX from Dec 15; "starting previews on December 15" per UK box-office reporting). ✓
- **Harry Potter series** (VOL.9 preview): HBO's *Harry Potter and the Philosopher's Stone* premieres Christmas Day Dec 25, 2026, first two episodes. ✓
- **Darts final Sun Jan 3** (VOL.9 preview) ✓; **winter solstice Mon Dec 21** ✓; **London shortest day < 8 hours daylight** (~7h49m Dec 21) ✓.
- **Photo captions**: Wembley 1924 — 1924 FA Cup final Newcastle United vs Aston Villa ✓; Samuel Johnson painted by Sir Joshua Reynolds in 1772 ✓; Johnson wrote the first great English dictionary (1755) ✓.
- **"Littler has won two titles"** (P7 present-perfect box) ✓ — two World Championship titles (2025, 2026), going for a third in a row.
- **"Fifty thousand fans are expected at Adelaide Oval"** — day 3 drew 53,696; ~50k pre-match expectation is fair. ✓
- **"A draw in Adelaide is enough for Australia to keep the Ashes"** ✓ (2–0 lead, draw keeps the urn).
- **Q92 distractor check**: "Buffett's successor is... A. Howard Buffett · B. Greg Abel" — Howard Buffett is chairman, Greg Abel is the CEO successor; the key B is correct and the distractor works as intended. ✓

## Verification item 7 — all 8 cards viewed

P1–P8 all viewed (`cards/*.png`), no overflow/overlap/clip/footer intrusion seen. Notable observations:

- P1: masthead/kicker/learners line clean; TO-FILL T1/T2 boxes present; "THE WORD OF THE WEEK" gloss in Portuguese. Footer "Página 1 de 8".
- P2: weather paragraph gives no specific temperatures ("December starts mild, wet and windy, with temperatures several degrees above average"); "DID YOU KNOW? In London, the shortest day has less than eight hours of daylight"; AND YOU? box in Portuguese.
- P3: known error 1 visible in lede ("open three days apart") and Q42 stem; Q33 "75th" Christmas Number One; Q42 "Wham! (be) Number One in 2023 and 2024"; TO-FILL T3.
- P4: known error 2 visible ("Josh Tongue comes in, and Mark Wood is out with a knee injury"); TO-FILL T4/T5; "MATCHWEEK 16" box: "Table after 14 games: Arsenal 31, Man City 27, Liverpool 25". The WHY ADELAIDE? box carries issue #1 below ("played under lights").
- P5: TO-FILL none; "THE BAN IN NUMBERS" 1,536,000 / 81% / A$99m; GTA VI figures; darts box.
- P6: TO-FILL T6; Woolworths/BoE/energy/Buffett articles; "about 75% chance of a rise to 4.25%".
- P7: Readers' Corner in Portuguese (editor's example + disclosure, promise rolled to VOL.9); NEXT WEEK VOL.9 preview (solstice Mon 21, Christmas Day Fri 25, "the Harry Potter series on Christmas Day", darts final Sun 3 Jan); golden sentences include known error 1 ("Two films, three days…"); Q102 drill same; "Samuel Johnson, painted by Sir Joshua Reynolds in 1772"; error clinic Q108–111 correct as teaching points (Q109 "City was found guilty" → "were", consistent with British team-name plural usage in the article).
- P8: battery + writing + MODEL (99 words) + ANSWERS flow; last baseline 2558.78; answers end well above footer; "140. The schools close…" visible; Q112–150 stems and options clean; "Opções:" in Portuguese; "— Página N —" separators; footer "Página 8 de 8".

## Verification item 8 — carry-over confirmations

- **TO-FILL ×6 verbatim from core**: T1–T6 sentences byte-identical between `core-en/2026-w51-en.text.md` and the edition text export (verified by extraction + comparison). ✓
- **Ex. 71 key "accounts" unchanged** ✓ (registry + P8 SVG).
- **P2 weather box verbatim**: the weather paragraph ("Last weekend brought the first cold snap… one snowflake seen falling on Christmas Day.") is byte-identical to core; no invented temperatures. ✓
- **F-MAIL editor's example + disclosure carried over**: the core's Readers' Corner disclosure and editor's example are faithfully rendered in Portuguese, and the example letter itself is byte-identical English ("Dear Lucerna, I read the Woolworths story with my class. We talked about the numbers together — 14 million records, 4%, £2,166. My question: if a password is not in the database, is my account safe? Thank you for the numbers." — A reader, somewhere in the world.). ✓
- **No CJK in the edition except U+3000 separators**: text export has 0 CJK characters and 59 × U+3000; edition SVGs have 0 CJK characters except the moth logo's internal `<title>Lucerna 三色蛾</title>` on p1 (identical in the core, not rendered text). Freeze diff added CJK = U+3000 ×9 only. ✓
- **ABSTRACT.txt is Portuguese practice framing** ✓ ("14 a 20 de dezembro de 2026: … — 150 exercícios de inglês sobre os temas desta semana para alunos dos níveis A2 a B2, com explicações em português e respostas na página 8."). It carries known error 1 ("em três dias") — see the known-errors section.

## Font minima (optional check, measured)

PyMuPDF scan of the print PDF (1,840 text spans): minimum font size is exactly **11.25pt**, 0 spans below it. Builder's claim verified.

## Full text read-through

`2026-w51-en-pt.text.md` read end to end (1,343 lines): all 150 exercises + answers checked against their stems. Answers 1–150 are consistent with the stems and with the article facts (spot checks: Q7 C/Dec 6, Q9 A/Mon Dec 7, Q24–27 matching letters, Q38 'êxito b', Q41 'bordão c', Q42 "Wham! were", Q51 D/4:30 p.m., Q60 "Australia won in Perth", Q63 "crashed", Q71 "accounts", Q88 A hedged with "(talvez)", Q92 B/Greg Abel, Q100–105 golden sentences, Q106 "would", Q107 "were", Q109 "City were", Q111 second conditional, Q112 Monday/Dec 7, Q116 "start", Q133 "The Bank will decide", Q136 "banned", Q145–149 dialogue "Wednesday / start / 3D / popcorn / tonight", Q150 open question). No spelling, numbering, cross-reference or answer-key errors found beyond the items in this report.

## Issues (excluding the two known en core errors)

### Issue 1 — P4 WHY ADELAIDE? box: "The third Test is played under lights" is factually wrong

- **File:line**: `2026-w51-en-pt.text.md:469`; rendered in `svg/p4-sport.svg` (WHY ADELAIDE? box) and on the P4 card. Same sentence is also in the current core (`core-en/content34.py:117`, `core-en/2026-w51-en.text.md:467`, `core-en/svg/p4-sport.svg`) — a third, previously unflagged core error, not part of the known cascade.
- **Evidence**: the sentence reads: "Adelaide Oval, in South Australia, is one of the great cricket grounds. The third Test is played under lights — and the evening session is the hardest time to bat. Five days, one urn, everything to play for." The Dec 17–21, 2026 third Ashes Test at Adelaide Oval is a **day Test with a red ball**, not a day-night Test: first ball 10am local (10:30am AEDT; 11:30pm GMT), sessions 10am–12noon, 12:40–2:40pm, 3–5pm — all in daylight, play ending well before sunset. Cricket Australia's match preview states: "Eight of Australia's past ten Tests in Adelaide have been played with a pink ball. This Ashes bout will be only the third time since 2015 that a red Kookaburra will be employed at the ground." Cricket Australia's series schedule marks only the Gabba 2nd Test as (D/N) and lists Adelaide at 10:30am AEDT. The day-night Test of this series was the 2nd Test at the Gabba (Dec 4–8). There is no floodlit twilight session in Adelaide, so "the evening session is the hardest time to bat" (the pink-ball twilight trope) does not apply either.
- **Fix suggestion**: in the core source (`content34.py`, WHY ADELAIDE? box) replace with a day-Test-accurate sentence, e.g. "The third Test is played in daylight, with a red ball — and the first session, in the Adelaide heat, is the hardest time to bat." Then re-render and cascade to this edition with a fresh re-proof. (Wording is the core fixers' call; the fact to correct is "under lights" + the twilight-session claim.)

## En core errors (known, cascade pending)

These two errors are already known, are being fixed in the core, and will be cascaded to this edition with a fresh re-proof afterwards. They are **not** counted in the verdict. Both were fresh-checked against fresh sources by me.

### Known error 1 — "three days apart" (P3 lede; also closing line, golden sentence #3, Q102, ABSTRACT)

- **Occurrences in this edition**: `2026-w51-en-pt.text.md:335` (lede: "Two of the biggest films of the year open three days apart. … Two films, three days — and one very busy cinema."), `:845` (golden sentence #3: "Two films, three days — and one very busy cinema."), `:877` (Q102 drill: "Two ___, three days — and one very busy cinema."), `ABSTRACT.txt:1` ("dois êxitos de bilheteira em três dias").
- **Evidence**: Avengers: Doomsday opens in the UK on Wed Dec 16, 2026; Dune: Part Three opens Fri Dec 18, 2026 — **two** days apart, not three. Dune previews start Tue Dec 15 (confirmed separately). Both films release fully Dec 18; Avengers begins Dec 16.
- **Core status (checked 2026-12-07)**: the core fix is **partial so far** — the lede is fixed in the core (`core-en/2026-w51-en.text.md:333` now reads "open two days apart"; core p3 SVG: "two days apart. Avengers:"), but the closing line, golden sentence #3, Q102 drill and ABSTRACT ("two blockbusters open in three days") are still "three days" in the core. The cascade must cover all five occurrences, not just the lede.

### Known error 2 — Tongue / Wood (P4 article)

- **Occurrence in this edition**: `2026-w51-en-pt.text.md:451` ("England have made one change: Josh Tongue comes in, and Mark Wood is out with a knee injury.").
- **Evidence**: Josh Tongue replaced **Gus Atkinson** in the England XI for the third Test ("Gus Atkinson making way for Josh Tongue", Cricket Australia match preview); Mark Wood was already ruled out for the **rest of the series** after Perth (left-knee recurrence, 11 overs in the first Test; Matthew Fisher linked up with the squad in his place) — he is not "out with a knee injury" as the one change for Adelaide.
- **Core status (checked 2026-12-07)**: fixed in the core (`core-en/content34.py:106`, `core-en/2026-w51-en.text.md:449`, core p4 SVG: "Josh Tongue comes in for Gus Atkinson. Mark Wood is out of the rest of the series with a knee injury."). Awaiting cascade to this edition.

## Summary

- Gates: all pass. P8 last baseline 2558.78 (matches core + all siblings). p8 adjudications verified. Q92 parse artifact confirmed. D2 clean (0 gaps < 1.5pt). All 8 cards viewed, no layout defects. Full text read-through clean. Item-8 carry-overs all confirmed. Font minima 11.25pt verified.
- Fresh fact-checking confirmed every other target-article fact (see item 6), including the A$99m fine (resolved: the under-16 ban's own penalty doubled to A$99m; A$109m is the separate duty-of-care law) and the Latin 278-vs-275 discrepancy (resolved: 275 PT-layer strings + 3 English re-wrap fragments of the two known-error sentences).
- **1 issue found beyond the two known core errors**: the P4 "played under lights" claim (issue 1 above), which is also still present in the current core and is not covered by the known cascade.

**Verdict: NOT FINAL — 1 issue.**
