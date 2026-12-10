# Proofread round 3 (independent) — 2026-w51-de-zh-tw

**Verdict: FINAL — 0 issues.**

German core + Traditional Chinese explanations. 8 pages, 150 exercises,
刊期 2026-12-14–2026-12-20, VOL.8. Independent round-3 proofreader,
2026-12-09. This is a FRESH FULL proofread from scratch after the fix
round for round 2's NOT FINAL (3 issues) — not a delta check. Every
finding below is from my own re-reading of the rendered print PDF /
web PDF / cards and my own re-runs of the shared tools; builder, fix
agent and coordinator claims were used only as a checklist to re-verify.

SHAs re-verified before starting (all match the coordinator-verified
values in the brief): text
`e374571b88e140058bbc63834d15caf8e0d75a397e77face889561eb6340bfe0`
(48,125 B); print
`b45d6a6af2f970ef52dca40836b68892541290830138ba6e9f273bf8d4ce9b6f`
(8,561,859 B); web
`974194fd3c4a13a6ed2e3172a2435e9b02000354c1e8bd78e830e6a058982d51`
(725,062 B); ABSTRACT
`ee81f0bff600d585c357a681b368888a9a1b37e7a26cba0ec8d62ca6010770ab`
(303 B).

## A. Verification of the 3 round-2 fixes — all landed

### Fix 1 — 德勒斯登 (Dresden)
- `2026-w51-de-zh-tw.text.md:1281`: `40. [A2] 選擇題 — A (紐倫堡和德勒斯登)` ✓
- `content34.py:118`: same string ✓
- 德累斯頓: 0 in text.md, content34.py, ABSTRACT.txt. (Only remaining
  occurrences are inside `WEEKLY-KIT.md`'s own fix history prose
  lines 147/217/224/230, documenting the change — not rendered content.)

### Fix 2 — 薩克森-安哈特邦 (Sachsen-Anhalt)
- `ABSTRACT.txt` (single line, no ASCII double quotes, no trailing
  newline, 303 B): `…護理改革與薩克森-安哈特邦選舉、…` ✓
- 安哈爾特: 0 in text.md, ABSTRACT.txt, KIT body, and all content*.py.
  KIT quote of the ABSTRACT (line 272) matches ABSTRACT.txt verbatim ✓
- 安哈特邦: present in ABSTRACT.txt (1×) and KIT (2×) ✓

### Fix 3 — Chinese set in TC fonts, not SC
- Print PDF `pdffonts`: all CJK fonts are `NotoSerifCJKtc-*` /
  `NotoSansCJKtc-*`; **0** `CJKsc` fonts. (Full list in scratch;
  19 CJK subsets + Newsreader + UnifrakturMaguntia.)
- Web PDF `pdffonts`: CJK families only `LucernaNotoSerifCJKTC-*` /
  `LucernaNotoSansCJKTC-*` ✓
- All 8 SVGs: 416× `font-family="Noto Sans CJK TC"` + 63×
  `font-family="Noto Serif CJK TC"`, **0** `CJK SC` ✓
- Glyph spot-check on the rendered cards (visual): 過 (P1
  超過半數的選票), 還 (P3 杯子退還的押金), 啟 (P2 鐵路啟用新時刻表),
  別 (P7 級別相符) all render in Taiwan-standard shapes (two-dot 辶
  on 過/還). Counts in text: 過×4 / 還×6 / 啟×1 / 別×1, same as
  round 2 counted. Decisive evidence is the embedded TC subsets +
  TC SVG families; the visual check agrees.

## B. Full proofread (SOP §8, from scratch)

### B1. Full text read — `2026-w51-de-zh-tw.text.md` (1,501 lines)
Read all 1,501 lines (P1–P8 + 150 answers). German: no spelling,
umlaut, agreement, conjugation, punctuation, duplication or truncation
errors found. Chinese explanation layer: every glossed word occurs in
the article text it annotates; no explanation introduces facts outside
the core paper (checked against core-de articles and the donor de-en).
Chinese is set in Noto Serif/Sans CJK TC throughout (see §A fix 3);
no Chinese is set in Newsreader.

Spot-checks of note (all verified, not just read):
- Dates/weekdays re-checked with `date` (Europe/Berlin): 29 Nov Sun
  (1. Advent), 2 Dec Wed, 5 Dec Sat, 6 Dec Sun, 7 Dec Mon, 8 Dec Tue,
  9 Dec Wed, 11 Dec Fri, 13 Dec Sun, 15 Dec Tue, 16 Dec Wed,
  17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 20 Dec Sun (4. Advent),
  21 Dec Mon (Wintersonnenwende), 23 Dec Wed, 24 Dec Thu
  (Heiligabend). Every weekday/date pair printed in the issue matches
  the calendar, including the P4 results table (Fr 04.12 / Sa 05.12 /
  So 06.12 / Di 01.12 / Mi 02.12 / So 13.12) and the Advent list
  (1.–4. Advent on Sundays). Advent 2026 = 26 days (29 Nov–24 Dec
  inclusive) ✓.
- Sätze der Woche (P7, 8 quotes): each verified verbatim against the
  article it cites (P1 ×2, P2, P3, P4, P5, P6 ×2), with correct page
  and level tags.
- Fehlerklinik (P7, 4 items): all FALSCH/RICHTIG pairs correct
  (verb-second, steigen vs sinken 393 > 131, Euro no -s plural,
  weil verb-final).
- P7 Leserbriefe / next-issue box: VOL.9 promises (Heiligabend
  24 Dec, 14. Spieltag + Handball final + Darts round 1 results,
  best letters in VOL.9) are consistent with this issue's content.
- Cross-page references: every "(Seite N)" / "詳見第N版" / "答案見第8版"
  points at the page where the item actually is (checked P1→P3/P6/P4/P5,
  P7→P1, P2→P8, etc.).

### B2. All 150 answers recomputed
Numbering continuous 1–150, no gaps/duplicates (own script;
`grep -cE '^[0-9]+\. \['` = 150). Item 150 intact (`offene Aufgabe`,
自由評分). Every key re-derived from its stem + article/table/chart,
not copied from the registry:
- Math: 2×25=50, 2×33=66, 2×17=34, 2×22=44, 10+50%=15, 393−131=262,
  131×3=393, 58,900→40,800 = −30.7% ≈ "rund 31 Prozent" ✓
- Bundesliga 12. Spieltag goals: 1+4+4+2+2+3+3+1+7 = 27 ✓;
  table Dortmund 27 / Bayern 26 / Leverkusen 25 / Freiburg 24 /
  Leipzig 22 consistent with article and results table ✓
- AfD 39/83, majority 42 (83/2 = 41.5 → 42), 3 votes short ✓
- Handball 29:23 (Schweden) / 33:13 (Serbien) ✓; order in key 50
  (29:23 und 33:13) matches the article's order ✓
- Matchings 25–28 (b/d/c/a), 52–55 (b/d/c/a), 141–144 (b/d/a/c) all
  correct against the word banks ✓
- Grammar: 93 wird (Passiv), 94 ob, 95 bleibt, 96 beginnt, 101–112
  (leuchtet / an / Kerzen / dunkel / Pflegereform / Fahrplanwechsel /
  Preisdeckel / Entlastung+B​etrag / wird / wird / Passiv-Umschreibung /
  B), 113–120 verb forms (all 3rd person singular; 116 schaut, 120
  denkt … nach), 145–149 dialogue persons (zünde / machst / warte /
  trinke / schaue) ✓
- MUSTER (P8): exactly 100 words by whitespace count ✓; every dated
  claim in it matches the issue (20 Dec 4. Advent, 18 Dec Bundesrat +
  Bayern–Bremen, 8 Dec Sachsen-Anhalt vote, 11 Dec Darts-WM start,
  19 Dec Pietreczko–Klose + Leipzig–Dortmund, 2 Dec Wrapped,
  Pflegereform ab Januar 2027) ✓
- Q131 ("Was schaut die Familie am Samstag?") — answer B (Darts-WM):
  the Berger passage's only Saturday activity is the Darts-WM
  (Pietreczko–Klose, 19 Dec); Leipzig–Dortmund belongs to the P8
  Lückentext (Lena), not to Familie Berger. Core-verbatim; consistent.

### B3. 8 pages viewed (cards/*.png, full pages)
P1–P8 each viewed in full. No overflow, overlap, text struck through
by rules, text in the footer band, or truncated lines. Images present
with correct captions/credits (P1 Adventskranz / PHILIP János 2015
CC0; P3 Weihnachtsmarkt um 1930 / Wilhelm Ritter, public domain;
P4 Kopfball / DVIDS 2010, public domain; P7 Lesesaal / Carol M.
Highsmith, public domain; P8 Fußball 1905, public domain). P5/P6
charts: bars proportional to values (58.9 longest / 40.8 shortest /
48.5 middle; 393 bar = 3× the 131 bar) with correct labels.
- P8 "46." orphan: confirmed present (label at y=2545.14, bottom of
  answers column 1; key text opens column 2 immediately adjacent) —
  same shared answers-flow behaviour as round 2 recorded; all 150
  keys present and in order (`p8.py compare` CLEAN). Not blocking.
- Item 128 key split across columns ("128. B (2." / "Dezember)"):
  confirmed in SVG and on the card; readable, continuation
  immediately adjacent. Same disposition as (1). Not blocking.
- Ex. 57/58 area (P4): stems and keys present as in core-de
  (57. später, 18.30 > 15.30; 58. früher, Hamburg–Schalke before
  Hoffenheim–Bayern Sun 13 Dec 17:30). The two compared fixtures'
  kickoff times are not printed elsewhere in the issue — core-verbatim
  property, identical in core-de and the de-en donor, already FINAL
  in core-de (round 5) and recorded in this edition's round 2
  (observation 3). Not fixable in a fan-out; not blocking.
- P1 "Deutschland ist nach zwei Siegen in der Hauptrunde" vs P4
  "beide Vorrundenspiele … Die Hauptrunde beginnt am Freitag, dem
  11. Dezember": already adjudicated in core-de round 5 (compressed
  but parseable; P4 disambiguates); the sentence is a Sätze der Woche
  item, verbatim-checked. Agree with round 2 — not a defect.

### B4. Simplified-leftover scan (own run)
OpenCC `s2t.convert(ch) != ch` test over every CJK character in
`2026-w51-de-zh-tw.text.md`, `ABSTRACT.txt`, and all 6 build sources
(content12/34/56/7/8.py, bslib4.py/svglib.py covered by verify.py
SIMP probe): **0 Simplified-only characters everywhere**.
Mainland-vocab sweep over the rendered text (视频/软件/网络/信息/
质量/水平/激活/打印/鼠标/搜索/通过/屏幕/程序/概率/博客/光盘/
互联网/文件夹, 德累斯頓, 安哈爾特, 薩克森-安哈爾特): **0 hits**.
`州` occurs once only, in the generic Bundesrat gloss
`各聯邦州的議院` (text.md:47) — descriptive, not a mainland proper
name (already read and passed in round 2; unchanged).

### B5. Taiwan-usage check against the de-zh-cn derivation
- Read the fan-out map
  (`scratch-fanout-de-zh-tw-dec09/map.json`, 162 entries) and checked
  each entry against the shipped text: **0** OLD (zh-cn) strings still
  present in the tw text; **159/162** NEW strings present in text.md,
  and the 3 apparent exceptions are all explained, not defects:
  (1) `紐倫堡和德累斯頓` — superseded by the round-2 fix to 德勒斯登
  (now present instead); (2) footer `…講解繁體中文` — present in the
  SVG and in pdftotext output 8× (one per page footer), just not in
  the text.md export, which omits footers; (3) `譯註｜` — present in
  SVGs p2–p6, split across text nodes in the export.
- The 15 map entries that differ from naive OpenCC s2t output are
  genuine Taiwan choices, all present in the shipped text, e.g. 發布
  (not OpenCC's 發佈), 那裡 (not 那裏), 簡體中文 → 繁體中文
  (reader-language label). Verified 發布 1× / 發佈 0×, 那裡 1× /
  那裏 0× in the text.
- Independent cross-check: CJK-stripped diff of this text.md vs the
  de-zh-cn sibling's text.md differs in **only the 2 header lines**
  (edition slug + reader-language line) — the German core and all
  non-CJK content are identical to the FINAL sibling, as required for
  a fan-out.

## C. Mechanical gates — re-run by me (not copied)

All in
`hidden_files/w51/scratch-proof-de-zh-tw-r3-dec09/`:

1. **`tools/p8.py compare`** (core P8 vs edition P8, total 150):
   **CLEAN** — 150/150 noted, missing=[], extra_count=0,
   uncertain=[], keydiff=[].
   (`scratch-proof-de-zh-tw-r3-dec09/p8-compare-r3.json`)
2. **`tools/occlusion_audit.py`**: selftest OK first (all 6 planted
   classes fired, clean controls silent); real audit on edition svg/:
   **0 flags**. (`occlusion-r3.json`)
3. **`tools/freeze.py diff`** (core-de svg/ vs edition svg/):
   **added CJK 1,793 chars, added Latin 203 strings** — identical
   totals to the first build. I adjudicated the diff JSON myself:
   every "removed" string is a core German explanation-layer string
   (gloss, exercise instruction, or P8 answer note) replaced by its
   Chinese explanation, or a reflow re-chunk of the same text; no
   German article sentence is removed. The added strings contain
   德勒斯登 and no 德累斯頓. 0 unmatched removed / 0 unmatched
   added. (`freeze-diff-r3.json`)
4. **`verify.py`** in the edition dir: **rc=0** — TOTAL 150, numbering
   continuous, registry freeze vs core 150/150, notes translated
   84/150, P8 floor 9.75pt, chart math verified, date arithmetic
   verified. Note: verify.py re-runs the build in-process and rewrites
   the SVGs; its own before/after hash check passed (SVGs
   byte-identical after the run, only mtimes touched). I modified no
   other file.
5. **`pdftotext` print vs web**: byte-identical in default mode AND
   `-layout` mode (45,941 / 101,556 B). Both PDFs 8 pages.
   `pdfimages -list` on the shipped web PDF: **5/5 jpeg (DCTDecode)**.
6. **Render diff web-vs-slim** (pdftoppm 100 dpi, mean abs diff / 255;
   unslimmed original from the fix scratch `web-orig-flate.pdf` vs
   shipped slim web PDF): p1 0.000261, p2 0.000000, p3 0.000098,
   p4 0.000154, p5 0.000000, p6 0.000000, p7 0.000057, p8 0.000063 —
   worst **0.000261 ≤ 0.0005 gate** (web-vs-slim, per the brief; the
   print-vs-slim gap is the webpdf downscale, not the slim step).

## D. Observations (not blocking, previously adjudicated — recorded, no fix)

1. P8 "46." label orphaned at the bottom of answers column 1 (see §B3).
2. Item 128 key splits across answers columns (see §B3).
3. Ex. 57/58 compare kickoff times of fixtures not printed elsewhere
   in the issue (see §B3).
4. P1/P7 "Deutschland ist nach zwei Siegen in der Hauptrunde"
   compressed phrasing (see §B3).
5. Trivial count note: `wc -l` on the shipped text.md is 1,501 lines
   (file ends with a newline); the KIT/FIX-LOG prose says "1502
   lines". The SHA matches the coordinator-verified file exactly, so
   no content is missing — the prose count is off by one. Reader-facing
   content is unaffected.

## Verdict

**Verdict: FINAL — 0 issues.**

The three round-2 issues are fixed and verified landed; the full
re-proofread (text, all 150 answers, all 8 rendered pages, three
mechanical gates re-run, Simplified-leftover scan, Taiwan-usage /
sibling check) found no new issues. I wrote no file other than this
report (plus my scratch); no insert, commit, push, or index.json change.
