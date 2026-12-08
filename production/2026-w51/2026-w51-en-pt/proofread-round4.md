# Independent proofread — round 4 — 2026-w51-en-pt

- Edition: `2026-w51-en-pt` (English target, Portuguese reader explanations), VOL.8, week 14–20 December 2026
- Proofreader: independent round 4, after the P7 attribution spacing fix (SOP §8), 2026-12-07
- Scope: the rendered product — cards (`cards/*.png`), print + web PDFs, text export, `ABSTRACT.txt`, SVG sources — not the fix agent's claims. Every claim below was re-measured independently, from scratch.
- Core for comparison: `production/2026-w51/core-en/` (FINAL, build 7).
- Scratch: `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proofread-en-pt-r4-dec07/`
- No commit, no push, no edition file modified by this round (`run.py` ran only in the scratch copy; no render was performed — cards/PDFs/SVGs are the shipped artifacts).

## Product SHAs (measured — match the task's verified values exactly)

| Product | Size | SHA-256 |
|---|---|---|
| `The-Lucerna-VOL8-en-pt.pdf` (print) | 16,620,366 B | `3722868784e52617f1fc9ef1bedd900eb8415e16260377d90b0e5430e16d1258` |
| `The-Lucerna-VOL8-en-pt.web.pdf` (web) | 1,846,896 B | `e6ed5f1044cbd92191eb88487dcefe5532cf7b88cb3c2163a1d9d805f251f5b1` |
| `2026-w51-en-pt.text.md` | 52,232 B | `5f0a1ebc5cdb4452f5961300ce5e38c022fac4c6b00b862e6e945f5d21ba790c` |
| `ABSTRACT.txt` | 445 B | `4ff9569c6f9674306596c11b9f6cb6d8fe84661f572c0a1ed6d1ce508526691d` |

## Verification item 1 — P7 fix: orphaned 8th golden-sentence attribution (verified in SVG and on the card)

- SVG (`svg/p7-lang.svg`, parsed directly): **all 8 attributions at x=538.5** (middle column) — y=1639.11, 1767.65, 1896.19, 2024.73, 2153.27, 2281.81, 2410.35, **2538.88**. Zero attributions in the drills column.
- The 8th quote sits at y=2460.54/2489.21 ("The race is open — and the songs are already playing.") and its attribution "—— From page 3 of this issue." is **directly under it at y=2538.88**, same column — the fix agent's claimed coordinates reproduce exactly.
- Drills column top is clean: THE DRILLS at y=228, then the instruction lines (y=274.5/304.2/333.95). No orphaned text above y=228 in the drills column.
- Card check (p7-lang.png, full view + 2× zoom of the golden block): 8 quotes + 8 attributions one-to-one, each attribution directly under its quote; the 8th attribution sits at the bottom of the middle column, clear of the footer. **The 1.22 line-height quotes read normally** — two-line quotes have clear inter-line space, no crowding, no collision with the attribution lines below them. Judged on its merits, the tighter leading is invisible as a defect.
- `content7.py:60-61` confirms the shipped values: golden-quote line-height 1.22, attribution 1.30. Only `p7-lang.svg` changed vs the cascade build (hash `e90970bb67fc9f9e`); the other seven SVGs reproduce byte-identically (see gates).

## Verification item 2 — P8 last baseline (measured, not the flow cursor)

- True last baseline (max-y of the 15pt answers-flow text nodes in `p8-test.svg`): **2558.78** — identical to core-en (2558.78). The flow cursor (2493) is not a measurement; the KIT/FIX-LOG "2558.8/2558.78" is confirmed.
- The last baseline sits 1.22 units above the 2560 guide; footer rule at y=2596; footer text baseline at y=2624. Descender ink to ~y=2561, then 33+ clear rows to the rule. Visually confirmed on the P8 card and on a zoomed crop of the answers zone: the final line ("150. pergunta aberta: texto modelo no quadro (avalia-se pelo conteúdo)") ends well clear of the footer; no clip, no intrusion.
- Minor prose note (NOT an issue, product is correct): FIX-LOG says "footer text from y=2608" — the measured footer text baseline is y=2624, in **both** this edition and core-en. The product matches core exactly; only the log's figure is off.

## Verification item 3 — E1–E4 cascade still in place

- E1: "two days" 4× in text.md (lede, closing sentence, golden sentence, Q102 stem) and 4× across the SVGs; "three days" 0× in `content*.py`, `ABSTRACT.txt`, text.md, all 8 SVGs, and both PDF text layers. ABSTRACT "em dois dias" unchanged.
- E2: full sentence present in text.md and on the P4 card: "England have made one change: Josh Tongue comes in for Gus Atkinson. Mark Wood is already out of the rest of the series with a knee injury." Old wording 0× everywhere.
- E3: "played in daylight, with a red ball" present; "under lights" 0× everywhere. WHY ADELAIDE? box reads in full on the P4 card.
- E4: "more than double the 750,000" present; "That is double the" 0× everywhere.

## Verification item 4 — facts, re-checked against fresh sources retrieved this round

Every dated/factual claim below was checked against sources retrieved 2026-12-07 (not carried over from earlier rounds). Weekdays re-verified with `date -d` (Europe/London): Dec 1 Tue, Dec 4 Fri, Dec 5 Sat, Dec 6 Sun, Dec 7 Mon, Dec 10 Thu, Dec 11 Fri, Dec 12 Sat, Dec 13 Sun, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 24 Thu, Dec 25 Fri, Jan 3 2027 Sun, Jan 4 2027 Mon, Jan 5 Tue, Jan 6 Wed — all paper usages correct. Arithmetic re-checked: 1,059,000 + 477,000 = 1,536,000; 1,536,000 / 750,000 = 2.048; £2,166 − £1,723 = £443 (25.7% ≈ 26%); Dec 7 → Dec 19 = 12 days; Dec 19 → Dec 25 = 6 days; Dec 21 → Dec 25 = 4 days.

- **Man City verdict:** 114 of 115, 958 pages, published Sun Dec 6 (largely unredacted), appeal lodged Oct 1, hearing "shortly", decision expected 2027, no punishment decided; £830m+ disguised Abu Dhabi sponsorship; Al Mubarak sanctioned the scheme and gave evidence he knew to be untrue; Soriano/Pearce misled the commission; Mansour found not to have known. All confirmed (Premier League / Reuters / Athletic reporting). The "40 to 50 points" figure is correctly framed as reports only, not a decision.
- **SPOTY:** shortlist of six confirmed (Amy Hunt, Harry Kane, Josh Kerr, Luke Littler, Rory McIlroy, Matt Weston), announced Mon Dec 7, winner Sun Dec 13 live from MediaCityUK, Salford.
- **I'm a Celebrity:** final Mon Dec 7, 9 p.m. ITV1; finalists Wayne Rooney, Chloe Burrows, Leigh Francis; Rooney 1/10, William Hill's biggest-ever favourite; no cash prize (crown/sceptre/throne only). Confirmed.
- **Strictly:** final Sat Dec 19, 6:30 p.m. BBC One; semi-final Sat Dec 12; hosts Emma Willis, Josh Widdicombe, Johannes Radebe; judges Ballas, Revel Horwood, Mabuse, Du Beke; Glitterball decided by public vote; Christmas special Fri Dec 25. Confirmed.
- **Films:** Avengers: Doomsday UK Wed Dec 16, Dune: Part Three Fri Dec 18 — two days apart; Downey Jr. as Doctor Doom; Villeneuve adapts Dune Messiah; previews Tue Dec 15. Confirmed.
- **Christmas Number One:** 75th; counting week Fri Dec 18 – Thu Dec 24, 11:59 p.m.; announced Christmas Day Fri Dec 25 on BBC Radio 1, 1–3 p.m.; first Christmas Day reveal since 2020; Wham! "Last Christmas" No. 1 in 2023 and 2024, bookmakers' favourite; Kylie Minogue won 2025 with "XMAS"; contenders Olivia Rodrigo ("take me home (4 christmas)"), Elton John + CMAT ("Step Into Christmas"), James Blunt ("Another Year"), Lana Del Rey ("Calico Christmas"). All confirmed (Official Charts).
- **Ashes:** 3rd Test Thu Dec 17 – Mon Dec 21, Adelaide Oval; Australia lead 2–0 after eight-wicket wins in Perth and Brisbane; Cummins returns; Tongue in for Atkinson (one change); Wood already out of the rest of the series with a knee recurrence; Will Jacks in the XI, Matthew Fisher in the squad. Confirmed.
- **Ireland women:** beat Poland 2–0 Sat Dec 5, 3–0 on aggregate, qualified for the 2027 Women's World Cup in Brazil; Euro 2028 qualifying draw Sun Dec 6 in Belfast, Group B with the Spain/France loser, North Macedonia and Armenia (UEFA). Confirmed. Mageean: European 1500m champion (Rome 2024), died Sun Nov 1 aged 34 — "died last month" is correct; tributes from across Irish sport, incl. Katie McCabe. Confirmed.
- **Alex Dunne:** Ireland's first Formula 2 champion, Abu Dhabi, after title rival Nikola Tsolov crashed out on the opening lap. Confirmed.
- **Woolworths:** disclosed Fri Dec 4; ~14m records (names, DOB, addresses, emails, phones, Everyday Rewards numbers); no card/bank/password/government-ID data; Everyday Rewards app/website taken offline; dark-web seller claims 10.3m, sample published Dec 7, unverified by Woolworths. Confirmed. "Customers in New Zealand are not affected" — the accessed database holds Australian member/customer records; no source reports NZ customers affected. Accepted as written (same as core FINAL).
- **Bank of England:** decision Thu Dec 17, 12 noon; Bank Rate 4%, raised from 3.75% on Nov 5 by 8 votes to 1, first rise in more than three years; 64 of 65 economists in the Reuters poll expect a hold until February; November inflation figures Wed Dec 16. Confirmed. Chart "about 75% chance of a rise" — sources put the market-implied chance at ~78–80%+; hedged with "about" and already recorded in the KIT as a fair approximation. Not an issue.
- **Energy:** cap +26% from Jan 1, 2027; typical bill £1,723 → £2,166 (£443 more); Government £100 payment to ~20m households in England from Jan 4; Citizens Advice: £100 covers less than two weeks of winter energy use. Confirmed (Ofgem).
- **Buffett:** died peacefully Tue Dec 1, aged 96; built Berkshire from a struggling textile mill into a ~$1 trillion company; stepped down as CEO end of 2025, Greg Abel (from Edmonton, Canada) succeeded; stepped down as chairman Sep 2026; fortune ~$150–160bn to charitable foundations. Confirmed.
- **Meta ban:** 1,536,000 accounts removed (1,059,000 IG + 477,000 FB) as of Nov 30, 2026, per Meta's Dec 6 one-year update; "more than double" the 750,000 reported at end of June (2.048×, and 750,000 is itself a floor); first anniversary Thu Dec 10; 81% of under-16s still on at least one platform in March 2026, down from 86% (eSafety, July); proposed doubling of the maximum fine to A$99m (from A$49.5m). Confirmed — the A$109m figure seen in one source belongs to a separate digital-duty-of-care bill, not the under-16 ban fines. The paper's "accounts, not children" caveat matches Meta's own wording.
- **GTA VI:** launched Thu Nov 19 on PS5/Xbox; 32.5m units sold pre-release; $3.79bn day-one sales; Metacritic 99. Confirmed (Take-Two/Rockstar). "About 53 million copies and $4.7 billion in the first week" is attributed to "one research firm" and hedged with "about"; current analyst estimates sit in the same range. Not an issue.
- **Darts:** started Fri Dec 11 at Alexandra Palace, Great Hall for the first time, ~180,000 fans expected; Littler vs Christian Kist on the opening night; Round 1 ends Sat Dec 19, Round 2 starts Sun Dec 20; final Sun Jan 3; £1m winner's prize from a £5m fund; Littler going for a third title in a row. Confirmed.
- **Harry Potter series:** premieres Fri Dec 25 on HBO/HBO Max. Confirmed (P7 NEXT WEEK preview).
- **No international politics** anywhere in the issue; EN content is UK-led with non-US news throughout (the only US items are the two films' US release context and GTA VI, a games story). The BoE "war in the Middle East" background cited by sources is not in the paper's text.

## Verification item 5 — full text read-through (text.md, 1343 lines)

Read end to end: all articles, boxes, glosses, bridges, instructions and answers 1–150. All 150 answers checked against their stems and the articles — no spelling, numbering, cross-reference, or answer-key errors. Spot-verified in full: Q7 C/Dec 6, Q9 A/Mon Dec 7, Q24–27 matching, Q38 'êxito b', Q41 'bordão c', Q42 "Wham! were", Q49 C (2–0 match, 3–0 aggregate), Q51 D/4:30 p.m., Q60 "Australia won in Perth", Q63 "crashed", Q71 "accounts", Q88 A hedged "(talvez)", Q92 B/Greg Abel, Q100–105 golden sentences, Q106 "would", Q107 "were", Q109 "City were", Q111 second conditional, Q112 Monday/Dec 7, Q115 "break" plural, Q116 "start" plural, Q133 "The Bank will decide", Q136 "banned", Q145 Wednesday (Avengers opening day), Q146 "start", Q147 "3D", Q148 "popcorn", Q149 "tonight", Q150 open question. Cloze 112–119 agreement verified (Monday; writes/opens/break/start/writes/rises/watches). P8 MCQ 120–132 all correct against the articles. MODEL text 99 words per `run.py`.

- **Programmatic cross-check:** text.md answers 1–150 vs the fan-out registry (read-only): **150/150, 0 mismatches** (keys and notes). Registry contiguous 1–150; counts by page 10/17/18/18/18/18/12/39, by level A2 58 / B1 68 / B2 24, by type exactly as the KIT states.
- **Portuguese layer:** consistent European Portuguese (tu-forms, "3.ª pessoa", "sex./sáb./dom.", "foste tu"); glosses, instructions, notes and furniture all translated; no English string left untranslated in the explanation layer; no Portuguese string in target content (articles, stems, keys, captions, model text, example letter, TO-FILL boxes). Readers' Corner: editor's example + disclosure in Portuguese, promise rolled to VOL.9 (F-MAIL rule honoured — no invented letters).
- **TO-FILL ×6:** all present verbatim and unfilled in text.md (T1–T6) and boxed on the cards.

## Verification item 6 — all 8 cards viewed

P1–P8 all viewed at full size (1950×2700 each), plus 2× zooms of the P1 word-of-the-week box, the P7 golden block, and the P8 answers zone. No overflow, overlap, clip, cut glyph, widow, or footer intrusion on any page.

- P1: masthead/kicker/learners line clean; TO-FILL T1/T2 boxed; "THREE FINALS, TWELVE DAYS" intact; Wembley photo + credit; LIGHTNING QUIZ; standfirst "Um veredicto põe fim à discussão, ou começa o recurso." reads in full (zoom-verified, no clipping); footer clean.
- P2: weather paragraph (no invented temperatures), calendar, DID YOU KNOW?, AND YOU? in Portuguese, exercises 11–27; footer clean. (The "D THE WORDS" header sitting low in column 3 with its items in column 4 is the pre-existing core flow pattern, identical in core-en — not a defect.)
- P3: lede "open two days apart" and closing "Two films, two days — and one very busy cinema." read in full; TO-FILL T3; Rialto photo + credit; footer clean.
- P4: E2 paragraph and WHY ADELAIDE? box ("played in daylight, with a red ball") read in full; TO-FILL T4/T5; Ashes urn photo + credit; footer clean.
- P5: "That is more than double the 750,000 it reported at the end of June." reads in full; THE BAN IN NUMBERS (1,536,000 / 81% / A$99m); Ally Pally photo + credit; footer clean.
- P6: TO-FILL T6; Woolworths/BoE/energy/Buffett articles; chart figures consistent; footer clean.
- P7: see item 1 above. Readers' Corner + example letter + NEXT WEEK VOL.9 preview (solstice Mon 21, Christmas Day Fri 25, Harry Potter series Fri 25, darts final Sun 3 Jan); Johnson portrait + credit; footer clean.
- P8: battery + writing + MODEL (99 words) + ANSWERS flow; "38. b (êxito b)" and "41. c (bordão c)" print; "102. films" in the Página 7 key list; last answer lines clear of the footer; footer "Página 8 de 8".

## Gates re-run (all pass, in my own scratch copy)

`run.py` never ran in the edition dir. Scratch-run SVGs are byte-identical (full SHA-256) to the edition SVGs on all 8 pages — the shipped SVGs reproduce exactly from the shipped sources.

| Gate | Result |
|---|---|
| `run.py` | rc=0; TOTAL 150; by page 10/17/18/18/18/18/12/39; A2 58 / B1 68 / B2 24; MODEL 99 words; zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE; P7-main 1871 (= core); P8-keys 2493/2560 flow cursor |
| `freeze.py` baseline (core self-reproduction) | 8/8 SVGs byte-identical; core integrity intact |
| `freeze.py` diff (core vs edition) | rc=0; added CJK only U+3000 ×9; added Latin **275** (p1 19, p2 29, p3 25, p4 25, p5 24, p6 25, p7 53, p8 75) — all Portuguese explanation layer |
| `p8.py extract` (edition P8, `--total 150`) | noted set 76/150 (core 74) |
| `p8.py compare` (core vs edition, `--total 150`) | EXTRA_ONLY, missing=[], extra=[38, 41], keydiff=[150] — adjudicated acceptance: Portuguese notes "êxito b" (7 chars) / "bordão c" (8 chars) print under the ≤12-char rule; core's English notes are 13 chars and do not. Same precedent as the W51 en-es sibling |
| `p8.py compare` (edition vs itself) | CLEAN, missing=[], extra=0, keydiff=[] |
| `occlusion_audit.py` | selftest OK (all 6 planted classes fired), **0 flags** |
| `boxtitle_check.py` | 22 titles, 195 body lines, **0 DEFECT**, 0 OBSERVE, 0 marginal |
| `spill_sweep.py` | 36 boxes, 155 candidates, **0 SPILL**, 155 OBSERVE |
| `pdftotext` print vs web | byte-identical, 46,685 B raw; `-layout` also byte-identical, 99,960 B. Web PDF carries a real text layer (46,685 text bytes; 4,798 chars on p1) |
| Font minima (PyMuPDF on the print PDF) | min **11.25pt** whole-doc (0 spans below 9.75pt); P8 min 11.25pt, 286 spans |

## Reader-facing hygiene

- No internal labels, language codes, week numbers, "cover", or process language on any reader page; no "SOP"/"proofread"/"lint" strings in the text export. The text.md export header lines mirror core-en's export format exactly (same header convention, week code in export metadata only).
- ABSTRACT.txt is Portuguese practice framing, one line, 445 bytes: "14 a 20 de dezembro de 2026: … dois êxitos de bilheteira em dois dias … — 150 exercícios de inglês … com explicações em português e respostas na página 8." Facts only from this issue; no news framing.
- Excerpt/title: the edition title carries no masthead name beyond the paper's own name in the export header, matching core-en's header convention exactly.

## Issues

None.

**Verdict: FINAL — 0 issues.**
