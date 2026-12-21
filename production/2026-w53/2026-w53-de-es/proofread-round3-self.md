NOT FINAL — fixer self-check round 3, 2026-12-21 (2026-w53-de-es).
Fresh full independent round still required before FINAL (SOP §8.4).

## Four SHA (post-fix, recomputed)

- `2026-w53-de-es.text.md` 45,276 B
  `5083bff3322fb60feb627d52781e768a1b091887c2f05ad16b4d37623fa222c0`
- `Die-Lucerna-VOL10-de-es.pdf` 648,113 B
  `bb08be93ee00f3640f14ed56e0d5fb03157341d914e8bf153b7ef3bcce1d5bd9`
- `Die-Lucerna-VOL10-de-es.web.pdf` 334,347 B
  `0cea61773934e2b3c6eb2660826c2a0546b7e4d767456cb2a47be38b81f30672`
- `ABSTRACT.txt` 434 B
  `e5a03a6366837126bdf06b617169dac505bb285d742e0d4dd1852d578a6e6ad6`

## Fix verification

- 22 count-asserted replacements applied (19 block instructions
  usted→tú, P7 clinic intro, ABSTRACT verb, P7 toolbox gloss);
  detail in fix-round3.md.
- usted residual grep (Lea/Elija/elija/Complete/Calcule/Decida/
  Ordene/Reescriba/Fíjese/corríjalos/aprenda/Escriba/usted) over
  *.py, ABSTRACT.txt, text.md and pdftotext: only the four
  "¿Y usted? … ¡Escriba dos frases en alemán!" boxes (P2/P3/P4/P5),
  each confirmed that type; kept per adjudication.
- P7 toolbox now "zwischen den Jahren = los días entre Navidad y
  Año Nuevo", 2-line wrap inside box, P7 col3 ends y=1484.0
  (unchanged), clear of SÄTZE DER WOCHE rule.
- Kept as adjudicated: P3 "die Kreide — se escribe con ella en la
  puerta", P7 "sinken significa: bajar."

## Gates re-run (logs: scratch gates-round3/)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
- verify.py rc=0 (numbering, style audit, footer "Página N de 8" 8/8,
  P8 min font 9.75 pt, MUSTER 100 words).
- freeze.py diff core-de→de-es: rc=0; added CJK = 6 chars, all
  U+3000 fullwidth furniture separators, no CJK glyphs; 256 added
  Latin strings (explanation layer/furniture). German core frozen.
- p8.py compare: CLEAN, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit.py: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check.py: 28 titles, 226 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep.py: 32 boxes, 0 SPILL / 88 OBSERVE (adjudicated non-spill).
- pdftotext print vs web vs print-fat vs web-raw: byte-identical,
  46,365 B each (text layer unchanged by q80 JPEG re-encode).
- Both PDFs 8 pages, 1462.5×2025 pts. pdffonts print+web: all
  embedded/subset/unicode.
- Render diff fat vs q80 at 72 dpi: print worst page 0.000081,
  mean 0.000032; web worst 0.000370, mean 0.000112 (≤0.0005 gate).
- TO-FILL: 10 literal markers in text.md and pdftotext, verbatim.
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  tú instructions visible on P1–P6, P7 toolbox/clinic intro clean,
  images and credits as core.

## Verdict

Self-check clean; NOT FINAL (fixer cannot self-certify). Independent
full round required.
