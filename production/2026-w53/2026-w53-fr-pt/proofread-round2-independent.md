FINAL

# Proofread round 2 — independent, W53 fr-pt (VOL.10)

Independent full-round proofread on the rendered edition (8 cards viewed page by
page, full visible text read in .text.md, Portuguese layer checked key by key
against the French core layer). Zero issues found.

## Four SHA recomputed — all match the dispatch/KIT verbatim
- 2026-w53-fr-pt.text.md — 48,341 B — 72bc4fef8f06150194126b321c482afd5cf5adf09edc6313b676368b0a079b8a
- La-Lucerna-VOL10-fr-pt.pdf — 572,125 B — 78f180c63be3340c17ae5613019ba78f5880418624b0a0dee1fe0d2a292a0e50
- La-Lucerna-VOL10-fr-pt.web.pdf — 319,183 B — 33f2ef16edec30d4a1fba503e7756792da87f160d39eea7db00a7de318d4e9fb
- ABSTRACT.txt — 384 B — 1a390fbd8d2740d0d26c392996ad3cbf8a90e07b882c2c246143e7b97534aac0

## Portuguese explanation layer (page by page, rendered)
- All 309 expl.py keys compared with core-fr: 289 translated, 20 unchanged
  (frozen French reformulation stems e1–e5, MICRO-DRILLS ×2, BOÎTE À OUTILS,
  note_wrap, 11 notes identical in both languages; vol_line identical).
  No qualifier dropped in translation (checked e.g. g1–g6 glosses, bridges,
  grammar points, courrier comment/disclosure, writing instruction, all
  printed P8 notes); shortened furniture (P1 agenda subtitle, P7 phrases
  head) loses no fact.
- European Portuguese throughout: desporto, râguebi, saldos, equipa,
  inquérito, facto, pormenores, Bordéus, Campos Elísios, enclitic forms
  (esconde-se, segue-se, tiram-se, comparam-se, esperam-se, lê-se, vê-se),
  formal você imperatives, as W52 fr-pt furniture (Nota —, TEXTOS EM
  FRANCÊS / EXPLICAÇÕES EM PORTUGUÊS, Página {n} de 8, VOL. 10 Nº 10).
- Gloss headwords: every headword in g1–g6, the three bridge notes and the
  three mots lists occurs in the same page's French body text (stem-checked
  programmatically, 68/68 present).
- No residual non-Portuguese explanation; French retained only as target
  text, section heads and quoted forms, as in W52 fr-pt.

## French layer / colon spacing
- content*.py/bslib4.py/dump_reg.py/run.py byte-identical to core (cmp);
  svglib.py differs only _D5_READER cjk→latin, render.py only the print name.
- freeze.py baseline (scratch copy): 8/8 core SVGs byte-identical, core
  integrity re-hash unchanged. freeze.py diff core→edition: added CJK = 26
  chars, all U+3000 furniture separators, no CJK glyphs; removed strings are
  the French explanation layer only — French frozen, zero drift.
- Colon spacing audited on every SVG text node, page by page: every French
  "word :" keeps its space before the colon. The three line-initial ": …"
  wraps (P2 ": la galette lundi 28…", P5 ": les rumeurs vont vite…",
  P7 ": « Dimanche 3 janvier…") are the core's own frozen wraps, identical
  in core and edition; no new instance. All 115 no-space colons in the
  edition are Portuguese gloss/note colons (Portuguese style), listed and
  inspected individually; none is a French colon that lost its space.

## Answers three-way, 150/150
- Registry dumped from a scratch copy (never run in the edition dir):
  TOTAL 150, numbering 1–150 continuous, levels A2 51 / B1 76 / B2 23,
  pages 10/15/18/18/17/18/12/42. Vs core registry only 139 note fields and
  the #150 writing key differ; all keys/stems/levels/pages identical.
- Every registry key appears verbatim in the printed P8 answers (.text.md
  answer section); keys re-derived against stems/articles while reading.
- p8.py compare: CLEAN, noted 121/150 both core and edition, missing=[]
  extra=0, keydiff=[150] (translated writing label) — note-set equality
  holds; 121/150 is the core PRINT_NOTES design, adjudicated, not a gap.

## Mechanical gates (self-run)
- occlusion_audit.py: selftest OK (6 classes fired), 0 flags.
- boxtitle_check.py: 38 titles, 283 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep.py: 33 boxes, 102 candidates, 0 SPILL.
- pdftotext print vs web byte-identical (48,958 B, sha256 306ebbc2…);
  both PDFs 8 pages, 1462.5×2025 pt; web fonts embedded (Newsreader,
  UnifrakturMaguntia, Noto CJK subsets for fullwidth separators, DejaVu);
  no tofu on cards. P8 min answer font 11.25 pt; last content bbox bottom
  1916.4 pt, footer below — no footer intrusion.
- 8 cards viewed: no overflow, overlap, clipped box title or footer
  intrusion; images match captions and credits (Arc de Triomphe CC0,
  Serre Chevalier PD, galette CC0, Lens–PSG archive 2020 CC0).

## TO-FILL, internal semantics, metadata, dates
- TO-FILL: 14 markers / 11 items, same values and same order as core
  (normalized sequence compared), in .text.md, SVG and print PDF text;
  none pre-written, surrounding Portuguese states no outcome.
- .text.md internal-semantics grep (SOP/proofread/core-/slug/cover/excerpt/
  abstract/github/lint/scratch/VOL.9/saved,/exercises so far/placeholder,
  word-boundary): 0 hits.
- Publish metadata: excerpt verbatim from published donor fr-de
  frontmatter, space before colon preserved ("…est un jour férié : le
  week-end…"); exercises=150.
- ABSTRACT.txt: single line, no ASCII double quotes, Portuguese, topics/
  count/levels/dates match the issue.
- Dates/weekdays with TZ='Europe/Paris' date -d: 2026-12-28 Mon,
  12-30 Wed, 12-31 Thu, 2027-01-01 Fri, 01-02 Sat, 01-03 Sun, 01-04 Mon,
  01-06 Wed, 01-08 Fri, 01-09 Sat, 01-10 Sun, 01-15 Fri, 01-28 Thu,
  02-01 Mon, 02-02 Tue, 04-18 Sun, 05-02 Sun — all Portuguese date lines
  and answer notes agree.

Verdict: FINAL — whole round zero issues.
