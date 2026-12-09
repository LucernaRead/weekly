# Proofread round 1 — SELF — 2026-w51-nl-zh-cn

**This is a SELF proofread by the fan-out builder, NOT an independent
proofreading round and NOT a FINAL certification.** The independent
proofreader is dispatched separately by the coordinator. Core-nl is
FINAL (proofread-round3, 0 issues); this round checks the fan-out
layer only — the map, the build, the render, and the reader-facing
surfaces — against the frozen core.

Build: 2026-12-08/09. Proofread: 2026-12-09 (after render 01:53 UTC).
Files checked: `2026-w51-nl-zh-cn.text.md` (full read, P1–P8 +
Answers), `registry.json`, all 8 cards (`cards/*.png`, full size),
2x crops of the P2 spill line / P4 boxtitle / P8 photo–rule gap,
print + web PDFs (`pdftotext -layout`), all gate logs in scratch.

## Verdict: CLEAN

No new findings. The only observations are the two inherited core
items (P2 spill, P4 boxtitle), both verified on 2x crops and both
non-blocking per dispatch. One defect found during the round (F1,
Answers appendix Q150) was fixed and re-validated before this report.

## What was checked

### 1. Full read-through of the exported .text.md (P1–P8 + Answers)

- All 8 pages read end-to-end (491 items, 1021 lines). No content
  findings: facts/dates match core (4th Advent Sun 20 Dec 2026;
  P6 chart sums 41+29+18+12=100; Q85 key 70=41+29; Q46 key 1981=
  2000−19; Top 2000 28th edition; Belastingplan vote Tue 15 Dec;
  MD16 results TO-FILL; MD17 Fri 18–Sun 20 Dec).
- All 34 section heads present; all band/box titles present.
- Answers appendix: 150 entries, --validate OK. Q137/Q138 keys stay
  Chinese (correct for a zh-cn reader); Q105 key reads
  "zullen – wij + zullen: zullen horen" (ASCII colon, F0 fix).
- F1 (fixed): the appendix originally rendered Q150 as
  "150. （开放题，范文如下）" while the printed P8 says
  "150. ✓ 范文见本版 H 区（98 词）". Cause: append_answers.py
  decided the ✓ form by `key.startswith("(")` (ASCII) while this
  edition's Q150 key uses fullwidth `（`. Fixed in the scratch copy
  (type == "写作" mirrors the print path), appendix stripped and
  re-attached, --validate OK; entry now byte-matches the printed key.
  No other key was affected (only Q150 has a parenthesised key).

### 2. Full 150-key check (check_nl.py, adapted for zh-cn)

- **CHECKS: PASS** — 137 PASS, 0 MISS, 2 COMPUTED (Q46 `1981`,
  Q85 `70`), 10 ADJUDICATED (evidence mechanically verified:
  Q31/Q122 compound, Q39/Q40/Q41/Q42 inflection, Q59/Q76/Q79
  supplied infinitive, Q97 supplied words, Q138 paraphrase),
  EXEMPT [150], 0 UNCERTAIN.
- Gloss headwords 35/35 occur; P7 quotes 8/8 verbatim (Dutch on
  cited page + P7, count 2; Chinese translation on P7); P6 chart
  bars [164.0, 116.0, 72.0, 48.0] PASS; cross-page grounded
  Q32/Q33/Q45/Q77.
- run.py: TOTAL 150, zero `!!`; all 19 flow ends byte-identical to
  core. Registry vs core: page/level/type diffs [], keydiff [] —
  only Q105's note differs (F0).

### 3. Gates

- freeze baseline: 8/8 SVGs byte-identical.
- freeze diff --strict-cjk: exit 1 (expected for a zh-cn-reader
  edition). Added CJK 144 = 18/page × 8, all tracing to the single
  footer map rule (`LUCERNA ` + `荷兰语周刊　正文荷兰语　讲解简体中文`,
  removed `LUCERNA DUTCH WEEKLY`; p8 additionally the Q105 run
  merge). 0 unexplained.
- p8 extract: 150/150 core and edition. p8 compare: CLEAN,
  missing=[] extra_count=0 uncertain=[] keydiff=[].
- occlusion_audit (real run, not --selftest): 0 flags, NEW vs core: 0.
- boxtitle_check: 1 DEFECT, 0 OBSERVE — P4 "SPEELRONDE 16: NOG
  ONBEKEND" +40.5 px (inherited; core-nl itself: same title, same
  +40.5 px).
- spill_sweep: 1 SPILL, 90 OBSERVE — P2 facts-box last line
  "lijnnummers IC, ICD en S." +7.77 px (inherited; core-nl:
  identical coordinates).
- Text layer: print vs web byte-identical (113,175 bytes each;
  stripped md5 69219798afbcc41d7e4cf315d8859fb2 both; 792 non-empty
  lines each); "荷兰语周报" 9× in both; no "DUTCH WEEKLY"; no
  literal U+3000. Both PDFs 8 pages, 1462.5×2025 pt.
- Eaten-space scan (D2): print 0 EATEN, web 0 EATEN, sets
  identical, align ratio 1.0000, 324 intended Latin↔CJK spaces.
- P8 baseline (real PDF span origins): last content baseline
  y_svg=2551.30 px ('115. A —'), ≤2560; footer baseline 2624.00 px;
  gap 72.70 px. Answer font min 10.125 pt = 13.50 px.

### 4. Visual proofread — all 8 cards viewed at full size

- P1: masthead, headline, lead, DE WEEK IN CIJFERS box, agenda,
  contents, word of the week, Binnenhof photo + caption, WAT IS DE
  RAAD VAN STATE?, IN HET KORT, BLIKSEMQUIZ — all clean. New footer
  "De Lucerna　荷兰语周报 VOL.8　LUCERNA 荷兰语周刊　正文荷兰语　讲解简体中文"
  renders correctly; measured end x≈748, no collision with the
  right page line (starts ~1757).
- P2: feature, Westertoren photo + caption, WIST JE DAT box,
  ZO ONTHOUD JE HET box + gloss, EN JIJ? box, KERSTVAKANTIE IN VIER
  WOORDEN 4 cards, exercises A–D — all clean. Spill line verified
  on 2x crop (see below).
- P3: feature, boat photo + caption, TOP 2000 IN CIJFERS box, gloss,
  exercises A–D — all clean. B word list "lijst · lichtkunstwerken ·
  tijdslot · afscheid · stembus" whole on one line (no orphan).
- P4: feature, 1912 team photo + caption, SPEELRONDE 16 box, gloss,
  exercises A–D — all clean. Boxtitle verified on 2x crop (see below).
  B word list "speelronde · stand · hekkensluiter · blessuretijd ·
  winterstop" wraps to 2 lines, whole in-column.
- P5: feature, ZO DOE JE MEE box, gloss, JONGEREN IN CIJFERS box,
  EN JIJ? box, island photo + caption, exercises A–D — all clean.
  B word list wraps with "overleven" on line 2 — whole, in-column.
- P6: feature, DE GRAFIEK chart (bars 41/29/18/12), cyclists photo +
  caption, DE FATBIKE IN DRIE KENMERKEN box, gloss, exercises A–D —
  all clean. C word list wraps to 2 lines, whole in-column.
- P7: A2/B1/B2 columns, PAS OP clinic (3 errors), HET WOORD,
  BRIEVEN VAN LEZERS (Joris example + disclosures), books photo +
  caption, ZINNEN VAN DE WEEK (8 quotes, each in-column with Chinese
  translation + Pagina ref), VOLGENDE WEEK strip — all clean. Q105
  visible in the B1 column ("Maandag ___ (zullen) we de hele Top
  2000-lijst horen.").
- P8: test sections A–H, pen photo + caption, ANTWOORDEN keys (all
  150, incl. "105. zullen – wij + zullen: zullen horen" and
  "150. ✓ 范文见本版 H 区（98 词）") — all clean. Photo/ANTWOORDEN
  gap verified on 2x crop (see below).

### 5. 2x crop verification (qc/*.png in scratch)

- P2 spill: "lijnnummers IC, ICD en S." sits just below the WIST JE
  DAT box's bottom edge, on plain white paper, fully legible, and
  overlaps nothing (the EN JIJ? box starts well below with a clear
  gap). Inherited from core; non-blocking.
- P4 boxtitle: "SPEELRONDE 16: NOG ONBEKEND" extends past the cream
  box's right edge into blank margin; overlaps nothing. Inherited
  from core; non-blocking.
- P8 photo/rule: photo caption + credit end, then a clean gap, then
  the ANTWOORDEN rule with "每题附一句中文简析　带✓的为范文题". Clean.

## Inherited items (not defects, not fixed)

- P2 facts-box spill +7.77 px (above).
- P4 boxtitle +40.5 px (above).
- 5 TO-FILL items deferred to VOL.9 (see WEEKLY-KIT.md).

## Files (SHA-256)

- Text `2026-w51-nl-zh-cn.text.md` (42,603 B):
  `31293079563273a2abbb897bde9ebde29f00cb26e3cb8d02b3a00ee19931075a`
- Print `Lucerna-VOL8-nl-zh-cn.pdf` (21,735,712 B):
  `5d54040892f59fe83a84bb29e6b9e9557793f3f3f2d28bb649fc46bf94e2bc77`
- Web `Lucerna-VOL8-nl-zh-cn.web.pdf` (1,933,923 B):
  `1901a7412e8f58ee57a607f1d80c3d0dc9db046e3ff701058b90dfdb51a4c101`
- ABSTRACT `ABSTRACT.txt` (381 B):
  `077f5d73fb40fdb546e64b1ca75e2910e68c3538f61aac337213e28a5243371c`

## Conclusion

**CLEAN.** No new findings; two inherited core observations verified
non-blocking on 2x crops; one defect found (F1) fixed and
re-validated. This self round does NOT make the edition FINAL — the
independent proofread round follows, dispatched by the coordinator.
