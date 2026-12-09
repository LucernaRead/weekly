# Proofread round 3 — INDEPENDENT — 2026-w51-nl-zh-cn

**Independent proofread by a separately dispatched proofreader (not the
builder, not the fix agent). Built from scratch: SHAs first, then every
gate re-run, a full read of the 1,021-line text.md, all 8 cards viewed at
full size, 2× crops of the FIX2 item and both inherited items, and an
independent 150-key check. FIX2-LOG and the R2 report were used only as
a map of where to look — every conclusion below was re-derived.**

Proofread: 2026-12-09 ~02:31–02:40 UTC. Scratch (all logs/scripts/crops):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-zh-cn-r3-dec08/`
(kinsoku sweep: not applicable — zh-cn reader, no Japanese text.)

## 0. SHA verification — all 4 match exactly (FIX2 build)

| File | SHA-256 | Size |
|---|---|---|
| `2026-w51-nl-zh-cn.text.md` | `2e0e0bd35b49df7e419ea9a5fa1ebab90bf6f7bcbdc4cba614e6affcf8878155` | 42,602 B, 1,021 lines |
| `Lucerna-VOL8-nl-zh-cn.pdf` (print, SUFFIXED) | `e160e33a607d08857beee069f3c6432646d697b90c6bf01a22c4230ee024055d` | 21,735,659 B, 8 pp, 1462.5×2025 pt |
| `Lucerna-VOL8-nl-zh-cn.web.pdf` (web, DOT form) | `c52fcadbe45625bff27e6b36db6c9e50a7a87e9c42de749d9e4803a5d77a5ef8` | 1,933,864 B, 8 pp, 1462.5×2025 pt |
| `ABSTRACT.txt` | `077f5d73fb40fdb546e64b1ca75e2910e68c3538f61aac337213e28a5243371c` | 381 B |

Web filename is the DOT form `Lucerna-VOL8-nl-zh-cn.web.pdf`; no
hyphen-form web PDF exists in the edition dir. Re-verified after all
gates: SHAs unchanged (nothing in the edition dir was modified except
this report; a `__pycache__` created in the edition dir by gate-tool
imports during the run was removed again).

## 1. The FIX2 fix — VERIFIED (`José Marquês` → `José Marques`)

- `content34.py:126`: the diff against core-nl's `content34.py` is
  exactly one word — `José Marquês` → `José Marques`; the rest of the
  long darts paragraph is byte-identical (pairings, dates, sessions
  unchanged). Core-nl untouched: core's `content34.py` still reads
  `Marquês` (1×), as it should for an in-map fix. ✓
- `Marquês` is **0×** in `2026-w51-nl-zh-cn.text.md`, in
  `svg/p4-sport.svg`, and in both PDF text layers; `José Marques`
  appears exactly **1×** in each of the text.md, the P4 SVG, and each
  PDF text layer. ✓
- `text.md:445` now reads `… en Michael van Gerwen tegen José Marques
  (vrijdag 18 december, avondsessie).` ✓
- P4 SVG node is at the same coordinates as core's
  (`x=989.0 y=661.76`); only the `ê`→`e` changed, so the wrap points
  are unchanged (`tegen José Marques (vrijdag 18` is the node text in
  both). P4-feature flow end is still y=1481 (bottom 1560). ✓
- 2× crop (`scratch/qc/p4-darts-2x.png`, 300 dpi from the print PDF):
  `…tegen José Marques (vrijdag 18 december, avondsessie).` — clean,
  same wrap points, no collision with the SPEELRONDE 16 box. ✓
- Spelling re-verified against fresh live sources (2026-12-09):
  Sportradar, Sporting Life, dartsnews and livescore all list
  `Michael van Gerwen v Jose Marques`, Friday 18 December evening
  session, Alexandra Palace; freetips writes `José Marques`. The
  printed form `José Marques` matches. ✓

## 2. Untouched items — VERIFIED unchanged

- **Q105**: `content7.py:37` reads `wij + zullen: zullen horen`
  (ASCII colon, with space). P8 SVG has the ASCII form 1×, the
  fullwidth form 0×. Both PDF text layers print
  `105. zullen — wij + zullen: zullen horen`. Remaining fullwidth `：`
  (15 in text.md, 27 in the P8 SVG) are legitimate Chinese
  punctuation in the Chinese reader layer. ✓
- **Q150 appendix**: `text.md:1021` ends
  `150. ✓ 范文见本版 H 区（98 词）`. Appendix re-parsed independently:
  **150 entries, numbers 1–150 complete**. The P8 SVG's printed line
  150 was read node-by-node: `150. ✓ 范文见本版 H 区（98 词）` —
  identical to the appendix entry. (`p8.py extract` reports the key
  for 150 as the bare marker `✓`; that is the extractor's key/note
  split, not a difference — the full printed line matches the
  appendix.) Model essay re-counted: **98 words**. ✓
- **Registry vs core**: `p8.py compare` CLEAN, `keydiff=[]` (see §5);
  only Q105's note differs. ✓

## 3. Classification check — P4 boxtitle: tool-baseline artifact, NOT a defect

- My run of `boxtitle_check.py` on the edition dir (core auto-detected
  as baseline): **0 DEFECT, 1 OBSERVE** —
  `P4 [TITLE] observe over=+40.5px (right) … inherited from core (+40.5px)`.
- Running the same tool on core-nl itself gives the identical item as
  **`1 DEFECT, 0 OBSERVE`** (`core title overflows its box`, same
  +40.5 px). The label changes only with whether a core baseline is
  supplied. ✓
- Geometry verified byte-identical to core: the P4 SVG node
  (`text x=1461.5 y=684.9 font-size=24 weight=700`,
  `SPEELRONDE 16: NOG ONBEKEND`) and its box
  (`rect x=1439.5 y=642.9 w=422.5 h=577.0`) are identical in both
  files. ✓
- 2× crop (`scratch/qc/p4-boxtitle-2x.png`): the title extends past
  the cream box's right edge into blank white margin and overlaps
  nothing. ✓

## 4. Inherited adjudications — all independently verified

1. **P2 SPILL +7.77 px** — `spill_sweep.py`: 1 SPILL, 90 OBSERVE in
   the edition **and** in core-nl, the SPILL item identical in both
   (P2 box bottom 1099.8, line y=1107.5, `lijnnummers IC, ICD en S.`).
   2× crop (`scratch/qc/p2-spill-2x.png`): the line sits below the box
   on plain white paper, fully legible, overlaps nothing; the EN JIJ?
   box starts well below with a clear gap. Inherited, non-blocking. ✓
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
  itself was never written): exit 0, **TOTAL 150**, zero `!!`, all
  flow ends inside their bottoms (tightest: P6-main y=1544/1560,
  P1-quiz y=2521/2560, P4-feature y=1481/1560). All 8 regenerated SVGs
  **byte-identical** to the edition SVGs. No render was run in this
  round (not in the gate list); the render lock was held throughout by
  a live holder (`fix-nl-ja-r4-dec08`, pid 2229, verified alive), and
  no lock was claimed or touched. ✓
- **freeze baseline** (core re-render in scratch copy): **8/8 SVGs
  byte-identical**, shipped core SVGs unchanged. ✓
- **freeze diff `--strict-cjk`**: exit 1, **expected** for a zh-cn
  reader. Added CJK **144 = 18/page × 8**, every one traced in
  `freeze-diff-r3.json`: per page exactly the added strings `LUCERNA `
  + `荷兰语周刊　正文荷兰语　讲解简体中文` and the removed string
  `LUCERNA DUTCH WEEKLY` (the footer map rule). Added Latin **10**
  (was 9 in R2): the +1 is exactly the renamed P4 node — page 4 added
  `tegen José Marques (vrijdag 18`, removed
  `tegen José Marquês (vrijdag 18`. Page 8's extra Latin string is
  the unchanged Q105 merge. **0 unexplained.** ✓
- **p8 extract**: edition **150/150**, core 150/150.
  **p8 compare: CLEAN**, `missing=[] extra_count=0 uncertain=[]
  keydiff=[]`. ✓
- **occlusion_audit.py** (real run): selftest OK (all 6 planted classes
  fired, clean controls silent); **0 flags, NEW vs core: 0**. ✓
- **boxtitle_check.py**: **0 DEFECT, 1 OBSERVE** (see §3); core-nl
  itself: 1 DEFECT, 0 OBSERVE, same item. ✓
- **spill_sweep.py**: **1 SPILL, 90 OBSERVE** in the edition and
  identically in core-nl (see §4.1). ✓
- **pdftotext print vs web**: **byte-identical** (113,174 B each).
  `荷兰语周报` 9× in both; no `DUTCH WEEKLY` in either. ✓
- **D2 eaten-space scan** (my own script, `my_checks_r3.py`): **324
  intended Latin↔CJK spaces, 324 kept, 0 EATEN, 0 UNALIGNED** on both
  print and web. ✓
- **P8 baseline** (real PDF span origins, PyMuPDF): last content
  baseline **y_svg 2551.30** (`115. A — … 日星期六开始`), ≤2560
  (8.70 px clearance); footer baseline **2624.00**; gap 72.70 px.
  Answer-region min font 10.125 pt. ✓
- **style_check.py**: exit 0. P8 min font 10.12 pt; paper #fbfaf6
  present; VOL.4/VOL.5 counts 0; badges 144, 0 mismatches,
  Latin-only. (`fills outside palette` lists chart/photo colours only
  — informational, exit 0.) ✓
- **pdf_edge_scan.py**: exit 0. **8 pages, 0 TOUCH, 0 NEAR**. ✓

## 6. My own full 150-key token-aware check (independent of check_nl.py)

Written from scratch (`my_checks_r3.py`, `my_mc_r3.py`): registry keys
checked against the article pool (text.md pp.1–8 + P8 stems).

- **144 strict token PASS** (every content token of the key occurs in
  the article pool), **0 MISS**. The 144 include the 58 MC letter keys,
  7 判断对错 keys and 8 词汇配对 keys (verified one by one in the
  read-through against the article text; see MC grounding below).
- **6 non-pass, each adjudicated with evidence re-verified
  mechanically**:
  - Q39–Q42 perfectum forms (`heeft geschreven`, `heeft gewerkt`,
    `heeft gestaan`, `hebben meegezongen`): the stems supply the
    infinitives (`schrijven`/`werken`/`staan`/`zingen`, all in the
    pool) and the perfectum is the taught form; Q42's subject
    `Veel kinderen` is plural → `hebben`. ✓
  - Q46 `1981` (2000−19), computed. ✓
  - Q59 `scoorde`: stem supplies infinitive `scoren` (in pool);
    past tense, singular subject `Tolu Arokodare` → `scoorde`. ✓
- **58 MC letter keys** (单选 45 + 完形单选 13) mechanically grounded:
  all 58 option groups parsed from text.md in document order, mapped
  1:1 to registry MC keys; for each, the selected option's text tokens
  were checked against the pool — **0 problems**. ✓
- **1 EXEMPT**: Q150 (marker key; the printed line and the appendix
  entry are identical — see §2).
- Total: 144 strict + 6 adjudicated (of which 1 computed) + 1 exempt
  marker counted inside the 144 = **150. 0 uncertain, 0 miss.**
  (Counting note: the 6 non-pass are the only keys outside the strict
  pass; Q150's `✓` token passes strictly, and its full pointer text is
  verified in §2.)

Cross-checks: gloss headwords all occur; P7 ZINNEN VAN DE WEEK 8/8
quotes verbatim, each occurring exactly 2× (cited page + P7); P6 chart
bars 41/29/18/12 sum to 100; P4 table 35+…+26, top–bottom spread
35−26 = 9 (`negen punten verschil`); Tweede Kamer vote 76+74 = 150;
numbering continuous 1–150 with per-page counts 10/18/18/18/18/18/12/38.

## 7. Full read — text.md (1,021 lines) + all 8 cards viewed

- All 8 cards viewed at full size: P1 masthead/headline/lead/agenda/
  contents/word/photo/quiz; P2 feature/photo/boxes/exercises A–D;
  P3 feature/photo/TOP 2000 box/exercises; P4 feature/1912 photo/
  SPEELRONDE 16 box/exercises (darts paragraph now reads
  `José Marques`); P5 feature/boxes/island photo/exercises; P6
  feature/chart/cyclists photo/exercises; P7 A2/B1/B2
  columns/clinic/HET WOORD/letters/books photo/8 quotes/VOLGENDE WEEK;
  P8 test A–H/pen photo/ANTWOORDEN keys. **No overflow, overlap,
  truncation, orphan or wrong image** beyond the two inherited items
  in §4. 2× crops verified P4 darts sentence, P2 spill, P4 boxtitle,
  and the P8 photo→ANTWOORDEN gap (clean gap, rule +
  `每题附一句中文简析　带✓的为范文题`). ✓
- Dates/weekdays re-verified with `date -d` (Europe/Amsterdam): Mon
  14 Dec, Tue 15 Dec, Wed 16 Dec, Thu 17 Dec, Fri 18 Dec, Sat 19 Dec,
  Sun 20 Dec, Sun 13 Dec, Mon 7 Dec, Thu 24 Dec, Fri 4 Dec, Wed 2 Dec,
  Tue 1 Dec, Fri 20 Nov, Mon 23 Nov, Sun 6 Dec, Fri 11 Dec, Sat 12 Dec,
  Sun 3 Jan 2027, Mon 4 Jan 2027, Sun 28 Feb 2027, Wed 1 Sep 2027,
  Wed 30 Dec, Sun 27 Dec, Mon 30 Nov — all as printed. 20 Dec 2026 is
  the 4th Sunday of Advent (29 Nov, 6, 13, 20 Dec). ✓
- External facts spot-checked against fresh live sources (search,
  2026-12-09): van Gerwen–Marques Fri 18 Dec evening (see §1);
  Jeroen Kramer **21 years** at the Sinterklaasjournaal (Dutch Times
  headline "after 21 years"; AD "na bijna 21 jaar"), stopped Fri
  4 Dec, age 70, three Sinterklazen, "Adios", "pepernoten-pensioen"
  (Merel Westrik) — P3's "ruim twintig jaar" and P7's "na 21 jaar"
  are both consistent with the record. The R2-verified facts (Jílek
  12:23.47, Oxford `slopaganda` 1 Dec, Bohemian Rhapsody 22nd time in
  2025 / 28th edition, AZ–PSV 1–2, darts 18 Dutch / 11 Dec–3 Jan)
  were re-read against the text and stand; no new fact was found
  wanting. The 2026 top 10 (announced Mon 7 Dec after press time) is
  correctly carried as TO-FILL to VOL.9, not printed as fact.
  *A Christmas Carol* 19 Dec 1843 / written in six weeks is long-
  established. ✓
- ABSTRACT.txt: 381 B, one line, no ASCII double quotes, Simplified
  Chinese, real topics (Buma 17 Dec / 15 Jan, Top 2000 14 Dec, MD17,
  Serious Request Arnhem, fatbike 14, Belastingplan 15 Dec) + A2–B2 +
  150 exercises. ✓
- No internal labels / week numbers / language codes inside the printed
  content (the .text.md slug line is outside the printed pages).

## 8. Issues

None.

## 9. Notes (not issues)

- The render lock was held throughout this round by a live holder
  (`fix-nl-ja-r4-dec08`, pid 2229, verified alive at round start); no
  render was needed, so no lock was claimed, and the lock directory
  was left exactly as found.
- `tools/render.lock.d/` exists in this round (it was missing at the
  start of R2); no action taken on it.
- A `__pycache__` created in the edition dir by gate-tool imports
  during this round was removed again afterwards; the 4 SHAs were
  re-verified after removal and still match §0.

## Verdict

**Verdict: FINAL — 0 issues.**

The R2 issue (P4 `José Marquês` → `José Marques`) is fixed and verified
in the source, the text.md, the P4 SVG and both PDF text layers, with
the P4 sentence clean on a 2× crop and the freeze diff showing exactly
that one renamed node. Q105 and the Q150 appendix are verified
unchanged; all gates re-run green; my own 150-key check has 0 miss;
all 8 cards viewed; all inherited items verified non-blocking; and the
boxtitle DEFECT/OBSERVE difference is confirmed again as a
tool-baseline artifact (core-nl itself reports the same item as
1 DEFECT).
