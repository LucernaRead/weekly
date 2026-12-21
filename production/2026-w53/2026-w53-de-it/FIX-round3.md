# FIX round 3 — 2026-w53-de-it (2026-12-21)

Fixes for independent proofread round 2 (`proofread-round2-independent.md`,
NOT FINAL, 5 items). All five in the Italian explanation layer / ABSTRACT;
German frozen text, prompts, keys and notes untouched (reg.json byte-identical
before/after; freeze before→after: P1/P2/P4/P5/P6/P8 zero string diff,
P3 +2/−1, P7 +3/−3).

Pre-fix four SHA verified identical to dispatch/KIT before touching anything.
Source strings in the build matched the report's quotations exactly (no
discrepancy). Applied via exec Python literal-replace script, two-phase,
count assertion = 1 per item, nothing written on mismatch.

## The five fixes (source string → new string)

1. `content7.py` P7 intro (semantic defect):
   - old: „Tutto in questa pagina è in tedesco: lezioni, esempi, esercizi e
     lettere dei lettori. Le spiegazioni sono brevi e semplici —
     corrispondono al livello della colonna.“
   - new: „Lezioni, esempi, esercizi e lettere dei lettori sono in tedesco.
     Le spiegazioni, in italiano, sono brevi e semplici — corrispondono al
     livello della colonna.“ (report wording verbatim)
2. `content7.py` P7 SÄTZE DER WOCHE subtitle (agreement):
   - old: „Citato alla lettera dagli articoli di questo numero — con il
     numero di pagina“
   - new: „Citate alla lettera dagli articoli di questo numero — con il
     numero di pagina“
3. `ABSTRACT.txt` (article before s+consonant):
   - old: „… San Silvestro e Capodanno a Berlino, i Sternsinger a Münster, …“
   - new: „… San Silvestro e Capodanno a Berlino, gli Sternsinger a
     Münster, …“
4. `content7.py` P7 Fehlerklinik subtitle (gender-neutral):
   - old: „Quattro errori frequenti di chi studia — correggili prima da
     solo, poi confronta“
   - new (final sentence): „Quattro errori frequenti di chi studia —
     correggili prima per conto tuo, poi confronta“
5. `content34.py` P3 FESTWÖRTER gloss:
   - old: „die Kreide — ci si scrive sulla porta“
   - new: „die Kreide — il gessetto con cui si scrive sulla porta“
     (wraps to two lines in the box; P3 flow ends unchanged, card checked)

## Rebuild

Whole edition re-rendered (8 pages): run.py (TOTAL 150, zero warnings) →
dump_reg.py → render.py + webpdf.py + flate_to_jpeg q80 under
`tools/render.lock.d` (atomic mkdir, owner marker
`w53-de-it-fix-round3-<pid>`, MemAvailable 1,365,572 kB ≥ 500 MB gate,
own lock released after owner check).
Scratch/logs: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fix-de-it/`

## Gates (all re-run, logs in scratch `gates/` + edition `gates/`)

- verify.py rc=0: TOTAL 150, SOP 1.1 style audit True, P7 verbatim OK
  (≥2 each, phrase 1 = 3 incl. MUSTER), forbidden terms none, headline 30/56.
- freeze.py diff core-de→edition rc=0: added CJK = 6 (all U+3000), added
  Latin strings 259 (258 + 1 Kreide wrap line), all explanation layer.
- freeze.py diff before→after rc=0: only P3 (+2/−1) and P7 (+3/−3) changed.
- p8.py compare: CLEAN, 150/150 noted, missing=[], extra_count=0,
  uncertain=[], keydiff=[].
- occlusion_audit.py: selftest OK, 0 flags.
- boxtitle_check.py: 28 titles, 229 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep.py: 32 boxes, 0 SPILL / 89 OBSERVE (adjudicated non-spill).
- style_check.py rc=0: 8 pages, min font P8 9.75 pt, others 11.62–12.75 pt,
  paper #fbfaf6, badges 141 (A2 66 / B1 62 / B2 13) fill matches level,
  visible-text CJK 0.
- pdf_edge_scan.py: 8 pages, 0 TOUCH, 0 NEAR (min edge distance ≥53.6 pt).
- pdftotext print vs web: byte-identical, 46,221 bytes each; both PDFs
  8 pages, 1462.5×2025 pts.
- pdffonts print + web: every font embedded + subset + unicode.
- TO-FILL: 10 markers unchanged (text.md and pdftotext; 4 twice, rest once).
- reg.json byte-identical to pre-fix (keys/notes/numbering untouched).
- All 8 cards viewed in full: P3 Kreide gloss two lines inside FESTWÖRTER
  box, no overflow; P7 intro/subtitles fit, no collision; no overflow,
  overlap or footer intrusion anywhere.

## New final files (SHA-256, lowercase)

- `2026-w53-de-it.text.md` — 45,135 B —
  `f03849db89f6448ea11ee149165261e7900b1139b879aeff18bdceea99313a39`
- `Die-Lucerna-VOL10-de-it.pdf` (print, q80; fat 3,518,980 B) — 643,787 B —
  `09d3a973f3681f935963b9e864fa71eccf0b2a1575f3a7f5bef1a938067034cc`
- `Die-Lucerna-VOL10-de-it.web.pdf` (web, q80; raw 939,747 B) — 330,019 B —
  `ef8e6c1feab2a7a96ab69184abaad7cef1c36726692e9886b6c9c3bd327cfae0`
- `ABSTRACT.txt` — 479 B —
  `62567451660f4a109dc8c3f5801f17add8ca6192cff428edf026f8addb8fe008`

No git, no insert, index.json untouched, nothing published.
Fresh full independent proofread round still required before FINAL (SOP §8.4).
