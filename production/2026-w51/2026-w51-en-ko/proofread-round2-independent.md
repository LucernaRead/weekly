# Proofread — round 2 (independent) — 2026-w51-en-ko

Edition: English target × Korean reader, VOL.8, week 14–20 December 2026.
Proofreader: independent (fresh agent, skeptical view). Scope: the RENDERED
product after the cascade — all 8 cards viewed, both PDFs (pdftotext),
text export, ABSTRACT — plus a full re-run of the gates in a scratch copy.
The cascade agent's FIX-LOG and the round-1 independent report are treated
as claims only; every item below was re-checked by me from scratch,
including the four cascade fixes against fresh sources I searched myself
on 2026-12-07. Core-en build 7 (FINAL, round-4 independent, 0 issues) is
the reference core.

## Products verified (SHAs measured myself, not trusted)

| file | bytes | SHA-256 | matches KIT |
|---|---|---|---|
| `The-Lucerna-VOL8-en-ko.pdf` (print) | 17,629,810 | `7932edee6af9364c2ff544918b890334fcd6665ab34c1e31d88fc20432dd2d49` | yes |
| `The-Lucerna-VOL8-en-ko.web.pdf` (web) | 1,996,798 | `b672460accf6b7e03167dba3db244f3f0f5033b08af031d578aab4e678bb5cf0` | yes |
| `2026-w51-en-ko.text.md` | 52,597 | `d4beb164eb34dfc8b5411533e3d1a34d7b13e228ae437152ebf0de4d80307c7d` | yes |
| `ABSTRACT.txt` | 388 | `ee640a67159b3c525597649c996382db6534ce94fa3902f23f99e3cdad1a1fcd` | yes |

Scratch for this round:
`hidden_files/w51/scratch-proof-en-ko-r2-dec07/` (build copy, run6.log,
freeze6.log, p8-extract6/compare6, occlusion6, boxtitle6, spill6,
freeze-diff6, print6/web6.txt, registry6.json, junctions6.json,
text-edits6.txt, svg-sha256-before/after).
`run.py` was run ONLY in the scratch copy, never in the edition dir.
Edition SVGs re-hashed after all work: byte-identical to before.

## Gates re-run by me (scratch copy, build 6)

- `run.py`: rc=0, zero warnings, TOTAL 150, MODEL 99 words. Flow ends match
  the KIT exactly (P8-battery 1269/1555; P8-keys cursor 2552/2560).
- `freeze.py baseline`: **8/8 SVGs byte-identical** (reproduced from the
  scratch copy; shipped edition SVGs unchanged by the run).
- `freeze.py diff` core-en vs edition: per-page added/removed strings are
  the explanation layer (Korean + re-laid English furniture); CJK added
  1917 chars, all Hangul/U+3000 — identical to build 4/5.
- `p8.py extract`: noted set **82/150**. `p8.py compare --total 150`:
  **EXTRA_ONLY, missing=[], extra 8 ([3, 4, 13, 14, 19, 21, 38, 41] —
  legitimate Korean translations of core notes, keys identical),
  keydiff=[150]** — byte-identical to the build-4 adjudicated baseline
  (see adjudication below). rc=0.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**.
- `boxtitle_check.py`: 22 titles, 345 body lines, **0 DEFECT, 0 OBSERVE**.
- `spill_sweep.py`: 36 boxes, 184 candidates, **0 SPILL**, 184 OBSERVE.
- `pdftotext` print vs web: **byte-identical, 47,715 bytes** (raw);
  -layout also byte-identical, 101,905 bytes.
- Registry (re-dumped in scratch copy): **150; by page 10/17/18/18/18/18/
  12/39; A2 58 / B1 68 / B2 24**; numbering 1–150 continuous, no gaps/dupes;
  diff vs cascade registry5: **0 entries differ**. Q102 key `films`,
  Q71 key `accounts`, Q52 key `win`, Q58 key `b` — all unchanged.
- Three-way key check (registry vs printed keys in the print PDF,
  whitespace-collapsed): 79 multi-char keys, 78 present; Q45 present in
  two halves split across the `—제3면—` separator in pdftotext order
  ("45. The previews" … "started on December 15.") — the known pdftotext
  artefact, same as round 1; Q150 present space-stripped. 71 single-letter
  keys covered by the p8 compare (missing=[]). **150/150 modulo the known
  Q45 pdftotext artefact.**
- `checks.py`: does not exist — neither in core-en nor in this edition
  (verified by filesystem search; the core FIX-LOG build-5 note already
  records the brief's "checks.py" line as an error). No pass is claimed
  for it.

## Cascade fixes — fresh verification (my own searches, 2026-12-07)

### E1 — "two days" (films open TWO days apart) — FIXED, all 5 spots

Fresh sources: Radio Times ("Avengers: Doomsday — Release date:
Wednesday 16 December in cinemas"; "Dune: Part Three — Release date:
Friday 18 December in cinemas"; the two release "within just a couple of
days of each other"); Screen Daily (Wed Dec 16 Avengers, Fri Dec 18
Dune); ornapo.co.uk ("Avengers: Doomsday opens in the UK on Wednesday
16 December, two days before Dune: Part Three on 18 December").
Dec 16 (Wed) → Dec 18 (Fri) = two days apart (`date -d` verified).
US opening for both films is Fri Dec 18, consistent with the brief.

Occurrences in the live sources (content*.py, text.md, ABSTRACT.txt,
both PDF text layers):
1. P3 lede `content34.py:17` / text.md:335: "open two days apart" ✓
2. P3 closing sentence `content34.py:17` / text.md:335: "Two films, two
   days — and one very busy cinema." ✓ (was "three days")
3. P7 golden sentence `content7.py:52` / text.md:845: "Two films, two
   days — and one very busy cinema." ✓
4. Q102 stem `content7.py:69` / text.md:877: "Two ___, two days — and one
   very busy cinema." — key `films` unchanged ✓
5. ABSTRACT.txt:1: "두 편의 블록버스터 이틀 간격 개봉" ✓ (was "사흘 간격")
- "three days": **0×** in content*.py, ABSTRACT.txt, text.md, and both
  PDF text layers (whitespace-collapsed). Remaining "three days" hits
  anywhere in the edition dir live only in the historical records
  (FIX-LOG.md, proofread-round1*.md, WEEKLY-KIT.md) — not in the product.
- Remaining "three" uses checked one by one and all correct: "the last
  three in the camp", "three ways to say it", "three things", "three
  times the number", "three sentences", "more than three years",
  "Three finals, twelve days". No misfire.
- "two days" appears 4× in each PDF raw text layer (lede, closing,
  golden, Q102 stem) — matches the core exactly.

### E2 — Tongue / Wood (P4) — FIXED

Printed now, `content34.py:106` / text.md:451: "England have made one
change: Josh Tongue comes in for Gus Atkinson. Mark Wood is already out
of the rest of the series with a knee injury."
Fresh sources: ICC — "The visitors make one change to their side, with
Gus Atkinson stepping aside for fellow fast bowler Josh Tongue";
TNT Sports — "Josh Tongue replacing Gus Atkinson… Mark Wood ruled out
for the rest of the series"; mrcricketuae — "Tongue comes in place of
Gus Atkinson… the tourists have already lost the services of Mark Wood
due to the recurrence of a left knee injury"; CricTracker — Wood "ruled
out of the remainder of the series… He subsequently missed the Brisbane
Test… Matthew Fisher [called] into the squad"; 3rd-Test XI lists Will
Jacks. The "already" now marks Wood's absence as pre-existing, so the
one-change paragraph can no longer be misread as Wood being the change.
Old wording "Mark Wood is out of the rest of the series" (without
"already"): **0×** in live sources and both PDF text layers.

### E3 — "under lights" (P4 WHY ADELAIDE? box) — FIXED

Printed now, `content34.py:117` / text.md:469: "The third Test is played
in daylight, with a red ball — and the first session, in the Adelaide
heat, is the hardest time to bat."
Fresh sources: Cricket Australia match preview (via usfijitimes) —
third Test Dec 17–21, first ball 10:30am AEDT; sessions 10am–12noon,
12:40–2:40pm, 3–5pm, all daylight; "Eight of Australia's past ten Tests
in Adelaide have been played with a pink ball. This Ashes bout will be
only the third time since 2015 that a red Kookaburra will be employed at
the ground." ECB — "a day-night Test at the Gabba in Brisbane (4-8
December) before the third Test at the Adelaide Oval (17-21 December)".
"under lights": **0×** in live sources and both PDF text layers.

### E4 — "more than double" (P5) — FIXED

Printed now, `content56.py:17` / text.md:563: "That is more than double
the 750,000 it reported at the end of June."
Fresh source: Meta's own Dec 6, 2026 update (about.fb.com) — 1,536,000
accounts (1,059,000 Instagram + 477,000 Facebook = 1,536,000 exactly);
"Our latest cumulative total of over 1,530,000 accounts represents a
significant increase on the more than 750,000 reported in our August
2026 update". Arithmetic: 1,536,000 / 750,000 = 2.048×, so "double"
was wrong and "more than double" is right. "That is double the 750,000":
**0×** in live sources and both PDF text layers.

## D2 / D2b (svglib.py) — intact

- Edition `svglib.py` carries the D2 fix (trailing-space runs advance by
  unkerned per-char width sum, ~lines 306–312) and the D2b fix (per-glyph
  rounded advance sum, ~line 328). Core-en `svglib.py` has neither
  (0 "unkerned" hits) — the edition copy was NOT overwritten by the core.
- Junctions re-measured on the final render cards with the cascade's
  `measure_junctions5.py` (re-run by me as junctions6): **34 junctions,
  0 at ≤1 px, min 7 px** (distribution 7:7, 8:10, 9:4, 10:2, 11:8, 15:2,
  20:1) — identical to build 4/5.
- P8 key 52 "win" / key 58 "b", measured directly on the P8 card:
  key 58's note junction ("58. b (" → Korean "합계…") has a **6 px** clear
  gap (Latin ink ends x=931, Korean ink starts x=938, rows 2195–2205);
  it is not in the tool's 34 because the tool only counts boundaries
  where a run ends/starts with a space, and this one abuts "(". Key 52
  prints no note on P8 (it is not in the noted set in either core or
  edition — the "win = 경기에서 이기다" gloss lives in the registry
  only), so "52. win" sits inside a single Latin run with no Latin→CJK
  boundary to collapse; the 8 P8 junctions the tool does measure are
  7–8 px (y 2095, 2290, 2309.5, 2465.5, 2485, 2504.5, 2517, 2536.5).
  Both keys ≥2 px. "52. win" and "58. b (합계 점수 b)" are legible with
  clear spaces on the viewed P8 card.

## P8 last baseline (measured on the rendered P8 SVG, not the flow cursor)

Last printed key baseline **y=2558.78** — the continuation line of Q45
("Denis Villeneuve adapted Dune Messiah. · 45. The previews…"), the
largest-y answer-key text element in `svg/p8-test.svg` (footer at y=2624
excluded). Guide 2560: inside by 1.22 px. (The P8-keys flow cursor, 2552,
is not the baseline; the last printed line sits 6.78 px below it.)

## Target-content identity vs core-en build 7

Re-ran the text-edits check fresh: only **2** English→English edited
lines, both legitimate header lines (title form; reader language
`Korean (ko)`). The 3 E1 staleness lines from round 1 are gone — article
text, exercise stems, keys and model text are otherwise byte-identical
to the core. TO-FILL tags identical to core (T1–T6, one each).

## Full read-through (text.md, all 1343 lines, read by me)

- P1: Man City verdict (958 pages, 114/115, £830.69m, Al Mubarak
  sanctioned, Soriano/Pearce misled, Mansour did not know, appeal Oct 1,
  decision expected 2027, 40–50 points only a report); SPOTY six names,
  winner Sun Dec 13 Salford; jungle final Mon Dec 7, 9 p.m., final three
  Rooney/Burrows/Francis, 1/10, no cash prize; THREE FINALS, TWELVE DAYS
  (Dec 7 → Dec 13 → Dec 19 = 12 days). TO-FILL T1/T2 intact.
- P2: schools break up Fri Dec 18, back Mon Jan 4; NI Dec 21–Jan 1;
  Scotland Jan 5/6 (Tue/Wed — `date -d` verified); Met Office passage
  verbatim, no invented temperatures; solstice Mon Dec 21; Christmas
  Fri Dec 25. Exercises A–D, keys consistent with stems.
- P3: films (E1 fixed, see above); Strictly final Sat Dec 19, 6:30 p.m.,
  semi Dec 12, hosts Willis/Widdicombe/Radebe, judges Ballas/Revel
  Horwood/Mabuse/Du Beke, Christmas special Fri Dec 25, 5:20 p.m.;
  Christmas Number One counting week Fri Dec 18–Thu Dec 24, 11:59 p.m.,
  announced Christmas Day on BBC Radio 1; Wham! No.1 2023 and 2024,
  Kylie 2025 winner, 75th. TO-FILL T3 intact.
- P4: Ashes (E2/E3 fixed, see above); Ireland women beat Poland 2–0
  Sat Dec 5 (3–0 aggregate), World Cup 2027 Brazil; Euro 2028 draw
  Sun Dec 6, Group B (Spain/France loser + Ireland + North Macedonia +
  Armenia); Alex Dunne F2 champion Abu Dhabi Dec 6; Ciara Mageean died
  Nov 1, aged 34; Matchweek 16 table after 14 games (Arsenal 31, Man
  City 27, Liverpool 25). TO-FILL T4/T5 intact.
- P5: ban anniversary Thu Dec 10; Meta figures sum exactly
  (1,059,000 + 477,000 = 1,536,000); eSafety 81% (down from 86%);
  fine A$49.5m, proposed doubling to A$99m; GTA VI launched Thu Nov 19,
  32.5m units pre-release, $3.79bn day-one, 99 Metacritic; darts started
  Fri Dec 11, Alexandra Palace Great Hall, Littler vs Kist opening
  night, final Sun Jan 3, £1m of £5m, ~180,000 fans. Ex. 71 key
  `accounts` unchanged. (The "one research firm estimated about 53
  million copies and $4.7 billion in the first week" line is hedged as
  an estimate; no exercise depends on it — noted, not flagged, same as
  round 1.)
- P6: Woolworths breach disclosed Fri Dec 4, ~14m records, no
  card/bank/password/ID data, NZ unaffected, app/website offline,
  dark-web claim 10.3m unverified; Bank Rate 4%, raised Nov 5 from
  3.75% by 8–1, next decision Thu Dec 17 noon, 64/65 economists hold;
  energy arithmetic checks: £2,166 − £1,723 = £443; £443/£1,723 ≈ 26%;
  £100 to ~20m households from Jan 4; Buffett died Tue Dec 1, aged 96,
  stepped down as CEO end of 2025 (Greg Abel, from Edmonton), chairman
  emeritus Sept 2026. TO-FILL T6 intact.
- P7: all 8 golden sentences are verbatim quotes from this issue's own
  articles, each with its source page; THE DRILLS bridge wraps to top of
  column 3 ("Adelaide / phone / mortgage / would / were.") — full list
  present, same column-flow behaviour as the core; READERS' CORNER
  carries the VOL.7→VOL.8 promise in Korean; AN EXAMPLE LETTER carries
  the editor's example verbatim in English plus the Korean disclosure;
  Johnson portrait caption (Reynolds, 1772) correct; NEXT WEEK (solstice
  Mon, Christmas Fri, Harry Potter Christmas Day, darts final Sun Jan 3)
  consistent.
- P8: battery A–H complete; MODEL text 99 words by the builder's
  convention (whitespace tokens containing an alnum character — my
  cross-check: 101 whitespace tokens minus 2 bare "—" tokens = 99;
  "under-16s" counts as one word), within the 80–100 instruction;
  ANSWERS with all 8 page separators; Q80 reads "Young people are going
  online." — no "still".
- Weekdays re-checked with `date -d` (Europe/London): Dec 6 Sun, Dec 7
  Mon, Dec 12 Sat, Dec 13 Sun, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu,
  Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 24 Thu, Dec 25
  Fri, Jan 1 2027 Fri, Jan 4 2027 Mon, Jan 5 Tue, Jan 6 Wed — all match
  the paper.
- Scripts: text.md Latin 28,243 + Hangul 2,636 only; 0 Cyrillic,
  0 Hiragana, 0 Katakana, 0 Han ideographs. Print text likewise 0/0/0.
- No internal labels on rendered pages: print-text sweep finds no week
  numbers, slugs, "cover", SOP or proofread mentions; only the verb
  "covers" (Q97 key) and the 6 intentional TO-FILL boxes.
- TO-FILL ×6 verbatim from core, all present once, boxed, unfilled
  (T1 jungle P1, T2 SPOTY P1, T3 Strictly P3, T4 Ashes 3rd Test P4,
  T5 Matchweek 16 P4, T6 Bank of England P6).
- ABSTRACT.txt: Korean, practice framing, topics named, 150 exercises,
  A2–B2, Korean notes; no masthead name; "이틀 간격" correct (E1).

## Card views (all 8, viewed myself)

- **P1 (front).** Masthead, kicker, lead, TO-FILL T1/T2 boxes, gloss,
  word of the week, searches rail, IN BRIEF, LIGHTNING QUIZ. No
  overflow/overlap. Footer `제 1 면 / 총 8 면`.
- **P2 (life).** Calendar box, SAY IT strip, exercises A–D, Korean
  instructions. Matching D options a–d align with registry keys
  (24=c, 25=d, 26=a, 27=b). No overflow/overlap. Footer `제 2 면 / 총 8 면`.
- **P3 (culture).** Lede "open two days apart"; closing "Two films, two
  days — and one very busy cinema." reads in full; TO-FILL T3 intact;
  COMING SOON, FIVE SENTENCES. No overflow/overlap.
  Footer `제 3 면 / 총 8 면`.
- **P4 (sport).** "Mark Wood is already out of the rest of the series
  with a knee injury." reads in full; WHY ADELAIDE? box reads in full
  ("played in daylight, with a red ball — and the first session, in the
  Adelaide heat, is the hardest time to bat."), fits inside the box;
  TO-FILL T4/T5 intact. No overflow/overlap. Footer `제 4 면 / 총 8 면`.
- **P5 (youth).** "That is more than double the 750,000 it reported at
  the end of June." reads in full, fits in the column; THE BAN IN
  NUMBERS box; ex. 71 "Meta removed 1,536,000 __." No overflow/overlap.
  Footer `제 5 면 / 총 8 면`.
- **P6 (deep read).** TO-FILL T6 intact; READ THE CHART box; WHAT TO DO
  AFTER A BREACH. No overflow/overlap. Footer `제 6 면 / 총 8 면`.
- **P7 (language).** WORDS/GRAMMAR/GOLDEN SENTENCES/ERROR CLINIC
  (`고치세요`); golden sentence and Q102 both read "two days" in full;
  portrait + TOOLBOX + READERS' CORNER + AN EXAMPLE LETTER + NEXT WEEK.
  No overflow/overlap. Footer `제 7 면 / 총 8 면`.
- **P8 (test).** Battery A–H complete, MODEL text intact, ANSWERS with
  all 8 page separators, keys end y=2558.78 (see above); "52. win" and
  "58. b (합계 점수 b)" legible with clear spaces. No overflow/overlap.
  Footer `제 8 면 / 총 8 면`.
- No flow fragment on a wrong column, no overflow, no overlap, no footer
  intrusion on any page. Korean footer + `Page N of 8` on all 8 cards.

## Adjudicated acceptances (not issues — identical to build 4)

- `p8.py compare` EXTRA_ONLY, extra 8 ([3, 4, 13, 14, 19, 21, 38, 41]):
  the edition prints Korean translations of core notes the core filters
  out; keys identical. Adjudicated acceptance per DECISION.md.
- `keydiff=[150]`: Q150's registry key is the writing exercise's
  explanation-layer label, translated into Korean, as a Korean edition
  requires; the core's key is the English label. `keydiff=[]` would mean
  leaving the writing instruction in English.
- Noted set 82/150 (core prints 74/150): the tool measures exercises
  carrying a PRINTED note, not total exercises; 150/150 is not what it
  measures.
- Q45 key present in the print PDF only split across the `—제3면—`
  separator in pdftotext order: a pdftotext artefact, not a missing key
  (the key is printed contiguously on the card).

## Notes for the coordinator

- `dump_reg.py` hardcodes its OUT path to the builder's old scratch
  `registry.json` (`scratch-fanout-en-ko-dec07/registry.json`). My re-run
  inside the scratch copy rewrote that file (mtime Dec 7). The content
  is deterministic from the same sources (registry 150, same by-page/
  level counts as the cascade's registry5, 0 entries differ), and no
  edition file was touched — edition SVGs re-hashed byte-identical
  afterwards. Flagging only so the overwrite is on record (same note as
  round 1).
- W50 reference check: W50 en-ko legitimately uses "three days" in
  unrelated stories (Zootropolis 2's $497.2m "in three days"; the Nations
  Championship final "three days") — confirming "three days" was never
  globally banned; only this issue's film interval was wrong, and it is
  now fixed everywhere.
- One low-resolution misread caught and corrected during this round: on
  the full-page P8 view, Q113's note looked like "(writes = 원장 단수)";
  the SVG text element reads "(writes = 3…" and the registry note is
  "writes = 3인칭 단수" — correct, no typo. The SVG, not the thumbnail,
  decides.

## Verdict

**Verdict: FINAL — 0 issues.**
