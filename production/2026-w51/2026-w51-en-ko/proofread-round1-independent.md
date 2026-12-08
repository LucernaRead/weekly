# Proofread — round 1 (independent) — 2026-w51-en-ko

Edition: English target × Korean reader, VOL.8, week 14–20 December 2026.
Proofreader: independent (fresh agent, skeptical view). Scope: the RENDERED
product — all 8 cards viewed, both PDFs (pdftotext), text export, ABSTRACT —
plus a full re-run of the gates in a scratch copy. The builder's
`proofread-round1.md` verdict (`FINAL — 0 issues`) is treated as a
self-proofread only; this round decides.

## Products verified (SHAs measured myself, not trusted)

| file | bytes | SHA-256 | matches claim |
|---|---|---|---|
| `The-Lucerna-VOL8-en-ko.pdf` (print) | 17,629,753 | `19c2d250f03f8b577a5ef2fa7a1f4430ed682685fa469ff9171e0926ce96bfe3` | yes |
| `The-Lucerna-VOL8-en-ko.web.pdf` (web) | 1,996,739 | `5b9762b56d64f1288a1a7b40626dcb799a41d914d1dbcbedf5f6003a4f18d377` | yes |
| `2026-w51-en-ko.text.md` | 52,548 | `cae7c4eb31891c08aba50c6173f1506932fbaf8a09df9182dfa3f5418e134068` | yes |
| `ABSTRACT.txt` | 388 | `64ace6c89dabb429a34bd8fcfa9d1a38e8bfff1379a8abe5f9485a8ec882c4b1` | yes |

Scratch for this round:
`hidden_files/w51/scratch-proof-en-ko-dec07/` (edition-copy, freeze-proof,
p8-extract/compare-proof, occlusion-proof, boxtitle-proof, spill-proof,
print-proof.txt, web-proof.txt, junctions-proof, reg-proof.log,
target-identity-proof.txt, text-edits-proof.txt, svg-sha256-before/after).
`run.py` was run ONLY in the scratch copy, never in the edition dir.
Edition SVGs re-hashed after all work: byte-identical to before
(`svg-sha256-before.txt` = `svg-sha256-after-proof.txt`).

## Gates re-run by me (scratch copy, final render build 4 / render 4)

- `run.py`: rc=0, zero warnings, TOTAL 150, MODEL 99 words. Flow ends match
  the KIT exactly (P8-battery 1269/1555; P8-keys cursor 2552/2560).
- `freeze.py baseline`: **8/8 SVGs byte-identical** (reproduced from the
  scratch copy; shipped edition SVGs unchanged by the run).
- `freeze.py diff` core-en vs edition: per-page added/removed strings are
  the explanation layer (Korean + re-laid English furniture); CJK added
  1917 chars, all Hangul/U+3000. Adjudication below.
- `p8.py extract`: noted set **82/150**. `p8.py compare --total 150`:
  **EXTRA_ONLY, missing=[], extra 8 ([3, 4, 13, 14, 19, 21, 38, 41] —
  legitimate Korean translations of core notes, keys identical),
  keydiff=[150]** (adjudicated below). rc=0. (The `--total 150` flag is
  required; without it the tool exits rc=2 — tool quirk, not a failure.)
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**.
- `boxtitle_check.py`: 22 titles, 344 body lines, **0 DEFECT, 0 OBSERVE**.
- `spill_sweep.py`: 36 boxes, 183 candidates, **0 SPILL**, 183 OBSERVE.
- `pdftotext` print vs web: **byte-identical, 47,672 bytes**.
- Registry (re-dumped in scratch copy): **150; by page 10/17/18/18/18/18/
  12/39; A2 58 / B1 68 / B2 24**; numbering 1–150 continuous, no gaps/dupes.
- Three-way key check (my own re-run, registry vs printed keys in the
  print PDF): 79 multi-char keys, 78 present contiguously; Q45 present in
  two halves split across the `—제3면—` separator in pdftotext order
  ("45. The previews" … "started on December 15."); Q150 present
  space-stripped (pdftotext CJK split). 71 single-letter keys covered by
  the p8 compare (missing=[]). **150/150 modulo the two known pdftotext
  artefacts.**
- `checks.py`: **does not exist** — neither in core-en nor in this
  edition (verified by filesystem search; the core FIX-LOG build-5 note
  already records the brief's "checks.py" line as an error). No pass is
  claimed for it. Coverage is freeze + p8 + occlusion + boxtitle + spill
  + registry + print/web identity + card views, as above.

## P8 last baseline (measured on the rendered P8 SVG, not the flow cursor)

Last printed key baseline **y=2558.78** — the continuation line of Q45
("Denis Villeneuve adapted Dune Messiah. · 45. The previews…"), the
largest-y answer-key text element in `svg/p8-test.svg` (footer at y=2624
excluded). The core's own P8 last baseline is 2558.78 — **identical**.
Guide 2560: inside by 1.22 px. (The P8-keys flow cursor, 2552, is not the
baseline; the last printed line sits 6.78 px below the cursor.)

## keydiff=[150] adjudication

Q150's registry key is `주관식 문제 — 글쓰기 상자를 보세요. 모범 글은 상자 안에
있습니다` (note `내용 점수로 채점`) — the writing exercise's
explanation-layer label, translated into Korean, as a Korean edition
requires. The core's key is the English label. **keydiff=[150] is therefore
expected and legitimate; `keydiff=[]` would mean leaving the writing
instruction in English.** Independently confirmed: the published en-zh-cn
sibling has the identical `keydiff=[150]` (re-ran `p8.py compare` core vs
en-zh-cn: EXTRA_ONLY, missing=[], keydiff=[150]).

## D2 (Latin↔CJK junctions)

- The edition's `svglib.py` carries the D2 fix (trailing-space runs advance
  by unkerned per-char width sum, lines ~306–312) and the D2b fix
  (per-glyph rounded advance sum, line ~328). The core's `svglib.py` has
  neither (0 "unkerned" hits).
- Re-measured on the final render cards with the builder's
  `measure_junctions2.py` (re-run by me): **34 junctions, 0 at ≤1 px,
  min 7 px** (distribution 7:7, 8:10, 9:4, 10:2, 11:8, 15:2, 20:1).
  The previously 0 px junction is clear. No-space abutments (e.g. `will이`)
  are legitimate glued forms, untouched. Holds at small sizes (the 7 px
  minima include P8 answer-note junctions).

## Card views (all 8, viewed myself)

- **P1 (front).** Masthead, kicker, learners' line, lead, TO-FILL T1/T2
  boxes, gloss, word of the week, searches rail, IN BRIEF, LIGHTNING
  QUIZ. No overflow/overlap. Footer `제 1 면 / 총 8 면`.
- **P2 (life).** Calendar box, SAY IT strip, exercises A–D, Korean
  instructions. No invented temperatures (see confirmations). Footer
  `제 2 면 / 총 8 면`.
- **P3 (culture).** Lede reads "open two days apart"; closing sentence
  still "Two films, three days" (known E1). TO-FILL T3, COMING SOON,
  FIVE SENTENCES. Footer `제 3 면 / 총 8 면`.
- **P4 (sport).** Ashes article + WHY ADELAIDE? box (known E2/E3).
  TO-FILL T4/T5. Footer `제 4 면 / 총 8 면`.
- **P5 (youth).** THE BAN IN NUMBERS box, ex. 71 `Meta removed 1,536,000
  __.` (key `accounts`). Footer `제 5 면 / 총 8 면`. One new issue
  found here (see Issues).
- **P6 (deep read).** TO-FILL T6, READ THE CHART box. Footer
  `제 6 면 / 총 8 면`.
- **P7 (language).** WORDS/GRAMMAR/GOLDEN SENTENCES/ERROR CLINIC
  (`고치세요`), THE DRILLS bridge wraps to top of column 3
  ("Adelaide / phone / mortgage / would / were.") — full list present,
  same column-flow behaviour as the core. READERS' CORNER carries the
  VOL.7→VOL.8 promise in Korean; AN EXAMPLE LETTER carries the editor's
  example verbatim in English plus the Korean disclosure. All 8 golden
  sentences are verbatim quotes from this issue's own articles, each
  with its source page. Footer `제 7 면 / 총 8 면`.
- **P8 (test).** Battery A–H complete, MODEL text 99 words (alnum-token
  count, verified), ANSWERS with all 8 page separators `— 제 N 면 —`,
  keys end y=2558.78 (see above). Footer `제 8 면 / 총 8 면`.
- No flow fragment on a wrong column, no overflow, no overlap, no
  footer intrusion on any page.

## Fresh fact-check (target content, fresh 2026-12-07 sources, my own searches)

Weekdays re-checked with `date -d` (Europe/London): Dec 6 Sun, Dec 7 Mon,
Dec 12 Sat, Dec 13 Sun, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri,
Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 24 Thu, Dec 25 Fri, Jan 1 2027 Fri,
Jan 4 2027 Mon, Jan 5 Tue, Jan 6 Wed — **all match the paper**.

- **Man City verdict (P1): CONFIRMED in full.** Premier League published
  the full 958-page decision Sun Dec 6; guilty on 114 of 115 charges;
  £830m+ of owner money booked as sponsorship 2009–2018; Al Mubarak
  sanctioned the scheme; Soriano and Pearce misled the commission;
  Sheikh Mansour found not to have known; appeal lodged Oct 1, decision
  expected 2027, no punishment yet. (theScore / PSRwatch / Reuters via
  hkbus / CityXtra, Dec 7.)
- **SPOTY (P1): CONFIRMED exactly.** Shortlist announced Mon Dec 7:
  Amy Hunt, Harry Kane, Josh Kerr, Luke Littler, Rory McIlroy, Matt
  Weston; winner announced Sun Dec 13, live from Salford.
- **I'm a Celebrity (P1): CONFIRMED.** Final Mon Dec 7, 9 p.m. ITV1;
  final three Wayne Rooney, Chloe Burrows, Leigh Francis; Rooney 1/10
  favourite; no cash prize.
- **THREE FINALS, TWELVE DAYS (P1): CONFIRMED.** Jungle Dec 7 → SPOTY
  Dec 13 → Strictly Dec 19 = 12 days.
- **Strictly (P3): CONFIRMED.** Final Sat Dec 19, 6:30 p.m. BBC One;
  semi-final Sat Dec 12; hosts Emma Willis, Josh Widdicombe, Johannes
  Radebe; judges Shirley Ballas, Craig Revel Horwood, Motsi Mabuse,
  Anton Du Beke; Christmas special Fri Dec 25, 5:20 p.m. BBC One.
- **Christmas Number One (P3): CONFIRMED.** Wham! "Last Christmas" No.1
  in 2023 and 2024; Kylie Minogue won 2025 with "XMAS"; 2026 is the
  75th Christmas Number One (first 1952); counting week starts Fri
  Dec 18, sales/streams count until Thu Dec 24, 11:59 p.m.; winner
  announced Christmas Day on BBC Radio 1.
- **Ashes (P4): CONFIRMED except E2/E3.** Australia lead 2–0 after
  eight-wicket wins in Perth and Brisbane; 3rd Test Dec 17–21, Adelaide
  Oval; Cummins returns; 4th Test Melbourne, 5th Sydney; Ireland women
  beat Poland 2–0 on Sat Dec 5 (3–0 on aggregate) to qualify for the
  2027 Women's World Cup in Brazil; Euro 2028 qualifying draw Sun
  Dec 6, Belfast — Group B is the Spain/France loser + Republic of
  Ireland + North Macedonia + Armenia; Alex Dunne won the 2026 Formula 2
  championship in Abu Dhabi on Dec 6 after rival Nikola Tsolov crashed
  out on lap 1; Ciara Mageean, European 1500m champion, died Nov 1,
  2026, aged 34. Matchweek 16 table after 14 games (Arsenal 31, Man
  City 27, Liverpool 25) matches the Dec 5 snapshot.
- **Australia u-16 ban (P5): CONFIRMED except the "double" wording
  (see Issues).** Ban took effect Dec 10, 2025; first anniversary Thu
  Dec 10, 2026; Meta announced Sun Dec 6 it removed 1,536,000 accounts
  (1,059,000 Instagram + 477,000 Facebook — sums exactly); eSafety July
  study: 81% of under-16s still on at least one restricted platform,
  down from 86%; maximum fine A$49.5m, government proposes doubling to
  A$99m.
- **Darts (P5): CONFIRMED.** World Championship starts Fri Dec 11 at
  Alexandra Palace (Great Hall, first time), Littler vs Christian Kist
  on the opening night, final Sun Jan 3, 2027; £5m prize fund, £1m to
  the winner; ~180,000 attendance; round 1 runs Dec 11–19.
- **GTA VI (P5): CONFIRMED.** Launched Thu Nov 19, 2026 on PS5/Xbox;
  Take-Two (Nov 20): $3.79bn day-one retail sales, 32.5m units sold
  pre-release, 99 on Metacritic — biggest entertainment launch ever.
  (The "one research firm estimated about 53 million copies and $4.7
  billion in the first week" line is hedged as an estimate and I could
  not independently verify that firm's figure; no exercise depends on
  it, so it is noted, not flagged.)
- **Woolworths breach (P6): CONFIRMED in full.** Disclosed Fri Dec 4;
  ~14m-record customer database; names, DOB, addresses, emails, phones,
  Everyday Rewards numbers; no credit-card/bank/password/government-ID
  data; NZ customers not affected; Everyday Rewards app/website taken
  offline; dark-web seller claims 10.3m records; sample published Dec 7,
  unverified.
- **Bank of England (P6): CONFIRMED.** Bank Rate 4%, raised Nov 5 from
  3.75% by 8 votes to 1, first rise in more than three years; next
  decision Thu Dec 17 at noon; markets ~75% chance of a rise to 4.25%;
  Reuters poll 64 of 65 economists expect a hold until February.
  Energy arithmetic checks: £2,166 − £1,723 = £443; £443/£1,723 ≈ 26%.
- **Warren Buffett (P6): CONFIRMED.** Died peacefully Tue Dec 1, aged
  96; stepped down as CEO at end of 2025 (Greg Abel, from Edmonton,
  CEO from Jan 1, 2026); chairman emeritus Sept 2026 (son Howard
  chair); Berkshire worth about $1tn; fortune about $150–160bn, pledged
  to charitable giving.
- **Harry Potter series (P7 NEXT WEEK): CONFIRMED.** HBO's *Harry
  Potter and the Philosopher's Stone* premieres Christmas Day, Dec 25,
  2026, first two episodes.
- **P7 portrait caption:** Samuel Johnson painted by Sir Joshua Reynolds
  in 1772 — correct.

## Issues (outside the known en-core errors)

### 1. P5 "double" is arithmetically wrong — `content56.py:17`, `2026-w51-en-ko.text.md:563`, card P5

- **Text:** "That is double the 750,000 it reported at the end of June."
  (1,536,000 accounts vs 750,000 at the end of June.)
- **Evidence:** 2 × 750,000 = 1,500,000, not 1,536,000. The paper's own
  figures give 1,536,000 / 750,000 = 2.048×. Meta's own Dec 6 update
  calls it only "a significant increase on the more than 750,000
  reported in our August 2026 update" — it does not say "double". No
  published June figure makes it exactly double either (other reporting
  puts the August figure at 756,000; 2 × 756,000 = 1,512,000).
- **Fix:** change the sentence to "That is more than double the 750,000
  it reported at the end of June." One word, no exercise key depends on
  it (Q65 asks only the four totals), re-render and re-gate. This is a
  core-content wording fix, so it cascades to the core and all siblings.

## En core errors (known, cascade pending)

These three are already flagged by the coordinator and are NOT counted in
this round's verdict (see Verdict note). Each occurrence below was
fresh-checked by me against fresh sources.

### E1 — "three days" (films open TWO days apart)

Fresh verification: Radio Times ("Best films released in the UK this
month: December 2026"): Avengers: Doomsday — "Release date: Wednesday 16
December in cinemas"; Dune: Part Three — "Release date: Friday 18
December in cinemas"; the two release "within just a couple of days of
each other". Screen Daily and ornapo.co.uk agree ("Avengers: Doomsday
opens in the UK on Wednesday 16 December, two days before Dune: Part
Three on 18 December"). Dec 16 (Wed) → Dec 18 (Fri) = two days apart
(`date -d` verified). Occurrences in THIS edition:

1. **P3 lede — ALREADY CORRECT.** `content34.py:17`,
   `2026-w51-en-ko.text.md:335`: "Two of the biggest films of the year
   open two days apart." — correct, no action.
2. **P3 closing sentence — PRESENT.** `content34.py:17`,
   `2026-w51-en-ko.text.md:335`: "Two films, three days — and one very
   busy cinema." The current core (build 6 in progress) has already
   changed this to "Two films, two days —". Fix to match the core.
3. **P7 golden sentence — PRESENT.** `content7.py:52`,
   `2026-w51-en-ko.text.md:845`: "Two films, three days — and one very
   busy cinema." (quoted as "From page 3 of this issue" — so it must
   match the corrected P3 closing sentence.) Core now reads "two days".
4. **Q102 stem — PRESENT.** `content7.py:69`,
   `2026-w51-en-ko.text.md:877`: EXERCISE: "Two ___, three days — and
   one very busy cinema." Key `films` is unaffected; only the stem
   wording is wrong. Core now reads "Two ___, two days —".
5. **ABSTRACT — PRESENT.** `ABSTRACT.txt:1`: "두 편의 블록버스터 사흘 간격
   개봉" (released at a three-day interval). The core ABSTRACT now reads
   "two blockbusters open in two days". Fix the Korean to "이틀 간격 개봉".

Note: the core FIX-LOG build 5 defended the closing sentence as "the
Wed/Thu/Fri span", but the edition's own ABSTRACT renders it as an
interval ("사흘 간격"), and the core has now fixed all four English
occurrences to "two days" — so the cascade fix is settled: "two days"
everywhere, "이틀 간격" in the ABSTRACT.

### E2 — Tongue / Wood (P4)

- **Printed in this edition:** `content34.py:106`,
  `2026-w51-en-ko.text.md:451`: "England have made one change: Josh
  Tongue comes in for Gus Atkinson. Mark Wood is out of the rest of the
  series with a knee injury."
- **Fresh verification:** ICC — "The visitors make one change to their
  side, with Gus Atkinson stepping aside for fellow fast bowler Josh
  Tongue"; TNT Sports — "England have made just one change… with Josh
  Tongue replacing Gus Atkinson… fast bowler Mark Wood ruled out for the
  rest of the series"; mrcricketuae — "Tongue comes in place of Gus
  Atkinson… the tourists have already lost the services of Mark Wood due
  to the recurrence of a left knee injury"; Wood was ruled out of the
  Brisbane (2nd) Test on Nov 29.
- **Status:** the old misattribution ("Josh Tongue comes in, and Mark
  Wood is out with a knee injury", implying Wood was the one replaced)
  is GONE from this edition. Both printed clauses are now factually true
  as standalone statements. What remains, per the brief, is the
  juxtaposition: the Wood sentence still sits inside the "one change"
  paragraph with no "already" marker, so a reader can still misread his
  absence as this Test's news. Cascade to decide whether to add
  "already" (e.g. "Mark Wood was already out of the rest of the series
  with a knee injury.").

### E3 — "under lights" (P4 WHY ADELAIDE? box)

- **Printed in this edition:** `content34.py:117`,
  `2026-w51-en-ko.text.md:469`: "The third Test is played under lights
  — and the evening session is the hardest time to bat."
- **Fresh verification (wrong):** the Dec 17–21, 2026 third Ashes Test at
  Adelaide Oval is a DAY Test with a RED ball — first ball 10:30am AEDT;
  sessions 10am–12noon, 12:40–2:40pm, 3–5pm, all daylight; Cricket
  Australia via the match preview: "Eight of Australia's past ten Tests
  in Adelaide have been played with a pink ball. This Ashes bout will be
  only the third time since 2015 that a red Kookaburra will be employed
  at the ground." The day-night Test of this series was the 2nd Test at
  the Gabba (Dec 4–8). There is no under-lights play and no evening
  session in Adelaide. The whole box sentence must be rewritten (the
  cascade fix; e.g. a red-ball day-Test line). No exercise key depends on
  it (P4 exercises ask the start date, the 2–0 lead, the draw, Ireland
  and Arsenal).

## Confirmations (brief items, all checked)

- **TO-FILL ×6 verbatim from core:** T1 (jungle, P1), T2 (SPOTY, P1),
  T3 (Strictly, P3), T4 (Ashes 3rd Test result, P4), T5 (Matchweek 16,
  P4), T6 (Bank of England decision, P6) — all present once, boxed,
  verbatim; T-tags identical core vs edition in content12/34/56.py;
  6 occurrences in each `.text.md`.
- **Ex. 71 key unchanged:** registry Q71 key `accounts`
  ("Meta removed 1,536,000 __."), note unchanged.
- **P2 weather box verbatim:** the Met Office passage ("December starts
  mild, wet and windy, with temperatures several degrees above average")
  is the core's own article text, present verbatim; no temperatures
  invented anywhere on P2.
- **F-MAIL:** editor's example letter verbatim in English ("Dear Lucerna,
  I read the Woolworths story with my class… if a password is not in the
  database, is my account safe? … — A reader, somewhere in the world.")
  plus the Korean disclosure that it is written by the editor to show the
  shape and is not a reader's letter; no reader letter invented.
- **Korean footer + `Page N of 8`:** `The Lucerna　영어 주간지 VOL.8
  본문은 영어　해설은 한국어` left and `제 N 면 / 총 8 면` right, on all
  8 cards, viewed.
- **Scripts:** `.text.md` letter counts are Latin 28,208 + Hangul 2,636
  only; 0 Cyrillic, 0 Hiragana, 0 Katakana, 0 Han ideographs. Print text
  likewise 0/0/0. No unexpected scripts. (Korean IS CJK; the check is for
  unexpected scripts, and there are none.)
- **ABSTRACT.txt:** Korean, practice framing ("이번 주 화제를 소재로 한
  연습문제 150개, 한국어 해설 수록"), topics named (Man City 114 charges,
  Ashes 3rd Test, two blockbusters, Strictly final, Australia u-16 ban
  1st anniversary, Woolworths breach), 150 exercises, A2–B2, Korean
  notes; no masthead name. One defect inside it: the E1 "사흘 간격"
  wording (listed under E1, not counted here).
- **Target-content identity (English level):** re-ran the builder's
  `check_text_edits.py` — only 5 English→English edited lines: the 2
  legitimate header lines (title form; reader language `Korean (ko)`)
  plus 3 E1 staleness lines (P3 closing, P7 golden, Q102 stem). All
  article text, exercise stems, keys and model text are otherwise
  byte-identical to the core. (The builder's `check_target_identity.py`
  lists 258 "uncovered" lines, but that script's literal-membership test
  over-flags explanation-layer lines — e.g. bare keys like "Wednesday"
  in vocabulary tuples; my re-run reproduces the builder's identical
  output, and the text-level check above is the decisive one.)
- **No internal labels on rendered pages:** print-text sweep finds no
  week numbers, slugs, "cover", SOP or proofread mentions; only the
  verb "covers" (Q97 key) and the 6 intentional TO-FILL boxes.
- **Q80 fix still present:** registry and printed key read "Young people
  are going online." — no "still".

## Notes for the coordinator

- `dump_reg.py` hardcodes its OUT path to the builder's scratch
  `registry.json`. My re-run of it inside the scratch copy rewrote that
  file (mtime Dec 7 18:25). The content is deterministic from the same
  sources (registry 150, same by-page/level/type counts as the builder's
  `reg4.log`), and no edition file was touched — edition SVGs re-hashed
  byte-identical afterwards. Flagging only so the overwrite is on record.
- The core is mid-fix (build 6): it has already corrected E1 to "two
  days" in all four English occurrences, while E2's wording and E3's
  "under lights" are still as printed here. The cascade should take the
  core's "two days" wording (and "이틀 간격" for the ABSTRACT), plus the
  E2 "already" decision and a rewritten WHY ADELAIDE? box, then rebuild
  + re-render + a fresh full re-proof of this edition (SOP §8 rule 4).

## Verdict note

Per the brief, the verdict counts ONLY issues outside the three known
en-core errors (E1/E2/E3, listed separately above under "En core errors
(known, cascade pending)"). One such issue was found (P5 "double").

**Verdict: NOT FINAL — 1 issue.**
