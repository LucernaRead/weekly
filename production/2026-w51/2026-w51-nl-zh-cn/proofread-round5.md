# Proofread Round 5 — 2026-w51-nl-zh-cn (independent, post-FIX4)

Edition: Dutch target, Simplified Chinese reader (VOL.8).
Round: 5th proofread, first round after FIX4 (P7 grammar paragraph restored
to text.md after the slash-guard drop).
Proofreader: independent round-5 agent, 2026-12-09 ~07:10–08:00 UTC.
Method: FRESH and INDEPENDENT — every gate re-run from scratch on the
shipped files; FIX4-LOG.md, FIX3-LOG.md and proofread-round4.md read first
but nothing in them taken on trust. All supplementary check scripts
(verify_fix4, threeway, registry compare, eaten-space, P8 baseline, freeze
dump) were written fresh for this round in the scratch dir; the repo tools
in `tools/` (run with `tools/venv/bin/python`) were used for every mechanical
gate, no hand-rolled equivalents.
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-zh-cn-r5-dec08/`
(all gate logs, dumps, and the FIX4 verification log there).
No fixes made, nothing committed, pushed, or edited in the edition dir
except this report. No re-render was needed; the render lock was not
touched at all. A `__pycache__` created in the edition dir by gate-tool
imports was removed; the four SHAs below were re-verified after removal.
No disk-quota errors (45 GB free throughout).

**Verdict: FINAL — 0 issues.**

## 0. Files verified (SHA-256, lowercase)

All four match the expected post-FIX4 values exactly (re-verified after
the `__pycache__` cleanup):

| File | Size | SHA-256 |
|---|---|---|
| Text `2026-w51-nl-zh-cn.text.md` | 42,802 B | `72496cd92773ef3e480ca1b3c4403d5b544f6316bb1ae9a3d8ad414590fd4e9d` |
| Print `Lucerna-VOL8-nl-zh-cn.pdf` | 21,735,652 B | `215226737aba6182c259d6d9dbd426dd1417af463091c3ccdfe145eac44cc11c` |
| Web `Lucerna-VOL8-nl-zh-cn.web.pdf` | 807,276 B | `9eb7be91dbcfeecac64baea40f8bdb5eba50fd95260ecc35abd7782655ce9b3e` |
| `ABSTRACT.txt` | 381 B | `077f5d73fb40fdb546e64b1ca75e2910e68c3538f61aac337213e28a5243371c` |

Both PDFs are 8 pages, 1462.5×2025 pt.

## 1. FIX4 verification (verified from the files, not from FIX4-LOG.md)

- **Paragraph present, byte-identical to source:** text.md line 763 is
  exactly `Let op: zullen verandert met het onderwerp. Ik zal, jij zult,
  hij/zij zal, wij zullen, jullie zullen, zij zullen. En in spreektaal zeg
  je vaak gaan + infinitief: «Morgen ga ik naar de kerstmarkt.»`,
  byte-identical to the `b.para(...)` literal in `content7.py:35`
  (asserted programmatically, not by eye). Line 764 is the blank
  separator; line 761 is the B1 intro paragraph and line 765 the bridge
  line, i.e. exactly its source order. `hij/zij zal` count in text.md:
  1 (was 0). `hij/zij zal` count in the print and web PDF text layers:
  1 each.
- **Diff vs FIX3 is exactly that one paragraph:** removing lines 763–764
  from the installed text.md reproduces a file of 42,602 B with SHA
  `7cd633be0efc0b13b82f14a7210476990ad9738d75b2188f984821635a80048b` —
  exactly the FIX3 text.md. Size delta +200 B = the paragraph line +
  its blank separator line, nothing else, no reflow.
- **Answers tail byte-identical to FIX3:** the tail from
  `\n\n## Answers\n\n` to EOF is byte-identical between the installed
  file and the reconstructed FIX3 file: 2188 chars. Item 150 in the
  installed file (line 1023, shifted +2): `150. ✓ 范文见本版 H 区（98 词）`
  ✓. H model text counted independently: 98 whitespace-separated tokens
  (the "(98 词)" label is correct).
- **Paragraph matches the printed P7 SVG:** the full paragraph is present
  in `svg/p7-taal.svg` across its wrapped text runs
  ("Let op: zullen verandert met het" / "onderwerp. Ik zal, jij zult,
  hij/zij zal, wij" / … / "«Morgen ga ik naar de kerstmarkt.»"), and it
  renders on the P7 card in the B1 column between the intro and the
  bridge line (§4).
- **Print/web PDFs and ABSTRACT unchanged:** SHAs above equal the FIX3
  values (print `21522673…cc11c`, web `9eb7be91…b3e`,
  ABSTRACT `077f5d73…71c`).
- **Web PDF is slimmed:** `pdfimages -list` on the web PDF shows 8
  images, all `jpeg` (DCTDecode). Print PDF images are unslimmed
  (`image`/Flate), as intended.

## 2. FIX3 re-verification (verified from the files, not from FIX3-LOG.md)

- **Article (text.md:435):** "Feyenoord verloor verrassend met 1–0 bij
  hekkensluiter Willem II" — home-first notation, i.e. Willem II 1,
  Feyenoord 0, Feyenoord lost. Supports key **B**.
- **Q48 stem (text.md:473, P4):** "Feyenoord verloor bij Willem II met...
  A. 0–1 · B. 1–0 · C. 1–1" — options unchanged; answer matching the
  article is B. `content34.py:161` keys `"B"` with note
  "费耶诺德客场 1–0 负于威廉二世" ✓. `registry.json` Q48: key `B`,
  same note ✓. P8 answers (text.md:1015): "48. B" ✓; stale "48. A" 0×
  in text.md, in both PDFs' text layers, and in the P8 SVG ✓.
- **Q124 stem (text.md:915, P8):** same stem, options unchanged.
  `content8.py:39` keys `"B"` with the same corrected note ✓.
  `registry.json` Q124: key `B`, same note ✓. P8 answers (text.md:1023):
  "124. B" ✓; stale "124. A" 0× everywhere ✓.
- **Print PDF text layer:** "48. B — 费耶诺德客场 1–0 负于威廉二世" 1×,
  "124. B — …" 1×, stale "48. A"/"124. A" 0×. **Web PDF text layer:**
  identical (layout text byte-identical, §3).
- **Q47 stays B:** registry Q47 key `B` ("PSV 客场 2–1 战胜 AZ");
  text.md:1015 "47. B"; P8 card shows "47. B — PSV 客场 2–1 战胜 AZ" ✓.
  Sibling Q49 likewise B ("阿贾克斯 4–0 战胜乌得勒支") — home-first
  convention is consistent across Q47/Q48/Q49.
- **Q62 untouched:** registry Q62 key "Niet waar", note
  "错：费耶诺德 0–1 输了，不是赢了"; text.md:509 stem and text.md:1015
  "62. Niet waar" unchanged; P8 card shows "62. Niet waar — 错：
  费耶诺德 0–1 输了，不是赢了" ✓. The note is a subject-first reading
  of the same loss and is not wrong.
- **Core NOT touched:** `core-nl/content34.py:161` and
  `core-nl/content8.py:39` still key these `A` with the old note
  "费耶诺德客场 0–1 负于威廉二世" (verified directly). The same error
  therefore persists in core-nl and the other nl editions; sweeping those
  is for the parent/coordinator, out of this round's scope.
- **keydiff [48, 124] only — no [137, 138] inheritance, verified
  independently:** the fanout core-registry copy's build sources are
  byte-identical to core-nl's (`content12/34/56/7/8.py`, `bslib4.py`,
  `svglib.py`, `run.py`, `render.py` all `cmp`-identical, checked in
  this round before trusting the copy), so the copy is faithful; core
  Q137 key "布马赶不上 12 月 17 日的期限。" and Q138 key
  "PSV 以 35 分领跑。" are byte-identical to the edition's. There is
  nothing inherited to differ for zh-cn — the [137, 138] inheritance is
  zh-tw-specific. `p8.py compare` (§3) and the registry compare (§3)
  both confirm keydiff=[48, 124] only.
- **Marquês (FIX2) survives:** `Marquês` 0× in text.md, content34.py,
  content8.py, all 8 SVGs, both PDFs' text layers; `Marques` 1× in
  text.md, content34.py, svg/p4-sport.svg, and both PDFs' text layers
  ("José Marques (vrijdag 18 december, avondsessie)") ✓.
- **Q105 ASCII colon:** P8 SVG and print text layer show
  "105. zullen — wij + zullen: zullen horen" (ASCII colon, 1×);
  fullwidth-colon form 0× ✓.
- **Q150 appendix:** text.md:1023 ends "150. ✓ 范文见本版 H 区（98 词）" ✓.
- **ABSTRACT.txt** unchanged (381 B, sha starting 077f5d73…); content
  checked: reader-native zh-cn, single line, all facts match the issue
  (Buma 12 月 17 日, 建议约 1 月 15 日, Top 2000 12 月 14 日, 荷甲第 17 轮,
  Serious Request 阿纳姆玻璃屋, 胖胎车 14 岁起, 参议院 12 月 15 日,
  A2–B2, 150 道题） ✓.

## 3. Gates (all re-run from scratch; logs in the scratch dir)

| Gate | Result |
|---|---|
| `run.py` in scratch copy | exit 0, TOTAL 150 (A2 47 / B1 71 / B2 32; by type: 完成句子 64, 单选 45, 词汇配对 8, 判断对错 7, 造句 8, 完形单选 13, 翻译 4, 写作 1); 0 `!!` overflow; all 8 regenerated SVGs byte-identical to the edition's |
| `check_nl.py` source checks | PASS — entries/registry 150/150; gloss 35/35; P7 quotes 8/8; P6 chart bars [164.0, 116.0, 72.0, 48.0]; key-in-article 137 PASS, 0 MISS, 2 COMPUTED (Q46 '1981', Q85 '70'), 10 ADJUDICATED, 1 EXEMPT (Q150), 0 UNCERTAIN; cross-page [32, 33, 45, 77] as in prior rounds |
| `freeze.py baseline` (core re-render) | 8/8 SVGs byte-identical; shipped core SVGs unchanged (re-hashed) |
| `freeze.py diff --strict-cjk` | rc=1, expected for a zh-cn-reader edition. TOTAL added CJK 144 = 18/page × 8, all the footer map rule; added Latin strings 12. Adjudicated manually from the full dump (§3a) — 0 unexplained added / 0 unexplained removed |
| `p8.py extract` (edition + core) | 150/150 noted each |
| `p8.py compare` | **CLEAN**, missing=[] extra_count=0 uncertain=[] **keydiff=[48, 124]** |
| `occlusion_audit.py` | selftest OK (all 6 planted classes fired once; clean controls silent); **0 flags, NEW vs core: 0** |
| `boxtitle_check.py` | edition: **0 DEFECT, 1 OBSERVE** — P4 "SPEELRONDE 16: NOG ONBEKEND" +40.5 px, inherited from core. Core run: same item as 1 DEFECT, same +40.5 px (the DEFECT/OBSERVE difference is the tool's baseline when a core is supplied). Visually confirmed on the P4 card: the title extends into blank right margin and overlaps nothing (§4, observation O1, not an issue) |
| `spill_sweep.py` | edition: **1 SPILL, 90 OBSERVE**; core: identical **1 SPILL, 90 OBSERVE** — the SPILL is the P2 facts-box last line ("lijnnummers IC, ICD en S.", +7.77 px below the box bottom) at identical coordinates in core. Visually confirmed on the P2 card: lands on plain white paper, overlaps nothing (§4, observation O2, not an issue) |
| `style_check.py` (print PDF + svg) | rc 0. P1–P7 min font 11.62 pt, P8 min 10.12 pt (≥9.75 floor, SOP §1.1); paper #fbfaf6 present; badges 144 total, no mismatches; badge non-ASCII hits none; VOL.4/VOL.5 count 0; fills outside palette are the same chart/photo tones as prior rounds |
| `pdf_edge_scan.py` | 8 pages, **0 TOUCH, 0 NEAR** (min ink distance to any edge ≥ 35.3 pt) |
| D2 eaten-space scan (fresh R5 implementation) | print **0 EATEN**, web **0 EATEN**, align ratio 1.0000, intended Latin↔CJK spaces 407 (this round's counter also counts digit↔CJK boundaries; R4 counted 324 — 0 EATEN under either count), sets identical |
| `pdftotext -layout` print vs web | **byte-identical** (113,174 bytes each) |
| `pdftotext` plain print vs web | differ by exactly **one `\n`** (52,198 vs 52,197 bytes; `diff` shows a single blank line deleted at line 10) — the same masthead extraction-order artifact as R4, not a content difference |
| P8 baseline (fresh R5 implementation, real PDF span origins) | last content baseline y_pdf=1913.48 pt → y_svg=2551.30 px (≤2560, 8.7 px clearance), text '115. A —'; footer baseline y_svg=2624.00 px; gap 72.70 px; answer font min 10.125 pt = 13.50 px. (Note: the first version of this round's script failed because its footer filter missed the "De Lucerna" footer span; fixed to exclude the footer line by y-coordinate and re-run — same numbers as R4.) |
| Three-way key check (fresh R5 implementation) | (a) registry keydiff vs core [48, 124], page/level/type diffs []; (b) printed keys 1..149 in the P8 answers block 149/149; Q48 prints '48. B', Q124 prints '124. B', stale '48. A'/'124. A' absent; (c) literal-token key-in-article misses {39, 40, 41, 42, 46, 59} — see §3b |
| Registry compare (fresh R5 implementation) | **PASS** — page/level/type diffs [], keydiff [48, 124]; Q137/Q138 core==edition |

### 3a. Freeze adjudication (manual, from the full dump — no baked-in allow-list)

Every added/removed string in `freeze-diff-r5.json` was read and traced:

- p1–p8, added `'LUCERNA '` (8×) + CJK footer run
  '荷兰语周刊　正文荷兰语　讲解简体中文' (18 CJK chars/page, 144 total)
  and removed `'LUCERNA DUTCH WEEKLY'` (8×): the fanout map record
  (footer line old → new). ✓ Explained.
- p4, added `'tegen José Marques (vrijdag 18'` / removed
  `'tegen José Marquês (vrijdag 18'`: the FIX2 name fix. ✓ Explained.
- p8, added `'105. zullen — wij + zullen: zullen horen'` / removed
  `'105. zullen — wij + zullen'`, `'zullen horen'`, `'：'`: the fanout
  map record (fullwidth colon → ASCII colon), split by SVG run
  segmentation. ✓ Explained.
- p8, added `'48. B — '`, `'124. B — '`, `'1–0 '` / removed `'48. A — '`,
  `'124. A — '`, `'0–1 '`: the FIX3 key corrections. ✓ Explained.
- No other added or removed string on any page. 0 unexplained on both
  sides.

### 3b. Three-way (c) misses — why this round's set differs from R4's

This round's literal-token key-in-article check misses
{39, 40, 41, 42, 46, 59}; R4's reported {42, 45, 46, 59, 85}. The
difference is in the checker, not the edition:

- 39/40/41 ('heeft geschreven' / 'heeft gewerkt' / 'heeft gestaan'):
  perfectum forms; the articles use the simple past ("Dickens schreef
  het…", "stopte … na ruim twintig jaar", "stond … bovenaan"). The keys
  are the correct perfectum forms. `check_nl.py` adjudicates all three
  as INFLECTION with evidence verified, and its key-in-article gate is
  137 PASS / 0 MISS.
- 45 ('34') and 85 ('70') matched in this round's check only via
  unrelated numbers elsewhere in the issue ('34,7 miljoen' on P5,
  'Jeroen Kramer (70)' on P3); R4's checker counted them as misses and
  `check_nl.py` adjudicates them as cross-page-grounded (Q45) and
  COMPUTED (Q85, 41+29=70). Either way the keys are right: Q45 '34'
  (34e editie, stated on P2) and Q85 '70' (41+29).
- 42 INFLECTION, 46 COMPUTED (2000−19), 59 SUPPLIED — same as R4.

All six misses are accounted for by `check_nl.py`'s adjudication
(10 ADJUDICATED, 2 COMPUTED, 0 MISS, 0 UNCERTAIN). No key is wrong.

## 4. Visual review — all 8 cards viewed

Cards `cards/p1-voorpagina.png` … `p8-toets.png` (1950×2700 each) all
viewed at full-page scale.

- **P1:** clean. Masthead, headline, agenda (MA 14 / DI 15 / WO 16 /
  DO 17 / VR 18), directory, photo + caption, quiz 7–10. No overflow,
  no overlap, footer intact.
- **P2:** clean except the known inherited SPILL (O2, §3): the
  "WIST JE DAT?" box's last line "lijnnummers IC, ICD en S." sits
  7.77 px below the box's bottom edge on plain white paper, overlapping
  nothing. All exercises 11–28 legible; photo + caption fine.
- **P3:** clean. Top 2000 article, photo + caption, exercises 29–46.
  No overflow or overlap.
- **P4:** clean. Q47 stem "PSV won bij AZ met... A. 1–0 · B. 1–2 ·
  C. 2–1"; **Q48 stem "Feyenoord verloor bij Willem II met...
  A. 0–1 · B. 1–0 · C. 1–1"** (options unchanged); Q49, Q62 "Feyenoord
  won met 1–0 van Willem II. Waar of niet waar?" unchanged; article
  sentence "Feyenoord verloor verrassend met 1–0 bij hekkensluiter
  Willem II" present. "José Marques (vrijdag 18 december, avondsessie)"
  — no accent ✓. The "SPEELRONDE 16: NOG ONBEKEND" box title extends
  past the box's right edge into blank margin, overlapping nothing (O1,
  §3).
- **P5:** clean. Serious Request / Wrapped / Robinson article, photo +
  caption, exercises 65–82. No overflow or overlap.
- **P6:** clean. Chart bars 41/29/18/12 sum to 100; exercises 83–100.
  No overflow or overlap.
- **P7:** clean. The restored FIX4 paragraph renders in the B1 column
  between the intro paragraph and the bridge line, exactly as in
  text.md. Language columns, "PAS OP!" clinic, "HET WOORD", readers'
  letters (explicitly a sample letter, promise carried to VOL.9),
  "ZINNEN VAN DE WEEK" — all 8 quotes match their source pages
  verbatim (check_nl.py 8/8, re-read here); next-issue preview. No
  overflow or overlap.
- **P8:** clean. Q124 stem "Feyenoord verloor bij Willem II met...
  A. 0–1 · B. 1–0 · C. 1–1" (options unchanged); answers block:
  **"48. B — 费耶诺德客场1–0 负于威廉二世"** and **"124. B —
  费耶诺德客场1–0 负于威廉二世"** (neighbours 47/49/50 and 123/125/126
  all clean, no reflow damage); "47. B — PSV 客场 2–1 战胜 AZ";
  "62. Niet waar — 错：费耶诺德 0–1 输了，不是赢了";
  "105. zullen — wij + zullen: zullen horen" (ASCII colon);
  "150. ✓ 范文见本版 H 区（98 词）" as the last line; footer intact,
  last content baseline 8.7 px clear of the 2560 px limit. **Note
  (pre-existing rendering, not a defect):** in the P8 answers the space
  between a CJK run and a following digit run renders ~0 px wide
  ("客场1–0", "阿贾克斯4–0", "年龄14 岁") — the space character is
  present in the SVG and in the PDF text layer (pdftotext shows
  "客场 1–0"; D2 scan 0 EATEN) and the same junction appears in the
  untouched Q47/Q49/Q62 notes; it is the P8 layout's normal
  run-joining, not a missing character.

## 5. Dates, weekdays, facts, and all 150 keys (checked independently)

Every weekday/date pairing in the issue was verified against the
calendar (`date -d`, Europe/Amsterdam): 30 Nov 2026 Mon, 1 Dec Tue,
2 Dec Wed, 4 Dec Fri, 6 Dec Sun, 7 Dec Mon, 8 Dec Tue, 11 Dec Fri,
12 Dec Sat, 13 Dec Sun, 14 Dec Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu,
18 Dec Fri, 19 Dec Sat, 20 Dec Sun, 24 Dec Thu, 3 Jan 2027 Sun,
4 Jan 2027 Mon, 28 Feb 2027 Sun — all match the paper's wording
("maandag 14 december", "donderdag 17 december", "zaterdag 19
december", "vrijdag 18 december", "woensdag 16 december", etc.).
Internal cross-references check out: chart 41+29+18+12=100 (Q85 '70' =
41+29 ✓); stand 35−26=9 ("negen punten verschil" ✓); Tweede Kamer vote
76+74=150 ✓; Q46 '1981' = 2000−19 ✓.

All 150 keys were checked against their stems during the end-to-end
read of text.md, and the matching-letter keys were verified against the
SVG definition order (P2: a=lijnnummer, b=kerstvakantie, c=staking,
d=dienstregeling → Q25=b, Q26=a, Q27=d, Q28=c ✓; P8: a=lijnnummer,
b=pepernoten-pensioen, c=fatbike, d=stembus → Q141=c, Q142=a, Q143=d,
Q144=b ✓). Spot summary of the checks: P1 Q1–10 all match the lead
article (17 / 15 / meerderheid / 20 / 23 / 15 / B / B / A / B); P2
Q11–28 match (B/B/A/A/B, word bank, 45 / 9,5 / 35 / 3, matching letters
as above); P3 Q29–46 match (B/B/B/B/B, word bank, heeft geschreven /
heeft gewerkt / heeft gestaan / hebben meegezongen, 28 / 19 / 34 /
1981); P4 Q47–64 match (B/B/B/A/B, word bank, won / maakte / scoorde /
reed, Waar / Niet waar / Waar / Waar); P5 Q65–82 match (B/C/B/B/A, word
bank, winnen / kijken / maken / delen, Waar / Niet waar / Waar — Q81
Niet waar because the most-streamed song is «I Just Might», «Moët Dat
Nou» is only the best Dutch song); P6 Q83–100 match (41 / 29 / 70 / 12 /
100, B/B/B/B/A, word bank, four sentences matching the article); P7
Q101–112 match (fatbike / lijnnummer / B / C, zullen / zal / zal / C,
geldt / weet / kies je / B); P8 Q113–150 match (B/A/A/A/B/B/A/A, B/B/B/
B/B/B/B/B, C/B, four sentences, four translations, matching letters as
above, dialogue B/A/B/B/B, Q150 ✓范文见本版 H 区（98 词）, 98 tokens
counted). No key contradicts its stem.

Two external core facts were spot-checked against live sources
(the rest of the core's facts stand on core-nl's own FINAL rounds):

- **Word of the year 2026 (P7):** Oxford "slopaganda" announced
  1 December 2026 (Tuesday ✓), Cambridge "human", Collins "mogging"
  — all three confirmed (Smithsonian roundup; OUP via BBC/TBS).
- **"vorig jaar vielen er 759 verkeersdoden" (P6):** CBS — 759 road
  deaths in the Netherlands in 2025, 84 more than 2024 (675). ✓

## 6. Plain-text one-newline difference (judged, not a defect)

`pdftotext` (no-layout) print vs web differ by exactly one `\n`
(52,198 vs 52,197 bytes; `diff` shows a single blank line deleted at
line 10): the print extraction has a blank line between "De Lucerna"
and "荷兰语周报" in the masthead; the web extraction does not. Every
character is otherwise identical, and `-layout` extraction is
byte-identical (113,174 bytes each), so this is a masthead
extraction-order artifact of webpdf, not a content difference. The
`-layout` comparison is the gate (FIX2 precedent) and it passes.

## 7. Observations (inherited from core, not issues)

- **O1 — P4 box title overrun (boxtitle OBSERVE):** "SPEELRONDE 16: NOG
  ONBEKEND" extends +40.5 px past its beige box's right edge into blank
  margin. Identical geometry in core-nl (core run: 1 DEFECT, same
  +40.5 px). Visually confirmed: overlaps nothing, does not touch the
  page edge (edge scan min right distance on P4 is 35.3 pt). Pre-existing
  core layout; the fanout and FIX3/FIX4 did not change it. Not counted
  as an edition issue.
- **O2 — P2 facts-box spill (spill SPILL):** "lijnnummers IC, ICD en S."
  +7.77 px below the "WIST JE DAT?" box bottom. Identical item at
  identical coordinates in core-nl. Visually confirmed: lands on plain
  white paper, overlaps nothing. Pre-existing core layout; not counted
  as an edition issue.

## 8. Issues

None. 0 issues.

**Verdict: FINAL — 0 issues.**
