NOT FINAL

# Independent proofread round 2 — 2026-w53-it-de, VOL.10

Date: 2026-12-21. Independent proofreader (fan-out edition: Italian
target text frozen from core-it, German explanation layer). Scope per
brief-proofreader.md and dispatch: SOP read in full; it-de WEEKLY-KIT,
builder proofread-round1.md and core-it WEEKLY-KIT read in full; all
visible text read page by page (text export, 1,876 lines); all 150
answers re-checked against stems/articles/chart; all 8 cards visually
inspected; mechanical gates re-run by the proofreader (logs in
/tmp/itde-proof/). No source file changed, no git, nothing published.

## Findings (4)

1. **P8 answer notes 14, 87, 123 — 91% denominator dropped.**
   Printed (all three): «91 % bleiben über die Feiertage in Italien».
   Core note: «Il 91% di chi parte per tutte le feste resta in Italia»
   — 91% of those who travel for the holidays as a whole. The German
   note as printed has no denominator and reads as 91% of Italians /
   of people in general, which is not the survey figure (P2 article:
   19 million travel, 91% of them stay in Italy). Should restore the
   scope, e.g. «91 % derer, die über alle Feiertage verreisen, bleiben
   in Italien» (shortened forms acceptable if the denominator stays).
   Evidence: P2 article text; core P8 notes 14/87/123; question stems
   14/87/123 themselves carry the scope («di chi parte per tutte le
   feste»). Note-set equality is unaffected; the longer note must be
   re-flowed and the issue re-rendered.

2. **P4 HINWEIS gloss — «la gara unica, das eine Spiel» mistranslated.**
   «Das eine Spiel» means "the one game (of two)"; gara unica is a
   single-match tie. The edition's own matching option 54a says it
   correctly: «ein einziges Spiel: Wer gewinnt, kommt weiter».
   Should be «das Einzelspiel» or «ein einziges Spiel».

3. **P6 HINWEIS gloss — «il maxiemendamento, Großantrag» imprecise.**
   An emendamento is an amendment (Änderungsantrag); «Großantrag»
   drops the amendment sense and is not the established German term
   for this instrument. Should be «Maxi-Änderungsantrag».

4. **P8 answer note 141 — «brindisi = Glas um Mitternacht» wrong
   equivalence.** Il brindisi is the toast / raising of the glass, not
   the glass itself; the matching option 141b states it correctly
   («um Mitternacht hebt man das Glas»), and P1/P7 define it the same
   way («a mezzanotte si alza il bicchiere»). Should be e.g.
   «brindisi = Anstoßen um Mitternacht (b)».

## Four SHA — verified, all match builder/KIT §5

- text `2026-w53-it-de.text.md` 51,212 B
  `9c08d77c1a34b0080d300e97c50aada242a7926cf49379a6060d539f64aeb2d5` ✓
- print `La-Lucerna-VOL10-it-de.pdf` 458,572 B
  `9e846ae102f742869c9244c0b92c397d4e88d9efb99bab2c4c566021dde3fc62` ✓
- web `La-Lucerna-VOL10-it-de-web.pdf` 380,885 B
  `4785754e9cf51905a5239a6abe97c025a21ddff6b594d5d91202351f2846c0c6` ✓
- `ABSTRACT.txt` 441 B
  `77f174a9a138ab5e08c13c53a5210d879be407d70d451fce321da1071bde15f7` ✓
- Core-it four SHA also re-verified against core KIT §8 (text
  b1adebf2… 50,453 B; print 85482253… 449,679 B; web a8111222…
  371,943 B; ABSTRACT f1ca4158… 314 B) — unchanged, core round-6
  independent FINAL stands as the frozen base.

## Gates re-run by proofreader — all pass

- Freeze diff (tools/freeze.py diff, core-it/svg vs it-de/svg):
  added CJK only U+3000 ×49 (7/6/6/7/6/6/8/3 by page), no other CJK;
  added Latin 479 strings = German explanation layer (each page's
  added/removed strings read in full: removed strings are Italian
  explanation/furniture/captions/answer notes only — the only
  removed string >90 chars is the P1 Politeama caption, explanation
  layer; no Italian article, headline, exercise stem or key removed).
  Italian target text, stems and keys frozen verbatim.
- P8 note-set equality (tools/p8.py): extract 150/150; compare
  **CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[]**.
- Occlusion audit (tools/occlusion_audit.py, --core core-it):
  selftest OK (all 6 planted classes fired), **0 flags, NEW vs core 0**.
- Boxtitle check: 26 titles, 212 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. Spill sweep: 29 boxes, 0 SPILL (101 OBSERVE, same
  geometry class as core).
- checks.py: PASS (8 FRASI quotes with counts [1,1,2,2,1,1,1,1],
  footer ×8, badge ×1, page lines 1–8 ×1, TO-FILL == 11,
  2026-w53 / W53 / TODO / standalone "cover" all 0).
- pdftotext print vs web: plain byte-identical (52,421 B),
  -layout byte-identical (113,704 B); both PDFs 8 pages,
  1462.5×2025 pt, embedded subset fonts, text layer present.
- Weekdays re-verified `date -d` Europe/Rome: 28 Mon, 29 Tue,
  30 Wed, 31 Thu Dec 2026; 1 Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed
  Jan 2027; 16 Tue, 20 Sat Feb 2027; 4 Oct 2027 Mon — all as printed.

## Full-read checklist

- Explanation layer German throughout: instructions, matching
  options (25–28, 52–55, 141–144), captions + photo credits
  (gemeinfrei/CC0), chart subtitle/footnote, P7 error/word/letters/
  frasi attributions, P8 answer notes. Italian remains only as frozen
  target text, quoted terms, gloss word lists and verb-form notes
  (e.g. «mangiare (essen): noi mangiamo…», notes 93–96 grammar
  formulas) — no Italian explanation residue found.
- Masthead badge visible on P1 card: ITALIENISCHER TEXT　DEUTSCHE
  ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER; footer
  TEXT AUF ITALIENISCH　ERKLÄRUNGEN AUF DEUTSCH on all 8 pages.
- ABSTRACT.txt: single line, German, no ASCII double quote, names
  the issue's real topics, A2–B2, 150 exercises, German explanations.
- Reader letters P7: editors' example with German disclosure
  («Beispiel der Redaktion: Kein echter Brief ist rechtzeitig
  angekommen. Schickt eure: Die besten erscheinen in VOL.11.»),
  promise rolled to VOL.11, as in the core. No invented letter.
- 150 exercises: numbering continuous 1–150 (138 single badges +
  ranges 25–28, 52–55, 141–144), level badges present throughout,
  page distribution and cross-references (Seite 1–8, VOL.11) correct.
  Every answer re-derived from stem/article/chart: keys all correct,
  incl. arithmetic 57,78−33,27=24,51 and 582+679=1.261, matching
  keys 25b/26a/27d/28c, 52b/53d/54a/55c, 141b/142d/143a/144c, and
  model text counted at 88 words (80–100). Answer-note wording is
  where findings 1 and 4 sit; the keys themselves are right.
- Glosses: every printed gloss term carries its article and a German
  meaning, and the lemma occurs in this issue (P4 «la ripresa» noun
  occurs in gloss/exercise/answer, verb «riprende» in the article —
  same as core). Gloss boxes are trimmed vs core (e.g. P3 two terms,
  P2 «la calza» dropped) — accepted, no printed term lacks a meaning.
  Meanings correct except findings 2 and 3.
- TO-FILL: 11 printed markers, same 8 groups as core KIT §7, nothing
  pre-written (no cast, score, vote, rating or lyric anywhere).
- No internal semantics on the page: no week code, TODO, SOP/proofread
  or process language; «TO-FILL» markers are the sanctioned printed
  form, as in the core.
- 8 cards visually inspected: no overflow, overlap, footer intrusion
  or caption/image mismatch; images match captions (Politeama,
  spumante, Fenice 1950, Bormio tribunes, Mina 1960, Manzoni,
  Vermeer). P8 answers legible, last answer above the footer.
- Retained as correct (checked, not findings): «auf den Piazze»
  (Duden plural of Piazza is die Piazze — ABSTRACT and P7);
  «il Campione, Champion» and «la fiducia, Vertrauen» as literal
  glosses (context/P8 note 98 give the institutional sense);
  elliptical note fragments in P8 (house style, as core).

## Verdict

NOT FINAL — 4 findings, all in the German explanation layer
(P8 notes 14/87/123 scope, P4 gloss, P6 gloss, P8 note 141).
Fix in source, re-render the whole issue, then a fresh full
independent proofread round is required. Nothing published.
