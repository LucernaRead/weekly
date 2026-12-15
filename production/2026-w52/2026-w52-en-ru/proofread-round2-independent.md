NOT FINAL — 2026-w52-en-ru independent proofread (full round)

## Problems (2)
1. text.md header/export stub is English, not reader Russian: line 3
   "Edition ... English text with Russian explanations. Target: ...",
   line 5 "Source manuscript export: ... Answers appended ...",
   page headings "## Page P1".."## Page P8" (lines 7..923), and
   "## Answers (Page 8, from the exercise registry)" (line 1075).
   Exercise/type labels in the registry are Russian, but the stub,
   page titles and answers heading must also be Russian. Fixing
   changes the text SHA; re-export and re-verify.
2. P1 top furniture drops a core segment: core "WEEKLY IN ENGLISH
   One issue a week Real life, in English" -> edition "WEEKLY IN
   ENGLISH Настоящая жизнь — на английском" (text.md line 11, card
   p1). "One issue a week" (раз в неделю) is lost; sibling en-de/
   en-es/en-nl/en-ko/en-zh editions all keep the segment.

## Verified clean
- Four SHA/bytes recomputed = dispatch = KIT: text 6136bf4a... 63,293B;
  print f7317f3e... 977,216B; web q80 6132604e... 591,746B;
  ABSTRACT af84d915... 915B, single-line Russian, no ASCII quotes.
- Frozen English: text diff vs core-en 237 lines, every differing
  line carries Cyrillic except the header stub in problem 1; no
  same-string replacement leaked into frozen body/P8 reading.
  TO-FILL 7 verbatim (T1x2,T2x2,T3/T4,T5,T6), same lines as core.
- Lead Boxing Day England/Australia/New Zealand/Canada, no US lead;
  Melbourne Test Australia v New Zealand; Ashes only in negations.
- Russian layer read line-by-line vs core: no added facts, no
  contradiction; inclusive deadlines kept (по 24/26 декабря и
  по 5 января включительно); modality/tense kept; person вы
  throughout incl. instructions/golden/ABSTRACT, zero ты forms.
- 150 exercises (registry A2 60/B1 68/B2 22; pages
  10/17/18/18/18/18/12/39), answers rechecked vs articles/chart;
  golden sentences 8, each exactly twice; model 90 words.
- Readers' Corner: editor's example labelled, no real letter yet,
  name/city only if given, real letters from VOL.10; VOL.10 preview
  present (New Year's Eve Thu Dec 31, darts final Sun Jan 3,
  Boxing Day results, letters). Weekdays rechecked with date -d.
- Gates re-run: occlusion 0 flags; boxtitle 22 titles 0 DEFECT/
  0 OBSERVE; spill 36 boxes 0 SPILL; p8 compare CLEAN 75=75,
  missing=[] extra=0 keydiff=[]; freeze diff added CJK 9 (all
  U+3000), added Latin 125 = KIT counts.
- Both PDFs 8 pages; pdftotext print/web byte-identical 50,523B;
  web fonts embedded/subset/unicode; P8 min font 11.25pt (PyMuPDF);
  KIT records q80 diffs print 0.000187/web 0.000293 (<=0.0005),
  q85 fallback not needed.
- All 8 cards inspected: badge/footer clear of images, box titles
  complete, VOL.9/VOL.10 unbroken, no right-edge contact; Cyrillic
  spacing normal at crop level (P1 caption Boxing Day яхты, P5
  caption, P7 Readers' Corner). Cards/PDFs newer than SVG/source.
- Builder self-proof present (proofread-round1.md + takeover
  addendum); KIT counts match measurements above.
