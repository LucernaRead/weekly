# FIX-LOG — 2026-w52-it-es — proofread round 2 findings

- Date: 2026-12-14. Source: `proofread-round2-independent.md`
  (NOT FINAL, 4 findings, all in the Spanish explanation layer).
- Scope honoured: only the 4 findings fixed; core Italian layer
  untouched (only P8 SVG/card changed hash; P1–P7 SVG and card
  hashes byte-identical to build 1). No publish, no commit/push,
  `index.json` untouched.
- Method: scratch `map.json` + `apply_map.py` in
  `hidden_files/w52/scratch-fix-it-es-r2/` (two-phase: every quoted
  literal count-verified before any write; 6 replacements applied).
  No `.py` file edited with write/edit tools.

## Fixes (old → new)

1. Deadline «entro il» mistranslated «antes del» → «a más tardar el…»
   (all 4 occurrences in the issue; the two legitimate
   «antes de Navidad» = prima di Natale kept):
   - 89 + 125: «La manovra debe aprobarse antes del 31 de diciembre»
     → «La manovra debe aprobarse a más tardar el 31 de diciembre»
     (`content56.py`, `content8.py`)
   - 91: «La comisión cierra antes del 16 de diciembre»
     → «La comisión cierra a más tardar el 16 de diciembre»
     (`content56.py`)
   - 100: see fix 4 (same note).
2. Answer 58 note: «La final es el mejor partido de la semana»
   → «La final es el partido más bonito de la semana»
   (mirrors core «la partita più bella», key «più bella»)
   (`content34.py`).
3. Answer 41 note: «svelare con avere: ha svelato a los 23 Big»
   → «svelare con avere: ha svelato i 23 Big» (Italian example kept
   intact, identical to core note) (`content34.py`).
4. Answer 100 note: «Sin ley antes del 31 de diciembre entra el
   esercizio provvisorio» → «Sin ley a más tardar el 31 de
   diciembre, entra en vigor el esercizio provvisorio»
   (complete native sentence for core «scatta l'esercizio
   provvisorio») (`content56.py`).

Old strings verified absent from source, text export and print PDF
text («antes del», «el mejor partido», «ha svelato a los»,
«entra el esercizio»: 0 hits).

## Rebuild / re-render

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE;
  `head_check.py` PASS 0 defects. P8 keys flow ends y=2516
  (bottom 2552); last key baseline 2536.40 SVG units (37. presenze),
  unchanged.
- `dump_reg.py`: registry 150; text export 1,793 lines.
- Render under `tools/render.lock.d` (atomic `mkdir` claim +
  `owner.txt`, owner `w52-fix-it-es-r2-49184`; first 5 s-poll attempt
  timed out after 20 min under contention, retry with 1 s poll
  acquired on try 65; available 2,004 MB ≥ 500 MB gate; only own
  lock released): `render.py` (8 cards + print fat 1,386,225 B),
  `tools/webpdf.py` (web fat 1,068,231 B),
  `tools/flate_to_jpeg.py --quality 80` for both PDFs.

## Gates (all rerun, logs in scratch-fix-it-es-r2/)

- freeze diff vs core-it: rc=0; added CJK 44 (all U+3000), added
  Latin 377 (was 378 — answer 41 note now identical to core);
  removed strings are Italian explanation/furniture only.
- p8 compare vs core: CLEAN — 150/150 noted, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit: selftest OK (6 planted classes fired), 0 flags.
- boxtitle_check: 24 titles, 201 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep: 29 boxes, 77 candidates, 0 SPILL, 77 OBSERVE.
- pdftotext print vs web: plain 50,032 B and layout 105,423 B,
  byte-identical; slim vs fat print and web plain text identical.
  Both PDFs 8 pages, 1462.5 × 2025 pt; web fonts all
  embedded/subset/unicode. Render mean-abs-diff fat vs slim
  (72 dpi): print worst page 0.000017, web worst 0.000311
  (gate ≤ 0.0005).
- Registry vs core: keys identical except ex. 150 (translated
  parenthetical); notes changed 125/150, 25 unchanged (24 prior
  grammar/arithmetic notes + 41, now core-identical).
- TO-FILL: 11 markers preserved verbatim, still unfilled.
- 8 cards visually inspected: clean, no overflow/overlap/footer
  invasion; fixed notes visible on P8 (41, 58, 89, 91, 100, 125).

## New four SHA-256

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL9-it-es.pdf` (print) | 435,599 | `4acddaa76b5fe34e55a917b272a372953a237878c1133d45f470d4f800a215fa` |
| `Lucerna-VOL9-it-es.web.pdf` (web) | 365,566 | `467fb8a30e608debf38a194ba958898a9d90af5d67933d4faba42a2be24eab49` |
| `2026-w52-it-es.text.md` | 48,891 | `d287a841ecafa8167a5453b2c3ab7b5bdc1c7b7fb2e8431bcb01e20778b0d655` |
| `ABSTRACT.txt` (unchanged) | 282 | `25bd5d089d1578df46db1d6b3ff713717d62404aae17eb6586ea7a422891084c` |

Awaiting a fresh full independent proofread round (SOP §8.4);
not FINAL, not published.
