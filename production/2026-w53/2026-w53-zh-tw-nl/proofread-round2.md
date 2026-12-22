FINAL — W53 zh-tw-nl (VOL.10) independent proofread round 2: zero findings.

Independent proofreader (fresh, sceptical), full round per SOP and
brief-proofreader.md. No files changed except this report and scratch
(hidden_files/w53/scratch-proof-zh-tw-nl/, incl. qc/contact.jpg).
TO-FILL markers are by design and not findings.

## SHA recomputation (all match dispatch/KIT)

Edition:
- 2026-w53-zh-tw-nl.text.md 49,956 B
  e16369812c32c478f81a5ec80b28fadc838f06754496107275721c3a4b52e651
- Lucerna-VOL10-zh-tw-nl.pdf 1,189,615 B
  0291403f3a6cd646fb81ea631395bbb345cde7170dc3c44a65481929b39b9d91
- Lucerna-VOL10-zh-tw-nl-web.pdf 953,830 B
  9bd10cdc1d7caf68584169ebd2c3ad22fa37d8d608919f992c6735f52c3506ad
- ABSTRACT.txt 578 B
  229e5ef1579a0ecce98d278e350a036e67c956dabab02c9f34436b562754cda1

Core (match core KIT full values):
- 2026-w53-zh-tw-en.text.md 48,810 B
  c9fc505a4c7303d3599d828a5f2ef2307297a435b465e65ce39e65f1a599fea8
- Lucerna-VOL10.pdf 1,193,368 B
  ff50ce7906e163a23c01415dcf8ee6d4ae875179d2c8eba3bcc2e2ff564f680a
- Lucerna-VOL10-web.pdf 957,561 B
  778530007bce05ddeaee061ce3b11fdbb491359927cae93bbc1d1a3304fcb43e
- ABSTRACT.txt 494 B
  c087605bec285e5a7542188d95471aba0b1f78a67ef43cc9d9c52422285f691b

## Full-round checks

- All 8 pages read (SVG text nodes + cards viewed page by page as a
  contact sheet, qc/contact.jpg): no overflow, overlap, footer
  intrusion or image/caption mismatch. Traditional glyphs visually
  correct on all 8 cards (繁體/週報/臺北/躉船/叱咤).
- Dutch explanation layer read gloss by gloss and answer note by
  answer note (P1–P8): de/het (de haven/metro/loonstrook, het
  vuurwerk/minimumloon), verb position incl. subordinate clauses,
  prepositions, Dutch conventions (20.27/6.28 uur, decimal comma
  1,3 km / 4,745 procent / 2,61 miljoen, thousands NT$ 30.900,
  dates 31 dec / 1–3 jan) all correct. No residual English gloss
  (Notes/Fill in/Did you get it/Over to you/Photo/Public domain:
  zero hits; proper names and standard loanwords shows/tip-off/
  livestream retained). Glossed words 倒數/拼假/散場/曙光/分流/躉船/
  收官/學測/試場/即場投票/公眾假期 all occur in the body text.
- Furniture verbatim vs `tables.py furniture nl --target zh-tw
  --week 2026-w53`: badge TEKSTEN IN HET CHINEES (TRADITIONEEL)
  UITLEG IN HET NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS,
  footer Lucerna CHINEES WEEKBLAD VOL.10 …, Pagina {n} van 8
  (P1–P8), gloss prefix Uitleg — . All match.
- Core freeze: freeze.py diff --strict-cjk added CJK = 0 on every
  page (TOTAL 0); checks.py PASS, SIMP_ONLY_HITS [], 8 quotes 2x,
  chart geometry exact. pdffonts: TC faces only (print
  NotoSerifCJKtc/NotoSansCJKtc, web LucernaNoto*TC), no SC/JP face,
  no single-face Simplified default; reader layer Latin/Newsreader.
- TO-FILL: 24 markers, per page 2/2/1/13/6/0/0/0, date sequence
  identical to core in SVG and text.md (whitespace-normalised),
  none pre-filled.
- Answers: p8.py compare CLEAN 150/150, missing=[] extra_count=0
  uncertain=[] keydiff=[]; #150 registry key (open opdracht, geen
  eenduidig antwoord; voorbeeld hieronder), printed note Open
  opdracht (geen eenduidig antwoord); voorbeeld hierboven, 136
  tekens. Numbering continuous 1–150; badges 138, no mismatch
  (style_check). Arithmetic recomputed: 999−360=639, 13 min 14 s=
  794 s, 30.900−29.500=1.400, 30.900−20.008=10.892, 106 min=
  1 h 46 min, 28 Dec→22 Jan=25 days, 30 Dec→3 Jan=4 days,
  31 Dec→3 Jan=3 days.
- Dates/weekdays with date -d Asia/Taipei: 2026-12-28 Mon,
  12-30 Wed, 12-31 Thu, 2027-01-01 Fri, 01-02 Sat, 01-03 Sun,
  01-04 Mon, 01-05 Tue, 01-22 Fri, 01-24 Sun, 02-25 Thu — all
  match print.
- Mechanical gates re-run by proofreader: occlusion_audit 0 flags
  (positive control fired), boxtitle 46 titles 0 DEFECT/0 OBSERVE/
  0 marginal, spill 0 SPILL (143 OBSERVE), style_check rc=0
  (P8 min 9.75 pt; palette extras are the core chart/moth set),
  pdf_edge_scan 8 pages 0 TOUCH/0 NEAR. pdftotext -layout print =
  web byte-identical, 104,623 B each, 8 pages.
- ABSTRACT: Dutch single line, no ASCII double quotes, VOL.10,
  A2–B2, 150 oefeningen, exercise framework, topics from this
  issue only.
- Outward text carries no internal semantics (no SOP/proofread/
  lint/insert/repo references; TO-FILL markers are the designed
  placeholders, identical to core).

## Findings

None. Retained as-is: telegraphic answer-note style mirroring core
(e.g. Thuis van Aquas), loanwords shows/tip-off, numeric keys
verbatim from core (1.3 / 30,900) with Dutch-formatted notes
(1,3 km / NT$ 30.900) as required by p8 key identity.
