# WEEKLY-KIT — 2026-w52-ru-pt (VOL.9)

Fan-out edition: target Russian (ru), reader Portuguese (pt). Issue
VOL.9, week of 21–27 December 2026, 8 pages, 150 exercises
(A2 41 / B1 84 / B2 25; by page 10/18/18/18/18/18/12/38).
Russian core layer frozen from core-ru; explanation layer in native
European Portuguese. Built by predecessor, audited and finished by
takeover builder (predecessor errored before rendering; its SYNC-LOG
claimed a render that had not happened — KIT was still the core copy
and no PDFs/cards existed. Takeover re-verified everything, rendered,
and rewrote this KIT. See SYNC-LOG.md.)

## Core (read-only, verified, not modified)

Core dir: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ru/`
FINAL verdict: proofread-round4-independent.md (zero findings).
Four SHA recomputed by takeover, match core KIT exactly:

- text `2026-w52-ru-core.text.md` 74,591 B
  `f8295e3261b1a7f9b5f3df1f1a9f317e4e00e6bd14e494b7bdcfdde1cc9e09f5`
- print `Lucerna-VOL9.pdf` 596,250 B
  `4c965ecf258129daf4c1e80f4e26e9a53850d41f7a68c14021f1739b4a187ae2`
- web `Lucerna-VOL9-web.pdf` 569,015 B
  `15ea7954970013a9504dcbd29ef151a4161aaeee9d3731d6084c3e4f2c666fba`
- ABSTRACT 700 B
  `72a2bceb9ea8fed7e6fcf9909c3b4181a0bed7a4486941742bee148903c000dc`

Contents, sources, image licences, W51 promises: see core KIT.
Images reused from core only (PD/CC0): redsquare_snow.jpg (CC0),
rink_bolotnaya.jpg (CC0), morozko.jpg (Bilibin 1932, PD), moth SVG.

## Translation conventions (explanation layer only)

- Badge pairing visible: masthead/footer "TEXTO EM RUSSO /
  EXPLICAÇÕES EM PORTUGUÊS", footer "SEMANÁRIO RUSSO VOL.9 …
  Página N de 8" on all 8 pages; byline "Redação da Lucerna"
  (P4 "Redação desportiva da Lucerna").
- Russian frozen: articles, headlines, stems, options, keys, TO-FILL
  markers byte-identical (19 markers, same multiset as core);
  added Cyrillic tokens vs core = 0. Portuguese transliteration only
  inside Portuguese notes (Klin, Vologda, Cheliabinsk, Grigorovitch,
  Lokomotiv — CSKA, Masha, Ivan Bilibin).
- European Portuguese throughout (comboio, prendas, dia de folga,
  secção, espetáculo, ecrã-free vocabulary, "a sua vez"); instruction
  person consistent formal imperative (Leia, Complete, Escolha,
  Ligue, Ponha, Junte, Olhe, Transforme, Reformule, Escreva;
  "E VOCÊ?", "A SUA VEZ"). No Brazilian forms found.
- Qualifiers preserved: "cerca de 1 300" (Q51), "mais de 400
  eventos" (Q23), "a partir das 9:00" (Q55), "até 10 de janeiro,
  inclusive" (Q146), "do 20.º para o 9.º lugar" (Q96), "bilhetes
  vendidos antes do primeiro dia", "um dia de descanso transferido"
  (not a feriado).
- text.md first line: "# VOL.9 · Russian text · Portuguese
  explanations"; headings 96 = core 96.

## Build / reproduce

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ru-pt/`
(map.json + apply_map.py + gen_map.py, logs; takeover2/ with takeover
gate logs and render script)

    cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ru-pt
    $PY run.py                       # 8 SVGs, TOTAL 150, 0 warnings
    $PY check_core.py .
    $PY ../../../tools/occlusion_audit.py svg
    $PY ../../../tools/boxtitle_check.py .
    $PY ../../../tools/spill_sweep.py .
    $PY ../../../tools/p8.py compare --core-p8 ../core-ru/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
    $PY ../../../tools/freeze.py diff --core-svg ../core-ru/svg --edition-svg svg
    $PY ru_textmd.py . 2026-w52-ru-pt.text.md "VOL.9 · Russian text · Portuguese explanations"

Render (shared render lock, atomic mkdir + owner.txt, available
memory ≥500 MB checked at claim and before each step, own lock only):
render.py → jpeg_passthrough print; webpdf.py → flate_to_jpeg web.
Web flate quality q85: q80 measured worst page p1 0.000533, above the
0.0005 render-diff guide, so q85 used per pre-authorization (shipped
q85 worst page p1 0.000190). Script: scratch takeover2/render_takeover2.py.

## Measurements / gates (takeover re-run, logs in scratch takeover2/)

- run.py rc=0, TOTAL 150, FLOW OVERFLOW 0, HEAD TOO WIDE 0
  (A2 41 / B1 84 / B2 25; by page 10/18/18/18/18/18/12/38; model 84 words).
- check_core: golden 8×2, BAD 0, gloss fails 0, orphan line-starts [],
  same-baseline collisions 0.
- occlusion_audit svg: selftest OK, 0 flags.
- boxtitle_check: 80 titles, 807 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep: 39 boxes, 174 candidates, 0 SPILL.
- p8.py compare: core 150 noted, edition 150 noted, CLEAN,
  missing=[] extra_count=0 keydiff=[] (note-set equal).
- freeze.py baseline (predecessor log): 8/8 core SVGs byte-identical,
  core integrity re-hashed. freeze.py diff (takeover re-run): added
  CJK only U+3000 ×51 (furniture separator); removed strings audited
  = explanation-layer fragments only; Russian core line-audit vs core
  text.md clean (416 added lines are Portuguese layer; stems/keys
  identical, only Q150 open-task note translated).
- Print PDF 8 pages, web PDF 8 pages (1462.5×2025 pt).
  pdftotext print = web byte-identical, 64,270 B each (text layer OK).
  TO-FILL markers in extracted text: 19.
- Render diff raw vs compressed (mean abs, 72 dpi): web q80 worst
  p1 0.000533 (>0.0005 guide) → q85 worst p1 0.000190, p2 0.000051,
  p7 0.000116, others 0, mean 0.000045; gate PASS. Print passthrough
  (A4 150 PPI cap, same method as core): worst p1 0.001573,
  mean 0.000422.
- P8 answer minimum font 9.75 pt; last answer baseline 1911.4 pt
  (118. B — 31 de dezembro); footer baseline 1968.0 pt;
  page height 2025 pt.
- pdffonts: Newsreader / Noto Sans / Noto Serif / UnifrakturMaguntia /
  NotoSansCJKSC embedded subsets, emb/sub/uni yes.
- 8 cards viewed full-page: no overflow/overlap/footer invasion,
  box titles and right edges clean, Cyrillic word spacing normal;
  badge/footer Portuguese on all 8 pages.
- Weekdays date -d verified: 21 Dec 2026 Mon, 25 Fri, 31 Thu,
  1 Jan 2027 Fri, 7 Thu, 10 Sun, 11 Mon, 6 Feb Sat.

## Final files (SHA-256, lowercase)

- `2026-w52-ru-pt.text.md` 69,415 B
  `8254433200d202ec10d139478b72e56a793a261b1ae267a41b6a1b5385f22829`
- print `Lucerna-VOL9-ru-pt.pdf` 603,454 B
  `3130cdec30db00f2475fb4460d7ff84f344ff7c9e2284e9268dba58062b1c509`
- web `Lucerna-VOL9-ru-pt.web.pdf` 601,796 B (flate q85, see above)
  `d04d2f9f5262a6b66961b989354433311231a9cce50b6862b4f3f1c6a71680a8`
- `ABSTRACT.txt` 565 B (Portuguese, single line, no ASCII double quote)
  `3b9b0eeb7e5fda78d937e138ba36dfaf9a93938859b098432a1f6fd62e948cba`

Plus content*.py/bslib4.py/svglib.py/render.py/run.py/ru_textmd.py
sources, assets/, svg/ (8), cards/ (8), SYNC-LOG.md,
proofread-round1.md.

## Fix after independent proofread round 1 (2026-12-15)

Round 1 NOT FINAL, 1 finding: P1 masthead badge line at y=452 ran
under the moth (x 927-1023, y 384.5-455.5), covering "S -" of
"PORTUGUÊS — EDIÇÃO". Fix (content12.py, Portuguese furniture only,
Russian core untouched): badge split into two segments around the
moth - left "TEXTO EM RUSSO  EXPLICAÇÕES EM PORTUGUÊS" ends x=905,
right "— EDIÇÃO PARA LEITORES DE LÍNGUA PORTUGUESA" starts x=1045,
22 px clear of the moth each side, same wording/size/baseline.
Sweep: badge/moth exist only on P1; all 8 footers at y=2624, lowest
image bottom 2194 - no other badge/footer-vs-image overlap (footer
strips and P1 badge crop viewed). Rebuilt SVGs, all gates re-run
(run TOTAL 150 no warnings, check_core golden 8x2 BAD 0, occlusion
0, boxtitle 0, spill 0 SPILL, p8 CLEAN keydiff=[], freeze added CJK
U+3000 x51 only), re-rendered 8 cards + print (jpeg passthrough) +
web (webpdf + flate q85) under the shared render lock (avail
>=500 MB at claim and before each step; flate step re-claimed after
a MEM 416<500 abort). pdftotext print = web 64,270 B, TO-FILL 19.
Awaiting a fresh full independent round; not FINAL until zero
findings.

## TO-FILL (19, carried verbatim from the core)

Same 19 markers, same positions as core-ru (P1 ×2, P2 ×2, P3 ×4,
P4 champions/medallists/KHL scores ×10, P5 train times ×1).
Fill before print per core KIT list; markers kept in Russian.

## Proofread

Builder self-check in `proofread-round1.md` (full Portuguese-layer
read, 150 answers re-derived, 8 cards viewed). NOT independent,
NOT FINAL — coordinator to assign an independent proofreader.
No insert/commit/push; weekly-direct and index.json untouched.
