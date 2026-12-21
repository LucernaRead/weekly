# WEEKLY KIT — 2026-w53-ko-nl (fan-out from core-ko, VOL.10), issue week 2026-12-28 – 2027-01-03

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`); **not final** — a fresh full independent
proofreading round follows. No insert, no commit, no push, no index.json
change (per brief).

Fan-out of core-ko (round-4 independent FINAL, 2026-12-21; core four SHA
recomputed before work and matched the core KIT exactly). Only the
explanation layer was rewritten natively in Dutch; all Korean target
content (articles, headlines, stems, keys, facts, captions, model text,
TO-FILL markers, Korean pronunciation/reading matter) is byte-identical
to the core except the three sanctioned translation keys Q137–139 and the
Q140 stem direction change. Reference editions: 2026-w53-ko-en (same
Korean core, explanation-layer scope) and 2026-w53-de-nl / 2026-w53-ja-nl
(Dutch furniture and type labels).

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green
  `#37402f`, olive `#46581f`, goose-yellow `#f6e08e`; Korean layer Noto
  Serif/Sans CJK **KR** (TTC index KR=1), Dutch explanation layer
  Newsreader (Latin, `_D5_READER = "latin"`); no SC face remains
  (0 Han ideographs on reader surfaces). pdffonts print + web: Newsreader,
  Noto Serif/Sans CJK KR, UnifrakturMaguntia only.
- Furniture verbatim from `tables.py furniture nl --target ko
  --week 2026-w53`: badge `TEKSTEN IN HET KOREAANS　UITLEG IN HET
  NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS` (P1, y=390, above
  the moth rule); footer `Lucerna　KOREAANS WEEKBLAD VOL.10　TEKSTEN IN
  HET KOREAANS　UITLEG IN HET NEDERLANDS`; page line `Pagina {n} van 8`;
  gloss prefix `Uitleg — `.
- 8-page ladder: P1 표지 A2 / P2 생활 A2 / P3 문화 A2→B1 / P4 스포츠 B1 /
  P5 청년 B1 / P6 깊이 읽기 B2 / P7 말 공부 A2·B1·B2 / P8 시험과 답.
- 150 exercises (P1 10, P2–P6 18 each, P7 12, P8 38); levels A2 50 /
  B1 73 / B2 27; numbering continuous 1–150, P8 answers from the registry.
  P8 writing key prints as `150. ✓ …` by design.
- Images: same 6 printed PD/CC0 files as core (see `assets/CREDITS.md`);
  `assets/flu.jpg` copied but not printed, as in the core.
- Print PDF: CairoSVG render, slimmed (flate_to_jpeg q80 + font_dedup).
  Web PDF: `tools/webpdf.py`, slimmed (flate_to_jpeg q80), text layer
  byte-identical to print.
- Excerpt seed (ko family, verbatim, exercises=150): 「12월 31일 목요일 밤,
  보신각 종이 울려요. 자정에 서른세 번 울려요. 1월 1일 금요일 아침에는
  첫 해가 떠요.」

## Contents (same as core-ko; Dutch is the explanation layer only)

- **P1 표지 (A2)** — Bosingak bell 33 strikes Thu night, first sun Fri
  7:31 at Ganjeolgot, three-day break; Lotte fireworks 28,000, Gayo
  Daejejeon 37 acts; calendar, contents, word 제야, briefs, quiz 7–10.
- **P2 생활 (A2)** — sunrise times, Seoul midnight map, Sinjeong vs
  Seollal/tteokguk, weather outlook 40/40/20, crowd safety, DDP photo.
- **P3 문화 (A2→B1)** — six year-end broadcasts Dec 29–31, MBC Gayo
  Daejejeon, SBS Gayo Daejeon two-night promise, concerts.
- **P4 스포츠 (B1)** — 농구영신 Anyang KGC vs Seoul Samsung Dec 31 21:30,
  CGV Yongsan viewing party 20:30, New Year V-League, winter safety.
- **P5 청년 (B1)** — Stray Kids Gocheok Jan 1–2, BTS live viewing
  Dec 29, diary/Mandalart, red sheep year + Trend Korea 2027 outlook,
  Golden Disc voting deadline Jan 3.
- **P6 깊이 읽기 (B2)** — numbers changing Jan 1 (minimum wage 10,700,
  pension 10%), year-end tax settlement, crowd management 17 places,
  KDCA flu week 50, official-estimate bar chart.
- **P7 말 공부** — A2 weekday/date -에, B1 -부터 -까지, B2 -번/-회;
  error clinic; pattern -기 전에; disclosed editor's-example letter;
  8 verbatim quotes with Dutch translations; VOL.11 preview.
- **P8 시험과 답 (38)** — timeline/general/reading/sentence-building/
  translation (Q137–139 Dutch keys; Q140 NL→KO) / matching /
  dialogue / writing (model 161 chars) + all 150 answers with
  Dutch notes.

## Translation scope

- Dutch (native rewrite, de/het, verb position, prepositions, Dutch
  time `7.31 uur`, decimal comma `48,6`, thousands dot `10.700`):
  glosses (`Uitleg — ` prefix), exercise instructions and type names,
  box-title and band glosses, furniture, foot/page lines, P7 quote
  translations, error-clinic and pattern notes, reader-letter
  disclosures, And-you prompts, answer-key notes, ABSTRACT.txt.
- Type labels: Zinnen aanvullen 48, Meerkeuze 52, Woorden koppelen 16,
  Meerkeuze in de tekst 13, Zinnen bouwen 8, Zinnen omvormen 4,
  Juist of onjuist 4, Vertalen 4, Schrijven 1.
- Korean (byte-identical to core): articles, headlines, stems, keys
  (except Q137–139), facts, captions and credits, P7 teaching
  paragraphs, example letter, model text, TO-FILL markers and
  surrounding wording, section heads, box titles' Korean part,
  exercise instruction glosslines.
- Translation keys: Q137 `Op donderdagavond 31 december luidt de
  Bosingak-klok.` / Q138 `Tteokguk hoort echt bij het Koreaanse
  nieuwjaar.` / Q139 `Het nieuwe jaar verwelkomen in de basketbalhal.`
  Q140 stem: `Van vrijdag tot en met zondag zijn er drie vrije dagen.
  → ___` (key stays Korean, as in core).
- Map: 251 entries / 487 literal replacements, count-verified two-phase
  (`scratch-fanout-ko-nl/map.json` + `apply_map.py`), plus 9
  gloss-shortening fixes and 3 box-title shortenings (see
  `proofread-round1.md`). Build sources edited only via exec Python
  scripts with count assertions.

## TO-FILL markers printed (14, one-to-one and same order as core)

1. P2 sunrise final table [TO-FILL 2026-12-31]
2. P2 DDP countdown start time [TO-FILL 2026-12-31]
3. P2 sunrise short-term forecast [TO-FILL 2026-12-29]
4. P3 award winners/results [TO-FILL 2026-12-31]
5. P3 SBS entertainment-award start time [TO-FILL 2026-12-30]
6. P3 SBS drama-award start time [TO-FILL 2026-12-31]
7. P3 MBC Gayo Daejejeon stage order [TO-FILL 2026-12-31]
8. P3 SBS Gayo Daejeon two-night stage results [TO-FILL 2026-12-25]
9. P3 KBS entertainment-award MC confirmation [TO-FILL 2026-12-26]
10. P4 basketball result [TO-FILL 2026-12-31]
11. P4 V-league official matchups/times [TO-FILL 2027-01-01]
12. P5 BTS live-viewing remaining seats [TO-FILL 2026-12-29]
13. P6 monthly-rent tax credit / tax-law promulgation [TO-FILL 2026-12-31]
14. P6 KDCA flu week 51 numbers [TO-FILL 2026-12-24]

None pre-written; Dutch layer adds no result, time or figure beyond core.

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ko-nl`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ko-nl`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(atomic mkdir + owner.txt, MemAvailable ≥500MB gate — lock released and
retried when below gate; own lock only, 1s foreground poll).

```
python run.py                       # content*.py -> svg/, TOTAL 150, zero warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2026-w53-ko-nl 2026-w53-ko-nl.text.md \
  "Lucerna Koreaans weekblad VOL.10 — oudejaarsklok · eerste zon · drie vrije dagen"
sh <scratch>/render_driver.sh       # render.py (cards + print-raw) + webpdf.py (web-raw), lock-gated
python tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
python tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL10.pdf
python tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf Lucerna-VOL10-web.pdf
# gates (from weekly-git/tools/)
python freeze.py baseline --build ../production/2026-w53/core-ko \
  --core-svg ../production/2026-w53/core-ko/svg --out <scratch>/freeze-base
python freeze.py diff --core-svg ../production/2026-w53/core-ko/svg \
  --edition-svg ../production/2026-w53/2026-w53-ko-nl/svg --json <scratch>/freeze-diff.json
python p8.py extract --p8 <edition>/svg/p8-siheom.svg --total 150
python p8.py compare --core-p8 <core>/svg/p8-siheom.svg \
  --edition-p8 <edition>/svg/p8-siheom.svg --total 150
python occlusion_audit.py <edition>/svg/ --core <core>/svg
python boxtitle_check.py <edition> --json-dir <scratch>
python spill_sweep.py <edition> --json-dir <scratch>
python style_check.py <edition>/Lucerna-VOL10.pdf <edition>/svg
python pdf_edge_scan.py <edition> --json-dir <scratch>
python check_core.py; python check_gloss.py   # in edition dir
```

## Measurements (2026-12-21, final build)

- Core (recomputed, matches core KIT / round-4 FINAL): text 40,171 B
  `6ee08fe7d62c35ad77ddd6a69b4185527940c48c894ae0b77aa03a5eee18ff54`;
  print 790,098 B
  `6f74232f6a40a259f2ed7e39e80bcb2229153a43d6da9ed774e4cddc6c2bfade`;
  web 1,538,824 B
  `a16e7957f5c6e0576fabd6e87054134ed94ec2f77a062d3d96c350361e5b5596`;
  ABSTRACT 348 B
  `c8322f52cd1fca4cc66a6b6c632c7efc97225c8ebd1298ac1d65b9cf13c9f846`.
- Edition print PDF (slimmed): 653,379 B (<1MB),
  sha256 `9ab6ecf557ede4f1fd7f9654f10cc446457e4613323fe3d74fd336c7bd15e1e7`.
  Raw render 9,087,877 B → flate_to_jpeg q80 → font_dedup 653,384 B.
- Edition web PDF (slimmed): 1,228,356 B (<7MB),
  sha256 `ba861201952f9d150029689b32ffaca86d0e48a2df2dd8b626915a1e1639e683`.
  Raw 2,320,311 B → flate_to_jpeg q80 1,228,356 B.
- pdftotext print = web byte-identical, 52,583 B (>0); raw vs slimmed
  print and web text byte-identical. Raster mean-abs diff raw vs slimmed
  at 100dpi: print max 0.000081, web max 0.000289 (both ≤0.0005).
- text.md: 41,047 B, 1,145 lines, 563 items, pages 1–8,
  sha256 `9d0f0c2f3034763f7a242b73dd3df50b2d59ce5c9fdc8b4ed543f22863cbf606`.
  0 Han ideographs, 0 U+FFFD, 14 TO-FILL markers in core order.
- ABSTRACT.txt: 664 B, Dutch single line, no ASCII double quotes,
  sha256 `a184600054bbf0cd0460b547c72ddd2c5e1df66ddead586f0223b232ce571c26`.
- Registry: TOTAL 150; A2 50 / B1 73 / B2 27; by page
  10/18/18/18/18/18/12/38; model 161 chars.
- Flow ends (final build): P1 headline 1765/1828, weekend 2212/2290,
  quiz 2491/2540; P2 feature 1497/1540, ex 2309/2580; P3 feature
  1485/1560, ex 2113/2580; P4 feature 1084/1180, ex 2053/2580;
  P5 feature 1550/1560, ex 2255/2580; P6 feature 1168/1180,
  ex 2194/2580; P7 a2 1023, b1 1116, b2 1056 (bottom 1560),
  col3 1744.3, teaser 2486.3; P8 ex 531/1252, keys 2502/2540.
  Zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- P8 last answer baseline: 1896.64 pt (page height 2025 pt, footer
  baseline 1968 pt). P8 answer min font 9.98pt (floor 9.75pt);
  whole-doc min 9.98pt (P8); p1–p4/p7 11.62, p5–p6 12.75
  (PyMuPDF, slimmed print PDF).

## Mechanical gates (final build)

- run.py: TOTAL 150, zero warnings (run4.log).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged. freeze.py diff rc=0: added CJK = 5 chars, all
  Korean particles quoted in Dutch P7 clinic/pattern notes
  (날·에·기·번·전, adjudicated explanation-layer); 484 added Latin
  strings, all explanation-layer/furniture; removed strings all Chinese
  explanations/furniture. Korean target layer unchanged outside the
  explanation layer.
- p8.py extract: noted set 150/150. p8.py compare: **CLEAN**,
  missing=[], extra_count=0, uncertain=[], **keydiff=[137, 138, 139]**
  (translation keys only; note-set equal to core).
- occlusion_audit.py: selftest OK (6 planted classes fired), **0 flags**,
  NEW vs core 0.
- boxtitle_check.py: 77 titles, 1017 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep.py: 53 boxes, 0 SPILL / 390 OBSERVE
  (adjudicated non-spill).
- style_check.py rc=0: 8 pages, P8 min font 9.98pt, paper #fbfaf6,
  badges 138 (A2 44 / B1 70 / B2 24), no badge mismatches, badge
  non-ASCII none; fills outside palette are the inherited core
  moth/chart colours.
- pdf_edge_scan.py rc=0: 8 pages, 0 TOUCH, 0 NEAR.
- check_core.py: gloss fails 0, P7 phrases 8/8 verbatim, orphan
  issues 0. check_gloss.py: gloss fails 0. Every glossed word occurs
  in its article body.
- Dates/weekdays verified with `date -d` (Asia/Seoul): 2026-12-24 Thu,
  12-25 Fri, 12-26 Sat, 12-28 Mon, 12-29 Tue, 12-30 Wed, 12-31 Thu,
  2027-01-01 Fri, 01-02 Sat, 01-03 Sun, 01-09 Sat, 01-10 Sun,
  01-15 Fri, 02-04 Thu, 02-07 Sun — Dutch layer agrees
  (31 december donderdag, 1 januari vrijdag).
- 8 cards viewed in full (p1–p8), incl. Korean glyph check: KR glyphs
  throughout, no SC-shaped glyphs, no tofu; fixes below re-viewed.

## Proofread

Builder self-proofread round 1 (`proofread-round1.md`): 9 gloss
shortenings (P5 feature overflow 1703→1550), 3 box-title shortenings
(P1/P2 titles clipped at box edge), badge moved y=402→390 to clear the
moth; whole issue rebuilt, re-rendered, all gates re-run green.
Independent proofreading still required. Not FINAL.

## Fix round (proofread-round2, 2026-12-21)

Coordinator-adjudicated 7 Dutch-layer fixes applied (`FIX-LOG.md`);
Korean frozen layer untouched. Rebuilt/re-rendered whole issue, all
gates re-run green (run.py TOTAL 150 zero warnings; freeze added CJK
5 particles, Han 0; p8 150/150 CLEAN keydiff [137,138,139]; occlusion
0; boxtitle 0 DEFECT; spill 0; style rc=0; edge 0; pdftotext print=web
52,583 B byte-identical; pdffonts no SC face; 8 cards viewed, 7 fixes
on page, no overflow, KR glyphs). New four SHA in Measurements above.
Not FINAL — fresh independent round still required. No git/insert/
index.json change.
