# proofread-round1 — 2027-w01-pt-ja (builder self-check, NOT FINAL)

Full self-proofread by the builder; an independent round decides finality.
No self-certification.

- All 8 cards viewed in full (P1–P8): masthead badge visible
  （ポルトガル語の本文、日本語の解説）, furniture/footers Japanese, gloss
  boxes, captions, あなたは？ prompts, P7 bridges, reader-letter disclosure,
  P8 answers head — no tofu, overlap, overflow or footer intrusion.
  Latin↔CJK junctions clean (junction pad + D2 advance in svglib).
- Explanation layer read against the Portuguese core: gloss headwords
  (25 + P1 bridge) all occur in the core text; instruction/type labels
  consistent with W53 pt-ja; answer notes 146/150 Japanese, 4 formula
  notes language-neutral (eu vou + votar / vai + começar / vai + estrear /
  vão + abrir). Numbers in notes match stems/body (51.79/48.21/3.58,
  128/192, 124, 42, R$ 1,743, 16–26/21 euros, dates/weekdays verified
  `date -d` America/Sao_Paulo).
- Portuguese layer byte-identical to core except Q150 key/note and
  furniture: changed-line set vs core identical to pt-en (280 lines);
  registry TOTAL 150, A2 47/B1 72/B2 31, by page 10/18/18/18/18/18/12/38.
- Mechanical gates: run.py zero warnings; freeze baseline 8/8 + diff
  adjudicated (added CJK = explanation layer); p8 CLEAN 150/150
  keydiff=[]; occlusion_audit 0 flags; boxtitle 0 DEFECT; spill 0 SPILL;
  pdftotext print=web byte-identical 53,645 B; pdffonts JP only;
  render diffs ≤0.0005; P8 min font 10.12 pt, lowest bbox 1,905.7 pt.
- TO-FILL: 14 markers verbatim in SVG/text/print/web, nothing
  pre-written, no answer depends on them.
- Findings this round: none requiring a fix. (Kinsoku breaks such as
  サッ/カー and こ/と are line-wrap artefacts of the gloss column, as in
  prior ja editions; no line-start forbidden character.)
