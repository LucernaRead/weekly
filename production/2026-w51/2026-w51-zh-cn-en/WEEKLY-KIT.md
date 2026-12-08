# WEEKLY KIT — The Lucerna Simplified Chinese Weekly, VOL.8 (2026-W51, 14–20 Dec 2026)

Fan-out edition (target=zh-cn, reader=en). 8 pages, 150 exercises, levels A2–B2.
Built 2026-12-08 by the W51 fanout-zh-cn-en-dec08 builder. No commit, no push
in this task. Chinese body text, numbers, facts and answer keys are frozen
from the core — only the explanation layer was written in English (glosses,
notes, furniture, answer notes, section instructions, captions). TO-FILL
items are kept verbatim. Closest precedent: 2026-w51-zh-tw-en (Chinese
target, English reader); reference edition 2026-w51-es-en (same reader en).

Build 2 (2026-12-08, fix 1): the P1 word-of-the-week sentence wrapped to
3 lines and the row-B rule (y=1844) crossed its third line ("is 预售。") —
occlusion_audit LINEX, 2 flags, NEW vs core. Shortened "Buy the ticket
before the film opens" to "Buy before the film opens" (see FIX-LOG.md F1).
Only p1-touiban.svg changed vs build 1. Print and web PDFs are the slimmed
builds (jpeg_passthrough + font_dedup print, flate_to_jpeg web); raw renders
kept in the build-2 scratch dir. Self-proofread (round 1) CLEAN — see
proofread-round1-self.md. Independent proofread follows — do not publish
until it lands FINAL.

## Spec

- Masthead: VOL.8, week of December 14 to December 20, 2026. Frontmatter
  vol = 8 (production/volumes.json, VOL.8 already allocated for 2026-W51).
- Structure (SOP §4): P1 lead + hot list + contents + briefs; P2 life;
  P3 culture; P4 sports; P5 youth; P6 deep-read + chart; P7 language
  column (3 levels) + error clinic + word of the week + reader letters +
  sentences of the week + next-issue preview; P8 assessment + writing +
  all answers.
- Exercises: 150 total; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38;
  by level A2 60 / B1 64 / B2 26; by type: Sentence completion 69,
  Multiple choice 49, Vocabulary matching 20, Cloze choice 11,
  Writing 1. Unified registry numbering 1–150; P8 answers
  registry-generated.
- P8 model text: 132 characters (《我想去哈尔滨看冰雪》).
- P8 answers minimum font: 9.98pt (13.3 SVG units; same as the core).
- Reader language: English (en). Explanations fully in English; excerpt
  in Simplified Chinese, shared across natives; abstract = practice
  framing, in English. Pairing badge visible on masthead ("SIMPLIFIED
  CHINESE TEXT EXPLANATIONS IN ENGLISH — THE EDITION FOR
  ENGLISH-SPEAKING READERS"). Kicker spacing 4.0 (measured 1700.0px,
  limit 1774; spacing 6.5 gave 2051px — too wide).

## Contents

Same as the core (target content byte-identical — see "Target identity"
below). P1 Avengers 5 opens in mainland China Wed 16 Dec, presales past
¥100 million, New Year film season 27 Nov–31 Dec, ~70 films; P2 Harbin
Ice and Snow World about to open (1.25 million m², biggest yet), AI
phones (Mate X8 ¥12,999, Maimang 50 18 Dec); P3 Chinese cuisine inscribed
on UNESCO's Representative List (46 projects, most in the world; 82
sub-items), Star Awards Sun 20 Dec Haikou; P4 luge World Cup third stop
in Yanqing 14–20 Dec, CBA second stage seven game days, PMGC/PGC esports
finals 11–13 Dec Istanbul; P5 postgraduate exam first round Sat 19–Sun
20 Dec, 3.47 million applicants (first rise after three falls); P6 deep
read on the 3.47 million (2023 peak 4.74m, 2024 4.38m, 2025 3.88m, 2026
3.43m, 2027 3.47m; chart); P7 2026 buzzwords (Token tops the list),
error clinic, word of the week (预售), reader letters (editor's example
+ disclosure, promise rolled to VOL.9), 8 sentences of the week quoted
verbatim from this issue, NEXT WEEK VOL.9 preview (winter solstice,
Dune 3, letters, best essay); P8 true/false 8 + big quiz 10 + complete
10 + read & answer 6 + in conversation 3 + writing 1 + keys 1–150.

## TO-FILL (3 spots, all open at press time, all boxed, carried over verbatim)

- Star Awards results, Sun 20 Dec eve (P3 box).
- PMGC/PGC champions + Chinese teams' final places, finals end Sat 13 Dec (P4 box).
- Post-exam reactions + arrangements, exam ends Sun 20 Dec (P5 box).

## Target identity (fan-out proof)

- Registry vs core registry: 150/150 match on (page, level, key);
  keydiff=[] (Q150 key frozen in Chinese "（开放题，范文如下）",
  byte-identical to the core; only its note is English). Export
  cross-check and three-way check (a) agree.
- P8 printed keys (substring check on the rendered print PDF answers
  block): 149/149 found, missing=[] (Q150 prints only its note by
  design: "150. ✓ Open task — model in section F above (132
  characters)").
- p8.py extract: noted set 150/150 (core 150, edition 150); compare vs
  core: CLEAN, missing=[], extra_count=0, keydiff=[].
- freeze.py diff core vs edition: 48 added Latin strings (build 1: 49;
  −1 is the shortened word-of-week sentence re-wrapping), all English
  explanation-layer text (masthead, footer, page lines, P5 word-box
  glosses, P6 chart note, P7 column sentences); added CJK characters: 0.
  The only CJK-flagged added fragments (预售。, 先考这一轮, 「手搓」,
  不烧心, 手搓？, 词元, 词元登顶) are re-wrap fragments of strings
  already in the core — per-page CJK multiset accounting is 0 added on
  every page. Removed strings: the Chinese explanation layer plus
  re-wrapped fragments; longest removed CJK strings are all pieces of
  the 41 map entries (band subs, word-of-week sentence, chart note, B1
  paragraph, P7 band sub). No article text, stem, headline or key
  added or removed.
- Source diff edition vs core (content*.py, bslib4.py, svglib.py):
  translation map (41 entries, map.json + apply_map.py) plus the D2
  fix ported verbatim from core-ko's svglib.py into this edition's
  svglib.py (see FIX-LOG.md) plus fix F1. Keys, stems, bodies, article
  text untouched.

## Translation scope (English explanation layer)

- Exercise instructions ("Fill in", "Read page N and choose",
  "Fill each blank with the right word", "Answer with dates and numbers
  from page N", "Match the words", "Read the schedule on page N",
  "Read the chart on page N"), glosses (Notes | ...), P8 key notes,
  section instructions, masthead tagline, kicker, badge, footer
  ("SIMPLIFIED CHINESE WEEKLY VOL.8", "Page N of 8"), "Answers on
  page 8", type names (Sentence completion / Multiple choice /
  Vocabulary matching / Cloze choice / Writing), P5 word-box glosses,
  P6 chart note, P7 column sentences, P1 word-of-week gloss sentence,
  band subs, calendar date line, "Read page 1 and choose".
- Kept in Simplified Chinese: all article text, stems, bodies,
  headlines, keys, model text, writing prompt, TO-FILL boxes (incl.
  Chinese notice sentences and "截稿前补填　TO-FILL" titles), example
  letter + deferral disclosure (English editor's note already in the
  core), P7 teaching paragraphs, error-clinic lines, teaser (下期预告
  VOL.9), section heads in Chinese+English ("生活　Life" etc.),
  calendar/topics/briefs/contents, P6 key-points/three-questions,
  quotes, golden sentences (all 8 occur exactly 2×: in article text
  and in the P7 phrases list).
- The word "cover": the only `\bcover\b` in SVG text is the legitimate
  English verb in key note 19 ("Presales cover entry from Dec 24."),
  plus "covers" ×2 in notes 11/16; checks.py asserts `\bcover\b` == 1.

## Build / repro commands

Build sources in this dir: content12.py, content34.py, content56.py,
content7.py, content8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py, checks.py. Translation map: scratch map.json (41 entries)
+ apply_map.py (verifies all counts in order, aborts without writing
on mismatch). D2 port: scratch port_d2.py. Fix 1: scratch
fix1_shorten.py. Text export: scratch export_text_fanout.py
(stub-bslib4; stub Flow needed `.ci` because content8.py prints
`f.ci`; ANSWERS cut on the "Answer keys — by page" heading).
Three-way check: scratch three_way_check.py. D2 scan: scratch
d2-scan.py (adapted from the zh-tw-it D2 fix dir).

```
cd production/2026-w51/2026-w51-zh-cn-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python checks.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text_fanout.py
# render (memory + lock gated: free -m available >= 500 MB; claim the
# lock first — see scratch render_driver.sh; 5 s tight poll while held)
sh <scratch>/render_driver.sh   # runs render.py (webpdf.py is internal)
# slim (shipped PDFs are slimmed; raw renders kept in scratch)
# print: jpeg_passthrough (A4x150 q80) then font_dedup; web: flate_to_jpeg
# q80 only, never font_dedup on web; verify pdftotext byte-identical
# raw vs slimmed (plain + -layout) before installing as the edition PDFs
./venv/bin/python /home/hatch/workspace/weekly-git/tools/jpeg_passthrough.py <raw-print.pdf> . <scratch>/print-jpeg.pdf
./venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-jpeg.pdf <scratch>/print-slim.pdf
./venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py <raw-web.pdf> <scratch>/web-slim.pdf
# gates (from weekly-git/tools/)
./venv/bin/python freeze.py baseline --build ../production/2026-w51/core-zh-cn \
  --core-svg ../production/2026-w51/core-zh-cn/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w51/core-zh-cn/svg \
  --edition-svg svg/ --json <scratch>/freeze-diff.json --strict-cjk
./venv/bin/python p8.py extract --p8 svg/p8-ceyan.svg --total 150
./venv/bin/python p8.py compare --core-p8 ../production/2026-w51/core-zh-cn/svg/p8-ceyan.svg \
  --edition-p8 svg/p8-ceyan.svg --total 150
./venv/bin/python occlusion_audit.py svg/ --core ../production/2026-w51/core-zh-cn/svg
./venv/bin/python boxtitle_check.py . --json-dir <scratch>
./venv/bin/python spill_sweep.py . --json-dir <scratch>
pdftotext La-Lucerna-VOL8-zh-cn-en.pdf print.txt
pdftotext La-Lucerna-VOL8-zh-cn-en-web.pdf web.txt   # must be byte-identical
```

## Measurements (final build 2, 2026-12-08 19:44 UTC — see FIX-LOG.md F1)

Build 2 is the one-line P1 word-of-week shortening. Only p1 changed
vs build 1; all other measurements below are build-2 values.

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; by page
  10/18/18/18/18/18/12/38; by level A2 60 / B1 64 / B2 26; by type
  Sentence completion 69 / Multiple choice 49 / Vocabulary matching 20
  / Cloze choice 11 / Writing 1. Flow ends: P1-headline 1626/1828;
  P1-week 2094/2300; P1-quiz 2491/2560; P2-feature 1008/1540; P2-ex
  2309/2560; P3-feature 1081/1560; P3-ex 2146/2560; P4-feature
  1110/1180; P4-ex 2222/2560; P5-feature 908/1560; P5-ex 2113/2560;
  P6-feature 971/1180; P6-ex 2113/2560; P7-a2 1148/1560; P7-b1
  1242/1560; P7-b2 1082/1560; P8-ex 798/1300; P8-keys 2506/2560
  (footer rule y=2596, footer text y=2624).
- P8 last baseline MEASURED (not the flow cursor): SVG text y=2537.12
  ("DNA.", last line of the Q150 model text); the Q150 key line is
  SVG y=2490.96 ("150. "); PDF span origins y=1902.84 pt (= 2537.12 ×
  0.75) and y=1868.22 pt (= 2490.96 × 0.75). Core last baseline
  2454.58. Flow cursor 2506.4 = baseline + 16.10 vs the keys flow end
  (the model-text tail sits below the keys flow). Footer clearance:
  2596 − 2537.12 = 58.88px SVG = 44.16pt.
- Print PDF (slimmed): 17,729,833 bytes,
  sha256 ab011c87c5ebab07334c843ab02be2321a16d7642ff358c46ad57512d2116231
  Raw render 21,123,786 B → jpeg_passthrough (A4×150 q80) 21,123,861 B
  (no-op: CairoSVG already embeds the JPEGs as DCTDecode) →
  font_dedup 17,729,833 B (83.9%). The 21 MB raw is dominated by CJK
  font subsets, not images.
- Web PDF (slimmed): 1,309,293 bytes (< 7 MB),
  sha256 e6557be990f804ad2f78d480c38f4ba2384692e97b923a0d7ca6efa689d03e89
  Raw render 2,623,810 B → flate_to_jpeg q80 1,309,293 B (49.9%; no
  font_dedup on web). Text layer byte-identical raw vs slimmed for both
  PDFs (pdftotext plain + -layout).
- pdftotext print vs web (slimmed): byte-identical, 43,965 bytes
  (raw), 95,250 bytes (-layout).
- text.md: 47,261 bytes (−11 vs build 1 — exactly the shortened
  sentence); 1,417 lines; registry keydiff vs core [].
  sha256 24b3b3f259d72b60700d0a7fd53d4f1b48f638186550e0c2d6e6e058a5fd1ef8
- ABSTRACT.txt: 439 bytes (English).
  sha256 87d3e16aa4f1665b22676c76fbb46004d0f0965267afcf1150d12d7336cff8dd
- Edition SVG hashes (build 2; only p1 changed vs build 1,
  p2–p8 identical):
  - p1-touiban f7c8926a745031798bc6aaa0e7e7569f7be51a15bbb5437a46f6976929cf62d5
  - p2-shenghuo eb7082f2bf603a8b09b98f905a6ebf774a9f2ddbaf0af3a78dd3b6f9a0730a4a
  - p3-wenhua 6121953c031379a54b9404eba36456800a416f81ee8e9b013402bbfbedbcc52e
  - p4-tiyu 3668e92536f941003bd29327fc4a12ddd88fd0634ffecaf17d6d162bb4d33c0e
  - p5-qingnian 690c15d63f32107a2898d306b4be4388a03245466fceab2feb7a765873ef300d
  - p6-shendu b66645fcc3cb612b88645ef1161091775b910d8952f55f9c3d6fbda4fd379cd7
  - p7-ciyu 59da1df1a7a74ec5a4dc5a9dc360f6614351d19f076782b974b2ffc0e447e2de
  - p8-ceyan 875031e2538357316c40a4edd08d8358db13d597766f4847355f9d446a57aef1
- Core SVG hashes (for reference): p1 dc4b09fca73933d8fc693a2c893927a1c907f58139c198cc964d28895a8191dc;
  p2 ec069fc6d66322e5002af59aeec5cfa2e118bd37c46f409e58cfbe279b987143;
  p3 7c6c273d7591e5c54a3717f7a9bb013e1d90c62299220c488a27b1ca06d4a7bf;
  p4 3f86eeddcc75644ceed5dc514bd3de649f341406c914ac5407da223d03d7b7e5;
  p5 d364b3a9dcee65b7231f4ebb640f7a63c35fe692fd2dd57c39cd2c6c9541b355;
  p6 107a53f6b2f538eca7d7f07ec0aa66e4c4700f81102fd9b09a200385caeebeeb;
  p7 e13002f85027a049fa006856302557ea23c862d0fc3ac5368cca2cf51b35d420;
  p8 b3eb07a5aff7d654166fef503fa2edd333134f534a56980e86f342ac4342736f.
- freeze.py baseline (core self-reproduction): 8/8 SVGs byte-identical;
  core integrity intact (shipped core SVGs unchanged by the run).
- freeze.py diff core vs edition: 48 added Latin strings, added CJK
  characters: 0 (strict-cjk). Adjudication in "Target identity" above.
- p8.py extract: noted set 150/150 (= core 150); compare vs core:
  CLEAN, missing=[], extra_count=0, keydiff=[].
- occlusion_audit.py: selftest OK (all 6 planted classes fired),
  0 flags; NEW vs core: 0. (Build 1 had 2 LINEX flags, fixed by F1.)
- boxtitle_check.py: 56 titles, 569 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep.py: 36 boxes, 95 candidates, 0 SPILL, 95 OBSERVE.
- Font minima (PyMuPDF, slimmed print PDF): p1 10.50, p2 11.62,
  p3 11.62, p4 11.62, p5 11.62, p6 12.75, p7 11.62, p8 9.98 pt —
  whole-doc minimum 9.98pt, above the 9.75pt floor (P8 9.98pt =
  core). style_check.py rc=0: badges 135 total (A2 54 / B1 58 / B2 23;
  matching-type groups share one badge), 0 mismatches; paper #fbfaf6
  present; CJK chars in visible text 735 (the Chinese article text, as
  designed for a Chinese target).
- checks.py: PASS (phrases [2]×8, badge 1, footer ×8, TO-FILL 6,
  no forbidden strings, page lines ×1 each, old furniture 0, new
  furniture present).
- Three-way check: (a) registry keys vs core 150/150, diff=[]; (b)
  printed keys from the rendered print PDF answers block 149/149
  (excl. Q150, by design); (c) key-in-article 150 checked, missing=[].
- D2 scan (d2-scan.py, gap ≥ 2.0pt = clear): print 814 small-gap
  Latin–CJK adjacencies, web 814, core-print 892 — 0 SPACE verdicts
  (no eaten space) in all three; NOSPACE 369 (identical count in
  edition and core); all 445 edition UNMATCHED junctions are also in
  the core's UNMATCHED set (0 new) and none contains a new-English
  fragment. The D2 fix (trailing-space runs advance by unkerned width)
  is in this edition's svglib.py, ported verbatim from core-ko.
- Edge scan (pdf_edge_scan.py): 8 pages, 0 TOUCH, 0 NEAR.
- Rendered cards viewed: all 8 (see proofread-round1-self.md). P4
  luge photo's right-edge crop is the core's own image frame, unchanged
  by translation.

## Proofread record

- Round 1 (builder self-pass, 2026-12-08): full read of the exported
  text (1,417 lines) + visual check of all 8 rendered pages — see
  proofread-round1-self.md. Verdict: CLEAN — 0 issues. This is a
  self-pass only, NOT a FINAL certification.
- Round 2 (independent): pending — dispatched separately. Publish HELD
  until it lands FINAL.

## Notes / incidents

- Render lock contention: build-1 driver (started 2026-12-08T19:12:47Z, 977 MB
  available) claimed the lock at once, render OK, lock released
  19:20:51Z. Build-2 driver (started 19:29:03Z, 1,422 MB available)
  polled through 4 holders (fanout-zh-cn-ko, fanout-zh-cn-es,
  fanout-ko-en, fanout-zh-cn-ru), claimed the lock ~19:35Z, render OK,
  lock released 19:44:23Z. Neither driver ever touched another
  holder's lock.
- Core verification (this session): core round-3 FINAL, 0 issues.
  Core print PDF 21,614,646 B,
  sha256 937a40407b33cde86aef6f725150940f8a963c721f0356c600bf68b5faa6fd90;
  core web PDF 2,698,510 B,
  sha256 630ff065d38a42d22e7e3b74f3f19c4d19b1b381b71e68c3e3da52294558a273;
  core .text.md 46,462 B,
  sha256 c0b80c3e19b4aeb04d1791ec073f1b947522eedc8978834dca55102ca86ee52b;
  core ABSTRACT.txt 295 B,
  sha256 87f9567f32706ba6311a7d4efaacb1d53fab42051382afb71d1b0b8e1cc9c6f1.
  pdftotext print vs web byte-identical, 44,557 B each.
- W50 zh-cn promises (§11, w50-promises.md): all 4 honoured in the
  core (see core KIT §9): 考研初试考完了; 冰雪大世界开园了吗？; 冬至
  快到了 teaser only (Dec 22 is VOL.9); 来信+最佳作文 — no real letter
  arrived, editor's example + disclosure, carried to VOL.9.

## Files

- La-Lucerna-VOL8-zh-cn-en.pdf (print, slimmed) — 17,729,833 B
- La-Lucerna-VOL8-zh-cn-en-web.pdf (web, slimmed) — 1,309,293 B
- 2026-w51-zh-cn-en.text.md — 47,261 B
- ABSTRACT.txt — 439 B
- WEEKLY-KIT.md (this file)
- proofread-round1-self.md
- FIX-LOG.md
- Build sources: content12.py, content34.py, content56.py, content7.py,
  content8.py, bslib4.py, svglib.py, run.py, render.py, dump_reg.py,
  checks.py, svg/ (8), cards/ (8 PNGs)
