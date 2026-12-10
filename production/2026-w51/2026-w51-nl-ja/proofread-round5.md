**Verdict: FINAL — 0 issues.**

# Proofread round 5 — W51 nl-ja (independent, fresh)

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-nl-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-ja-r5-dec09/`
Date: 2026-12-10. Basis: FIX7 build (SC→JP font correction on top of build 10; R6 FINAL, 0 issues).
Method: fresh full independent round. SOP §8 read in full first
(`hidden_files/w51/SOP-2026-w51.md`), then FIX7-LOG.md and
proofread-round6.md read — every claim re-verified from the files,
nothing taken on trust. All mechanical gates re-run from scratch with
the repo tools (`tools/venv/bin/python`). The full `text.md` (1,357
lines) was read end to end and every answer key 1–150 checked against
its stem and the article; all 8 cards viewed at full resolution;
Q47/Q48/Q124 additionally confirmed on 2× crops. No re-render was
needed; the render lock was not touched. Nothing was fixed, committed,
pushed, or edited in index.json.

## 1. FIX7 verification (the font correction, from the files)

| Check | Result |
|---|---|
| `2026-w51-nl-ja.text.md` SHA | `faf2666b…f0a0a0`, 57,024 B — **unchanged from pre-fix** ✓ |
| `Lucerna-VOL8.pdf` (print) SHA | `330ee2fe…0609`, 25,865,090 B — matches brief ✓ |
| `Lucerna-VOL8.web.pdf` SHA | `3176fd29…94c6`, 878,804 B — matches brief ✓ |
| `ABSTRACT.txt` SHA | `23cecac2…eadb`, 540 B — **unchanged from pre-fix** ✓ |
| Print `pdffonts` | **23 CJKjp, 0 CJKsc** (44 fonts total) ✓ |
| Web `pdffonts` | **23 CJKJP, 0 CJKSC** (44 fonts total) ✓ |
| SVG font families | 377 `Noto Sans CJK JP` + 334 `Noto Serif CJK JP`, **0 SC** ✓ |
| `svglib.py` | `_jp_index` (TTC index 0), families `Noto Serif/Sans CJK JP`; D2 trailing-space fix untouched ✓ |
| Text layer md5 | print = web = `118aae204537e2b2619d3ba0ec938da1` — **identical to build 10**, i.e. the font fix changed no text ✓ |
| Web PDF images | 8/8 JPEG (`pdfimages -list`), 0 Flate ✓ |

**Glyph spot-check (my own, same-rasterizer method).** Card cells
compared against CairoSVG reference renders of the same string in
`Noto CJK JP` vs `Noto CJK SC` (identical rasterizer to the cards, so
a match is exact, not approximate):

| Char | Card cell | card-vs-JP | card-vs-SC | Verdict |
|---|---|---|---|---|
| 語 (P1 edition line, Serif Bold 36) | x 658–694, y 292–340 | **0.00000 (pixel-identical)** | 0.04459 | **JP** |
| 補 (P2 `空所補充`, Sans 19.5) | x 719–740, y 2163–2192 | **0.00000 (pixel-identical)** | 0.04799 | **JP** |
| 本 (P1 footer, Sans 17) | x 471–489, y 2605–2633 | **0.00000 (pixel-identical)** | 0.01554 | **JP** |

(All three favour JP decisively; the earlier PIL/FreeType comparison
was noisy at small sizes and is superseded by this same-rasterizer
result. Note: the 語 cell must account for `letter-spacing="8"` —
the glyph is the 5th character, x 658–694, not 614–650.)

**Answer-set consistency vs pre-fix.** `p8.py extract`: noted set
**150/150**. `p8.py compare` vs core: **CLEAN** (missing=[] extra=0,
keydiff=**[48, 124, 137, 138]** — identical to the pre-fix R6 record).
Printed-P8-keys vs `text.md` answers, cross-checked
programmatically: **149/150** identical; the single difference is
Q150 by design (printed `✓` vs registry free-writing note, same as
pt-ja/en-ja). Q48/Q124 print as `48. B — …1−0で敗北` /
`124. B — …1−0で敗北`, confirmed on 2× crops
(`crop-p8-q47-q48-q124-r5-2x.png`); neighbours intact (47 B 2−1,
49 B 4−0, 125 B, 126 B). `0−1で敗北` 0× in both PDF text layers.
D2 re-test: `Lucernaオランダ語` / `minimumleeftijd最低年齢` /
`CULTUUR文化` / `Marquês` all 0×; boundary strings present
(`de minimumleeftijd 最低年齢`, `137. ブマは…`, `wij + zullen:
zullen horen`, `José Marques` 1×).

## 2. Gates (all re-run from scratch in R5 scratch)

| Gate | Result |
|---|---|
| `freeze.py baseline` (core rebuild) | **8/8 SVGs byte-identical**, rc=0; core p8 `bf19aa8e…` same as builds 6–10; shipped core SVGs unchanged by the run ✓ |
| `freeze.py diff` | added CJK **3,303**, added Latin **65** — **identical to build 10** (per page: p1 209/2, p2 308/5, p3 167/2, p4 187/3, p5 261/5, p6 253/1, p7 399/13, p8 1519/34). `--strict-cjk` rc=1 is the expected ja-reader pattern, not a failure ✓ |
| `p8.py compare` vs core | **CLEAN**, 150/150, keydiff [48, 124, 137, 138] ✓ |
| `occlusion_audit.py` | selftest OK (all 6 planted classes fired, clean controls silent); real run **0 flags** ✓ |
| `boxtitle_check.py` | 25 titles, 349 body lines, **0 DEFECT, 1 OBSERVE** (P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px — inherited from core, unchanged) ✓ |
| `spill_sweep.py` | 26 boxes, 96 candidates, **1 SPILL, 95 OBSERVE** — the inherited P2 SPILL only (`'lijnnummers IC, ICD en S.'` BELOW +7.77 px; visually confirmed spilling into blank whitespace, overlapping nothing). Tool rc=1 is the SPILL-present exit, as in builds 5–10 ✓ |
| `style_check.py` (print PDF + svg/) | rc=0; 8 pages; badges 144 total, 0 mismatches, Latin-only; P8 min font 10.12 pt (floor 9.75); paper #fbfaf6 present; VOL.4/5 counts 0 ✓ |
| `pdf_edge_scan.py` | rc=0; **8 pages, 0 TOUCH, 0 NEAR** ✓ |
| `pdftotext` print vs web | **byte-identical** in default mode (55,810 B each) AND `--layout` mode (119,371 B each) ✓ |

## 3. Freeze-diff adjudication (spot-check of added/removed strings)

- Removed Latin on all pages is only the core masthead
  `LUCERNA DUTCH WEEKLY` (replaced by the Japanese masthead) plus
  re-segmentations of the same Dutch strings (trailing-space splits,
  e.g. `het kerstreces ` → `kerstreces ` + `· het`).
- P4: `tegen José Marquês (vrijdag 18` → `tegen José Marques
  (vrijdag 18` — the FIX5 spelling correction, already adjudicated.
- P8: `48. A — ` → `48. B — ` and `124. A — ` → `124. B — ` — the
  FIX6 key fix; all other P8 changes are re-segmentations of the same
  answer notes (`89. B — ` → `89. B — 3`, `146. A — ` → `146. A — 3`,
  etc.) plus the Japanese note text.
- Added CJK (3,303) is entirely the Japanese explanation layer
  (furniture, glosses, answer notes, P8 translations); added Latin
  (65) is Dutch words re-segmented inside Japanese notes plus P8
  answer-note fragments — no new Dutch body text.
- **No Dutch article sentence was removed, added, or altered.**
  A Dutch word-multiset check of P1–P7 (core text.md vs edition
  text.md) agrees: the only content-word difference is `marquês`
  (core) vs `marques` (edition).

## 4. Full read of text.md (fresh, end to end)

Every exercise stem and every answer key 1–150 was checked against
its article/section. Results (all verified, none wrong):

- P1: Buma deadline 17 Dec / advice ~15 Jan / cabinet D66-VVD-CDA /
  Eerste Kamer 15 Dec; Q1–Q10 all match (Q3 `meerderheid`, Q5 `23`,
  Q7 B, Q8 B, Q9 A, Q10 B). Top 10 Monday 7 Dec 17:00 consistent
  P1↔P3. Agenda weekdays MA 14 / DI 15 / WO 16 / DO 17 / VR 18
  correct. TOC pages and levels all correct (P2 A2, P3 A2→B1, P4 B1,
  P5 B1, P6 B2, P7 A2→B2, P8 alle).
- P2: Q11–Q28 all match (Q21 `45`, Q22 `9,5`, Q23 `35`, Q24 `3`;
  vocab match Q25 b / Q26 a / Q27 d / Q28 c against the listed
  definitions in order).
- P3: Q29–Q46 all match (perfectum Q39 `heeft geschreven`, Q40
  `heeft gewerkt`, Q41 `heeft gestaan`, Q42 `hebben meegezongen`;
  Q43 `28`, Q44 `19`, Q45 `34`, Q46 `2000−19=1981`). Dickens facts:
  *A Christmas Carol* 19 Dec 1843, written in six weeks — correct.
- P4: Q47 B, Q48 B (see §1), Q49 B (Ajax 4–0), Q50 A (16 Dec),
  Q51 B (3 Jan), Q52–Q56 word fills, Q57 `won`, Q58 `maakte`, Q59
  `scoorde`, Q60 `reed`, Q61 Waar (PSV 35), Q62 Niet waar (see §7
  item 9), Q63 Waar, Q64 Waar. Standings arithmetic: 35−26 = 9
  points across the six clubs, as stated. Round 16 (12–13 Dec) /
  round 17 (18–20 Dec) / beker (16–17 Dec) / darts (11 Dec–3 Jan)
  dates and weekdays all check.
- P5: Q65–Q82 all match (Q67 B Lil Kleine, Q68 B 20 Dec, Q69 A 4 Jan
  2027, Q80 Waar, Q81 Niet waar — «I Just Might» is the
  most-streamed song, «Moët Dat Nou» only the most-streamed Dutch
  song; Q82 Waar).
- P6: chart 41+29+18+12 = 100 (Q83 `41`, Q84 `29`, Q85 `70`, Q86
  `12`, Q87 `100`); Q88–Q100 all match (Q91 B 2 Dec, Q92 A 15 Dec,
  Q97–Q100 sentence order correct). `76 tegen 74` = 150 Tweede
  Kamer votes.
- P7: Q101–Q112 all match (Q105 `zullen`, Q106/Q107 `zal` singular,
  Q108 C, Q109 `geldt`, Q110 `weet`, Q111 `kies je` inversion,
  Q112 B). The 8 «ZINNEN VAN DE WEEK» quotes are verbatim from this
  issue's articles (P1, P2, P3, P4, P5, P6 — checked word for word,
  including the em dashes). Oxford word of the year `slopaganda`,
  announced Tuesday 1 Dec — weekday correct. `na 21 jaar` (P7 A2
  section) is consistent with P3's `na ruim twintig jaar`.
- P8: Q113–Q120 (A-section) all match (113 B, 114 A, 115 A, 116 A,
  117 B, 118 B, 119 A, 120 A); Q121–Q128 (B-section) all match
  (121 B, 122 B, 123 B, 124 B — the fix, 125 B, 126 B, 127 B,
  128 B); Q129 B / Q130 B / Q131 C / Q132 B (Lisa section; Dec 20
  is the 4th Sunday of Advent, as stated); Q133–Q136 sentence
  building; Q137–Q140 translations (Q139 `De kerstvakantie begint
  op zaterdag 19 december.`, Q140 the exact P6 article sentence
  with `het Belastingplan` for 税制案); Q141 c / Q142 a / Q143 d /
  Q144 b (vocab match, definitions in listed order); Q145 B /
  Q146 A / Q147 B / Q148 B / Q149 B (dialogue); Q150 free writing
  with the 98-word model essay below it.
- Numbering: 1–150 continuous, no gaps or duplicates (registry
  parse 150; p8 extract 150/150).

No Dutch spelling, agreement, conjugation, or punctuation error
found; no Japanese explanation contradicts its Dutch source; every
glossed Dutch word (26 spot-checked: minderheidskabinet …
pepernoten-pensioen) genuinely occurs in the text; no truncated
sentence; no fact/date/weekday error; no answer-key error.

**Weekdays re-checked with `date -d`** (Europe/Amsterdam): 2026-11-20
Fri, 11-23 Mon, 11-30 Mon, 12-01 Tue, 12-02 Wed, 12-04 Fri, 12-06
Sun, 12-07 Mon, 12-08 Tue, 12-11 Fri, 12-12 Sat, 12-13 Sun, 12-14
Mon, 12-15 Tue, 12-16 Wed, 12-17 Thu, 12-18 Fri, 12-19 Sat, 12-20
Sun, 12-24 Thu, 2027-01-03 Sun, 2027-01-04 Mon, 2027-02-28 Sun,
2026-11-01 Sun, 11-12 Thu, 11-17 Tue — every weekday claimed in
the edition matches.

**Model essay: 98 words counted** (matches the `(98 語)` claim;
label present in the P8 print text layer).

**ABSTRACT.txt read in full:** facts all match the edition (Buma
17 Dec, advice mid-January, Top 2000 full list Monday 14 Dec,
round 17 last before the winter break, Serious Request from
Arnhem, fatbike from 14, Eerste Kamer Tuesday 15 Dec, 150
exercises A2–B2).

## 5. Kinsoku sweep (own run, corrected set — copy of FIX7's `kinsoku_nlja.py`, sys.path repointed to the edition dir)

- Total visual lines **1,760**; raw flags **21**; real violations **0**.
  The 21 raw flags are exactly the adjudicated dash-starts: 8 Dutch
  article continuations (P2 ×3, P3 ×1, P4 ×3, P6 ×1), 5 P8 Q145–149
  dash-prefixed stems, 8 P8 `— PAGINA N —` furniture lines — same
  pages, same lines, same text as build 10. All 21 start with `—`
  (19×) or `–` (2×, P4 fixture lines); no Japanese line starts with
  a forbidden character. No new flag of any kind.

## 6. Simplified scan (own run — OpenCC s2t-changing AND not-encodable-in-euc_jp set)

- Rendered text (8 SVGs + `.text.md` + ABSTRACT.txt): **0 distinct
  Simplified-only chars, 0 occurrences.**
- Build sources: 1 hit — `帯` U+5E26 in `svglib.py`'s comment
  (`不用思源宋体自带的拉丁字形排西文`), a code comment, never
  rendered, pre-existing template text. Not a defect.

## 7. Inherited items — confirmed present as described, not defects

1. **P2 SPILL** — adjudication CONFIRMED, not overturned. Viewed on
   the P2 card: the line `lijnnummers IC, ICD en S.` sits below the
   WIST JE DAT? box bottom on plain white paper, with a clear gap to
   the next box (`EN JIJ?`). It overlaps NO content. Identical spill
   in core-nl (occlusion run: 0 NEW vs core).
2. **freeze `--strict-cjk` rc=1 — EXPECTED, accepted.** See §2/§3
   (ja-reader pattern; added CJK is the explanation layer).
3. **p8 keydiff=[48, 124, 137, 138] — EXPECTED, accepted.** 48/124
   deliberate (FIX6); 137/138 reader-language translation keys.
4. **P4 boxtitle OBSERVE +40.5 px** — viewed on the P4 card: the
   title `SPEELRONDE 16: NOG ONBEKEND` runs past the box edge into
   blank margin, no overlap; inherited from core.
5. **P8 short tails** Q134 `所` / Q136 `的語` / Q98 `＋目的語` / Q140
   `の動詞` — all start with normal kanji/kana; the corrected-set
   sweep flags none of them.
6. **5 TO-FILL items** present verbatim as previews deferred to VOL.9
   (Top 2000 top 10, Senate tax vote result, round-16 results,
   reader mail + best P8 essay; text.md:245, 355, 497/499, 893/895/897,
   939).
7. **Q150 registry-vs-print by design** (registry
   `（自由課題、モデル文は下記）` vs printed `✓`).
8. **21 dash-start lines** (Dutch layer, not kinsoku violations).
9. **Q62 note frame** (`0−1で負けた`) vs Q48 note frame (`1−0で敗北`):
   both describe the same result correctly — Q62's stem is
   Feyenoord-first (`Feyenoord won met 1–0 van Willem II`), Q48's
   options are home-first. Not an inconsistency, not a defect.

## 8. 8-card visual check

P1–P8 all viewed at full resolution. Clean: no overflow, overlap,
truncation, orphaned 。, wrong image, tofu, or footer intrusion
anywhere. P1 Binnenhof photo + caption intact; P2 Westertoren photo
intact, P2 spill into whitespace (adjudicated); P3 boat photo intact;
P4 1912 Oranje team photo intact, darts line reads `José Marques`,
Q48 stem unchanged (`A. 0–1 · B. 1–0 · C. 1–1`), boxtitle overhang
into blank margin (adjudicated); P5 island-bay photo intact; P6
cyclists photo + chart bars (41/29/18/12) intact; P7 bookshop photo
intact, quotes section clean; P8 fountain-pen photo intact, answers
end well above the footer, 48.B / 124.B with `1−0` confirmed on 2×
crops (§1). No Dutch or Japanese line is struck through by any rule.

## 9. Observation (not an issue, no action required)

- Q22 answer note glosses the 9.5% loonakkoord as 「地域交通の賃金」
  (regional-transport wages). The article's sentence (`Er is een
  voorlopig loonakkoord: 9,5 procent erbij in twee jaar`) sits in the
  NS-cleaners paragraph immediately after the sentence about the
  regional ov-strikes being called off, so its antecedent is
  genuinely ambiguous as written. The answer value (9,5) is correct
  either way and no Dutch fact is mistated; the note is a one-line
  gloss, not a tested fact. Recorded for the coordinator's awareness
  only — not counted as an issue, does not block FINAL.

## 10. Notes for the record (no action needed)

- The FIX7 `kinsoku_nlja.py` hardcodes its `sys.path` to the FIX7
  scratch build dir; this round ran a copy with the path repointed
  to the edition dir (same script, same result: 1,760 lines, 21
  flags, 0 real).
- No disk-quota failure occurred at any point in this round.
