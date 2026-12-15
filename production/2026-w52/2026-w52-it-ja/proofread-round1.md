# Proofread round 1 (builder self-check) — 2026-w52-it-ja — 2026-12-14

Self-check only. NOT FINAL. An independent full proofread round is still
required before insertion.

## Scope checked
- All Japanese explanation strings (map.json new strings, read in full):
  furniture, bridges, glosses, captions/credits, 126 changed answer notes,
  FRASI glosses, P7 error explanations, ABSTRACT.txt.
- Italian core layer: unchanged by construction (apply_map count-verified,
  487 replacements; freeze baseline 8/8, freeze diff adjudicated — removed
  strings are Italian explanations only, added strings Japanese only).
- All 150 answer keys vs core registry: identical except ex.150
  parenthetical (translated, never printed as a key); p8.py compare CLEAN,
  keydiff=[].
- Dates/weekdays vs `date -d` Europe/Rome: 21 Mon – 27 Sun Dec 2026,
  31 Thu Dec, 2 Sat / 6 Wed Jan 2027, 16–20 Feb 2027 — all match the
  Japanese strings (決勝は12月22日火曜日, クリスマスは12月25日金曜日,
  聖ステファノの日は12月26日土曜日, セリエAは1月2日土曜日, etc.).
- Numbers in Japanese notes vs core: 39/34/33/32 points, 42.0%/38.8%/46%,
  181.60 euro, 25 Campioni, 約6,558件 amendments, 95-word model — all match.
- TO-FILL: 11 markers in text.md, verbatim Italian, unfilled (7 items,
  listed in WEEKLY-KIT.md).
- 8 cards visually inspected: masthead/kicker clean, Japanese layer in
  JP glyphs (no Simplified forms), no overflow, overlap, or footer
  intrusion; P8 answers end 2547.58 SVG units, clean gap above footer.
- ABSTRACT.txt: Japanese, single line, no ASCII double quotes, 399 B.

## Findings
- Build 1: P7 box title `LETTERE DEI LETTORI　読者の手紙` overflowed its
  box by 21.5 px (boxtitle DEFECT). Fixed by reverting to the W51 it-ja
  form `LETTERE DEI LETTORI`; build 2 boxtitle 0 DEFECT. No other findings.
- Retained as-is (precedent): verb-form grammar notes in Italian
  (e.g. `spendere: noi → spendiamo`); Italian sub-kicker and section heads
  are core layer.

## Gates (build 2, logs in scratch-fanout-it-ja/)
TOTAL 150 zero warnings; head_check PASS; freeze baseline 8/8, diff rc=0
(added CJK 4,059 = Japanese explanation layer); p8 CLEAN keydiff=[];
occlusion 0 flags; spill 0 SPILL; boxtitle 0/0; kinsoku 0 flags;
pdftotext print == web byte-identical (plain + layout), slim == fat;
render diff worst print 0.000044 / web 0.000311; pdffonts CJKjp only,
0 CJKsc; P8 min font 9.75 pt, last baseline 2547.58 SVG units.

Conclusion: self-check clean after the one build-1 fix. Not FINAL —
independent proofread required.
