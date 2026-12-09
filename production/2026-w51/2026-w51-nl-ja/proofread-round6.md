# Proofread round 6 — W51 nl-ja (independent, fresh)

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-nl-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-ja-r6-dec08/`
Date: 2026-12-09. Basis: build 10 (FIX6 build; R5 FINAL, 0 issues).
Method: fresh full independent round. SOP read in full first
(`hidden_files/w51/SOP-2026-w51.md`). FIX6-LOG.md read first, then every
claim re-verified from the files — nothing taken on trust. All mechanical
gates re-run from scratch with the repo tools
(`tools/venv/bin/python`, never /tmp). The full `text.md` (1,358 lines)
was read end to end and every answer key 1–150 checked against its stem
and the article; all 8 cards viewed at full resolution; Q47/Q48/Q62/Q124
additionally confirmed on 2× crops. No re-render was needed; the render
lock was not touched (held by fix-nl-it-q48 throughout; left alone).
Nothing was fixed, committed, pushed, or edited in index.json.

**Verdict: FINAL — 0 issues.**

## 1. FIX6 verification (the two fixes, from the files)

Article premise (text.md:469): `Feyenoord verloor verrassend met 1–0 bij
hekkensluiter Willem II.` — home-first score (Willem II 1, Feyenoord 0),
so key B is correct for both Q48 and Q124.

| Check | Result |
|---|---|
| `content34.py:161` (Q48) | key `"B"`, note `フェイエノールトはアウェーでヴィレムIIに1−0で敗北` ✓ |
| `content8.py:39` (Q124) | key `"B"`, same `1−0` note ✓ |
| Q48 stem (text.md:511, P4 card) | `Feyenoord verloor bij Willem II met... A. 0–1 · B. 1–0 · C. 1–1` — unchanged ✓ |
| Q124 stem (text.md:975, P8 card) | identical stem — unchanged ✓ |
| text.md:1153 (Q48) / :1305 (Q124) | `— B (…1−0で敗北)` ✓ |
| P8 SVG `p8-toets.svg` | `48. B — …1−0で敗北`, `124. B — …1−0で敗北`; `48. A —` / `124. A —` 0x; old note `0−1で敗北` 0x ✓ |
| Print PDF text layer | `48. B — …1−0で敗北` and `124. B — …1−0で敗北` present (2× total); `0−1で敗北` 0x ✓ |
| Web PDF text layer | same as print, byte-identical (see §3) ✓ |
| 2× crops `crop-p8-q47-q48-r6-2x.png`, `crop-p8-q124-r6-2x.png` | visually confirmed: 48. B and 124. B with `1−0`; neighbours intact (47 B, 49 B, 50 A; 125 B, 126 B) ✓ |
| Q47 stays B | `content34.py:159`, stem `PSV won bij AZ met... A. 1–0 · B. 1–2 · C. 2–1`, note `PSVはアウェーでAZに2−1で勝利`; article `PSV won … bij AZ: 1–2` (home-first) supports B; 2× crop confirms `47. B — PSVはアウェーでAZに2−1で勝利` ✓ |
| Q62 untouched | stem `Feyenoord won met 1–0 van Willem II. Waar of niet waar?` (text.md:551, P4 card); answer `Niet waar (不正解：フェイエノールトは0−1で負けた)` — subject-first frame matching its stem, not wrong; single baseline y=2055.92, Q63 directly below (2× crop `crop-p8-q62-r6-2x.png`) ✓ |
| Marquês | 0x in text.md, all 8 SVGs, both PDF text layers ✓ |
| Marques | exactly 1x in each: text.md:479, P4 SVG, both PDF text layers (`José Marques`, darts line) ✓ |
| Core-nl untouched | `core-nl/content34.py:126` still reads `Marquês`; core `*.py` mtimes 2026-12-07; freeze baseline 8/8 (see §2) ✓ |
| Digits/minus style | only the score digits flipped; wording and U+2212 minus kept in both notes ✓ |

## 2. SHAs / sizes verified (all match the expected post-FIX6 values exactly)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-nl-ja.text.md` | 57,024 | `faf2666bae46e18557ddc23479113d7552d3baa4634c837963ca559269f0a0a0` |
| `Lucerna-VOL8.pdf` (print) | 26,259,469 | `772fcc66a1d8be9d35c5ba4066016ea6979f4da714845b23d088105ca68a63be` |
| `Lucerna-VOL8.web.pdf` (web, slimmed) | 897,761 | `cd7deaf56420cb5038b81a78f87b4cfb58220abac5ab99f57163da59bbfce192` |
| `ABSTRACT.txt` | 540 | `23cecac2ed4592a5360ec0b43bffc2e6cf8215ffe40a8f852fdf4d74f276eadb` (unchanged) |

ABSTRACT.txt read in full: facts all match the edition (Buma 17 Dec,
advice mid-January, Top 2000 full list Monday 14 Dec, round 17 last
before the winter break, Serious Request from Arnhem, fatbike from 14,
Eerste Kamer Tuesday 15 Dec, 150 exercises A2–B2). Weekdays re-checked
with `date -d`: 2026-12-01 Tue, 12-04 Fri, 12-06 Sun, 12-07 Mon, 12-08
Tue, 12-11 Fri, 12-12 Sat, 12-13 Sun, 12-14 Mon, 12-15 Tue, 12-16 Wed,
12-17 Thu, 12-18 Fri, 12-19 Sat, 12-20 Sun, 12-24 Thu, 2027-01-03 Sun,
2027-01-04 Mon, 2027-02-28 Sun — every weekday claimed in the edition
matches.

## 3. Gates (all re-run from scratch in R6 scratch)

| Gate | Result |
|---|---|
| `run.py` in scratch build-copy | rc=0, TOTAL **150** (A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38); all 8 SVGs **byte-identical** to shipped (`run6.log`) |
| `freeze.py baseline` (core rebuild) | **8/8 SVGs byte-identical**, rc=0 (core p1 `27735b43…`, p8 `bf19aa8e…` — same as builds 6–10) |
| `freeze.py diff --strict-cjk` | rc=1 (EXPECTED, ja-reader pattern); added CJK **3,303** (unchanged); added Latin **65** (was 63 — the +2 is exactly the two changed P8 answer segments `48. B — ` / `124. B — `; P8 added Latin 34, was 32; all other pages unchanged). Log byte-identical to FIX6's build-10 log |
| `freeze_verify` (adjudication) | rc=0: added CJK 334 distinct, **0 outside the 265-pair map values**; added Latin 60 distinct / 65 total, **0 with no word in core words ∪ map** |
| `freeze_words` (Dutch multiset) | core 6,035 → edition 6,008 tokens; **17 changed words** (was 15) — the 2 new ones are exactly this fix (`A` 23→21, `B` 46→48). UNEXPLAINED 2 = `Marqu`/`Marques` — the FIX5 spelling correction itself, not a defect |
| `p8.py extract` | noted set **150/150** |
| `p8.py compare` vs core | **CLEAN** (missing=[] extra_count=0 keydiff=**[48, 124, 137, 138]** — the two deliberate keys plus the two inherited translation keys) |
| Three-way key check | (a) registry vs core printed keys **145/150**, diffs Q48/Q124 (deliberate), Q137/Q138 (translation answers), Q150 (writing key); (b) registry vs edition printed keys **149/150**, only Q150 (registry `（自由課題、モデル文は下記）` vs printed `✓` — by design, same as pt-ja/en-ja). The p8 compare CLEAN result is the authoritative gate and it is CLEAN |
| Key-in-article | parsed registry keys 150; **0 unexplained** (Q59 `scoorde` conjugation and Q46 `2000−19=1981` arithmetic explained in-log) |
| `occlusion_audit.py` | selftest OK (all 6 planted classes fired); real run **0 flags, 0 NEW vs core** |
| `boxtitle_check.py` | 25 titles, 349 body lines, **0 DEFECT, 1 OBSERVE** (P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px — inherited from core, unchanged; log byte-identical to FIX6) |
| `spill_sweep.py` | 26 boxes, 96 candidates, **1 SPILL, 95 OBSERVE** — the inherited P2 SPILL only (`'lijnnummers IC, ICD en S.'` BELOW +7.77 px; log byte-identical to FIX6). Tool rc=1 is the SPILL-present exit, as in builds 5–10 |
| `style_check.py` (print PDF + svg/) | rc=0; 8 pages; P8 min font **10.12 pt** (floor 9.75); badges 144 total, 0 mismatches, Latin-only; paper #fbfaf6 present; VOL.4/5 counts 0. Log byte-identical to FIX6 |
| `pdf_edge_scan.py` | rc=0; **8 pages, 0 TOUCH, 0 NEAR** (log byte-identical to FIX6) |
| `pdftotext` print vs web | **55,810 B each, byte-identical** (md5 `118aae204537e2b2619d3ba0ec938da1` both); `--layout` mode also byte-identical (119,371 B each). My fresh print text is byte-identical to FIX6's `print10.txt` |
| P8 footer clearance (print PDF) | last answer span `38. stembus — stembus =` yMax 1916.37 pt, footer top 1953.21 pt — **36.8 pt clear** |
| D2 re-test | **0** occurrences of `Lucernaオランダ語` / `minimumleeftijd最低年齢` / `CULTUUR文化`; boundary strings present with the space (`de minimumleeftijd 最低年齢`, `137. ブマは12月17日の期限に間に合わない。`, `wij + zullen: zullen horen`, `José Marques`); fixed notes present 2×, old note 0× |
| Web PDF slim | **8/8 images DCTDecode, 0 FlateDecode** (each XObject's `/Filter` read directly with PyMuPDF); preslim vs slimmed text byte-identical (md5 `118aae20…` both); numeric render diff at 100 dpi, worst page **0.000284 ≤ 0.0005 PASS** (P1 0.000210, P2 0.000072, P3 0.000111, P4 0.000092, P5 0.000097, P6 0.000134, P7 0.000284, P8 0.000059) |
| Export guard (FIX6 note a) | `export_text_fanout10.py:10,162` asserts keydiff == `[48, 124, 137, 138, 150]`; the exported text.md was verified correct from the files directly (all 150 keys checked, §4) |
| Model essay | **98 words** counted (matches the `(98 語)` claim) |

## 4. Full read of text.md (fresh, end to end)

Every exercise stem and every answer key 1–150 was checked against its
article/section. Spot results (all verified, none wrong):

- P1: Buma deadline 17 Dec / advice ~15 Jan / cabinet D66-VVD-CDA /
  Eerste Kamer 15 Dec; Q1–Q10 keys all match (Q3 `meerderheid`, Q5 `23`,
  Q7 B, Q8 B, Q9 A, Q10 B). Top 10 Monday 7 Dec 17:00 consistent P1↔P3.
- P2: Q11–Q28 all match (Q21 `45`, Q22 `9,5`, Q23 `35`, Q24 `3`;
  vocab match Q25 b / Q26 a / Q27 d / Q28 c against the listed
  definitions in order).
- P3: Q29–Q46 all match (perfectum Q39 `heeft geschreven`, Q40 `heeft
  gewerkt`, Q41 `heeft gestaan`, Q42 `hebben meegezongen`; Q43 `28`,
  Q44 `19`, Q45 `34`, Q46 `2000−19=1981`). Dickens facts: *A Christmas
  Carol* 19 Dec 1843, written in six weeks — correct.
- P4: Q47 B (see §1), Q48 B (see §1), Q49 B (Ajax 4–0), Q50 A (16 Dec),
  Q51 B (3 Jan), Q52–Q56 word fills, Q57 `won`, Q58 `maakte`, Q59
  `scoorde`, Q60 `reed`, Q61 Waar (PSV 35), Q62 Niet waar (see §1),
  Q63 Waar, Q64 Waar. Standings arithmetic: 35−26 = 9 points across the
  six clubs, as stated. Round 16 (12–13 Dec) / round 17 (18–20 Dec) /
  beker (16–17 Dec) / darts (11 Dec–3 Jan) dates and weekdays all check.
- P5: Q65–Q82 all match (Q67 B Lil Kleine, Q68 B 20 Dec, Q69 A 4 Jan
  2027, Q80 Waar, Q81 Niet waar — «I Just Might» is the most-streamed
  song, «Moët Dat Nou» only the most-streamed Dutch song; Q82 Waar).
- P6: chart 41+29+18+12 = 100 (Q83 `41`, Q84 `29`, Q85 `70`, Q86 `12`,
  Q87 `100`); Q88–Q100 all match (Q91 B 2 Dec, Q92 A 15 Dec, Q97–Q100
  sentence order correct). `76 tegen 74` = 150 Tweede Kamer votes.
- P7: Q101–Q112 all match (Q105 `zullen`, Q106/Q107 `zal` singular,
  Q108 C, Q109 `geldt`, Q110 `weet`, Q111 `kies je` inversion, Q112 B).
  The 8 «ZINNEN VAN DE WEEK» quotes are verbatim from this issue's
  articles (P1, P2, P3, P4, P5, P6 — checked word for word, including
  the em dashes). Oxford word of the year `slopaganda`, announced
  Tuesday 1 Dec — weekday correct.
- P8: Q113–Q120 (A-section) all match options (113 B, 114 A, 115 A,
  116 A, 117 B, 118 B, 119 A, 120 A); Q121–Q128 (B-section) all match
  (121 B, 122 B, 123 B, 124 B — the fix, 125 B, 126 B, 127 B, 128 B);
  Q129 B / Q130 B / Q131 C / Q132 B (Lisa section; Dec 20 is the 4th
  Sunday of Advent, as stated); Q133–Q136 sentence building; Q137–Q140
  translations (Q139 `De kerstvakantie begint op zaterdag 19 december.`,
  Q140 the exact P6 article sentence); Q141 c / Q142 a / Q143 d / Q144 b
  (vocab match, definitions in listed order); Q145 B / Q146 A / Q147 B /
  Q148 B / Q149 B (dialogue); Q150 free writing with the 98-word model
  essay below it.
- Numbering: 1–150 continuous, no gaps or duplicates (registry parse
  150; p8 extract 150/150).

No Dutch spelling, agreement, conjugation, or punctuation error found;
no Japanese explanation contradicts its Dutch source; no truncated
sentence; no fact/date/weekday error; no answer-key error.

## 5. Kinsoku sweep (own run, corrected set — `kinsokur6.py`, copy of R4's corrected-set script)

- Total visual lines **1,683**; raw flags **21**; real violations **0**.
  Log byte-identical to FIX6's build-10 sweep: the 21 raw flags are
  exactly the adjudicated dash-starts (Dutch article continuations,
  P8 `— PAGINA N —` furniture, Q145–149 dash-prefixed stems) — same
  pages, same lines, same text. No new flag of any kind. The fix
  touches no Japanese text beyond the two digits in the two notes, and
  the notes start with normal characters.

## 6. Inherited items — confirmed present as described, not defects

1. **P2 SPILL** — adjudication CONFIRMED, not overturned. Viewed on
   the P2 card: the line `lijnnummers IC, ICD en S.` sits below the
   WIST JE DAT? box bottom on plain white paper, with a clear gap to
   the next box (`EN JIJ?`). It overlaps NO content. Identical spill
   in core-nl (occlusion run: 0 NEW vs core).
2. **freeze `--strict-cjk` rc=1 — EXPECTED, accepted.** See §3
   adjudication (0 outside map, 0 unexplained Latin).
3. **p8 keydiff=[48, 124, 137, 138] — EXPECTED, accepted.** 48/124
   deliberate (this fix); 137/138 reader-language translation keys.
4. **P4 boxtitle OBSERVE +40.5 px** — viewed on the P4 card: the title
   `SPEELRONDE 16: NOG ONBEKEND` runs past the box edge into blank
   margin, no overlap; inherited from core.
5. **P8 short tails** Q134 `所` / Q136 `的語` / Q98 `＋目的語` / Q140
   `の動詞` — all start with normal kanji/kana; the corrected-set
   sweep flags none of them.
6. **5 TO-FILL items** present verbatim as previews deferred to VOL.9
   (Top 2000 top 10, Senate tax vote result, round-16 results, reader
   mail + best P8 essay; text.md:245, 355, 497/499, 893/895/897, 939).
7. **Q150 registry-vs-print by design** (registry `（自由課題、モデル文は下記）` vs printed `✓`).
8. **21 dash-start lines** (Dutch layer, not kinsoku violations).
9. **Q62 note frame** (`0−1で負けた`) vs Q48 note frame (`1−0で敗北`):
   both describe the same result correctly — Q62's stem is
   Feyenoord-first (`Feyenoord won met 1–0 van Willem II`), Q48's
   options are home-first. Not an inconsistency, not a defect.

## 7. 8-card visual check

P1–P8 all viewed at full resolution. Clean: no overflow, overlap,
truncation, orphaned 。, wrong image, or footer intrusion anywhere.
P1 Binnenhof photo + caption intact; P2 Westertoren photo intact, P2
spill into whitespace (adjudicated); P3 boat photo intact; P4 1912
Oranje team photo intact, darts line reads `José Marques`, Q48 stem
unchanged (`A. 0–1 · B. 1–0 · C. 1–1`), Q62 stem untouched, boxtitle
overhang into blank margin (adjudicated); P5 island-bay photo intact;
P6 cyclists photo + chart bars (41/29/18/12) intact; P7 bookshop photo
intact, quotes section clean; P8 fountain-pen photo intact, answers
end ~37 pt above the footer. Web PDF P1 + P4 renders (100 dpi, in the
slim render-diff set) show all photos intact. P8 answers 48.B / 124.B
with `1−0`, 47.B, 62 unchanged — confirmed on 2× crops (§1).

## 8. Notes for the record (no action needed)

- The FIX6 render-driver grep bug (`grep -q "swapped 8"` vs the tool's
  `swapped: 8`) is in the FIX6 scratch script only; the shipped web PDF
  was verified here independently to be the slimmed one (8/8 DCTDecode,
  text byte-identical to print, render diff PASS). The driver script
  still carries the bad grep — fix it before reusing it (FIX6's own
  note, repeated here, not a defect in this edition).
- No disk-quota failure occurred at any point in this round.
