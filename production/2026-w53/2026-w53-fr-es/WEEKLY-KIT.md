# WEEKLY-KIT — Le Lucerna · French Weekly VOL.10 · Spanish (es) explanations

- Target fr, reader native es, slug fr-es, week 2026-12-28–2027-01-03, VOL.10, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round4-independent.md, whole round zero issues).
  Core four SHA recomputed at start and end, all match KIT/dispatch: text
  d1243f2e91b09d1c981810554ce904aa7ec36a276fac10fcf2fe9a05970404a6 (48,087 B); print
  6092964d8e5e6deeb47148f3914c51ff611f54a2ee28fbd3cff1c7c8c5f00531 (567,417 B); web
  f91386495526311f1b1fa70b65477f73e8aab96a9d634bc5e0b656fc94226da3 (314,477 B); ABSTRACT
  a212249aca562a8650af3daa9760bcdc61c0ad46a5c647c0548e015abdabec60 (376 B).
- Reference editions: 2026-w53-fr-en (same family, Build/Measurements) and
  2026-w52-fr-es (same pair) — furniture, badge, gloss prefix `Nota — `,
  footer `TEXTO EN FRANCÉS　EXPLICACIONES EN ESPAÑOL`, `Página {n} de 8`,
  `VOL. 10　N.º 10`, _D5_READER latin, PDF naming La-Lucerna-VOL10-fr-es.pdf.
- Only expl.py differs from core (309 keys, Spanish native-written; stem_e1–e5 frozen
  French reformulation stems byte-identical; chart_note keeps [TO-FILL 2026-12-31]),
  plus svglib.py _D5_READER cjk→latin and render.py print PDF name. content*.py,
  bslib4.py, run.py, dump_reg.py byte-identical to core (cmp). Translation map:
  scratch-fanout-fr-es/map.json (299 literal entries, 316 occurrences, two-phase
  apply_map.py, count-verified before writing; 16 values unchanged by design).
- Exercises 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23). Registry vs core: only
  note fields (143) and #150 writing key differ; all answer keys/stems identical.
- Images as core, licences as core KIT: Arc de Triomphe CC0, galette CC0, Lens–PSG
  archive Sept 2020 CC0, Serre Chevalier public domain (Domaine public credit on P2).
  Captions remain French (core layer, SOP §6), as W52 fr-es / W53 fr-en.
- TO-FILL: 14 literal markers preserved verbatim (11 items, core KIT table): P1
  president's wishes 2026-12-31, Île-de-France free transport 2026-12-30; P2 CSA
  sample 2026-12-27, Bison Futé times 2026-12-30, snow 2026-12-28; P3 cinema box
  office 2027-01-04; P4 Ligue 1 results 2027-01-03, Top 14 results 2027-01-03
  (P8 cloze repeats the weekend-results marker); P5 Coupe de France Clermont/Red
  Star place 2027-01-08; P6 budget promulgation 2026-12-31 ×2 (article + timeline),
  presidential dates decision 2027-01-03, Harris sample 2026-12-27. Grep: text.md
  14, pdftotext print 14. None filled.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-fr-es
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL10-fr-es.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web> <out>
```
text.md exported from SVG text runs in document order (exporter verified byte-exact
against core text.md); header Spanish. ABSTRACT.txt single line, no ASCII double
quotes. Dates/weekdays verified with `TZ='Europe/Paris' date -d` (2026-12-28 Monday,
2026-12-31 Thursday, 2027-01-01 Friday, 2027-01-03 Sunday, 2027-04-18 Sunday).

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  P1-quiz 2527/2560; P6-ex 2555/2560; P8-keys 2194/2560.
  Fixes during build (boxtitle DEFECT ×4 → 0, no content*.py change):
  head_mots_fetes → PALABRAS DE LA GALETTE; head_mots_tennis →
  MOTS DU SPORT　DEPORTE; mots_tennis/mots_photo lines shortened.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 23 chars, all U+3000 fullwidth furniture
  separators, no CJK glyphs; removed strings are the French explanation layer only.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra=0, keydiff=[150]
  (translated writing label). P8 answer min font 11.25 pt; last answer bbox bottom
  1914.4 pt / 2025 pt (footer clear below), measured with PyMuPDF.
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 38 titles,
  282 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep: 33 boxes,
  0 SPILL / 102 OBSERVE.
- pdftotext print vs web byte-identical (48,867 B, sha256 035f9cdb…), unchanged by
  JPEG passthrough q80 (4 images swapped in each PDF). Render mean-abs-diff
  (72 dpi grey) worst page: print 9.22e-05, web 2.40e-04, both ≤0.0005.
  Print PDF 571,603 B (<1 MB), web 318,694 B.
- pdffonts web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC + DejaVu
  Sans subsets embedded (fullwidth separators); reader layer Latin (Newsreader),
  no tofu on cards. Both PDFs 8 pages, 1462.5×2025 pt.
- 8 cards viewed: no overflow/overlap/footer intrusion; badge pairing visible P1,
  footer pairing every page; images credited as core.
- Render lock claimed/released once by this builder only (atomic mkdir, owner.txt
  read back before rendering, own lock released); memory available 1,594,204 kB
  at claim (≥500 MB gate).

## Files & SHA256
- 2026-w53-fr-es.text.md — 48,267 B — d47525f6d5d4b7a74bf0bdddf02aac31e6cf287522ba4f6aabed31920798707f
- La-Lucerna-VOL10-fr-es.pdf — 571,603 B — 1facc39ff00813cee90190454713a07ac2e3316225fe7e2065064c559063ac87
- La-Lucerna-VOL10-fr-es.web.pdf — 318,694 B — 06288f7a5573b0ea9787f1e2376036d968d8a6597fb57c21874d0a0f0a088027
- ABSTRACT.txt — 393 B — 803bad92428b9ed0deb79d86d0e7218addf588b172671fe67230e423328aae61

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
