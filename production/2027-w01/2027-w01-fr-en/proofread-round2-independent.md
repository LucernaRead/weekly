FINAL — 2027-w01-fr-en (VOL.11), independent proofread round 2: zero findings.

## Scope
SOP (weekly-direct/SOP.md) and proofreader brief read in full. Edition text.md
read page by page (P1–P8, all articles, explanation layer, exercises 1–150 and
all P8 answers/notes); 8 cards viewed; KIT, SYNC-LOG, builder round 1 and
ABSTRACT checked; core-fr FINAL text SHA recomputed
6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11, matching dispatch.
content12/34/56/7/8.py, bslib4.py, run.py, dump_reg.py byte-identical to core
(cmp); svglib.py differs only _D5_READER cjk→latin, render.py only PDF name —
so the French core layer is the frozen FINAL core, and only the English
explanation layer is new. That layer was checked against the core meaning:
furniture/badge/footer, NOTE glosses (each glossed term occurs in its article),
bridges, word lists, grammar points (incl. « il est prévu que » + indicative),
readers' corner comment/disclosure, P8 labels and answer notes are all English,
with no residual French explanation; remaining French is core layer (articles,
stems, captions, match options, bilingual section heads), as in W53 fr-en.
All 150 answers re-verified against stems/articles (dates, prices 5,50/16/69,
566/174, comparatives, reformulations 135–139, dialogue 145–149); numbering
continuous 1–150, contents/page refs and level badges correct; model text
88 words (80–100 asked). Weekdays rechecked with TZ='Europe/Paris' date -d:
2 Sat, 3 Sun, 4 Mon, 5 Tue, 6 Wed, 7 Thu, 8 Fri, 9 Sat, 10 Sun, 15 Fri,
21 Thu Jan; 9 Feb Tue; 11/25 Apr Sun — all match print and English layer.
ABSTRACT: single line, no ASCII double quotes, reader-native English, real
topics, Le Lucerna/French/150 exercises/A2–B2/4–10 January 2027 present.

## Gates (re-run by proofreader)
- occlusion_audit (with --core): selftest OK, edition 0 flags, NEW vs core 0.
- boxtitle_check: 38 titles, 289 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- p8.py compare --total 150: CLEAN, core 121 noted = edition 121 noted,
  missing=[] extra=0, keydiff=[150] (translated writing label). Per dispatch
  adjudication the 121/150 PRINT_NOTES set and web image quality are not defects.
- freeze.py diff core→edition: added CJK = 26, all U+3000 furniture separators,
  no CJK glyphs; churn is explanation layer only.
- pdftotext print vs web byte-identical (48,379 B); both PDFs 8 pages;
  TO-FILL count 9 in text.md, print and web.
- Cards p1–p8: no overflow, overlap, footer intrusion or tofu; badge pairing
  visible P1, footer pairing every page; images/captions/credits as core
  (Galeries Lafayette CC0 Joe deSousa, Serre Chevalier PD, galette CC0 Syced,
  Concarneau PD Paul Géniaux).

## TO-FILL
9 markers preserved verbatim (P2 2027-02-01; P3 2027-01-11; P4 2027-01-08,
2027-01-10, 2027-01-03; P5 2027-01-08; P6 2027-01-21 ×2; P8 2027-01-03),
matching KIT/core list; none filled, none dropped. Per dispatch adjudication
they do not block FINAL.

## SHA256 (recomputed, all match KIT/dispatch)
- 2027-w01-fr-en.text.md — 47,781 B — e528c1735b91b419bbf6cba759f11ae5891e622ff1f7440ff5249172cc248ac7
- La-Lucerna-VOL11-fr-en.pdf — 644,986 B — 40ad0b2bfb579d5c56ebfeb280902afa227963219ce6ee463d5445cec6cea515
- La-Lucerna-VOL11-fr-en.web.pdf — 335,908 B — aaac711759e57b62bb0e3afddca09bc09c87efc0de4b52dff948aa1251652081
- ABSTRACT.txt — 401 B — fecf3dccc51cb91bb48c16257a5d18a7213db67b27409a551728db48910c45ab

No files changed except this report; nothing published, no git.
