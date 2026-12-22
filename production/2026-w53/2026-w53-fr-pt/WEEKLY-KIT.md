# WEEKLY-KIT — Le Lucerna · French Weekly VOL.10 · Portuguese (pt) explanations

- Target fr, reader native pt (European Portuguese), slug fr-pt, week 2026-12-28–2027-01-03, VOL.10, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round4-independent.md, whole round zero issues).
  Core four SHA recomputed at start and end, all match core KIT: text d1243f2e…04a6 (48,087 B);
  print 6092964d…0531 (567,417 B); web f9138649…da3 (314,477 B); ABSTRACT a212249a…ec60 (376 B).
- Reference edition: 2026-w52-fr-pt (same pair, VOL.9→VOL.10) — furniture, badge, gloss prefix
  `Nota — `, footer `TEXTOS EM FRANCÊS　EXPLICAÇÕES EM PORTUGUÊS`, `Página {n} de 8`,
  `VOL. 10　Nº 10`, _D5_READER latin, PDF naming La-Lucerna-VOL10-fr-pt.pdf, ABSTRACT framework.
- Only expl.py differs from core (309 keys: 289 translated European Portuguese native-written,
  20 unchanged — stem_e1–e5 frozen French reformulation stems, MICRO-DRILLS ×2, BOÎTE À OUTILS,
  note_wrap, and 11 notes identical in both languages), plus svglib.py _D5_READER cjk→latin and
  render.py print PDF name. content*.py/bslib4.py/dump_reg.py/run.py byte-identical to core (cmp).
  Translation map: scratch-fanout-fr-pt/map.json (315 literal entries incl. 3 post-build fixes,
  two-phase apply_map.py, count-verified on a copy before writing).
- Exercises 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23). Registry vs core: only note fields
  (139) and #150 writing key differ; all answer keys/stems/levels/pages identical.
- Publish metadata for the publisher (not applied here): exercises=150; excerpt verbatim from the
  published donor fr-de frontmatter, space before the colon preserved:
  "Cette année, la Saint-Sylvestre tombe un jeudi. Le lendemain, vendredi 1er janvier, est un jour férié : le week-end dure donc trois jours, jusqu'au dimanche 3 janvier."
- TO-FILL: 14 literal markers preserved verbatim, same values and order as core (11 items):
  P1 vœux du président [TO-FILL 2026-12-31], transports gratuits Île-de-France [TO-FILL 2026-12-30];
  P2 échantillon CSA/Chavin [TO-FILL 2026-12-27], Bison Futé horaires [TO-FILL 2026-12-30],
  enneigement [TO-FILL 2026-12-28]; P3 entrées premier week-end cinéma [TO-FILL 2027-01-04];
  P4 résultats Ligue 1 [TO-FILL 2027-01-03], résultats Top 14 [TO-FILL 2027-01-03]
  (P8 cloze repeats the weekend-results marker); P5 place Coupe de France Clermont/Red Star
  [TO-FILL 2027-01-08]; P6 promulgation du budget [TO-FILL 2026-12-31] ×2 (article + calendrier),
  dates présidentielle [TO-FILL 2027-01-03], échantillon Harris [TO-FILL 2026-12-27].
  Grep: text.md 14, SVG 14, pdftotext print 14. None pre-written.
- French colon spacing checked page by page in the rendered SVGs: every core French "word :"
  keeps its space before the colon; the three lines beginning ": …" (P2, P5, P7) are the core's
  own frozen wraps, identical in core and edition, no new instance. Portuguese glosses use
  Portuguese colon style (no space before), as W52 fr-pt.
- .text.md internal-semantics grep (SOP/proofread/core-/slug/week/cover/excerpt/abstract/github/
  lint/scratch/VOL.9): 0 hits.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-fr-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL10-fr-pt.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web> <out>
```
text.md exported from SVG text runs in document order (exporter verified byte-identical on the
core text.md first); header Portuguese. ABSTRACT.txt single line, no ASCII double quotes.
Dates/weekdays verified with `TZ='Europe/Paris' date -d` (2026-12-28 Monday, 2026-12-31 Thursday,
2027-01-01 Friday, 2027-01-03 Sunday, 2027-01-04 Monday, 2027-01-06 Wednesday, 2027-02-01 Monday).

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
- Fixes during build (no content*.py change): boxtitle DEFECT ×2 → 0
  (`une journée — uma jornada do campeonato` → `une journée — jornada do campeonato`;
  `un monde ouvert — imenso para explorar` → `un monde ouvert — imenso a explorar`);
  P1 agenda subtitle shortened (`O programa de 28 de dezembro a 3 de janeiro` overflowed its
  cream box on the card → `De 28 de dezembro a 3 de janeiro`), re-rendered and re-viewed.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 26 chars, all U+3000 fullwidth furniture separators,
  no CJK glyphs; removed strings are the French explanation layer only.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra=0, keydiff=[150] (translated
  writing label). P8 answer min font 11.25 pt; last content baseline y=1913.46 pt, bbox bottom
  1916.4 pt / 2025 pt (footer baseline 1968 pt), measured with PyMuPDF on the print PDF.
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 38 titles, 283 body
  lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep: 33 boxes, 102 candidates,
  0 SPILL / 102 OBSERVE.
- pdftotext print vs web byte-identical (48,958 B, sha256 306ebbc2…), unchanged by JPEG
  passthrough (fat/thin both).
- Print PDF 572,125 B after flate q80 (from 3,033,158 B), render mean-abs-diff worst page
  0.000023. Web PDF 319,183 B after flate q80 (from 977,013 B), worst page 0.000240.
  Both under the 0.0005 gate at q80.
- pdffonts web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC subsets + DejaVu Sans
  embedded (fullwidth separators); reader layer Latin (Newsreader), no tofu seen on cards.
- 8 cards viewed: no overflow/overlap/footer intrusion; images credited as core.
- Render lock: claimed atomically twice by this builder (owner.txt read back, available memory
  1,413 MB then 1,707 MB, ≥500 MB gate), released by this builder only; no other lock touched.

## Files & SHA256
- 2026-w53-fr-pt.text.md — 48,341 B — 72bc4fef8f06150194126b321c482afd5cf5adf09edc6313b676368b0a079b8a
- La-Lucerna-VOL10-fr-pt.pdf — 572,125 B — 78f180c63be3340c17ae5613019ba78f5880418624b0a0dee1fe0d2a292a0e50
- La-Lucerna-VOL10-fr-pt.web.pdf — 319,183 B — 33f2ef16edec30d4a1fba503e7756792da87f160d39eea7db00a7de318d4e9fb
- ABSTRACT.txt — 384 B — 1a390fbd8d2740d0d26c392996ad3cbf8a90e07b882c2c246143e7b97534aac0

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
