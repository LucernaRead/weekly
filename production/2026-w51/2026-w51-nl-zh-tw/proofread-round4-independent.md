# Independent proofread round 4 — 2026-w51-nl-zh-tw

Independent proofreader (R4). Date: 2026-12-09. Edition: Dutch target,
Traditional Chinese reader (VOL.8). FIX4 build (P7 grammar paragraph
restored to text.md after the slash-guard drop; Q48/Q124 FIX3 build
underneath). All checks re-run from scratch on the FIX4 files; nothing
taken on trust from the fix agent's log or from R3. Kinsoku sweep: not
applicable (zh-tw reader, no Japanese text).

**Verdict: FINAL — 0 issues.**

## 1. SHA verification — all match exactly

| File | Size | SHA-256 | Match |
|---|---|---|---|
| `2026-w51-nl-zh-tw.text.md` | 42,801 B | `08f95cc8882ab39d9f61780745e4ca4a9fdcd73b9aa4575d8ff5b91a3fdc4c59` | ✓ |
| `Lucerna-VOL8-nl-zh-tw.pdf` (print) | 21,796,880 B | `f12dc45f7beabbe81f2359682e2fa1d6656c6a9002f8863a0d7a14f4996a0d34` | ✓ |
| `Lucerna-VOL8-nl-zh-tw.web.pdf` (slimmed) | 937,025 B | `728a5793b284e904d61957a176917b1c0cc367ad2c8d617bfd7acef41fdfb8ca` | ✓ |
| `ABSTRACT.txt` | 381 B | `0d94c8a563e464b5e17f29ac95ab63aa752a26fc7281e691499e9706c76b692a` | ✓ |

ABSTRACT.txt: Traditional Chinese, one line, no ASCII double quotes, real
topics (Buma, Top 2000, Eredivisie, Serious Request, fatbike, Belastingplan)
+ A2–B2 + 150 exercises. ✓

## 2. FIX4 — P7 grammar paragraph restored, verified from scratch

- The paragraph is now text.md line 763, byte-identical to
  `content7.py:35` (198 bytes, verified by direct string comparison):
  "Let op: zullen verandert met het onderwerp. Ik zal, jij zult, hij/zij
  zal, wij zullen, jullie zullen, zij zullen. En in spreektaal zeg je vaak
  gaan + infinitief: «Morgen ga ik naar de kerstmarkt.»" It sits between
  the B1 intro paragraph and the B1 bridge line, exactly its source order.
  `hij/zij` count in text.md: 1. ✓
- It is printed in `svg/p7-taal.svg` (fragments `zullen verandert` and
  `Morgen ga ik naar de kerstmarkt` each 1×) and visible on the P7 card. ✓
- Diff vs pre-fix text.md is exactly that one paragraph: deleting lines
  763–764 from the new file reproduces the shipped FIX3 SHA
  `700caee7bf69b5a750cd31b3ca9a96dfc2d84d48ef2b8ff9f52fe4e4bfad7842`
  (42,601 B). Size delta +200 B = paragraph line (198 B) + blank separator,
  nothing else. ✓
- Answers tail byte-identical to shipped: from `\n\n## Answers\n\n` to EOF,
  2188 chars both, `identical: True`. Item 150 intact in its ✓ form on
  line 1022: `150. ✓ 範文見本版 H 區（98 詞）`. ✓
- Web PDF slimmed: all 8 images JPEG/DCTDecode (`pdfimages -list`);
  print PDF: all 8 images FlateDecode (not slimmed, as expected). ✓

## 3. FIX3 — Q48/Q124 keys A→B, re-verified from scratch

- Source: `content34.py:161` (Q48) and `content8.py:39` (Q124) both key
  `"B"` with note `費耶諾德客場 1–0 負於威廉二世`. Options unchanged:
  `A. 0–1 · B. 1–0 · C. 1–1`. ✓
- Article (text.md): "Feyenoord verloor verrassend met 1–0 bij
  hekkensluiter Willem II" — home-first notation, so the blank must be B
  (1–0); A (0–1) would mean a Feyenoord win, contradicting "verloor". ✓
- Every layer carries B: registry.json (Q48/Q124 key B, new note),
  text.md appendix lines 1014 (`48. B`) / 1022 (`124. B`), P8 SVG
  (p8 extract keydiff), print PDF answers block
  ("48. B — 費耶諾德客場 1–0 負於威廉二世",
  "124. B — 費耶諾德客場 1–0 負於威廉二世"), web PDF (byte-identical
  text to print). Stale "48. A" / "124. A": 0 occurrences in either PDF
  text layer. ✓
- Q47 stays B (registry + text.md + printed P8: "47. B — PSV 客場 2–1
  戰勝 AZ"). ✓
- Q62 untouched — adjudication re-verified independently: stem "Feyenoord
  won met 1–0 van Willem II. Waar of niet waar?" is false under either
  notation reading (the article says Feyenoord *lost* 1–0 at Willem II),
  so key "Niet waar" is correct; its note "費耶諾德 0–1 輸了" is a
  subject-first paraphrase of the same loss and is factually true, not
  wrong. No change needed. ✓
- Core-nl untouched: `core-nl/content34.py:161` and
  `core-nl/content8.py:39` still key these `A` with the Simplified note
  `费耶诺德客场 0–1 负于威廉二世` (verified after the fix). The same error
  therefore persists in core-nl and the other 10 nl editions; a sweep of
  those is for the coordinator to decide — this fix's scope is nl-zh-tw
  only. ✓
- Deliberate keydiff verified exactly: `p8.py compare` CLEAN with
  keydiff=[48, 124, 137, 138]; registry compare keydiff=[48, 124, 137,
  138, 150] (150 is the converted Q150 marker key, never printed);
  page/level/type diffs []. 48/124 are this fix, 137/138/150 are the
  inherited Simplified→Traditional conversions. FIX4-LOG.md documents
  the keydiff. ✓

## 4. F2 fix survives

- `Marquês` 0× / `José Marques` 1× in text.md, content34.py, P4 SVG,
  print PDF text layer, and web PDF text layer. ✓
- Core-nl still `Marquês` (correct — in-map fix only). ✓

## 5. Resume-build / gates re-run from scratch

- run.py re-run on a scratch copy of the edition sources: TOTAL 150
  (A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38; types
  完成句子 64 / 單選 45 / 詞彙配對 8 / 判斷對錯 7 / 造句 8 /
  完形單選 13 / 翻譯 4 / 寫作 1; model essay 98 words), ALL DONE,
  0 `!!` overflow markers; all 8 SVGs byte-identical to shipped; registry
  re-dumped from the scratch copy is byte-identical to shipped
  `registry.json`. ✓
- Render lock: I did not run render.py (not needed: run.py on a scratch
  copy needs no lock) and did not touch the lock. ✓
- `freeze.py baseline` (core re-render): **8/8 SVGs byte-identical**;
  shipped core SVGs unchanged by the run. ✓
- `freeze.py diff --strict-cjk`: exit 0. TOTAL added CJK 996 (unchanged
  from R3 — the FIX4 paragraph adds zero CJK), added Latin strings 12.
  My own adjudication (fresh script, map.json 255 rules): **0 unexplained
  added, 0 unexplained removed; Latin pattern exactly 8× footer `LUCERNA `
  run + Q105 merged run + P4 name-fix run + FIX3 runs `48. B — ` /
  `124. B — ` (+ digit-only `1–0 `, 13th by the adjudicator's own no-CJK
  count)**. PASS. ✓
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
  each; 793 non-empty lines each). Web PDF: 8 images, all DCTDecode
  (slimmed ✓); print PDF: 8 images, all FlateDecode (not slimmed ✓).
  Both PDFs 8 pages, 1462.5×2025 pt. ✓
- D2 eaten-space scan (my own argv-driven script, no hardcoded sibling
  path): **print 0 EATEN, web 0 EATEN, align ratio 1.0000, intended
  Latin↔CJK spaces 324, sets identical**. ✓
- Three-way key check (my own script, TYPEMAP + whitespace-insensitive
  matching on fitz no-layout text): **PASS** — registry keydiff
  [48, 124, 137, 138, 150], type diffs []; printed keys 1..149 in the P8
  answers block 149/149; Q48 prints '48. B', Q124 prints '124. B',
  stale '48. A' / '124. A' absent; Q137/Q138 full-sentence keys present
  in the printed answers block. ✓
- Registry compare (my own script): **PASS** — page/level/type diffs [],
  keydiff [48, 124, 137, 138, 150]. ✓
- Builder's `check_nl.py` re-run from my scratch copy against the final
  files: **PASS 137 / MISS 0 / COMPUTED 2 (Q46 `1981` = 2000−19,
  Q85 `70` = 41+29) / ADJUDICATED 10 / EXEMPT [150] / UNCERTAIN 0**.
  Gloss headwords 35/35 occur; P7 quotes 8/8 verbatim on cited page + P7
  with Chinese translation; P6 chart bars [164, 116, 72, 48] for 41/29/18/12.
  Identical to R3. ✓
- P8 baseline (real PDF span origins, PyMuPDF): last content baseline
  y_svg 2551.30 (`…日星期六開始`, size 10.125 pt), footer baseline
  y_svg 2624.00, gap 72.70 px; 842 spans on p8; keys region 626 spans;
  min answer size 10.125 pt. Identical to R3. ✓
- Answer numbers 1–150 all present in the text.md Answers appendix
  (150/150, none missing). ✓

## 6. Key-in-article check (independent, own three-way script §5 + manual)

- All 150 answers manually re-checked against their stems/articles in the
  full read (§7): P1 quiz, P2–P7 exercises, P8 A–H, matching exercises
  (Q25–28 a/b/c/d, Q141–144 a/b/c/d), chart arithmetic (41+29+18+12=100;
  41+29=70), perfectum forms, als-sentences, Q105 merged run with ASCII
  colon. Everything checks out; the R3 issue (Q48/Q124) is fixed (§3)
  and the FIX4 paragraph restores the P7 B1 grammar section. No new key
  issue found.
- The 10 adjudicated keys (Q31, Q39–Q42, Q59, Q76, Q79, Q97, Q122) are
  the same ten as R3 with the same verified grounding (inflections,
  supplied infinitives/words, compound options); Q48/Q124 are not among
  them. Cross-page grounded Q32, Q33, Q45, Q77 re-verified.

## 7. Full read + fact checks

- Read all of `2026-w51-nl-zh-tw.text.md` (1022 lines) end to end.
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
  edition content (0× in text.md). ✓
- Traditional vs Simplified: **zero leakage**. Simplified-only character
  probe (curated genuinely-Simplified-only set): 0 hits in text.md, 0 in
  the print text layer, 0 in all 8 SVGs. (An earlier draft probe hit only
  characters identical in both scripts — 名/告/品/商/回/合/和/地/基/堡 —
  which are not leakage; re-ran with the correct set.) ✓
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
  re-litigated in this round; R3 verified them against sources on 2026-12-09
  and nothing in FIX4 touched them.

## 8. Issues

None.

## 9. Card review (all 8 viewed at full size)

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
- **P7:** clean. The restored paragraph prints in full
  ("Let op: zullen verandert met het onderwerp. … «Morgen ga ik naar de
  kerstmarkt.»") between the B1 intro and the bridge line, with no reflow
  damage to neighbouring blocks. 8 golden sentences verbatim with
  translations + page attributions; BRIEVEN VAN LEZERS example letter
  labelled, in-column, tight to the quote; bookshop photo matches caption;
  VOLGENDE WEEK band; exercises 101–112 present. Q105 prints with ASCII
  colon.
- **P8:** clean layout. Sections A–H all present; fountain-pen photo
  matches caption; model essay present; ANTWOORDEN lists all 150 answers
  by page; "48. B — 費耶諾德客場 1–0 負於威廉二世" and
  "124. B — 費耶諾德客場 1–0 負於威廉二世" render cleanly with clean
  neighbours; "150. ✓ 範文見本版 H 區（98 詞）" present; last content
  line Q115 at y_svg 2551.30, footer gap 72.70 px.

## 10. Observations (non-blocking, for the coordinator)

- WEEKLY-KIT.md still carries the fix1 SHAs; FIX4-LOG.md is the
  authoritative record for this build (the fix agent deliberately did not
  update the KIT). The KIT should be brought current at insert time, not
  by editing it here. The pinned `text` SHA/size in the repo md/index.json
  must be updated via the normal insert/lint flow when the edition is
  (re-)inserted (new: 42,801 B, `08f95cc8…4c59`).
- The same Q48/Q124 key error persists in core-nl and the other 10 nl
  editions (core untouched by design). A sweep of those is for the
  coordinator to decide.
- The sweep found the same slash-guard drop in nl-fr and nl-zh-cn; those
  editions need the same FIX4 treatment by their own fix agents.
- `append_answers.py`'s `key.startswith("(")` test misses fullwidth `（`
  (registry entry 150). If the append script is ever re-run for this
  edition without first fixing that test, item 150 regresses to
  `（開放題，範文如下）`. Worth a one-line fix in the shared tool, for the
  coordinator to decide.

## 11. Scratch logs (independent R4 runs)

All in
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-zh-tw-r4-dec08/`:
`run-r4.log`, `registry-r4.json`, `core-reg-r4.json`,
`core-reg-r4/registry.json`, `dump-reg-r4.log`, `dump-core-reg-r4.log`,
`compare-reg-r4.log`, `freeze-baseline-r4.log`, `freeze-diff-r4.log` +
`freeze-diff-r4.json`, `adjudicate-freeze-r4.log`, `p8-extract-ed-r4.log`,
`p8-extract-core-r4.log`, `p8-compare-r4.log`, `occlusion-r4.log`,
`occlusion-selftest-r4.log`, `boxtitle-r4.log`, `boxtitle-core-r4.log`,
`spill-r4.log`, `spill-core-r4.log`, `style-r4.log`, `edge-r4.log`,
`eaten-space-r4.log`, `print-r4.txt` / `web-r4.txt` (pdftotext extracts),
`threeway-r4.log`, `check-nl-r4.log`, `p8-baseline-r4.log`,
`textmd-prefix-reconstructed.md`, `rerun/` (scratch build copy),
`core-rerun/` (scratch core build copy).
Nothing in the edition dir was modified except this report.
