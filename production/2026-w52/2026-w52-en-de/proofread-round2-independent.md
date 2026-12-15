FINAL — 2026-w52-en-de (VOL.9), independent proofread round 2, zero issues.

Independent proofreader (fresh, skeptical pass), 2026-12-14. Read in full:
SOP, brief-proofreader, edition WEEKLY-KIT.md, builder proofread-round1.md,
SYNC-LOG.md, and the complete rendered text (2026-w52-en-de.text.md,
1,375 lines, P1–P8 plus the 150-answer registry). All 8 cards opened and
inspected visually. No files changed except this report; no insert, commit
or push; /home/hatch/workspace/weekly-direct untouched beyond reading SOP.md
as dispatched.

## Four SHA recomputed (all match dispatch and KIT)

Core (FINAL round 3):
- text 0702756b7cf4418dfeab9ecb0c56eaefc08895d8bf378987cf8bc659cd68b92b, 55,236 B
- print cdeebdc794403d52300f8b0656f23dc3b3ef601694216250f323bf26bd1196de, 802,322 B
- web 90f8080cc02392cb4fd13b3d2f36fd5057a5e6d59241170b0b2a6353d803af8c, 352,405 B
- ABSTRACT 73979a9c80d230695a3e69ac2bb3b2b5415763cab523e45122f11e238a434ff3, 439 B

Edition en-de:
- text d7ddaf24f0861d5afc4ac5028db5943f40a9a674dafca9f5db5bed0d822ac1ea, 56,174 B
- print 44c7267acec7ce26751d36ec8c98e44eeb1842a3a08ca68ce856371ee01365bf, 809,526 B
- web 79671f301d9a6dd9076310d815dfd4fe08f445e6c67a03c40ab948f45566394e, 359,587 B
- ABSTRACT 4714b36c3ece767fb5a6b0d272508039a262162e330d596a551fc31c313697f0, 500 B

## Freeze / German layer

- freeze.py diff (rerun by me): added Latin strings 332, added CJK 20, all
  U+3000 furniture separators. I read every added and every removed string
  page by page: all added strings are German explanation-layer text
  (masthead badge/kicker, HINWEIS glosses, instructions, captions, answer
  notes, furniture, Readers' Corner promise/disclosure, golden-sentence
  attributions); all removed strings are the English originals of that same
  layer. No article text, headline, stem, option, chart label or answer key
  was removed or altered — the English body is frozen.
- German read in full and checked against the English it explains: glosses
  (fixture, leftovers, solstice, daylight, bank holiday, contender, stream,
  pantomime, blackout, wicket, roster, warm-up, fancy dress, permanent,
  Boxing Day) all gloss words that occur in the body and none mistranslates
  its English example; grammar notes (will, past simple vs present perfect,
  passive "Nimm es, wenn der Handelnde nicht wichtig ist", second
  conditional "Für vorgestellte Dinge") match the retained English teaching
  paragraphs and examples, with no contradiction.
- First/order/deadline semantics checked individually: first sunrise after
  the solstice (Tue 22 Dec caption), first FA Cup final at Wembley (1923
  caption), Canada first against Switzerland (Q65/Q127 notes "zuerst"),
  counting week starts 18 Dec / ends 24 Dec (Q31/Q36), darts pause
  24–26 Dec and third round again 27 Dec, championship end 5 Jan (Q86),
  darts final Sun 3 Jan (Q69/Q128), Readers' Corner: promised from VOL.9,
  no letter by press time ("Bis zum Redaktionsschluss ist kein Brief
  angekommen"), real letters from VOL.10, example letter explicitly the
  editor's with no name/city because no real letter has arrived. All
  accurate; no English explanation residue beyond the retained-by-design
  core material (furniture/section headings, P7 teaching paragraphs, example
  letter, model text, writing prompt, TO-FILL boxes, chart labels, match
  right-hand definitions, credit lines, Q150 key with German note).

## Answers 1–150

Every answer rechecked against its stem, article and chart: P1 1–10, P2
11–27, P3 28–45, P4 46–63, P5 64–81, P6 82–99 (chart values 7h49 London,
6h58 Edinburgh, ca. 24.9M cars 18 Dec, seven matches/four at 15:00, 628 nm,
championship ends 5 Jan), P7 100–111 (golden-sentence completions and the
four error-clinic corrections), P8 112–150 (cloze, MCQ, reading, sentences,
paraphrase, matching, dialogue, writing). Numbering continuous 1–150, levels
and page groupings consistent; German answer notes all agree with their
keys. p8.py compare (rerun): CLEAN, core noted 75, edition noted 75/150,
missing=[], extra_count=0, uncertain=[], keydiff=[]; P8 header states the
same count in German ("Alle Antworten (Seiten 1–8), 75 mit kurzen
Hinweisen") and the printed keys match the registry.

## TO-FILL, dates, numbers

- TO-FILL: exactly 7 markers, identical multiset to core in text.md
  (T1×2, T2×2, T3/T4×1, T5×1, T6×1) and 7 in the print PDF text layer; no
  result invented, no answer depends on a marker.
- Weekdays verified with date -d, Europe/London: 21 Mon, 22 Tue, 23 Wed,
  24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu (Dec 2026); 3 Jan Sun,
  5 Jan Tue, 10 Jan Sun (2027). Every weekday/date pairing in the English
  body and the German notes agrees.
- Numbers rechecked: 7 Boxing Day fixtures (4 at 15:00), 628 nautical
  miles, 81st Sydney–Hobart, London daylight 7h49, Edinburgh 6h58, about
  24.9 million cars, 128 darts players, 22-player roster, 75th Christmas
  Number One, Latham's 100th Test, model text 90 words. Golden sentences:
  all 8 occur exactly twice in the text export. Adjacent duplicate words:
  none.

## Geometry / PDFs / ABSTRACT

- All 8 cards visually inspected: masthead badge/kicker fit, German
  notes/glosses/captions render completely (including „Ally Pally“ quotes
  on P5), images match captions (Sydney Harbour, Stonehenge, Rialto
  Montreal, Wembley 1923, Alexandra Palace, Johnson portrait), no overflow,
  overlap, clipped text or footer intrusion; P8 answers end above the
  footer rule.
- occlusion_audit.py (rerun): selftest OK (all 6 planted classes fired),
  0 flags. boxtitle_check.py (rerun): 22 titles, 214 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- pdfinfo: print and web both 8 pages, 1462.5 x 2025 pts. pdftotext print
  vs web byte-identical (46,018 B each, cmp clean).
- ABSTRACT.txt: German, single line (one trailing newline), 500 B, no ASCII
  double quotes; names the real topics, VOL.9, A2–B2 and 150 exercises.

## Verdict

One complete independent round, zero issues found. FINAL.
