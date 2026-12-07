# Independent Round-2 Proofread — 2026-w51-en-de (English target, German native)

- **Edition:** `2026-w51-en-de`, VOL.8, issue 14–20 December 2026
- **Proofreader:** independent subagent (did not build or fix this edition)
- **Date:** 2026-12-07 (press date Mon Dec 7, 2026)
- **Scope:** full round after cascade fix (core-en build-7 E1–E4 + P7 attribution spacing fix), per SOP §8
- **Product verified:** print PDF, web PDF, `.text.md`, `ABSTRACT.txt`, 8 SVG pages, 8 rendered cards

## 0. File integrity — hashes match the task's stated values

| File | Size | sha256 |
|---|---|---|
| `The-Lucerna-VOL8-en-de.pdf` (print) | 16,618,039 B | `d92465ae6628f2bfd92b434ab3b25660022ce27978e756eb002e4af23ff50bc1` |
| `The-Lucerna-VOL8-en-de.web.pdf` (web) | 1,844,593 B | `4259655d27b46f10f7e2b8b55faba577bb73660fa0f532a1d2182228fe17245d` |
| `2026-w51-en-de.text.md` | — | `5258b9725da58394bb13b38684e5847c16b343c0b986440132a6e2b329c3dc3b` |
| `ABSTRACT.txt` (451 B) | — | `b91049b80b6df599fe5aa1c58ee34591455ebb884bc29fada6555754ae7c9ad3` |

Print vs web `pdftotext` output byte-identical (raw 47,014 B; `-layout` 100,022 B). Web PDF has a real text layer. Hashes re-checked at the end of this round (after my registry-dump run regenerated the SVGs) — all four still match, so the product is unchanged.

## 1. Cascade fixes — all verified against FINAL core-en build 7

- **E1 — "two days":** old wording ("three days" / "drei Tagen") = 0× in sources, `.text.md`, ABSTRACT, and both PDF text layers. "two days" appears 4× in print text (lede, closing sentence, golden sentence, Q102 stem). ABSTRACT has "zwei Blockbuster in zwei Tagen". Cross-checked against reality: Avengers: Doomsday UK Wed Dec 16, Dune: Part Three UK Fri Dec 18 — two days apart. ✓
- **E2 — full sentence:** "Josh Tongue comes in for Gus Atkinson. Mark Wood is already out of the rest of the series with a knee injury." — present in full, including "already", in `content34.py:106` and in the PDF text layer (split across pdftotext lines). ✓
- **E3 — daylight / red ball:** "The third Test is played in daylight, with a red ball — and the first session, in the Adelaide heat, is the hardest time to bat." present in `content34.py:117` and on the P4 card. Cross-checked: 3rd Test Dec 17–21 at Adelaide Oval is a day Test (first ball 10:00 local), only the third red-ball Test there since 2015. ✓
- **E4 — "more than double":** "That is more than double the 750,000 it reported at the end of June." in `content56.py:17` and on the P5 card. Arithmetic: 1,536,000 / 750,000 = 2.048×. ✓
- **ABSTRACT:** German "zwei Blockbuster in zwei Tagen" (not "drei Tagen"). ✓
- **P7 — attributions:** measured directly in `svg/p7-lang.svg` — all 8 quotes + all 8 attributions at x=538.5 (middle column). 8th quote at y=2460.54 / 2489.21 ("The race is open — and the songs are already playing."), attribution "—— From page 3 of this issue." at y=2538.88, directly below, in-column, 21.12 units inside the 2560 guide. Drills column top is clean (THE DRILLS heading first). No attribution orphaned at x≈989. On the P7 card the quotes at line-height 1.22 (the fix agent's deviation from prescribed 1.32) read normally — no cramping observed. The "——" renders as two short dashes in the PNG, but the core-en P7 card renders identically (same Newsreader font, same glyph; crops compared side by side) — a font characteristic, not an en-de defect. ✓

## 2. Gates re-run by me (venv python only)

| Gate | Result |
|---|---|
| `run.py` totals | rc=0, TOTAL 150, MODEL 99 words, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE / warnings. Flow ends match KIT (P1-headline 1786/1828, P1-quiz 2487/2560, P2-ex 2231/2560, P3-main 1694/2560, P4-main 1375/2560, P5-main 1375/2560, P6-main 2471/2560, P7-main 1841/2560, P7-col3 2067/2560, P8-battery 1269/1555, P8-keys 2493/2560) |
| `p8.py` extract | noted set 74/150 |
| `p8.py` compare vs core-en | CLEAN, missing=[], extra_count=0, keydiff=[] |
| `occlusion_audit.py` | selftest OK (all 6 planted classes fired), 0 flags |
| `boxtitle_check.py` | 22 titles, 207 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal |
| `spill_sweep.py` (re-run this round) | 36 boxes, 158 candidates, 0 SPILL, 158 OBSERVE |
| `freeze.py` baseline (core self-reproduction) | 8/8 SVGs byte-identical; core integrity intact |
| `freeze.py` diff core vs edition (re-run this round) | +306 added Latin strings, +20 added CJK (all U+3000); per-page added: p1 22, p2 36, p3 29, p4 30, p5 29, p6 25, p7 63, p8 72 — identical counts to the first run |

**Freeze removed strings:** all 239 dumped to scratch (`freeze-removed-r2.txt`) and read in full — every one is an English explanation-layer original (glosses, HINWEIS notes, section instructions, captions, furniture, P8 key notes, "Page N of 8", type names "Fill in"/"Match the words"/"Rewrite"/"Correct it"). No article text, stem, headline, or key removed. Freeze adjudication independently confirmed.

## 3. P8 last baseline — measured by me from SVG text y (true baseline)

- Last key baseline **y=2558.78** (cols 1–2; text "on December 15." and the 87–91 answer line) and **y=2556.02** (col 3). Inside the 2560 guide; footer text at y=2624, footer rule 2596. Matches the fix agent's claimed 2558.78 / 2556.02.
- Model text word count verified by hand: 99 words ("Should children under 16 use social media?").

## 4. Registry — independent check (my own dump, this round)

Ran a `dump_reg.py`-equivalent (same `runpy` mechanism, output to my scratch) for both en-de and core-en and compared:

- 150/150 entries each; **0 signature mismatches** on (page, level, key); **0 field diffs** on stem/question/options/answer/text.
- Page counts identical (P1 10, P2 17, P3 18, P4 18, P5 18, P6 18, P7 12, P8 39); levels identical (A2 58, B1 68, B2 24); types differ only by language (German vs English type names), as expected.
- All 5 match sets verified by hand against their word/definition lists (P2 n24–27, P3 n38–41, P4 n56–59, P5 n74–77, P8 n141–144): every key letter maps to the correct definition, and every German note matches (e.g. "Schulende c", "Premiere a", "Wettkampf d", "geflügeltes Wort c", "Remis a", "Summe b", "Rivale d", "Verbot c", "Konto b", "befolgen d", "Triple a", "Urteil c", "Einbruch a", "Unentschieden d", "Urne b").
- Conditional / passive / error clinic verified: n106 "If England won in Adelaide, the series ___ stay alive." → would; n107 "City ___ found guilty of 114 charges." → were; n108 "The verdict are 958 pages." → "The verdict is 958 pages long."; n109 "City was found guilty." → "City were found guilty." (British plural, standard UK usage); n110 "14 million records was taken." → "were taken"; n111 "If England win …" → won.
- P8 Tom passage keys verified against the passage text: n129 A (teacher in Manchester), n130 B (958 pages), n131 C (cricket ball), n132 B (class reading about the verdict).
- P8 cloze weekdays check out (Dec 7 Mon, Dec 8 Tue, Dec 9 Wed, Dec 11 Fri "The darts start", Dec 12 Sat "watches", Dec 13 Sun).
- Q150 key kept in English ("open question — see the writing box; model text in the box", note in German).

Note: my first dump invocation passed a relative output path, so the two registry JSONs briefly landed in the edition dir and core-en dir; I moved them to my scratch immediately (both dirs verified clean afterwards) and re-ran the freeze diff to confirm the SVGs my dump regenerated are content-identical (same per-page counts; JSON identical apart from relative-vs-absolute path strings in the header). The four product hashes above were re-checked after that and still match.

## 5. Facts — re-checked against fresh sources (2026-12-07)

Every factual claim was checked against sources dated Dec 6–7, 2026. All confirmed; nothing failed. Highlights:

- **Man City:** 114/115 charges, 958-page verdict published Sun Dec 6 2026, £830.69m owner money disguised as sponsorship; commission found revenues inflated and costs reduced by **more than £900 million** (Wikipedia / theScore / Oldham Times / Supersport — the £900m figure confirmed, closing the one open item from round 1); Al Mubarak sanctioned the scheme, Soriano & Pearce misled the commission, Mansour not aware, appeal lodged Oct 1, decision expected 2027, no punishment yet, "clear material errors"/"unsafe" quote. Table: City 2nd on 27 pts after 14 games.
- **Buffett:** died peacefully Tue Dec 1 2026, aged 96, chairman emeritus; Greg Abel CEO since Jan 1 2026; Howard Buffett chairman Sep 18 2026; fortune ~$150–160bn; Berkshire ~$1 trillion. (Q92 key Greg Abel: the article frames Abel as the CEO successor; Howard succeeded as chairman. The exercise is grounded in the article's sentence.)
- **Woolworths:** disclosed Fri Dec 4 2026, ~14m records (names, DOB, addresses, emails, phones, Everyday Rewards numbers); no credit-card/bank/password/government-ID data; NZ not affected; app/website restricted; dark-web seller claims 10.3m records, sample published Dec 7, Woolworths has not verified it. "May be the biggest data breach in Australian history" is hedged with "may be" (one source calls it likely second-largest — the hedge stands).
- **Meta / Australia ban:** 1,536,000 accounts removed (1,059,000 Instagram + 477,000 Facebook), announced Sun Dec 6 2026, as of Nov 30 2026; more than 750,000 reported at end of June 2026; ban effective Dec 10 2025; first anniversary Thu Dec 10 2026. Government proposed doubling max fine to A$99m (= double the $49.5m maximum; one source says A$109m — outlier). eSafety July 2026 survey: 81% (81.5%) of under-16s still using ≥1 age-restricted platform in March 2026, down from 86% (85.9%) before the ban; published July 31 2026.
- **GTA VI:** launched Thu Nov 19 2026 on PS5/Xbox; 32.5m pre-release units; $3.79bn day-one retail sales, biggest entertainment launch in history; Metacritic 99; Alinea Analytics estimate (Nov 27): ~53m copies and $4.7bn in first week — paper correctly attributes it as "one research firm estimated".
- **Ireland women:** beat Poland 2–0 (3–0 agg) Sat Dec 5 2026 at Aviva, qualify for 2027 WWC in Brazil.
- **Euro 2028 draw:** Sun Dec 6 2026, Belfast; Group B = loser of Spain/France + Republic of Ireland + North Macedonia + Armenia. Paper's "against one of Spain or France, plus North Macedonia and Armenia" ✓.
- **Alex Dunne:** F2 champion, Abu Dhabi, Sun Dec 6 2026, first Irish F2 champion; rival Nikola Tsolov crashed out on the first lap (Turn 1).
- **Ciara Mageean:** died Sun Nov 1 2026, aged 34, European 1500m champion; paper's "died last month" ✓ (press date Dec 7).
- **Ashes:** 3rd Test Dec 17–21 Adelaide Oval; Australia lead 2–0 after eight-wicket wins in Perth (two days) AND Brisbane (chased 65, won by 8 wickets); Tongue in for Atkinson; Wood already out with left-knee injury recurrence; Cummins returns after back injury; 3rd Test is a day Test with red ball (first ball 10am local; only third red-ball Test at Adelaide since 2015); a draw keeps the Ashes for Australia; two more Tests follow (Melbourne, Sydney).
- **SPOTY:** shortlist exactly Amy Hunt, Harry Kane, Josh Kerr, Luke Littler, Rory McIlroy, Matt Weston; announced Mon Dec 7 2026; ceremony Sun Dec 13, Salford (MediaCityUK), 5:45–7:15pm BBC One.
- **I'm a Celebrity:** final Mon Dec 7 2026, 9pm ITV1; finalists Wayne Rooney, Chloe Burrows, Leigh Francis; Rooney 1/10, William Hill's biggest-ever favourite; no cash prize (crown/sceptre/throne only).
- **Strictly:** final Sat Dec 19 2026, 6:30pm BBC One; semi-final Sat Dec 12, two new routines each; hosts Emma Willis, Josh Widdicombe, Johannes Radebe; judges Shirley Ballas, Craig Revel Horwood, Motsi Mabuse, Anton Du Beke; Glitterball decided by public vote; Christmas special Fri Dec 25, 5:20pm.
- **Films:** Avengers: Doomsday UK Wed Dec 16 2026; Dune: Part Three UK Fri Dec 18 2026 (two days apart ✓); Dune previews Tue Dec 15; Downey Jr. as Doctor Doom; Villeneuve adapts Dune Messiah.
- **Bank of England:** decision Thu Dec 17 2026, 12 noon; Bank Rate 4%, raised from 3.75% on Nov 5 2026, 8–1 vote, first rise in more than three years. "64 of the 65 economists in a Reuters poll expect a hold until February" — **confirmed**: Reuters poll Nov 11–13, 64 of 65 expect a hold, most expect the next hike in February, peak 4.25%. "About 75%" market chance of a rise to 4.25%: sources give ~80% (mid-Nov), 77.7% (Dec 5) — a fair approximation, flagged as known in the KIT. "November's inflation figures come out on Wednesday, December 16, the day before" — **confirmed**: ONS publishes November CPI Wed Dec 16 2026 at 7am; the paper states no November figure (it was not yet out at press time). ✓
- **Energy:** Ofgem cap +26% from Jan 1 2027, £1,723 → £2,166 (+£443), announced Nov 25 2026; £100 Household Energy Payment to ~20m households in England, councils to start paying from Jan 4 2027; ~20m households on standard variable tariffs affected.
- **Darts:** World Championship Dec 11 2026 – Jan 3 2027, Alexandra Palace Great Hall first time, ~180,000 fans, £5m fund, £1m winner; Littler (19) defending champion vs Christian Kist opening night, going for third title in a row; Round 1 Dec 11–19; final Sun Jan 3.
- **Christmas Number One:** 75th; counting week Fri Dec 18 – Thu Dec 24 11:59pm; announced Christmas Day Fri Dec 25 on BBC Radio 1, 1–3pm, first Christmas Day reveal since 2020; Wham! "Last Christmas" No.1 in 2023 and 2024, bookmakers' favourite; Kylie Minogue won 2025 with "XMAS"; Olivia Rodrigo "take me home (4 christmas)", Elton John & CMAT "Step Into Christmas" (Amazon Original), James Blunt "Another Year" (Nov 27, supports Médecins Sans Frontières), Lana Del Rey "Calico Christmas" (Dec 4) — all on the Official Charts Company's 30-song contenders list (Dec 2 2026).
- **Premier League:** after 14 games Arsenal 31, Man City 27, Liverpool 25; Matchweek 16 Sat Dec 19 – Mon Dec 21; Liverpool–Tottenham Sat 5:30pm ✓ and Arsenal–Man Utd Sun 4:30pm ✓ (kickoff times confirmed against multiple fixture sources).
- **School term dates:** England/Wales break up Fri Dec 18, back Mon Jan 4; Northern Ireland holiday Mon Dec 21 – Fri Jan 1; Scotland back Tue Jan 5 or Wed Jan 6 — all confirmed exactly as printed.
- **Met Office:** "A mild, wet and windy start to December is expected across the UK" — verbatim from metoffice.gov.uk (Nov 30, 2026). ✓
- **Dates/weekdays:** verified with `date -d` (Europe/London): Dec 6 Sun, Dec 7 Mon, Dec 10 Thu, Dec 13 Sun, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 24 Thu, Dec 25 Fri, Jan 1 2027 Fri, Jan 3 2027 Sun, Jan 4 2027 Mon, Jan 5 Tue, Jan 6 Wed, Nov 19 Thu, Dec 1 Tue, Dec 4 Fri, Dec 5 Sat, Nov 5 Thu, Dec 11 Fri, Dec 12 Sat, Oct 1 Thu. All match the edition's stated weekdays.
- **Photo captions:** Wembley 1924 aerial (Newcastle Utd vs Aston Villa — the 1924 FA Cup final, real); Mill Stream, Amersham postcard; Rialto Theatre 1923; Ashes urn in Western Mail Dec 18 1924; Samuel Johnson painted by Reynolds 1772; Library of Congress Main Reading Room by Carol M. Highsmith (public domain). Wembley final and Reynolds date individually re-verified.

## 6. Language / keys / hygiene

- Read the full `.text.md` (52,109 B) end to end, including the answers registry 1–150. German notes/glosses/instructions read consistently; no residual wrong-language strings spotted. Diff of en-de `.text.md` vs core-en `.text.md`: 842 diff lines, all in the German explanation layer as far as inspected (headings, glosses, instructions, captions, P8 notes); English article/stem/headline/key lines unchanged.
- No internal labels/codes/week numbers/"cover" in the rendered text (grep of print text found only "covers" in "£100 covers…"). TO-FILL T1–T6 each exactly once in print text.
- Excerpt in English (shared across natives); ABSTRACT in German with practice framing ("150 Englischübungen … mit deutschen Erklärungen und Antworten auf Seite 8"). Title in the export header is "# The Lucerna · VOL.8 — 14–20 December 2026" — the frontmatter title rule (no masthead name) applies at insert time in `issues/<slug>.md`, which does not exist yet for this edition; the core's own export header has the same form, so this is a pipeline artifact, not an edition defect.
- No international politics in the edition; EN non-US news preference respected (content is UK/Australia/Ireland-focused).
- Known non-defects carried from core (per KIT, not re-litigated): "about 75%" market figure; P5 photo two-letter "CE." sliver (part of the PD source photo).

## 7. Cards — all 8 viewed by me, no layout defect found

- **P1:** masthead/kicker/badge fit; TO-FILL T1/T2 boxed; IN BRIEF intact; Lightning Quiz Q7–10 clean; footer "Seite 1 von 8".
- **P2:** clean; "In London, the shortest day has less than eight hours of daylight" (London Dec 21 ≈ 7h49m — true).
- **P3:** E1 "two days" visible twice; T3 boxed; "Christmas special follows six days later" (Dec 19 → Dec 25 = 6 days ✓).
- **P4:** E2 sentence with "already" visible; E3 daylight box visible; T4/T5 boxed; "Knights of the Willow" German quotes render correctly.
- **P5:** E4 "more than double" visible; photo's small "CE." sliver at bottom-left is the known non-defect (part of the PD source photo, carried from core).
- **P6:** clean; T6 boxed; arithmetic £1,723 → £2,166 = +£443 = 25.7% ≈ 26% ✓.
- **P7:** all 8 golden sentences + attributions in middle column (see §1); drills, error clinic, toolbox, Readers' Corner, example letter, NEXT WEEK VOL.9 all clean.
- **P8:** clean; answers end above footer; model text present; cloze weekdays check out.
- No overlap, spill, cut glyphs, widows, or occlusion seen on any card.

## 8. Issues found

None.

## Method note

Independent verification throughout: cascade fixes checked against core-en build 7 sources and the rendered cards/PDF text layers, not the fix agent's claims; facts re-checked against fresh web sources on 2026-12-07; gates re-run with the venv python; registry dumped independently for both editions and compared; freeze removed strings read in full (239/239); all 8 cards viewed. Scratch evidence in `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proofread-en-de-r2-dec07/` (print.txt, web.txt, print-layout.txt, web-layout.txt, run.log, p8-extract.log, p8-compare.log, occlusion.log, boxtitle.log, spill-r2/, freeze-baseline.log, freeze-diff.log, freeze-diff.json, freeze-diff-r2.json, freeze-removed-r2.txt, registry-en-de-r2.json, registry-core-r2.json, dump_reg_r2.py, de/core-p7-attr crops).

**Verdict: FINAL — 0 issues.**
