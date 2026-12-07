# Proofread round 1 — INDEPENDENT — 2026-w51-en-nl

- **Edition:** 2026-w51-en-nl (English target, Dutch reader explanations), VOL.8, week 14–20 December 2026
- **Proofreader:** independent round 1; did not build this edition and did not do the builder's self-pass
- **Date:** 2026-12-07
- **Scope:** full round on the RENDERED product — all 8 cards viewed end to end, print + web PDFs, text export, SVGs; all mechanical gates re-run by me from scratch; target-content facts re-checked against fresh web search on 2026-12-07. The builder's proofread-round1.md was read but nothing in it was taken on trust.

## 0. Artifacts verified on disk (measured myself)

| File | Bytes | SHA-256 | Matches claim |
|---|---|---|---|
| The-Lucerna-VOL8-en-nl.pdf (print) | 16,613,530 | 919112366421b6a2c02de230dd07b680797029cbd2027401c5bfe3192b058cdb | yes |
| The-Lucerna-VOL8-en-nl.web.pdf (web) | 1,840,056 | e7fb60151dd7d3a0ecd6f17a02b8415a3bab17913090bcda47b4de5a8247521c | yes |
| 2026-w51-en-nl.text.md | 51,589 | 02be36e650a10b891693c5f45fe723ddc18b6c1a4da4c3fefb32756b23b8c5d8 | yes |
| ABSTRACT.txt | 401 | f0911cfd075f3998551f73cbbefe562699ae6fd58a8965a90760e07ca67b4425 | yes |

Both PDFs are 8 pages. Print vs web extracted text byte-identical (46,728 bytes, `cmp` clean).

## 1. P8 last baseline — adjudicated (task item 1)

The builder claimed the P8-keys last baseline is y=2562.8 SVG units, "2.8 units past the 2560 guide", "identical to the core". **The number 2562.8 is wrong; the conclusion is right.**

Measured by me, two independent ways:

- **From the SVG** (`svg/p8-test.svg`, `<text>` y attributes = baselines, excluding the footer at y=2624): last baseline above the footer rule is **y=2558.78**, text "energierekening vanaf januari is £2.166) · 87. D (de …".
- **From the rendered print PDF** (PyMuPDF span origins = baselines, page 8): last baseline above the footer rule is **1919.09 pt = 2558.78 SVG units**, same span. Core print PDF gives the identical 1919.09 pt / 2558.78 units.

Comparison: core-en 2558.78; en-zh-cn 2558.78; en-es 2558.78; en-de 2558.78. No baseline falls in [2560, 2596) in any of them. The builder's 2562.8 is ~4 units above the true baseline — consistent with measuring a glyph-bbox bottom (descent) instead of the baseline. **Adjudication: 2558.78 is real, it is 1.22 units INSIDE the 2560 guide, 37.2 units clear of the footer rule at 2596, and byte-identical to the core and all three en-family siblings. Not a defect.** (The wrong number in the builder's report is a record error, not a product defect; see §7 observations.)

Font minima (PyMuPDF, print PDF): P8 min 11.25 pt, whole-document min 11.25 pt — at the SOP §1.1 target, above the 9.75 pt floor. Flow cursor P8-keys 2532/2560, consistent.

## 2. P1 SEARCHES caption fix — verified at 2× (task item 2)

Cropped the SEARCHES box from the P1 card and viewed it at 2×. The shortened caption "De zoekbelangstelling verandert overdag." fits inside the box with clear margins on both sides, reads correctly, and the box (title, subtitle, 5 bars, 3 caption lines) is clean. boxtitle gate confirms: 22 titles, 193 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal (build 1's +63.5 px defect is gone).

## 3. Mechanical gates — all re-run by me (task item 3)

- **run.py** (in a scratch copy only, never in the edition dir): rc=0, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE; TOTAL 150; MODEL 99 words. The re-run reproduced the edition SVGs **byte-identically** (all 8 sha256 match), and the edition SVGs were re-hashed afterwards — **unchanged** (WEEKLY-KIT §5 hashes match).
- **dump_reg.py:** registry 150; by page 10 / 17 / 18 / 18 / 18 / 18 / 12 / 39; by level A2 58 / B1 68 / B2 24; types match the KIT (Maak de zin af 33, Meerkeuze 45, Herschrijven 16, Koppel de woorden 20, Grafieken lezen 6, Vul de gouden zin in 6, Voorwaardelijke wijs 1, Lijdende vorm 1, Verbeter de fout 4, Gatentekst 8, Parafrase 4, Dialoog 5, Schrijven 1).
- **freeze.py baseline** (core self-reproduction): 8/8 SVGs byte-identical; shipped core SVGs unchanged.
- **freeze.py diff** (core vs edition): added CJK only U+3000 ×9; added Latin 277. The builder reported 274 — the +3 is explained: the core has been fixed since the builder ran the diff, and the 3 extra strings are exactly the two known core-error sentences (see §6). I reviewed **every** added and removed string: all added strings are Dutch explanation layer except the two known-error English fragments; all removed strings are furniture, glosses, instruction labels, Readers' Corner paras, or P8 answer-note wrap fragments except the two fixed core sentences. No article text, headline, stem, or key removed or added.
- **p8.py extract:** noted set 74/150 (same as core). **p8.py compare** (with `--total 150`; without it the tool exits rc=2 — tool quirk, not a gate failure): CLEAN, missing=[], extra_count=0, keydiff=[150] (Q150 translated label only).
- **occlusion_audit.py:** selftest OK (all 6 planted classes fired), 0 flags.
- **boxtitle_check.py:** 0 DEFECT, 0 OBSERVE, 0 marginal (see §2).
- **spill_sweep.py:** 36 boxes, 151 candidates, 0 SPILL, 151 OBSERVE.
- **pdftotext print vs web:** byte-identical, 46,728 bytes.

## 4. D2 watch — glyph gaps (task item 4)

Measured on the rendered print PDF (PyMuPDF word bboxes, all 8 pages): global minimum inter-word gap **1.71 pt**; zero gaps < 1 pt; zero eaten spaces. The two sub-2 pt gaps are arrow glyphs, not word junctions: P3 "A2 → B1" (1.91 pt, level badge) and P8 "(win → won)" (1.71 pt, answer note). Every "Uitleg —" gloss junction, the P1 top strip ("WEEKLY IN ENGLISH / Eén keer per week / Echt leven, in het Engels"), the kicker, the learners' line, and all 8 footers measure ≥ 1.71 pt. The pdftotext rendering of the tracked top-strip caps ("E…n keer p er week") is the same extraction artifact the core's own print text shows ("On e issue a week") — not a rendering defect. **The D2 defect is NOT present in this Latin/Latin edition.**

## 5. Fresh fact-check of the TARGET content (task item 5)

Re-checked against fresh web search on 2026-12-07 (not the builder's or the core proofreaders' checks). Confirmed:

- **Man City verdict:** full 958-page decision published Sun Dec 6; guilty on 114 of 115 charges; £830.69m disguised sponsorship; >£900m inflated/disguised; appeal lodged Oct 1 (against the Sep 29 Core Decision — this resolves the apparent "appeal before verdict" oddity in the P1 text: the decision was Sep 29, the full text published Dec 6); "clear material errors" / "unsafe"; Al Mubarak sanctioned, Soriano/Pearce misled, Mansour not knowing; 40–50 point deduction as report only; decision expected 2027; no sanctions yet.
- **SPOTY:** six confirmed (Amy Hunt, Harry Kane, Josh Kerr, Luke Littler, Rory McIlroy, Matt Weston); show Sun Dec 13, Salford, 5:45–7:15 p.m.; hosts Balding/Logan/Scott.
- **I'm a Celebrity:** final Mon Dec 7, 9 p.m. ITV1; finalists Rooney, Burrows, Francis; Rooney 1/10 favourite; no cash prize.
- **Strictly:** final Sat Dec 19, 6:30 p.m. BBC One; semi-final Sat Dec 12; Christmas special Fri Dec 25, 5:20 p.m.; hosts Willis/Widdicombe/Radebe; judges Ballas, Revel Horwood, Mabuse, Du Beke; Glitterball by public vote.
- **Christmas No.1:** 75th; counting week Fri Dec 18 – Thu Dec 24, 11:59 p.m.; announced Christmas Day, BBC Radio 1, 1–3 p.m.; first Christmas Day reveal since 2020; Wham! No.1 in 2023 and 2024; Kylie Minogue won 2025.
- **Films:** Avengers: Doomsday UK Wed Dec 16 (RDJ as Doctor Doom; Fantastic Four + X-Men share a film with the Avengers); Dune: Part Three Fri Dec 18; previews Tue Dec 15; Villeneuve adapts Dune Messiah. (See §6 for the "three days" error.)
- **Ashes:** 3rd Test Thu Dec 17 – Mon Dec 21, Adelaide Oval; Australia lead 2–0 after eight-wicket wins in Perth and Brisbane; draw keeps the Ashes for Australia; Cummins returns. (See §6 for the Tongue/Wood error.)
- **Ireland:** women beat Poland 2–0 Sat Dec 5, 3–0 aggregate, qualified for the 2027 Women's World Cup in Brazil; Ciara Mageean died Nov 1, 2026, aged 34 (European 1500 m champion, Rome 2024) — confirmed via UK Parliament EDM and AP; Alex Dunne F2 champion Sun Dec 6 in Abu Dhabi, rival crashed on lap 1; Ireland's first F2 champion.
- **Euro 2028 draw:** Sun Dec 6, Belfast; Group B = Spain/France loser, Republic of Ireland, North Macedonia, Armenia — confirmed via UEFA.
- **PL Matchweek 16:** table after 14 games Arsenal 31, Man City 27, Liverpool 25; fixtures Liverpool–Tottenham Sat Dec 19, 17:30; Arsenal–Man Utd Sun Dec 20, 16:30.
- **Woolworths:** disclosed Fri Dec 4; ~14 m records; names/DOB/addresses/emails/phones/Rewards numbers; no cards/bank/passwords/IDs; NZ unaffected; dark-web seller KrimCo claims 10.3 m records, sample published Dec 7, Woolworths has not verified; app/website restricted.
- **Bank of England:** decision Thu Dec 17, 12 noon; Bank Rate 4%, raised from 3.75% Nov 5, 8–1 vote, first rise in more than three years; November inflation figures Wed Dec 16; Reuters poll of 65 economists (Nov 11–13) found 64 expecting a hold until February.
- **Energy cap:** £1,723 → £2,166, +£443, +26%, £100 payment for ~20 m households from Jan 4, Citizens Advice "less than two weeks".
- **Buffett:** died Tue Dec 1, aged 96, peacefully, no cause given; Greg Abel CEO since Jan 1, 2026, from Edmonton; Howard chairman Sep 2026; fortune ~$150–160 bn; built Berkshire from a struggling textile mill into a ~$1 trillion company; fortune to charitable foundations.
- **GTA VI:** launched Thu Nov 19 on PS5/Xbox; 32.5 m pre-release units; $3.79 bn day-one retail sales; Metacritic 99; Alinea estimate ~53 m copies / $4.7 bn first week.
- **Darts:** Fri Dec 11 – Sun Jan 3, Alexandra Palace Great Hall first time, ~180,000 fans, £1 m winner / £5 m total; Littler vs Kist opening night; final Sun Jan 3.
- **Meta / Australia ban:** 1,536,000 accounts removed (1,059,000 IG + 477,000 FB); double the 750,000 at June 30; counts accounts not children; eSafety July survey 81% of under-16s still on a platform (down from 86%); proposed A$99 m max fine (current A$49.5 m doubled); ban took effect Dec 10, 2025; first anniversary Thu Dec 10, 2026.
- **Schools:** England/Wales most break up Fri Dec 18, back Mon Jan 4, 2027; NI closure Mon Dec 21 – Fri Jan 1; Scotland back Tue Jan 5 or Wed Jan 6; "check your own school" caveat present.
- **Solstice / weather:** Mon Dec 21; London daylight 7 h 49 m (< 8 hours); Met Office December outlook "mild, wet and windy start" matches the P2 sentence.
- **Weekday check:** all 20 dates used in the edition verified with `date -d` (Europe/London) — Dec 5 Sat, Dec 6 Sun, Dec 7 Mon, Dec 10 Thu, Dec 11 Fri, Dec 12 Sat, Dec 13 Sun, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 25 Fri, Jan 1 Fri, Jan 4 Mon, Jan 5 Tue, Jan 6 Wed, Nov 19 Thu, Dec 1 Tue. 0 mismatches.
- **Story mix (EN non-US preference):** lead and major stories UK/AU/CA/IE/NZ. Two US-origin items (Buffett obituary, GTA VI) are global stories; no US politics; no international politics anywhere.

Apart from the two known core errors in §6, every dated/factual claim I checked is correct.

## 6. En core errors (known, cascade pending)

These two errors are in the edition because it was built from the PRE-FIX en core. They are already being fixed in the core and will be cascaded to this edition with a fresh re-proof afterwards. **They are NOT counted in my verdict.** I fresh-checked both against fresh sources (see §5) and confirm both are real errors.

### E1 — "three days apart" (P3)

- **Locations in this edition:** `content34.py:17` (P3 lede + closing sentence, one paragraph); `content7.py:52` (P7 golden sentence); `content7.py:69` (Q102 stem); `ABSTRACT.txt:1` ("twee blockbusters in drie dagen"); `2026-w51-en-nl.text.md:335, 845, 877`.
- **Error:** "Two of the biggest films of the year open three days apart." / "Two films, three days — and one very busy cinema." Avengers: Doomsday opens in UK cinemas Wed Dec 16; Dune: Part Three opens Fri Dec 18 — **two** days apart (confirmed by Radio Times, ornapo, Filmoria, and Marvel's UK trailer: "two days before its US release").
- **Fix (cascade):** "open two days apart"; closing sentence → "Two films, two days — and one very busy cinema."; golden sentence + Q102 stem → "Two films, two days — and one very busy cinema." / "Two ___, two days — …"; abstract → "twee blockbusters in twee dagen".
- **WARNING — the core fix in progress is incomplete:** the core's `content34.py:17` now reads "open two days apart" but the SAME paragraph still ends "Two films, three days — and one very busy cinema."; `content7.py:52, 69` still say "three days"; the core `ABSTRACT.txt` still says "two blockbusters open in three days". The cascade must fix all five instances (4 in this edition + the core abstract), not just the lede. The en-fr and en-de sibling abstracts carry the same error ("en trois jours" / "in drei Tagen").

### E2 — Tongue / Wood (P4)

- **Location in this edition:** `content34.py:106`; `2026-w51-en-nl.text.md:451`.
- **Error:** "England have made one change: Josh Tongue comes in, and Mark Wood is out with a knee injury." Fresh sources (TNT Sports, ICC, Wisden, ESPNcricinfo via reprints) confirm: **Tongue replaced Gus Atkinson** — England's only change for the Adelaide Test; **Wood was already ruled out for the rest of the series** after Perth with the recurrence of a left knee injury, and was not available to be "out" for this Test.
- **Fix (cascade):** "England have made one change: Josh Tongue comes in for Gus Atkinson. Mark Wood is out of the rest of the series with a knee injury." (This is exactly the wording the core now carries.)
- Note: error #2 has a single instance; the core fix for it is complete.

## 7. Confirmations (task item 7)

- **TO-FILL ×6 verbatim from core:** T1–T6 all present, boxed, in the edition text.md (6 occurrences of "TO-FILL", same as core) and on the cards (P1 T1/T2, P3 T3, P4 T4/T5, P6 T6). No winner/result/decision stated as fact anywhere.
- **Ex. 71 key "accounts" unchanged:** registry key value "accounts" byte-identical to the core. All 150 answer key values byte-identical to the core except Q150's translated label (see below).
- **P2 weather box verbatim:** "December starts mild, wet and windy", "temperatures several degrees above average", "cold can come back quickly" — all present verbatim; no invented temperatures.
- **F-MAIL:** editor's example letter ("Dear Lucerna, I read the Woolworths story…") carried over verbatim in English; the disclosure and Readers' Corner paras are translated into Dutch ("Deze brief is door de redactie geschreven, alleen om de vorm te laten zien. Het is geen lezersbrief. …"); no reader letter invented; promise rolled to VOL.9.
- **No CJK in the edition except U+3000 separators (added vs core):** freeze diff added CJK = U+3000 ×9 only. The brackets (U+3010/U+3011, 6×) are the core's own TO-FILL markers, present identically in the core text.md and SVGs. The three CJK characters on P1 (U+4E09/U+8272/U+86FE) sit inside `<title>Lucerna 三色蛾</title>` — the moth logo's accessibility title, not rendered text, identical in the core.
- **ABSTRACT.txt is Dutch practice framing:** "150 Engelse oefeningen over de onderwerpen van deze week — Manchester City schuldig bevonden aan 114 aanklachten, de derde Ashes-Test in Adelaide, twee blockbusters in drie dagen, de finale van Strictly, een jaar verbod op sociale media voor Australische jongeren onder de 16, en het datalek van Woolworths — voor leerlingen van niveau A2 tot B2, met Nederlandse uitleg en antwoorden op pagina 8." One line, Dutch, real topics, 150 exercises, A2–B2. (It repeats known error E1, "in drie dagen" — see §6.)
- **Q150:** key label translated ("open vraag — zie het schrijfblok; voorbeeldtekst in het blok (Beoordeeld op inhoudspunten)"), legitimate; the model text is byte-identical to the core (99 words; 101 tokens incl. 2 standalone em-dashes, counted independently from the card text).
- **Text.md diff (core vs edition, 822 lines):** 205 removed / 207 added lines; every removed line is explanation-layer or export-header metadata; all 150 answer lines differ only in the (translated) type name and parenthetical note — the key value itself is identical in all 150 cases (verified programmatically; the single apparent mismatch, Q150, is the translated label above).
- **Cross-references:** "IN THIS ISSUE" p.2–p.8 titles and levels match the actual pages; P1 "IN BRIEF" pointers (ASHES p.4, DARTS p.5, BREACH p.6) correct; P7 golden sentences all 8 verified verbatim against the articles with correct page attributions (P1, P2, P3, P4, P5, P6 ×2, P3); P7 NEXT WEEK VOL.9 preview items (solstice Mon 21, Christmas Day Fri 25, Harry Potter premiere Fri 25, darts final Sun Jan 3) verified.
- **Dutch layer reads correctly:** spot-checked all glosses, instructions, and notes; correct Dutch throughout (e.g. "Een vonnis beëindigt het geschil, of start het hoger beroep.", "Herschrijf met will + werkwoord (beloften en dingen die gaan gebeuren).", "Antwoorden op pagina 8. Zoek ze op via het vraagnummer."). No English residue in the explanation layer; no Dutch in the target content.
- **Reader-facing sweep** (print text, case-insensitive): no w51 / sop / proofread / registry / lint / week 51 / TODO / FIXME / Ukraine / Gaza / Putin / Trump. "cover" ×2 are the verb "covers" (energy-bill sentence + Q97 answer note), same as the core. VOL counts match the core pattern (1× "VOL. 8" masthead wrap, 1× VOL.7, 11× VOL.8, 8× VOL.9).
- **Cards (all 8 viewed):** no overflow, overlap, cut-off text, or footer intrusion on any page. P8 answers block ends at baseline 2558.78, clear of the footer. The P5 Ally Pally photo sliver ("CE." at the bottom-left edge) is part of the PD source photo, identical in the core, negligible (core round 2/3 noted the same).

## 8. Observations (not counted — not product defects)

- **Builder's P8 number (§1):** proofread-round1.md says the last baseline is 2562.8; the true baseline is 2558.78 (measured twice). The product is fine; only the builder's record number is off. No fix needed in the edition.
- **Abstract omits the paper name:** the en-nl abstract does not name "The Lucerna" (SOP §9 lists the paper name among abstract contents), but it follows the W50 en-nl precedent for this pair exactly (that abstract also opens "Nieuws van 7 tot 13 december 2026: …" with no masthead name). The en-fr/en-de W51 abstracts do include it. Not counted as an issue; flagging so the pair convention can be settled once, centrally.
- **Builder's F2 note:** the three_way_check.py (c) filter fix ("Completar la frase" → "Maak de zin af", 31 checked, 0 missing) was a gate-script fix in scratch, not a product defect. Verified the outcome independently via p8.py compare (CLEAN) and the programmatic 150-key comparison above.

## 9. Method note

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-en-nl-dec07/` (run-proof.log, svg-hashes-before/rerun, freeze-diff-proof.txt/.json, p8-extract/compare-proof.txt, occlusion/boxtitle/spill-proof.txt, print-proof.txt, web-proof.txt, text-diff-proof.txt, p1-searches-2x.png). `run.py` was executed only in the scratch build copy; the edition dir's SVGs were re-hashed afterwards and are unchanged. No commit, no push. Nothing under `production/2026-w50/`, `issues/`, `covers/`, or `hidden_files/w50/` was touched.

**Verdict: FINAL — 0 issues.**
