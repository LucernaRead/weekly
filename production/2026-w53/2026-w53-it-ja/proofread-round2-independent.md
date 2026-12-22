FINAL

# Independent proofread round 2 — 2026-w53 it-ja, VOL.10

Date: 2026-12-21. Independent proofreader (new, sceptical brief).
Object: Italian target × Japanese explanation, 8 pages, 150 exercises.
Method: SOP + proofreader brief + KIT + builder self-check (incl. 6
observations) + trend-it read in full; all visible text read page by
page (.text.md, 2,636 lines) against core-it; all 150 answers
re-derived against stems/articles/chart; all 8 cards inspected;
mechanical gates re-run by the proofreader (scratch:
hidden_files/w53/scratch-proof-it-ja/, qc crops non-f-prefixed).
No files changed except this report; not published.

## Verdict

FINAL — one full independent proofread round, zero findings.
The 6 builder observations are adjudicated below; none is a defect.

## Four SHA — recomputed, all match dispatch and KIT

- `2026-w53-it-ja.text.md` — 52,643 B —
  `3314643b43ce22fda0e217b5293d76bc95f21b4aea695853ac33923bf219b00f`
- `La-Lucerna-VOL10-it-ja.pdf` (print) — 717,131 B —
  `794e8f4cb945bdb4edff6a99a8f02e571ad5e198d58f1bc9b0282cac5533d41a`
- `La-Lucerna-VOL10-it-ja.web.pdf` — 856,773 B —
  `4fb9277f0b9c65565ed43932054a474a2ba0f16e1a58cf11b7a8d484fceb0bec`
- `ABSTRACT.txt` — 529 B —
  `31941be2c6f5ab43996143494f5bdec0e48688f85189a380175ae5be4d42c181`

## Six builder observations — adjudication with evidence

1. **FRASI quote «il brindisi è per tutti» (P7, marked 1ページ).**
   Accepted. Measured occurrence counts of the 8 FRASI quotes in the
   edition text: [2,1,2,2,2,2,2,2] — only this one occurs once. Its
   core source is the P1 word-of-week grey sub-line
   (core content12.py:105 «Giovedì 31 dicembre, in piazza o a casa:
   il brindisi è per tutti»), i.e. explanation layer, correctly
   translated here as 「12月31日木曜日、広場でも家でも：乾杯はみんな
   のもの」; the P7 quote itself is frozen core Italian and its
   provenance in this issue is real. Same disposition as it-de
   (independent round 4 FINAL, FRASI counts [1,1,2,2,1,1,1,1]).
   Keeping the Italian sentence untranslated on P1 would break the
   Japanese explanation layer; no reader-facing falsehood results.
2. **Gloss shortenings: P2 drops `la calza`, P6 drops
   `entrare in vigore`.** Accepted. Both items remain in the frozen
   articles (P2 «i bambini trovano dolci nella calza», again P8
   reading «Marco prepara la calza per la Befana»; P6 «ed entra in
   vigore, il 1 gennaio» and the LA STRADA box «La legge entra in
   vigore»). Only the grey gloss list is shortened for flow; no
   glossed word is absent from its article, and no article word is
   mis-glossed.
3. **P1 word-of-week box title Italian-only
   (LA PAROLA DELLA SETTIMANA).** Accepted. 今週のことば occurs
   exactly once in W52 it-ja and once here (P7 LA PAROLA box, same
   slot); W52 P1 title was likewise Italian-only. Occlusion audit
   0 flags incl. EDGE; appending the Japanese appendage overflowed
   the page edge in the builder's attempt. Furniture is otherwise
   W52-identical (see below).
4. **Match instruction shortened to 意味を合わせなさい (×3: ex.
   25–28, 52–55, 141–144).** Accepted. W52 form
   単語と意味を合わせなさい overflowed the P4/P8 columns; the
   shortened form is unambiguous Japanese and fits (P4 match crop
   inspected, qc/qc-p4-match.png).
5. **P3 main flow ends y=1592 vs guide bottom 1560.** Accepted,
   no overlap. Scratch-copy run.py reproduces
   `flow[P3-main] ended col 2/2 y=1592 (bottom 1560)`; last main
   baseline 1546, exercises head 1648, rule between; P3 card and
   enlarged crop (qc/qc-p3-main-end.png) show clear separation;
   occlusion 0 flags, spill 0 SPILL.
6. **P7 B1 head at 23.5 instead of 24.** Accepted. SVG:
   `SPERO CHE + CONGIUNTIVO` font-size 23.5 vs sibling heads 24
   (LE DATE E LE ORE, IL PERIODO IPOTETICO); PIL Newsreader
   SemiBold width at 23.5 = 356.7 px, inside the 422.5 px column;
   visually indistinguishable on the P7 card/crop
   (qc/qc-p7-b1-head.png); no HEAD TOO WIDE warning in scratch run.

## Content checks

- Japanese explanation layer read page by page: furniture, band/box
  appendages, bridges, glosses, captions/credits, instructions,
  match definitions, chart axis/footnote, P7 clinic/FRASI notes and
  all 150 answer notes are native Japanese, no residual other-
  language explanation (Italian retained only for frozen core,
  facts tables/schedules/programme rows and the two P4 TO-FILL
  lines, as in it-de). Glossed words all occur in their articles.
- Furniture vs W52 it-ja, VOL.9→VOL.10: footer
  `La Lucerna　イタリア語週刊 VOL.10　本文はイタリア語　解説は日本語`
  ×8, page line `{n} ページ（全8 ページ）`, 解説 — prefix, kicker,
  ニュース/今度はあなた/要点/クイズ/あなたは？×4/よくある間違い/
  今週のことば — counts match W52 slot for slot.
- Writing task in W52 form: bridge
  `作文のテーマ（正しい答えは1つではない）。モデル文（88語）は下にある。`,
  note `Hの枠のモデル文（88語）`; model text independently counted
  88 words, inside the 80–100 task range.
- Italian core frozen: freeze baseline core 8/8 SVGs byte-identical,
  core integrity unchanged; freeze diff rc0, added CJK 3,805 chars
  (= Japanese layer; strict-CJK does not apply to a ja reader
  edition), added Latin 429 kern-off rewrap fragments.
- Excerpt seed verbatim from P1 lead:
  `Giovedì 31 dicembre l'Italia festeggia il Capodanno in piazza. A Palermo la Rai trasmette in diretta «L'anno che verrà», con Marco Liorni.`
  — present character-for-character (whitespace-normalised) in the
  edition; exercises = 150.
- TO-FILL: 11 printed occurrences, 8 groups, same order and pages
  as core (P1×2, P3, P5, P4×5 incl. programme line, P6×2), all
  unfilled, none invented. Reader-letters promise: disclosed editor
  example on P7, promise rolled to VOL.11; no letters invented.
  Next-week preview (Epifania/Befana, saldi, Lotteria, Serie A
  5–7 Jan, letters, P8 texts) consistent.
- All 150 answers re-derived: keys identical to core for 1–149
  (parsed diff empty), ex. 150 open task; numbering continuous
  1–150, by page 10/18/18/18/18/18/12/38, levels A2 46/B1 71/B2 33;
  arithmetic verified (57,78−33,27=24,51; 582+679=1.261; 91%,
  33,5%, 27,3% denominators as printed). Registry types:
  文を完成させなさい 62 / 選択問題 61 / 語彙の組み合わせ 12 /
  文を作りなさい 7 / 正誤問題 3 / 誤りを見つけなさい 4 / 作文 1.
- Facts/dates: `date -d` Europe/Rome — 2026-12-28 Mon … 12-31 Thu,
  2027-01-01 Fri, 01-02 Sat, 01-03 Sun, 01-05 Tue, 01-06 Wed,
  02-16 Tue, 02-20 Sat, 10-04 Mon; all printed weekday/date pairs
  agree. Figures (57,78/33,27 Federconsumatori; 19M/91%/10M/679/
  582/1.388 Tecnè per Federalberghi; 85/19/120 Orvieto; 3.442/
  1.023 Stelvio; 25 Campioni) match trend-it sources as printed
  with attribution; chart labelled 実データ with sources, same
  scale stated.
- ABSTRACT.txt: single line, no ASCII double quotes, Japanese,
  masthead + イタリア語週刊 VOL.10 + dates + real topics (広場の
  大晦日/Rai中継/レンズ豆のチェノーネ/57,78ユーロ/フェニーチェ/
  オルヴィエートのジャズ/ボルミオ/セリエA/サンレモ25曲/予算法案)
  + 8ページ・A2–B2・「今週の話題を素材にした150問の練習と解答」
  practice frame. No internal semantics.
- `.text.md`: 0 occurrences of W53/TODO/SOP/proofread/geometry/
  freeze/scratch and 0 standalone serif/sans lines; no internal
  structure semantics on the reader surface.

## Mechanical gates (re-run by proofreader)

- Scratch-copy run.py (never in edition dir): TOTAL 150, zero
  FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE; reproduced SVGs
  byte-identical 8/8 to shipped.
- freeze baseline 8/8, diff rc0 (above).
- p8 compare --total 150: core 150 noted, edition 150 noted,
  CLEAN, missing=[], extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit: selftest planted classes fired, controls
  silent; edition 0 flags.
- boxtitle_check: 25 titles, 305 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep: 29 boxes, 0 SPILL, 118 OBSERVE (box-internal).
- Seam scan CJK↔Latin/digit, both directions, geometry from SVG
  runs + PIL advances: 612 junctions, 0 tight/overlap flags
  (5 wide gaps are masthead/column layout gaps, inspected).
  Visual-line kinsoku reconstruction: 0 line-start-forbidden /
  line-end-forbidden lines. Enlarged crops inspected: P1 top,
  P3 main end, P4 match, P7 B1 head, P8 all printed notes
  (qc/qc-p8-notes-left.png, qc/qc-p8-notes-mid.png) — notes are
  single-line, no eating of spaces at junctions, no overlap.
- Fonts: SVG census Newsreader / Noto Sans CJK JP / Noto Serif
  CJK JP / UnifrakturMaguntia only; pdffonts print+web embedded,
  subset, ToUnicode, CJK JP faces only, no SC/TC/KR.
- pdfinfo both: 8 pages, 1462.5 × 2025 pt. pdftotext -layout
  print == web byte-identical (115,015 B each in this run).
- All 8 cards inspected visually: no overflow, overlap, footer
  intrusion; images match captions/credits (Politeama PD,
  spumante PD, Fenice/Capecchi PD, Bormio CC0, Mina PD,
  Manzoni/Hayez PD, Vermeer PD).

FINAL — zero findings. Not published by the proofreader.
