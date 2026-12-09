# Independent proofread — W51 nl-ko, round 3 (FIX3 build)

Proofreader: independent R3 (fresh run, nothing taken on trust from builder / fix agent / R1 / R2).
Date: 2026-12-09 ~02:26–02:45 UTC. Edition dir: `production/2026-w51/2026-w51-nl-ko`.
Scratch (all logs/scripts/crops): `hidden_files/w51/scratch-proof-nl-ko-r3-dec08/`.
Kinsoku sweep: NOT applicable (ko reader; no Japanese line-break rules for the Korean layer).

## 1. SHA verification — all 4 match exactly

| File | SHA-256 | Bytes | Expected |
|---|---|---|---|
| `2026-w51-nl-ko.text.md` | `072993cf8ffc506c7cb2e1deb66068c61f655dc74b329947422e713fabcef711` | 57,115 (1,355 lines) | match |
| `Lucerna-VOL8.pdf` (print) | `169a4abd3b95360fecb2f6b114346518991322aa28d417f94a8e93a3a4a4f765` | 22,615,050 | match |
| `Lucerna-VOL8.web.pdf` | `28df459ed11152d5971ee701e365660f9f98398f258d4a5edf7687ee773bc37d` | 1,866,075 | match |
| `ABSTRACT.txt` | `a702550bafd10e697aa9ce3d90c6ed635715dc001a1e4873bceb9609988ea70c` | 544 (unchanged) | match |

SHAs re-verified unchanged at the end of the run. ABSTRACT.txt read: Korean single line,
VOL.8, 14–20 Dec 2026, Buma 17 Dec, advice ~15 Jan, Top 2000 full list Mon 14 Dec,
round 17 last before winter break, Serious Request Arnhem Glass House, fatbike from 14,
Senate vote Tue 15 Dec, A2–B2, 150 exercises, Korean explanations, answers p. 8.
All facts match the edition.

## 2. THE TWO FIXES — both VERIFIED FIXED

### Fix 1 — Q105 note: space after the ASCII colon
- `wij + zullen: zullen horen` in content7.py:37, text.md:1265, p8-toets.svg
  (`105. zullen — wij + zullen: zullen horen`, x=989.0, y=2222.46), both PDF text layers
  (default + `-raw`).
- P8 card 2× crop viewed (`q105-crop2-r3.png`): the note reads cleanly on one line,
  space after the colon clearly visible, aligned with Q106/Q107 (`: zal stemmen`,
  `: zal beginnen`) directly below; no overlap/truncation.
- Jammed `zullen:zullen` occurs 0× in text.md, all 8 SVGs, all `.py`, both PDF layers.
- Fullwidth colon U+FF1A: **0** in text.md, all 8 SVGs (visible + raw files), all `.py`,
  both PDF layers.

### Fix 2 — P4 darts name: `José Marques`
- `José Marques` in content34.py:126, text.md:479, p4-sport.svg (x=989.0, y=661.76),
  both PDF text layers (default + `-raw`).
- P4 card 2× crop viewed (`marques-crop2-r3.png`): `tegen José Marques (vrijdag 18
  december, avondsessie).` — no circumflex, clean lines, no reflow; the paragraph
  still ends on `december, avondsessie).` as before.
- `Marquês` occurs **0×** in text.md, all 8 SVGs, all `.py`, both PDF text layers.
  `Marques` 1× in each of text.md / P4 SVG / content34.py / both PDF layers.
- Core-nl untouched (verified: core content7.py still carries U+FF1A ×12, core
  content34.py:126 still reads `Marquês`) — the fixes are in-map, edition only, as specified.

### Diff vs FIX2 build — exactly the two fixes, nothing else
- text.md diff vs the FIX2 pre-fix copy (`scratch-fix-nl-ko-r2-dec08/text-before-fix3.md`):
  **exactly 2 lines** — line 479 (Marques) and line 1265 (colon space). Size stays 57,115 B
  (−1 B ê→e, +1 B colon space).
- SVG hashes vs FIX2: only P4 (`d6228c2a…` → `40452cb7…`) and P8 (`bf94fe51…` →
  `dd6d45e5…`) changed; P1–P3, P5–P7 byte-identical to FIX2.
- Freeze diff vs R2's FIX2 diff: page 4 differs ONLY by added `tegen José Marques
  (vrijdag 18` / removed `tegen José Marquês (vrijdag 18`; page 8 differs ONLY by the
  Q105 spaced-colon string vs the jammed-colon string. All other pages identical.

## 3. Gates re-run from scratch — all green

| Gate | Result (my own run) |
|---|---|
| `run.py` (scratch copy, never in edition dir) | rc=0, **TOTAL 150**, 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE. Flow ends identical to FIX2 (P1-headline 1408, P8-ex 884, P8-keys 2444/2560). Produced SVGs byte-identical to shipped 8/8. |
| `freeze.py baseline` (edition self-reproduction) | **8/8 SVGs byte-identical**; shipped SVGs unchanged by the run (core-integrity re-hash). |
| `freeze.py diff` core-nl vs nl-ko | rc=0; added CJK **3,660** (unchanged from FIX2), all Hangul + map chars only (verified per-char from the JSON: zero non-Hangul outside `　『』｜`); added Latin **126** — the +1 vs FIX2 is exactly the Marques string (p4 added Latin 4 → 5). |
| `p8.py extract` | noted set **150/150**. |
| `p8.py compare` vs core | **CLEAN**, missing=[], extra_count=0, uncertain=[], keydiff=**[137, 138]** (expected). |
| `occlusion_audit.py` (real run, selftest first) | selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**. |
| `boxtitle_check.py` | 39 titles, 512 body lines, **0 DEFECT, 1 OBSERVE** — P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px (inherited; see §5). |
| `spill_sweep.py` | 26 boxes, 147 candidates, **1 SPILL, 146 OBSERVE** — the SPILL is the inherited P2 item (see §5). |
| `pdftotext` print vs web | **byte-identical** (default 55,633 B each; `-raw` 54,562 B each — same sizes as FIX2, net 0: −1 B Marques, +1 B colon space). |
| D2 `eaten_space_scan.py` (corrected ED path) | print align 1.0000, **215** intended Latin↔CJK spaces, **0 EATEN**; web identical; sets identical. Cross-check with the same script pointed at nl-fr: **8** intended spaces, 0 EATEN — confirming the FIX3 note that the earlier "8" was the nl-fr count, and 215 is the genuine nl-ko count. The gate criterion (0 EATEN, align 1.0, sets identical) passes either way. |
| P8 baseline (my own script, real PDF span origins) | last content baseline y_svg **2551.30** (`115. A —`, 10.125 pt), footer 2624.00, gap 72.70; min answer font 10.125 pt; bottom check True (2551.30 ≤ 2560). Keys-region spans 637. |
| My own 150-key three-way check (`three_way_r3.py`, written fresh for R3) | **150/150 accounted** (see §3a). |
| `style_check.py` (print PDF vs svg) | pages 8; min fonts P1–P7 11.62 pt, P8 10.12 pt; paper #fbfaf6 present; VOL.4/VOL.5 count 0; badges 144, **no mismatches**; badge non-ASCII hits none. "Fills outside palette" lists the same 9 pre-existing chart/photo colours as FIX2. |
| `pdf_edge_scan.py` | 8 pages, **0 TOUCH, 0 NEAR** (min distances ≥35.3 pt). |
| Full non-ASCII scan (my own script, visible SVG `<text>` + text.md + .py) | U+FF1A **0** everywhere. Visible non-Hangul CJK: only map-allowed `　` ×117, `｜` ×1, `『』` ×1. Raw-file-only `三色蛾` ×1 in the P1 image `<title>` (pre-existing, not rendered text). The one remaining `ê` in visible text is the legitimate Dutch word `enquête`. |

### 3a. Three-way 150-key check (detail)
- (a) Registry vs core registry: **147/150** identical; diffs only Q137/Q138/Q150
  (expected: Korean translation keys + writing-task key; core Q105 note still carries
  the fullwidth colon, edition carries the fixed ASCII form — the key `zullen` itself
  is identical, so Q105 is not a diff).
- (b) Registry vs printed P8 keys (parsed from the keys region only, y > 1328):
  **149/150** exact (whitespace-insensitive); Q150 not a key line by design — it prints
  the writing prompt + model answer (`✓` treatment, as in R2). Spot: Q6 `15`, Q105
  `zullen`, Q113 `B`, Q137/Q138 match modulo SVG inter-node spacing. (An earlier
  whole-page parse showed 5 mismatches; all were parser artefacts — the `IC6.` in the
  model answer matching "6.", and exercise stems matching before answer lines. The
  keys-region parse is the correct comparison and is clean.)
- (c) Key-in-article, token-aware, body = text.md before the `## Answers` appendix:
  **142/150** directly attested. The other 8 are accounted for, none a defect:
  Q39–42 perfectum forms (`heeft geschreven/gewerkt/gestaan`, `hebben meegezongen`) —
  conjugation-derived from the infinitives given in the stems, which is the point of
  the exercise; Q46 `1981` — arithmetic (2000−19); Q59 `scoorde` — conjugation-derived
  past tense; Q138 Korean translation key — its Dutch source sentence is the P8 stem
  paraphrase whose facts match the P4 table (PSV 35 pts, top); Q150 — model answer
  present, **98 words** (run.py `model words: 98`).

## 4. Full read — text.md (1,355 lines, all read) + all 8 cards viewed

- All 150 answers cross-checked against stems/article while reading; spot results:
  chart 41+29+18+12=100 (Q87), 41+29=70 (Q85), 2000−19=1981 (Q46); perfectum
  heeft geschreven/gewerkt/gestaan, hebben meegezongen; past tense won/maakte/scoorde/reed;
  gaan + infinitive end-position (Q76–79); als-clause inversion (Q109–111); sentence
  building word order (Q97–100, Q133–136); matching keys Q25–28 and Q141–144 verified
  against the option-letter order on the page; translation keys Q137–140 match their sources.
- P8 section A stems Q113–120 re-checked against their options on the card:
  113 B (17), 114 A (15), 115 A (19), 116 A (13), 117 B (35), 118 B (15), 119 A (18),
  120 A (3) — all match the registry.
- Dates/weekdays verified with `date -d` (Europe/Amsterdam): 30 Nov Mon, 1 Dec Tue,
  2 Dec Wed, 4 Dec Fri, 5 Dec Sat, 6 Dec Sun, 7 Dec Mon, 8 Dec Tue, 11 Dec Fri,
  12–13 Dec Sat–Sun, 14 Dec Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri,
  19 Dec Sat, 20 Dec Sun, 24 Dec Thu, 3 Jan 2027 Sun, 4 Jan 2027 Mon,
  28 Feb 2027 Sun — every weekday claimed in the paper matches.
  Advent: 20 Dec 2026 is the 4th Sunday of Advent ✓. Dickens Festijn 34th edition ✓.
- Facts spot-checked against R2's live-source verification (no new facts introduced
  by FIX3 — the only text changes are the two fixes): round-15 scores, table
  PSV 35 / Ajax 32 / Feyenoord 26, Oxford Word of the Year slopaganda (1 Dec 2026).
- Korean reader layer spot-checked (glosses, bridges, notes, instructions): correct
  (e.g. minderheidskabinet=소수 내각, lijnnummer=노선 번호, zullen-bridge, als-bridge,
  Q146 note 바인란트). Weekday+date combos in Korean notes all consistent with `date -d`.
- P7 sentence-of-the-week: all 8 quotes verified verbatim against their source articles,
  page refs correct (pp. 1, 1, 2, 2, 3, 4, 5, 6). "na 21 jaar Sinterklaasjournaal"
  (P7 A2 column) is core-inherited (1× in core text) and consistent with the article's
  "ruim twintig jaar" — not a defect.
- Cards P1–P8 all viewed: no overflow, overlap, footer intrusion, or missing credit.
  Photos with credits on P1 (Binnenhof 1934), P2 (Westertoren), P3 (Amsterdam boat),
  P4 (Oranje 1912), P5 (Malaysia island), P6 (Amsterdam cyclists), P7 (bookshop),
  P8 (fountain pen). P6 chart bars match 41/29/18/12. P8 answers block ends well
  above the footer (baseline 2551.30, gap 72.70 px).

## 5. Inherited adjudications — verified independently, not overturned

1. **P2 SPILL +7.77 px** (`lijnnummers IC, ICD en S.`, box bottom 1099.8, y=1107.5):
   verified on a 2× crop AND from SVG draw order — the line sits on plain paper below
   the WIST JE DAT? box, fully legible, with a clear gap before the next box
   (`EN JIJ?`); overlaps nothing. Inherited core item, not a defect.
2. **P4 boxtitle OBSERVE +40.5 px** (`SPEELRONDE 16: NOG ONBEKEND`): viewed on the P4
   card and a 2× crop — the title extends into the blank right margin and overlaps
   nothing. Inherited, not a defect.
3. **keydiff=[137, 138]**: expected Korean translation keys (verified in §3a).
4. **5 TO-FILL items deferred to VOL.9** (KIT §TO-FILL lines 264–277: T1 Top 2000 top 10,
   T2 full list, T3 Belastingplan vote, T4 Speelronde 16 results, T5 reader letters):
   all presented in the paper as previews/promises with VOL.9 wording; no invented
   numbers; no literal `TO-FILL` string is reader-facing (0 in all 8 SVGs).
5. **Q46 `1981`** (arithmetic, 2000−19) and **Q59 `scoorde`** (conjugation-derived) —
   both keys identical in the core registry; not article-attested by design, as adjudicated.
   Same class covers Q39–Q42 (perfectum forms, §3a).
6. **Q22 note**: faithful Korean translation of the core's note; article text
   unchanged (`9,5 procent erbij in twee jaar`). Not a defect.

## 6. Notes (non-blocking, no action for this edition)

- Render lock: never claimed by this proofreader (no rendering done — run.py ran only
  on a scratch copy). Lock directory intact; at end of run the lock is held by
  `fix-nl-en-marques-dec08` (pid 7346, started 02:41:17Z) — another agent's render,
  not touched. Note: an earlier owner.txt (`fix-nl-de-r2-dec08`, pid 2032) was dead
  while a render.py was running in nl-ja — the lock was NOT treated as stale and
  nothing was removed.
- WEEKLY-KIT.md Deliverables section still carries the build-4 SHAs/sizes, and its
  prose summary (line ~75) still writes `Van Gerwen–Marquês`; the current build's
  SHAs live in FIX3-LOG.md. Production record only, not reader-facing; recorded here
  for the coordinator, not counted as an issue.
- Nothing in the edition dir was modified except this report. No git operations,
  no publish/commit/push.

**Verdict: FINAL — 0 issues.**
