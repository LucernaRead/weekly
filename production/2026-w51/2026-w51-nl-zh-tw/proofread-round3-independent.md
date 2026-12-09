# Independent proofread round 3 — 2026-w51-nl-zh-tw

Independent proofreader (R3). Date: 2026-12-09. Edition: Dutch target,
Traditional Chinese reader (VOL.8). FIX3 build (Q48/Q124 keys A→B on top
of the F2 Marquês fix). All checks re-run from scratch on the FIX3 render;
nothing taken on trust from the fix agent's log. Kinsoku sweep: not
applicable (zh-tw reader, no Japanese text).

## 1. SHA verification — all match exactly

| File | Size | SHA-256 | Match |
|---|---|---|---|
| `2026-w51-nl-zh-tw.text.md` | 42,601 B | `700caee7bf69b5a750cd31b3ca9a96dfc2d84d48ef2b8ff9f52fe4e4bfad7842` | ✓ |
| `Lucerna-VOL8-nl-zh-tw.pdf` (print) | 21,796,880 B | `f12dc45f7beabbe81f2359682e2fa1d6656c6a9002f8863a0d7a14f4996a0d34` | ✓ |
| `Lucerna-VOL8-nl-zh-tw.web.pdf` (slimmed) | 937,025 B | `728a5793b284e904d61957a176917b1c0cc367ad2c8d617bfd7acef41fdfb8ca` | ✓ |
| `ABSTRACT.txt` | 381 B | `0d94c8a563e464b5e17f29ac95ab63aa752a26fc7281e691499e9706c76b692a` | ✓ |

ABSTRACT.txt: Traditional Chinese, one line, no ASCII double quotes, real
topics (Buma, Top 2000, Eredivisie, Serious Request, fatbike, Belastingplan)
+ A2–B2 + 150 exercises. ✓

## 2. FIX3 — Q48/Q124 keys A→B, verified from scratch

- Source: `content34.py:161` (Q48) and `content8.py:39` (Q124) both now
  key `"B"` with note `費耶諾德客場 1–0 負於威廉二世`. Question options
  unchanged in both places: `A. 0–1 · B. 1–0 · C. 1–1`. ✓
- Article (text.md:435): "Feyenoord verloor verrassend met 1–0 bij
  hekkensluiter Willem II" — home-first notation (Willem II 1, Feyenoord 0),
  so the blank must be B (1–0); A (0–1) would mean a Feyenoord win,
  contradicting "verloor". ✓
- Sibling proof inside the edition alone: Q47 keyed B on the article's
  literal home-first score ("PSV won … bij AZ: 1–2"); Q49 likewise keyed
  literally ("Ajax won met 4–0", key B). Q48 was the odd one out. ✓
- Every layer carries B: registry.json (Q48/Q124 key B, new note),
  text.md appendix lines 1012 (`48. B`) / 1020 (`124. B`), P8 SVG
  (p8 extract keydiff), print PDF answers block
  ("48. B — 費耶諾德客場 1–0 負於威廉二世",
  "124. B — 費耶諾德客場 1–0 負於威廉二世"), web PDF (byte-identical
  text to print). Stale "48. A" / "124. A": 0 occurrences in either PDF
  text layer (checked as whole tokens, not substrings — the only "48. B"
  lookalike is "148. B"). ✓
- text.md diff is exactly 2 lines: flipping lines 1012/1020 back
  ("48. B"→"48. A", "124. B"→"124. A") in a scratch copy reproduces SHA
  `1d016efa4e8176a426db539f1bc4816355ecbd99e86cab7c4958a19730ab2f6c` —
  exactly the R2-verified pre-fix SHA. ✓
- Q47 stays B (registry + text.md + printed P8: "47. B — PSV 客場 2–1
  戰勝 AZ"). ✓
- Q62 untouched — adjudication verified independently: stem "Feyenoord won
  met 1–0 van Willem II. Waar of niet waar?" is false under either notation
  reading (the article says Feyenoord *lost* 1–0 at Willem II), so key
  "Niet waar" is correct; its note "費耶諾德 0–1 輸了" is a subject-first
  paraphrase of the same loss (Feyenoord scored 0, conceded 1) and is
  factually true, not wrong. No change needed. ✓
- Core-nl untouched: `core-nl/content34.py:161` and
  `core-nl/content8.py:39` still key these `A` with the Simplified note
  `费耶诺德客场 0–1 负于威廉二世` (verified after the fix). The same error
  therefore persists in core-nl and the other 10 nl editions; a sweep of
  those is for the coordinator to decide — this fix's scope is nl-zh-tw
  only. ✓
- SVG diff vs core (all 8 pages, text-run level): the only Latin changes
  are the footer (`LUCERNA DUTCH WEEKLY` → `LUCERNA `), the P4 name fix,
  the P8 Q105 colon fix, and the FIX3 runs (`48. B — ` / `124. B — ` added,
  `48. A — ` / `124. A — ` removed, `1–0 ` added ×2, `0–1 ` removed ×2).
  Zero other Dutch-text changes. ✓
- Deliberate keydiff verified exactly: `p8.py compare` CLEAN with
  keydiff=[48, 124, 137, 138]; registry compare keydiff=[48, 124, 137,
  138, 150] (150 is the converted Q150 marker key, never printed);
  page/level/type diffs []. 48/124 are this fix, 137/138/150 are the
  inherited Simplified→Traditional conversions. FIX3-LOG.md documents
  the keydiff. ✓

## 3. F2 fix survives

- `Marquês` 0× / `José Marques` 1× in text.md, content34.py, P4 SVG,
  print PDF text layer, and web PDF text layer. ✓
- Core-nl still `Marquês` (correct — in-map fix only). ✓

## 4. Resume-build / gates re-run from scratch

- run.py re-run on a scratch copy of the edition sources: TOTAL 150
  (A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38; types
  完成句子 64 / 單選 45 / 詞彙配對 8 / 判斷對錯 7 / 造句 8 /
  完形單選 13 / 翻譯 4 / 寫作 1; model essay 98 words), ALL DONE,
  0 `!!` overflow markers; all 19 flow ends match the fix1 values
  (P8-keys ended y=2444). All 8 SVGs byte-identical to shipped; registry
  re-dumped from the scratch copy is byte-identical to shipped
  `registry.json`. ✓
- Render lock: free at claim time (no owner.txt in render.lock.d); I did
  not run render.py (not needed: run.py on a scratch copy needs no lock)
  and did not touch the lock. ✓
- `freeze.py baseline` (core re-render): **8/8 SVGs byte-identical**;
  shipped core SVGs unchanged by the run. ✓
- `freeze.py diff --strict-cjk`: exit 1, expected for a zh-tw reader
  edition. TOTAL added CJK 996 (unchanged from fix1 — the note change is
  digits only), added Latin strings 12 by the tool's count. My own
  adjudication (fresh script, map.json 255 rules): **0 unexplained added,
  0 unexplained removed; Latin pattern exactly 8× footer `LUCERNA ` run
  + Q105 merged run + P4 name-fix run + FIX3 runs `48. B — ` / `124. B — `
  (+ digit-only `1–0 `, 13th by the adjudicator's own no-CJK count)**.
  PASS. ✓
- `p8.py extract`: core 150/150, edition 150/150. `p8.py compare`:
  **CLEAN**, missing=[] extra_count=0 uncertain=[] keydiff=[48, 124, 137, 138]. ✓
- `occlusion_audit.py` (real run, selftest OK — all 6 planted classes
  fired, clean controls silent): **0 flags, NEW vs core: 0**. ✓
- `boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** — P4
  `SPEELRONDE 16: NOG ONBEKEND` +40.5 px right, inherited from core
  (core-nl run itself: same title, same +40.5 px, as a DEFECT there).
  Extends into blank margin, overlaps nothing (confirmed on the P4 card). ✓
- `spill_sweep.py`: **1 SPILL, 90 OBSERVE** — the SPILL is the P2
  facts-box last line `lijnnummers IC, ICD en S.`, +7.77 px below the box
  bottom, identical at identical coordinates in core-nl (core run: same
  1 SPILL / 90 OBSERVE). Lands on plain white paper, overlaps nothing
  (confirmed on the P2 card). ✓
- `style_check.py` (print PDF + svg/): exit 0. Badges 144 total
  (A2 44 / B1 71 / B2 29), per page 10/15/18/18/18/18/12/35, **no
  mismatches**, badge non-ASCII none; min font P1–P7 11.62 pt,
  P8 10.12 pt; paper #fbfaf6 present; fills-outside-palette list
  identical to core's run. ✓
- `pdf_edge_scan.py`: **8 pages, 0 TOUCH, 0 NEAR** (min ink distance to
  any edge ≥ 35.3 pt). ✓
- `pdftotext -layout` print vs web: **byte-identical** (113,174 bytes
  each; 792 non-empty lines each). Web PDF: 8 images, all DCTDecode
  (slimmed ✓); print PDF: 8 images, all FlateDecode (not slimmed ✓).
  Both PDFs 8 pages, 1462.5×2025 pt. ✓
- D2 eaten-space scan (my own argv-driven script, no hardcoded sibling
  path): **print 0 EATEN, web 0 EATEN, align ratio 1.0000, intended
  Latin↔CJK spaces 324, sets identical**. ✓
- Three-way key check (my own script, TYPEMAP + whitespace-insensitive
  matching on fitz no-layout text — the layout-text trap from the fix
  agent's first draft is avoided): **PASS** — registry keydiff
  [48, 124, 137, 138, 150], type diffs []; printed keys 1..149 in the P8
  answers block 149/149; Q48 prints '48. B', Q124 prints '124. B',
  stale '48. A' / '124. A' absent; Q137/Q138 full-sentence keys present
  in the printed answers block. (First draft of my own script used
  layout-sensitive key matching and missed the wrapping sentence keys;
  fixed with whitespace-insensitive matching — same artifact class as the
  fix agent's, now verified both ways.) ✓
- Registry compare (my own script): **PASS** — page/level/type diffs [],
  keydiff [48, 124, 137, 138, 150]. ✓
- Builder's `check_nl.py` re-run from my scratch copy against the final
  files: **PASS 137 / MISS 0 / COMPUTED 2 (Q46 `1981` = 2000−19,
  Q85 `70` = 41+29) / ADJUDICATED 10 / EXEMPT [150] / UNCERTAIN 0**.
  Gloss headwords 35/35 occur; P7 quotes 8/8 verbatim on cited page + P7
  with Chinese translation; P6 chart bars [164, 116, 72, 48] for 41/29/18/12.
  Identical to fix1. ✓
- P8 baseline (real PDF span origins, PyMuPDF): last content baseline
  y_svg 2551.30 (`…日星期六開始`, size 10.125 pt), footer baseline
  y_svg 2624.00, gap 72.70 px; 842 spans on p8; keys region 626 spans;
  min answer size 10.125 pt. Identical to fix1. ✓

## 5. Key-in-article check (independent, own three-way script §4 + manual)

- All 150 answers manually re-checked against their stems/articles in the
  full read (§6): P1 quiz, P2–P7 exercises, P8 A–H, matching exercises
  (Q25–28 a/b/c/d, Q141–144 a/b/c/d), chart arithmetic (41+29+18+12=100;
  41+29=70), perfectum forms, als-sentences, Q105 merged run with ASCII
  colon. Everything checks out; the R2 issue (Q48/Q124) is now fixed
  (§2). No new key issue found.
- The 10 adjudicated keys (Q31, Q39–Q42, Q59, Q76, Q79, Q97, Q122) are
  the same ten as R2/fix1 with the same verified grounding (inflections,
  supplied infinitives/words, compound options); Q48/Q124 are not among
  them. Cross-page grounded Q32, Q33, Q45, Q77 re-verified.

## 6. Full read + fact checks

- Read all of `2026-w51-nl-zh-tw.text.md` (1020 lines) end to end.
- Weekdays re-verified with `date -d` (Europe/Amsterdam): Fri 20 Nov,
  Mon 23 Nov, Mon 30 Nov, Tue 1 Dec, Wed 2 Dec, Fri 4 Dec, Sun 6 Dec,
  Mon 7 Dec, Tue 8 Dec, Fri 11 Dec, Sat 12 Dec, Sun 13 Dec, Mon 14 Dec,
  Tue 15 Dec, Wed 16 Dec, Thu 17 Dec, Fri 18 Dec, Sat 19 Dec, Sun 20 Dec,
  Thu 24 Dec 2026; Sun 29 Nov (1st Advent), Sun 20 Dec (4th Advent —
  Advent Sundays 29 Nov, 6, 13, 20 Dec ✓); Sun 3 Jan, Mon 4 Jan 2027,
  Sun 28 Feb 2027 — all match the edition's claims. ✓
- Internal arithmetic: PSV 35 / Ajax 32 / Twente 30 / Heerenveen 30 /
  AZ 27 / Feyenoord 26, "zes clubs, negen punten verschil" (35−26=9) ✓;
  Belastingplan Tweede Kamer 76–74 = 150 ✓; chart sums to 100 ✓.
- TO-FILL all present as previews, none silently filled: Top 2000 top 10
  ("nog niet vast — je leest hem in VOL.9", P3), full list Mon 14 Dec
  (preview, result to VOL.9), Belastingplan vote Tue 15 Dec (preview
  P1/P6, result to VOL.9), MD16 results (`SPEELRONDE 16: NOG ONBEKEND`,
  "De uitslagen lees je in VOL.9"), reader letters (editor's example from
  Joris + disclosure + VOL.9 promise, P7), Christmas holidays Sat 19 Dec–
  Sun 3 Jan (P1/P2). The literal string "TO-FILL" never appears in
  edition content (0× in text.md, as in fix1). ✓
- Traditional vs Simplified: **zero leakage**. All 255 map rules checked:
  0 non-identity old-side strings remain in text.md, any SVG, or the
  print text layer (24 identity rules where old == new are not leakage).
  Simplified-only character probe: 0 hits. ✓
- Fullwidth colons: exactly 15 in text.md, all legitimate Chinese
  punctuation inside Chinese prose (section glosses, word glosses,
  `（12 月 17 日：…）` parentheticals, P7 clinic colons before Dutch
  examples, golden-sentence translations). Zero fullwidth colons inside
  any Dutch fragment. Q105 prints ASCII colon (`wij + zullen: zullen
  horen`) in both PDFs and the P8 SVG. ✓
- P7 golden sentences: 8/8 verbatim from this issue with correct page
  attributions (P1×2, P2×2, P3, P4, P5, P6) and Chinese translations;
  BRIEVEN VAN LEZERS letter is the labelled editor's example, in-column,
  tight to the quote. ✓
- P6 chart disclaimer "OEFENDATA — verzonnen cijfers" present in Dutch
  and Chinese. ✓
- No internal labels / week numbers / language codes inside the printed
  pages. Footer reads `De Lucerna 荷蘭語週報 VOL.8 LUCERNA 荷蘭語週刊
  正文荷蘭語 講解繁體中文`. ✓
- Core-level factual claims already FINAL'd in core-nl (darts schedule,
  Dickens Festijn, Top 2000, Jeroen Kramer, A Christmas Carol) were not
  re-litigated in this round; R2 verified them against sources on 2026-12-09
  and nothing in FIX3 touched them.

## 7. Issues

None.

## 8. Card review (all 8 viewed at full size)

- **P1:** clean. Masthead, headline, agenda, contents, word of the week,
  Binnenhof 1934 photo + caption/credit, Raad van State box, In het kort,
  Bliksemquiz; footer correct; no overflow/overlap.
- **P2:** clean. Westertoren photo matches caption; exercises 11–28 all
  present. The inherited spill line (`lijnnummers IC, ICD en S.`) sits
  just below its box bottom on plain white paper, readable, overlapping
  nothing.
- **P3:** clean. Canal-boat photo matches the Light Festival caption;
  exercises 29–46 present. (Large white gap in column 3 below
  LEZEN EN LUISTEREN is core-identical layout whitespace, not a defect.)
- **P4:** clean. 1912 Oranje team photo matches caption; darts paragraph
  prints `José Marques` with unchanged line breaks; Q48 stem renders
  cleanly with options unchanged (`A. 0–1 · B. 1–0 · C. 1–1`). The
  inherited boxtitle overflow (`SPEELRONDE 16: NOG ONBEKEND`, +40.5 px)
  extends into the blank right margin, overlapping nothing.
- **P5:** clean. Robinson island photo (palms + blue bay) matches caption;
  exercises 65–82 present.
- **P6:** clean. Chart bars 41/29/18/12 with labels + invented-figures
  disclaimer; cyclists photo matches caption; fatbike 3-kenmerken box;
  exercises 83–100 present.
- **P7:** clean. 8 golden sentences verbatim with translations + page
  attributions; BRIEVEN VAN LEZERS example letter labelled, in-column,
  tight to the quote; bookshop photo matches caption; VOLGENDE WEEK band;
  exercises 101–112 present. Q105 prints with ASCII colon.
- **P8:** clean layout. Sections A–H all present; fountain-pen photo
  matches caption; model essay present; ANTWOORDEN lists all 150 answers
  by page; last content line Q115 at y_svg 2551.30, footer gap 72.70 px.
  2× PIL crops confirm the fix renders cleanly with no reflow damage:
  "48. B — 費耶諾德客場 1–0 負於威廉二世" (neighbours 47/49/50 clean)
  and "124. B — 費耶諾德客場 1–0 負於威廉二世" (neighbours 123/125/126
  clean).

## 9. Observations (non-blocking, for the coordinator)

- WEEKLY-KIT.md still carries the fix1 SHAs; FIX3-LOG.md is the
  authoritative record for this build (the fix agent deliberately did not
  update the KIT). The KIT should be brought current at insert time, not
  by editing it here.
- The same Q48/Q124 key error persists in core-nl and the other 10 nl
  editions (core untouched by design). A sweep of those is for the
  coordinator to decide.

## 10. Scratch logs (independent R3 runs)

All in
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-zh-tw-r3-dec08/`:
`run-r3.log`, `registry-r3.json`, `core-reg-r3/registry.json`,
`dump-reg-r3.log`, `dump-core-reg-r3.log`, `compare-reg-r3.log`,
`freeze-baseline-r3.log`, `freeze-diff-r3.log` + `freeze-diff-r3.json`,
`adjudicate-freeze-r3.log`, `p8-extract-ed-r3.log`,
`p8-extract-core-r3.log`, `p8-compare-r3.log`, `occlusion-r3.log`,
`occlusion-selftest-r3.log`, `boxtitle-r3.log`, `boxtitle-core-r3.log`,
`spill-r3.log`, `spill-core-r3.log`, `style-r3.log`, `edge-r3.log`,
`eaten-space-r3.log`, `print-r3.txt` / `web-r3.txt` (pdftotext extracts),
`threeway-r3.log`, `check-nl-r3.log`, `p8-baseline-r3.log`,
`textmd-prefix-reconstructed.md`, `qc/` (P8 48.B/124.B + P4 Q48 crops).
Nothing in the edition dir was modified except this report.

**Verdict: FINAL — 0 issues.**
