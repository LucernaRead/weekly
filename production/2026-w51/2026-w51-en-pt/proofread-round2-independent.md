# Independent proofread — round 2 — 2026-w51-en-pt

- Edition: `2026-w51-en-pt` (English target, Portuguese reader explanations), VOL.8, week 14–20 December 2026
- Proofreader: independent round 2, cascade after core-en build 7 (SOP §8), 2026-12-07
- Scope: the rendered product — cards (`cards/*.png`), print + web PDFs, text export, `ABSTRACT.txt`, SVG sources — not just the cascade agent's claims. Every claim below was re-measured independently, from scratch.
- Core for comparison: `production/2026-w51/core-en/` (FINAL, build 7).
- Reference sibling: `production/2026-w50/2026-w50-en-pt/` (same pair, prior week).
- Scratch: `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-en-pt-r2-dec07/`
- No commit, no push, no edition file modified by this round (mtimes all still cascade-era, 2026-12-07 19:41–19:59 UTC; `run.py` ran only in the scratch copy).

## Product SHAs (measured — match the KIT cascade claims exactly)

| Product | Size | SHA-256 |
|---|---|---|
| `The-Lucerna-VOL8-en-pt.pdf` (print) | 16,620,368 B | `291c71882a8ac8297c308b8472ad6f8fd3938d2f6358308a29cf547cde2ccdef` |
| `The-Lucerna-VOL8-en-pt.web.pdf` (web) | 1,846,908 B | `7969b0d55e59ff6c308d3bc73ee8264e1103ad17b2bfb2956ff77e6ab40a9804` |
| `2026-w51-en-pt.text.md` | 52,232 B | `5f0a1ebc5cdb4452f5961300ce5e38c022fac4c6b00b862e6e945f5d21ba790c` |
| `ABSTRACT.txt` | 445 B | `4ff9569c6f9674306596c11b9f6cb6d8fe84661f572c0a1ed6d1ce508526691d` |
| Cards `cards/*.png` | 9,323,321 B total, 8 × 1950×2700 | — |

SVG first-16-char hashes match KIT §5 on all 8 pages: p1 `8d0a5fbfaf7c3d6e`, p2 `ee212683a68813cc`, p3 `e964eed0c84f8647`, p4 `cfb0559fae59f5f3`, p5 `81f86c4d50f5c658`, p6 `e4af0bc0bf678a19`, p7 `5c289041adeb043d`, p8 `e8bc1c7d3bb4986d`.

## Cascade fixes E1–E4 — fresh verification against fresh sources

Each fix was checked against sources I retrieved myself on 2026-12-07, in the sources, the text export, the SVG text nodes, and both PDF text layers — not by trusting the cascade log.

### E1 — "three days" → "two days" (5 occurrences, all confirmed)

- Fresh sources: Radio Times (UK December 2026 list) and Screen Daily list **Avengers: Doomsday — Wednesday 16 December** and **Dune: Part Three — Friday 18 December** in UK cinemas; Filmoria/ornapo state the same two dates explicitly ("two days before Dune: Part Three on 18 December"). Dec 16 → Dec 18 is two days. Both films open in the US on Dec 18.
- Occurrences verified (4 × English "two days" + 1 × Portuguese):
  - `content34.py:17` lede: "open two days apart" — and the same line's closing sentence "Two films, two days — and one very busy cinema." (2 occurrences on one line; counted by occurrence, not by line).
  - `content7.py:52` golden sentence: "Two films, two days — and one very busy cinema."
  - `content7.py:69` Q102 stem: "“Two ___, two days — and one very busy cinema.”" — key still `"films"`, unchanged.
  - `ABSTRACT.txt`: "dois êxitos de bilheteira em dois dias".
- All three target lines are byte-identical to core-en build 7 (the Q102 line differs only in the translated instruction label, "Preencher" vs core "Fill in").
- Residuals: "three days" = **0** in `content*.py`, `ABSTRACT.txt`, `text.md`, all 8 SVGs, and both PDF text layers. In the whole edition directory it appears only in `FIX-LOG.md` and `proofread-round1-independent.md` — the historical record of the fix itself, not product content.
- Weekdays re-verified with `date -d` (Europe/London): Dec 16 Wed, Dec 18 Fri, Dec 15 Tue (previews), Dec 17 Thu, Dec 19 Sat, Dec 21 Mon, Dec 25 Fri — all paper usages correct.

### E2 — Tongue / Wood (content34.py:106, whole-sentence replace)

- Current sentence: "England have made one change: Josh Tongue comes in for Gus Atkinson. Mark Wood is already out of the rest of the series with a knee injury."
- Fresh sources: ICC ("Gus Atkinson stepping aside for fellow fast bowler Josh Tongue", one change); TNT Sports ("Josh Tongue replacing Gus Atkinson… Mark Wood ruled out for the rest of the series"); Wisden ("Gus Atkinson has been replaced by right-arm quick Josh Tongue"); the Adelaide XI lists Will Jacks in the side and Matthew Fisher in the squad. Wood's knee recurrence after Perth is the reason he missed Brisbane and the rest of the series — "already out" is the correct tense/aspect.
- Old wording "Josh Tongue comes in, and Mark Wood is out with a knee injury." = **0** occurrences anywhere in content, text export, SVGs, or PDF text layers.
- The full new sentence is present in the collapsed p4 SVG text and reads in full on the P4 card. Q53 stem ("Pat Cummins ___ to the side after injury.", key "returns") untouched; registry diff vs core is [150] only, so no key changed.

### E3 — WHY ADELAIDE? box (content34.py:117)

- Current sentence: "The third Test is played in daylight, with a red ball — and the first session, in the Adelaide heat, is the hardest time to bat."
- Fresh sources: ECB fixture announcement — "a day-night Test at the Gabba in Brisbane (4-8 December) before the third Test at the Adelaide Oval (17-21 December)"; 2nd Test listed as "(Day/Night Test)", 3rd Test not. Cricket Australia match preview: third Test first ball 10am local (10:30am AEDT), sessions 10am–12noon, 12:40–2:40pm, 3–5pm — all daylight; "only the third time since 2015 that a red Kookaburra will be employed at the ground". The day-night pink-ball Test of this series was the 2nd Test at the Gabba (Dec 4–8).
- Residuals: "under lights" = **0** in content, text export, SVGs, and both PDF text layers. The box reads in full on the P4 card and fits inside the box.
- This closes round 1's Issue 1 (the only issue round 1 found beyond the known core errors).

### E4 — "more than double" (content56.py:17)

- Current sentence: "That is more than double the 750,000 it reported at the end of June."
- Fresh source: Meta's one-year compliance update (about.fb.com, 6 December 2026): 1,536,000 accounts removed (1,059,000 Instagram + 477,000 Facebook) as of 30 November 2026; "a significant increase on the more than 750,000 reported in our August 2026 update, which covered removals up to 30 June 2026". Meta's own wording says only "a significant increase" — it never says "double". Arithmetic: 1,536,000 / 750,000 = 2.048, and since 750,000 is itself a floor ("more than 750,000"), "more than double" is exactly right; "That is double" would have been wrong (not exactly 2×).
- Residual: "That is double the 750,000" = **0** everywhere in content, text export, SVGs, and PDF text layers. The sentence reads in full on the P5 card.

## Gates re-run (all pass, in my own scratch copy)

`run.py` never ran in the edition dir. Scratch-run SVGs are byte-identical (full SHA-256) to the edition SVGs on all 8 pages — the shipped SVGs reproduce exactly from the shipped sources.

| Gate | Result |
|---|---|
| `run.py` | rc=0; TOTAL 150; by page 10/17/18/18/18/18/12/39; A2 58 / B1 68 / B2 24; MODEL 99 words; zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE; flow ends match KIT (P1-quiz 2487/2560; P3-main 1694; P4-main 1375; P7-main 1977; P8-keys 2493/2560 flow cursor) |
| `freeze.py` baseline (core self-reproduction) | 8/8 SVGs byte-identical; core integrity intact |
| `freeze.py` diff (core vs edition) | rc=0; added CJK only U+3000 ×9 (p1 2, p2–p8 1 each); added Latin **275** (see §"Freeze diff review" below) |
| `p8.py extract` (edition P8, `--total 150`) | noted set 76/150 (core 74) |
| `p8.py compare` (core vs edition, `--total 150`) | EXTRA_ONLY, missing=[], extra=[38, 41], keydiff=[150] |
| `p8.py compare` (edition vs itself) | CLEAN, missing=[], extra=0, keydiff=[] |
| `occlusion_audit.py` | selftest OK (all 6 planted classes fired), **0 flags** |
| `boxtitle_check.py` | 22 titles, 195 body lines, **0 DEFECT**, 0 OBSERVE, 0 marginal |
| `spill_sweep.py` | 36 boxes, 155 candidates, **0 SPILL**, 155 OBSERVE |
| `pdftotext` print vs web | byte-identical, 46,688 B raw; `-layout` also byte-identical, 100,223 B |
| Font minima (PyMuPDF on print PDF, 1,842 spans) | min **11.25pt**, 0 spans below 9.75pt |

Note: running `dump_reg.py` in my run-copy wrote to its hardcoded output path, the builder's `scratch-fanout-en-pt-dec07/registry.json`. I had backed that file up first and restored it afterwards; `cmp` confirms the restored file is byte-identical to the backup. Content was identical in any case (sources unchanged).

## Verification item 1 — P8 last baseline (measured, not the flow cursor)

- True last baseline (max-y of 15pt answers-flow text in `p8-test.svg`, measured with a corrected tag parser): **2558.78** — identical to core-en (2558.78). The KIT's "2493" is the flow cursor, not a measurement; the cascade's "2558.8" is confirmed.
- Footer rule line at y=2596; guide bottom 2560. The last baseline sits 1.22 units above the 2560 guide and 37.22 above the footer rule. Bottom-most lines are keys 88–91 ("previews started on December 15."); the last column's last line ("150. pergunta aberta: texto modelo no quadro…") ends at y≈2465.5.
- **Not a defect** — matches core exactly; visually confirmed on the P8 card, no clip, no footer intrusion.

## Verification item 2 — p8 compare adjudications (verified by direct registry diff)

- Edition registry (150 entries, contiguous 1–150): Q38 key 'b', note 'êxito b' (7 chars); Q41 key 'c', note 'bordão c' (8 chars); Q71 key 'accounts' unchanged; Q100 note 'verdict = a decisão de um tribunal' (33 chars); Q150 key 'pergunta aberta: texto modelo no quadro', note 'avalia-se pelo conteúdo'.
- Core registry: Q38 'blockbuster b' (13 chars), Q41 'catchphrase c' (13 chars) — both >12 chars, so they do not print under the ≤12-char P8 note rule. Q71 'accounts'; Q150 'open question — see the writing box; model text in the box'.
- Registry keydiff vs core (direct diff of both registry JSON files) = **[150] only**. Pages and levels match core on all 150 entries.
- In the edition P8 SVG/card, "38. b (êxito b)" and "41. c (bordão c)" print; "102. films" prints in the Página 7 key list. Same adjudication as the W51 en-es sibling (EXTRA_ONLY, extra=[38, 41], keydiff=[150]).
- **Both adjudications verified as correct.**

## Verification item 3 — three-way key check (registry vs printed keys)

- (a) Registry keys vs core: **149/150** (only Q150's translated label differs — pre-existing, accepted).
- (b) Printed keys parsed from the rendered print PDF with the cascade's exact method (split on " · " after the ANSWERS heading): **141/150**, missing=[1, 11, 28, 46, 64, 82, 92, 100, 112] — **byte-identical to the fan-out baseline list**. The 9 gaps are the known parser limitation, verified item by item: the missing numbers are page-group-first keys whose entries are joined to the preceding page's last entry by the "— Página N —" separator (e.g. Q27's parsed value ends "… — Página 3 — 28. D"; Q45's ends "… — Página 5 — 64. A"), plus Q92 ("92.\n\nBuffett's successor is…" — line break before the key text, present identically in the core print PDF) and Q100/Q109/Q150 note-stripping artifacts. None is a missing key.
  - My own independent parse (whitespace-collapsed full text, "N. " search) finds **150/150** key numbers present, and `p8.py`'s SVG parse (the exact text rendered into the PDF) finds all 150 keys with correct values (compare keydiff=[150] only). Confirmed: parse artifact, not a defect.
- (c) Key-in-article: **150 checked, 0 missing** (my own check over all registry keys' first words; the cascade's `three_way_check.py` (c) checks only type `"Completar la frase"` — a Spanish type name that never matches the Portuguese `"Completar a frase"`, so its (c) passes trivially. That is a bug in the cascade's helper script, not in the product; my check covers the ground. Not counted as an issue.)

## Verification item 4 — freeze diff review (added/removed strings)

- Added Latin 275 (p1 19, p2 29, p3 25, p4 25, p5 24, p6 25, p7 53, p8 75). This matches the cascade claim (275); round 1's 278 was measured on the pre-cascade build and included 3 English re-wrap fragments of the two known-error sentences, which the cascade has now removed — the discrepancy is resolved, not a new finding.
- Every removed string reviewed in full: all are explanation-layer English (glosses, instruction labels, furniture, P8 answer-note fragments) — no article text, headline, stem, or key removed. P8 removed fragments are re-wrapped answer-flow lines, expected from translated notes.
- One removed string needed a closer look: p1 'A verdict ends the argument — or starts the' — the P1 standfirst. It is **not** lost: the edition P1 carries it translated ("Um veredicto põe fim à discussão, ou começa o recurso.", text.md:143), and the W51 en-es sibling does exactly the same ("Un veredicto pone fin a la discusión, o empieza…"). Established fan-out convention for the P1 standfirst; the sentence also still appears in English as P7 golden sentence #1 (text.md:789). No content loss.
- No untranslated English explanation string, no content leak. Added strings are Portuguese explanation layer, furniture ("SEMANÁRIO INGLÊS VOL.8", "Página N de 8"), exercise-type labels, and P8 answer words with Portuguese notes.

## Verification item 5 — full text read-through

`2026-w51-en-pt.text.md` read end to end (~1,345 lines): all 150 exercises + answers checked against their stems and the articles. Answers 1–150 are consistent (spot-checked in full: Q7 C/Dec 6, Q9 A/Mon Dec 7, Q24–27 matching, Q38 'êxito b', Q41 'bordão c', Q42 "Wham! were", Q51 D/4:30 p.m., Q60 "Australia won in Perth", Q63 "crashed", Q71 "accounts", Q88 A hedged with "(talvez)", Q92 B/Greg Abel, Q100–105 golden sentences, Q106 "would", Q107 "were", Q109 "City were", Q111 second conditional, Q112 Monday/Dec 7, Q116 "start", Q133 "The Bank will decide", Q136 "banned", Q145–149 dialogue "Wednesday / start / 3D / popcorn / tonight", Q150 open question). No spelling, numbering, cross-reference, or answer-key errors found.

- Cloze 112–119 agreement verified: Monday (Dec 7 is a Monday), writes/opens/break/start/writes/rises/watches — all correct 3rd-person/plural forms.
- P8 MCQ 120–132 all correct against the articles (114 charges; SPOTY Sun Dec 13; schools Fri Dec 18; Avengers Wed Dec 16; Strictly Sat Dec 19; 3rd Test Dec 17; breach 14m; Bank Rate 4%; bill £2,166; teacher in Manchester; verdict 958 pages; cricket ball; the verdict).
- MODEL text: 99 words per `run.py` (my naive whitespace split gives 101 only because it counts two standalone em-dashes as words; `run.py`'s count is authoritative and was re-measured in my run).
- Weekdays re-verified with `date -d` (Europe/London): Dec 6 Sun, Dec 7 Mon, Dec 10 Thu, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 24 Thu, Dec 25 Fri, Jan 3 2027 Sun — all paper usages correct.
- Round 1's fresh fact-check of the remaining target content (Man City verdict, Ireland women, Dunne, Strictly, SPOTY, I'm a Celebrity, Christmas Number One, GTA VI, darts, Woolworths, Bank of England, energy, Buffett, school holidays, A$99m fine) was re-read and spot-verified against the same facts; nothing in the cascade touched those passages (p1/p2/p6/p8 SVGs byte-identical to the fan-out build; p3/p4/p5/p7 SVGs differ only in the four fixed lines, verified by SVG text diff). No new fact issue found.

## Verification item 6 — all 8 cards viewed

P1–P8 all viewed (`cards/*.png`, 1950×2700 each), no overflow, overlap, clip, or footer intrusion on any page.

- P1: masthead/kicker/learners line clean; TO-FILL T1/T2 boxes present; "THREE FINALS, TWELVE DAYS" intact; Wembley photo + credit; LIGHTNING QUIZ; footer "Página 1 de 8".
- P2: weather paragraph (no invented temperatures), calendar, DID YOU KNOW?, AND YOU? in Portuguese, exercises 11–27; footer clean. Note: the "D THE WORDS" header sits low in column 3 with its items (24–27) in column 4 — the same arrangement exists in core-en (header y=2387.5 core vs y=2269.6 edition), a pre-existing core flow pattern, not an edition defect.
- P3: lede "open two days apart" and closing "Two films, two days — and one very busy cinema." read in full; TO-FILL T3; Rialto photo + credit; footer clean.
- P4: "one change" paragraph reads "…Josh Tongue comes in for Gus Atkinson. Mark Wood is already out of the rest of the series with a knee injury." in full; WHY ADELAIDE? box reads "…played in daylight, with a red ball — and the first session, in the Adelaide heat, is the hardest time to bat." in full, fits inside the box; TO-FILL T4/T5; Ashes urn photo + credit; footer clean.
- P5: "That is more than double the 750,000 it reported at the end of June." reads in full; THE BAN IN NUMBERS (1,536,000 / 81% / A$99m); Ally Pally photo + credit; footer clean.
- P6: TO-FILL T6; Woolworths/BoE/energy/Buffett articles; chart figures consistent; footer clean.
- P7: golden sentence "Two films, two days — and one very busy cinema." and Q102 "“Two ___, two days — and one very busy cinema.”" both read in full; Readers' Corner in Portuguese (editor's example + disclosure, promise rolled to VOL.9); NEXT WEEK VOL.9 preview (solstice Mon 21, Christmas Day Fri 25, Harry Potter series Christmas Day, darts final Sun 3 Jan); Johnson portrait + credit; footer clean.
- P8: battery + writing + MODEL (99 words) + ANSWERS flow; "38. b (êxito b)" and "41. c (bordão c)" print; "102. films" in the Página 7 key list; last answer lines clear of the footer; footer "Página 8 de 8".

## Verification item 7 — carry-over confirmations

- **TO-FILL ×6 verbatim**: T1–T6 all present and unfilled in the text export (text.md:47, 53, 341, 455, 463, 677) and on the cards.
- **Ex. 71 key "accounts" unchanged** ✓ (registry + P8 SVG + card).
- **P2 weather paragraph** byte-identical to core; no invented temperatures ✓.
- **F-MAIL editor's example + disclosure** carried over: example letter byte-identical English; disclosure faithfully in Portuguese; promise rolled to VOL.9 ✓.
- **No CJK in the edition except U+3000 separators** (freeze diff: added CJK = U+3000 ×9 only) ✓.
- **ABSTRACT.txt is Portuguese practice framing** ✓ ("14 a 20 de dezembro de 2026: … dois êxitos de bilheteira em dois dias … — 150 exercícios de inglês … com explicações em português e respostas na página 8."), 445 bytes, no ASCII double quotes, facts only from this issue.
- **W50 en-pt furniture consistency**: "SEMANÁRIO INGLÊS", "Ligar as palavras" (20× both weeks), "Completar a frase", "Respostas na página 8" all match the W50 en-pt precedent; "Página N de 8" footers on all 8 cards.

## Verification item 8 — round 1's issue and known errors: all closed

- Round 1's Issue 1 ("played under lights", P4) — fixed by E3, verified above against fresh sources. Closed.
- Round 1's Known error 1 ("three days") — fixed by E1, all 5 occurrences, verified above. Closed.
- Round 1's Known error 2 (Tongue/Wood) — fixed by E2, verified above. Closed.
- E4 ("That is double" → "more than double") — round 1 had accepted "double" as ≈2×; the cascade tightened it to "more than double", which is the strictly correct wording (2.048×, and Meta itself says only "a significant increase"). Verified above. Closed.
- No new issue was found in this round.

## Issues

None.

## Verdict

**Verdict: FINAL — 0 issues.**
