# Proofread round 1 (builder self-check) — 2026-w53-ru-ko

Builder self-check only. This is NOT an independent proofread and does
not certify the edition FINAL. Independent proofread still required.

Scope checked by the builder, 2026-12-22:

- Korean explanation layer read in full in `2026-w53-ru-ko.text.md`
  (366 lines containing Hangul) and on all 8 rendered cards viewed in
  full; P8 answer notes 1–150 verified on a full-coverage crop of the
  answers area (all 150 printed, no footer intrusion).
- Register: 해요체 throughout; 합니다/입니다/됩니다/있습니다/없습니다
  count 0 in text.md.
- Every answer note checked against its key (appendix key comparison
  vs core: 150/150 keys identical, notes Korean); weekday/date notes
  checked against `date -d` (Europe/Moscow): 2026-12-28 Mon,
  12-31 Thu, 2027-01-01 Fri, 01-03 Sun, 01-04 Mon, 01-07 Thu,
  01-11 Mon — all match.
- Russian core layer untouched: source diff vs core confined to
  explanation-layer lines; freeze diff adjudicated (added CJK 2,734 =
  Korean layer; added Latin 70 = run-split fragments at Hangul
  boundaries, e.g. byline `Lucerna `, answer prefixes, match letters;
  no article/headline/stem/key changed); p8 compare CLEAN.
- Seam geometry (whole book, bidirectional): 177 letter/digit run
  junctions measured with true-ink bearings, min ink gap 0.96 SVG
  units (0.72 pt) at P8 `20 227루블`, 0 flags below 0.5 pt; 3,408
  space runs, min space advance 3.11 units (the font's own space at
  13 units — e.g. P8 #80 `письма Деду` renders narrow but with the
  space present, same mechanism as core); source patterns
  paren-space / space-paren / period-glued (Cyrillic and Hangul) /
  comma-glued all 0; Hangul↔Cyrillic/Latin letter adjacency in string
  literals 0.
- Defects found and fixed during self-check: (1) type/instr
  `Перефразируйте` initially replaced only 4 of 8 occurrences in
  content8.py (2 exercises kept Russian type) — fixed to 8, registry
  types now all Korean; (2) P7 reader-letters disclosure too long,
  letters box crossed the phrases rule (occlusion LINEX 1) —
  shortened, occlusion 0 flags; (3) Korean wording fixes:
  `밝은 색`→`밝은색`, `법으로 정한 연방 숫자`→`법에 정해진 연방 기준
  숫자`, `мечтаю 와`→`мечтаю,`, `полдень 은/полночь 는`→
  `«полдень»은/«полночь»는`.
- TO-FILL ×10 carried verbatim from core, none filled (list in
  WEEKLY-KIT.md).
- Internal-semantics grep on text.md: internal-process / font-style /
  placeholder / slug-week-code classes all 0. (Exporter headings
  `## Page N` / `## Answers` retained, same as W52 ru-ko.)

Open for independent proofread: full Korean naturalness pass,
note-by-note semantics, and any core-layer issue (core is FINAL;
report, do not edit).
