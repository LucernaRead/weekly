# Proofread round 1 (builder self-check) — 2027-w01 de-nl VOL.11

Not FINAL. Independent proofread still required.

## Scope
- Dutch explanation layer read in full (glosses, vocab, bridges,
  captions, bylines, band subtitles, furniture, answer notes,
  ABSTRACT) against the frozen German core; core layer unchanged
  (freeze baseline 8/8, keys identical except #150 label).
- 150 exercises: numbering 1–150 continuous, page/level/type counts
  as core, answer notes in Dutch, p8 compare CLEAN 150/150.
- Dates/weekdays re-verified with date -d (Europe/Berlin):
  2026-12-27 Sun, 12-29 Tue, 12-31 Thu; 2027-01-01 Fri, 01-03 Sun,
  01-04 Mon … 01-10 Sun, 01-11 Mon, 01-13 Wed.
- 8 cards viewed: no overflow, overlap, footer intrusion or
  truncation; images/captions/credits match (P1 Sternsinger KF
  public domain, P3 Leonhard Lenz CC0, P4 Anders Beer Wilse public
  domain, P7 Carol M. Highsmith public domain, P8 Nick2024a CC0).
- TO-FILL: 18 literal markers (12 items) in text.md, print and web
  PDF text, none filled, as core.
- ABSTRACT: single Dutch paragraph, no ASCII double quotes, VOL.11,
  A2–B2, 150 exercises, real topics named.

## Findings
1. P7 verbatim sentence initially corrupted by a map typo
   (vijf sportarten for fünf Sportarten); caught by verify.py
   verbatim check (1x), fixed in map + content7.py, rebuilt;
   verify verbatim 8/8 OK after fix, re-rendered, cards re-viewed.
2. No other findings. Dutch retained terms checked: Driekoningen,
   driekoningentaart, nine-darter, deelstaat, werkplek, eindtoets,
   voorbeeldtekst; formal u-address in UND SIE? boxes consistent.

## Gates (all rc=0)
run.py TOTAL 150 zero warnings; verify.py; freeze baseline 8/8 +
diff (added CJK 4 = U+3000 only); p8 CLEAN; occlusion 0 flags;
boxtitle 0 DEFECT/OBSERVE; spill 0 SPILL; pdftotext print=web
45,912 B byte-identical; flate q80 text-identical; pdffonts all
embedded/subset/unicode; P8 last baseline y=2553.86, min 9.75 pt.
