# WEEKLY-KIT — Le Lucerna · French Weekly VOL.10 · Japanese (ja) explanations

- Target fr, reader native ja, slug fr-ja, week 2026-12-28–2027-01-03,
  VOL.10, 8 pages, A2–B2, 150 exercises (10/15/18/18/17/18/12/42;
  A2 51 / B1 76 / B2 23).
- Fan-out of core-fr (FINAL, proofread-round4-independent.md, whole round
  zero issues). Core four SHA recomputed at start, all match core KIT:
  text d1243f2e91b09d1c981810554ce904aa7ec36a276fac10fcf2fe9a05970404a6
  (48,087 B); print
  6092964d8e5e6deeb47148f3914c51ff611f54a2ee28fbd3cff1c7c8c5f00531
  (567,417 B); web
  f91386495526311f1b1fa70b65477f73e8aab96a9d634bc5e0b656fc94226da3
  (314,477 B); ABSTRACT
  a212249aca562a8650af3daa9760bcdc61c0ad46a5c647c0548e015abdabec60 (376 B).
  Core not modified.
- Insert seed (frontmatter, not done by builder): exercises=150; excerpt
  verbatim from the published fr donor, including the space before the
  colon in «férié : le»: «Cette année, la Saint-Sylvestre tombe un jeudi.
  Le lendemain, vendredi 1er janvier, est un jour férié : le week-end dure
  donc trois jours, jusqu'au dimanche 3 janvier.»
- French core frozen byte-identical: content12/34/56/7/8.py, bslib4.py,
  run.py, dump_reg.py cmp-identical to core. Only expl.py differs in
  content (304 keys native-written Japanese; stem_e1–e5 frozen French
  reformulation stems byte-identical; chart_note keeps
  [TO-FILL 2026-12-31]), plus svglib.py (JP face, kern-off measurement,
  Latin->CJK junction pad, kinsoku; fr MCQ no-mid-option-break block
  retained) and render.py print PDF name. Translation map: scratch
  map.json, 308 literal entries, 327 replacements, two-phase
  count-verified apply_map.py; later overflow fixes by exec Python
  replace scripts with count assertions.
- Japanese furniture inherited from W52 fr-ja same slots, VOL.9 -> VOL.10:
  フランス語週刊, footer 本文はフランス語　解説は日本語, gloss prefix
  解説 — , note_wrap full, {n}ページ（全{total}ページ）, badge
  フランス語テキスト　日本語の解説 — 日本語読者のための版. Writing
  prompt carries 正解は一つではありません。モデル文は右隣の枠にあります。
- Registry vs core: n/page/level/type identical 150/150; key diff only
  #150 (translated writing label); note diffs 142 (Japanese notes).
- Images as core, licences as core KIT: Arc de Triomphe CC0, galette CC0,
  Lens–PSG archive Sept 2020 CC0, Serre Chevalier public domain.
  Captions remain French (core layer), as W52 fr-ja.
- TO-FILL: 14 literal markers preserved verbatim, same order and dates as
  core (11 items): P1 president's wishes 2026-12-31, Île-de-France free
  transport 2026-12-30; P2 CSA sample 2026-12-27, Bison Futé times
  2026-12-30, snow 2026-12-28; P3 cinema box office 2027-01-04;
  P4 Ligue 1 results 2027-01-03, Top 14 results 2027-01-03 (P8 cloze
  repeats the weekend-results marker); P5 Coupe de France Clermont/Red
  Star place 2027-01-08; P6 budget promulgation 2026-12-31 ×2 (article +
  calendar), presidential dates decision 2027-01-03, Harris sample
  2026-12-27. Counted: text.md 14, pdftotext print 14, web 14. None
  filled; no answer depends on them.

## Build reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-fr-ja
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # registry dump
# text export: scratch export_text.py (SVG text runs in document order,
# exporter verified byte-exact against core text.md body)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print raw, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> La-Lucerna-VOL10-fr-ja.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> La-Lucerna-VOL10-fr-ja.web.pdf
```

Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-fr-ja/`
(map.json, apply_map.py, export_text.py, seam_scan.py, qc/, raw/q80 PDFs,
gate logs).

## Measurements / gates (final build)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO
  WIDE. Flow ends include P1-quiz y2527/2560, P6-ex y2555/2560,
  P8-battery y1470/1485, P8-keys y2136/2560.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged. freeze.py diff rc=0: added CJK 3,685 chars
  (Japanese explanation layer, expected for ja reader; --strict-cjk
  applies to zh/ja target editions, not here); added Latin 381 strings,
  adjudicated run fragments split at CJK boundaries (French headwords in
  glosses, VOL.10, quoted phrases) — no new French core text; removed
  strings are the French explanation layer only (content sources
  cmp-identical to core).
- p8.py compare: CLEAN, noted 121/150 both, missing=[], extra_count=0,
  uncertain=[], keydiff=[150] (translated writing label). P8 answer min
  font 11.25 pt; last non-footer bbox bottom 1920.5 pt / 2025 pt,
  footer top 1953.2 pt.
- occlusion_audit: 0 flags (selftest 6 planted classes fired, clean
  controls silent). boxtitle_check: 46 titles, 392 body lines,
  0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep: 33 boxes,
  122 candidates, 0 SPILL / 122 OBSERVE.
- Seam audit (scratch seam_scan.py): 764 CJK<->Latin/digit run joins
  across all 8 pages, 0 negative-gap flags; P8 all printed notes and P1
  gloss zoom-checked in qc/ crops, no overstrike.
- SVG font-family census: Newsreader, Noto Sans CJK JP, Noto Serif CJK
  JP, UnifrakturMaguntia, DejaVu Sans (symbols) — JP face only, no
  SC/TC/KR. pdffonts print/web: Noto Sans/Serif CJK JP (jp) only among
  CJK faces, all embedded/subset/ToUnicode.
- Dates/weekdays verified `TZ='Europe/Paris' date -d`: 28 Dec Mon,
  29 Tue, 30 Wed, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 4 Mon, 6 Wed,
  9 Sat, 10 Sun, 15 Fri, 28 Thu, 1 Feb Mon, 2 Feb Tue, 18 Apr Sun,
  2 May Sun — all match print.
- Render lock claimed atomically (mkdir + owner.txt
  `fr-ja-builder pid=12845 2026-12-22T01:35:13Z`) after 0 waits,
  MemAvailable 1,601,272 kB at claim (>=500 MB gate); owner verified
  before rendering and before release; only own lock released.
  Inside lock: render.py (8 cards + print raw 8,662,361 B) and
  webpdf.py (web raw 1,414,233 B, 517 distinct chars, families
  DejaVu Sans / Newsreader / Noto Sans CJK JP / Noto Serif CJK JP /
  UnifrakturMaguntia). Outside lock: print flate q80 -> 6,201,329 B ->
  font_dedup -> 772,988 B; web flate q80 -> 756,402 B.
- pdftotext print vs web byte-identical, also identical to both raws:
  50,764 B each; TO-FILL 14 in print and web.
- Render diff raw vs final (PyMuPDF 100 dpi grey mean-abs): print worst
  0.000023, mean 0.000007; web worst 0.000240, mean 0.000061
  (<=0.0005).
- pdfinfo both: 8 pages, 1462.5 x 2025 pts. Min font by page:
  P1–P4 11.62 pt, P5–P7 12.75 pt, P8 11.25 pt.
- All 8 cards visually inspected on the final build: no overflow,
  overlap or footer intrusion; JP glyph forms correct; badge/footer
  pairing visible every page; images credited as core.
- ABSTRACT.txt: Japanese single line, no ASCII double quotes, 484 B;
  exercise frame 今週の話題を素材にした150問の練習; facts checked
  against this issue (Saint-Sylvestre Thursday, 1 Jan Friday holiday,
  Dry January 46%, galette, Ligue 1/Top 14 restart, January games,
  1 Jan changes, presidential polls).
- Reader surface contains no SOP/proofread/geometry/freeze/scratch
  internal semantics; only the inherited TO-FILL markers remain.

## Files & SHA256

- 2026-w53-fr-ja.text.md — 50,596 B — 00ad92f33198abc406199bf5dcbc33b4b6ecd675b769ba2c45e2342d61ddc3f7
- La-Lucerna-VOL10-fr-ja.pdf — 775,237 B — 02b6a295ce84df99b414633e122a3b8c3b5eafd497526933aa8f6224fe6e855e
- La-Lucerna-VOL10-fr-ja.web.pdf — 760,535 B — bae38f3afed5d854acfca750b57af599b584d86058855b54d1882bcef0724f87
- ABSTRACT.txt — 484 B — 6b1422dae44143ecaa5d28af9a500942c477351783f73687b070efc16241b45a

Sources (run.py, content12/34/56/7/8.py, bslib4.py, svglib.py, expl.py,
dump_reg.py, render.py), assets/ (4 JPG + lucerna-moth.svg), svg/ 8
files, cards/ 8 PNG, SYNC-LOG.md, proofread-round1.md.

## Proofread

proofread-round1.md: builder self-check (not FINAL).
proofread-round2-independent.md: NOT FINAL, 8 issues; all 8 fixed below,
awaiting a fresh independent proofread round. No insert/commit/push;
index.json and weekly-direct untouched.

## FIX log (round-2, 2026-12-22)

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fix-fr-ja/`
(gate logs, qc/ crops, raw/q80 PDFs). All edits in expl.py by exec Python
replace scripts with count assertions (1 each); French frozen layer and
core untouched.

1. P8 note 104: 条件法：était -> 半過去：était.
2. P8 note 113: 現在形で「提案する」 -> 現在形で「上映する」.
3. P7 gp3: sera、来週の土曜日について -> sera、今度の土曜日（1月2日）について.
4. P3 gloss kinsoku: 王様の紙の冠 -> 王様の紙冠, so the line now ends
   `une sortie :` and 新作映画 starts the next line; colon no longer
   line-initial. Full-book kinsoku rescan: 0 flags.
5. P8 #150: writing_key 自由問題 — 配点は作文の枠内に、モデルは隣の枠にあります
   -> 自由作文 — モデルは隣の枠にあります; writing_note
   求められた点で採点されます -> 課題の条件に沿って採点; writing prompt
   正解は一つではありません。モデル文は下記。 ->
   正解は一つではありません。モデル文は右隣の枠にあります。
6. P2 ET VOUS: 読者の手紙（7ページ）に送ってください ->
   読者の手紙欄（7ページ）へ投稿してください.
7. Naturalness: P6 chart_sub 予定のプログラムで、変わることがあります ->
   予定表です。変更されることがあります; P7 courrier 皆さんの本当の文章に ->
   皆さんの実際の投稿に; P2 bridge_dates （曜日と数字に注意） -> （曜日に注意）.
8. Documentation only: excerpt seed transcription in this KIT (2 places)
   and SYNC-LOG.md (1 place) férié: le -> férié : le; printed surface
   unchanged, insert copies the donor excerpt verbatim.

Rebuild + gates (this build): run.py TOTAL 150, zero FLOW OVERFLOW /
HEAD TOO WIDE / warnings. freeze baseline 8/8 core SVGs byte-identical,
core integrity unchanged; freeze diff rc=0, added CJK 3,680, added Latin
380 strings (run fragments at CJK boundaries). p8 compare CLEAN, noted
121/150 both, missing=[], extra_count=0, uncertain=[], keydiff=[150].
occlusion_audit 0 flags (selftest OK). boxtitle_check 46 titles, 391 body
lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep 33 boxes, 122
candidates, 0 SPILL / 122 OBSERVE. Seam scans: 743 joins 0 negative-gap
flags; 768 joins 0 tight/overlap flags. Kinsoku: 0 flags all 8 pages.
Render lock claimed atomically after 0 waits (owner fr-ja-fix pid=26608
2026-12-22T02:00:16Z, MemAvailable 1,496,060 kB), own lock released;
inside lock render.py (8 cards + print raw 8,662,680 B) and webpdf.py
(web raw 1,418,362 B, 520 distinct chars). Outside lock: print flate q80
-> 6,201,648 B -> font_dedup -> 775,240 B; web flate q80 -> 760,531 B.
pdftotext print vs web byte-identical and identical to both raws:
50,751 B each; TO-FILL 14 in text.md, print and web. pdfinfo both
8 pages, 1462.5 x 2025 pts. .text.md internal-semantics scan
(Newsreader/Noto/SOP/proofread/geometry/freeze/scratch/occlusion/
kinsoku/font-role lines): 0 hits. Changed spots zoom-checked in qc/
(P2 etvous + dates, P3 gloss, P6 chart, P7 gp3 + courrier, P8 writing +
notes 104/113/150): no overstrike, colon at line end on P3. ABSTRACT.txt
unchanged (484 B, SHA above). Not FINAL — fresh independent proofread
still required; nothing published.

## FIX2 log (round-3, 2026-12-22)

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fix2-fr-ja/`
(gate logs, qc/qc-p5-gloss.png, raw/q80 PDFs). One minor only; no wording
change, French frozen layer/core untouched (content12/34/56/7/8.py,
bslib4.py, run.py, dump_reg.py cmp-identical to core-fr).

P5 gloss last line printed `résolution: 新年の誓い。` (expl.py g5 source
carries the space): the colon token overflowed the gloss line, and
svglib.py wrap's kinsoku pull concatenated the pulled Latin word with
the colon after rstrip, eating the French space. Fix in svglib.py wrap
(exec Python replace, count-asserted): when the pull happens in the
sans explanation layer and the source had a space before ASCII :;?!,
preserve that space. Scoped to sans so the serif frozen core wrap
(e.g. P2 `2027?`, `Marseille;`, `chose?`) stays byte-identical. Result:
`résolution : 新年の誓い。`; SVG diff vs previous build is P5 only,
exactly one text run (`résolution: ` -> `résolution : `), other 7 SVGs
byte-identical. Full-book SVG scan for `[A-Za-zÀ-ÿ]:` in text runs:
0 hits.

Rebuild + gates (this build): run.py TOTAL 150, zero FLOW OVERFLOW /
HEAD TOO WIDE / BOX TITLE TOO WIDE. freeze baseline 8/8 core SVGs
byte-identical, core integrity unchanged; freeze diff rc=0, added CJK
3,680, added Latin 380 strings (run fragments at CJK boundaries).
p8 compare CLEAN, noted 121/150 both, missing=[], extra_count=0,
uncertain=[], keydiff=[150]. occlusion_audit 0 flags (selftest OK).
boxtitle_check 46 titles, 391 body lines, 0 DEFECT / 0 OBSERVE /
0 marginal. spill_sweep 33 boxes, 122 candidates, 0 SPILL /
122 OBSERVE. Seam scans: 743 joins 0 negative-gap flags; 768 joins
0 tight/overlap flags. Kinsoku: 0 flags all 8 pages. Render lock
claimed atomically after 0 waits (owner fr-ja-fix2 pid=38763
2026-12-22T02:18:36Z, MemAvailable 860,616 kB), own lock released;
inside lock render.py (8 cards + print raw 8,662,677 B) and webpdf.py
(web raw 1,418,366 B, 520 distinct chars). Outside lock: print flate
q80 -> 6,201,645 B -> font_dedup -> 775,237 B; web flate q80 ->
760,535 B. pdftotext print vs web byte-identical and identical to
both raws: 50,752 B each; TO-FILL 14 in text.md, print and web.
pdfinfo both 8 pages, 1462.5 x 2025 pts. .text.md internal-semantics
scan (Newsreader/Noto/Unifraktur/DejaVu/SOP/proofread/geometry/
freeze/scratch/occlusion/kinsoku/serif/sans-serif, word-bounded):
0 hits. P5 gloss zoom-checked in qc/qc-p5-gloss.png: colon space
present, no overstrike. ABSTRACT.txt unchanged (484 B, SHA above).
Not FINAL — fresh independent proofread still required; nothing
published.
