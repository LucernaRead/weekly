# Fix round 3 — 2026-w53-en-es (VOL.10, target=en, reader=es)

2026-12-21. Fixes the one defect + the one adjudicated ambiguity from
independent proofread round 2 (proofread-round2-independent.md, NOT FINAL),
per coordinator ruling. Four SHA recomputed before touching anything —
all matched dispatch/KIT exactly (text 64,902 B 6d1a6c26…, print 814,972 B
fc6b5376…, web 365,037 B cb0ae8f8…, ABSTRACT 534 B 36499f86…).

## Changes (exactly two, both in content12.py, count-asserted replacements)

1. **P1 THE WORD OF THE WEEK gloss shortened to two lines.**
   Old: "los últimos segundos antes de medianoche. “Ten, nine, eight...
   the countdown begins.”" (wrapped to three lines; tagline baseline
   y=1860.3, struck through by the section rule at y=1862).
   New: "segundos finales antes de medianoche: “Ten, nine, eight... the
   countdown begins.”" — definition complete and accurate ("final seconds
   before midnight"), example sentence kept in full. Wraps to two lines
   (baselines y=1760 and y=1790.1 in svg/p1-front.svg); tagline "Todas
   cuentan atrás. La noche es la misma." baseline now y=1830.2, i.e.
   31.8 px above the y=1862 rule, whole line clear with a visible gap.
   Verified visually on a 2x crop of cards/p1-front.png (scratch
   qc/p1-wordweek-round3.png): no rule through any text. (occlusion_audit
   reported 0 flags before and after — the rule is drawn before the text;
   the fix was verified by crop, not by the audit.)
2. **P2 YOUR TURN cross-reference renamed to Spanish.**
   "Luego escribe tres frases para VOL.11 (página 2, «And you?»)." →
   "…(página 2, «¿Y tú?»).", matching the ¿Y TÚ? box heading on the same
   page. Whole-edition grep for other Spanish-layer English cross-reference
   names: none. (The P8 writing prompt's "(page 7, “Readers' Corner”)" is
   inside the frozen English core text and matches the English
   READERS' CORNER heading — left untouched.)

Nothing else changed. English core frozen; Spanish address tú throughout
(word-boundary grep usted/ustedes/vosotros/vosotras: zero hits). Proof of
scope: pdftotext diff against the round-2 build shows exactly the two
changes above and nothing else. Old wordings grep zero residual in
sources/SVG/text export/PDF text.

## Rebuild

Whole issue rebuilt and re-rendered: run.py (TOTAL 150, zero FLOW
OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE) → dump_reg.py →
export_text_fanout.py (64,897 B; golden sentences 8× exactly twice;
TO-FILL markers 8) → render under the atomic render lock (0 waits,
available 1,699 MB ≥ 500 MB, owner verified before render and before
release, own lock released) → webpdf.py → flate_to_jpeg q80 on both PDFs.
Render diff raw vs q80 (PyMuPDF 100 dpi, mean abs diff): print worst
0.000102, web worst 0.000293 — both ≤ 0.0005. Text layer byte-identical
raw vs compressed.

## Gates re-run (all green)

- freeze.py diff vs core-en: added Latin strings 329 (330 before — one
  fewer wrapped gloss line), all Spanish explanation layer; added CJK
  characters 11, all U+3000.
- p8.py compare vs core: CLEAN, noted 73/150 = core 73, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags.
- boxtitle_check.py: 29 titles, 237 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep.py: 45 boxes, 202 candidates, 0 SPILL, 202 OBSERVE.
- pdftotext print vs web: byte-identical, 51,620 B each,
  sha256 1bedb2e319159821922797184a67879b1190fe2702891afa366bca6da4765c11.
- pdfinfo: both PDFs 8 pages, 1462.5 x 2025 pts.
- pdffonts: all fonts embedded/subset/unicode in both PDFs.
- All 8 cards viewed one by one + P1 word-box 2x crop: no overflow,
  overlap or footer intrusion; P2 YOUR TURN now reads «¿Y tú?».

## New four SHA

- text `2026-w53-en-es.text.md` 64,897 B
  sha256 b244088989b4004b089e63a0cff8533b6cbeb176c581807d85291127b25f0db6
- print `The-Lucerna-VOL10-en-es.pdf` 814,971 B (raw 4,744,063 B)
  sha256 9d6b25584530ab548b202f44438e8fc7f00e76888e45067dab51bc4416e687eb
- web `The-Lucerna-VOL10-en-es.web.pdf` 365,036 B (raw 1,267,561 B)
  sha256 97ec7cf702c746b939b15ce0c591ab1ff9b7b915f9c553720878cd46920f0468
- `ABSTRACT.txt` 534 B (unchanged)
  sha256 36499f869f640a65cb5d40c6ba76a56ea6007c2427ffd2cf0159087592a7016b

No git, no publish, index.json untouched, no other edition/core touched.
This is NOT a FINAL certification.
