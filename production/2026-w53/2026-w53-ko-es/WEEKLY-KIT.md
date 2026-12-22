# WEEKLY-KIT — 2026-w53-ko-es (VOL.10, Korean target × Spanish reader)

Edition built 2026-12-22 by fan-out builder from core-ko (round-4
independent FINAL, 2026-12-21). Korean core frozen; explanation
layer rewritten natively in Spanish. Builder self-proofread round 1
done (proofread-round1.md); NOT FINAL — independent proofread still
required. No insert/commit/push performed; index.json untouched.
Insert note: excerpt copy donor 2026-w53-ko-en frontmatter verbatim;
exercises=150.

## Identity
- Slug 2026-w53-ko-es; VOL.10; issue week 2026-12-28–2027-01-03;
  8 pages; 150 exercises (P1 10, P2–P6 18 each, P7 12, P8 38;
  A2 50 / B1 73 / B2 27); model essay 161 chars.
- Badge (masthead, split around the moth): TEXTOS EN COREANO
  EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES
  HISPANOHABLANTES (tables furniture).
- Footer: Lucerna　SEMANARIO COREANO VOL.10　TEXTO EN COREANO
  EXPLICACIONES EN ESPAÑOL; page line "Página {n} de 8";
  gloss prefix "Nota — ".
- Font layering: _D5_READER="latin" — Spanish/Latin in Newsreader,
  Hangul in Noto Serif/Sans CJK KR, masthead UnifrakturMaguntia;
  no SC face anywhere (pdffonts verified, print + web).

## Core (read-only, four SHA re-verified at start and end, unchanged)
- text 6ee08fe7d62c35ad77ddd6a69b4185527940c48c894ae0b77aa03a5eee18ff54 40,171 B
- print 6f74232f6a40a259f2ed7e39e80bcb2229153a43d6da9ed774e4cddc6c2bfade 790,098 B
- web a16e7957f5c6e0576fabd6e87054134ed94ec2f77a062d3d96c350361e5b5596 1,538,824 B
- ABSTRACT c8322f52cd1fca4cc66a6b6c632c7efc97225c8ebd1298ac1d65b9cf13c9f846 348 B

## Edition four SHA-256 / bytes (final build)
- 2026-w53-ko-es.text.md 416c1554049caa625092f33f1dac2642a99a22b0a2535a9a8733c9241b553afa 41,087 B (564 items, pages 1–8, 0 Han, 14 TO-FILL)
- Lucerna-VOL10.pdf (print) 25d6e92e2cc0ba306bca854172ac564a282740527c791dcac940ef26c1dae790 660,120 B, 8 pages
- Lucerna-VOL10-web.pdf  a33a252c5b4419e8e65c82df22f8b6e1413ba61c595af9aa554d8a5df84a8d64 1,235,568 B, 8 pages, text layer
- ABSTRACT.txt a1f604812d3b0b96b50c144da898bf594efbc440313c5cf1b36e15a8e25a58bd 510 B, Spanish, single line, no ASCII double quotes

## Build method
- Copied core-ko; translation map (scratch map.json, 239 entries /
  468 applied replacements, original occurrences 497) + two-phase
  apply_map.py (all counts verified before any write, longest-first,
  then applied) + furniture special edits (badge, footer, page line,
  Nota prefix, OUT/BASE paths, _D5_READER, render BASE, check
  scripts, Han comments). Reference furniture: W52 ko-es KIT.
- Korean headlines/articles/stems/options/matching+cloze stems/P7
  quotes/keys/captions/dates unchanged; Korean exercise instruction
  glosslines kept in Korean (W52 ko-es precedent). Only Q137–Q139
  keys are Spanish and Q140 stem is Spanish (ES→KO).
- Qualifiers kept in Spanish: suspected-patient rate always
  «por 1.000 pacientes ambulatorios» (Q90/Q91/Q95/Q127); ticket
  prices «según lo anunciado» (Q72/Q78); «Oveja alfa» as
  «perspectiva de los autores» (Q69); crowd estimates attributed
  to the Ministerio del Interior y de Seguridad in the P6 chart
  title and answer notes (Q83–Q87 keep «previstos»).
- Spanish-layer numbers in Spanish format (10.700; 48,6; 1.000;
  210.000), Korean core stems/prose/chart keep core format.
  text.md title line exported via textmd.py title argument
  «Lucerna Semanario coreano VOL.10 — Campana de Nochevieja ·
  primer sol · tres días libres» (564 items).
- Fix rounds: P5 feature overflow gloss shortening (1703 → 1550 of
  1560); P8 keys overflow note shortening (2548 → 2533 of 2540);
  P7 quote page sources spaced (1 면 … 7 면) after card inspection.
- Render under render.lock.d (atomic mkdir + owner.txt self-check,
  released own lock only; claimed avail 1014 MB and, for the final
  re-render, 1674 MB, both ≥ 500 MB). Print: render.py →
  flate_to_jpeg q80 → font_dedup. Web: webpdf.py → flate_to_jpeg
  q80. Raw print 7,056,138 B → 660,120 B; raw web 2,327,523 B →
  1,235,568 B.

## Build / repro commands
```
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
S=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ko-es
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ko-es
$PY run.py
$PY dump_reg.py $S/reg.json
$PY textmd.py . 2026-w53-ko-es 2026-w53-ko-es.text.md "Lucerna Semanario coreano VOL.10 — Campana de Nochevieja · primer sol · tres días libres"
sh $S/render_driver.sh   # render.py + flate_to_jpeg q80 + font_dedup + webpdf.py, lock-gated
$PY /home/hatch/workspace/weekly-git/tools/freeze.py baseline --build ../core-ko --core-svg ../core-ko/svg --out $S/freeze-base
$PY /home/hatch/workspace/weekly-git/tools/freeze.py diff --core-svg ../core-ko/svg --edition-svg svg --json $S/freeze-diff.json
$PY /home/hatch/workspace/weekly-git/tools/p8.py extract --p8 svg/p8-siheom.svg --total 150
$PY /home/hatch/workspace/weekly-git/tools/p8.py compare --core-p8 ../core-ko/svg/p8-siheom.svg --edition-p8 svg/p8-siheom.svg --total 150
$PY /home/hatch/workspace/weekly-git/tools/occlusion_audit.py svg/ --core ../core-ko/svg
$PY /home/hatch/workspace/weekly-git/tools/boxtitle_check.py . --json-dir $S
$PY /home/hatch/workspace/weekly-git/tools/spill_sweep.py . --json-dir $S
$PY check_core.py; $PY check_gloss.py
```

## Gates (all on final SVGs/PDFs)
- run.py: TOTAL 150; pages {1:10,2:18,3:18,4:18,5:18,6:18,7:12,8:38};
  levels A2 50/B1 73/B2 27; by type Completar 48, Opción múltiple
  52, Relacionar 16, Texto con huecos 13, Formar frases 8,
  Transformar 4, Verdadero o falso 4, Traducir 4, Escribir 1;
  model 161 chars; zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE;
  flows inside bottoms (P2 feature 1535/1540, P5 feature 1550/1560,
  P8 keys 2533/2540).
- p8.py: extract noted set 150/150; compare vs core CLEAN,
  missing=[] extra=0 uncertain=[], keydiff=[137,138,139] (Spanish
  translation keys, expected; Q140 key Korean unchanged; Q150 open
  writing).
- occlusion_audit.py: selftest fired all 6 planted classes; edition
  0 flags, NEW vs core 0.
- boxtitle_check.py: 77 titles, 1008 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- spill_sweep.py: 53 boxes, 388 candidates, 0 SPILL, 388 OBSERVE
  (neighbouring-column candidates, adjudicated not spills).
- freeze.py baseline: 8/8 SVGs byte-identical on core rebuild;
  shipped core SVGs unchanged.
- freeze.py diff core vs edition: added Han ideographs 0; added
  Latin strings 481 (Spanish layer); added CJK 5 chars on P7
  (날/에/기/번/전 quoted inside Spanish clinic/pattern notes),
  intentional.
- check_core.py: gloss fails 0; P7 phrases 8/8 verbatim; orphan
  issues 0; dates verified (2026-12-28 Mon … 2027-01-03 Sun;
  2027-01-09 Sat, 01-10 Sun, 01-15 Fri, 01-19 Tue, 02-04 Thu,
  02-07 Sun). check_gloss.py: gloss fails 0.
- Visible Han census (SVG text/PDF/text.md): 0 (only the inherited
  moth SVG <title> carries 三色蛾, not printed). text.md internal-semantics grep 0
  (standalone serif/sans, hex colours, font names, saved,/
  exercises so far/TOTAL exercises/MODEL words); stems, P7 quote
  sources and TOC page numbers present.
- pdftotext print vs web: byte-identical, 52,809 B each; raw vs
  slimmed text byte-identical; 14 TO-FILL markers present.
- Raster mean-abs diff at 100 dpi gray, raw vs q80: print mean
  0.000010 max 0.000035, web mean 0.000066 max 0.000215 — both
  ≤ 0.0005.
- P8 min font 9.98 pt; last answer baseline 1888.63 pt of 2025
  (footer baseline 1968 pt, clear).
- Cards p1–p8 visually inspected individually, plus qc/ crops of
  P1 top line and P7 quote sources (see proofread-round1.md).

## TO-FILL (14 markers, byte-for-byte from core)
1. P2 sunrise final table [TO-FILL 2026-12-31]
2. P2 DDP countdown start time [TO-FILL 2026-12-31]
3. P2 sunrise short-term forecast [TO-FILL 2026-12-29]
4. P3 award winners/results [TO-FILL 2026-12-31]
5. P3 SBS entertainment-award start time [TO-FILL 2026-12-30]
6. P3 SBS drama-award start time [TO-FILL 2026-12-31]
7. P3 MBC Gayo Daejejeon stage order [TO-FILL 2026-12-31]
8. P3 SBS Gayo Daejejeon two-night stage results [TO-FILL 2026-12-25]
9. P3 KBS entertainment-award MC confirmation [TO-FILL 2026-12-26]
10. P4 basketball result [TO-FILL 2026-12-31]
11. P4 V-league official matchups/times [TO-FILL 2027-01-01]
12. P5 BTS live-viewing remaining seats [TO-FILL 2026-12-29]
13. P6 monthly-rent tax credit / tax-law promulgation [TO-FILL 2026-12-31]
14. P6 KDCA flu week 51 numbers [TO-FILL 2026-12-24]

## Assets
Six core photos reused (sunrise.jpg, ddp.jpg, concert.jpg,
basket.jpg, rink1893.jpg, ski.jpg), PD/CC0 per core KIT and
assets/CREDITS.md; all six credits printed. assets/flu.jpg copied
from core but not printed, as in core.

## Adjudication items for independent proofread / coordinator
- Q140 is ES→KO (Spanish stem, Korean key); Q137–Q139 KO→ES.
  Parallel to ko-en; deliberate, flagged.
- Freeze added CJK 5 and spill OBSERVE 388: adjudicated above.
- assets/flu.jpg remains unprinted; deletion not authorised.
- Spanish style choices to confirm: Gayo Daejeon transliteration;
  Korean original forms in notes; Spanish number formats in the
  Spanish layer; badge split around the moth; P7 quote sources
  spaced (1 면) for Latin-layer legibility.
