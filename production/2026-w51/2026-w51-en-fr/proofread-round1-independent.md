# Independent proofread — round 1 — 2026-w51-en-fr

Independent proofreader (fresh agent, skeptical view). Full SOP §8 round on the
rendered product. All builder claims re-measured independently; nothing taken on trust.
No edition source file was edited. Gate logs are in
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-en-fr-dec07/`.

## 1. SHA / size verification — all 4 match the builder's claims exactly

Measured 2026-12-07 on the shipped files in
`production/2026-w51/2026-w51-en-fr/`:

| file | bytes | sha256 |
|---|---|---|
| `The-Lucerna-VOL8-en-fr.pdf` | 16,617,449 | `9903d29006148a967a8f3279679aeab8d2f07cde66506b680ce899da3696d036` |
| `The-Lucerna-VOL8-en-fr.web.pdf` | 1,843,981 | `3770ddfbd2ea3ce6b77b499c849b0a4d720efd7329b5b02569f5831363453f8d` |
| `2026-w51-en-fr.text.md` | 52,648 | `e272bc0b6fd43badecd86d3e9ba5338dfbc148c87a30d60fe34b896b087e7887` |
| `ABSTRACT.txt` | 494 | `b309df40a845bdc0a2eab69fe9937e57107f8d2a8e18573589e68e6d534e6b2f` |

`ABSTRACT.txt` is French, a single line, VOL.8 — content verified by reading.

## 2. Rebuild in scratch — reproduced byte-identically

Copied the edition sources to scratch, ran `run.py` (RC=0, no overflow / too-wide
warnings), `render.py` (RC=0), `dump_reg.py` (RC=0). Registry: TOTAL 150;
by page 10/17/18/18/18/18/12/39; levels A2 58 / B1 68 / B2 24 — all as claimed.

- Rebuilt print PDF sha256 `9903d290…` — byte-identical to the shipped PDF.
- All 8 rebuilt SVG sha256s identical to the shipped SVGs.
- Freeze baseline on core-en: 8/8 SVGs byte-identical; shipped core SVGs unchanged
  by the run (re-hashed before/after).

## 3. Gates — all re-run independently, all green

| gate | result |
|---|---|
| freeze diff (core-en vs fr) | added CJK 9, all U+3000 (2,1,1,1,1,1,1,1 per page); added Latin 261; removed 206 strings — every one audited: furniture, glosses, instructions, Readers' Corner, P8 re-wrap fragments. No article text, headline, stem or key removed. SVG palette identical to core (19 fills); VOL.8 count 11 = core. |
| p8 extract | core 74/150, fr 74/150, identical noted sets |
| p8 compare | CLEAN — missing=[], extra=0, keydiff=[150] only |
| occlusion audit | 0 flags (selftest OK, all planted classes fired) |
| boxtitle check | 22 titles, 192 lines, 0 DEFECT, 0 OBSERVE |
| spill sweep | 0 SPILL (152 OBSERVE, all adjudicated non-spill) |
| print vs web pdftotext | byte-identical, raw 47,011 B and layout 102,265 B |
| pages / size | 8 pages, 1462.5 × 2025 pts |
| font minima | whole-doc 11.25 pt; P8 answers zone 11.25 pt |

## 4. Three-way key check (independent method)

- (a) Registry keys vs core: 149/149 registry keys are contained verbatim in the
  core's answer entries. Q150 is the only difference — the translated label
  (core: "Writing — open question — see the writing box; model text in the box";
  fr: "question ouverte — voir l'encadré d'écriture ; texte modèle dans l'encadré").
- (b) Printed keys parsed from the PDF: **150/150 in both the fr and the core
  print PDFs.** The builder's 142/150 with missing=[1, 11, 28, 46, 64, 82, 100, 112]
  is a parse-method artefact, not missing content: all eight keys were verified
  present as genuine "N. key" patterns in the fr print text
  ("1. Sunday", "11. Friday", "28. D", "46. B", "64. A", "82. D", "100. verdict",
  "112. Monday"), and the same parse finds 150/150 in the core PDF too.
- (c) Key-in-text: 125/150 strict substring; the other 25 are legitimate
  transformations, not invented words — rewrite keys (16–19, 42–45, 60–62, 78–81,
  133, 136, 138–140), error-clinic corrected forms (108–111) and the Q150 label.
  Every content word of every one of the 25 appears in the edition text.

## 5. Builder's two self-proofread fixes — verified holding in the final build

- F1 `verbee`: 0 occurrences in the shipped SVGs, the print PDF text, `text.md`
  and all `content*.py`. "will + verbe" is present (P2 D note, P8 answer 133).
- F2 `le Ashes`: 0 occurrences in the shipped SVGs and PDF text. "les Ashes"
  appears in the P4 gloss (printed) and in the Q48 note (registry + `text.md`).
  Note: the Q48 note is not printed on P8 — the P4 multiple-choice block prints
  bare letters ("46. B · 47. A · 48. D …") in the core too, by design.

## 6. P8 keys — last baseline measured on the rendered card

Last answers-zone baseline in `svg/p8-test.svg`: **y = 2558.78** (builder claimed
2558.8). That is 1.22 units inside the 2560 guide; the footer rule is at y = 2596
(37.2 units clear), footer text at y = 2624. Visually confirmed on the P8 bottom
crop: the answers zone ends cleanly above the footer rule.

## 7. Visual check — all 8 cards viewed

`cards/p1-front.png` … `p8-test.png` viewed in full. No overflow, overlap, cut-off,
footer intrusion or stray fragments on any page. The P1 "Word of the Week" section
was zoomed 2× to check its last French line against the rule below it — clean.
The P2 section-B instruction splitting across columns ("Réécris avec will + verbe
(les promesses et" at the bottom of column 1, "les choses qui vont arriver)." at
the top of column 2) is identical in the core at the same SVG coordinates — a
shared layout trait, not a defect.

## 8. Checklist

- TO-FILL ×6, verbatim, boxed, unfilled: T1, T2 (P1), T3 (P3), T4, T5 (P4), T6 (P6)
  — all six present in the shipped SVGs.
- Ex. 71 key `accounts` unchanged (registry + `text.md:1185`).
- Readers' Corner (P7): VOL.7 promise of real letters from VOL.8, no letters
  arrived, promise kept open, editor's example letter + disclosure present in
  French framing, no invented reader letter, no name/city.
- No international politics (no wars / geopolitics / foreign affairs). Content is
  UK/Australia domestic sport, business, culture.
- No internal labels on reader-facing pages: no `2026-w51` / `w51` as visible text
  in the PDF text; the `W51`/`w51` hits in raw SVG files are chance substrings
  inside base64 image data, and the `cover` hits are the English word "covers"
  in article text. No week numbers or internal codes on any page.
- French explanation layer: read in full (all 1343 lines of `text.md`). No French
  grammar errors found in glosses/notes (articles, agreement, verb forms all
  correct, e.g. "un nul suffit à l'Australie pour garder les Ashes",
  "trois treble 20 = 180, la visite parfaite", "dis-le avec tes mots").
- Core-vs-fr `text.md` diff (203 removed / 205 added lines): all removed lines are
  explanation layer / furniture / answer notes only; all 205 added French lines
  read in full; target-language article text byte-identical to core except Q150.

## 9. Fact-checking (live sources, 2026-12-07)

Every date/weekday verified with `date -d` (Europe/London); all match, including
the P8 cloze week (Dec 7 Mon … Dec 13 Sun) and "Three finals, twelve days"
(Dec 7 → Dec 19 = 12 days). Live-checked and confirmed in detail: Man City verdict
(958 pages, guilty 114/115, published Sun Dec 6, £830m disguised sponsorship,
>£900m inflated revenues/costs, 2009–2018, Khaldoon sanctioned/knew, Soriano +
Pearce misled the commission, Mansour unaware, appeal lodged Oct 1, decision
expected 2027, no punishment yet); Ciara Mageean (died Nov 1, aged 34, European
1500m champion); Warren Buffett (died Tue Dec 1, aged 96, Abel successor from
Jan 1 2026, Howard Buffett chairman Sept 18); Woolworths breach (disclosed Fri
Dec 4, ~14M records, no cards/bank/passwords/ID, NZ unaffected, dark-web seller
claims 10.3M, sample published Dec 7 unverified); GTA VI (launched Thu Nov 19,
$3.79bn day-one, 32.5M pre-release units, 99 Metacritic, Alinea estimate ~53M
copies / $4.7bn first week); SPOTY shortlist (announced Mon Dec 7: Hunt, Kane,
Kerr, Littler, McIlroy, Weston; ceremony Sun Dec 13, Salford); I'm a Celebrity
(final Mon Dec 7, 9 p.m., final three Rooney/Burrows/Francis, Rooney 1/10
favourite, crown only, no cash prize); Strictly (hosts Willis/Widdicombe/Radebe,
judges Ballas/Revel Horwood/Mabuse/Du Beke, final Sat Dec 19 6:30 p.m., semi
Sat Dec 12); Bank of England (Nov 5: 3.75% → 4%, 8–1, first rise in over three
years; next decision Dec 17); Australia under-16 ban (law in force Dec 10 2025,
first anniversary Dec 10 2026; Meta Dec 6: 1,536,000 accounts removed = 1,059,000
Instagram + 477,000 Facebook, double the 750,000 at end June; eSafety July survey
81% of under-16s still using at least one platform, down from 86%; proposed max
fine A$99m); Alex Dunne (F2 champion Sun Dec 6, Abu Dhabi, Ireland's first;
rival Tsolov out on lap 1); Ireland women (beat Poland 2–0 Sat Dec 5, 3–0
aggregate, qualified for the 2027 World Cup in Brazil); Euro 2028 qualifying draw
(Sun Dec 6, Belfast; Group B: loser of Spain/France, Ireland, North Macedonia,
Armenia); World Darts Championship (starts Fri Dec 11, final Sun Jan 3 2027,
Great Hall first time, ~180,000 fans, £1m winner, £5m fund; Round 1 ends Sat
Dec 19, Round 2 starts Sun Dec 20 — confirmed against the PDC schedule);
Avengers: Doomsday (UK Wed Dec 16, US Dec 18; Downey Jr. as Doctor Doom; F4 +
X-Men share a film with the Avengers for the first time); Dune: Part Three
(Dec 18, previews Dec 15, adapts Dune Messiah, Villeneuve); Harry Potter HBO
series (premieres Christmas Day Dec 25, two episodes); Kylie Minogue (Christmas
No.1 2025); Christmas Number One 2026 (75th; counting week Fri Dec 18 → Thu
Dec 24, 11:59 p.m.; winner announced Christmas Day on BBC Radio 1, 1–3 p.m.,
first Christmas Day reveal since 2020); energy price cap (Ofgem Nov 25: +26%
from Jan 1 2027, £1,723 → £2,166, +£443, ~20m households; Government £100
payment to ~20m households in England from Jan 4; Citizens Advice: £100 covers
less than two weeks' winter energy use); Premier League after 14 games (Arsenal
31, Man City 27, Liverpool 25; Matchweek 16: Liverpool–Tottenham Sat Dec 19
17:30, Arsenal–Man Utd Sun Dec 20 16:30); school dates (England/Wales break
Fri Dec 18, back Mon Jan 4; Northern Ireland Dec 21–Jan 1 per the Department of
Education NI; Scotland back Tue Jan 5 or Wed Jan 6).

Two claims could not be independently confirmed from live sources and are noted
here as unverified, not as issues: "Fifty thousand fans are expected at Adelaide
Oval" (capacity ~53,500, plausible) and "Rooney is the bookmakers' biggest-ever
favourite" (1/10 best price confirmed; the "biggest-ever" superlative not
independently confirmed — puffery).

## 10. Observations (non-blocking, not counted as issues)

- **P8 section C, `text.md:977` / `content8.py:61`:** "On Monday, December 7, his
  class is reading about the verdict. … Then Tom opens the second story: 'On
  Thursday, the Ashes start.'" Read strictly on Dec 7, "Thursday" is Dec 10, but
  the third Test starts Thu Dec 17. Adjudicated as an observation, not an issue:
  "the second story" anchors the line to the P4 Ashes story, which dates the Test
  to Thursday, December 17, and no question tests the line. Optional clarification
  ("On Thursday, December 17, the Ashes start") would remove the ambiguity.
- P2 THE CALENDAR box and P6 THREE DECEMBER NUMBERS box use "·" as a separator
  between items — identical in the core; stylistic, not flagged.

**Verdict: NOT FINAL — 2 issues.**

1. **P3 lede — "three days apart" is arithmetically wrong.**
   Evidence: `2026-w51-en-fr.text.md:335` — "Two of the biggest films of the year
   open three days apart. Avengers: Doomsday opens in cinemas on Wednesday,
   December 16. … Dune: Part Three opens on Friday, December 18."; source
   `content34.py:17`. Avengers (UK Dec 16) to Dune (Dec 18) is **two** days apart,
   not three — confirmed against live listings (Avengers: Doomsday UK Dec 16,
   Dune: Part Three Dec 18). The headline "Two films, three days" and the golden
   sentence are fine as a Dec 16–18 span; only "three days apart" is wrong.
   Fix required: in core-en `content34.py:17`, change "open three days apart" to
   "open two days apart", then re-fan-out, rebuild, and re-proofread this edition.
   (The Q102 golden sentence "Two __, three days — and one very busy cinema."
   is unaffected.)
2. **P4 — the "one change" names the wrong outgoing player.**
   Evidence: `2026-w51-en-fr.text.md:451` — "England have made one change: Josh
   Tongue comes in, and Mark Wood is out with a knee injury."; source
   `content34.py:106`. The one change for the third Test was Josh Tongue in for
   **Gus Atkinson** (confirmed against the announced XI and multiple reports).
   Mark Wood was already out of the series before Adelaide: he bowled 11
   wicketless overs in the first Test at Perth, missed the second Test at the
   Gabba with the knee injury, was ruled out of the remainder of the Ashes, and
   was replaced in the squad by Matthew Fisher. As written, the sentence tells
   the reader Tongue replaced Wood.
   Fix required: in core-en `content34.py:106`, change "England have made one
   change: Josh Tongue comes in, and Mark Wood is out with a knee injury." to
   "England have made one change: Josh Tongue comes in for Gus Atkinson. Mark
   Wood is out of the rest of the series with a knee injury.", then re-fan-out,
   rebuild, and re-proofread this edition.
