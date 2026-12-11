# Independent proofread — round 6 — W51 zh-tw-ko Method C fix (FIX2)

Verdict: FINAL — 0 issues.

Date: 2026-12-11. Proofreader: independent round-6 agent (did not build,
fix, or prove this edition). Scope: full independent proofread of the
Method C CJK font correction (FIX2-LOG.md) for edition 2026-w51-zh-tw-ko
(core zh-tw, reader ko). Every check below was re-run by me from the
installed production sources and artifacts; the fix log was read LAST,
after all findings were formed, so it did not anchor any verdict.
Scratch/logs:
`hidden_files/w51/scratch-proofread-r1fix-zh-tw-ko-dec11/`
(`census-r1.py/.log`, `census-r1b.py/.log`, `run-r1.log`,
`freeze-baseline-r1.log`, `freeze-diff-r1.log/.json`,
`p8-extract-r1.json/.log`, `p8-extract-core-r1.json/.log`,
`p8-compare-r1.log/.json`, `threeway-r1.py/.log`, `reg-keys-r1.json`,
`occlusion-r1.log/.json`, `boxtitle-r1.log`, `spill-r1.log`,
`gates-r1.py/.log`, `linescan-r1.json`, `pixel-r1.py/.log`,
`pixel-r1v2.py/.log`, `pixel-r1v2b.py/.log`,
`pix-inst/pix-pub/pix6-*.png`, `eye-inst-p*.png`, `eye-pub-p*.png`,
`eye-inst-p7-jushi.png`, `dbg-*.png`).
No edition file was edited, nothing committed, nothing pushed,
weekly-direct untouched (read-only). Render lock claimed 12:30:07Z in
`tools/render.lock.d/owner.txt`, released after all gates (only my own
owner.txt removed, lock dir left in place); available memory 4,584 MB
at claim, ≥1,383 MB at every step (free never used, caches not dropped).

## 1. SHAs — all match the brief exactly (verified by me, not copied)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-ko.pdf` (print, slimmed) | 1,052,277 | `b6260cc52fc93d7559955df6a41f51c7a27227a6c52d12458e1c8631fd447894` |
| `Lucerna-VOL8-zh-tw-ko-web.pdf` (web, slimmed) | 2,429,837 | `083cc508e85bccb49eda8f59324dcc5978d5173649b36f546c19571532e0970b` |
| `2026-w51-zh-tw-ko.text.md` | 62,203 | `3d53924256e1562737a05c289dc27e36764204a4ec654ff9b5b0fd083ed0a1ca` (unchanged from published) |
| `ABSTRACT.txt` | 303 | `963c73927dbd9820c4fc221eda273264ecb8bbaa9baca527091802dec7b17c08` (unchanged) |

Published baselines re-verified from the proof scratch
(`build-pristine/`, SHAs match `published-baseline-shas.txt`):
published print `e4c73831…`, published web `985bdbca…`
(weekly-direct copy identical); proof web `a2d19a9f…`.

## 2. Census — re-run independently (own scripts, fresh code)

TOTAL Han 7,525 (text.md, installed print, installed web — per-page
747/996/1217/827/1041/811/970/916, identical in all three).
Distinct Han 817. Span-level census from the rendered PDFs (PyMuPDF
span font per Han char, face marker `"cjk"+locale` after stripping the
subset tag — bare `sc`/`tc` substrings never used):

- Installed print: TC 7,519 + KR 6 = 7,525. Installed web: identical.
- KR reader Han: 越×4, 待×1, 補×1. Locations: p2 待/補
  (NotoSansCJKkr-Bold, box title `本週天氣　이번 주 날씨（待補）`);
  p7 越×2 (NotoSerifCJKkr-Regular, 句式 fill-in `___越___，___越___`);
  p7 越×2 (NotoSansCJKkr-Regular, box head `구문: 越……越……`).
- Published web: TC 7,525, KR 0 — confirms the published defect was
  reader-only and the fix changes exactly the 6.
- Overlap 3 chars (待補越), all verified in the KR–TC differing set by
  direct CFF charstring comparison (TTC idx 3 vs idx 1, all four TTCs;
  e.g. 越 cid39113 vs cid39112, outlines differ; control 一 identical).
- Cmap coverage: all 817 distinct Han present in TC cmap (idx 3);
  all 3 reader Han present in KR cmap (idx 1). `_IDX` = 3 on all four
  TTCs, `_KR` = 1 (core face did NOT move). No PUA U+E000/U+E001
  leaked into any installed SVG (0 occurrences in all 8).
- KR_FORM is EMPTY (0 bytes, `kr_form.txt` re-checked) — Hangul is
  the only reader signal, as claimed.
- Sweep 98/60 is a heuristic artifact — confirmed independently, not
  chased: P7 TC article paragraphs differ editorially between
  zh-tw-ko and zh-tw-ja (ko `流星雨就是很多流星一起出現，極大期就是
  流星最多的時候，…` vs ja `流星雨はたくさんの流星が一緒に現れること。…`),
  so the sweep's difflib layer split misattributes core Han as
  "reader". True reader-layer Han = 6 (span-census proven above).
- Note on my method: applying `seg_prose` blindly to every mixed
  literal over-attributes title Han to the reader (titles route via
  `seg_title`, where they read core); the span census above is the
  ground truth and does not depend on any segmentation call-site
  mapping. The installed `seg_prose`/`seg_title` outputs on the
  decisive strings agree with the span census (句式 string → 越×2
  reader; box title → 待×1 補×1 reader; expl strings → 0 reader Han).

## 3. Font evidence

`pdffonts` on both installed PDFs: only TC + KO CJK faces, 0 SC, 0 JP.
Print: NotoSerif/SansCJKtc (Regular+Bold) + NotoSerifCJKkr-Regular +
NotoSansCJKkr (Regular+Bold). Web: LucernaNotoSerif/SansCJKTC +
LucernaNotoSerif/SansCJKKR (1 serif KR + 2 sans KR subsets).
(One `JPOULO+Newsreader` hit is a random subset-tag prefix, not a JP
face.)

## 4. Gates — all re-run by me

- `run.py`: TOTAL 150, rc 0, 0 warnings (no FLOW OVERFLOW / TOO
  WIDE). Registry A2 44 / B1 74 / B2 32; by page 1:10, 2–6:18, 7:12,
  8:38. Re-ran twice (run.py + three-way dump); installed SVGs
  byte-identical before/after every re-run. Installed SVGs are also
  byte-identical to the proof build SVGs; p3–p6/p8 byte-identical to
  published (build-9 SHAs), only p1/p2/p7 differ, as expected.
- Freeze baseline (core-zh-tw): 8/8 byte-identical, rc 0; shipped
  core SVGs unchanged.
- Freeze diff (core → installed SVGs): added CJK 5,052 total, all
  Hangul; added Han distinct 216 ⊆ core set (832 distinct in core
  SVGs) — zero new distinct Han; added Latin strings 56, all
  reader-layer re-wrap fragments (LINE, NT$, TPBL, TSMC, WTT, HBL,
  IMAX, INFINITY VISION, ETtoday, HK$) — same class as zh-tw-ja.
- P8 extract: edition noted set 150/150, core 150/150.
  P8 compare: CLEAN, 0 keydiffs, rc 0.
- Three-way (my own dump): REG total 150, numbers 1–150; registry
  vs core keys 150/150 and registry vs printed keys 150/150 except
  Q150, whose REG key `(開放題，範文如下)` prints as `✓` by design
  in BOTH core and edition — the known design case, not a mismatch.
- Occlusion: selftest OK; 0 flags; core 0, NEW vs core 0.
- Boxtitle: 59 titles, 1,605 body lines, 0 DEFECT, 0 OBSERVE.
- Spill: 42 boxes, 212 candidates, 0 SPILL, 212 OBSERVE.
- Text multiset identity (PyMuPDF, per page): installed print vs
  installed web 0 diff; installed print vs published print 0 diff;
  installed web vs published web 0 diff; installed web vs proof web
  0 diff; installed print vs proof web 0 diff (all 8 pages).
- Font tables: installed web vs proof web — 52 fonts each, identical
  including subset tags (see §7d).
- Render diffs (PyMuPDF, 100 DPI, my metric = mean abs diff / 255):
  installed print vs published print
  [0, 0.000805, 0.000536, 0.000468, 0.000431, 0, 0.000189, 0.000208],
  mean 0.000330; installed web vs published web
  [0, 0.000014, 0, 0, 0, 0, 0.000009, 0], mean 0.000003 — only p2/p7
  move, the pages carrying the 6 reader Han; installed web vs proof
  web [0, 0, 0, 0, 0, 0, 0, 0]. Print-vs-web parity (same metric):
  installed [0.002206, 0.000515, 0.000335, 0.000300, 0.000320,
  0.000002, 0.000134, 0.000150]; published
  [0.002206, 0.000899, 0.000481, 0.000399, 0.000421, 0.000002,
  0.000153, 0.000179]; proof fat print vs proof web is EXACTLY the
  published parity per page — the parity-equality claim holds under
  my metric too. The installed (slimmed) parity differs slightly on
  p2–p5/p7/p8 solely because the print-side JPEGs are downscaled
  while the web side is unchanged (see §7c confinement check).
- Line scan (my own script, installed SVGs vs published SVGs):
  1,236 lines, 1 mismatched line — p1, y=1558.0, the known artifact
  (see §7a). (My line count differs from the fix log's 1,249 only by
  y-grouping granularity; the mismatch is the same line.)
- Kinsoku, two independent passes (see §7b).

## 5. Pixel check — re-run independently (own code, 600 DPI pdftoppm)

Reference renders from the TTC faces (PIL, idx 3 TC / idx 1 KR);
binary-mask difference with ±6 px shift search; signal ceiling =
ref-TC-vs-ref-KR per row. All 6 reader glyphs read KR in the
installed print and TC in the published print; all 3 core controls
read TC in both. Same char 越 reads TC in core and KR in reader,
same family.

| Row | Signal | Installed vs TC / KR | Published vs TC / KR | Verdict |
|---|---|---|---|---|
| reader serif 越 fill-in ×2 | 0.198 | 0.211 / **0.054** | **0.055** / 0.197 | KR / TC |
| reader sans 越 box head ×2 | 0.086 | 0.116 / **0.054** | **0.051** / 0.126 | KR / TC |
| reader sans-bold 待 | 0.105 | 0.121 / **0.028** | **0.024** / 0.117 | KR / TC |
| reader sans-bold 補 | 0.118 | 0.112 / **0.033** | **0.019** / 0.115 | KR / TC |
| core serif 越 quote | 0.198 | **0.051** / 0.193 | **0.051** / 0.193 | TC / TC |
| core serif 待 | 0.258 | **0.069** / 0.278 | **0.069** / 0.278 | TC / TC |
| core serif 補 | 0.306 | **0.091** / 0.307 | **0.091** / 0.307 | TC / TC |

Installed-vs-published pixel difference at the same position:
reader glyphs 0.083–0.176 (face changed), core glyphs 0.000
(unchanged). (My first 300-DPI pass was inconclusive for serif 越
— underscore contamination in the fill-in crop plus a too-small
shift window — and is superseded by the 600-DPI tight-crop pass
above; the two bad core rows in that pass used guessed bboxes and
are discarded, re-measured correctly here.)

Global char-position check (installed print vs published print,
21,839 chars each): char sequences identical; ZERO chars with a
different character or a bbox moved >0.5 pt; exactly 7 chars with a
different span font — the 6 reader Han plus one leading space
(U+0020) at the head of the box-head KR run (no ink, same position).
Layout and line breaks are byte-identical.

## 6. Eye check — viewed by me (pdftoppm, 200 DPI, installed slimmed print)

- p1: clean. Masthead, lead, gloss boxes, quiz strip all intact; no
  clipping, overlap, or degradation.
- p5: clean. Harbour photo renders fine; text crisp; no degradation
  from the A4 150-PPI downscale at page scale.
- p7: clean at full-page scale. The only change vs published is the
  4 re-faced 越, invisible at page scale.
- P7 句式 close-up (installed): text crisp, no clipping/overlap/
  degradation; the two fill-in 越 sit correctly inside `___越___`
  with underscores intact.
- Side-by-side text crops (installed vs published, same region):
  visually identical glyphs, layout, and line breaks. The 200-DPI
  pixel-count differences between the slimmed and published prints
  (mean abs ~0.8/255) are sub-perceptual antialiasing noise from the
  disclosed font-subset consolidation (34 subsets → 7); they are
  invisible at page scale and in side-by-side crops.

## 7. Independent adjudications of the known items

(a) Line scan 1 mismatch (p1, y=1558.0/1558.2): ACCEPTABLE ARTIFACT,
not a defect. I verified it myself from the SVGs: the installed line
is byte-identical to the published line except for ONE trailing space
run (`'《어벤져스 5》는 '` vs `'《어벤져스 5》는'`). The space is a
single `' '` run with zero ink (space has no glyph); line count is
unchanged; visible text is identical; PDF text multisets are 0 diff;
run.py reports 0 overflows. Cause (as described in the proof): the P1
second gloss wraps at a space immediately before a layer switch and
the marker-merge keeps that break-space as its own run. No fix
applied — correct; changing wrap's space handling for one blank run
would risk real re-wraps elsewhere.

(b) Kinsoku 1 flag (p7 line ending with halfwidth `(`): PRE-EXISTING,
not introduced by the fix. My pass A (installed SVG lines) and pass B
(installed print PDF lines) both find exactly one genuine
kinsoku-class flag: the B2 vocab line ending `…참가 제한(`. The
identical line, byte-identical text and wrap, is present in the
published SVG lines (same flag in the baseline run). My broader rule
set additionally flags 12 `—`-leading lines (captions, P8 question
stems `— …`, page separators `— 제N —`); the installed flag set is
EXACTLY equal to the published flag set in both passes, so the fix
introduced zero new kinsoku issues. The `—` leaders are structural
em-dash leaders, not line-break violations in this pipeline's sense,
and they are unchanged from the published build.

(c) Slimmed print 1,052,277 B, 52,277 B over the 1,000,000 B soft
target: CONFIRMED size (re-weighed by me: 1,052,277 B, SHA
b6260cc5…). The standing coordinator decision accepts this as-is
(print PDF is excluded from the commit); I confirm the size is what
the fix agent reports and note it here. Slim-vs-FAT confinement
re-verified by me: all slim-vs-FAT pixel diffs lie INSIDE image
rects (p1/p6 zero diff pixels above threshold); no text-area pixel
changes.

(d) Web PDF SHA differs from the proof reference (installed
`083cc508…` vs proof `a2d19a9f…`): NOT A FINDING — verified by me as
far as cheaply checkable, and the checks pass. Installed web vs proof
web: text multisets 0 diff on all 8 pages; font tables identical
including subset tags (52 fonts each, empty symmetric difference);
100-DPI render diff 0.000000 on all 8 pages. webpdf.py output is not
byte-deterministic across runs (the fix log's claim is consistent
with the evidence: same size 2,429,837 B, identical content, different
compressed-stream bytes). The SHA difference is a rebuild property,
not a content difference.

## 8. Content

- text.md SHA unchanged from published (see §1); the fix touched no
  content. Prior fixes intact: Q52 note `WTT 홍콩` — span positions
  in the installed print are identical to published to 0.1 pt
  (`52. A — WTT` ends x=463.2, ` 홍콩총결승은` follows with the space
  preserved); no regression from the Method C `Page.text` change.
- Dates/weekdays re-verified by me with `date` (Asia/Taipei): Dec 14
  2026 Monday, Dec 15 Tuesday, Dec 16 Wednesday, Dec 18 Friday,
  Dec 19 Saturday, Dec 20 Sunday, Dec 22 Tuesday (冬至), Dec 24
  Thursday (平安夜), Dec 30 Wednesday, Dec 31 Thursday, Jan 3 2027
  Sunday, Jan 4 2027 Monday, Feb 19 2027 Friday — every weekday
  label in the edition matches.
- Key facts checked against fresh external sources (2026-12-11):
  Geminids peak Dec 14 ~14:00 UTC = 22:00 Taipei, ZHR 150, waxing
  crescent moon setting early (radiant highest ~2 a.m.) — matches
  the edition's `12月14日晚上10點極大，每小時上看150顆，月亮9點33分
  西落，15日凌晨2時輻射點過中天`; Dune: Part Three Taiwan Dec 15,
  Avengers: Doomsday Taiwan Dec 16, both North America Dec 18 —
  matches exactly; Taipei Marathon Sun Dec 20 2026, marathon gun
  06:30, full-marathon cap 9,000, City Hall Plaza start — matches
  exactly.
- Known TO-FILL: only the weather box `本週天氣（待補）` plus its
  English gloss `TO-FILL after the CWA weekly forecast.` — pre-existing
  published content, part of the campaign-wide dated-results
  placeholders, not a fix issue.

## 9. Notes

- The fix log's render-diff and parity numbers use a different metric
  from mine (theirs reads ~0.56 on p1 parity, mine ~0.0022); the
  underlying claims reproduce under my metric (proof FAT-vs-proof-web
  parity exactly equals published parity per page; only p2/p7 move
  installed-vs-published). Metric differences are not disagreements.
- The fix log notes its pixel-check run overwrote the proof's
  `pixel_check.json` with identical values; my pixel check is fully
  independent (own code, own renders) and does not depend on that file.
- The 200-DPI installed-vs-published pixel counts look large in raw
  counts but are antialiasing-level (mean abs ~0.8/255) and invisible;
  see §6.
