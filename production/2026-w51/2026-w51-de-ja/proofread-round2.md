**Verdict: FINAL — 0 issues.**

# W51 de-ja — Proofread Round 2 (correction proofread, independent)

- Edition: `2026-w51-de-ja` (VOL.8), already published (build 4 + FIX2 SC→JP font correction).
- Proofreader: independent round 2 (not the FIX2 agent). Basis: the shipped rendered
  product only — print PDF, web PDF, 8 SVGs, 8 cards, `.text.md`. Fix-agent reports
  were used as pointers, never as evidence; every number below was re-measured by me.
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-de-ja-r2-dec09/`
- Date: 2026-12-10. Round 1-independent FINAL is superseded by this round.

## 1. Starting SHAs verified (all match the brief exactly)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-de-ja.text.md` | 49,802 | `1315ec1dae695b7e1fd9809771f100d07e43552eae96e5450eadbffb44cc93a1` (unchanged) |
| `Die-Lucerna-VOL8-de-ja.pdf` (print, slimmed) | 539,689 | `93008140b18bc6acb4f5232d9626bb21da137bc7f7b0cbc5b6c3cbe50783e2a5` |
| `Die-Lucerna-VOL8-de-ja.web.pdf` (web, slimmed) | 664,528 | `9d20b1356033b331459baca172dc3c4be9d83629dc76c51c7ecfebcdb997deb7` |
| `ABSTRACT.txt` | 374 | `5eadf284a41b0c3adc29d8d4bd846207dd479733c3f0088d38fa4c59a107c0b9` (unchanged) |

- Print/web text layers byte-identical (plain 47,723 B; layout 103,597 B), 8 pages each.
- All 8 shipped SVGs are byte-identical to the pre-fix backup SVGs modulo the
  font-family name only (`CJK SC` → `CJK JP`), with identical ref counts per page
  (504 total refs). The font switch changed zero strings — confirmed by direct diff,
  not by trusting the fix log.
- All 8 SVG SHAs match the FIX2-recorded hashes exactly (re-checked at the end of
  this round; my `verify.py` run rewrote identical bytes only — mtimes moved, SHAs
  unchanged). The `__pycache__` my `verify.py` run regenerated was removed again.
- Core-de untouched: print `cc4747e5…`, web `1a850756…`, ABSTRACT `3becb811…`
  (match KIT); all core-de `*.py` mtimes still 2026-12-07.

## 2. Font fix verified on the rendered product (independent)

- `pdffonts`, run by me on the shipped PDFs: print **4 merged CJKjp subsets, 0 SC**;
  web **19 CJKJP subsets, 0 CJKSC**.
- SVG font refs, counted by me: **504 `CJK JP`, 0 `CJK SC`** (Serif JP 92, Sans JP 412
  per the FIX2 count, reproduced).
- Pixel proof, reproduced by me (render lock claimed as `w51-proof-de-ja-r2`,
  memory ≥500 MB at claim, released by removing only my own `owner.txt`):
  I re-rendered P1 and P7 with CairoSVG from the shipped SVGs (JP) and from
  SC-swapped copies of the same SVGs. My JP re-renders are **byte-identical
  (SHA-256) to the shipped cards** — P1 `a32cf51a…`, P7 `14ffd1d4…` — while the
  SC re-renders differ from the cards by exactly the JP-vs-SC margin
  (P1 0.000152, P7 0.000316 mean abs diff / 255; card-vs-JP 0.000000).
  The cards ARE the JP render. (My SC margins differ trivially from FIX2's
  0.000145 / 0.000304 — different averaging; the decisive comparison,
  card-vs-JP, is exactly 0 with matching SHAs.)
- Glyph crops viewed at 2× from the shipped cards: 語 (P1 masthead
  ドイツ語週刊), 補 (P7 ex. 101 補う), 本 (footer 日本語解説) all in JP forms.
- No tofu anywhere on any of the 8 cards.

## 3. Full proofread (SOP §8, from the rendered product)

I read the full print text (all 8 pages, layout extraction) and viewed all 8 cards
at full scale. German core vs core-de, Japanese reader layer, all 150 answers,
all dates/weekdays, all arithmetic.

- **German core layer**: freeze diff (see §4) plus a line-by-line review of the
  removed-string list (358 strings, all read): every removed string is
  furniture, task instructions, vocab notes, P7 glosses, or P8 answer notes —
  i.e. the German→Japanese translation layer. No article text, headline, exercise
  stem, or quote was removed or altered. All 8 P7 “Sätze der Woche” quotes are
  verbatim against the P1–P6 articles (checked sentence by sentence). The
  Fehlerklinik's 4 corrections are all correct German (verb-second, steigen
  vs sinken, Euro has no -s plural, verb-final in weil-clauses). The P3
  “ist die Wintersonnenwende” sentence flows across the column break, not
  truncated (confirmed against text.md and core-de `content34.py:20`).
- **Japanese reader layer**: every note/gloss checked against its German headword
  (the word really occurs in the article; glosses introduce no facts outside the
  core). All-Japanese explanations, no German residue in the note layer.
  Spot-checked translations: `あなたは? …` boxes, `グリューワイン: 平均4.60ユーロ`,
  `「weil」の従属文…`, `選択:`, `(zünde、1人称)` — all correct Japanese.
- **Dates/weekdays** (verified with `date`, Europe/Berlin): 20 Dec 2026 Sunday
  (4th Advent), 18 Dec Friday, 21 Dec Monday (Wintersonnenwende 21:50),
  2 Dec Wednesday, 31 Dec Thursday, 1 Jan 2027 Friday, 15 Dec Tuesday,
  8 Dec Tuesday, 11 Dec Friday, 13 Dec Sunday, 24 Dec Thursday. All weekday
  claims in the issue agree.
- **Arithmetic re-verified by hand**: 27 goals summed from the P4 results table
  (1+4+4+2+2+3+3+1+7); 39+3=42 seats; 393−131=262; 131×3=393; 58.9→40.8 = −30.7%;
  2×25=50, 2×33=66, 2×17=34, 2×22=44; 10+50%=15; P5/P6 chart bars proportional
  (58.9 longest, 40.8 shortest, 48.5 middle; 393 bar 3× the 131 bar).
- **All 150 answers re-verified** against stems, articles, tables and charts:
  numbering continuous 1–150; P8 printed keys match the `.text.md` appendix
  150/150 (whitespace-stripped comparison, §5). Grammar keys checked
  (113–120 verb forms, 133–140 word order/passive, 145–149 dialogue persons,
  141–144 pairings, 101–112 lessons). MUSTER is 100 words (verify.py whitespace
  + strict counts both 100). Core R3 issues 1–3 are fixed in this edition:
  ex. 118 reads “Am Samstag (118)___ Leipzig gegen Dortmund”,
  the dialogue reads “— Und am Samstagabend? — Da (149)___ ich Leipzig gegen
  Dortmund” (zero “Und am Sonntag” in the P8 dialogue), ex. 98 is
  “Kurzzeitpflege” with “Verhinderungspflege” 0 occurrences anywhere.
- **8 cards viewed**: no overflow, overlap, truncation, missing block, or footer
  intrusion. P8 answers block ends with a clean gap above the footer rule.
  The P1 KURZ & GUT last line (+10.40px below its box) is the known inherited
  core cosmetic N2 — identical box, coordinates and text in core-de's own spill
  scan (§4), not a fan-out defect.

## 4. Mechanical gates re-run by me (not copied from FIX2 logs)

| gate | result |
|---|---|
| `verify.py` (edition's own) | rc=0 — TOTAL 150, numbering continuous, registry freeze vs core 150/150, notes translated 80, P8 min 9.75pt, P1–P7 min 11.625–12.75pt, chart + date checks all True, forbidden terms empty (incl. TO-FILL, VOL.7/6/5, Nikolaus) |
| `p8.py extract` | 150/150 noted |
| `p8.py compare` vs core-de | CLEAN — missing=[] extra_count=0 uncertain=[] keydiff=[] |
| `occlusion_audit.py` | selftest OK (all 6 planted classes fired, clean controls silent); **0 flags** on the edition |
| `freeze.py diff` core vs edition | rc=0 — added CJK **2,289** (per page 189/214/294/219/285/156/467/465), added Latin **199** — identical to build 4; removed-string list reviewed in full (§3) |
| `style_check.py` | rc=0 — 8 pages; min fonts 11.62/12.75/11.62/11.62/12.75/12.75/11.62/9.75pt; badges 141, 0 mismatches; paper #fbfaf6 present; VOL.4/5 counts 0 |
| `pdf_edge_scan.py` | rc=0 — 8 pages, **0 TOUCH, 0 NEAR** (min ink distance 54–66pt) |
| `boxtitle_check.py` | 31 titles, 338 body lines, **0 DEFECT, 0 OBSERVE** |
| `spill_sweep.py` | 32 boxes, 87 candidates, **1 SPILL + 86 OBSERVE** — the 1 SPILL is the inherited core N2 (same box/coords/text as core-de's own scan: P1 `Mittwoch, 2. Dezember. (Seite 5)` +10.40px) |

Note: `freeze.py baseline` (core rebuild) was not re-run in this round; core
integrity was instead verified by SHA + mtime (§1) and by the diff against the
shipped core SVGs. Process note (1) from the brief verified: `verify.py` reads
its core registry from `scratch-fanout-de-ja-dec08/registry-core.json` (restored
by FIX2); it ran rc=0 with freeze 150/150 — I did not modify `verify.py` or the
registry. Process note (2) verified independently: see §5 — I confirmed the
`.text.md` against the rendered product directly, without relying on the exporter.

## 5. `.text.md` vs the rendered product (independent of the exporter)

- Shipped `.text.md` is byte-identical to the pre-fix backup (SHA `1315ec1d…`,
  49,802 B) — the font fix changed no text.
- All **150** appendix answer lines match the printed P8 answers (checked
  `N. KEY (NOTE)` against the SVG text, whitespace-stripped); numbering
  continuous 1–150; item 150 intact
  (`150. [B1] Schreiben — offene Aufgabe (自由に評価)`).
- All **124** exercise stems and all article paragraphs in the `.text.md` match
  the rendered SVG text (the only non-matches are the 2 export header lines,
  which are file metadata, not rendered content).
- Registry: `verify.py` freeze 150/150, `p8.py compare` keydiff=[] — answer keys
  and notes unchanged by the font fix.

## 6. Kinsoku re-verification (all 38 flags adjudicated from raw SVG runs)

- My own re-run of the sweep (same method, run by me in my scratch):
  **1,430 visual lines, 38 raw flags, 0 strict-notes** — report byte-identical
  to FIX2's. Re-running the same sweep on the **pre-fix backup SVGs** gives the
  identical 38 flags (same pages/kinds/chars) — they are build-4 geometry, not
  introduced by the font fix.
- I adjudicated **every one of the 38 flags** against the raw `<text>` runs on
  its baseline (all buckets, sorted by x) — full dump in
  `scratch-proof-de-ja-r2-dec09/kinsoku-adjudication-r2.log`. Result:
  **0 true violations.**
  - **18 END-OPENING “** (not 16 as FIX2's log/brief state — see correction
    below): every “ is a German **closing** quote of a „… “ pair — P1 quiz
    items 1–5, P5 `„Audio Twin“`, P7 lesson examples / Sätze-der-Woche quotes /
    reader-letter quote, P8 `„Eine kalte Woche.“`. Kinsoku governs Japanese
    text; a German closing quote opens nothing.
  - **15 START-CLOSING ?/!** (not 12 as FIX2 state): all are 4-column-bucket
    splits cutting one visual line mid-run — P2/P3/P4/P5 UND SIE? boxes, e.g.
    `あなたは? 電車でクリスマス休暇に出`, `かけますか? 本物のツリーを買います`,
    `で二文書いてみましょう!`. The `?`/`!` sits mid-line; no rendered line
    starts with `?` or `!` (visually confirmed on the P2–P5 cards).
  - **1 START-CLOSING : (P7)**: bucket split — true line is
    `グリューワイン: 平均4.60ユーロ。`, the `:` sits mid-line.
  - **1 START-CLOSING 」 (P7)**: bucket split — true line is
    `「weil」の従属文では動詞は文末に置く — 2番目ではない。`, the 」 closes
    `「weil」` mid-line.
  - **1 START-CLOSING : (P8)**: the `:` ENDS the col-3 label `選択:`.
  - **2 START-CLOSING 、 (P8)**: bucket splits in the keys flow — the 、 sits
    mid-line inside `(zünde、1人称)` / `(trinke、1人称)`.
- **Correction to the FIX2 record (reporting error, not a product defect):**
  FIX2's adjudication text accounts for only 33 of the 38 flags (16 + 12 + 1 + 1
  + 1 + 2). The true counts are 18 “ and 15 ?/! — FIX2 undercounted the “ flags
  by 2 and the ?/! flags by 3 (it missed P5's three UND SIE? flags at
  y=1124.89, 1155.42, 1247.01). The conclusion (0 violations) still holds:
  I verified all 5 unenumerated flags myself from the raw runs and they are
  the same two non-violation classes (German closing quotes / bucket splits).
  The brief's “16 / 12” figures should be corrected to “18 / 15” in the record.

## 7. Simplified-residue re-check

- Re-ran the full-range scan (OpenCC s2t-changing AND not-euc_jp-encodable,
  2,276 suspect chars) myself: **rendered text (8 SVGs + .text.md +
  ABSTRACT.txt) 0 chars, 0 occurrences**.
- Build sources: 2 chars / 2 occurrences — `帯` U+5E26 in `svglib.py:96` and
  `笼` U+7B3C in `svglib.py:434`, both inside code comments (verified by
  reading the lines: an SOP quotation and a probe-string comment), never
  rendered, pre-existing template text. Not a defect.

## 8. Observations (inherited, NOT counted as issues)

- **O1 — P4 Q57/Q58 comparatives need kickoff times not printed in the paper**
  (carried from round 1-independent §8, re-verified by me from scratch).
  Q57 `Leipzig gegen Dortmund beginnt ___ (spät) als Dortmund gegen Augsburg`
  (key `später (18.30 > 15.30)`) and Q58 `Hamburg gegen Schalke beginnt ___
  (früh) als Hoffenheim gegen Bayern` (key `früher …`) require the kickoff
  times of Dortmund–Augsburg and Hamburg–Schalke, which appear nowhere in the
  paper (full-text search of print text + SVGs; the P4 table has no such rows).
  The answers are **factually correct** against the real Bundesliga MD13
  schedule, verified by me via web search (multiple sources agree):
  Dortmund–Augsburg Sat 12 Dec 15:30, Hamburg–Schalke Fri 11 Dec 20:30,
  Hoffenheim–Bayern Sun 13 Dec 17:30 (in the paper's own table),
  Leipzig–Dortmund Sat 19 Dec 18:30 (in P1). Core R1 and R5 both explicitly
  adjudicated these two as correct, and the core layer is frozen and unchanged
  in this fan-out. This is therefore an inherited, core-adjudicated design
  choice, not a fan-out defect, and I do not overturn the core FINAL on it.
  Noted here so the coordinator can route it to the core team for VOL.9
  if desired. (Side note: core R1's report writes `57 später (17.30 > 15.30)`;
  the printed key's `18.30` is the correct figure — a typo in the R1 report,
  not in the paper.)
- **Inherited cosmetics N1–N3** (verified, not defects): N1 — P3 word-bank
  split across two lines in its box (contained, no overflow); N2 — P1 KURZ &
  GUT last line +10.40px below its box (spill scan's only SPILL, identical
  coordinates to core's own scan); N3 — P2/P4/P6 section headers orphaned at
  column bottoms (same class as de-fr; no text cut).

## 9. Unresolved items

**None.** Kinsoku: 0 true violations (38 raw flags, all adjudicated). Simplified
residue: 0 in rendered text. Font fix: verified on the rendered product by
pdffonts, SVG refs, and byte-identical JP re-renders of P1/P7. All gates green.
The only open routing is O1 (core-team question for VOL.9) and the FIX2 count
correction in §6 — neither blocks this edition.
