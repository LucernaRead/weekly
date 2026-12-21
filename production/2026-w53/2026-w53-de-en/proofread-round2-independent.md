FINAL

# Independent proofread round 2 — 2026-w53-de-en (Die Lucerna VOL.10)

Independent full proofread (not builder self-check). Scope per SOP §8 and
the W53 proofreader brief: all visible text read page by page
(2026-w53-de-en.text.md + 8 cards viewed in full), all 150 answers
re-derived against prompts/articles/charts, weekdays re-checked with
`date -d` Europe/Berlin, mechanical gates re-run by the proofreader
(freeze diff, p8 compare, occlusion_audit, boxtitle_check, pdftotext
print vs web), four SHA recomputed. No source files changed, no git,
nothing published. Problems found: 0.

## Four SHA (recomputed, all match builder claim and KIT)

- text `2026-w53-de-en.text.md` 44,688 B
  sha256 `d7f1861212354a7b489b52089a6c5514974990166f611d4651aaeb5b2798da31` ✓
- print `Die-Lucerna-VOL10-de-en.pdf` 643,952 B
  sha256 `25f43afb8ae5a28ae57e61e2973759a7a858d40d67b8e3e4607eae92f3776223` ✓
- web `Die-Lucerna-VOL10-de-en.web.pdf` 330,192 B
  sha256 `afcc7273ac49fca89f1ab2e10c4ce297d633b493cd2ac1c02b14a26115c78b37` ✓
- `ABSTRACT.txt` 441 B
  sha256 `7317d3be258aaf04ba9c0a86b53d2ca013ffd6fb3e8ace73fe95c16df1881589` ✓
- Core-de four SHA also recomputed and match core KIT §8 (text
  4a2d001a… 45,249 B; print 1fd0321b… 642,022 B; web bcec3072…
  328,233 B; ABSTRACT f70b5c26… 314 B), so the freeze baseline is the
  FINAL core.

## Freeze / fan-out gates (proofreader re-run)

- freeze.py diff core-de → de-en: rc=0. Added CJK = 6 chars, all
  U+3000 fullwidth furniture separators (P1 +3, P8 +3); no CJK glyphs
  anywhere in the edition text. 256 added Latin strings, all
  explanation-layer/furniture (English bridges, glosses, instr/type
  labels, furniture, P7 toolbox/clinic/phrase glosses, defer line);
  every removed string is a German explanation/furniture string.
  German articles, heads, captions, box titles/items, chart/table
  labels, exercise prompts/options/matching definitions, MUSTER,
  reader letter/invite, teaser, P8 writing prompt, `— SEITE n —`
  separators: unchanged (zero core-content strings in the removed set).
- Registry vs core: n/page/level/key/note identical 150/150, keydiff
  empty; only type labels differ, by translation (Cloze 55 / Multiple
  choice 52 / Sentence building 13 / Matching 12 / True or false 8 /
  Dialogue 5 / Rewrite 4 / Writing 1). Numbering continuous 1–150;
  by page 10/18/18/18/18/18/12/38; A2 69 / B1 68 / B2 13.
- p8.py compare: CLEAN, noted 150/150 both sides, missing=[],
  extra_count=0, uncertain=[], keydiff=[] — printed note set equal
  to core.
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags.
- boxtitle_check.py: 28 titles, 228 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- pdftotext print vs web: byte-identical, 45,775 bytes each
  (sha256 4734351d1a1193a92647a742117963063cc77a307c31fee993466f1094a68582);
  both PDFs 8 pages, 1462.5×2025 pts; web fonts embedded/subset/unicode
  (Newsreader + UnifrakturMaguntia; Noto CJK subsets carry only the
  fullwidth separators). No tofu on cards.

## Explanation layer (English)

- All explanation layer in native English: bridges, `Note —` glosses
  (P2–P6), P1 gloss + word-of-week, vocab lists (P3 FESTWÖRTER, P5
  JUGENDWÖRTER), etvous boxes, instr/type labels, P7 intro, toolbox
  right-hand sides, clinic notes, Sätze-der-Woche glosses, defer line,
  `Options:`, MUSTER/ANTWORTEN furniture. No German explanation
  residue (HINWEIS / ERKLÄRUNGEN AUF DEUTSCH / TEXT AUF DEUTSCH /
  DEUTSCHE WOCHENZEITUNG / German instr strings: 0 occurrences) and
  no Chinese residue. German terms kept as glossed headwords only.
- Badge pairing visible: P1 masthead `GERMAN WEEKLY VOL.10 /
  WOMEN ON THE HILL` + `TEXT IN GERMAN / EXPLANATIONS IN ENGLISH —
  THE EDITION FOR ENGLISH-SPEAKING READERS`; footer on 8/8 pages
  `Die Lucerna GERMAN WEEKLY VOL.10 TEXT IN GERMAN EXPLANATIONS IN
  ENGLISH` + `Page N of 8`.
- Gloss terms all occur in their article (article-level check):
  P1 Schanze/erstmals/Ticket/Feiertag/Silber (+ Brückentag in the
  word box); P2 zwischen den Jahren/Urlaub/Umtausch/Kassenzettel/
  Gutschein/Kulanz; P3 Gottesdienst/Segen/Sketch/Dialekt/Wachs/
  Glücksbringer; P4 Gesamtwertung/gesetzt/Verlängerung/
  Weihnachtstabelle/Silvesterlauf; P5 Vorsatz/sich vornehmen/
  sparsam/sich weiterbilden/Umfrage; P6 billigen/Entwurf/Feinstaub/
  Debatte. English glosses checked against the German they gloss —
  all accurate.
- ABSTRACT.txt: English, single line, no ASCII double quotes; names
  Die Lucerna German Weekly VOL.10, the week's real topics, A2–B2,
  150 exercises; no facts beyond the issue.

## Answers, facts, dates

- All 150 keys/notes re-derived from prompts, articles and charts:
  all correct, including arithmetic (9 days 26 Dec–3 Jan; 66.80−63 =
  3.80; 14.60−13.90 = 70 Cent; 31/30/30/29 table, 2 points 1st–4th;
  55/44/41 % chart; 393 €/quarter vs 131 €/month), comparatives
  (56–59), nicht-rewrites (76–79), grammar (93 wurden, 94 ob, 95
  steigt, 96 beginnen), P7 (101–112) and P8 battery (113–150);
  matching sets 25–28, 52–55, 141–144 all pair correctly; MUSTER
  counted at exactly 100 words; Q150 open task as keyed.
- Weekdays (`date -d`, Europe/Berlin): 28 Dec 2026 Mon, 29 Dec Tue,
  31 Dec Thu, 1 Jan 2027 Fri, 2 Jan Sat, 3 Jan Sun, 5 Jan Tue,
  6 Jan Wed, 8 Jan Fri; also 18 Dec Fri, 20 Dec Sun, 27 Dec Sun —
  all as printed (articles, sport calendar Mo–So rows, P7 teaser).
- Cross-references: P1 contents S.2–S.8 with levels match the pages;
  (Seite 3/4/6) pointers, "More on page 2/3", "Answers on page 8",
  P7 verbatim quotes with page/level tags all correct; level badges
  on every exercise.
- TO-FILL: 10 literal markers, set identical to core (1, 2, 3, 5, 6,
  7, 8, 9 once each, 4 twice; whitespace-normalised comparison),
  10 in pdftotext; nothing pre-written or invented.
- Public-facing text carries no internal semantics (no SOP/proofread/
  week-code/cover/scratch wording; VOL.10 and TO-FILL markers are the
  sanctioned printed furniture, as in core).

## Layout (8 cards viewed in full)

No overflow, overlap, footer intrusion or clipped text on any page;
images match captions and credits (P1 Berlin fireworks CC0, P3
Sternsinger public domain, P4 1907 ski jump public domain, P7 reading
room public domain, P8 darts CC0). Inherited core shortfalls noted,
not counted against this edition: P8 answers at the 9.75 pt floor
(min font-size 13.0 units, identical to core), P5/P8 bottom white
space, no P1 drop cap.

## Verdict

FINAL — one full independent round, zero problems. Ready for insert
by the coordinator (proofreader made no changes, no git, no publish).
