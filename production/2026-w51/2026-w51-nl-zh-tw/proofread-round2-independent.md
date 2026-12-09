# Independent proofread round 2 — 2026-w51-nl-zh-tw

Independent proofreader (R2). Date: 2026-12-09. Edition: Dutch target,
Traditional Chinese reader (VOL.8). All checks re-run from scratch on the
final fix1 render; nothing taken on trust from the builder's self-proofread.
Kinsoku sweep: not applicable (zh-tw reader, no Japanese text).

## 1. SHA verification — all match exactly

| File | Size | SHA-256 | Match |
|---|---|---|---|
| `2026-w51-nl-zh-tw.text.md` | 42,601 B | `1d016efa4e8176a426db539f1bc4816355ecbd99e86cab7c4958a19730ab2f6c` | ✓ |
| `Lucerna-VOL8-nl-zh-tw.pdf` (print) | 21,796,886 B | `42a8b4f2fbe90063c52ea80ad6075c83b8fe2ad858630af141a4b57309841359` | ✓ |
| `Lucerna-VOL8-nl-zh-tw.web.pdf` (slimmed) | 937,033 B | `928c460938d9ed1974ffa009e393077c649654981062933c0fad2f5dd3d0b143` | ✓ |
| `ABSTRACT.txt` | 381 B | `0d94c8a563e464b5e17f29ac95ab63aa752a26fc7281e691499e9706c76b692a` | ✓ |

ABSTRACT.txt: Traditional Chinese, one line, no ASCII double quotes, real
topics + A2–B2 + 150 exercises. ✓

## 2. F2 — P4 darts name fix, verified from scratch

- `Marquês` 0× in text.md, content34.py, P4 SVG, and both PDF text layers;
  `José Marques` exactly 1× in each. ✓
- Core-nl untouched: `core-nl/content34.py:126` still reads `José Marquês`. ✓
- PDC official schedule (pdc.tv, "2026/27 Paddy Power World Darts
  Championship — Round One schedule confirmed", fetched 2026-12-09):
  "(6) Michael van Gerwen v Jose Marques", Friday 18 December, evening
  session; prose: "begins his quest … against Portugal's Jose Marques".
  Corroborated by Sky Sports, livescore, dartsnews, sportradar (all
  "Jose Marques"). The fix is correct. (One minor schedule site,
  dartcloudapp.de, uses the circumflex form; the PDC's own page decides it.)
- Other two ties check out against the same PDC page: van Barneveld v
  Hayter, Wed 16 Dec evening session; van Duijvenbode v Rudie van Staden,
  Thu 17 Dec afternoon session. Opener Littler v Kist, Fri 11 Dec evening,
  confirmed. "18 Nederlanders" confirmed (Morning Dutch headline: record
  18 Dutch players).
- Blast radius verified independently: reverting the name in a scratch copy
  and re-running run.py changes ONLY `p4-sport.svg` (7/8 identical).
  P4 SVG text-run diff vs core: Dutch text identical except the one name
  run (`tegen José Marquês (vrijdag 18` → `tegen José Marques (vrijdag 18`);
  all other diffs are the S→T conversion + footer. No reflow.
- Pre-fix reconstruction: shipped text.md with the name reverted is
  42,602 B, SHA `6c76312f37c3bdc733fd67b1ad86e34dec255f9d0717f58938b963ae440a42e2`
  — exactly the KIT's pre-fix SHA — and differs from shipped in exactly
  one line (line 445). ✓

## 3. Resume-build / dead-builder state, verified independently

- run.py re-run on a scratch copy of the edition sources: TOTAL 150
  (A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38; types
  完成句子 64 / 單選 45 / 詞彙配對 8 / 判斷對錯 7 / 造句 8 /
  完形單選 13 / 翻譯 4 / 寫作 1; model essay 98 words), ALL DONE,
  0 `!!` overflow markers; all 19 flow ends match the KIT values.
- All 8 SVGs byte-identical to shipped; registry re-dumped from the
  scratch copy is byte-identical to shipped `registry.json`. ✓
- Core registry dumped fresh from core-nl (150 entries); registry compare:
  page diffs [], level diffs [], type diffs [], keydiff [137, 138, 150]
  only — the three Chinese keys converted Simplified → Traditional
  (布马→布馬, 领跑→領跑, 开放题→開放題). PASS. ✓
- Render lock: held during this round by a LIVE fix-nl-ru render
  (owner.txt `fix-nl-ru-marques-dec08`, pid 10671, render.py running).
  I did not touch the lock and did not run render.py (not needed: run.py
  on a scratch copy needs no lock).

## 4. Gates re-run from scratch (all on the final fix1 render)

- `freeze.py baseline` (core re-render): **8/8 SVGs byte-identical**;
  shipped core SVGs unchanged by the run. ✓
- `freeze.py diff --strict-cjk`: exit 1, expected for a zh-tw reader
  edition. TOTAL added CJK 996, added Latin strings 10. My own
  adjudication (fresh script, map.json 255 rules): **0 unexplained added,
  0 unexplained removed; Latin pattern exactly 8× footer `LUCERNA ` run
  split + Q105 merged run (`105. zullen — wij + zullen: zullen horen`)
  + P4 name-fix run (`tegen José Marques (vrijdag 18`, p4). PASS. ✓
- `p8.py extract`: core 150/150, edition 150/150. `p8.py compare`:
  **CLEAN**, missing=[] extra_count=0 uncertain=[] keydiff=[137, 138]. ✓
  (Q150 key does not print — it is the marker key; consistent with the
  registry keydiff [137, 138, 150].)
- `occlusion_audit.py` (real run, selftest OK — all 6 planted classes
  fired, clean controls silent): **0 flags, NEW vs core: 0**. ✓
- `boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** — P4
  `SPEELRONDE 16: NOG ONBEKEND` +40.5 px right, inherited from core
  (core-nl run itself: same title, same +40.5 px). Extends into blank
  margin, overlaps nothing (confirmed on the P4 card). ✓
- `spill_sweep.py`: **1 SPILL, 90 OBSERVE** — the SPILL is the P2
  facts-box last line `lijnnummers IC, ICD en S.`, +7.77 px below the box
  bottom, identical coordinates in core-nl (core run: same 1 SPILL /
  90 OBSERVE). Lands on plain white paper, overlaps nothing (confirmed
  on the P2 card). ✓
- `style_check.py` (print PDF + svg/): exit 0. Badges 144 total
  (A2 44 / B1 71 / B2 29), per page 10/15/18/18/18/18/12/35, **no
  mismatches**, badge non-ASCII none; min font P1–P7 11.62 pt,
  P8 10.12 pt; paper #fbfaf6 present; fills-outside-palette list
  identical to core's run. ✓
- `pdf_edge_scan.py`: **8 pages, 0 TOUCH, 0 NEAR**. ✓
- `pdftotext -layout` print vs web: **byte-identical** (113,174 bytes
  each). Web PDF: 8 images, all DCTDecode (slimmed ✓); print PDF:
  8 images, all FlateDecode (not slimmed ✓). `José Marques` 1× in both
  text layers, `Marquês` 0×, `DUTCH WEEKLY` 0×. ✓
- D2 eaten-space scan (my own argv-driven copy of the corrected script,
  no hardcoded sibling path): **print 0 EATEN, web 0 EATEN, align ratio
  1.0000, intended Latin↔CJK spaces 324, sets identical**. ✓
- P8 baseline (real PDF span origins, PyMuPDF): last content baseline
  y_svg 2551.30 (`115. A — 聖誕假期12月19日星期六開始`), footer baseline
  y_svg 2624.00, gap 72.70 px; 842 spans on p8; keys region 626 spans;
  min answer size 10.125 pt. ✓ (Flow cursor 2444 understates it, same
  pattern as nl-zh-cn.)

## 5. Key-in-article check (own, token-aware + full manual re-verification)

- Re-ran the builder's `check_nl.py` from my scratch copy against the
  final files: **PASS 137 / MISS 0 / COMPUTED 2 (Q46 `1981` = 2000−19,
  Q85 `70` = 41+29) / ADJUDICATED 10 / EXEMPT [150] / UNCERTAIN 0**.
  Gloss headwords 35/35 occur; P7 quotes 8/8 verbatim on cited page + P7
  with Chinese translation; P6 chart bars [164, 116, 72, 48] for 41/29/18/12.
- My own independent key check (substring-normalised, 150 keys): 140
  strict PASS; the remaining 10 all have verified grounding
  (Q39–Q42 perfectum inflections, Q46 computed, Q59 past-tense inflection,
  Q76/Q79 infinitives supplied in stems, Q97 supplied words,
  Q137/Q138/Q140 translation keys with Dutch sources on P1/P4/P2/P6,
  Q150 exempt marker). The 10 adjudicated keys' evidence verified
  individually — see §6 for the one exception (Q48/Q124, which is NOT
  among the adjudicated ten and is a real wrong key, not a grounding gap).
- Cross-page grounded Q32 (Deventer only on P2), Q33 (`ruim twintig jaar`
  on P3), Q45 (`34e editie` on P2), Q77 (`kijken` in stem) — all verified.
- All 150 answers manually re-checked against their stems/articles:
  P1 quiz, P2–P7 exercises, P8 A–H, matching exercises (Q25–28 a/b/c/d,
  Q141–144 a/b/c/d), chart arithmetic (41+29+18+12=100; 41+29=70),
  perfectum forms, als-sentences, Q105 merged run with ASCII colon.
  Everything checks out EXCEPT Issue 1 below.
- Note: the KIT's prose lists "Q138 paraphrase" among the adjudicated
  ten, but the tool log counts Q138 in the 137 strict PASS (its tokens
  PSV/35 occur in the article) and the actual adjudicated ten are
  Q31, Q39, Q40, Q41, Q42, Q59, Q76, Q79, Q97, Q122. A prose looseness
  in the KIT, not a content defect; Q138's translation
  (`PSV 以 35 分領跑` for "PSV staat bovenaan met 35 punten") is correct
  either way.

## 6. Full read + fact checks

- Read all of `2026-w51-nl-zh-tw.text.md` (1020 lines) end to end.
- Weekdays verified with `date -d` (Europe/Amsterdam): Fri 20 Nov, Mon 23
  Nov, Mon 30 Nov, Tue 1 Dec, Wed 2 Dec, Fri 4 Dec, Sun 6 Dec, Mon 7 Dec,
  Tue 8 Dec, Fri 11 Dec, Sat 12 Dec, Sun 13 Dec, Mon 14 Dec, Tue 15 Dec,
  Wed 16 Dec, Thu 17 Dec, Fri 18 Dec, Sat 19 Dec, Sun 20 Dec, Thu 24 Dec
  2026; Sun 29 Nov (1st Advent), Sun 20 Dec (4th Advent — Advent Sundays
  29 Nov, 6, 13, 20 Dec ✓); Sun 3 Jan, Mon 4 Jan 2027, Sun 28 Feb 2027 —
  all match the edition's claims. ✓
- Dickens Festijn verified against multiple sources: 34e editie, Sat 12 +
  Sun 13 Dec 2026, 10:00–17:00, Bergkwartier, 950+ personages, €7.50
  online / €9 door, kids ≤7 free, time slots new in 2026 — all match. ✓
- Top 2000: "Bohemian Rhapsody voor de 22e keer bovenaan" (2025) verified
  (Wikipedia, Ziggo, top2000feitjes: 22nd time in 2025, 27th edition). ✓
- Jeroen Kramer verified: 70, stopped Fri 4 Dec 2026 after 20+/21 years,
  "Het is mooi geweest", "Adios", three Sinterklazen (Bram van der Vlugt,
  Stefan de Walle, Gijs Naber), Merel Westrik presenter, now music. ✓
- A Christmas Carol published 19 Dec 1843, written in six weeks — matches
  the edition. ✓
- Internal arithmetic: PSV 35 / Ajax 32 / Twente 30 / Heerenveen 30 /
  AZ 27 / Feyenoord 26, "zes clubs, negen punten verschil" (35−26=9) ✓;
  Belastingplan Tweede Kamer 76–74 = 150 ✓; chart sums to 100 ✓.
- TO-FILL all present as TO-FILL, none silently filled: Top 2000 top 10
  ("nog niet vast — je leest hem in VOL.9", P3), full list Mon 14 Dec
  (preview, result to VOL.9), Belastingplan vote Tue 15 Dec (preview
  P1/P6, result to VOL.9), MD16 results (`SPEELRONDE 16: NOG ONBEKEND`,
  "De uitslagen lees je in VOL.9"), reader letters (editor's example from
  Joris + disclosure + VOL.9 promise, P7), Christmas holidays Sat 19 Dec–
  Sun 3 Jan (P1/P2). ✓
- Traditional vs Simplified: **zero leakage**. All 231 changed map rules
  have 0 old-side strings remaining in text.md, SVGs, or the print text
  layer. The only old-side strings still present are 4 identity rules
  (old == new): `2. Zwaar gewicht（重量大）`, the Dutch masthead tagline,
  `填空`, `造句` — all script-neutral, identical in both systems.
  Simplified-only character probe: 0 hits.
- Fullwidth colons: exactly 15 in text.md, all legitimate Chinese
  punctuation inside Chinese prose (section glosses, word glosses,
  `（12 月 17 日：…）` parentheticals, P7 clinic colons before Dutch
  examples, golden-sentence translations). Zero fullwidth colons inside
  any Dutch fragment. Q105 prints ASCII colon (`wij + zullen: zullen
  horen`). ✓
- P7 golden sentences: 8/8 verbatim from this issue with correct page
  attributions (P1×2, P2×2, P3, P4, P5, P6) and Chinese translations;
  BRIEVEN VAN LEZERS letter is the labelled editor's example, in-column,
  tight to the quote. ✓
- P6 chart disclaimer "OEFENDATA — verzonnen cijfers" present in Dutch
  and Chinese. ✓
- No internal labels / week numbers / language codes inside the printed
  pages. Footer reads `De Lucerna 荷蘭語週報 VOL.8 LUCERNA 荷蘭語週刊
  正文荷蘭語 講解繁體中文`. ✓

## 7. Issues

### Issue 1 — Q48 (P4) and Q124 (P8-B) answer keys are wrong: `A` should be `B`

- **Location:** `content34.py` Q48 stem (P4, section A) + `content8.py`
  Q124 stem (P8, section B); `registry.json` Q48/Q124 keys; printed
  answers `48. A` (P4 answers, P8 `– PAGINA 4 –`) and `124. A`
  (P8 `– PAGINA 8 –`); `2026-w51-nl-zh-tw.text.md` Answers appendix
  (`48. A`, `124. A`).
- **Evidence:** The article states the result in standard home-first
  notation: "Feyenoord verloor verrassend met **1–0** bij hekkensluiter
  Willem II." (P4, also in the P4 SVG text runs.) The question is a
  near-verbatim quote of that sentence with the score blanked:
  "Feyenoord verloor bij Willem II met... A. 0–1 · B. 1–0 · C. 1–1".
  The blank must be filled with what the article says: **B (1–0)**.
  The key says **A (0–1)** — under standard Dutch home-first notation,
  "0–1" at Willem II would mean Willem II 0 – Feyenoord 1, i.e. a
  Feyenoord *win*, flatly contradicting "verloor".
  - The inconsistency is provable inside the edition alone: the sibling
    question Q47 ("PSV won bij AZ met...") is keyed **B (1–2)**,
    following the article's literal home-first score
    ("PSV won … bij AZ: 1–2"). Q49 is likewise keyed literally
    ("Ajax won met 4–0", key B). No single score notation makes both
    Q47's key (B) and Q48's key (A) right — Q48 is the odd one out.
  - The registry notes show the writer's mental model
    (`費耶諾德客場 0–1 負於威廉二世`, subject-first), but the Dutch text
    the writer themself wrote uses home-first notation in both the
    article and Q47. A learner who reads the article carefully and
    answers B is marked wrong.
- **Scope:** core-inherited (core-nl registry Q48/Q124 are also `A`;
  freeze diff shows no Dutch-text change on P4 except F2), so the core
  carries the same error — but this edition prints the wrong key to
  learners twice (P4 exercise + P8 repeat), and the core's FINAL does
  not make it right. Same class of in-map correction as F2.
- **Fix suggestion:** change keys Q48 and Q124 from `A` to `B` in-map
  (content34.py Q48 + content8.py Q124), and update the two registry
  notes from `費耶諾德客場 0–1 負於威廉二世` to
  `費耶諾德客場 1–0 負於威廉二世` so the printed answers match the Dutch
  option; then re-run run.py, re-render, re-gate, and re-proofread the
  affected pages (P4, P8) from scratch. Do NOT touch core-nl; if the
  core is ever re-cut, the same two-key fix applies there.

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
  prints `José Marques` with unchanged line breaks. The inherited
  boxtitle overflow (`SPEELRONDE 16: NOG ONBEKEND`, +40.5 px) extends
  into the blank right margin, overlapping nothing.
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
  (The printed answers carry the Issue 1 wrong keys `48. A` / `124. A`.)

## 9. Scratch logs (independent R2 runs)

All in
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-zh-tw-r2-dec08/`:
`run-r2.log`, `registry-r2.json`, `compare-reg-r2.log`,
`freeze-baseline-r2.log`, `freeze-diff-r2.log` + `freeze-diff-r2.json`,
`adjudicate-freeze-r2.log`, `p8-extract-ed-r2.log`,
`p8-extract-core-r2.log`, `p8-compare-r2.log`, `occlusion-r2.log`,
`boxtitle-r2.log`, `boxtitle-core-r2.log`, `spill-r2.log`,
`spill-core-r2.log`, `style-r2.log`, `style-core-r2.log`,
`edge-r2.log`, `eaten-space-r2.log`, `p8-baseline-r2.log`,
`check-nl-r2.log`, `keycheck-r2.log`, `leakage-r2.log`,
`print.txt` / `web.txt` (pdftotext extracts). Nothing in the edition
dir was modified except this report.

**Verdict: NOT FINAL — 1 issue.**
