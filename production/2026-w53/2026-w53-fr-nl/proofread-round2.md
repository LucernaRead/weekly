FINAL — W53 fr-nl independent proofread, whole round, zero issues.

Independent proofreader (fresh, sceptical). Read SOP.md in full, the proofreader
brief, this edition's WEEKLY-KIT.md / ABSTRACT.txt / proofread-round1.md /
SYNC-LOG.md, and core-fr WEEKLY-KIT.md. No files changed except this report;
evidence in scratch-proof-fr-nl/ (qc/ created, unused — cards read directly).

## Four SHA recomputed (edition + core, all match dispatch/KIT)
- text 48,040 B 165f0830f150b7de4f91ba73eec1c0c0fc8348c4f2c122203e4ba47cbdefb49c
- print 570,385 B e89447bd6f61d7170d385ac881bb47415afc61e41eac3a6c303902eeae610d80
- web 317,458 B 746841e90db741ce63ed129c7beb18d9300f56b4dac3f39feed3a24ad2a3cb62
- ABSTRACT 393 B 76fec931d75ccc9f7b070e7354970a859f74526aede38e5bb73ce791f44b8576
- core: text 48,087 B d1243f2e91b09d1c981810554ce904aa7ec36a276fac10fcf2fe9a05970404a6;
  print 567,417 B 6092964d8e5e6deeb47148f3914c51ff611f54a2ee28fbd3cff1c7c8c5f00531;
  web 314,477 B f91386495526311f1b1fa70b65477f73e8aab96a9d634bc5e0b656fc94226da3;
  ABSTRACT 376 B a212249aca562a8650af3daa9760bcdc61c0ad46a5c647c0548e015abdabec60.

## French freeze
- cmp byte-identical to core: content12/34/56/7/8.py, bslib4.py, run.py,
  dump_reg.py; all 5 assets identical. Only diffs: expl.py (Dutch layer),
  svglib.py _D5_READER cjk→latin, render.py print-PDF name.
- expl.py: 309 keys both, same key set; unchanged keys are note_wrap,
  MICRO-DRILLS ×2, NIVEAU A2/B1/B2, BOÎTE À OUTILS, stem_e1–e5 (French
  reformulation stems byte-identical), and 9 language-neutral note fragments
  (nous/tu/vous arrows, jamais + ne ×2, Concarneau – PSG, Endoume – Lyon,
  Si + imparfait, Prévu que + indicatif).
- freeze.py baseline (core): 8/8 SVGs byte-identical, core integrity re-hash
  unchanged. freeze.py diff core→edition: added CJK 26 chars, all U+3000
  fullwidth furniture separators, visible CJK 0; removed strings are the
  French explanation layer only.
- Registry (dump_reg.py run in scratch copies only): 150 = 150; diff vs core
  is note fields (141) and key #150 only (Dutch writing label «Open vraag —
  de punten staan in het schrijfkader, het model in het kader ernaast»).
  Levels A2 51 / B1 76 / B2 23; pages 10/15/18/18/17/18/12/42. All 150 keys
  re-read against stems in text.md — consistent.

## Dutch explanation layer (read page by page, P1–P8 + ABSTRACT)
- de/het, verb-second and subordinate-clause order, prepositions checked
  throughout (e.g. het minimumloon, het verborgen voorwerp, het aftellen;
  «toen dit nummer naar de pers ging, was er nog geen tekst … binnen»;
  «de jongste verstopt zich onder tafel en zegt wie elk stuk krijgt»).
- Dutch conventions: times 19.00 / 20.45 / 21.10 / 17.00 / 21.00 uur in notes
  and date box; 46% without space; 1.605 with thousands dot; no French
  decimal comma or «20 h 45» form leaked into Dutch strings; dates
  «vrijdag 1 januari», «zondag 3 januari — Lens – PSG om 20.45 uur».
- Furniture re-run `tables.py furniture nl --target fr --week 2026-w53` and
  compared programmatically with expl.py: badge, footer, page_line
  «Pagina {n} van 8», gloss_prefix «Uitleg — » all exactly equal (incl.
  U+3000 separators). Print: badge pairing visible P1, footer pairing every
  page, Pagina 1–8 van 8 each once, Uitleg — on P1–P6 gloss boxes.
- ABSTRACT: Dutch, single line, no ASCII double quote; VOL.10, 150
  oefeningen, A2–B2, 28 december 2026 tot en met 3 januari 2027, topics all
  from this issue (oudejaarsavond, maand zonder alcohol, galette vóór
  Driekoningen, Ligue 1/Top 14 2–3 januari, games, 1 januari).
- No residual non-Dutch explanation; French retained only as core layer,
  exercise stems/options, captions, and the frozen stems above.

## TO-FILL, P8, gloss, arithmetic, dates
- TO-FILL: 14 markers in text.md and 14 in print pdftotext, whitespace-
  normalised sequence identical to core, same order, none pre-filled:
  2026-12-31, 2026-12-30, 2026-12-27, 2026-12-30, 2026-12-28, 2027-01-04,
  2027-01-03, 2027-01-03, 2027-01-08, 2026-12-31, 2027-01-03, 2026-12-27,
  2026-12-31, 2027-01-03 (P6 timeline marker in Dutch: «Afkondiging van de
  begroting: [TO-FILL 2026-12-31]»).
- p8.py compare: CLEAN, missing=[] extra=0 uncertain=[], keydiff=[150] only.
  p8.py extract: noted 121/150, same set as core and as fr-en (PRINT_NOTES
  core design, recorded in core/edition KIT — not a defect).
- Gloss terms (36 checked: Saint-Sylvestre … prévu, décision) each occur in
  the body text; word-box terms likewise.
- Arithmetic: 25+21=46; 497/4 075≈12,2% («environ 12 %»); galette 39/6,
  22,50/6, 15/4 consistent; censure votes 119/149/120/142 < 288; Harris
  31–32 / 18–19 / 17–18, gap ≤1 point; Smic 12,51 €/h ≈ 1 897,35 €/mois.
- Weekdays re-verified with TZ='Europe/Paris' date -d: 2026-12-28 Mon …
  2027-01-03 Sun, 01-04 Mon, 01-06 Wed, 01-09 Sat, 01-10 Sun, 01-15 Fri,
  01-28 Thu, 02-01 Mon, 02-02 Tue, 04-18 Sun, 05-02 Sun; 2026-12-16 Wed,
  12-18 Fri, 12-19 Sat, 12-20 Sun, 12-27 Sun — all match print, Dutch
  weekday names included.

## Mechanical gates (self-run, logs in scratch)
- occlusion_audit: selftest 6 classes fired, 0 flags.
- boxtitle_check: 38 titles, 285 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep: 33 boxes, 105 candidates, 0 SPILL / 105 OBSERVE.
- style_check rc=0: 8 pages, P8 min font 11.25 pt, visible CJK 0, badges
  134 (A2 48 / B1 66 / B2 20), no badge mismatches, Latin-only.
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical (48,638 B each); both PDFs 8 pages,
  1462.5×2025 pt; web fonts embedded subsets (Newsreader, UnifrakturMaguntia,
  Noto CJK SC for fullwidth separators, DejaVu Sans).

## Cards and outward face
- All 8 cards viewed individually: no overflow, overlap, footer intrusion or
  tofu; images match captions/credits (Arc de Triomphe CC0 P1, Serre
  Chevalier Domaine public P2, galette CC0 P3, Lens–PSG archive sept. 2020
  CC0 P4); contents box, cross-page references and level badges consistent.
- No internal semantics outward: no slug/week-code/SOP/proofread/lint/scratch
  strings in text.md or ABSTRACT (only the by-design TO-FILL markers, as core).

Verdict: FINAL. Zero problems in this whole round.
