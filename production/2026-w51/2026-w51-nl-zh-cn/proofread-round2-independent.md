# Proofread round 2 — INDEPENDENT — 2026-w51-nl-zh-cn

**Independent proofread by a separately dispatched proofreader (not the
builder). Built from scratch: SHAs first, then every gate re-run, a full
read of the 1,021-line text.md, all 8 cards viewed at full size, 2× crops
of the inherited items, and an independent 150-key check. Builder logs
and the R1 self-round were used only as a map of where to look — every
conclusion below was re-derived.**

Proofread: 2026-12-09 ~02:00–02:30 UTC. Scratch (all logs/scripts/crops):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-zh-cn-r2-dec08/`
(kinsoku sweep: not applicable — zh-cn reader, no Japanese text.)

## 0. SHA verification — all 4 match exactly

| File | SHA-256 | Size |
|---|---|---|
| `2026-w51-nl-zh-cn.text.md` | `31293079563273a2abbb897bde9ebde29f00cb26e3cb8d02b3a00ee19931075a` | 42,603 B, 1,021 lines |
| `Lucerna-VOL8-nl-zh-cn.pdf` (print) | `5d54040892f59fe83a84bb29e6b9e9557793f3f3f2d28bb649fc46bf94e2bc77` | 21,735,712 B, 8 pp, 1462.5×2025 pt |
| `Lucerna-VOL8-nl-zh-cn.web.pdf` (web) | `1901a7412e8f58ee57a607f1d80c3d0dc9db046e3ff701058b90dfdb51a4c101` | 1,933,923 B, 8 pp, 1462.5×2025 pt |
| `ABSTRACT.txt` | `077f5d73fb40fdb546e64b1ca75e2910e68c3538f61aac337213e28a5243371c` | 381 B |

Re-verified after all gates: SHAs unchanged (nothing in the edition dir
was modified except this report; a `__pycache__` created in the edition
dir by gate-tool imports during the run was removed again).

## 1. The Q105 fix — VERIFIED

- `content7.py:37`: `b.ex("B1", "完成句子", "zullen", "wij + zullen: zullen horen", …)`
  — ASCII colon, with space. ✓
- `svg/p8-toets.svg` renders the same string; the fullwidth form
  `wij + zullen：zullen horen` is absent from the SVG. ✓
- Print PDF P8 span (PyMuPDF): `105. zullen — wij + zullen: zullen horen`
  (y_svg 2222.46). ✓
- Registry vs core: exactly **1** entry differs — Q105's note only;
  `keydiff=[]`. ✓
- Remaining fullwidth `：`: 15 in text.md, 27 in the P8 SVG — all
  legitimate Chinese punctuation in the Chinese reader layer (spot-checked
  in context); only the colon inside the Dutch fragment had to be ASCII,
  and it is. ✓

## 2. The Q150 appendix fix — VERIFIED for all 150

- `text.md:1021` (the `**第8面**` Answers line) ends
  `150. ✓ 范文见本版 H 区（98 词）`. ✓
- Appendix re-parsed independently (per-`第N面` line, split on `·`):
  **150 entries, numbers 1–150 complete, 0 mismatches vs the P8
  extracted keys** (`p8.py extract`, see §5). The F1 exporter-branch
  class is closed: no other key carries a parenthesised form. ✓
- Model essay word count re-counted from the source text: **98 words**. ✓

## 3. Classification check — P4 boxtitle: tool-threshold artifact, NOT a defect

- My run of `boxtitle_check.py` on the edition dir (core auto-detected
  as baseline): **0 DEFECT, 1 OBSERVE** —
  `P4 [TITLE] observe over=+40.5px (right) … inherited from core (+40.5px)`.
- The builder's "1 DEFECT" came from running the tool on the `build`
  copy with `core=None`: `DEFECT … no baseline; overflow is new`.
  Same +40.5 px, same title, same coordinates — the label changes only
  with whether a core baseline is supplied. Running the tool on core-nl
  itself gives the same item as `1 DEFECT` (`core title overflows its
  box`). The DEFECT/OBSERVE difference is therefore a
  **tool-threshold/baseline artifact, not a difference in the page**.
- Geometry verified byte-identical to core: the P4 SVG around the title
  is identical in both files (box `rect x=1439.5 y=642.9 w=422.5 h=577.0`,
  title `text x=1461.5 y=684.9 font-size=24 weight=700`). ✓
- 2× crop (`scratch/qc/p4-boxtitle-2x.png`): the title extends past the
  cream box's right edge into blank white margin and overlaps nothing. ✓

## 4. Inherited adjudications — all independently verified

1. **P2 SPILL +7.77 px** — `spill_sweep.py`: 1 SPILL, 90 OBSERVE in the
   edition **and** in core-nl, the SPILL item byte-identical in both
   (P2 box bottom 1099.8, line y=1107.5, `lijnnummers IC, ICD en S.`).
   The only other diffs between the two spill logs are sub-2 px x-shifts
   in OBSERVE items (font-metric noise from the footer runs). 2× crop
   (`scratch/qc/p2-spill-2x.png`): the line sits below the box on plain
   white paper, fully legible, overlaps nothing; the EN JIJ? box starts
   well below with a clear gap. Inherited, non-blocking. ✓
2. **P4 boxtitle +40.5 px** — see §3. Inherited, non-blocking. ✓
3. **5 TO-FILL deferred to VOL.9** — spot-checked unfilled: P3 top-10
   preview (`nog niet vast — je leest hem in VOL.9`), P4
   `SPEELRONDE 16: NOG ONBEKEND` box, P7 Joris example letter +
   disclosure (`nog geen echte brieven … belofte naar VOL.9`). Nothing
   filled. ✓
4. **Q46 `1981`** — arithmetic re-verified: 2000 − 19 = 1981. ✓
   **Q85 `70`** — computed: 41 + 29 = 70. ✓

## 5. Gates — all re-run from scratch (logs in scratch dir)

- **run.py** (in a scratch copy of the edition dir, so the edition dir
  itself was never written): exit 0, **TOTAL 150**, zero `!!`, all 19
  flow ends inside their bottoms (tightest: P6-main y=1544/1560,
  P1-quiz y=2521/2560). All 8 regenerated SVGs **byte-identical** to the
  edition SVGs. `render.py` was NOT re-run (not in the gate list; the
  SVGs reproduce byte-identically and the PDFs were verified by SHA,
  text layer and span measurement below). The render lock directory
  `tools/render.lock.d/` was missing at the start of this round; no
  render was needed, so no lock was claimed.
- **freeze baseline** (core re-render in scratch copy): **8/8 SVGs
  byte-identical**.
- **freeze diff `--strict-cjk`**: exit 1, **expected** for a zh-cn
  reader. Added CJK **144 = 18/page × 8**, every one traced in
  `freeze-diff-r2.json`: per page exactly the added strings `LUCERNA `
  + `荷兰语周刊　正文荷兰语　讲解简体中文` and the removed string
  `LUCERNA DUTCH WEEKLY` (the footer map rule); p8 additionally the
  Q105 run merge (added `105. zullen — wij + zullen: zullen horen`,
  removed `105. zullen — wij + zullen`, `zullen horen`, `：`).
  **0 unexplained.** Total added Latin strings 9 = 8× `LUCERNA ` + the
  p8 Q105 merge.
- **p8 extract**: edition **150/150**, core 150/150.
  **p8 compare: CLEAN**, `missing=[] extra_count=0 uncertain=[]
  keydiff=[]`.
- **occlusion_audit.py** (real run): selftest OK (all 6 planted classes
  fired, clean controls silent); **0 flags, NEW vs core: 0**.
- **boxtitle_check.py**: **0 DEFECT, 1 OBSERVE** (see §3).
- **spill_sweep.py**: **1 SPILL, 90 OBSERVE** (see §4.1).
- **pdftotext print vs web**: **byte-identical** (113,175 B each,
  stripped-whitespace md5 `69219798afbcc41d7e4cf315d8859fb2` both,
  792 non-empty lines each). `荷兰语周报` 9× in both; no
  `DUTCH WEEKLY` in either; no literal U+3000 in the text layer.
- **D2 eaten-space scan** (my own script, `my_checks.py`): align
  1.0000 on both PDFs, **324 intended Latin↔CJK spaces, 0 EATEN,
  0 UNALIGNED** (print and web identical).
- **P8 baseline** (real PDF span origins, PyMuPDF): last content
  baseline **y_svg 2551.30** (`115. A — 圣诞假期 12 月 19 日星期六开始`),
  ≤2560 (8.70 px clearance); footer baseline **2624.00**; gap
  72.70 px. Answer-region font sizes 10.125 / 10.5 pt (min 10.125 pt =
  13.50 px).

## 6. My own full 150-key token-aware check (independent of check_nl.py)

Written from scratch (`my_checks.py`, `my_mc_check.py`): registry keys
checked against the article pool (text.md pp.1–8 + P8 stems).

- **61 strict token PASS** (every content token of the key occurs in
  the article pool), **0 MISS**.
- **2 COMPUTED**: Q46 `1981` (2000−19), Q85 `70` (41+29).
- **10 ADJUDICATED**, evidence re-verified mechanically: Q31/Q122
  compound (`19` in pool), Q39–Q42 inflection (`schreef`/`werkte`/
  `stond`/`zingen` in pool), Q59/Q76/Q79 supplied infinitive
  (`scoren`/`winnen`/`delen` in pool), Q97 supplied words
  (`kabinet`/`besloot`/`december` in pool), Q138 paraphrase
  (`PSV 35` in pool).
- **58 MC letter keys** (单选 45 + 完形单选 13) mechanically grounded:
  for each, the selected option's text tokens were checked against the
  pool — 33 standard-form + 13 parenthesised-form (P8 A/G) + 12 P8
  B/C-form, **0 problems**.
- **7 判断对错** (Q61–Q64, Q80–Q82) and **8 词汇配对** (Q25–Q28,
  Q141–Q144; registry notes confirm the matched words) verified one by
  one in the read-through against the article text.
- **1 EXEMPT**: Q150 (marker key, never printed as a key).
- Total: 61 + 2 + 10 + 58 + 7 + 8 + 1 = **147 + 2 computed + 1 exempt =
  150. 0 uncertain, 0 miss.**

Cross-checks: gloss headwords all occur; P7 ZINNEN VAN DE WEEK 8/8
quotes verbatim, each occurring exactly 2× (cited page + P7); P6 chart
bars 41/29/18/12 sum to 100; P4 table 35+…+26, top–bottom spread
35−26 = 9 (`negen punten verschil`); Tweede Kamer vote 76+74 = 150.

## 7. Full read — text.md (1,021 lines) + all 8 cards viewed

- All 8 cards viewed at full size: P1 masthead/headline/lead/agenda/
  contents/word/photo/quiz; P2 feature/photo/boxes/exercises A–D;
  P3 feature/photo/TOP 2000 box/exercises; P4 feature/1912 photo/
  SPEELRONDE 16 box/exercises; P5 feature/boxes/island photo/
  exercises; P6 feature/chart/cyclists photo/exercises; P7 A2/B1/B2
  columns/clinic/HET WOORD/letters/books photo/8 quotes/VOLGENDE WEEK;
  P8 test A–H/pen photo/ANTWOORDEN keys. **No overflow, overlap,
  truncation, orphan or wrong image** beyond the two inherited items
  in §4. 2× crops verified P2 spill, P4 boxtitle, P8 photo→ANTWOORDEN
  gap (clean gap, rule + `每题附一句中文简析　带✓的为范文题`).
- Dates/weekdays re-verified with `date -d` (Europe/Amsterdam): Mon
  14 Dec, Tue 15 Dec, Wed 16 Dec, Thu 17 Dec, Fri 18 Dec, Sat 19 Dec,
  Sun 20 Dec, Sun 13 Dec, Mon 7 Dec, Thu 24 Dec, Fri 4 Dec, Wed 2 Dec,
  Tue 1 Dec, Fri 20 Nov, Mon 23 Nov, Sun 6 Dec, Fri 11 Dec, Sat 12 Dec,
  Sun 3 Jan 2027, Mon 4 Jan 2027, Sun 28 Feb 2027, Wed 1 Sep 2027,
  Wed 30 Dec, Sun 27 Dec, Mon 30 Nov — all as printed. 20 Dec 2026 is
  the 4th Sunday of Advent (29 Nov, 6, 13, 20 Dec). ✓
- External facts spot-checked against live sources (search, 2026-12-09):
  Jílek 10,000 m world record **12:23.47, 5 Dec 2026, Thialf** (Wikipedia
  / Xinhua / NOS); Oxford Word of the Year 2026 **slopaganda, announced
  Tue 1 Dec** (AP / OUP); Cambridge **human**, Collins **mogging**
  (2026 WOTY round-ups); **Bohemian Rhapsody #1 for the 22nd time in
  2025**, 2026 the **28th edition** (top2000feitjes.nl); **AZ–PSV 1–2**,
  Mijnans opener vs his old club, Meerdink 91′ equaliser, winner in the
  98th minute (NOS / Voetbal International); darts Worlds **18 Dutch**,
  **11 Dec–3 Jan**, pairings Littler–Kist, Barneveld–Hayter,
  van Gerwen–Marques, van Duijvenbode–van Staden all in the official
  draw (pubdartsmanager / PDC field list). The 2026 top 10 was announced
  Mon 7 Dec *after* press time (Bohemian Rhapsody #1 for the 23rd time)
  — correctly carried as TO-FILL to VOL.9, not printed as fact.
  *A Christmas Carol* 19 Dec 1843 / written in six weeks is long-
  established. `A Christmas Carol` line and Dickens Festijn 34th edition
  are consistent with the record (33rd in 2025).
- ABSTRACT.txt: 381 B, one line, no ASCII double quotes, Simplified
  Chinese, real topics (Buma 17 Dec / 15 Jan, Top 2000 14 Dec, MD17,
  Serious Request Arnhem, fatbike 14, Belastingplan 15 Dec) + A2–B2 +
  150 exercises. ✓
- No internal labels / week numbers / language codes inside the printed
  content (the .text.md slug line is outside the printed pages).

## 8. Issues

### Issue 1 — P4 darts paragraph misspells a player's surname: `José Marquês` should be `José Marques`

- **Location**: `content34.py:126` (frozen Dutch article text);
  `2026-w51-nl-zh-cn.text.md:445`; `svg/p4-sport.svg` (P4 feature,
  3rd column); print + web PDFs, P4. Rendered sentence:
  `Michael van Gerwen tegen José Marquês (vrijdag 18 december, avondsessie)`.
- **Evidence**: the PDC's own official field confirmation
  (tv.pdc.tv, 30 Nov 2026) lists `Jose Marques (Portugal) –
  Mediterranean Qualifier`; the full first-round draw
  (pubdartsmanager) lists `Michael van Gerwen – Jose Marques`; the
  same spelling is used by dartsnews, dartrankings, Sky Sports,
  Sportradar, NOS/morningdutch and DutchNews. The only source found
  using `Marquês` is brifing.si, an AI-news aggregator. The player's
  registered competition name is **Marques** (no circumflex). The
  pairing, date (Fri 18 Dec) and session are otherwise correct, as are
  the other two pairings in the same sentence (Barneveld–Hayter Wed 16
  Dec evening; van Duijvenbode–van Staden Thu 17 Dec afternoon).
  Inherited from core-nl (`core-nl/content34.py:126`, core text.md:881
  — identical spelling), so this is a core-layer slip that core R3
  missed, not a fan-out error. It is nevertheless printed wrong in
  *this* edition.
- **Fix suggestion**: in-map fix in this edition only, core untouched
  (per the 2026-12-08 rule: finalized-edition errors are fixed per
  edition, core not moved): change `José Marquês` → `José Marques` in
  this edition's `content34.py:126` only, re-render, re-run the gates,
  and run a fresh full independent proofread round. One character; no
  layout impact (the replacement is one glyph shorter in width terms
  only by the accent; re-verify the P4 flow end after re-render).
- **Severity**: small (one diacritic in one surname) but a real factual
  error in a person's name on a printed page — it blocks FINAL under
  the zero-issues standard.

## 9. Notes (not issues)

- The render lock directory `tools/render.lock.d/` did not exist when
  this round started; no render was run, so no lock was claimed or
  recreated. If a re-render is needed for the Issue 1 fix, the fix
  agent should verify no live holder, recreate the empty lock
  directory, and claim normally — and release by deleting only
  `owner.txt`, never the directory itself.
- `tools/render.lock.d/` absence is recorded here only so the next
  agent does not mistake it for a missing piece of this edition.

## Verdict

**Verdict: NOT FINAL — 1 issue.**

One issue only (Issue 1, P4 `José Marquês` → `José Marques`), with
location, evidence and fix above. Everything else in this round
verified clean: SHAs, Q105, Q150 appendix (150/150 vs P8), all gates
re-run green, my own 150-key check with 0 miss, all 8 cards viewed,
all inherited items verified non-blocking, and the boxtitle
DEFECT/OBSERVE difference confirmed as a tool-baseline artifact.
