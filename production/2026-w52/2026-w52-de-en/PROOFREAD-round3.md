# FINAL — 2026-w52-de-en VOL.9 independent proofread round 3

Verdict: **FINAL** (one full round, zero findings; SOP §8.4).
Date: 2026-12-14. Fresh independent proofreader, read-only; this
report is the only file written. No insert/commit/push.

Edition: German target, English reader explanations, week
21–27 December 2026, 8 pages, 150 exercises. Core:
`/home/hatch/workspace/weekly-git/production/2026-w52/core-de/`
(FINAL). Fix under review: `FIX-round2.md`.

## Round-2 finding re-checked (fixed)

P7 FEHLERKLINIK item 3 English note now reads, in text export and
both PDF text layers: “After a number, German Euro takes no -s: ein
Euro, fünf Euro. But: die Euros in colloquial speech.” FALSCH
“Der Glühwein kostet fünf Euros.” / RICHTIG “Der Glühwein kostet
fünf Euro.” unchanged; the German example forms ein Euro / fünf
Euro are shown, not translated. “five euros” occurs nowhere in the
text export or either pdftotext. The note fits its column on the
P7 card (3 lines, no overlap/clipping). Finding closed.

## Full-round scope actually performed (P1–P8, line by line)

- Whole visible text read page by page (text export + all 8 cards
  viewed in full): German spelling/umlauts/gender/number/
  conjugation/punctuation, no repeated words, no truncated
  sentences; English explanation layer checked item by item
  against the German it glosses. Every glossed headword occurs in
  its article (P1 Weihnachtssingen/Arena/Mitglied/
  Wintersonnenwende; P2 Feiertag/Brückentag/Autobahn/je Meter/
  Tauwetter; P3 Durchschnitt/Pfand/Ritual/Krone/Segen; P4
  Winterpause/Tabellenführer/Schanze/Eröffnung/erstmals; P5
  Köder/Provokantes/Algorithmus/Aufrufe; P6 Anpassung/Haushalt/
  geheim/verfallen). No residual German explanation layer; German
  remains only where frozen by design (articles, prompts/options,
  matching words, heads/box titles, captions, clinic FALSCH/
  RICHTIG, reader letter, MUSTER, answer keys/notes).
- Euro-class sweep of every English rendering of a German example
  (bridges/glosses, vocab lists, UND SIE? boxes, P7 toolbox with
  German headword kept, P7 phrase summaries, all four clinic
  notes, defer line, furniture, instr/type labels): no other
  mistranslation of a German form and no self-contradiction.
  Borderline items checked and retained as printed: P7 phrase
  summary “Glühwein: 4.60 euros on average.” is an English summary
  of the amount (English plural correct), not a statement of the
  German form; clinic item 2 keeps sinken/steigen in German and
  converts only the decimal comma in English (14.60 / 13.90);
  P7 intro “Everything on this page is in German: lessons,
  examples, exercises and readers' letters.” scopes to the listed
  German content, with explanations handled in the next sentence.
- All 150 answers re-verified against prompts/articles/charts:
  numbering continuous 1–150 (by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13), contents page/level badges and cross-page
  references (Seite 2/4/6/7, word of the week pages 1 and 7,
  answers on page 8) correct. Arithmetic re-checked: 2×25=50,
  2×33=66, 5+5=10, 5 leave days → 11 days off, 36.5+33.8+29.7=
  100.0, 30−26=4 points, 14.60−13.90=70 Cent, 66.80−63=3.80 Euro,
  131×3=393, 44 of 83 with 42 needed and 39 own seats (≥5 from
  other groups). MUSTER counted at exactly 100 words.
- Weekdays re-verified with `date -d` (Europe/Berlin): 21 Dec Mon,
  22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 29 Tue, 31 Thu,
  1 Jan Fri, 8 Jan Fri, 8 Dec Tue, 11 Dec Fri, 18 Dec Fri,
  20 Dec Sun — all as printed.
- Images viewed with captions/credits: P1 Advent wreath (three
  violet, one pink candle, all four lit; CC0), P3 Dresden Stallhof
  market (CC0), P4 football header (public domain), P7 Library of
  Congress reading room (public domain), P8 1905 football (public
  domain). No overflow, overlap, or footer intrusion on any card.

## Mechanical gates re-run by this proofreader

- Four SHA recomputed, all match dispatch and KIT (below); core-de
  four SHA also recomputed and unchanged (text e27a13ed… 44,627 B;
  print bd8ed9bc… 602,160 B; web bdc70814… 312,986 B; ABSTRACT
  4ba68580… 295 B).
- Frozen German: core-vs-edition text diff shows explanation-layer
  and furniture changes only; registry page/level/key/note
  identical to core 150/150 (only type labels translated).
- freeze.py diff core→edition: rc=0; added CJK = 6 chars, all
  U+3000 furniture separators, no CJK glyphs; 249 added Latin
  strings, all explanation-layer/furniture.
- p8.py compare vs core: **CLEAN**, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], **keydiff=[]** (P8 note-set equal).
- occlusion_audit.py: selftest OK (6 planted classes fired),
  **0 flags**.
- boxtitle_check.py: 28 titles, 229 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- pdftotext print vs web: **byte-identical, 45,105 bytes each**
  (plain and -layout cmp-clean); both PDFs 8 pages,
  1462.5×2025 pts; web PDF carries a text layer.
- TO-FILL: 10 markers, 1–10 once each, marker strings identical
  to core (incl. #10 verbatim inside the English defer line);
  10 in text export, 10 in print pdftotext, 10 in web pdftotext.
- ABSTRACT.txt: English, one line (409 B incl. trailing newline),
  no ASCII double quote; names the week's real topics, “Learn
  German by reading”, A2–B2, 150 exercises.

## Four SHA (this edition, recomputed)

- `2026-w52-de-en.text.md` — 44,044 B —
  `122ff0ef0efd0022ecc83c0ffc286797d960c1279bf202e6eb45c526f390bcfd`
- `Die-Lucerna-VOL9-de-en.pdf` (print) — 603,751 B —
  `9b584a9ae1760c18a44a285c11c4c1876db0be393cc81b54e797280f98c2defc`
- `Die-Lucerna-VOL9-de-en.web.pdf` (web) — 314,592 B —
  `dd252f083a2dced7de0b81fdb0caf157f43c32861171f0e41c6091c153bea25e`
- `ABSTRACT.txt` — 409 B —
  `3360b6053d29027ebd77fc7f5bd56c645a5a657965856c888fa2cb8ce8df1560`

**FINAL** — zero findings in this full round.
