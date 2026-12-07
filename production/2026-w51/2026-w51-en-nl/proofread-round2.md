# Proofread round 2 — INDEPENDENT — 2026-w51-en-nl (VOL.8)

Independent proofreader (did not build or fix this edition). Full fresh
round after the cascade fix (core-en build 7 E1–E4 + P7 attribution
spacing fix). Verified against the rendered product (cards, SVGs, both
PDF text layers), not against the builder's claims. No files edited;
no re-render in the edition dir; run.py re-run only in a scratch copy.

## Identity / SHAs (all match the task's verified values)

- Print PDF: 16,613,598 B,
  sha256 `4bd3ad44b287f72e8667f91039e804d575b64f7a8ece5907ba35f526e341f9d1`
- Web PDF: 1,840,125 B,
  sha256 `d020077def97a38e1ac2f6352ade21584142964d210b0e2c72a7ba612f67f448`
- text.md: 51,675 B,
  sha256 `c5ae926708d648db75edcb62a40f14937b883b8d208bf3f24b03a2b24ff1ca97`
- ABSTRACT.txt: 401 B,
  sha256 `b6183c9ca87181906349d66d79ba59f3e720592e011d2af29610d1e719757bfa`
- Print PDF size is NOT flagged: en print PDFs are ~16 MB by design of
  the wired path; the slimming rule does not apply here.

## Cascade fixes — each verified independently

- **E1** — "three days" / "drie dagen": 0 occurrences in sources,
  .text.md, ABSTRACT, and both PDF text layers. "two days" present in
  the P3 lede, the closing sentence, the P7 golden sentence, and Q102
  (key `films` unchanged); seen on the P3 and P7 cards. Dec 16 → Dec 18
  is two days apart (date -d verified; Radio Times / Screen Daily
  confirm Wed Dec 16 / Fri Dec 18 UK releases).
- **E2** — P4 reads in full: "England have made one change: Josh Tongue
  comes in for Gus Atkinson. Mark Wood is already out of the rest of
  the series with a knee injury." — including "already". Seen on the P4
  card and in both PDF text layers. Fresh sources confirm: Tongue
  replaced Atkinson as England's only change; Wood was already out
  with a knee injury (ruled out for the rest of the series).
- **E3** — WHY ADELAIDE? box: "The third Test is played in daylight,
  with a red ball — and the first session, in the Adelaide heat, is the
  hardest time to bat." Seen on the P4 card. Fresh sources confirm:
  first ball 10:00 local, daytime sessions, red Kookaburra — only the
  third red-ball Test at Adelaide since 2015.
- **E4** — "That is more than double the 750,000 it reported at the end
  of June." Seen on the P5 card. 1,536,000 / 750,000 = 2.048×. Meta's
  Dec 6 update confirms 1,536,000 = 1,059,000 IG + 477,000 FB.
- **ABSTRACT** — Dutch: "twee blockbusters in twee dagen" (not "drie
  dagen"); practice framing, one line, 401 B.
- **P7** — 8 quotes + 8 attributions, one-to-one, measured in
  p7-lang.svg: all 8 attributions at x=538.5 (middle column),
  y = 1578.36 / 1711.60 / 1844.84 / 1978.08 / 2111.32 / 2244.56 /
  2377.80 / 2511.04. The 8th quote ("The race is open — and the songs
  are already playing.") sits at y=2428.00 and its attribution
  "—— From page 3 of this issue." sits directly under it at y=2511.04,
  same column. THE DRILLS header is at y=228.0 in its own column —
  no orphaned attribution atop the drills column. Confirmed by eye on
  the P7 card.

## Facts re-checked against fresh sources (2026-12-07)

All dates/weekdays verified with `date -d` (Europe/London). Claims
re-checked and confirmed: Man City verdict Sun Dec 6, 114/115 charges,
958 pages, £830.69m disguised sponsorship, Al Mubarak / Soriano /
Pearce, Mansour not knowing, appeal lodged Oct 1, decision expected
2027, 40–50 point deduction reported only; SPOTY shortlist (Hunt,
Kane, Kerr, Littler, McIlroy, Weston) announced Mon Dec 7, winner
Sun Dec 13 live from Salford; I'm a Celebrity final Mon Dec 7, 9 p.m.
ITV1, finalists Rooney / Burrows / Francis, Rooney 1/10 biggest-ever
favourite, no cash prize; schools break up Fri Dec 18; NI holiday
Mon Dec 21 – Fri Jan 1; Scotland back Tue Jan 5 / Wed Jan 6;
solstice Mon Dec 21; Christmas Day Fri Dec 25; London shortest day
< 8 hours daylight; Avengers Wed Dec 16 / Dune Fri Dec 18, previews
Tue Dec 15; Strictly final Sat Dec 19, 6:30 p.m. BBC One, hosts
Willis / Widdicombe / Radebe, semi-final Sat Dec 12, two new
routines each, Christmas special Fri Dec 25, 5:20 p.m.; Christmas
Number One 75th, counting Fri Dec 18 – Thu Dec 24, 11:59 p.m.,
announced Christmas Day on BBC Radio 1, 1–3 p.m., first Christmas Day
reveal since 2020, Wham! No. 1 in 2023 and 2024, Kylie last year's
winner; Ashes 3rd Test Thu Dec 17 – Mon Dec 21, Adelaide Oval,
Australia lead 2–0 after eight-wicket wins in Perth and Brisbane,
Cummins returns, two more Tests follow (Melbourne, Sydney); Ireland
women beat Poland 2–0 Sat Dec 5, 3–0 agg, qualify for 2027 WWC in
Brazil; Ciara Mageean tribute (European champion runner, died aged
34); Euro 2028 Group B draw Sun Dec 6 (Spain or France + North
Macedonia + Armenia); Alex Dunne first Irish F2 champion in Abu
Dhabi after his rival crashed on the first lap; PL after 14 games:
Arsenal 31, Man City 27, Liverpool 25 (verified against live table);
Liverpool–Tottenham Sat 5:30 p.m., Arsenal–Man Utd Sun 4:30 p.m.;
Australia under-16 ban anniversary Thu Dec 10; Meta 1,536,000
accounts (1,059,000 IG + 477,000 FB), 81% still on a platform in
March 2026 (down from 86%), proposed max fine doubled to A$99m
(from A$49.5m — the A$109m figure in other reporting is a separate,
newer duty-of-care bill); GTA VI launched Thu Nov 19, PS5/Xbox,
32.5m pre-release units, $3.79bn day-one sales, Metacritic 99,
~53m / ~$4.7bn first-week estimate; darts started Fri Dec 11 at
Alexandra Palace, Great Hall first time, ~180,000 fans, £1m top
prize / £5m fund, Littler vs Kist opening night, R1 ends Sat Dec 19,
R2 starts Sun Dec 20, final Sun Jan 3; Woolworths breach disclosed
Fri Dec 4, ~14m records, dark-web seller claims 10.3m (unverified),
sample published Dec 7, no cards/bank details/passwords/IDs, NZ
customers not affected; Bank of England Thu Dec 17, 12 noon, Bank
Rate 4% (raised from 3.75% Nov 5, 8–1, first rise in >3 years),
markets ~75% on a rise to 4.25%, 64 of 65 economists expect a hold
until February, Nov inflation figures Wed Dec 16; energy cap +26%
from Jan 1, 2027, £1,723 → £2,166 (£443 more), £100 to ~20m
households in England from Jan 4; Buffett died peacefully Tue Dec 1,
aged 96, successor Greg Abel (CEO from end of 2025, chairman Sept
2026), fortune ~$150–160bn to charitable foundations; Harry Potter
series premieres Christmas Day (P7 NEXT WEEK preview). Internal
arithmetic checked: "Three finals, twelve days" (Dec 7 → Dec 19),
"six days later" (Dec 19 → Dec 25), "Four days after the solstice"
(Dec 21 → Dec 25). No international politics; EN content is
UK/Australia/Ireland domestic plus culture/sport — no US news
beyond the Buffett business obit and GTA VI.

## Language / keys (all 150 checked)

- Dutch explanation layer: glosses, bridges ("Uitleg: " / "Uitleg — "),
  type names, instr labels (Invullen / Herschrijven / Verbeter het),
  registry notes, section subtitles, "— Pagina N —", footers
  ("Pagina N van 8") — correct Dutch throughout; no residual English
  instruction labels ("Fill in" / "Rewrite" / "Correct the" /
  "Match the words": 0 hits in the SVGs). Spot-checked glosses:
  verdict/guilty, to break up, the solstice, treble 20 = 60, a breach,
  present perfect / passive / second conditional rules — all correct.
- English target content matches FINAL core-en build 7 (freeze diff
  adjudicated below); no wrong-language strings in article text,
  stems, or keys.
- All 150 keys checked against stems/options/articles: every MCQ key
  matches its options (incl. Q7 C, Q8 B, Q9 A, Q10 D, Q28 D, Q29 A,
  Q30 D, Q31 C, Q32 D, Q33 C, Q46 B, Q64 A, Q65 D, Q66 B, Q67 C,
  Q68 A, Q69 D, Q82 D, Q83 B, Q84 C, Q85 D, Q86 A, Q87 D, Q120 C,
  Q121 B, Q122 C, Q123 B, Q124 A, Q125 B, Q126 D, Q127 A, Q128 B);
  all five matching sets map correctly (P2 D 24c/25d/26a/27b;
  P3 C 38b/39a/40d/41c; P4 C 56c/57a/58b/59d; P5 C 74c/75b/76d/77a;
  P8 F 141c/142a/143d/144b); cloze 112–119 (Monday / writes / opens /
  break / start / writes / rises / watches) and dialogue 145–149
  (Wednesday / start / 3D / popcorn / tonight) all correct; Q102 key
  `films`, Q150 open writing question with model text (99 words).
- Q150 is the only registry key differing from the core (translated
  label) — legitimate.

## Layout / geometry — all 8 cards viewed by eye

P1–P8 cards viewed one by one: no overlap, no spill, no cut glyphs,
no widows, no occlusion, no fine lines through text. P1 TO-FILL T1/T2,
P3 T3, P4 T4/T5, P6 T6 boxes all present and boxed, unfilled.
- **P8 rule (last baseline, not flow cursor, not bbox bottom):**
  measured myself from the rendered print PDF (PyMuPDF span
  origins, page 1462.5×2025 pt → SVG units ×4/3): the last ANSWERS
  key span origin is y=1919.09 pt = **2558.8 SVG units** — 1.2 inside
  the 2560 guide, descender bottom ~2562.8, footer rule at 2596
  (33.2 clear). The footer itself (baseline 2624) is below the rule,
  as designed. P8 min font 11.25pt; whole-doc min 11.25pt.
- Flow ends (run.py re-run in scratch copy): P7-main 1871 (= core),
  P8-keys 2532/2560, all other flows inside their bottoms.

## Reader-facing hygiene

- No internal labels/codes/week numbers in reader-facing copy
  ("TO-FILL" is the product's own boxed placeholder, present by
  design; "VOL.8" is the masthead). The `.text.md` header line naming
  the slug is export metadata, identical in form to the core's header.
- No "cover" / language·country kicker anywhere reader-facing.
- Title contains no masthead name. ABSTRACT is practice-framed
  ("150 Engelse oefeningen … met Nederlandse uitleg en antwoorden
  op pagina 8"), never news-framed. Excerpt is the shared English
  one (frontmatter, same as core).
- P7 Readers' Corner: no real letters invented — editor's example +
  disclosure, promise rolled to VOL.9. Correct per F-MAIL rule.

## Gates re-run by me (tools/venv/bin/python only)

- `run.py` (scratch copy of the edition sources, assets included):
  rc=0, TOTAL 150, MODEL 99 words, zero FLOW OVERFLOW / HEAD TOO
  WIDE / BOX TITLE TOO WIDE.
- `p8.py extract`: noted set 74/150 (same set as core).
- `p8.py compare` vs core: CLEAN, missing=[] extra_count=0,
  keydiff=[150] (translated Q150 label only).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  0 flags.
- `boxtitle_check.py`: 22 titles, 194 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- `spill_sweep.py`: 36 boxes, 154 candidates, 0 SPILL, 154 OBSERVE.
- `freeze.py diff` (core vs edition SVG): added CJK 9 (all U+3000),
  added Latin strings 274. I read every removed string in the JSON:
  all are Dutch-explanation-layer replacements (English instr
  labels, gloss fragments, "Page N of 8", answer-note fragments) —
  no article text, headline, stem, or key removed. Added strings
  are all Dutch explanation layer. ADJUDICATED PASS.
- `pdftotext` print vs web: byte-identical, 46,828 B (raw) and
  100,270 B (-layout). Web PDF has a real text layer.
- Old-phrase grep across sources, .text.md, ABSTRACT, both PDF text
  layers: 0 hits for "three days", "drie dagen", "under lights",
  "evening session", "That is double the 750,000",
  "comes in, and Mark Wood".

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proofread-en-nl-r2-dec07/`
(print.txt, web.txt, print-layout.txt, web-layout.txt, p8-extract.txt,
p8-compare.txt, occlusion.txt, boxtitle.txt, spill.txt,
freeze-diff.txt, freeze-r2.txt, freeze-r2.json, run-r2.log,
run-copy/ with the run.py re-run).

## Issues

None. 0 issues found in this round.

**Verdict: FINAL — 0 issues.**
