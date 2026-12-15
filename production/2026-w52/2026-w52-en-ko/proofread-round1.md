# Self-proofread round 1 — 2026-w52-en-ko (builder, NOT FINAL)

Builder self-pass complete; independent proofread still required.
No FINAL self-certification.

## Scope checked
- All 8 cards viewed at full size (masthead/kicker/badge, Korean
  captions/glosses/notes, CJK–Latin junctions, overflow/overlap/footer,
  images: Sydney bridge+city, Stonehenge, Rialto Montreal, Wembley 1923,
  Alexandra Palace, Johnson; P8 keys end above footer rule).
- text.md Korean layer read P1–P8 + all 150 answers against articles,
  chart and registry; golden sentences occur exactly twice each;
  TO-FILL markers 7 (T1 x2, T2 x2, T3/T4, T5, T6), English boxes verbatim.
- Person consistency: neither 당신 nor 여러분 anywhere (count 0/0).
- Defect guards: 연휴 = consecutive-holiday period (연휴가 끝나면 = 1월);
  75th rendered 75번째 (not 주년); announcement = 발표 (no 시상식);
  겨울방학 not used without winter qualifier; number format
  24.9 million = 약 2,490만 대; Boxing Day England/Australia/
  New Zealand/Canada, no Ashes 2026, Test opponent New Zealand.
- Q51 note length fixed pre-render (12 -> 15 chars) so P8 noted set
  stays 75 = core; p8 compare CLEAN, keydiff=[150] (Q150 writing key
  translated to Korean, W51 en-ko precedent).

## Observations for independent proofreader (not fixed; would need
## source edit + rebuild + re-render)
- P2 gloss box: final period wraps to its own line (해설 box, 공휴일 / .).
- P2 Stonehenge caption and P5 treble bridge note: comma begins a
  wrapped line (, 사람들은… / , 완벽한 차례.).
- P5 caption: closing quote + 다트는 set tight (“Ally Pally”다트는).

## Gates (final build)
- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- p8 compare: noted 75 = core, missing=[], extra_count=0, keydiff=[150], CLEAN.
- occlusion_audit 0 flags (selftest OK); boxtitle 22 titles 0/0/0;
  spill 36 boxes 0 SPILL; edge scan 8 pages 0 TOUCH 0 NEAR.
- freeze baseline: core SVGs reproduce byte-identical (8/8);
  freeze diff added CJK 2234 chars, added Latin 118 strings
  (run-split fragments of Korean explanation lines, adjudicated
  explanation-layer).
- pdftotext print = web = raw byte-identical (46,686 B).
- Render diff raw vs final: print worst 0.000187, web worst 0.000293
  (<= 0.0005, q80 both, q85 not needed).
- pdfinfo both 8 pages 1462.5 x 2025 pts; pdffonts KR subsets embedded
  (print font_dedup merged; web Lucerna* renamed).
